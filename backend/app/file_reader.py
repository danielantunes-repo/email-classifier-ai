def read_txt(content: bytes) -> str:
    return content.decode("utf-8").strip()

def read_pdf(content: bytes) -> str:
    import fitz 
    doc = fitz.open(stream=content, filetype="pdf")
    return "\n".join(page.get_text() for page in doc).strip()
