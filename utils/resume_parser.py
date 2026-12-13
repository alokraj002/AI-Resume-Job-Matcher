# ==========================================
# AI RESUME AND JOB MATCHER
# Module: PDF Resume Parser
# ==========================================

import fitz
from pathlib import Path


def extract_text_from_pdf(pdf_path):

    pdf_path = Path(pdf_path)

    # Check whether file exists

    if not pdf_path.exists():

        raise FileNotFoundError("PDF file not found.")

    # Check file extension

    if pdf_path.suffix.lower() != ".pdf":

        raise ValueError("Please provide a PDF file.")

    extracted_text = []

    # Open PDF

    with fitz.open(pdf_path) as document:

        for page in document:

            page_text = page.get_text()

            extracted_text.append(page_text)

    # Combine all pages

    full_text = "\n".join(extracted_text)

    if not full_text.strip():

        raise ValueError(
            "No readable text found. "
            "This PDF may be scanned."
        )

    return full_text.strip()