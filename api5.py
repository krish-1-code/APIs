#Exchange rates for USD to INR 

import requests 
import matplotlib.pyplot as plt

api_key = "95f266f10fd4d8365718ba09"
base = "USD"
year = 2005
month = 1
day = 12


url = "https://v6.exchangerate-api.com/v6/95f266f10fd4d8365718ba09/latest/USD"
response = requests.get(url)

if response.status_code == 200:
    curr_data = response.json()
    print("MUehe")

else:
    print(f"Can't get the data {response.status_code} error")



UsdInr = curr_data["conversion_rates"]["INR"]
UsdEuro = curr_data["conversion_rates"]["EUR"]
UsdJpy = curr_data["conversion_rates"]["JPY"]
UsdCny = curr_data["conversion_rates"]["CNY"]
UsdJmd = curr_data["conversion_rates"]["JMD"]


#print(f"{curr_data["conversion_rates"]["INR"]}")

Curr_group = ["Indian-rs","Euro","Jap-yen","China-yuan","Jamaica-D"]
price = [UsdInr, UsdEuro, UsdJpy, UsdCny, UsdJmd]

plt.barh(Curr_group,price)
plt.show()
