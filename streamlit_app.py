import streamlit as st

from app.extraction.pdf_extractor import extract_text_from_pdf
from app.extraction.docx_extractor import extract_text_from_docx

from app.summarization.frequency_summarizer import generate_frequency_summary

from app.search.tfidf_search import search_document
from app.preprocessing.sentence_tokenizer import split_into_sentences

from app.structure.heading_extractor import extract_headings

from app.summarization.textrank_summarizer import (generate_textrank_summary)

from app.search.embedding_search import embedding_search

# Page title
st.title("Intelligent Document Analyzer")

# Description
st.write("Upload a PDF or DOCX document.")

# File uploader
uploaded_file = st.file_uploader(
    "Choose a file",
    type=["pdf", "docx"]
)

# Check if file uploaded
if uploaded_file is not None:

    st.success(f"Uploaded file: {uploaded_file.name}")

    # -------------------- PDF --------------------

    if uploaded_file.name.endswith(".pdf"):

        extracted_pages = extract_text_from_pdf(
            uploaded_file
        )

        # Combine all PDF pages into one text
        full_text = ""

        for page in extracted_pages:

            full_text += page["text"] + " "

    # -------------------- DOCX --------------------

    elif uploaded_file.name.endswith(".docx"):

        full_text = extract_text_from_docx(
            uploaded_file
        )

    # -------------------- Shared NLP Pipeline --------------------

    # Split text into sentences
    sentences = split_into_sentences(
        full_text
    )

    # Extract headings
    headings = extract_headings(
        full_text
    )

    # Summarization method selector
    summary_method = st.selectbox(
        "Choose Summarization Method",
        [
            "Frequency-Based",
            "TextRank"
        ]
    )

    # Generate summary
    if summary_method == "Frequency-Based":

        summary = generate_frequency_summary(
            full_text
        )

    else:

        summary = generate_textrank_summary(
            full_text
        )

    # -------------------- Tabs --------------------

    summary_tab, search_tab, structure_tab = st.tabs(
        [
            "Summary",
            "Semantic Search",
            "Document Structure"
        ]
    )

    # -------------------- Summary Tab --------------------

    with summary_tab:

        st.subheader("Document Summary")

        st.write(summary)

    # -------------------- Search Tab --------------------

    with search_tab:

        st.subheader("Semantic Search")

        # Search method selector
        search_method = st.selectbox(
            "Choose Search Method",
            [
                "TF-IDF",
                "Embeddings"
            ]
        )

        # Query input
        query = st.text_input(
            "Enter your search query"
        )

        if query:

            # Choose retrieval engine
            if search_method == "TF-IDF":

                results = search_document(
                    query,
                    sentences
                )

            else:

                results = embedding_search(
                    query,
                    sentences
                )

            # Display results
            for result in results:
                st.write(
                    f"Score: {result['score']:.4f}"
                )

                st.write(
                    result["sentence"]
                )

                st.divider()

    # -------------------- Structure Tab --------------------

    with structure_tab:

        st.subheader("Document Structure")

        for heading in headings:

            st.write(f"• {heading}")

    # -------------------- Full Text --------------------

    with st.expander(
        "View Full Extracted Text"
    ):

        st.write(full_text)