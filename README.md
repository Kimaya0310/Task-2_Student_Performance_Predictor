# 🎓 Student Performance Predictor using Logistic Regression

A machine learning web application that predicts whether a student is likely to **Pass** or **Fail** based on academic and personal factors. The model is built using **Logistic Regression** and deployed with a simple Flask web interface.

---

## 📌 Project Overview

Educational institutions often need to identify students who may require additional academic support. This project demonstrates how supervised machine learning can be used to predict student performance from historical data.

The application allows users to enter student information through an interactive web interface and instantly receive a prediction with the model's confidence score.

---

## 🚀 Features

- Load and preprocess a student performance dataset
- Perform Exploratory Data Analysis (EDA)
- Train a Logistic Regression classification model
- Evaluate model performance
- Save and reload the trained model using Joblib
- Interactive Flask-based web interface
- Real-time predictions with confidence score
- Responsive and user-friendly UI

---

## 🛠️ Technologies Used

### Programming Language

- Python

### Machine Learning

- Scikit-Learn
- Logistic Regression

### Data Analysis

- Pandas
- NumPy

### Visualization

- Matplotlib
- Seaborn

### Backend

- Flask

### Frontend

- HTML
- CSS
- JavaScript

### Model Persistence

- Joblib

---

## 📂 Project Structure

```
Student-Performance-Predictor/

│
├── dataset/
│   └── student_data.csv
│
├── model/
│   └── student_model.pkl
│
├── notebooks/
│   └── analysis.ipynb
│
├── src/
│   ├── app.py
│   ├── preprocess.py
│   ├── train_model.py
│   └── predict.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── screenshots/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone <repository-url>
```

Navigate into the project

```bash
cd Student-Performance-Predictor
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

Train the model

```bash
cd src
python train_model.py
```

Run the Flask application

```bash
python app.py
```

Open your browser and visit

```
http://127.0.0.1:5000
```

---

## 📊 Machine Learning Workflow

1. Load Dataset
2. Explore Dataset
3. Data Cleaning
4. Feature Engineering
5. Train-Test Split
6. Train Logistic Regression Model
7. Evaluate Performance
8. Save Trained Model
9. Deploy with Flask

---

## 📈 Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix
- Classification Report

---

## 🎯 Future Improvements

- Compare multiple ML algorithms
- Hyperparameter tuning
- Feature importance visualization
- User authentication
- Database integration
- Deploy on Render or Railway
- Add model retraining functionality

---
## Live Demo Link: https://task-2-student-performance-predictor.onrender.com
---
## 👨‍💻 Author

**Kimaya Bhaskar**

B.Tech Computer Science Engineering

Machine Learning | Web Development | Artificial Intelligence

---

## 📄 License

This project is developed for educational and internship purposes.
