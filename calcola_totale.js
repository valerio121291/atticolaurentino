<div id="prenota-box" data-prezzo="{{ dati.prezzo }}">
    <div class="prenota-contenuto">
        <h3>€{{ dati.prezzo }} <span>/ notte</span></h3>
        <p>Ospiti: fino a 2 adulti + neonato</p>
        <label>Check-in:</label>
        <input type="date" id="checkin" onchange="aggiornaTotale()">
        <label>Check-out:</label>
        <input type="date" id="checkout" onchange="aggiornaTotale()">
        <p>Totale: €<span id="totale">0</span></p>
        <button onclick="apriPopup()">Prenota ora</button>
    </div>
</div>
