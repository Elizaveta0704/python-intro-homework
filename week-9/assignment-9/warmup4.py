import requests
url = 'https://thisurldoesnotexist.example.com'
try:
    response = requests.get(url,timeout=10)
    if response.status_code == 200:
        print(f"Request succeeded: status {response.status_code}")
    else:
        print(f"Request failed: status {response.status_code}")
     
except requests.exceptions.RequestException:
    print("Network error")