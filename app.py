from flask import Flask
import random, datetime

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
