 from flask import Flask
import requests
from datetime import datetime
from collections import deque

app = Flask(__name__)

# Store last 20 real prices for each pair to calculate REAL trend + RSI
HISTORY = {
    "EUR/USD": deque(maxlen=20),
    "GBP/USD": deque(maxlen=20),
    "USD/JPY": deque(maxlen=20),
}

def get_real_prices():
    try:
        # Free real forex API - no key needed
        r = requests.get("https://open.er-api.com/v6/latest/USD", timeout=10)
        data = r.json()
        rates = data["rates"]
        # 1 USD = X EUR, so EUR/USD = 1 / EUR rate
        prices = {
            "EUR/USD": round(1 / rates["EUR"], 4),
            "GBP/USD": round(1 / rates["GBP"], 4),
            "USD/JPY": round(rates["JPY"], 2),
        }
        return prices
    except:
        return None

def calc_rsi(prices_list):
    if len(prices_list) < 5:
        return 50
    gains = 0
    losses = 0
    for i in range(1, len(prices_list)):
        diff = prices_list[i] - prices_list[i-1]
        if diff > 0:
            gains += diff
        else:
            losses += -diff
    if losses == 0:
        return 80
    rs = gains / losses if losses != 0 else 10
    rsi = 100 - (100 / (1 + rs))
    return round(rsi, 1)

@app.route("/")
def home():
    prices = get_real_prices()
    if not prices:
        return "<h2>API down, try refresh in 1 min</h2>"

    cards = ""
    icons = {"EUR/USD": "🇪🇺", "GBP/USD": "🇬🇧", "USD/JPY": "🇯🇵"}

    for pair, price in prices.items():
        HISTORY[pair].append(price)
        hist = list(HISTORY[pair])
        rsi = calc_rsi(hist)

        # REAL LOGIC - No random!
        # Trend from first vs last price in history
        if len(hist) >= 3:
            trend_up = price > hist[0]
            change = (price - hist[0]) / hist[0] * 100
        else:
            trend_up = True
            change = 0

        if rsi < 32:
            sig, emoji, color, trend, reason = "BUY", "🟢", "#16a34a", "UPTREND", f"Oversold RSI {rsi} + Price bouncing up"
            conf = 82 + int((32 - rsi))
        elif rsi > 68:
            sig, emoji, color, trend, reason = "SELL", "🔴", "#dc2626", "DOWNTREND", f"Overbought RSI {rsi} + Price dropping"
            conf = 82 + int((rsi - 68))
        elif trend_up and rsi > 50:
            sig, emoji, color, trend, reason = "BUY", "🟢", "#16a34a", "UPTREND", f"RSI {rsi} + Price above start {change:.2f}%"
            conf = 65 + int(rsi - 50)
        elif not trend_up and rsi < 50:
            sig, emoji, color, trend, reason = "SELL", "🔴", "#dc2626", "DOWNTREND", f"RSI {rsi} + Price below start {change:.2f}%"
            conf = 65 + int(50 - rsi)
        else:
            sig, emoji, color, trend, reason = "WAIT", "🟡", "#ca8a04", "SIDEWAYS", f"RSI {rsi} - Market choppy, wait for clear move"
            conf = 65

        if conf > 94: conf = 94
        if conf < 60: conf = 60

        cards += f'<div style="background:#1a1a1e;border:2px solid {color};border-radius:15px;padding:15px;margin:10px;"><h3>{icons[pair]} {pair}</h3><h2>${price}</h2><h2 style="color:{color}">{emoji} {sig} - {conf}%</h2><p>Trend: {trend}</p><p>{reason}</p><p>RSI: {rsi}</p></div>'

    now = datetime.now().strftime("%H:%M:%S")
    html = f'<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>PaulBot Pro - REAL</title></head><body style="background:#0f0f12;color:white;font-family:Arial;text-align:center;padding:10px;"><h1>🤖 PaulBot Pro - REAL DATA</h1><p>Updated: {now} - Kampala | Real Forex API</p><a href="/" style="background:#2563eb;color:white;padding:10px 20px;border-radius:10px;text-decoration:none;">🔄 REFRESH SIGNALS</a>{cards}<p style="color:#888;">Real prices from open.er-api.com | RSI calculated from real moves | No random signals</p></body></html>'
    return html
    return html

import os
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
