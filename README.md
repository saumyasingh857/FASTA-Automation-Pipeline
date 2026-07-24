# FASTA Processing Automation Pipeline

## Project Overview

This project is a Python-based bioinformatics automation pipeline for processing DNA sequences stored in FASTA format.

The pipeline automatically validates DNA sequences, calculates sequence statistics, translates DNA into protein, generates reverse complements, and exports the results into CSV and summary reports.

---

## Features

- Read FASTA files using BioPython
- Validate DNA sequences
- Calculate GC content
- Count A, T, G, C and N nucleotides
- Translate DNA to Protein
- Generate Reverse Complement
- Export results to CSV
- Generate summary report
- Generate log file

---

## Project Structure

FASTA_Automation_pipeline/
├── input/
├── output/
├── src/
├── requirements.txt
└── README.md

---

## Requirements

- Python 3
- BioPython

Install dependencies:

pip install biopython

---

## Run the Pipeline

python3 src/pipeline.py

---

## Output Files

report.csv

Contains:

- Sequence ID
- Length
- GC Content
- Nucleotide Counts
- Protein Sequence
- Reverse Complement
- Validation Status

summary.txt

Contains:

- Total sequences
- Valid sequences
- Invalid sequences
- Average GC content

pipeline.log

Contains execution logs.

---

## Author

Saumya Singh
B.Sc. Biotechnology
Aspiring Bioinformatics & Genomics Analyst
