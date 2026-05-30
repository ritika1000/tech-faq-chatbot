"""
matcher.py - Matches user queries to the most relevant FAQ using keyword scoring.
"""

from preprocessor import Preprocessor
from faqs import FAQ_DATA


class Matcher:
    """
    Matches a preprocessed user query to the best FAQ answer.

    Strategy:
    - Preprocess all FAQ questions at startup (build an index)
    - For each user query, compute an overlap score against every FAQ
    - Return the FAQ with the highest score above a confidence threshold
    """

    CONFIDENCE_THRESHOLD = 1  # minimum matching stems required

    def __init__(self):
        self.preprocessor = Preprocessor()
        self.faq_index = self._build_index()

    def _build_index(self) -> list[dict]:
        """
        Preprocess all FAQ questions and store as a searchable index.
        Returns a list of dicts with keys: question, answer, stems.
        """
        index = []
        for question, answer in FAQ_DATA.items():
            stems = set(self.preprocessor.process(question))
            index.append({
                "question": question,
                "answer": answer,
                "stems": stems,
            })
        return index

    def match(self, user_input: str) -> tuple[str | None, str | None, int]:
        """
        Find the best matching FAQ for the given user input.

        Args:
            user_input: Raw text from the user.

        Returns:
            Tuple of (matched_question, answer, score).
            Returns (None, None, 0) if no match meets the threshold.
        """
        user_stems = set(self.preprocessor.process(user_input))

        best_score = 0
        best_match = None

        for entry in self.faq_index:
            score = len(user_stems & entry["stems"])
            if score > best_score:
                best_score = score
                best_match = entry

        if best_score >= self.CONFIDENCE_THRESHOLD and best_match:
            return best_match["question"], best_match["answer"], best_score

        return None, None, 0
