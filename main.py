"""
main.py - Entry point for the Tech Chatbot.

Setup:
    1. Get your FREE Gemini API key at https://aistudio.google.com/apikey
    2. export GEMINI_API_KEY=your_key_here
    3. python main.py
"""

from chatbot import Chatbot


def main():
    print("=" * 55)
    print("   Tech Chatbot — Groq AI + Llama 3 (FREE)")
    print("=" * 55)
    print("Real-time answers powered by Groq (Llama 3)\n")

    try:
        bot = Chatbot()
    except EnvironmentError as e:
        print(f"\nSetup Error: {e}")
        return

    # Welcome message
    print(f"Bot: {bot.respond('hello')}\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            response = bot.respond(user_input)
            print(f"\nBot: {response}\n")

            if user_input.lower() in bot.FAREWELLS:
                break

        except KeyboardInterrupt:
            print("\n\nBot: Session ended. Goodbye! 🚀")
            break


if __name__ == "__main__":
    main()
