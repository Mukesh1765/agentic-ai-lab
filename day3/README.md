# 🤖 Assignment 3: LLM-Based Agent

## 📌 Objective

The objective of this assignment is to integrate a **Language Model (LLM)** into an AI agent to enable intelligent decision-making.
Unlike the previous rule-based system, this agent uses an LLM to dynamically decide which tool to use for a given user query.

---

## 🧠 Concept Overview

An **Agentic AI system** consists of:

* **Input** → User query
* **Reasoning (LLM)** → Decides the appropriate action/tool
* **Execution (Tools)** → Performs the task
* **Output** → Returns result to user

This assignment focuses on replacing rule-based logic with **LLM-driven reasoning**.

---

## ⚙️ Architecture

```
User Input
   ↓
LLM (Groq API - LLaMA 3.1)
   ↓
Tool Selection
   ↓
Tool Execution
   ↓
Output + Logging
```

---

## 🛠️ Tools Implemented

### 1. 🧮 Calculator

* Performs arithmetic operations
* Extracts valid mathematical expressions using regex
* Example:

  ```
  Input: what is 12 * 5
  Output: Result: 60
  ```

---

### 2. 🌦️ Weather Tool

* Uses OpenWeatherMap API
* Fetches real-time weather data
* Example:

  ```
  Input: weather nagpur
  Output: Weather in nagpur: 27°C, clear sky
  ```

---

### 3. 📝 Text Summarizer

* Uses **Sumy (LSA Summarizer)**
* Generates concise summaries
* Example:

  ```
  Input: summarize Artificial intelligence is transforming industries...
  Output: Artificial intelligence is transforming industries worldwide.
  ```

---

## 🤖 LLM Integration

* Used **Groq API**
* Model: `llama-3.1-8b-instant`
* Purpose:

  * Understand user intent
  * Decide which tool to invoke

### Prompt Strategy

The LLM is prompted as:

```
Decide which tool to use:
- calculator
- weather
- summarizer
- none
```

The model returns a single keyword representing the selected tool.

---

## 🔄 Workflow

1. User enters a query
2. Query is sent to LLM
3. LLM decides the appropriate tool
4. Corresponding function is executed
5. Output is displayed and logged

---

## 📁 File Structure

```
day3/
│
├── agent.py       # Main agent logic
├── tools.py       # Tool implementations
├── logs.txt       # Input-output logs
└── README.md
```

---

## 📊 Logging

All interactions are logged in `logs.txt`:

```
INPUT: what is 12 * 5
TOOL: calculator
OUTPUT: Result: 60
```

---

## ⚠️ Error Handling

The system handles:

* Invalid calculations
* Unknown queries
* Invalid cities in weather API
* Short text for summarization

Example:

```
Input: hello
Output: Sorry, I can only help with calculations, weather, or summarization.
```

---

## ✅ Features

* LLM-based decision making
* Modular tool integration
* Real-time API usage
* Input validation using regex
* Logging system for debugging
* Graceful error handling

---

## 🧪 Sample Inputs

```
what is 12 * 5
weather hyderabad
summarize Artificial intelligence is transforming industries worldwide
hello
```

---

## 📚 Learning Outcomes

* Understanding of **LLM-based reasoning**
* Integration of **external APIs with AI agents**
* Tool selection using **prompt engineering**
* Building modular and reusable AI systems
* Handling real-world edge cases

---

## 🚀 Conclusion

This assignment demonstrates the transition from simple rule-based systems to **intelligent agentic systems** powered by LLMs.
The agent can now understand user intent and make decisions autonomously, which is a key step toward building advanced AI applications.

---

