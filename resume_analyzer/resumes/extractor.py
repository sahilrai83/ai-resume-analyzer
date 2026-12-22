"""Plain-text extraction from PDF and DOCX files."""


def extract_pdf_text(source):
    import fitz
    with fitz.open(stream=source.read(), filetype="pdf") as doc:
        return "\n".join(page.get_text() for page in doc)


def extract_docx_text(source):
    from docx import Document
    doc = Document(source)
    lines = [p.text for p in doc.paragraphs]
    for table in doc.tables:  # many resume templates are laid out in tables
        for row in table.rows:
            lines.extend(dict.fromkeys(c.text for c in row.cells))
    return "\n".join(lines)


def extract_text(uploaded, name):
    uploaded.seek(0)
    func = extract_pdf_text if name.lower().endswith(".pdf") else extract_docx_text
    text = func(uploaded).replace("\x00", "").strip()
    uploaded.seek(0)
    return text
