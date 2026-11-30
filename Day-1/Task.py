
import os
from google.colab import userdata
from openai import OpenAI

# API Configuration
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"


def ask(messages, temperature=0.2):
    response = client.chat.completions.create(
        model=MODEL,
        temperature=temperature,
        messages=messages
    )
    return response


# ==========================================
# TASK 1: TEMPERATURE
# ==========================================

print("\nTASK 1: TEMPERATURE")

tagline_prompt = [
    {
        "role": "user",
        "content": "Write a short tagline for BookNest bookstore."
    }
]

print("\nTemperature 0.2:")
for i in range(3):
    response = ask(tagline_prompt, temperature=0.2)
    print(response.choices[0].message.content)

print("\nTemperature 1.2:")
for i in range(3):
    response = ask(tagline_prompt, temperature=1.2)
    print(response.choices[0].message.content)


# ==========================================
# TASK 2: HALLUCINATION
# ==========================================

print("\nTASK 2: HALLUCINATION")

# With business facts
FACTS = """
BookNest is a bookstore in Rajahmundry.
Python Basics costs Rs. 450.
BookNest has 8 copies of Python Basics.
Delivery information is not available.
"""

response = ask([
    {
        "role": "system",
        "content": "Answer using only these facts. If information is missing, say you will check with the owner.\n" + FACTS
    },
    {
        "role": "user",
        "content": "Do you deliver to Kakinada?"
    }
])

print("\nWith facts:")
print(response.choices[0].message.content)

# Without business facts
response = ask([
    {
        "role": "user",
        "content": "Do you deliver to Kakinada? You are a bookstore assistant."
    }
])

print("\nWithout facts:")
print(response.choices[0].message.content)


# ==========================================
# TASK 3: MEMORY
# ==========================================

print("\nTASK 3: MEMORY")

# Two separate calls without history
first = ask([
    {"role": "user", "content": "My name is Meghana."}
])

second = ask([
    {"role": "user", "content": "What is my name?"}
])

print("\nWithout conversation history:")
print(second.choices[0].message.content)

# Both messages in the same conversation
history = [
    {"role": "user", "content": "My name is Meghana."},
    {"role": "assistant", "content": "Nice to meet you, Meghana!"},
    {"role": "user", "content": "What is my name?"}
]

response = ask(history)

print("\nWith conversation history:")
print(response.choices[0].message.content)


# ==========================================
# TASK 4: TOKEN COMPARISON
# ==========================================

print("\nTASK 4: TOKEN COMPARISON")

questions = [
    "Suggest a beginner programming book.",
    "ఒక మంచి ప్రారంభ ప్రోగ్రామింగ్ పుస్తకాన్ని సూచించండి."
]

for question in questions:
    response = ask([
        {"role": "user", "content": question}
    ])

    print("\nQuestion:", question)
    print("Prompt tokens:", response.usage.prompt_tokens)
    print("Completion tokens:", response.usage.completion_tokens)
    print("Total tokens:", response.usage.total_tokens)


# ==========================================
# TASK 5: BOOKNEST BUSINESS CHATBOT
# ==========================================

print("\nTASK 5: BOOKNEST AI BOOKSTORE ASSISTANT")

SYSTEM = """
ROLE:
You are the AI customer-support assistant for BookNest,
a small bookstore in Rajahmundry, Andhra Pradesh.

FACTS:
1. BookNest sells fiction, programming, educational,
   finance and self-development books.
2. Python Basics costs Rs. 450 and has 8 copies.
3. Java Fundamentals costs Rs. 500 and has 5 copies.
4. The Alchemist costs Rs. 350 and has 10 copies.
5. Atomic Habits costs Rs. 550 and has 6 copies.

RULES:
1. Never invent book prices, availability or delivery details.
2. If information is unavailable, say you will check with the owner.
3. Never claim an order is confirmed or payment is completed.

FORMAT:
Reply politely using simple English.
Keep answers short and helpful.
"""

questions = [
    "Do you have Python Basics?",
    "What is the price of Atomic Habits?",
    "Can you deliver books to Kakinada?"
]

for question in questions:
    response = ask([
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": question}
    ])

    print("\nCustomer:", question)
    print("BookNest Assistant:",
          response.choices[0].message.content)

print("\nDay-1 tasks completed!")
