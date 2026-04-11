# 🩺 MediScan AI — Symptom-Based Disease Prediction System

## 📌 Overview

MediScan AI is an intelligent healthcare web application that analyzes user-input symptoms and predicts possible diseases using machine learning.

It also includes an AI-powered chatbot that helps users understand their condition and provides general health guidance.

---

## 🚀 Features

* 🔍 Symptom-based disease prediction
* 📊 Top 3 possible diseases with probability
* 📖 Detailed disease description
* 💊 Recommended precautions
* ⚠ Severity score with risk level (Low / Moderate / High)
* 🤖 AI Health Chatbot for follow-up questions
* 🎨 Modern dark-themed interactive UI (Streamlit)

---

## 🧠 Technologies Used

* Python
* Streamlit
* Machine Learning (Pickle Model)
* NumPy
* Google Gemini API (Generative AI Chatbot)

---

## ⚙ How It Works

1. User selects symptoms from the list
2. System converts symptoms into a vector
3. Machine learning model predicts disease
4. Displays:

   * Most likely disease
   * Top 3 predictions
   * Description & precautions
5. Severity score is calculated based on symptom importance
6. AI chatbot provides additional assistance

---

## 📂 Project Files

* `app.py` → Main application
* `model.pkl` → Trained ML model
* `symptoms.pkl` → Symptom list
* `description.pkl` → Disease descriptions
* `precautions.pkl` → Safety precautions
* `severity.pkl` → Symptom severity data

---

## ▶️ How to Run

```bash
pip install streamlit numpy google-generativeai
streamlit run app.py
```

---

## ⚠ Disclaimer

This application is for informational purposes only and is not a substitute for professional medical advice. Always consult a qualified healthcare professional.

---

## 👨‍💻 Author

Rudra Patel
AIML Engineering Student
