# Import regex library
import re


# Function to detect headings
def extract_headings(text):

    # Split text into lines
    lines = text.split("\n")

    # Store detected headings
    headings = []

    # Loop through lines
    for line in lines:

        # Remove extra spaces
        cleaned_line = line.strip()

        # Skip empty lines
        if not cleaned_line:
            continue

        # Count words
        word_count = len(cleaned_line.split())

        # Rule 1:
        # Ignore very long lines
        if word_count > 10:
            continue

        # Rule 2:
        # Detect numbered headings
        numbered_heading = re.match(
            r"^\d+(\.\d+)*\s+",
            cleaned_line
        )

        # Rule 3:
        # Detect ALL CAPS headings
        is_uppercase = cleaned_line.isupper()

        # Rule 4:
        # Detect Title Case headings
        is_title_case = cleaned_line.istitle()

        # If any heading rule matches
        if (
            numbered_heading
            or is_uppercase
            or is_title_case
        ):

            headings.append(cleaned_line)

    # Remove duplicates
    unique_headings = list(dict.fromkeys(headings))

    # Return headings
    return unique_headings