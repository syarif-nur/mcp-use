import pdfplumber
from typing import BinaryIO

def extract_pdf_text(file: BinaryIO) -> str:
    """
    Extract all text from a PDF file.
    Args:
        file (BinaryIO): PDF file object
    Returns:
        str: Extracted text
    """
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

