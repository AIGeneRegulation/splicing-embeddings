"""
Test that all dependencies are installed correctly
"""
import sys

def test_imports():
    """Test all required imports"""
    print("Testing dependencies...\n")
    
    all_success = True
    
    # Core packages
    try:
        import torch
        print(f"✓ PyTorch {torch.__version__}")
        print(f"  CUDA available: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print(f"  CUDA version: {torch.version.cuda}")
            print(f"  GPU: {torch.cuda.get_device_name(0)}")
    except ImportError as e:
        print(f"✗ PyTorch: {e}")
        all_success = False
    
    # Scientific computing
    try:
        import numpy as np
        import pandas as pd
        import scipy
        import sklearn
        print(f"✓ NumPy {np.__version__}")
        print(f"✓ Pandas {pd.__version__}")
        print(f"✓ SciPy {scipy.__version__}")
        print(f"✓ Scikit-learn {sklearn.__version__}")
    except ImportError as e:
        print(f"✗ Scientific packages: {e}")
        all_success = False
    
    # Single-cell analysis
    try:
        import scanpy as sc
        import anndata
        print(f"✓ Scanpy {sc.__version__}")
        print(f"✓ AnnData {anndata.__version__}")
    except ImportError as e:
        print(f"✗ Single-cell packages: {e}")
        all_success = False
    
    # Transformers and Geneformer
    try:
        import transformers
        print(f"✓ Transformers {transformers.__version__}")
    except ImportError as e:
        print(f"✗ Transformers: {e}")
        all_success = False
    
    try:
        import geneformer
        print(f"✓ Geneformer installed")
    except ImportError:
        print(f"⚠ Geneformer not installed")
        print(f"  Install with: pip install git+https://huggingface.co/ctheodoris/Geneformer")
        all_success = False
    
    # Genomics tools
    try:
        import pysam
        import pyBigWig
        print(f"✓ Pysam {pysam.__version__}")
        print(f"✓ pyBigWig installed")
    except ImportError as e:
        print(f"✗ Genomics tools: {e}")
        all_success = False
    
    # Visualization
    try:
        import matplotlib
        import seaborn
        import plotly
        print(f"✓ Matplotlib {matplotlib.__version__}")
        print(f"✓ Seaborn {seaborn.__version__}")
        print(f"✓ Plotly {plotly.__version__}")
    except ImportError as e:
        print(f"✗ Visualization: {e}")
        all_success = False
    
    # Config
    try:
        import yaml
        print(f"✓ PyYAML installed")
    except ImportError as e:
        print(f"✗ PyYAML: {e}")
        all_success = False
    
    print("\n" + "="*50)
    if all_success:
        print("✓ All dependencies installed successfully!")
        print("\nNext steps:")
        print("  1. Run: ./scripts/00_download_data.sh")
        print("  2. Run: python scripts/01_setup_geneformer.py")
    else:
        print("✗ Some dependencies are missing")
        print("\nPlease install missing packages:")
        print("  conda env create -f environment.yml")
        print("  conda activate splicing-embeddings")
        print("  pip install git+https://huggingface.co/ctheodoris/Geneformer")
    
    return all_success

if __name__ == "__main__":
    success = test_imports()
    sys.exit(0 if success else 1)
