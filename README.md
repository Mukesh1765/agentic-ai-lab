# 🤖 Agentic AI Lab

---

## 📌 Overview

This repository contains a series of assignments designed to introduce and implement **Agentic AI systems**.

Agentic AI refers to systems that can:

* Reason about tasks
* Plan actions
* Use tools
* Execute workflows autonomously

The assignments progressively build from **basic rule-based agents** to **advanced multi-step planning agents**.

---

## 🎯 Objectives

* Understand AI agent architecture
* Build task-oriented intelligent agents
* Integrate tools and external functions
* Use LLMs for decision-making
* Implement planning and multi-step reasoning
* Design modular and reusable systems

---

## 📁 Repository Structure

```text
agentic-ai-lab/
│
├── day1/   # Rule-Based Agent
├── day2/   # Tool-Using Agent
├── day3/   # LLM-Based Agent
├── day4/   # Multi-Step Planning Agent
│
└── README.md
```

---

## 📅 Assignment Breakdown

---

### 🧩 Day 1: Rule-Based AI Agent

**Concept:**
Basic agent using keyword matching.

**Features:**

* Takes user input
* Identifies intent using rules
* Executes predefined actions

**Example Tasks:**

* Greeting
* Date retrieval
* Simple calculations

---

### 🔧 Day 2: Tool-Using Agent

**Concept:**
Agent uses external tools (functions/APIs).

**Tools Implemented:**

* Calculator
* Weather API
* Text summarizer

**Features:**

* Tool selection based on input
* Modular design (`tools.py`, `agent.py`)

---

### 🧠 Day 3: LLM-Based Agent

**Concept:**
Replace rule-based decision-making with an LLM.

**Features:**

* Uses LLM to select tools
* Executes selected tool
* Maintains logs:

  * Input
  * Tool used
  * Output

**Key Learning:**

* Prompt-based reasoning
* AI-driven decision making

---

### 🚀 Day 4: Multi-Step Planning Agent

**Concept:**
Agent solves complex tasks by breaking them into steps.

**Features:**

* LLM generates a plan
* System executes steps sequentially
* Displays intermediate outputs
* Goal-based execution ensures correctness

**Example Task:**

```text
Find average of 5, 10, 15 and summarize
```

---

## ⚙️ Technologies Used

* Python (3.9+)
* Groq API (LLM)
* REST APIs (Weather)
* Modular Python architecture

---

## 🧠 Key Concepts Learned

* Agent design patterns
* Tool abstraction
* LLM integration
* Prompt engineering
* Planning vs execution separation
* Handling unreliable AI outputs

---

## 🛠️ Setup Instructions

```bash
# Clone repository
git clone <your-repo-link>

# Navigate into project
cd agentic-ai-lab

# Create virtual environment
python3 -m venv venv

# Activate environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## ▶️ Running the Assignments

```bash
cd day1
python3 agent.py

cd ../day2
python3 agent.py

cd ../day3
python3 agent.py

cd ../day4
python3 agent.py
```

---

## 📌 Features Across Assignments

* Modular code structure
* Clear separation of logic
* Reusable tools
* Progressive complexity
* Robust handling of edge cases

---

## ⚠️ Academic Integrity

This work has been completed individually.
All code is written and understood by the author.
External resources were used only for learning purposes.

---

## 🧠 Final Understanding

This lab demonstrates how modern AI systems combine:

* **Rule-based logic (Day 1)**
* **Tool usage (Day 2)**
* **LLM reasoning (Day 3)**
* **Planning + execution (Day 4)**

to build intelligent, autonomous systems.

---

## 🚀 Conclusion

This repository showcases the evolution from simple automation to **advanced Agentic AI systems**, emphasizing:

* Scalability
* Modularity
* Reliability

---

## 👨‍💻 Author

Mukesh Sai

---

