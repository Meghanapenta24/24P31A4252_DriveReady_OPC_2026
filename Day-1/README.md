# Day 1 – BookNest AI Bookstore Assistant

## Task
Build a Python-based AI chatbot that helps customers at BookNest find books, get recommendations, ask about prices and availability, and receive assistance with book-related enquiries and order requests.

## Implementation
The chatbot uses the Groq API and an LLM (`openai/gpt-oss-120b`) to understand customer queries and generate bookstore-related responses.

It provides book information from the BookNest catalog, including:
- Python Basics – ₹450
- Java Fundamentals – ₹500
- The Alchemist – ₹350
- Atomic Habits – ₹550
- Rich Dad Poor Dad – ₹400
- Think Like a Programmer – ₹600
- Wings of Fire – ₹300
- Deep Work – ₹450
- The Psychology of Money – ₹500
- Harry Potter and the Philosopher's Stone – ₹650

The chatbot uses a system prompt to define its role and instructions. It answers customer questions, recommends books based on interests, provides available price and stock information, and assists with order requests.

The chatbot maintains conversation history and handles API rate-limit and connection errors. It continues accepting questions until the user enters `exit`, `bye`, or `quit`.

## How to Run
1. Install the required OpenAI Python library.
2. Set the Groq API key as an environment variable.
3. Run the Python program in Google Colab.
4. Enter bookstore-related questions.
5. Type `exit` to stop the chatbot.

## Technologies Used
- Python
- Google Colab
- Groq API
- OpenAI Python Library
- Large Language Model (LLM)
