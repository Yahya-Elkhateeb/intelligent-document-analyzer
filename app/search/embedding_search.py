# Import embedding model
from sentence_transformers import SentenceTransformer

# Import cosine similarity
from sklearn.metrics.pairwise import cosine_similarity


# Load model once
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# Search function
def embedding_search(
    query,
    sentences,
    top_k=3
):

    # Convert query into embedding
    query_embedding = model.encode(
        [query]
    )

    # Convert document sentences
    sentence_embeddings = model.encode(
        sentences
    )

    # Similarity scores
    similarity_scores = cosine_similarity(
        query_embedding,
        sentence_embeddings
    )[0]

    # Store results
    results = []

    # Create result objects
    for index, score in enumerate(
        similarity_scores
    ):

        results.append({

            "sentence": sentences[index],

            "score": float(score)

        })

    # Sort results
    ranked_results = sorted(
        results,
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked_results[:top_k]