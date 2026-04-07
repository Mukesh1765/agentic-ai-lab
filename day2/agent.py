from tools import calculator, weather, summarizer;

def handle_input():
    user_input = input("Enter your query: ");
    return user_input.strip().lower();


TOOLS = {
    "calculator": calculator,
    "weather": weather,
    "summarizer": summarizer
};


def decide_tool(user_input):
    
    if "calculate" in user_input:
        return "calculator";
    
    elif "weather" in user_input:
        return "weather";
    
    elif "summarize" in user_input:
        return "summarizer";
    
    else:
        return "unknown";


def execute_tool(tool_name, user_input):
    
    if tool_name == "calculator":
        expression = user_input.replace("calculate", "").strip();
        return TOOLS[tool_name](expression);
    
    elif tool_name == "weather":
    	words = user_input.split();
    
    	# Try to detect city (last word)
    	if len(words) > 1:
        	city = words[-1];
    	else:
        	city = "nagpur";   # default
    
    	return TOOLS[tool_name](city);
    
    elif tool_name == "summarizer":
        text = user_input.replace("summarize", "").strip();
        return TOOLS[tool_name](text);
    
    else:
        return "Sorry, I don't understand your request.";


def run_agent():
    print("Tool-Based Agent Started (type 'exit' to quit)\n");
    
    while True:
        user_input = handle_input();
        
        if user_input == "exit":
            print("Goodbye!");
            break;
        
        tool = decide_tool(user_input);
        result = execute_tool(tool, user_input);
        
        print(result);


if __name__ == "__main__":
    run_agent();
