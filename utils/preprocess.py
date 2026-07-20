import re
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Download required NLTK resources
nltk.download("punkt")
nltk.download("stopwords")
nltk.download("wordnet")

lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words("english"))


def preprocess_text(text):
    """
    Cleans and preprocesses user input.
    """

    # Convert text to lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    # Tokenize sentence
    tokens = word_tokenize(text)

    # Remove stop words and lemmatize
    cleaned_tokens = []

    for word in tokens:

        if word not in stop_words:

            word = lemmatizer.lemmatize(word)

            cleaned_tokens.append(word)

    return cleaned_tokens



if __name__ == "__main__":

    sentence = "Hello! I want to register for the internship."

    result = preprocess_text(sentence)

    print(result)