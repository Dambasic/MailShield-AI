# 🛡️ MailShield AI

MailShield AI is an AI-powered Email Security and Spam Detection Platform that uses Machine Learning and Natural Language Processing (NLP) to identify spam and phishing emails. The system analyzes email content, detects suspicious patterns, and classifies emails as Spam or Ham (Legitimate), helping users improve email security.

---

## 📌 Features

- 📧 Spam Email Detection
- 🎣 Phishing Email Detection
- 🔍 Email Text Preprocessing
- 🤖 Machine Learning-Based Classification
- 📊 TF-IDF Feature Extraction
- 📝 NLP Text Cleaning
- 🔗 Suspicious URL Detection
- 🚩 Suspicious Keyword Analysis
- 🌐 User-Friendly Web Interface

---

## 🛠️ Tech Stack

### Programming Language
- Python

### Machine Learning
- Scikit-learn

### NLP
- NLTK

### Data Processing
- Pandas
- NumPy

### Data Visualization
- Matplotlib

### Web Framework
- Flask

### Frontend
- HTML
- CSS
- JavaScript

### Version Control
- Git
- GitHub

---

## 📂 Project Structure

```
MailShieldAI/
│
├── app.py
├── train_model.py
├── predict.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── model.pkl
│   └── vectorizer.pkl
│
├── dataset/
│   └── spam.csv
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── utils/
    └── preprocessing.py
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/Dambasic/MailShield-AI.git
```

### Navigate to the project

```bash
cd MailShield-AI
```

### Create a virtual environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Run the Application

Start the Flask server:

```bash
python app.py
```

Then open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 🧠 Machine Learning Workflow

1. Load Email Dataset
2. Data Cleaning
3. Text Preprocessing
4. Tokenization
5. Stopword Removal
6. Stemming
7. TF-IDF Vectorization
8. Model Training
9. Model Evaluation
10. Email Prediction

---

## 📊 Model Pipeline

```
Email
   │
   ▼
Text Cleaning
   │
   ▼
Tokenization
   │
   ▼
Stopword Removal
   │
   ▼
Stemming
   │
   ▼
TF-IDF Vectorization
   │
   ▼
Machine Learning Model
   │
   ▼
Spam / Ham Prediction
```

---

## 📸 Screenshots

Add screenshots of:

- Landing Page
  <img width="3420" height="2214" alt="image" src="https://github.com/user-attachments/assets/9077553f-bc91-4eb1-a675-668f186f6a19" />

- Spam Detection Result
  <img width="3420" height="2214" alt="image" src="https://github.com/user-attachments/assets/2524c27b-99c1-4ee4-9883-a2737b5f11c3" />

- Ham Detection Result
  <img width="3420" height="2214" alt="image" src="https://github.com/user-attachments/assets/e18ba078-408c-4865-9700-cc834091e759" />


---

## 📈 Future Improvements

- Gmail API Integration
- Real-Time Email Monitoring
- Advanced Phishing Detection
- URL Reputation Analysis
- Attachment Malware Detection
- Deep Learning Models (LSTM/BERT)
- User Authentication
- Dashboard & Analytics
- Email Risk Score Visualization

---

## 🎯 Learning Outcomes

This project demonstrates practical implementation of:

- Machine Learning
- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Text Classification
- Flask Web Development
- Model Deployment
- Email Security
- Cybersecurity Fundamentals

---

## 👨‍💻 Author

**Paarth Uttekar**

GitHub: https://github.com/Dambasic

LinkedIn: https://www.linkedin.com/in/paarthuttekar/

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub!
