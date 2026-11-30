
# Install required libraries
!pip install -q langchain langchain-groq gspread pydantic

import os
from google.colab import userdata, auth

# API Configuration
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3
)

# Google Sheets Configuration
auth.authenticate_user()

import gspread
from google.auth import default

creds, _ = default()
gc = gspread.authorize(creds)

sh = gc.create("BookNest Customer Order Requests")
ws = sh.sheet1

ws.append_row([
    "name",
    "book_title",
    "quantity",
    "unit_price",
    "total",
    "order_status"
])

print("Google Sheet ready:", sh.url)

# Pydantic and LangChain Imports
from typing import Literal
from pydantic import BaseModel, Field
from langchain.tools import tool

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

# Pydantic Order Model
BookTitle = Literal[
    "python basics",
    "java fundamentals",
    "the alchemist",
    "atomic habits",
    "rich dad poor dad",
    "think like a programmer",
    "wings of fire",
    "deep work",
    "the psychology of money",
    "harry potter and the philosopher's stone"
]

class BookOrder(BaseModel):
    """Validate customer order details."""

    name: str = Field(description="Customer's name")
    book_title: BookTitle = Field(
        description="Book title in the BookNest catalog, in lowercase"
    )
    quantity: int = Field(
        description="Number of copies requested",
        ge=1
    )

# Tool 1: Get Book Price
@tool
def get_price(book_title: str, quantity: int = 1) -> str:
    """Get the price and total cost of a book.

    Args:
        book_title: Name of the book.
        quantity: Number of copies.
    """
    book = BOOKS.get(book_title.lower().strip())

    if book is None:
        return f"'{book_title}' is not available in our catalog."

    if quantity < 1:
        return "Quantity must be at least one."

    total = book["price"] * quantity

    return (
        f"{book_title}: ₹{book['price']} per copy. "
        f"Total for {quantity} copies = ₹{total}."
    )

# Tool 2: Get Book Stock
@tool
def get_stock(book_title: str) -> str:
    """Check the available stock of a book.

    Args:
        book_title: Name of the book.
    """
    book = BOOKS.get(book_title.lower().strip())

    if book is None:
        return f"'{book_title}' is not available in our catalog."

    return (
        f"{book_title}: {book['stock']} copies "
        "currently available."
    )

# Tool 3: Log Customer Order
@tool
def log_order(
    name: str,
    book_title: BookTitle,
    quantity: int
) -> str:
    """Save a customer order request to Google Sheets.

    Only use this tool after the customer has confirmed
    that they want to submit the order request.
    """

    try:
        order = BookOrder(
            name=name,
            book_title=book_title.lower().strip(),
            quantity=quantity
        )

        book = BOOKS[order.book_title]

        if order.quantity > book["stock"]:
            return (
                f"Only {book['stock']} copies of "
                f"{order.book_title} are available. "
                "Please reduce the quantity."
            )

        total = book["price"] * order.quantity

        ws.append_row([
            order.name,
            order.book_title,
            order.quantity,
            book["price"],
            total,
            "Request submitted - awaiting confirmation"
        ])

        return (
            f"Order request saved for {order.name}. "
            f"Book: {order.book_title}. "
            f"Quantity: {order.quantity}. "
            f"Total: ₹{total}. "
            "The request is awaiting bookstore confirmation."
        )

    except Exception as e:
        return f"Could not save the order request: {e}"

# Create AI Agent
from langchain.agents import create_agent

SYSTEM = """You are the AI assistant for BookNest Bookstore.

Facts:
- BookNest is a small bookstore.
- We sell programming, fiction, finance,
  educational and self-development books.
- We help customers find books and submit order requests.
- Use the available tools for prices and stock information.

Rules:
- Never invent book prices or stock quantities.
- Always use get_price to calculate book costs.
- Use get_stock to check book availability.
- Never save an order without the customer's explicit confirmation.
- Before saving, collect the customer's name, book title and quantity.
- Show the order details and ask the customer to confirm.
- Only call log_order after the customer confirms.
- Never claim an order is confirmed or paid.
- If a book is unavailable, clearly say so.

Format:
- Reply politely in under 60 words.
- Use simple English.
- Be friendly and helpful.
"""

agent = create_agent(
    model=llm,
    tools=[get_price, get_stock, log_order],
    system_prompt=SYSTEM
)

# Chat Function with Conversation History
history = []

def chat(text: str) -> str:
    global history

    try:
        result = agent.invoke({
            "messages": history + [
                {"role": "user", "content": text}
            ]
        })

        history = result["messages"]

        return history[-1].content

    except Exception as e:
        print("Agent error:", e)
        return "Sorry, I'm a little busy. Please try again."

# Test the BookNest Agent
print(chat("Do you have Python Basics?"))
print(chat("What is the price of two copies?"))
print(chat("How many copies of Atomic Habits are available?"))
print(chat("I want to order two copies of Atomic Habits. My name is Meghana."))
