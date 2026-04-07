# 🤖 Assignment 4: Multi-Step Agent (Planning)

---

## 📌 Objective

The objective of this assignment is to design an **AI agent capable of solving multi-step problems** by:

* Breaking down complex tasks into smaller steps
* Executing each step sequentially
* Producing intermediate outputs
* Generating a final result

This assignment introduces **planning-based agent systems**, where reasoning and execution are separated.

---

## 🧠 Concept Overview

A **Planning Agent** works in two phases:

### 1. Planning Phase (LLM)

* The Language Model analyzes the query
* Generates a sequence of steps (plan)

### 2. Execution Phase (Agent)

* The system interprets the plan
* Executes each step using predefined tools
* Maintains context across steps

---

## ⚙️ Architecture

```text
User Query
   ↓
LLM (Groq API - LLaMA 3.1)
   ↓
Step Planning
   ↓
Goal Detection (System)
   ↓
Step Execution (Tools)
   ↓
Intermediate Outputs
   ↓
Final Answer
```

---

## 🛠️ Tools Implemented

### 1. 🔢 extract_numbers

Extracts numerical values from input text.

---

### 2. ➕ add

Calculates the sum of numbers.

---

### 3. 📊 average

Computes the average of numbers.

---

### 4. ✖️ multiply

Calculates the product of numbers.

---

### 5. 📝 summarize

Generates a final human-readable summary.

---

## 🤖 LLM Integration

* API Used: **Groq**
* Model: `llama-3.1-8b-instant`

### Role of LLM:

* Generates a **step-by-step plan**
* Provides reasoning for task decomposition

⚠️ Note:
LLM output is **not directly trusted** — it is used for planning only.

---

## 🔄 Workflow

1. User enters a query
2. LLM generates a plan (steps)
3. System detects the **goal** (sum / average / multiply)
4. Numbers are extracted
5. Appropriate computation is performed
6. Result is summarized
7. Output is displayed

---

## 🧩 Key Design Feature: Goal-Based Execution

To ensure correctness:

* The agent **does not blindly follow the LLM plan**
* Instead, it detects the **intent (goal)**:

  * `average`
  * `add`
  * `multiply`

This avoids errors caused by:

* Incorrect LLM steps
* Repeated or invalid actions

---

## 📁 File Structure

```text
day4/
│
├── agent.py       # Planning + execution logic
├── tools.py       # Tool implementations
└── README.md
```

---

## 🧪 Sample Inputs & Outputs

### Input:

```text
Find average of 5, 10, 15 and summarize
```

### Output:

```text
extract_numbers → [5, 10, 15]
average → 10.0
summarize → Summary: The result is 10.0
```

---

### Input:

```text
Multiply 2, 3, 4 and summarize
```

### Output:

```text
extract_numbers → [2, 3, 4]
multiply → 24
summarize → Summary: The result is 24
```

---

### Input:

```text
Find sum of 5, 10, 15 and summarize
```

### Output:

```text
extract_numbers → [5, 10, 15]
add → 30
summarize → Summary: The result is 30
```

---

## ⚠️ Error Handling

The agent handles:

* Missing numbers
* Invalid queries
* Incorrect LLM plans
* Redundant steps

---

## ✅ Features

* Multi-step planning using LLM
* Sequential execution of steps
* Intermediate output display
* Goal-based decision making
* Robust handling of LLM errors
* Modular and reusable architecture

---

## 📚 Learning Outcomes

* Task decomposition using LLMs
* Sequential reasoning in AI systems
* Planning vs execution separation
* Handling unreliable LLM outputs
* Designing robust agent architectures

---

## 🚀 Conclusion

This assignment demonstrates how modern AI systems combine:

* **LLM reasoning (planning)**
* **Deterministic execution (tools)**

to build reliable and scalable **Agentic AI systems**.

---

