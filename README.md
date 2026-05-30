# Tech Chatbot 🤖

A Python-based chatbot that answers technology questions in **real time** using the **Groq API** (free tier) with **Groq-powered real-time AI responses** — delivering fast, accurate answers powered by Llama 3.1 8B Instant.

---

## Features

- **100% Free** — uses Groq + Llama 3 free tier with fast real-time responses
- **Real-time answers** — Groq-powered ultra-fast Llama 3.1 8B Instant inference
- **Any tech question** — Python, frameworks, tools, programming concepts, latest tech news
- **NLP preprocessing** — NLTK pipeline for input cleaning and tokenization
- **Clean OOP architecture** — modular, maintainable, well-documented classes
- **Unit tested** — pytest with mocked API for fast offline testing
- **Conversation history** — full session logging

---

## Project Structure

```
tech-faq-chatbot/
├── main.py            # Entry point — run this to start the chatbot
├── chatbot.py         # Chatbot class — manages conversation session
├── ai_engine.py       # AIEngine class — Groq API with Llama 3.1 8B Instant
├── preprocessor.py    # Preprocessor class — NLTK text cleaning pipeline
├── test_chatbot.py    # Unit tests using pytest (mocked API)
├── requirements.txt   # Python dependencies
├── .env.example       # API key template
└── .gitignore
```

---

## Setup & Usage

**1. Get your FREE Groq API key**
Go to [https://console.groq.com](https://console.groq.com) and create a free key.

**2. Clone the repository**
```bash
git clone https://github.com/your-username/tech-faq-chatbot.git
cd tech-faq-chatbot
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set your API key**
```bash
set GROQ_API_KEY=your_key_here
```

**5. Run the chatbot**
```bash
python main.py
```

**6. Run tests**
```bash
python -m pytest test_chatbot.py -v
```

---

## Example

```
You: What is the latest version of Python?

Bot: Generating real-time AI response... ⏳

Bot: As of 2025, the latest stable release of Python is 3.13.2,
     released in February 2025. Key highlights include an improved
     interactive interpreter (REPL), better error messages, and
     experimental free-threaded mode (PEP 703). Download it at
     python.org/downloads.

You: bye

Bot: Goodbye! Happy coding! 🚀
```

---

## Architecture

```
User Input
    │
    ▼
Preprocessor (NLTK)       ← clean, tokenize, remove stopwords, stem
    │
    ▼
Chatbot                   ← greeting/farewell detection, history logging
    │
    ▼
AIEngine                  ← Llama 3.1 8B Instant + Groq-powered real-time AI responses
    │
    ▼
Real-time Answer
```

---

## Free Tier Limits (Groq API)

| Limit              | Value              |
|-------------------|--------------------|
| Requests/minute   | 30                 |
| Requests/day      | 14,400              |
| Tokens/minute     | 131,072           |
| Cost              | ₹0 / $0 (Free)    |

---

## Tech Stack

| Component       | Technology                      |
|----------------|---------------------------------|
| Language        | Python 3.10+                    |
| AI / LLM        | Llama 3.1 8B Instant (Free)  |
| API             | Groq API (Free)                 |
| NLP             | NLTK                            |
| Architecture    | OOP (3 core classes)            |
| Testing         | pytest + unittest.mock          |
| Version Control | Git / GitHub                    |

---

## Author

**Ritika Goyal**
[GitHub](https://github.com/ritika1000) | [LinkedIn](https://linkedin.com/in/ritika-goyal-7b591a229)
