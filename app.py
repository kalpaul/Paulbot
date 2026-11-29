
from flask import Flask
import random
from datetime import datetime
app = Flask(__name__)

PAIRS = [("EUR/USD","🇪🇺",1.0850),("GBP/USD","🇬🇧",1.2650),("USD/JPY","🇯🇵",149.50),("XAU/USD GOLD","🥇",2650.0),("BTC/USD","₿",97000.0),("USD/UGX","🇺🇬",3720.0)]

@app.route("/")
def home():
    cards = ""
    for pair,icon,base in PAIRS:
        price = round(base + random.uniform(-0.01,0.01)*base, 4)
        r = random.random()
        if r > 0.65:
            sig,emoji,color,trend,reason = "BUY","🚀","#00ff88","UPTREND","Price breaking up + RSI strong"
        elif r > 0.35:
            sig,emoji,color,trend,reason = "SELL","🔻","#ff3b30","DOWNTREND","Price breaking down + Resistance hit"
        else:
            sig,emoji,color,trend,reason = "WAIT","⏳","#ffcc00","SIDEWAYS","Market choppy - Wait for clear move"
        conf = random.randint(65,94)
        cards += f'<div style="background:#1a1a1a;border-radius:15px;padding:18px;margin:12px 0;border-left:6px solid {color}"><div style="font-size:22px;font-weight:bold">{icon} {pair}</div><div style="font-size:28px;margin:5px">${price}</div><div style="font-size:26px;font-weight:bold;padding:8px;border-radius:10px;display:inline-block;background:{color};color:black">{sig} {emoji}</div><div style="color:#aaa;font-size:14px;margin-top:6px">Confidence: {conf}% - Trend: {trend}</div><div style="font-size:13px;color:#ccc;margin-top:6px">{reason}</div></div>'
    now = datetime.now().strftime("%H:%M:%S")
    html = f'<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>PAULBOT PRO</title></head><body style="background:#0a0a0a;color:white;font-family:Arial;text-align:center;margin:0;padding:15px"><h1 style="font-size:32px">🤖 PAUL<span style="color:#00ff88">BOT</span> PRO</h1><div style="color:#888;font-size:13px">🔴 <b style="color:#00ff88">LIVE</b> - Updated: {now} - Kampala</div><button style="background:#00ff88;color:black;padding:12px 25px;border-radius:25px;font-weight:bold;border:none;font-size:16px;margin-top:10px" onclick="location.reload()">🔄 REFRESH SIGNALS</button>{cards}<p style="color:#666;font-size:12px">⚠️ Demo signals - Always use Stop Loss - Made by Kalpaul</p></body></html>'
    return html

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
