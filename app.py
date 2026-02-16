from flask import Flask, render_template, request, jsonify
from llm import classify_input_llm

app = Flask(__name__)

# 1️⃣ Page render karne ke liye
@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


# 2️⃣ AJAX / fetch ke liye (YAHAN jsonify add hota hai)
@app.route("/classify", methods=["POST"])
def classify():
    data = request.get_json()
    text = data.get("text", "")

    label, score = classify_input_llm(text)  
    # agar tumhara function sirf label deta hai,
    # to score = 1.0 rakh sakti ho

    return jsonify({
        "result": label,
        "confidence": score
    })


if __name__ == "__main__":
    app.run(debug=True)
