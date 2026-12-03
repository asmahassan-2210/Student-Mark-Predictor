# Student Marks Predictor

A machine learning web application built with **Flask** and **Scikit-Learn** that predicts a student's exam marks based on daily study hours. Features a responsive glassmorphism UI with an interactive study-hours slider, quick-pick presets, an animated circular score gauge, a JSON REST endpoint, and Docker support.

## Features

- **Linear Regression Model:** Trained on study hours vs. exam scores using `scikit-learn` and serialized with `joblib`.
- **Interactive Web Interface:** Dark-mode glassmorphism card with synced numeric input, range slider, preset hour chips, and an animated SVG progress gauge.
- **Form & JSON API Support:** `/predict` accepts both HTML form submissions and `application/json` payloads.
- **Containerized Deployment:** Ready to build and run with Gunicorn inside Docker.

## Project Structure

```text
student-marks-predictor/
├── model/
│   └── student_model.pkl     # Serialized LinearRegression model
├── templates/
│   └── index.html            # Frontend UI
├── app.py                    # Flask web server & prediction API
├── train.py                  # Model training script
├── requirements.txt          # Python dependencies
├── Dockerfile.vercel         # Production Docker configuration
├── .gitignore
└── README.md

Tech Stack
Backend: Python, Flask, Gunicorn

Machine Learning: Scikit-Learn, NumPy, Joblib

Frontend: HTML5, CSS3, Vanilla JavaScript

Containerization: Docker

Getting Started (Local Setup)
1. Clone the repository
Bash
git clone [https://github.com/asmahassan-2210/student-marks-predictor.git](https://github.com/asmahassan-2210/student-marks-predictor.git)
cd student-marks-predictor

2. Create and activate a virtual environment
Windows (PowerShell):

PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1
macOS / Linux:

Bash
python3 -m venv venv
source venv/bin/activate
3. Install dependencies
Bash
pip install -r requirements.txt
4. Train the model
Bash
python train.py
This generates model/student_model.pkl.

5. Run the Flask app
Bash
python app.py
Open http://127.0.0.1:5000 in your browser.

Running with Docker
Build the Docker image (trains the model automatically during build) and start the container on port 8080:

Bash
docker build -f Dockerfile.vercel -t student-marks-app .
docker run -p 8080:8080 student-marks-app
Open http://127.0.0.1:8080 in your browser.

API Usage
You can query the /predict endpoint directly with JSON:

Bash
curl -X POST [http://127.0.0.1:5000/predict](http://127.0.0.1:5000/predict) \
  -H "Content-Type: application/json" \
  -d '{"hours": 6.5}'
Sample Response:

JSON
{
  "hours": 6.5,
  "predicted_marks": 75.0
}

*(Note: Update the repository URL in `git clone` once you create the repo on GitHub.)*

## Author
ASMA HASSAN