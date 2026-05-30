"""
preprocessor.py - Cleans and normalizes user input using NLTK.
"""

import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)


class Preprocessor:
    """
    Cleans and normalizes user input text before sending to the AI engine.

    Pipeline: lowercase -> remove punctuation -> tokenize -> remove stopwords -> stem
    """

    def __init__(self):
        self.stemmer = PorterStemmer()
        self.stop_words = set(stopwords.words("english"))

    def clean(self, text: str) -> str:
        """Lowercase and remove special characters."""
        text = text.lower().strip()
        text = re.sub(r"[^a-z0-9\s]", "", text)
        return text

    def tokenize(self, text: str) -> list[str]:
        """Split text into word tokens."""
        return word_tokenize(text)

    def remove_stopwords(self, tokens: list[str]) -> list[str]:
        """Remove common words that carry little meaning."""
        return [t for t in tokens if t not in self.stop_words]

    def stem(self, tokens: list[str]) -> list[str]:
        """Reduce words to their root form."""
        return [self.stemmer.stem(t) for t in tokens]

    def process(self, text: str) -> list[str]:
        """Full pipeline: clean -> tokenize -> remove stopwords -> stem."""
        cleaned = self.clean(text)
        tokens = self.tokenize(cleaned)
        tokens = self.remove_stopwords(tokens)
        tokens = self.stem(tokens)
        return tokens
