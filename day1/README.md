# 🤖 Day 1: Rule-Based AI Agent

## 📌 Overview

This project implements a **simple rule-based AI agent** that can understand user queries and respond accordingly.
The agent follows a structured pipeline:

**Input → Intent Detection → Action Execution → Output**

It demonstrates the fundamental concept of how AI agents work using basic logic without any machine learning.

---

## 🎯 Objectives

* Understand what an AI agent is
* Implement a basic agent using rule-based logic
* Learn how to process user input and map it to actions
* Build a modular and scalable architecture

---

## 🧠 What is an AI Agent?

An AI agent is a system that:

1. **Perceives input** (user query)
2. **Makes decisions** (detects intent)
3. **Acts accordingly** (executes a function)

In this project:

* Input = User command
* Decision = Keyword matching
* Action = Function execution

---

## ⚙️ Architecture

The system is divided into three main components:

### 1. Input Handler

* Takes input from the user
* Converts it to lowercase for consistency

```python
def handle_input():
    user_input = input("Enter your query: ");
    return user_input.strip().lower();
```

---

### 2. Intent Detection

* Identifies what the user wants using keyword matching
* Uses a dictionary for scalable mapping

```python
intent_keywords = {
    "greeting": ["hello", "hi", "hey"],
    "date": ["date", "today"],
    "calculation": ["calculate", "+", "-", "*", "/"]
};
```

👉 Example:

* "hello" → greeting
* "date" → date
* "calculate 2+3" → calculation

---

### 3. Action Execution

* Performs tasks based on detected intent

#### Supported Actions:

* Greeting response
* Current date retrieval
* Basic arithmetic calculations

```python
elif intent == "date":
    today = datetime.date.today();
    return f"Today's date is {today}";
```

---

## 🔄 Workflow

```
User Input
   ↓
Intent Detection
   ↓
Action Execution
   ↓
Response Output
```

---

## 🧪 Example Usage

```
Input: hello
Output: Hello! How can I assist you?

Input: date
Output: Today's date is 2026-04-01

Input: calculate 2 + 3
Output: Result: 5

Input: exit
Output: Goodbye!
```

---

## 🚀 How to Run

### 1. Navigate to project folder

```bash
cd ~/agentic-ai-lab/day1
```

### 2. Activate virtual environment

```bash
source ../venv/bin/activate
```

### 3. Run the program

```bash
python3 agent.py
```

---

## 🛠️ Technologies Used

* Python 3
* Built-in libraries (`datetime`)

---

## ⚠️ Limitations

* Uses simple keyword matching (not intelligent)
* Cannot handle complex or ambiguous queries
* Uses `eval()` for calculations (not safe for production)

---

## 🔮 Future Improvements

* Replace rule-based logic with LLM (Day 3)
* Add NLP-based intent detection
* Implement safe mathematical parsing
* Add memory and context awareness

---

## 🎓 Learning Outcomes

* Understood AI agent architecture
* Learned rule-based reasoning
* Implemented modular programming
* Built a complete input → decision → action pipeline

---

## 📁 Project Structure

```
day1/
│── agent.py
│── README.md
```

---

## ✅ Conclusion

This project demonstrates the **foundation of agentic AI systems** using rule-based logic.
It serves as the base for more advanced agents involving **tool usage, LLMs, and multi-step reasoning** in future assignments.

---

