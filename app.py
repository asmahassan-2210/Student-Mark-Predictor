import os
import joblib
import numpy as np
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

MODEL_PATH = os.path.join("model", "student_model.pkl")

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"Trained model not found at '{MODEL_PATH}'. Run 'python train.py' first."
    )

model = joblib.load(MODEL_PATH)


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", prediction=None, hours=None, error=None)


@app.route("/predict", methods=["POST"])
def predict():
    try:
        if request.is_json:
            data = request.get_json(silent=True) or {}
            raw_hours = data.get("hours")
        else:
            raw_hours = request.form.get("hours")

        if raw_hours is None or str(raw_hours).strip() == "":
            raise ValueError("Please enter a valid number of study hours.")

        hours = float(raw_hours)
        if hours < 0:
            raise ValueError("Study hours cannot be negative.")

        features = np.array([[hours]], dtype=float)
        predicted_marks = float(model.predict(features)[0])
        predicted_marks = round(predicted_marks, 2)

        if request.is_json:
            return jsonify({"hours": hours, "predicted_marks": predicted_marks})

        return render_template(
            "index.html",
            prediction=predicted_marks,
            hours=hours,
            error=None,
        )

    except ValueError as exc:
        if request.is_json:
            return jsonify({"error": str(exc)}), 400
        return render_template("index.html", prediction=None, hours=None, error=str(exc))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)