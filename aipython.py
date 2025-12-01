import joblib
import mysql.connector
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# 1️⃣ Connect to MySQL Database
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bhuvanes@02",     # your password
    database="telecom"
)

# 2️⃣ Read SQL table into Pandas
df = pd.read_sql("SELECT * FROM customers", connection)
connection.close()

print("Data from DB:")
print(df)

# 3️⃣ Features (X) and Target (y)
X = df[["tenure", "monthly_charges", "complaints"]]  # inputs
y = df["churn"]                                      # output (0 or 1)

print("\nClass counts in y (how many 0 and 1):")
print(y.value_counts())

# 4️⃣ Create and train the model on ALL data (no train/test split for now)
model = LogisticRegression()
model.fit(X, y)

# 5️⃣ Make predictions on the SAME data (just for demo)
y_pred = model.predict(X)

print("\nPredictions on full data:", y_pred.tolist())
print("Actual labels:", y.tolist())

# 6️⃣ Evaluate the model on full data
print("\nAccuracy on full data:", accuracy_score(y, y_pred))
print("\nClassification Report:\n", classification_report(y, y_pred, zero_division=0))

# 7️⃣ Save the trained model and feature columns to files
joblib.dump(model, "churn_model.pkl")
joblib.dump(list(X.columns), "feature_columns.pkl")

print("\nModel and feature columns saved to 'churn_model.pkl' and 'feature_columns.pkl'")

# 8️⃣ Load the saved model and use it again (demo)
loaded_model = joblib.load("churn_model.pkl")
loaded_columns = joblib.load("feature_columns.pkl")

# New customer data
new_customer = {
    "tenure": 1,
    "monthly_charges": 2000.0,
    "complaints": 4
}


# Make sure columns are in the same order as training
new_customer_df = pd.DataFrame([new_customer])[loaded_columns]

loaded_pred = loaded_model.predict(new_customer_df)[0]

if loaded_pred == 1:
    print("\n[Loaded model] New customer is LIKELY TO CHURN (leave).")
# 9️⃣ Helper function to predict churn for any customer using the saved model
def predict_churn(tenure, monthly_charges, complaints):
    """
    Returns 1 if likely to churn, 0 if likely to stay.
    """
    # Load model and columns
    loaded_model = joblib.load("churn_model.pkl")
    loaded_columns = joblib.load("feature_columns.pkl")

    # Build a one-row DataFrame
    new_customer = {
        "tenure": tenure,
        "monthly_charges": monthly_charges,
        "complaints": complaints
    }
    new_df = pd.DataFrame([new_customer])[loaded_columns]

    pred = loaded_model.predict(new_df)[0]
    return int(pred)


# 🔟 Example: call the function
result = predict_churn(2, 1800.0, 3)

if result == 1:
    print("\n[predict_churn()] Result: LIKELY TO CHURN (leave).")
else:
    print("\n[predict_churn()] Result: LIKELY TO STAY.")



