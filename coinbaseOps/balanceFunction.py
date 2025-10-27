#-------------------------------------------------------------------------------------------------------
#------------------------- CB API CALLING - GETTING THE BALANCE
#-------------------------------------------------------------------------------------------------------


import time
import hmac
import hashlib
import requests
import base64
import json
from typing import Dict

# Inserisci le tue credenziali qui
API_KEY = "la_tua_api_key"
API_SECRET = "la_tua_api_secret"
API_PASSPHRASE = "la_tua_api_passphrase"

API_URL = "https://api.coinbase.com/api/v3"

def _sign_request(timestamp: str, method: str, request_path: str, body: str = "") -> Dict[str, str]:
    message = f"{timestamp}{method.upper()}{request_path}{body}"
    hmac_key = base64.b64decode(API_SECRET)
    signature = hmac.new(hmac_key, message.encode(), hashlib.sha256)
    signature_b64 = base64.b64encode(signature.digest()).decode()
    return signature_b64

def get_accounts():
    request_path = "/brokerage/accounts"
    method = "GET"
    timestamp = str(int(time.time()))
    signature = _sign_request(timestamp, method, request_path)
    
    headers = {
        "CB-ACCESS-KEY": API_KEY,
        "CB-ACCESS-SIGN": signature,
        "CB-ACCESS-TIMESTAMP": timestamp,
        "CB-ACCESS-PASSPHRASE": API_PASSPHRASE,
        "Content-Type": "application/json",
    }

    response = requests.get(API_URL + request_path, headers=headers)
    return response.json()

if __name__ == "__main__":
    accounts = get_accounts()
    print(json.dumps(accounts, indent=2))
