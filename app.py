from flask import Flask, request, jsonify
import joblib
import pandas as pd

# Load the saved model and feature columns
model = joblib.load("churn_model.pkl")
feature_columns = joblib.load("feature_columns.pkl")

app = Flask(__name__)

def predict_churn_from_dict(data: dict) -> int:
    """
    data = {"tenure": ..., "monthly_charges": ..., "complaints": ...}
    returns 1 if likely to churn, 0 if likely to stay
    """
    # Convert dict to DataFrame and align columns
    df = pd.DataFrame([data])[feature_columns]
    pred = model.predict(df)[0]
    return int(pred)

@app.route("/predict", methods=["POST"])
def predict():
    """
    Expect JSON like:
    {
      "tenure": 2,
      "monthly_charges": 1800,
      "complaints": 3
    }
    """
    payload = request.get_json()

    # Basic validation
    required_keys = ["tenure", "monthly_charges", "complaints"]
    if not all(k in payload for k in required_keys):
        return jsonify({"error": "Missing keys. Need tenure, monthly_charges, complaints"}), 400

    result = predict_churn_from_dict(payload)

    return jsonify({
        "input": payload,
        "churn": result   # 1 = likely churn, 0 = likely stay
    })

if __name__ == "__main__":
    app.run(debug=True)
