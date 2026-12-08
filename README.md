# 🩺 MediScan AI – Symptom-Based Disease Prediction

An AI-powered health assistance application that predicts possible diseases based on user-selected symptoms, provides health-related information, and offers an interactive AI chatbot.

## 📌 Project Overview

MediScan AI is a Machine Learning-based application designed to help users understand possible health conditions based on their reported symptoms.

The application analyzes selected symptoms and generates the top three possible disease predictions along with their probabilities. It also provides disease descriptions, precautions, severity assessments, and an AI-powered chatbot using Google's Gemini API.

The project combines Machine Learning and Generative AI in an interactive Streamlit web application.

## ✨ Key Features

- **Symptom-Based Disease Prediction:** Predicts possible diseases based on user-selected symptoms.
- **Top 3 Predictions:** Displays the three most likely disease predictions with probabilities.
- **Disease Information:** Provides descriptions and precautions related to predicted diseases.
- **Severity Assessment:** Calculates a symptom severity score and categorizes it into Low, Moderate, or High levels.
- **AI Health Chatbot:** Provides an interactive chatbot powered by Google Gemini API.
- **Interactive Interface:** User-friendly dark-themed interface built using Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| NumPy | Numerical operations |
| Pickle | Model and data serialization |
| Scikit-learn | Machine Learning model support |
| Google Gemini API | AI chatbot integration |

## ⚙️ How It Works

1. The user selects symptoms from the application.
2. The selected symptoms are processed into the required model input.
3. The trained Machine Learning model predicts possible diseases.
4. The application displays the top three predictions with probabilities.
5. Disease descriptions and precautions are presented.
6. A severity score is calculated based on the selected symptoms.
7. Users can interact with the Gemini-powered chatbot for additional health-related information.

## 🧠 Machine Learning

The application uses a previously trained Machine Learning model to generate disease predictions.

The saved model and supporting data files are loaded using Python's Pickle module.

Supporting files include:

- `model.pkl`
- `symptoms.pkl`
- `description.pkl`
- `precautions.pkl`
- `severity.pkl`

## 📁 Project Structure

```text
MediScan-AI/
│
├── app.py
├── train_model.py
├── model.pkl
├── symptoms.pkl
├── description.pkl
├── precautions.pkl
├── severity.pkl
│
├── requirements.txt
├── README.md
└── .gitignore
```

*The structure above represents the main project files. Keep your actual dataset and other folders in their existing locations.*

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rudrajpatel1802/Symptoms-based-Disease-prediction.git
```

### 2. Navigate to the Project Folder

```bash
cd Symptoms-based-Disease-prediction
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API

The chatbot requires a valid Google Gemini API key.

Configure your own API key locally before running the application. Never publish your private API key in a public repository.

### 5. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your default web browser.

## 📊 Application Output

The application provides:

- Predicted disease names.
- Top three prediction probabilities.
- Disease descriptions.
- Recommended precautions.
- Symptom severity assessment.
- AI chatbot interaction.

## 🔮 Future Improvements

- Improve prediction performance using additional Machine Learning approaches.
- Expand the symptom and disease dataset.
- Improve the user interface and visualization.
- Add more comprehensive health information.
- Explore multilingual support.
- Improve chatbot response quality and context handling.

## ⚠️ Disclaimer

MediScan AI is an educational project developed for learning and demonstration purposes.

Its predictions are not medical diagnoses and should not replace professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional regarding health concerns.

## 👨‍💻 Author

**Rudra Patel**

- GitHub: [@rudrajpatel1802](https://github.com/rudrajpatel1802)

---

⭐ If you find this project interesting, consider giving the repository a star!
