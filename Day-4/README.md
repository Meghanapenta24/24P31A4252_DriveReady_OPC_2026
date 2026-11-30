# Day 4 – BookNest AI Bookstore Assistant

## Task
Create a BookNest AI Bookstore Assistant using an AI agent. It helps customers find book prices, check book availability, get book information and save customer order requests in Google Sheets.

## Implementation

- Installed the required libraries.
- Connected the Groq API using the API key.
- Used the ChatGroq model.
- Connected Google Sheets with Google Colab.
- Created a Google Sheet to save customer order requests.
- Used Pydantic to validate customer order details.
- Created three tools:
  - `get_price()` – To check book prices and calculate the total cost.
  - `get_stock()` – To check book availability and stock quantities.
  - `log_order()` – To save customer order requests in Google Sheets.
- Created an AI agent using `create_agent()`.
- Used a chat function to interact with the agent.
- Added error handling for API problems.

## How to Run

1. Open the Day-4 Colab notebook.
2. Install the required libraries.
3. Add the Groq API key in Colab Secrets.
4. Connect your Google account.
5. Run all the cells.
6. Ask questions to the BookNest AI assistant.
7. Check Google Sheets to see the saved order requests.

## Learning Outcome

Learned how to create AI agents, use tools, validate data with Pydantic, connect Google Sheets and handle errors.
