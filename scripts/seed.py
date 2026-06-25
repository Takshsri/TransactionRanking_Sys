import os
import random
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv(
    "BASE_URL",
    "http://127.0.0.1:8000"
)

for i in range(1, 101):

    user_id = f"user{i}"
    num_transactions = random.randint(1, 10)

    for j in range(num_transactions):

        payload = {
            "transaction_id": f"TXN_{i}_{j}",
            "user_id": user_id,
            "amount": random.randint(100, 10000)
        }

        response = requests.post(
            f"{BASE_URL}/transaction/",
            json=payload
        )

        if response.status_code != 200:
            print(f"Failed: {payload['transaction_id']} -> {response.text}")

print("100 users created successfully")