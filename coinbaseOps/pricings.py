#-------------------------------------------------------------------------------------------------------
#-------------------------PUBLIC API CALL
#-------------------------------------------------------------------------------------------------------

import requests

def get_btc_price(currency="EUR"):
    url = f"https://api.coinbase.com/v2/prices/BTC-{currency}/spot"
    response = requests.get(url)
    data = response.json()
    return float(data["data"]["amount"])

if __name__ == "__main__":
    price = get_btc_price()
    print(f"Prezzo attuale BTC/EUR: {price} €")