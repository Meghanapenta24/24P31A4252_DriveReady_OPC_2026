
import os
import csv
from google.colab import userdata

# API Configuration
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

# Initialize LLM
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)

# LangChain Imports
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)
from langchain_core.output_parsers import StrOutputParser

# BookNest System Prompt
SYSTEM = """You are the assistant for BookNest Bookstore.

Facts:
- BookNest is a small bookstore.
- We sell programming, fiction, finance, educational
  and self-development books.
- We suggest books based on customer interests.
- We provide book prices and stock information.

Book Catalog:
- Python Basics: ₹450, 8 copies
- Java Fundamentals: ₹500, 5 copies
- The Alchemist: ₹350, 10 copies
- Atomic Habits: ₹550, 6 copies
- Rich Dad Poor Dad: ₹400, 4 copies
- Think Like a Programmer: ₹600, 3 copies
- Wings of Fire: ₹300, 7 copies
- Deep Work: ₹450, 5 copies
- The Psychology of Money: ₹500, 6 copies
- Harry Potter and the Philosopher's Stone: ₹650, 2 copies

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

# Chat Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder("history"),
    ("human", "{question}"),
])

# Create LangChain Chain
chain = prompt | llm | StrOutputParser()

# Conversation Memory
history = []

# Ask Function
def ask(question: str) -> str:
    answer = chain.invoke({
        "history": history,
        "question": question
    })

    history.extend([
        ("human", question),
        ("ai", answer)
    ])

    return answer

# Test Chatbot
print(ask("Hi! Can you recommend a beginner programming book?"))
print(ask("What is its price and how many copies are available?"))

# Create CSV Test File
data = [
    ["question", "must_include"],
    ["Do you have Python Basics?", "Python Basics"],
    ["What is the price of Atomic Habits?", "Atomic Habits"],
    ["Do you have Wings of Fire?", "Wings of Fire"]
]

with open("/content/test.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)

# Run CSV Tests
def run_tests(path="/content/test.csv"):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))

    passed = 0
    total = len(rows)

    for row in rows:
        question = row["question"]
        expected = row["must_include"]

        answer = ask(question)

        if expected.lower() in answer.lower():
            print("PASS:", question)
            passed += 1
        else:
            print("FAIL:", question)
            print("Expected:", expected)
            print("Actual:", answer)

    print(f"\nPassed: {passed}/{total}")

run_tests()

# Explore LangChain AI Agent
from langchain.agents import create_agent

agent_booknest = create_agent(
    model=llm,
    tools=[],
    system_prompt=SYSTEM
)

result_booknest = agent_booknest.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Can I get two copies of Python Basics?"
        }
    ]
})

print(result_booknest["messages"][-1].content)
