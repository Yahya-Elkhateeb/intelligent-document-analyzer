# Import sentence tokenizer
from nltk.tokenize import sent_tokenize


# Function to split text into sentences
def split_into_sentences(text):

    # Use NLTK sentence tokenizer
    sentences = sent_tokenize(text)

    # Return sentence list
    return sentences