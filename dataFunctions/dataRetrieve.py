#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script di esempio:
  - recupera i prezzi storici (daily) di Bitcoin usando CoinGecko
  - li salva in un DataFrame Pandas
  - traccia un grafico con matplotlib
"""

import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# -------------------------------------------------------------
# 1. Configurazione
# -------------------------------------------------------------
CRYPTO_ID   = "bitcoin"          # ID CoinGecko (btc, ethereum, etc.)
CURRENCY    = "usd"              # Valuta di riferimento
DURATION_DAYS = 365              # Numero di giorni da visualizzare

# -------------------------------------------------------------
# 2. Recupero dati dallo storico
# -------------------------------------------------------------
def get_historical_data(crypto_id: str, vs_currency: str, days: int) -> pd.DataFrame:
    """
    Recupera i prezzi storici di `crypto_id` rispetto a `vs_currency`
    per gli ultimi `days` giorni tramite CoinGecko.
    Restituisce un DataFrame con colonne ["date", "price"].
    """
    url = f"https://api.coingecko.com/api/v3/coins/{crypto_id}/market_chart"
    params = {
        "vs_currency": vs_currency,
        "days": days,
        "interval": "daily"          # daily prices
    }
    resp = requests.get(url, params=params)
    resp.raise_for_status()        # lancia un errore se qualcosa va storto
    
    # CoinGecko restituisce una lista di [timestamp, prezzo]
    prices = resp.json()["prices"]
    
    # Trasforma in DataFrame
    df = pd.DataFrame(prices, columns=["timestamp", "price"])
    df["date"] = pd.to_datetime(df["timestamp"], unit='ms')
    df.drop(columns="timestamp", inplace=True)
    df.set_index("date", inplace=True)
    return df

# -------------------------------------------------------------
# 3. Plot dei prezzi
# -------------------------------------------------------------
def plot_price_history(df: pd.DataFrame, title: str = None):
    """Traccia il grafico dei prezzi."""
    plt.figure(figsize=(12, 6))
    plt.plot(df.index, df["price"], marker="o", linestyle="-", markersize=3)
    plt.title(title or f"Previsioni di prezzo per {CRYPTO_ID.upper()}")
    plt.xlabel("Data")
    plt.ylabel(f"Prezzo in {CURRENCY.upper()}")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()

# -------------------------------------------------------------
# 4. Esecuzione principale
# -------------------------------------------------------------
def dataLoad():
    try:
        df_prices = get_historical_data(CRYPTO_ID, CURRENCY, DURATION_DAYS)
        print(df_prices.head())
        plot_price_history(df_prices, title=f"Prezzo di {CRYPTO_ID.title()} ({DURATION_DAYS} giorni)")
    except Exception as e:
        print(f"Errore: {e}")
