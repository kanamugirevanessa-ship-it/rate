from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import joblib
import pandas as pd

app = Flask(__name__)
CORS(app)  # Enable CORS

# Load trained model
model = joblib.load("job_demand_forecast_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    # Convert JSON to DataFrame
    input_df = pd.DataFrame([{
        "industry": data["industry"],
        "experience_years": data["experience_years"],
        "education_level": data["education_level"],
        "remote_work": data["remote_work"],
        "company_size": data["company_size"],
        "skill_score": data["skill_score"]
    }])

    # Make prediction
    prediction = model.predict(input_df)[0]

    return jsonify({
        "job_demand_score": round(float(prediction), 2)
    })

if __name__ == "__main__":
    app.run(debug=True)
