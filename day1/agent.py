import datetime;

# =========================
# INPUT HANDLER
# =========================
def handle_input():
    user_input = input("Enter your query: ");
    return user_input.strip().lower();


# =========================
# INTENT DETECTION
# =========================
def detect_intent(user_input):
    
    intent_keywords = {
        "greeting": ["hello", "hi", "hey"],
        "date": ["date", "today"],
        "calculation": ["calculate", "+", "-", "*", "/"]
    };
    
    for intent, keywords in intent_keywords.items():
        for word in keywords:
            if word in user_input:
                return intent;
    
    return "unknown";


# =========================
# ACTION EXECUTION
# =========================
def execute_action(intent, user_input):
    
    if intent == "greeting":
        return "Hello! How can I assist you?";
    
    elif intent == "date":
        today = datetime.date.today();
        return f"Today's date is {today}";
    
    elif intent == "calculation":
        try:
            expression = user_input.replace("calculate", "").strip();
            result = eval(expression);
            return f"Result: {result}";
        except Exception:
            return "Invalid calculation input!";
    
    else:
        return "Sorry, I didn't understand that.";


# =========================
# MAIN AGENT LOOP
# =========================
def run_agent():
    print("🤖 Simple AI Agent Started (type 'exit' to quit)\n");
    
    while True:
        user_input = handle_input();
        
        if user_input == "exit":
            print("Goodbye!");
            break;
        
        intent = detect_intent(user_input);
        response = execute_action(intent, user_input);
        
        print(response);
        

# =========================
# ENTRY POINT
# =========================
if __name__ == "__main__":
    run_agent();