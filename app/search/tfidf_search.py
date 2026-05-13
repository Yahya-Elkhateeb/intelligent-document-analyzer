# Import TF-IDF vectorizer
from sklearn.feature_extraction.text import TfidfVectorizer

# Import clean_text function()
from app.preprocessing.text_cleaner import clean_text

# Import cosine similarity function
from sklearn.metrics.pairwise import cosine_similarity


# Function to search document sentences
def search_document(query, sentences, top_k=3):

    # Create TF-IDF vectorizer
    vectorizer = TfidfVectorizer()

    # Combine query + document sentences
    # Clean query
    cleaned_query = clean_text(query, join_words=True)

    # Clean document sentences
    cleaned_sentences = []

    for sentence in sentences:
        cleaned_sentence = clean_text(
            sentence,
            join_words=True
        )

        cleaned_sentences.append(cleaned_sentence)

    # Combine cleaned query + cleaned sentences
    all_text = [cleaned_query] + cleaned_sentences

    # Convert text into TF-IDF vectors
    tfidf_matrix = vectorizer.fit_transform(all_text)

    # Query vector
    query_vector = tfidf_matrix[0]

    # Sentence vectors
    sentence_vectors = tfidf_matrix[1:]

    # Compute similarity scores
    similarity_scores = cosine_similarity(
        query_vector,
        sentence_vectors
    )[0]

    # Store search results
    results = []

    # Loop through scores
    for index, score in enumerate(similarity_scores):

        results.append({

            # Original sentence
            "sentence": sentences[index],

            # Similarity score
            "score": float(score)
        })

    # Sort results by score descending
    ranked_results = sorted(
        results,
        key=lambda x: x["score"],
        reverse=True
    )

    # Return top results
    return ranked_results[:top_k]