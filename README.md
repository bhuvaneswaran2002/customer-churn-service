📊 Customer Churn Prediction API

A simple AI + Python + MySQL + Flask project that predicts whether a customer will churn (leave) or stay based on their behavior.

This project includes:

🐍 Python Machine Learning Model

🤖 Logistic Regression (AI Model)

🛢️ MySQL Database Integration

🔌 Flask REST API

🗂️ Postman Testing

☁️ Future-ready for AWS Deployment

🚀 1. Project Overview

Customer churn prediction is used in telecom, banking, OTT platforms, and e-commerce companies to identify customers likely to leave.

Your model predicts churn using:

Feature	Meaning
tenure	How many months customer stayed
monthly_charges	Monthly bill amount
complaints	Number of complaints

Model Output:

1 → Customer will churn (leave)

0 → Customer will stay

🧠 2. Tech Stack
Languages & Libraries

Python

Pandas

Scikit-learn

Joblib

Flask

Database

MySQL

Tools

Postman

Git

PyCharm / VSCode

🗄️ 3. Project File Structure
customer-churn-service/
│
├── aipython.py              # ML model training code
├── app.py                   # Flask API (predict endpoint)
├── test_api.py              # Python API tester
├── churn_model.pkl          # Saved trained model
├── feature_columns.pkl      # Saved feature names
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation

🧪 4. How to Train the Model

Run:

python aipython.py


This will:

Load data from MySQL

Train Logistic Regression model

Save model → churn_model.pkl

Save feature list → feature_columns.pkl

Test predictions

🔌 5. Run the Flask API

Start the API:

python app.py


Server will run at:

http://127.0.0.1:5000/predict

📨 6. Send POST request (using Postman)

URL:

POST http://127.0.0.1:5000/predict


Body (JSON):

{
  "tenure": 12,
  "monthly_charges": 800,
  "complaints": 0
}


Sample Response:

{
  "input": {
    "tenure": 12,
    "monthly_charges": 800,
    "complaints": 0
  },
  "churn": "LIKELY TO STAY"
}

📦 7. Requirements (install all)

Create a requirements.txt file:

flask
pandas
mysql-connector-python
scikit-learn
joblib
requests


Install everything:

pip install -r requirements.txt

☁️ 8. Future Enhancements

You can also deploy to:

AWS EC2

AWS Lambda

Docker

Kubernetes

🧑‍💻 Author

Bhuvaneswaran
AI & Cloud Engineering Enthusiast
📧 bhuvaneswaran0610@gmail.com
