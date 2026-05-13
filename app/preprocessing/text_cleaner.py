# Import punctuation list
import string

# Import word tokenizer
from nltk.tokenize import word_tokenize

# Import stopwords list
from nltk.corpus import stopwords


# Load English stopwords
STOP_WORDS = set(stopwords.words("english"))


# Function to clean text
# Import punctuation list
import string

# Import word tokenizer
from nltk.tokenize import word_tokenize

# Import stopwords list
from nltk.corpus import stopwords


# Load English stopwords
STOP_WORDS = set(stopwords.words("english"))


# Function to clean text
def clean_text(text, join_words=False):

    # Convert text to lowercase
    text = text.lower()

    # Tokenize text into words
    words = word_tokenize(text)

    # Store cleaned words
    cleaned_words = []

    # Loop through words
    for word in words:

        # Remove punctuation
        if word in string.punctuation:
            continue

        # Remove stopwords
        if word in STOP_WORDS:
            continue

        # Add cleaned word
        cleaned_words.append(word)

    # Return string version if requested
    if join_words:

        return " ".join(cleaned_words)

    # Otherwise return token list
    return cleaned_words