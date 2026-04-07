from groq import Groq;
from tools import calculator, weather, summarizer;

import re;

client = Groq();


# =========================
# EXTRACT MATH EXPRESSION
# =========================
def extract_expression(query):
    expr = re.findall(r"[0-9+\-*/().]+", query);
    result = "".join(expr);
    
    if not result:
        return "";
    
    return result;


# =========================
# LLM TOOL DECISION
# =========================
def decide_tool(query):
    prompt = f"""
    You are an AI agent.

    Decide which tool to use:
    - calculator (for math)
    - weather (for weather info)
    - summarizer (for text summary)
    - none (if unrelated)

    Respond ONLY with one word: calculator / weather / summarizer / none

    Query: {query}
    """;

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    );

    return response.choices[0].message.content.strip().lower().replace(".", "");


# =========================
# LOGGING
# =========================
def log_data(inp, tool, out):
    with open("logs.txt", "a") as f:
        f.write(f"INPUT: {inp}\n");
        f.write(f"TOOL: {tool}\n");
        f.write(f"OUTPUT: {out}\n\n");


# =========================
# MAIN AGENT LOOP
# =========================
def run_agent():
    print("🤖 LLM API Agent Started (type 'exit' to quit)\n");

    while True:
        query = input("Enter your query: ");

        if query.lower() == "exit":
            print("Goodbye!");
            break;

        tool = decide_tool(query);

        # =========================
        # TOOL EXECUTION
        # =========================
        if tool == "calculator":
            expression = extract_expression(query);
            output = calculator(expression);

        elif tool == "weather":
            words = query.split();
            city = words[-1] if len(words) > 1 else "nagpur";
            output = weather(city);

        elif tool == "summarizer":
            text = query.replace("summarize", "").strip();
            output = summarizer(text);

        else:
            output = "Sorry, I can only help with calculations, weather, or summarization.";

        # =========================
        # LOGGING
        # =========================
        log_data(query, tool, output);

        print(f"[Tool Used: {tool}]");
        print(output);


if __name__ == "__main__":
    run_agent();
