print("🔥 NEW LLM.PY LOADED 🔥")

import re
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_NAME = "meta-llama/Llama-3.2-1B-Instruct"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    device_map="auto",
    torch_dtype=torch.float32
)

model.eval()

SOCIAL_DOMAINS = [
    "instagram.com",
    "facebook.com",
    "twitter.com",
    "x.com",
    "linkedin.com",
    "youtube.com"
]

# ---------------- RULE BASED ----------------
def regex_classify(text: str):
    t = text.strip().lower()
    print("DEBUG INPUT:", t)

    for d in SOCIAL_DOMAINS:
        if d in t and " " not in t:
            return "Social Media URL", 0.99

    if "." in t and " " not in t:
        return "General URL", 0.95

    words = re.findall(r"[a-zA-Z]+", t)
    if len(words) >= 3 and " " in t:
        return "Plain Text", 0.90

    return None, None


# ---------------- LLM FALLBACK ----------------
def classify_input_llm(text: str):
    label, confidence = regex_classify(text)
    if label:
        return label, confidence

    prompt = f"""
Classify the input into ONLY ONE category:

Social Media URL
General URL
Plain Text
Other

Return ONLY the category name.

Input:
{text}

Answer:
"""

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    with torch.no_grad():
        output = model.generate(
            **inputs,
            max_new_tokens=5,
            do_sample=False
        )

    decoded = tokenizer.decode(output[0], skip_special_tokens=True)

    # 🔥 IMPORTANT: only last line
    answer = decoded.split("Answer:")[-1].strip().lower()

    if answer.startswith("social"):
        return "Social Media URL", 0.70
    if answer.startswith("general"):
        return "General URL", 0.70
    if answer.startswith("plain"):
        return "Plain Text", 0.70

    return "Other", 0.60
