from flask import Flask
import random, datetime
from flask import Flask, render_template_string
import random
from datetime import datetime

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PAULBOT PRO</title>
<style>
body{background:#0a0a0a;color:white;font-family:Arial;text-align:center;margin:0;padding:15px}
h1{font-size:32px;margin:10px} h1 span{color:#00ff88}
.sub{color:#888;font-size:13px}
.card{background:#1a1a1a;border-radius:15px;padding:18px;margin:12px 0;border-left:6px solid #333}
.card.SELL{border-color:#ff3b30} .card.BUY{border-color:#00ff88} .card.WAIT{border-color:#ffcc00}
.pair{font-size:22px;font-weight:bold} .price{font-size:28px;margin:5px}
.sig{font-size:26px;font-weight:bold;padding:8px;border-radius:10px;display:inline-block;margin:8px}
.SELL .sig{background:#ff3b30} .BUY .sig{background:#00ff88;color:black} .WAIT .sig{background:#ffcc00;color:black}
.conf{color:#aaa;font-size:14px} .reason{font-size:13px;color:#ccc;margin-top:6px}
.live{color:#00ff88;font-weight:bold} .btn{background:#00ff88;color:black;padding:12px 25px;border-radius:25px;font-weight:bold;border:none;font-size:16px;margin-top:10px}
</style>
</head>
<body>
<h1>🤖 PAUL<span>BOT</span> PRO</h1>
<div class="sub">🔴 <span class="live">LIVE</span> • Updated: {{time}} • Kampala Time</div>
<button class="btn" onclick="location.reload()">🔄 REFRESH SIGNALS</button>
{% for s in signals %}
<div class="card {{s.signal}}">
<div class="pair">{{s.icon}} {{s.pair}}</div>
<div class="price">${{s.price}}</div>
<div class="sig">{{s.signal}} {{s.emoji}}</div>
<div class="conf">Confidence: {{s.conf}}% • Trend: {{s.trend}}</div>
<div class="reason">{{s.reason}}</div>
</div>
{% endfor %}
<p style="color:#666;font-size:12px">⚠️ Demo signals - Always use Stop Loss • Made by Kalpaul</p>
</body>
</html>
"""

PAIRS = [
    ("EUR/USD","🇪🇺",1.0850),("GBP/USD","🇬🇧",1.2650),
    ("USD/JPY","🇯🇵",149.50),("XAU/USD GOLD","🥇",2650.0),
    ("BTC/USD","₿",97000.0),("USD/UGX","🇺🇬",3720.0),
]

@app.route("/")
def home():
    signals=[]
    for pair,icon,base in PAIRS:
        price = round(base + random.uniform(-0.02,0.02)*base,4)
        r = random.random()
        if r > 0.65:
            sig,emoji,trend,reason = "BUY","🚀","UPTREND","Price breaking up + RSI strong"
        elif r > 0.35:
            sig,emoji,trend,reason = "SELL","🔻","DOWNTREND","Price breaking down + Resistance hit"
        else:
            sig,emoji,trend,reason = "WAIT","⏳","SIDEWAYS","Market choppy - Wait for clear move"
        signals.append({"pair":pair,"icon":icon,"price":price,"signal":sig,"emoji":emoji,"conf":random.randint(65,94),"trend":trend,"reason":reason})
    return render_template_string(HTML, signals=signals, time=datetime.now().strftime("%H:%M:%S"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
app = Flask(__name__)

def get_signal(pair):
    signals = ["BUY", "SELL", "WAIT"]
    return random.choice(signals)

@app.route('/')
def home():
    pairs = ["EURUSD", "GBPUSD", "USDJPY", "XAUUSD"]
    html = f"<h1>PaulBot is LIVE 24/7</h1>"
    html += f"<p>Last Update: {datetime.datetime.now()}</p>"
    for p in pairs:
        sig = get_signal(p)
        color = "green" if sig=="BUY" else "red" if sig=="SELL" else "orange"
        html += f"<h2>{p}: <span style='color:{color}'>{sig}</span></h2>"
    html += "<p>PaulBot is awake!</p>"
    return html

@app.route('/ping')
def ping():
    return "PaulBot Awake!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
