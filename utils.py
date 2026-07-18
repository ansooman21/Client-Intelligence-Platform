from docx import Document


def read_docx(file):
    """
    Read uploaded DOCX file and return plain text.
    """

    doc = Document(file)

    paragraphs = []

    for para in doc.paragraphs:
        text = para.text.strip()

        if text:
            paragraphs.append(text)

    return "\n".join(paragraphs)


def read_txt(file):
    """
    Read uploaded TXT file.
    """

    return file.read().decode("utf-8")