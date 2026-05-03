from flask import Flask, request
import requests

app = Flask(__name__)

BOT_TOKEN = "8359735807:AAEiV8YWfVgk92gbLui0RuJ5EVoQYWwvGoM"
CHAT_ID = "6629705010"

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": message
    }
    requests.post(url, data=data)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    
    signal = data.get("signal", "NO SIGNAL")
    pair = data.get("pair", "OTC")
    
    message = f"Signal: {signal} | Pair: {pair}"
    
    send_telegram(message)
    
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(port=5000)