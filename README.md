LLM Input Classifier


A lightweight AI-based input classifier that detects whether a given input is:

Social Media URL
General URL
Plain Text
Other Content

The system uses a rule-based approach (regex) for fast detection and a free open-source LLM fallback for edge cases.

📌 Project Overview
This project was developed to research and prototype a lightweight AI-based classifier that identifies different types of user inputs using rule-based intelligence and open-source LLM models.

The application provides:

✅ Fast URL detection using rules
✅ AI fallback using LLaMA model
✅ Confidence score output
✅ Interactive web UI
✅ Real-time classification

⚙️ Features
Rule-based classification for high speed
Open-source LLM fallback (LLaMA)
Flask backend API
Simple web interface
Confidence score display
Input history tracking
Loading indicator UI

🏗️ Tech Stack
Backend: Python, Flask
AI Model: Meta LLaMA (HuggingFace Transformers)
Frontend: HTML, CSS, JavaScript
Libraries:
transformers
torch
flask
regex

📂 Project Structure
llm-input-classifier
│
├── app.py
├── llm.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
🧠 How It Works

Step 1 — Rule-Based Detection (Primary)
The system first checks:
Social media domains → Social Media URL
URLs with domain format → General URL
Multi-word text → Plain Text
This ensures fast and efficient classification.

Step 2 — LLM Fallback (Secondary)
If rule-based detection fails:
Input is passed to LLaMA model
Model predicts category
Best match returned as result

Step 3 — API Response
Backend returns:
{
  "result": "Plain Text",
  "confidence": 0.95
}

▶️ How to Run the Project
1. Clone Repository
git clone <repo-url>
cd llm-input-classifier
2. Install Dependencies
pip install -r requirements.txt
3. Run Application
python app.py
4. Open in Browser
http://localhost:5000
🧪 Example Inputs
Social Media URL
instagram.com/user
facebook.com/profile
General URL
google.com
example.org
Plain Text
This is a simple text message
Other
@#$$%^12345


📊 Output
Classification result
Confidence score
Last input history

🎯 Use Cases
Input validation systems
URL filtering tools
AI moderation pipelines
Data preprocessing
Security and monitoring systems

🔮 Future Improvements
More input categories
Better confidence estimation
Model optimization
Deployment support
Database logging
