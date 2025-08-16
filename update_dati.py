import os
import json

# Percorso cartella immagini
images_folder = os.path.join("static", "images")

# Leggiamo tutti i file immagini nella cartella
immagini = [f for f in os.listdir(images_folder) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]
immagini.sort()  # Ordina per nome

# Creiamo il dizionario con i dati
dati = {
    "titolo": "Accogliente attico a Roma",
    "descrizione": "Attico al 7° piano con terrazzo panoramico, vicino ai servizi e ben collegato al centro.",
    "hero_image": immagini[0] if immagini else "",
    "immagini": immagini,
    "indirizzo": "Via Guido Ascoli, Fonte Laurentina, Roma"
}

# Salviamo in dati.json
with open("dati.json", "w", encoding="utf-8") as f:
    json.dump(dati, f, ensure_ascii=False, indent=4)

print(f"✅ File dati.json aggiornato con {len(immagini)} immagini.")
