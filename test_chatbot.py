"""
test_chatbot.py - Unit tests for the Tech Chatbot.

Run with:
    python -m pytest test_chatbot.py -v

Note: AIEngine is mocked so tests run offline without a real API key.
"""

import pytest
from unittest.mock import MagicMock, patch
from preprocessor import Preprocessor
from chatbot import Chatbot


# ── Preprocessor Tests ────────────────────────────────────────────────────────

class TestPreprocessor:

    def setup_method(self):
        self.pp = Preprocessor()

    def test_clean_lowercases(self):
        assert self.pp.clean("PYTHON") == "python"

    def test_clean_removes_punctuation(self):
        assert self.pp.clean("What is Python?!") == "what is python"

    def test_tokenize_splits_words(self):
        tokens = self.pp.tokenize("what is python")
        assert "python" in tokens

    def test_remove_stopwords_filters_common_words(self):
        tokens = ["what", "is", "python"]
        result = self.pp.remove_stopwords(tokens)
        assert "is" not in result

    def test_process_returns_list(self):
        result = self.pp.process("What is Python programming?")
        assert isinstance(result, list)
        assert len(result) > 0


# ── Chatbot Tests (mocked AIEngine) ──────────────────────────────────────────

class TestChatbot:

    def setup_method(self):
        """Patch AIEngine so tests don't call the real Gemini API."""
        self.bot = Chatbot.__new__(Chatbot)
        self.bot.preprocessor = Preprocessor()
        self.bot.history = []
        self.mock_engine = MagicMock()
        self.mock_engine.answer.return_value = "Mocked Gemini response."
        self.bot.engine = self.mock_engine

    def test_greeting_response(self):
        response = self.bot.respond("hello")
        assert "Tech Chatbot" in response or "Hello" in response

    def test_farewell_response(self):
        response = self.bot.respond("bye")
        assert "Goodbye" in response

    def test_empty_input(self):
        response = self.bot.respond("")
        assert "Please" in response

    def test_tech_question_calls_engine(self):
        self.bot.respond("What is Python?")
        self.mock_engine.answer.assert_called_once_with("What is Python?")

    def test_history_is_logged(self):
        self.bot.respond("What is Git?")
        history = self.bot.get_history()
        assert len(history) == 2
        assert history[0]["role"] == "user"
        assert history[1]["role"] == "bot"

    def test_greeting_does_not_call_engine(self):
        self.bot.respond("hi")
        self.mock_engine.answer.assert_not_called()

    def test_farewell_does_not_call_engine(self):
        self.bot.respond("bye")
        self.mock_engine.answer.assert_not_called()
