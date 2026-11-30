import functools
import json
from openai import OpenAI, RateLimitError, APIConnectionError
from google.colab import userdata

# API Configuration
client = OpenAI(
    api_key=userdata.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-120b"

# Book Catalog
BOOKS = {
    "python basics": {"price": 450, "stock": 8},
    "java fundamentals": {"price": 500, "stock": 5},
    "the alchemist": {"price": 350, "stock": 10},
    "atomic habits": {"price": 550, "stock": 6},
    "rich dad poor dad": {"price": 400, "stock": 4},
    "think like a programmer": {"price": 600, "stock": 3},
    "wings of fire": {"price": 300, "stock": 7},
    "deep work": {"price": 450, "stock": 5},
    "the psychology of money": {"price": 500, "stock": 6},
    "harry potter and the philosopher's stone": {
        "price": 650, "stock": 2
    }
}

# JSON Handling
CATALOG_JSON = json.dumps(
    BOOKS,
    ensure_ascii=False,
    indent=2
)

CATALOG_DATA = json.loads(CATALOG_JSON)

# System Prompt
SYSTEM = f"""You are the assistant for BookNest Bookstore.

Facts:
- We are a small bookstore.
- We sell programming, fiction, finance, educational
  and self-development books.
- We provide book recommendations.
- We help customers with book enquiries and orders.

Book Catalog:
{CATALOG_JSON}

Rules:
- Never invent book prices or stock.
- Only provide information from the given catalog.
- If information is unavailable, clearly say so.
- Do not claim an order is confirmed.
- Be friendly and helpful.

Format:
- Reply politely in under 60 words.
- Use simple English.
- Give suggestions in bullet points when needed.
"""

# Decorator
def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"  [log] {func.__name__}{args} -> {result!r}")
        return result
    return wrapper

# Book Price Calculation Function
@log_call
def get_price(item: str, qty: int = 1) -> int:
    """Return the total book price in rupees."""
    if qty <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return CATALOG_DATA[item.lower().strip()]["price"] * qty

# Conversation Memory
history = []

MAX_TURNS = 8

# Few-shot Examples
EXAMPLES = [
    {
        "role": "user",
        "content": "What programming books do you have?"
    },
    {
        "role": "assistant",
        "content": "We have Python Basics, Java Fundamentals, "
                   "and Think Like a Programmer."
    },
    {
        "role": "user",
        "content": "Do you have Atomic Habits?"
    },
    {
        "role": "assistant",
        "content": "Yes! Atomic Habits is available for ₹550. "
                   "We have 6 copies."
    }
]

# Chat Function
def chat(user_text: str) -> str:
    history.append({"role": "user", "content": user_text})

    recent = [
        {"role": "system", "content": SYSTEM}
    ] + EXAMPLES + history[-MAX_TURNS:]

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=recent,
            temperature=0.3
        )

        reply = response.choices[0].message.content

    except RateLimitError:
        reply = "We're a little busy. Please try again in a minute."

    except APIConnectionError:
        reply = "I can't reach the server right now. Please try again shortly."

    history.append({"role": "assistant", "content": reply})

    return reply

# Test Book Price Function
print("Price for 2 Python Basics books:")
print("₹", get_price("python basics", 2))

# Chat Loop
while True:
    text = input("You: ")

    if text.lower().strip() in ("bye", "exit", "quit"):
        print("Bot: Thank you for visiting BookNest!")
        break

    print("Bot:", chat(text))
