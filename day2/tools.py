import requests;
from sumy.summarizers.lsa import LsaSummarizer;
from sumy.parsers.plaintext import PlaintextParser;
from sumy.nlp.tokenizers import Tokenizer;

# =========================
# TOOL 1: CALCULATOR
# =========================
def calculator(expression):
    try:
        result = eval(expression);
        return f"Result: {result}";
    except:
        return "Invalid calculation!";


# =========================
# TOOL 2: WEATHER (API)
# =========================
def weather(city="chennai"):
    
    API_KEY = "8db39e48455c731c34fefbd6e1e6204e";   # 🔥 Replace this
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric";
    
    try:
        response = requests.get(url);
        data = response.json();
        
        if data.get("cod") != 200:
            return f"City '{city}' not found. Please enter a valid city name.";
        
        temp = data["main"]["temp"];
        desc = data["weather"][0]["description"];
        
        return f"Weather in {city}: {temp}°C, {desc}";
    
    except:
        return "Unable to fetch weather data";


# =========================
# TOOL 3: SUMMARIZER (SUMY)
# =========================
def summarizer(text):
    try:
        if "." not in text:
            text += ".";
        
        parser = PlaintextParser.from_string(text, Tokenizer("english"));
        summarizer = LsaSummarizer();
        
        # Force only 1 sentence
        summary = summarizer(parser.document, 1);
        
        sentences = [str(sentence) for sentence in summary];
        
        if sentences:
            return sentences[0];   # return ONLY one sentence
        
        # fallback
        return text.split(".")[0] + ".";
    
    except:
        return text.split(".")[0] + ".";
