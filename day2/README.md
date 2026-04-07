# 🤖 Day 2: Tool-Using Agent

## 📌 Overview

This project extends the rule-based agent from Day 1 by enabling it to use **external tools (functions/APIs)**.
The agent can now intelligently decide which tool to use based on user input and execute the appropriate function.

The system follows this pipeline:

**User Input → Tool Selection → Tool Execution → Output**

---

## 🎯 Objectives

* Understand tool-based AI agents
* Learn how to integrate external functions/APIs
* Implement modular and reusable components
* Enable dynamic function calling

---

## 🧠 What is a Tool-Using Agent?

A tool-using agent is an AI system that:

1. Takes user input
2. Decides which tool (function) is needed
3. Calls the tool
4. Returns the result

👉 Unlike Day 1, the agent does **not perform tasks directly**, but delegates them to tools.

---

## ⚙️ Architecture

The project is divided into two main modules:

### 📁 1. tools.py

Contains all independent tools (functions):

#### 🔹 Calculator Tool

* Performs arithmetic operations using expressions
* Example: `calculate 5 + 3`

#### 🔹 Weather Tool (API-Based)

* Uses OpenWeatherMap API
* Fetches real-time weather data
* Supports dynamic city input

#### 🔹 Summarizer Tool (Non-LLM)

* Uses **Sumy (LSA-based extractive summarization)**
* Extracts the most important sentence from text
* Avoids using LLMs (reserved for Day 3)

---

### 📁 2. agent.py

Acts as the **decision-making unit (brain)**:

* Handles user input
* Detects intent using keywords
* Selects appropriate tool
* Executes tool
* Returns response

---

## 🔄 Workflow

```text
User Input
   ↓
Intent Detection
   ↓
Tool Selection
   ↓
Tool Execution
   ↓
Response Output
```

---

## 🧪 Example Usage

```text
Input: weather nagpur
Output: Weather in nagpur: 27°C, haze

Input: calculate 10 + 5
Output: Result: 15

Input: summarize Artificial intelligence is transforming industries...
Output: Artificial intelligence is transforming industries.

Input: exit
Output: Goodbye!
```

---

## 🛠️ Technologies Used

* Python 3
* Requests (API calls)
* Sumy (text summarization)
* NLTK (tokenization support)

---

## ⚠️ Error Handling Improvements

* Handles invalid city names
* Handles short/invalid text for summarization
* Provides fallback responses
* Supports dynamic input parsing

---

## 🔥 Key Concepts Learned

### ✅ Tool Abstraction

Each functionality is implemented as an independent tool.

### ✅ Function Calling

The agent dynamically calls tools based on user input.

### ✅ Modular Programming

* `tools.py` → reusable functions
* `agent.py` → logic and control flow

### ✅ API Integration

Real-world data fetching using external APIs.

---

## ⚠️ Limitations

* Uses keyword-based tool selection (not intelligent yet)
* Summarization is extractive (not generative)
* Limited error correction for user input

---

## 🔮 Future Improvements

* Replace rule-based decision logic with LLM (Day 3)
* Add better NLP for intent detection
* Improve summarization using advanced models
* Add memory and context awareness

---

## 📁 Project Structure

```text
day2/
│── agent.py
│── tools.py
│── README.md
```

---

## ✅ Conclusion

This project demonstrates how an AI agent can interact with external tools to perform tasks.
It forms the foundation for more advanced systems where **LLMs will handle decision-making and reasoning (Day 3).**

---

