"""
chatbot.py - Core Chatbot class managing the conversation session.
"""

from preprocessor import Preprocessor
from ai_engine import AIEngine


class Chatbot:
    """
    Manages a conversation session with the user.

    Responsibilities:
    - Greeting and farewell detection
    - Input validation
    - Delegating tech questions to AIEngine for real-time answers
    - Tracking full conversation history
    """

    GREETINGS = {"hi", "hello", "hey", "hii", "greetings"}
    FAREWELLS  = {"bye", "exit", "quit", "goodbye", "later"}

    GREETING_RESPONSE = (
        "Hello! 👋 I'm the Tech Chatbot powered by Groq + Llama 3.1 8B Instant.\n"
        "Ask me anything about Python, programming, tools, frameworks, or the latest in tech!\n"
        "Type 'bye' to exit."
    )

    FAREWELL_RESPONSE = "Goodbye! Happy coding! 🚀"

    def __init__(self):
        self.preprocessor = Preprocessor()
        self.engine = AIEngine()
        self.history: list[dict] = []

    def _log(self, role: str, message: str):
        """Append a turn to conversation history."""
        self.history.append({"role": role, "message": message})

    def _is_greeting(self, text: str) -> bool:
        return text.strip().lower() in self.GREETINGS

    def _is_farewell(self, text: str) -> bool:
        return text.strip().lower() in self.FAREWELLS

    def respond(self, user_input: str) -> str:
        """
        Process user input and return an appropriate response.

        Flow:
        1. Check for greeting / farewell
        2. Preprocess input (for logging/analysis)
        3. Send to AIEngine for real-time answer
        4. Log and return response

        Args:
            user_input: Raw string from the user.

        Returns:
            Bot's response as a string.
        """
        self._log("user", user_input)

        if not user_input.strip():
            response = "Please type a question!"

        elif self._is_greeting(user_input):
            response = self.GREETING_RESPONSE

        elif self._is_farewell(user_input):
            response = self.FAREWELL_RESPONSE

        else:
            # Preprocess for internal logging (raw input is sent to the LLM)
            _ = self.preprocessor.process(user_input)
            print("Generating real-time AI response... ⏳")
            response = self.engine.answer(user_input)

        self._log("bot", response)
        return response

    def get_history(self) -> list[dict]:
        """Return the full conversation history."""
        return self.history
