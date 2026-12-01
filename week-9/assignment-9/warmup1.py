import requests

response  = requests.get('https://api.agify.io/?name=michael')
data = response.json()
print("Status code:", response.status_code)
print("Response:", data)