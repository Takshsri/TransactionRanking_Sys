import random
import requests
from dotenv import load_dotenv
import os
load_dotenv()
BASE_URL = os.getenv("BASE_URL")

for i in range(1, 101):

    user_id = f"user{i}"
    num_transactions = random.randint(1, 10)

    for j in range(num_transactions):

        payload = {
            "transaction_id": f"TXN_{i}_{j}",
            "user_id": user_id,
            "amount": random.randint(100, 10000)
        }

        requests.post(
            f"{BASE_URL}/transaction/",
            json=payload
        )

print("100 users created successfully")