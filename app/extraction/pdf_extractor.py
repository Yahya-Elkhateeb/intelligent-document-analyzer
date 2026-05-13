import fitz


def extract_text_from_pdf(pdf_file):
    """
    Extract text from a PDF file page by page.

    Args:
        pdf_file:
            Uploaded PDF file from Streamlit

    Returns:
        list:
            A list of dictionaries.
            Each dictionary contains:
            - page_number
            - text
    """

    extracted_pages = []

    # Open PDF document
    document = fitz.open(
        stream=pdf_file.read(),
        filetype="pdf"
    )

    # Loop through pages
    for page_number, page in enumerate(document, start=1):

        # Extract text from page
        text = page.get_text()

        # Store page information
        extracted_pages.append({
            "page_number": page_number,
            "text": text
        })

    return extracted_pages


from docx import Document


