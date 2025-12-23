import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

print("Status code:", response.status_code)

data = response.json()

print("Title:", data["title"])
print("Body:", data["body"])

import requests

url = "https://jsonplaceholder.typicode.com/posts"

payload = {
    "title": "Vazifa bajarildi",
    "body": "POST so‘rov orqali yuborildi",
    "userId": 1
}

response = requests.post(url, json=payload)

print("POST status:", response.status_code)
print("POST javob:", response.json())












