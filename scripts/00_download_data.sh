#!/bin/bash
set -e

echo "=========================================="
echo "Downloading datasets for splicing-embeddings project"
echo "=========================================="
echo ""

# Create directories
echo "Creating data directories..."
mkdir -p data/raw/{tabula_sapiens,gtex,gencode}
echo "✓ Directories created"
echo ""

# GTEx data (public)
echo "Downloading GTEx data..."
cd data/raw/gtex

if [ ! -f "GTEx_Analysis_2017-06-05_v8_RNASeQCv1.1.9_gene_tpm.gct.gz" ]; then
    echo "  - Downloading gene TPM values (~300 MB)..."
    wget -q --show-progress https://storage.googleapis.com/adult-gtex/bulk-gex/v8/rna-seq/GTEx_Analysis_2017-06-05_v8_RNASeQCv1.1.9_gene_tpm.gct.gz
    echo "  ✓ Gene TPM downloaded"
else
    echo "  ✓ Gene TPM already exists"
fi

if [ ! -f "GTEx_Analysis_v8_Annotations_SampleAttributesDS.txt" ]; then
    echo "  - Downloading sample annotations..."
    wget -q --show-progress https://storage.googleapis.com/adult-gtex/annotations/v8/metadata-files/GTEx_Analysis_v8_Annotations_SampleAttributesDS.txt
    echo "  ✓ Sample annotations downloaded"
else
    echo "  ✓ Sample annotations already exist"
fi

if [ ! -f "GTEx_Analysis_2017-06-05_v8_STARv2.5.3a_junctions.gct.gz" ]; then
    echo "  - Downloading junction counts (~2 GB, this may take a while)..."
    wget -q --show-progress https://storage.googleapis.com/adult-gtex/bulk-gex/v8/rna-seq/GTEx_Analysis_2017-06-05_v8_STARv2.5.3a_junctions.gct.gz
    echo "  ✓ Junction counts downloaded"
else
    echo "  ✓ Junction counts already exist"
fi

cd ../../..
echo "✓ GTEx data complete"
echo ""

# GENCODE annotations
echo "Downloading GENCODE annotations..."
cd data/raw/gencode

if [ ! -f "gencode.v26.annotation.gtf.gz" ]; then
    echo "  - Downloading GENCODE v26 annotations (~40 MB)..."
    wget -q --show-progress https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_26/gencode.v26.annotation.gtf.gz
    echo "  ✓ GENCODE downloaded"
else
    echo "  ✓ GENCODE already exists"
fi

cd ../../..
echo "✓ GENCODE data complete"
echo ""

echo "=========================================="
echo "Automated downloads complete!"
echo "=========================================="
echo ""
echo "MANUAL DOWNLOAD REQUIRED:"
echo "Tabula Sapiens must be downloaded manually from CellxGene:"
echo ""
echo "  1. Visit: https://cellxgene.cziscience.com/collections/e5f58829-1e9e-415e-9bf7-d9cae4b1e9e4"
echo "  2. Click 'Download' and select 'Download .h5ad'"
echo "  3. Save as: data/raw/tabula_sapiens/TabulaSapiens.h5ad"
echo ""
echo "Alternatively, you can use the CZI cellxgene-census API:"
echo "  pip install cellxgene-census"
echo "  See: https://chanzuckerberg.github.io/cellxgene-census/"
echo ""
echo "Data summary:"
echo "  ✓ GTEx gene TPM: data/raw/gtex/"
echo "  ✓ GTEx junctions: data/raw/gtex/"
echo "  ✓ GENCODE v26: data/raw/gencode/"
echo "  ⚠ Tabula Sapiens: Manual download needed"
echo ""
echo "Total downloaded: ~2.5 GB"
echo "Still needed: ~10 GB (Tabula Sapiens)"
echo ""
