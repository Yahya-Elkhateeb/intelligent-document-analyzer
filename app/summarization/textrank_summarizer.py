# Import NetworkX graph library
import networkx as nx

# Import TF-IDF vectorizer
from sklearn.feature_extraction.text import TfidfVectorizer

# Import cosine similarity
from sklearn.metrics.pairwise import cosine_similarity

# Import sentence splitter
from app.preprocessing.sentence_tokenizer import split_into_sentences

# Import cleaner
from app.preprocessing.text_cleaner import clean_text


# Function to generate TextRank summary
def generate_textrank_summary(
    text,
    summary_ratio=0.2
):

    # Split document into sentences
    sentences = split_into_sentences(text)

    # Clean sentences
    cleaned_sentences = []

    for sentence in sentences:

        cleaned_sentence = clean_text(
            sentence,
            join_words=True
        )

        cleaned_sentences.append(cleaned_sentence)

    # Create TF-IDF vectors
    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(
        cleaned_sentences
    )

    # Compute sentence similarity matrix
    similarity_matrix = cosine_similarity(
        tfidf_matrix
    )

    # Create graph from similarity matrix
    graph = nx.from_numpy_array(
        similarity_matrix
    )

    # Rank sentences using PageRank
    scores = nx.pagerank(graph)

    # Store sentence-score pairs
    ranked_sentences = []

    # Loop through sentence scores
    for index, score in scores.items():

        ranked_sentences.append({

            "sentence": sentences[index],
            "score": score
        })

    # Sort sentences by score descending
    ranked_sentences = sorted(
        ranked_sentences,
        key=lambda x: x["score"],
        reverse=True
    )

    # Calculate summary length
    summary_length = max(
        1,
        int(len(sentences) * summary_ratio)
    )

    # Select top-ranked sentences
    top_sentences = ranked_sentences[
        :summary_length
    ]

    # Extract only sentence text
    summary_sentences = []

    for item in top_sentences:

        summary_sentences.append(
            item["sentence"]
        )

    # Combine summary
    summary = " ".join(summary_sentences)

    # Return summary
    return summary