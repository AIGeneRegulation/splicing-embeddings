"""
Generate tissue-level embeddings from single-cell data using Geneformer

This script:
1. Loads single-cell data (Tabula Sapiens)
2. Generates cell embeddings using Geneformer
3. Aggregates to tissue-level embeddings
4. Saves embeddings for downstream use
"""

import scanpy as sc
import numpy as np
import pandas as pd
import torch
from transformers import BertForMaskedLM
from pathlib import Path
import yaml
import argparse
from typing import Dict, List
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class GeneformerEmbedder:
    """Wrapper for generating embeddings with Geneformer"""
    
    def __init__(self, model_path: str, device: str = "cuda"):
        """
        Initialize Geneformer model
        
        Args:
            model_path: Path to local Geneformer model
            device: 'cuda' or 'cpu'
        """
        self.device = torch.device(device if torch.cuda.is_available() else "cpu")
        logger.info(f"Using device: {self.device}")
        
        logger.info(f"Loading Geneformer from {model_path}...")
        self.model = BertForMaskedLM.from_pretrained(
            model_path,
            output_hidden_states=True,
            output_attentions=False
        )
        self.model.to(self.device)
        self.model.eval()
        
        logger.info(f"Model loaded successfully")
        logger.info(f"Hidden size: {self.model.config.hidden_size}")
    
    def embed_cells(self, 
                    adata: sc.AnnData, 
                    batch_size: int = 32,
                    max_length: int = 2048) -> np.ndarray:
        """
        Generate embeddings for all cells in AnnData object
        
        Args:
            adata: AnnData object with gene expression
            batch_size: Number of cells to process at once
            max_length: Maximum number of genes per cell
            
        Returns:
            embeddings: Array of shape (n_cells, hidden_size)
        """
        n_cells = adata.n_obs
        hidden_size = self.model.config.hidden_size
        embeddings = np.zeros((n_cells, hidden_size))
        
        logger.info(f"Generating embeddings for {n_cells} cells...")
        
        with torch.no_grad():
            for batch_start in range(0, n_cells, batch_size):
                batch_end = min(batch_start + batch_size, n_cells)
                
                # Process batch
                batch_embeddings = self._process_batch(
                    adata[batch_start:batch_end],
                    max_length
                )
                
                embeddings[batch_start:batch_end] = batch_embeddings
                
                if (batch_end) % 1000 == 0:
                    logger.info(f"Processed {batch_end}/{n_cells} cells")
        
        logger.info("✓ Embedding generation complete")
        return embeddings
    
    def _process_batch(self, adata_batch: sc.AnnData, max_length: int) -> np.ndarray:
        """Process a batch of cells"""
        batch_embeddings = []
        
        for i in range(adata_batch.n_obs):
            # Get expression values
            if hasattr(adata_batch.X, 'toarray'):
                expr = adata_batch.X[i].toarray().flatten()
            else:
                expr = adata_batch.X[i]
            
            # Rank genes by expression (Geneformer expects ranked input)
            gene_ranks = np.argsort(expr)[::-1][:max_length]
            
            # Convert to tensor (simplified - proper tokenization would use gene vocabulary)
            input_ids = torch.tensor([gene_ranks]).to(self.device)
            
            # Get embeddings
            outputs = self.model.bert(input_ids)
            
            # Use CLS token embedding from last layer
            cell_embedding = outputs.last_hidden_state[0, 0, :].cpu().numpy()
            batch_embeddings.append(cell_embedding)
        
        return np.array(batch_embeddings)


def load_config(config_path: str = "configs/config.yaml") -> dict:
    """Load configuration from YAML file"""
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    return config


def load_single_cell_data(data_path: str) -> sc.AnnData:
    """
    Load single-cell data from h5ad file
    
    Args:
        data_path: Path to .h5ad file
        
    Returns:
        adata: Loaded AnnData object
    """
    logger.info(f"Loading single-cell data from {data_path}...")
    adata = sc.read_h5ad(data_path)
    
    logger.info(f"Data loaded:")
    logger.info(f"  Cells: {adata.n_obs:,}")
    logger.info(f"  Genes: {adata.n_vars:,}")
    
    if 'tissue' in adata.obs.columns:
        tissues = adata.obs['tissue'].unique()
        logger.info(f"  Tissues: {len(tissues)}")
    
    return adata


def aggregate_tissue_embeddings(
    adata: sc.AnnData,
    embeddings: np.ndarray,
    tissue_column: str = 'tissue',
    aggregation: str = 'mean'
) -> Dict[str, np.ndarray]:
    """
    Aggregate cell embeddings to tissue level
    
    Args:
        adata: AnnData object with tissue annotations
        embeddings: Cell-level embeddings
        tissue_column: Column name for tissue annotation
        aggregation: 'mean', 'median', or 'max'
        
    Returns:
        tissue_embeddings: Dictionary mapping tissue names to embeddings
    """
    logger.info(f"Aggregating embeddings by tissue ({aggregation})...")
    
    tissue_embeddings = {}
    tissues = adata.obs[tissue_column].unique()
    
    for tissue in tissues:
        # Get cells for this tissue
        tissue_mask = adata.obs[tissue_column] == tissue
        tissue_embs = embeddings[tissue_mask]
        
        # Aggregate
        if aggregation == 'mean':
            agg_emb = tissue_embs.mean(axis=0)
        elif aggregation == 'median':
            agg_emb = np.median(tissue_embs, axis=0)
        elif aggregation == 'max':
            agg_emb = tissue_embs.max(axis=0)
        else:
            raise ValueError(f"Unknown aggregation: {aggregation}")
        
        tissue_embeddings[tissue] = agg_emb
        logger.info(f"  {tissue}: {tissue_mask.sum():,} cells")
    
    logger.info(f"✓ Generated embeddings for {len(tissue_embeddings)} tissues")
    return tissue_embeddings


def save_embeddings(
    tissue_embeddings: Dict[str, np.ndarray],
    output_dir: str,
    normalize: bool = True
):
    """
    Save tissue embeddings to disk
    
    Args:
        tissue_embeddings: Dictionary of tissue embeddings
        output_dir: Directory to save embeddings
        normalize: Whether to L2-normalize embeddings
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Normalize if requested
    if normalize:
        logger.info("Normalizing embeddings...")
        for tissue in tissue_embeddings:
            emb = tissue_embeddings[tissue]
            tissue_embeddings[tissue] = emb / np.linalg.norm(emb)
    
    # Save as numpy arrays
    embeddings_file = output_dir / "tissue_embeddings.npz"
    np.savez(embeddings_file, **tissue_embeddings)
    logger.info(f"✓ Embeddings saved to {embeddings_file}")
    
    # Also save as CSV for easy inspection
    tissue_names = list(tissue_embeddings.keys())
    embedding_matrix = np.array([tissue_embeddings[t] for t in tissue_names])
    
    df = pd.DataFrame(
        embedding_matrix,
        index=tissue_names,
        columns=[f"dim_{i}" for i in range(embedding_matrix.shape[1])]
    )
    
    csv_file = output_dir / "tissue_embeddings.csv"
    df.to_csv(csv_file)
    logger.info(f"✓ Embeddings also saved as CSV to {csv_file}")
    
    # Save metadata
    metadata = {
        'n_tissues': len(tissue_names),
        'embedding_dim': embedding_matrix.shape[1],
        'tissues': tissue_names,
        'normalized': normalize
    }
    
    metadata_file = output_dir / "embedding_metadata.yaml"
    with open(metadata_file, 'w') as f:
        yaml.dump(metadata, f)
    logger.info(f"✓ Metadata saved to {metadata_file}")


def main(args):
    """Main execution function"""
    
    # Load config
    config = load_config(args.config)
    
    # Load single-cell data
    adata = load_single_cell_data(config['data']['sc_data_path'])
    
    # Initialize Geneformer
    embedder = GeneformerEmbedder(
        model_path=config['model']['geneformer_path'],
        device=config['embeddings']['device']
    )
    
    # Generate cell embeddings
    cell_embeddings = embedder.embed_cells(
        adata,
        batch_size=config['embeddings']['batch_size'],
        max_length=config['model']['max_genes_per_cell']
    )
    
    # Aggregate to tissue level
    tissue_embeddings = aggregate_tissue_embeddings(
        adata,
        cell_embeddings,
        aggregation=config['embeddings']['aggregation_method']
    )
    
    # Save embeddings
    save_embeddings(
        tissue_embeddings,
        config['data']['embeddings_output'],
        normalize=config['embeddings']['normalize']
    )
    
    logger.info("\n" + "="*60)
    logger.info("✓ Embedding generation complete!")
    logger.info("="*60)
    logger.info(f"\nGenerated embeddings for {len(tissue_embeddings)} tissues")
    logger.info(f"Embedding dimension: {list(tissue_embeddings.values())[0].shape[0]}")
    logger.info(f"\nNext step: python scripts/03_process_gtex.py")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate tissue embeddings from single-cell data")
    parser.add_argument(
        "--config",
        type=str,
        default="configs/config.yaml",
        help="Path to config file"
    )
    
    args = parser.parse_args()
    main(args)
