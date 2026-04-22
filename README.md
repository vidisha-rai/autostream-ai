# 🤖 AutoStream AI Sales Assistant

This project is a conversational chatbot built to simulate how a SaaS product might interact with potential users.
It answers questions about pricing, understands user intent, and guides interested users through a simple lead capture flow.

---

## 🚀 What it does

* Greets users and responds conversationally
* Answers questions about plans and features
* Detects when a user is interested in buying
* Collects basic user details (name, email, platform)
* Maintains context across multiple messages

---

## How it works

At a high level, the system follows a simple flow:

```
User → Intent Detection → Response Logic → Data → Output
```

* **Intent detection** decides what the user is trying to do
* **Response logic** determines how the bot should reply
* **Data layer** provides answers (from a JSON file)
* **State handling** keeps track of the conversation

---

## Tech used

* Python
* Streamlit (for UI)
* JSON (for storing product info)

---

## Design choices

### 1. Intent detection

I used a simple rule-based approach instead of relying fully on an API.
This keeps the system fast, predictable, and easy to debug.

The structure allows plugging in an LLM later if needed.

---

### 2. Knowledge retrieval

Instead of using vector databases, I used a structured JSON file.

Reason:

* The data is small
* Queries are predictable
* Simpler solution works better here

---

### 3. Conversation state

The chatbot keeps track of where the user is in the flow.

For example:

* If the user is entering their name/email, it doesn’t re-run intent detection
* This avoids breaking the conversation

---

### 4. UI

A chat-style interface is built using Streamlit so the interaction feels natural and easy to test.

---

## 💬 Example flow

```
User: pricing  
Bot: shows plans  

User: I want to buy  
Bot: asks name  

User: Vidisha  
Bot: asks email  

User: vid@gmail.com  
Bot: asks platform  

User: YouTube  
Bot: confirms lead captured
```

---

## What I learned

* Handling multi-turn conversations is more about **state management** than just responses
* Small systems don’t always need heavy tools like vector databases
* Designing flow matters more than adding features

---

## Future improvements

* Add optional LLM-based responses for more natural language
* Store leads in a database instead of printing
* Improve intent detection with ML/LLM
* Expand knowledge base

---

## Author

Vidisha Rai
B.Tech CSE (AI & ML)
