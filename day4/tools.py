import re;

# =========================
# EXTRACT NUMBERS
# =========================
def extract_numbers(text):
    return list(map(int, re.findall(r"\d+", text)));


# =========================
# ADD
# =========================
def add(numbers):
    return sum(numbers);


# =========================
# AVERAGE
# =========================
def average(numbers):
    if not numbers:
        return "No numbers";
    return sum(numbers) / len(numbers);


# =========================
# MULTIPLY
# =========================
def multiply(numbers):
    result = 1;
    for n in numbers:
        result *= n;
    return result;


# =========================
# SUMMARIZE
# =========================
def summarize(text):
    return f"Summary: {text}";
