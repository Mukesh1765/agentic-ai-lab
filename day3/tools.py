import requests;

# =========================
# CALCULATOR
# =========================
def calculator(expression):
    try:
        if not expression:
            return "Invalid calculation!";
        return f"Result: {eval(expression)}";
    except:
        return "Invalid calculation!";


# =========================
# WEATHER
# =========================
def weather(city="nagpur"):
    API_KEY = "8db39e48455c731c34fefbd6e1e6204e";  # replace this
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric";
    
    try:
        response = requests.get(url);
        data = response.json();
        
        if data.get("cod") != 200:
            return "City not found!";
        
        temp = data["main"]["temp"];
        desc = data["weather"][0]["description"];
        
        return f"Weather in {city}: {temp}°C, {desc}";
    
    except:
        return "Error fetching weather";


# =========================
# SUMMARIZER
# =========================
from sumy.summarizers.lsa import LsaSummarizer;
from sumy.parsers.plaintext import PlaintextParser;
from sumy.nlp.tokenizers import Tokenizer;

def summarizer(text):
    try:
        if len(text.split()) < 5:
            return "Text too short to summarize.";
        
        if "." not in text:
            text += ".";
        
        parser = PlaintextParser.from_string(text, Tokenizer("english"));
        summarizer = LsaSummarizer();
        
        summary = summarizer(parser.document, 1);
        sentences = [str(sentence) for sentence in summary];
        
        return sentences[0] if sentences else text;
    
    except:
        return text;
