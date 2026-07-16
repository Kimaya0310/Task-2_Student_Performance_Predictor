from preprocess import load_and_preprocess

from sklearn.model_selection import train_test_split

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import *

import joblib

import os

X, y = load_and_preprocess("E:\Decodelabs_Internship_Projects\Task-2\dataset\student-mat.csv")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
)

model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))

print(classification_report(y_test, predictions))

print(confusion_matrix(y_test, predictions))

os.makedirs("../model", exist_ok=True)

joblib.dump(model, "../model/student_model.pkl")

print("Model Saved!")