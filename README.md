# DNA Sequence Analyzer

A simple web app that analyzes a DNA sequence.

**Live app:** https://dna-analyzer-jbmougaafg7k62djncgeyz.streamlit.app

## What it does

Enter a DNA sequence made of A, C, G, and T. The app shows:

- Count of each nucleotide (A, C, G, T)
- GC content as a percentage
- RNA version (T replaced with U)
- Reverse complement
- A simple GC category (Low, Medium, or High)

## How GC content is calculated

GC content = (number of G + number of C) / total length × 100

Example: `ATGCGT` has 3 G/C bases out of 6, so GC content is 50.00%.

## Tech used

- Python
- Streamlit (web interface)
- GitHub and Streamlit Community Cloud (deployment)

## Run it locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Notes

- The GC categories are demo thresholds, not real reference data.
- This tool is for learning and does not give medical or diagnostic results.
 ## Author

- Pooja Murugan, Bioinformatics and Python Developer

## Author

Pooja Murugan, Bioinformatics and Python Developer
