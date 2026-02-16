from llm import classify_input_llm

inputs = [
    "https://www.instagram.com/riya",
    "https://example.com/about",
    "Hello, I want to reset my password",
    "asdkj123!@#",
    "linkedin.com/in/john-doe"
]

for text in inputs:
    print(text, "->", classify_input_llm(text))
