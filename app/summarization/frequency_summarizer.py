# Import Counter for word frequency counting
from collections import Counter

# Import sentence splitter
from app.preprocessing.sentence_tokenizer import split_into_sentences

# Import text cleaner
from app.preprocessing.text_cleaner import clean_text


# Function to generate summary
def generate_frequency_summary(text, summary_ratio=0.2):

    # Split document into sentences
    sentences = split_into_sentences(text)

    # Clean full text into words
    cleaned_words = clean_text(text)

    # Count word frequencies
    word_frequencies = Counter(cleaned_words)

    # Dictionary to store sentence scores
    sentence_scores = {}

    # Loop through each sentence
    for sentence in sentences:

        # Clean sentence into words
        sentence_words = clean_text(sentence)

        # Initial sentence score
        score = 0

        # Add frequency score for each word
        for word in sentence_words:

            score += word_frequencies[word]

        # Store sentence score
        sentence_scores[sentence] = score

    # Sort sentences by score (highest first)
    ranked_sentences = sorted(
        sentence_scores,
        key=sentence_scores.get,
        reverse=True
    )

    # Calculate summary length
    summary_length = max(
        1,
        int(len(sentences) * summary_ratio)
    )

    # Select top-ranked sentences
    summary_sentences = ranked_sentences[:summary_length]

    # Combine summary sentences into final summary
    summary = " ".join(summary_sentences)

    # Return summary
    return summary