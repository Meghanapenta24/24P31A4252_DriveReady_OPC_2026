# Day 1 – BookNest AI Bookstore Assistant

## Objective
Build a basic AI-powered bookstore assistant using the Groq API and an LLM. Explore temperature, hallucination, conversation memory, token usage and business-specific chatbot development.

## Task 1 – Temperature
- Generate BookNest taglines using temperature 0.2.
- Generate BookNest taglines using temperature 1.2.
- Compare the responses.
- Understand the difference between focused and creative responses.

## Task 2 – Hallucination
- Test the chatbot with business facts.
- Ask questions about unavailable delivery information.
- Repeat without providing business facts.
- Compare the responses and understand AI hallucinations.

## Task 3 – Conversation Memory
- Ask the chatbot to remember a customer's name.
- Make a separate API call and ask for the name.
- Repeat by including both messages in the same conversation history.
- Understand how conversation memory works.

## Task 4 – Token Comparison
- Ask the same type of book-related question in English and Telugu.
- Compare prompt tokens, completion tokens and total tokens.
- Understand token usage and API costs.

## Task 5 – BookNest Business Chatbot
Create an AI assistant for BookNest bookstore.

Business facts:
- BookNest is located in Rajahmundry.
- Python Basics – ₹450.
- Java Fundamentals – ₹500.
- The Alchemist – ₹350.
- Atomic Habits – ₹550.
- The assistant helps customers with book-related enquiries.

Business rules:
- Never invent book prices or stock availability.
- Do not invent delivery information.
- Refer customers to the owner when information is unavailable.

## Technologies Used
- Python
- Google Colab
- Groq API
- OpenAI Python Library
- Large Language Model (LLM)

## How to Run
1. Open Google Colab.
2. Add `GROQ_API_KEY` to Colab Secrets.
3. Install the OpenAI Python library.
4. Run the Day-1 task code.
5. Observe the output of all five tasks.

## Learning Outcomes
- Understand temperature settings.
- Identify hallucinations.
- Understand conversation memory.
- Compare token usage.
- Build a business-specific AI chatbot.
