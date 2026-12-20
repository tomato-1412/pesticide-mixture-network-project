#!/usr/bin/env python3
"""Convert DOCX to PDF using docx2pdf."""

import os
import sys
from docx2pdf import convert

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    docx_path = os.path.join(base_dir, "selected_mixture_decision_report.docx")
    pdf_path = os.path.join(base_dir, "selected_mixture_decision_report.pdf")
    
    print(f"DOCX: {docx_path}")
    print(f"PDF: {pdf_path}")
    
    if not os.path.exists(docx_path):
        print(f"ERROR: DOCX not found")
        sys.exit(1)
    
    # Convert using docx2pdf
    convert(docx_path, pdf_path)
    print(f"PDF created: {pdf_path}")
