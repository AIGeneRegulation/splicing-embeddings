# Data Directory

This directory contains all data files for the splicing-embeddings project.

## Directory Structure

```
data/
├── raw/                    # Original downloaded files
│   ├── tabula_sapiens/    # Single-cell reference atlas
│   ├── gtex/              # GTEx bulk RNA-seq data
│   └── gencode/           # Gene annotations
├── processed/             # Processed and cleaned data
└── embeddings/            # Generated tissue embeddings
```

## Required Datasets

### 1. Tabula Sapiens (Single-cell Reference)

**Purpose**: Source of single-cell data for generating tissue-level embeddings

**Download Options**:

#### Option A: Manual Download (Recommended)
1. Visit [CellxGene Data Portal](https://cellxgene.cziscience.com/collections/e5f58829-1e9e-415e-9bf7-d9cae4b1e9e4)
2. Click "Download" → Select "Download .h5ad"
3. Save to: `data/raw/tabula_sapiens/TabulaSapiens.h5ad`

#### Option B: Using cellxgene-census API
```python
pip install cellxgene-census
import cellxgene_census

# Download specific tissues
census = cellxgene_census.open_soma()
# See: https://chanzuckerberg.github.io/cellxgene-census/
```

**File Details**:
- **Size**: ~10 GB
- **Cells**: ~500,000 cells
- **Tissues**: 24 major human tissues
- **Format**: h5ad (AnnData)

---

### 2. GTEx v8 Data

**Purpose**: Bulk RNA-seq data for splicing analysis

**Download**: All GTEx files can be downloaded automatically using `./scripts/00_download_data.sh`

#### Required Files:

**A. Gene Expression**
- **File**: `GTEx_Analysis_2017-06-05_v8_RNASeQCv1.1.9_gene_tpm.gct.gz`
- **Size**: ~300 MB (compressed)
- **Content**: TPM values for all genes across ~17,000 samples
- **URL**: https://storage.googleapis.com/adult-gtex/bulk-gex/v8/rna-seq/

**B. Sample Metadata**
- **File**: `GTEx_Analysis_v8_Annotations_SampleAttributesDS.txt`
- **Size**: ~5 MB
- **Content**: Sample tissue annotations and metadata
- **URL**: https://storage.googleapis.com/adult-gtex/annotations/v8/metadata-files/

**C. Splice Junction Counts**
- **File**: `GTEx_Analysis_2017-06-05_v8_STARv2.5.3a_junctions.gct.gz`
- **Size**: ~2 GB (compressed)
- **Content**: Read counts for all splice junctions
- **URL**: https://storage.googleapis.com/adult-gtex/bulk-gex/v8/rna-seq/

#### Manual Download Commands:
```bash
cd data/raw/gtex

# Gene TPM
wget https://storage.googleapis.com/adult-gtex/bulk-gex/v8/rna-seq/GTEx_Analysis_2017-06-05_v8_RNASeQCv1.1.9_gene_tpm.gct.gz

# Sample metadata
wget https://storage.googleapis.com/adult-gtex/annotations/v8/metadata-files/GTEx_Analysis_v8_Annotations_SampleAttributesDS.txt

# Junction counts
wget https://storage.googleapis.com/adult-gtex/bulk-gex/v8/rna-seq/GTEx_Analysis_2017-06-05_v8_STARv2.5.3a_junctions.gct.gz
```

---

### 3. GENCODE Annotations

**Purpose**: Gene and transcript structure annotations

**Download**: Automatic via `./scripts/00_download_data.sh`

- **File**: `gencode.v26.annotation.gtf.gz`
- **Size**: ~40 MB (compressed)
- **Version**: v26 (matches GTEx v8)
- **Content**: Gene models, exon coordinates, transcript annotations

**Manual Download**:
```bash
cd data/raw/gencode
wget https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_26/gencode.v26.annotation.gtf.gz
```

---

## Quick Start

### Automated Download (GTEx + GENCODE)
```bash
./scripts/00_download_data.sh
```

This will download:
- ✓ GTEx gene expression
- ✓ GTEx sample metadata
- ✓ GTEx junction counts
- ✓ GENCODE annotations

### Manual Download (Tabula Sapiens)
1. Visit the CellxGene portal (link above)
2. Download the h5ad file
3. Place in `data/raw/tabula_sapiens/`

---

## Data Sizes Summary

| Dataset | Compressed | Uncompressed | Location |
|---------|-----------|--------------|----------|
| Tabula Sapiens | ~10 GB | ~10 GB | `tabula_sapiens/` |
| GTEx Gene TPM | ~300 MB | ~1.5 GB | `gtex/` |
| GTEx Junctions | ~2 GB | ~10 GB | `gtex/` |
| GTEx Metadata | ~5 MB | ~5 MB | `gtex/` |
| GENCODE | ~40 MB | ~200 MB | `gencode/` |
| **Total** | **~13 GB** | **~22 GB** | |

---

## Protected Data (Optional)

For variant effect prediction, you may want:

### GTEx Genotypes (Protected Access Required)

**Application**: [dbGaP](https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs000424.v8.p2)

**Files**:
- Whole genome sequences (WGS VCF files)
- Allows linking variants to splicing changes

**Processing Time**: 1-2 months for access approval

**Alternative**: Use public variant databases (ClinVar, gnomAD) for initial testing

---

## Verification

After downloading, verify your data structure:

```bash
tree data/raw -L 2
```

Expected output:
```
data/raw
├── gencode
│   └── gencode.v26.annotation.gtf.gz
├── gtex
│   ├── GTEx_Analysis_2017-06-05_v8_RNASeQCv1.1.9_gene_tpm.gct.gz
│   ├── GTEx_Analysis_2017-06-05_v8_STARv2.5.3a_junctions.gct.gz
│   └── GTEx_Analysis_v8_Annotations_SampleAttributesDS.txt
└── tabula_sapiens
    └── TabulaSapiens.h5ad
```

---

## Data Processing

Once data is downloaded:

1. **Generate embeddings**: `python scripts/02_generate_embeddings.py`
2. **Process GTEx**: `python scripts/03_process_gtex.py`
3. **Train model**: `python scripts/04_train_splicing_model.py`

---

## Citation

If you use these datasets, please cite:

**GTEx**:
```
GTEx Consortium. "The GTEx Consortium atlas of genetic regulatory effects 
across human tissues." Science 369.6509 (2020): 1318-1330.
```

**Tabula Sapiens**:
```
The Tabula Sapiens Consortium. "The Tabula Sapiens: A multiple-organ, 
single-cell transcriptomic atlas of humans." Science 376.6594 (2022): eabl4896.
```

**GENCODE**:
```
Frankish et al. "GENCODE reference annotation for the human and mouse genomes." 
Nucleic Acids Research 47.D1 (2019): D766-D773.
```

---

## Troubleshooting

**Issue**: wget not found
- **Mac**: `brew install wget`
- **Linux**: `apt-get install wget` or `yum install wget`

**Issue**: Download interrupted
- Resume with: `wget -c <URL>`

**Issue**: Not enough disk space
- Tabula Sapiens alone requires 10GB
- Full dataset needs ~25GB free space

**Issue**: Tabula Sapiens download slow
- Consider downloading overnight
- Or use a subset of tissues for prototyping

---

## Contact

For data-related issues, see:
- GTEx: https://gtexportal.org/home/
- Tabula Sapiens: https://tabula-sapiens-portal.ds.czbiohub.org/
