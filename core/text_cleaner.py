import re

def clean_text(text: str) -> str:
    """
    Cleans and normalizes text for NLP processing.
    """

    # Lowercase
    text = text.lower()

    # Replace newlines and tabs with space
    text = text.replace("\n", " ").replace("\t", " ")

    # Remove special characters (keep letters, numbers, spaces)
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # Remove multiple spaces
    text = re.sub(r"\s+", " ", text)

    # Strip leading/trailing spaces
    text = text.strip()

    return text
