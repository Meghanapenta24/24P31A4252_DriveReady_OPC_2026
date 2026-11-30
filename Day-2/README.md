# Day 2 – BookNest AI Bookstore Assistant

## Task
Improve the BookNest AI chatbot by learning prompt engineering, conversation memory, JSON handling, and important Python concepts.

## Implementation
Day 2 focuses on making the BookNest AI chatbot more useful and reliable by improving the way it communicates with customers.

The following concepts are covered:

- **Messages and Roles:** Understanding system, user, and assistant messages.
- **System Prompt:** Defining the chatbot's role, bookstore facts, rules, and response format.
- **Few-shot Prompting:** Using example customer questions and answers to guide the chatbot.
- **JSON Handling:** Converting the BookNest book catalog into JSON format and Python dictionaries.
- **Conversation Memory:** Maintaining chat history so the chatbot can remember previous customer messages.
- **Python Dictionaries:** Storing book names and prices using key-value pairs.
- **Functions and Type Hints:** Creating reusable functions with clear inputs and outputs.
- **Decorators:** Logging function calls using a Python decorator.
- **Exception Handling:** Handling API rate-limit and connection errors without stopping the chatbot.

The chatbot provides book information, answers customer questions, and calculates book prices based on the selected title and quantity.

## How to Run
1. Open Google Colab.
2. Install the required OpenAI Python library.
3. Add the Groq API key to Colab Secrets.
4. Execute the Python code cells.
5. Test the chatbot with different bookstore-related questions.
6. Type `exit`, `bye`, or `quit` to stop the chatbot.

## Technologies Used
- Python
- Google Colab
- Groq API
- OpenAI Python Library
- JSON
- Large Language Models (LLM)
