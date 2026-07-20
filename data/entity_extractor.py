import re
import spacy

nlp = spacy.load("en_core_web_sm")


def extract_name(text):
    """
    Extract name using Regex first.
    If Regex fails, use spaCy.
    """

    # Regex patterns
    patterns = [
        r"my name is ([A-Za-z ]+)",
        r"i am ([A-Za-z ]+)",
        r"i'm ([A-Za-z ]+)"
    ]

    for pattern in patterns:

        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return match.group(1).strip()

    # Fallback to spaCy
    doc = nlp(text)

    for entity in doc.ents:

        if entity.label_ == "PERSON":
            return entity.text

    return None


def extract_email(text):
    """
    Extract email using Regular Expressions.
    """
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}'

    match = re.search(pattern, text)

    if match:
        return match.group()

    return None


def extract_phone(text):
    """
    Extract 10-digit phone number.
    """
    pattern = r'\b\d{10}\b'

    match = re.search(pattern, text)

    if match:
        return match.group()

    return None


if __name__ == "__main__":

    text = """
    Hello!
    My name is Priyanshi Trehan.
    My email is priyanshi@gmail.com.
    My phone number is 9876543210.
    """

    print("Name :", extract_name(text))
    print("Email :", extract_email(text))
    print("Phone :", extract_phone(text))