from docx import Document

def extract_text_from_docx(docx_file):
    """
    Extract text from DOCX file.

    Args:
        docx_file:
            Uploaded DOCX file

    Returns:
        str:
            Full extracted text
    """

    # Open DOCX document
    document = Document(docx_file)

    # Store paragraphs
    paragraphs = []

    # Loop through document paragraphs
    for paragraph in document.paragraphs:

        # Ignore empty paragraphs
        if paragraph.text.strip():

            paragraphs.append(paragraph.text)

    # Combine all paragraphs into one text
    return "\n".join(paragraphs)