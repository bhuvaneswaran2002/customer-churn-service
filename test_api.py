import requests

url = "http://127.0.0.1:5000/predict"

payload = {
    "tenure": 5,
    "monthly_charges": 10,
    "complaints": 6
}

response = requests.post(url, json=payload)

print("Status code:", response.status_code)
print("Response JSON:", response.json())
