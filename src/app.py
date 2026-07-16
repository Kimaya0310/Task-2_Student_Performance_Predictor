from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import os

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)

# -----------------------------
# Load Trained Model
# -----------------------------
MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "../model/student_model.pkl"
)

model = joblib.load(MODEL_PATH)

# -----------------------------
# Home Route
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -----------------------------
# Prediction Route
# -----------------------------
@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = request.get_json()

        studytime = float(data["studytime"])
        failures = float(data["failures"])
        absences = float(data["absences"])
        g1 = float(data["g1"])
        g2 = float(data["g2"])

        features = np.array([
            [
                studytime,
                failures,
                absences,
                g1,
                g2
            ]
        ])

        prediction = model.predict(features)[0]

        probability = model.predict_proba(features)[0]

        confidence = round(max(probability) * 100, 2)

        result = "PASS" if prediction == 1 else "FAIL"

        return jsonify({
            "prediction": result,
            "confidence": confidence
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


# -----------------------------
# Run App
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)