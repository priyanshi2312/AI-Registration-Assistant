# 🤖 AI Registration Assistant

An intelligent chatbot that assists students in the internship registration process using **Natural Language Processing (NLP)** and **Machine Learning**. The assistant can answer registration-related queries, recognize user intent, extract important information, validate user details, and complete the registration process.



## 📌 Project Overview

The AI Registration Assistant is designed to simplify the internship registration process through conversational AI.

Instead of filling out a traditional registration form, users interact with an intelligent chatbot that understands natural language, identifies the user's intent, extracts important entities such as name, email, and phone number, validates the entered information, and stores the registration details in a JSON file.



## ✨ Features

- 👋 Greeting and Introduction
- 💬 Intent Recognition using Machine Learning
- 🧠 Natural Language Processing (NLP)
- 🏷️ Entity Extraction (Name, Email, Phone Number)
- ✅ Input Validation
- 📝 Student Registration
- 📂 JSON-based Data Storage
- 🎉 Registration Confirmation
- 🔄 Interactive Command-Line Chatbot



## 🛠️ Technologies Used

- Python
- NLTK
- spaCy
- Scikit-learn
- Regular Expressions (Regex)
- JSON
- Object-Oriented Programming (OOP)



## 🧠 Machine Learning Workflow

User Input

↓

Text Preprocessing

↓

TF-IDF Vectorization

↓

Logistic Regression Model

↓

Intent Prediction

↓

Generate Response

↓

Registration Process



## 📂 Project Structure

```text
AI-Registration-Assistant/
│
├── app.py
├── chatbot.py
├── registration.py
├── validation.py
├── entity_extractor.py
├── train_model.py
├── intents.json
├── registrations.json
├── requirements.txt
├── README.md
│
├── models/
│   ├── intent_model.pkl
│   └── vectorizer.pkl
│
└── utils/
    └── preprocess.py
```



## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/AI-Registration-Assistant.git
```

### 2️⃣ Navigate to the project

```bash
cd AI-Registration-Assistant
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Download the spaCy English model

```bash
python -m spacy download en_core_web_sm
```

### 5️⃣ Train the Machine Learning model

```bash
python train_model.py
```

### 6️⃣ Run the chatbot

```bash
python app.py
```



## 💻 Example Conversation

```text
Bot: Hello! Welcome to the AI Registration Assistant.

You: Register me

Bot: Sure! Let's begin your registration.

You: My name is Priyanshi Trehan.
My email is priyanshi@gmail.com.
My phone number is 9876543210.

Bot:
Name detected ✔
Email detected ✔
Phone detected ✔

Bot:
Enter your College Name:
```



## 📸 Project Screenshots

Add screenshots here after running the project.

- Home Screen
- Greeting
- Intent Recognition
- Entity Extraction
- Validation
- Registration Confirmation



## 🚀 Future Enhancements

- Web Interface using Streamlit or Flask
- Database Integration (MySQL/MongoDB)
- Voice-based Chatbot
- Multi-language Support
- Admin Dashboard
- Email Notifications



## 👨‍💻 Author

**Priyanshi Trehan**

B.Tech Student | Maharaja Surajmal Institute of Technology (MSIT)

Interested in AI, Data Science, and Machine Learning.



## 📄 License

This project is developed for learning and educational purposes.