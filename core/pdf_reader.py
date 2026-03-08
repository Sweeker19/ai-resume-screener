from pypdf import PdfReader
from pathlib import Path

def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extracts all text from a PDF file and returns it as a single string.
    """

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"File not found: {pdf_path}")

    reader = PdfReader(pdf_path)

    full_text = ""

    for page_number, page in enumerate(reader.pages):
        page_text = page.extract_text()

        if page_text:
            full_text += f"\n--- Page {page_number + 1} ---\n"
            full_text += page_text

    return full_text
