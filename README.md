# Splicing Prediction with Cell Embeddings

Enhancing RNA splicing prediction using Geneformer cell embeddings and GTEx data.

## Project Overview

This project integrates universal cell embeddings from Geneformer with traditional sequence-based features to improve tissue-specific splicing prediction. By combining contextualized cellular state information with genomic sequence, we aim to better predict alternative splicing patterns across different tissues and conditions.

## Key Features

- **Geneformer Integration**: Leverages pre-trained foundation models for cell state representation
- **Multi-tissue Analysis**: Works with GTEx data across 54 tissue types
- **Modular Pipeline**: Easy-to-extend architecture for different embedding models and prediction tasks
- **Reproducible Research**: Fully documented setup and analysis workflow

## Quick Start

### 1. Setup Environment

```bash
# Create conda environment
conda env create -f environment.yml
conda activate splicing-embeddings

# Install Geneformer from source
pip install git+https://huggingface.co/ctheodoris/Geneformer

# Verify installation
python scripts/test_setup.py
```

### 2. Download Data

```bash
# Download public datasets (GTEx, GENCODE)
./scripts/00_download_data.sh

# Manually download Tabula Sapiens
# See data/README.md for instructions
```

### 3. Setup Geneformer Model

```bash
python scripts/01_setup_geneformer.py
```

### 4. Generate Embeddings

```bash
python scripts/02_generate_embeddings.py
```

### 5. Process GTEx Data

```bash
python scripts/03_process_gtex.py
```

### 6. Train Model

```bash
python scripts/04_train_splicing_model.py
```

## Project Structure

```
splicing-embeddings/
├── data/                    # Data files (gitignored)
│   ├── raw/                # Original downloads
│   ├── processed/          # Processed datasets
│   └── embeddings/         # Generated embeddings
├── models/                  # Model definitions and checkpoints
│   ├── checkpoints/        # Saved model weights
│   └── geneformer/         # Pre-trained Geneformer
├── scripts/                 # Processing and training scripts
├── notebooks/               # Exploratory analysis
├── configs/                 # Configuration files
├── tests/                   # Unit tests
└── results/                 # Outputs and figures
```

## Workflow

1. **Embedding Generation**: Process single-cell data (Tabula Sapiens) through Geneformer to generate tissue-level embeddings
2. **Splicing Quantification**: Calculate PSI values from GTEx junction data
3. **Feature Integration**: Combine sequence features with embeddings
4. **Model Training**: Train augmented splicing prediction model
5. **Evaluation**: Test on held-out tissues and variants

## Data Sources

- **GTEx v8**: Bulk RNA-seq across 54 tissues (~17,000 samples)
- **Tabula Sapiens**: Single-cell atlas of human tissues
- **GENCODE v26**: Gene and transcript annotations
- **ClinVar**: Pathogenic splicing variants (for validation)

## Requirements

- Python 3.10+
- PyTorch 2.0+
- 16GB+ RAM recommended
- GPU recommended for embedding generation

## Citation

If you use this code, please cite:

```bibtex
@software{splicing_embeddings_2025,
  title={Splicing Prediction with Cell Embeddings},
  author={AIGeneRegulation},
  year={2025},
  url={https://github.com/AIGeneRegulation/splicing-embeddings}
}
```

## References

- **Geneformer**: Theodoris et al. (2023). "Transfer learning enables predictions in network biology." Nature.
- **GTEx**: GTEx Consortium (2020). "The GTEx Consortium atlas of genetic regulatory effects across human tissues." Science.
- **Tabula Sapiens**: The Tabula Sapiens Consortium (2022). "The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans." Science.

## License

MIT License - See LICENSE file for details

## Contact

For questions or issues, please open a GitHub issue or contact through the AIGeneRegulation organization.
