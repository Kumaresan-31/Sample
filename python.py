import requests

api = "381cddd05903ecaa631e614b"

fromc = str(input("Enter from currency: "))
toc = str(input("Enter to currency: "))
amount = float(input("Enter amount: "))
url = f"https://v6.exchangerate-api.com/v6/{api}/pair/{fromc}/{toc}/{amount}"
response = requests.get(url)
data = response.json()

try:
    print(data["conversion_result"])

except:
    print("Failed")