from groq import Groq;
from tools import extract_numbers, add, average, multiply, summarize;

client = Groq();

# =========================
# GOAL DETECTION
# =========================
def detect_goal(query):
    query = query.lower();

    # Priority order matters!
    if "multiply" in query or "product" in query:
        return "multiply";

    elif "average" in query or "mean" in query:
        return "average";

    elif "sum" in query or "add" in query or "total" in query:
        return "add";

    else:
        return "unknown";


# =========================
# PLAN GENERATION (for display only)
# =========================
def generate_plan(query):
    prompt = f"""
Break this task into steps using ONLY:
extract_numbers, add, average, multiply, summarize

Return only steps.

Task: {query}
""";

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    );

    return response.choices[0].message.content;


# =========================
# EXECUTION ENGINE (ROBUST)
# =========================
def execute_plan(query):
    print("\n🧠 Planning...\n");

    plan = generate_plan(query);
    print("Generated Plan:");
    print(plan);

    print("\n⚙️ Executing Steps...\n");

    # ALWAYS extract numbers first
    numbers = extract_numbers(query);
    print(f"extract_numbers → {numbers}");

    goal = detect_goal(query);
    result = None;

    # GOAL-BASED EXECUTION (reliable)
    if goal == "add":
        result = add(numbers);
        print(f"add → {result}");

    elif goal == "average":
        result = average(numbers);
        print(f"average → {result}");

    elif goal == "multiply":
        result = multiply(numbers);
        print(f"multiply → {result}");

    else:
        print("Unknown task");
        return;

    # FINAL STEP: summarize
    summary = summarize(f"The result is {result}");
    print(f"summarize → {summary}");

    print("\n✅ Final Answer:");
    print(summary);


# =========================
# MAIN LOOP
# =========================
def run_agent():
    print("🤖 General Planning Agent Started (type 'exit' to quit)\n");

    while True:
        query = input("Enter your query: ");

        if query.lower() == "exit":
            print("Goodbye!");
            break;

        execute_plan(query);


if __name__ == "__main__":
    run_agent();
