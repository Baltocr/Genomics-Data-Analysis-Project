# Genomics-Data-Analysis-Project

>  This project is part of my portfolio in **Bioinformatics / Computational Biology**.  
> It demonstrates my ability to integrate **biochemistry knowledge with programming and data analysis** using Python, reproducible coding practices, and clear scientific documentation.

## Overview
Parses FASTA sequences, computes length and GC%, and plots distributions.

## Methods

- Input: FASTA file
- Tools: Biopython, pandas, matplotlib
- Output: CSV summary and plots (sequence length distribution, GC%)

## Results

See `results/` for:
- `gc_metrics.csv`
- `length_distribution.png`
- `gc_percent.png`

## How to Run

1. Create and activate a virtual environment:
   ```zsh
   python3 -m venv .venv
   source .venv/bin/activate
2. Install dependencies: 
    ```zsh
    pip install -r requirements.txt
3. Run the analysis: 
    ```zsh
    python scripts/gc_content.py data/example.fasta
4. Environment check (optional)
    ```zsh 
    python check_env.py

