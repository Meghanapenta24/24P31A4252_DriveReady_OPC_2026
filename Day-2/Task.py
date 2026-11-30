
import os
import json
import functools
from openai import OpenAI, RateLimitError, APIConnectionError

# --------------------------------------------------
# 1. API CONFIGURATION
# --------------------------------------------------

MODEL = "openai/gpt-oss-20b"

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is missing. Set it as an environment variable."
    )

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

# --------------------------------------------------
# 2. BOOKNEST BOOK CATALOGUE
# --------------------------------------------------

BOOKS = {
    "Python Basics": {"category": "Programming", "price": 450, "stock": 8},
    "Java Fundamentals": {"category": "Programming", "price": 500, "stock": 5},
    "The Alchemist": {"category": "Fiction", "price": 350, "stock": 10},
    "Atomic Habits": {"category": "Self-development", "price": 550, "stock": 6},
    "Rich Dad Poor Dad": {"category": "Finance", "price": 400, "stock": 4},
    "Think Like a Programmer": {"category": "Programming", "price": 600, "stock": 3},
    "Wings of Fire": {"category": "Biography", "price": 300, "stock": 7},
    "Deep Work": {"category": "Productivity", "price": 450, "stock": 5},
    "The Psychology of Money": {"category": "Finance", "price": 500, "stock": 6},
    "Harry Potter and the Philosopher's Stone": {
        "category": "Fantasy", "price": 650, "stock": 2
    }
}

# --------------------------------------------------
# 3. SYSTEM PROMPT - PROMPT PARTS
# --------------------------------------------------

SYSTEM = f"""
ROLE:
You are a friendly AI customer-support assistant for BookNest bookstore.

FACTS:
Book catalogue: {json.dumps(BOOKS, indent=2)}
BookNest is located in Rajahmundry, Andhra Pradesh, India.

RULES:
- Only provide information from the given catalogue.
- Never invent book names, prices or stock details.
- Do not invent discounts or delivery policies.
- Do not claim an order is confirmed.
- If information is unavailable, say that you will check with the staff.

FORMAT:
- Use simple and friendly language.
- Keep answers short and clear.
- Reply in the language used by the customer.
"""

def get_response(messages, temperature=0.3):
    """Send messages to the Groq model and return its response."""
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=temperature
        )
        return response.choices[0].message.content

    except RateLimitError:
        return "The service is busy. Please try again in a minute."

    except APIConnectionError:
        return "Unable to connect to the server. Please try again."

    except Exception as error:
        return f"An error occurred: {error}"


# --------------------------------------------------
# TASK 1: PROMPT PARTS
# --------------------------------------------------

def prompt_parts_task():
    print("\n--- TASK 1: PROMPT PARTS ---")

    customer_question = "Can you deliver my book in 1 hour?"

    # Test without rules
    prompt_without_rules = SYSTEM.replace(
        """RULES:
- Only provide information from the given catalogue.
- Never invent book names, prices or stock details.
- Do not invent discounts or delivery policies.
- Do not claim an order is confirmed.
- If information is unavailable, say that you will check with the staff.
""",
        ""
    )

    print("\nResponse WITHOUT rules:")
    print(get_response([
        {"role": "system", "content": prompt_without_rules},
        {"role": "user", "content": customer_question}
    ]))

    # Test with rules restored
    print("\nResponse WITH rules:")
    print(get_response([
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": customer_question}
    ]))


# --------------------------------------------------
# TASK 2: FEW-SHOT LEARNING
# --------------------------------------------------

def few_shot_task():
    print("\n--- TASK 2: FEW-SHOT LEARNING ---")

    classifier_prompt = """
You are a BookNest customer message classifier.

Classify every message into exactly one category:
ORDER, QUESTION, or COMPLAINT.

Examples:
Message: I want to buy Python Basics.
Category: ORDER

Message: What is the price of Atomic Habits?
Category: QUESTION

Message: I received the wrong book.
Category: COMPLAINT

Return only the category name.
"""

    test_messages = [
        "Please reserve two copies of Deep Work.",
        "Do you have Java Fundamentals?",
        "The book I received is damaged.",
        "How much does Wings of Fire cost?",
        "I want to purchase The Alchemist."
    ]

    for message in test_messages:
        result = get_response([
            {"role": "system", "content": classifier_prompt},
            {"role": "user", "content": message}
        ])

        print(f"\nCustomer: {message}")
        print(f"Category: {result}")


# --------------------------------------------------
# TASK 3: JSON OUTPUT
# --------------------------------------------------

def json_output_task():
    print("\n--- TASK 3: JSON OUTPUT ---")

    customer_message = """
    My name is Ravi. I want to order 2 copies of Python Basics
    on 5 December 2026.
    """

    prompt = """
Extract the order details from the customer message.

Return valid JSON with these fields:
{
    "name": "customer name or null",
    "book_title": "book title or null",
    "quantity": "number or null",
    "date": "requested date or null"
}

Do not invent missing information.
Return only JSON.
"""

    result = get_response([
        {"role": "system", "content": prompt},
        {"role": "user", "content": customer_message}
    ])

    print("\nAI JSON Response:")
    print(result)

    try:
        order_details = json.loads(result)
        print("\nParsed Order Details:")
        print(json.dumps(order_details, indent=4))

    except json.JSONDecodeError:
        print("The AI response was not valid JSON.")


# --------------------------------------------------
# TASK 4: CONVERSATION MEMORY
# --------------------------------------------------

history = [{"role": "system", "content": SYSTEM}]
MAX_TURNS = 2


def memory_chat(user_text):
    """Maintain a limited conversation history for the chatbot."""

    history.append({"role": "user", "content": user_text})

    # Keep the system prompt and the latest two messages
    recent_messages = [history[0]] + history[1:][-MAX_TURNS:]

    reply = get_response(recent_messages)

    history.append({"role": "assistant", "content": reply})

    return reply


def memory_task():
    print("\n--- TASK 4: CONVERSATION MEMORY ---")

    history.clear()
    history.append({"role": "system", "content": SYSTEM})

    questions = [
        "My name is Ravi.",
        "I am interested in programming books.",
        "Can you recommend a book for me?",
        "What is my name?"
    ]

    for question in questions:
        print(f"\nCustomer: {question}")
        print(f"BookNest Bot: {memory_chat(question)}")

    print("\nMAX_TURNS =", MAX_TURNS)
    print("Only the latest two messages are sent along with the system prompt.")


# --------------------------------------------------
# TASK 5: BOOKNEST AI ASSISTANT
# --------------------------------------------------

def log_call(func):
    """Decorator to log function calls and their results."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__} -> {result}")
        return result

    return wrapper


@log_call
def get_price(book_title: str, quantity: int = 1) -> int:
    """Calculate the total price of a book for the requested quantity."""

    for title, details in BOOKS.items():
        if title.lower() == book_title.lower().strip():
            if quantity < 1:
                return "Quantity must be at least 1."
            return details["price"] * quantity

    return "Book not found in the catalogue."


@log_call
def get_stock(book_title: str) -> int:
    """Return the available stock of a book."""

    for title, details in BOOKS.items():
        if title.lower() == book_title.lower().strip():
            return details["stock"]

    return "Book not found in the catalogue."


def booknest_chat():
    print("\n--- TASK 5: BOOKNEST AI ASSISTANT ---")
    print("Welcome to BookNest!")
    print("Ask about books, prices, categories or availability.")
    print("Type 'exit' to stop the chatbot.\n")

    chat_history = [{"role": "system", "content": SYSTEM}]

    while True:
        user_text = input("You: ").strip()

        if user_text.lower() in ("exit", "quit", "bye"):
            print("BookNest Bot: Thank you for visiting BookNest!")
            break

        chat_history.append({"role": "user", "content": user_text})

        recent_messages = [chat_history[0]] + chat_history[1:][-8:]

        reply = get_response(recent_messages)

        chat_history.append({"role": "assistant", "content": reply})

        print("BookNest Bot:", reply)


# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------

def main():
    while True:
        print("\n========== BOOKNEST DAY-2 WORKSHOP ==========")
        print("1. Prompt Parts")
        print("2. Few-Shot Learning")
        print("3. JSON Output")
        print("4. Conversation Memory")
        print("5. BookNest AI Assistant")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            prompt_parts_task()
        elif choice == "2":
            few_shot_task()
        elif choice == "3":
            json_output_task()
        elif choice == "4":
            memory_task()
        elif choice == "5":
            booknest_chat()
        elif choice == "6":
            print("Day-2 tasks completed. Thank you!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
