import os

def parse_document(file_path: str) -> str:
    """
    Reads the uploaded file and returns all text as a single string.
    Supports: PDF, DOCX, TXT
    """
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return parse_pdf(file_path)
    elif ext == ".docx":
        return parse_docx(file_path)
    elif ext == ".txt":
        return parse_txt(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")


def parse_pdf(file_path: str) -> str:
    """
    Uses PyMuPDF (fitz) to extract text from each page.
    Joins all pages into one string.
    """
    import fitz  # PyMuPDF
    doc = fitz.open(file_path)
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    doc.close()
    return full_text.strip()


def parse_docx(file_path: str) -> str:
    """
    Uses python-docx to extract text from all paragraphs.
    """
    from docx import Document
    doc = Document(file_path)
    paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
    return "\n".join(paragraphs).strip()


def parse_txt(file_path: str) -> str:
    """
    Reads plain text file directly.
    """
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read().strip()
