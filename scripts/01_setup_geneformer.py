"""
Download and setup Geneformer model
"""
from transformers import BertForMaskedLM, BertConfig
from pathlib import Path
import torch
import sys

def download_geneformer(model_name="ctheodoris/Geneformer"):
    """
    Download pre-trained Geneformer model from HuggingFace
    
    Args:
        model_name: HuggingFace model identifier
    """
    model_dir = Path("models/geneformer")
    model_dir.mkdir(parents=True, exist_ok=True)
    
    print("="*60)
    print("Downloading Geneformer Model")
    print("="*60)
    print(f"\nModel: {model_name}")
    print(f"Destination: {model_dir}")
    print(f"Device: {'GPU (CUDA)' if torch.cuda.is_available() else 'CPU'}")
    
    if torch.cuda.is_available():
        print(f"GPU: {torch.cuda.get_device_name(0)}")
    
    print("\nDownloading... (this may take a few minutes)")
    
    try:
        # Download model with hidden states output enabled
        model = BertForMaskedLM.from_pretrained(
            model_name,
            output_hidden_states=True,
            output_attentions=False
        )
        
        # Get config
        config = model.config
        
        # Save model locally
        print("Saving model...")
        model.save_pretrained(model_dir)
        config.save_pretrained(model_dir)
        
        # Model statistics
        num_params = sum(p.numel() for p in model.parameters())
        num_trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
        
        print("\n" + "="*60)
        print("✓ Model downloaded successfully!")
        print("="*60)
        print(f"\nModel Statistics:")
        print(f"  Total parameters: {num_params:,} ({num_params/1e6:.1f}M)")
        print(f"  Trainable parameters: {num_trainable:,} ({num_trainable/1e6:.1f}M)")
        print(f"  Hidden size: {config.hidden_size}")
        print(f"  Number of layers: {config.num_hidden_layers}")
        print(f"  Number of attention heads: {config.num_attention_heads}")
        print(f"  Vocabulary size: {config.vocab_size}")
        
        print(f"\nModel saved to: {model_dir.absolute()}")
        print("\nNext steps:")
        print("  1. Download Tabula Sapiens data (see data/README.md)")
        print("  2. Run: python scripts/02_generate_embeddings.py")
        
        return model_dir
        
    except Exception as e:
        print(f"\n✗ Error downloading model: {e}")
        print("\nTroubleshooting:")
        print("  1. Check internet connection")
        print("  2. Verify HuggingFace is accessible")
        print("  3. Try running: pip install --upgrade transformers")
        sys.exit(1)

def verify_model(model_dir):
    """Verify the model was downloaded correctly"""
    model_dir = Path(model_dir)
    
    required_files = [
        "config.json",
        "pytorch_model.bin"
    ]
    
    print("\nVerifying model files...")
    all_present = True
    for file in required_files:
        file_path = model_dir / file
        if file_path.exists():
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} (missing)")
            all_present = False
    
    return all_present

if __name__ == "__main__":
    print("\nGeneformer Setup Script")
    print("This will download the pre-trained Geneformer model (~500MB)\n")
    
    model_path = download_geneformer()
    
    if verify_model(model_path):
        print("\n✓ Model verification passed!")
    else:
        print("\n⚠ Some model files are missing. Try re-running the script.")
        sys.exit(1)
