"""
ai_engine.py - Real-time answers using Groq API (100% FREE, no billing needed).

Groq runs Llama 3.1 8B Instant at extremely high speed with a generous free tier.

Free tier limits:
    - 30 requests per minute
    - 14,400 requests per day
Get your free API key at: https://console.groq.com  (sign up with Google)
"""

import os
from groq import Groq


class AIEngine:
    """
    Wraps the Groq API to answer tech questions using Llama 3.1 8B Instant.

    Groq is free, fast, and requires no billing or credit card.
    """

    MODEL = "llama-3.1-8b-instant"

    SYSTEM_PROMPT = (
        "You are a helpful Tech Chatbot. "
        "Answer only technology-related questions clearly and concisely. "
        "If the question is not about technology, politely say you can only help with tech topics. "
        "Keep answers under 150 words and beginner-friendly."
    )

    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise EnvironmentError(
                "GROQ_API_KEY environment variable not set.\n"
                "Get your FREE key at: https://console.groq.com\n"
                "Then run: set GROQ_API_KEY=your_key_here"
            )
        self.client = Groq(api_key=api_key)

    def answer(self, question: str) -> str:
        """
        Send a question to Groq (Llama 3.1 8B Instant) and return the answer.

        Args:
            question: The user's tech question.

        Returns:
            The model's answer as a plain string.
        """
        try:
            response = self.client.chat.completions.create(
                model=self.MODEL,
                messages=[
                    {"role": "system", "content": self.SYSTEM_PROMPT},
                    {"role": "user",   "content": question},
                ],
                max_tokens=300,
                temperature=0.7,
            )
            return response.choices[0].message.content.strip()

        except Exception as e:
            error = str(e).lower()
            if "api_key" in error or "auth" in error:
                return "Invalid API key. Please check your GROQ_API_KEY."
            elif "rate" in error or "quota" in error:
                return "Rate limit reached. Please wait a moment and try again."
            elif "connect" in error or "network" in error:
                return "Connection error. Please check your internet connection."
            else:
                return f"An error occurred: {str(e)}"
