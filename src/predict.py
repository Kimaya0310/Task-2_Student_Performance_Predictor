import joblib
import numpy as np

model = joblib.load("../model/student_model.pkl")


def predict_student(
    studytime,
    failures,
    absences,
    G1,
    G2,
):

    features = np.array(
        [
            [
                studytime,
                failures,
                absences,
                G1,
                G2,
            ]
        ]
    )

    prediction = model.predict(features)[0]

    confidence = max(model.predict_proba(features)[0]) * 100

    result = "PASS" if prediction == 1 else "FAIL"

    return result, round(confidence, 2)


if __name__ == "__main__":

    result, confidence = predict_student(
        3,
        0,
        4,
        14,
        15,
    )

    print(result)

    print(confidence)