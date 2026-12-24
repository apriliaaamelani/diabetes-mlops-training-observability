# inference.py
import requests
import json
import time
import random

# URL endpoint MLflow Serving
MODEL_URL = "http://127.0.0.1:5000/invocations"

# Contoh data input, tanpa kolom 'diabetes'
sample_input = [
    [0, 80.0, 0, 1, 4, 25.19, 6.6, 140],   # contoh 1
    [1, 45.0, 1, 0, 2, 28.5, 7.1, 160],    # contoh 2
    [0, 60.0, 0, 1, 1, 24.0, 6.2, 130],    # contoh 3
]

def main():
    headers = {"Content-Type": "application/json"}

    # Loop untuk mengirim beberapa request
    for i in range(20):
        # Pilih input secara acak dari sample_input
        features = random.choice(sample_input)
        payload = {"inputs": [features]}

        try:
            response = requests.post(MODEL_URL, headers=headers, data=json.dumps(payload))
            if response.status_code == 200:
                result = response.json()
                print(f"[Request {i+1}] Prediction (diabetes): {result}")
            else:
                print(f"[Request {i+1}] Request failed with status code {response.status_code}")
                print(f"Response: {response.text}")
        except Exception as e:
            print(f"[Request {i+1}] Error: {e}")

        # Delay sedikit supaya tidak spam endpoint terlalu cepat
        time.sleep(0.5)

if __name__ == "__main__":
    main()
