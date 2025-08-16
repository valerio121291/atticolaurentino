from flask import Flask, render_template, request, jsonify, url_for
import json
import smtplib
from datetime import datetime

app = Flask(__name__)

# Carica i dati dal JSON
with open("dati.json", encoding="utf-8") as f:
    dati = json.load(f)

@app.route("/")
def index():
    return render_template("index.html", dati=dati)

@app.route("/prenota", methods=["POST"])
def prenota():
    data = request.get_json()
    nome = data.get("nome")
    email = data.get("email")
    checkin = data.get("checkin")
    checkout = data.get("checkout")
    adulti = int(data.get("adulti", 0))
    bambini = int(data.get("bambini", 0))
    neonati = int(data.get("neonati", 0))
    prezzo_notte = float(dati.get("prezzo", 0))

    # Calcolo numero notti e prezzo totale
    try:
        in_date = datetime.strptime(checkin, "%Y-%m-%d")
        out_date = datetime.strptime(checkout, "%Y-%m-%d")
        notti = (out_date - in_date).days
        totale = prezzo_notte * notti
    except Exception as e:
        print("Errore date:", e)
        notti = 0
        totale = 0

    try:
        mittente = "pvalerio910@gmail.com"
        password = "avkqauacvvqryvpp"  # la tua App Password senza spazi
        destinatario = mittente

        messaggio = f"""Subject: Nuova prenotazione
From: {mittente}
To: {destinatario}

Nuova prenotazione:

Nome: {nome}
Email: {email}
Check-in: {checkin}
Check-out: {checkout}
Adulti: {adulti}
Bambini: {bambini}
Neonati: {neonati}
Numero notti: {notti}
Prezzo totale: €{totale}
"""

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(mittente, password)
            server.sendmail(mittente, destinatario, messaggio.encode("utf-8"))

        return jsonify({"success": True})

    except Exception as e:
        print("Errore invio email:", e)
        return jsonify({"success": False})

if __name__ == "__main__":
    app.run(debug=True)
