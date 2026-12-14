from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def accueil():
    heure = datetime.now().strftime("%H:%M:%S")   # ex. "14:32:07"
    print(f"→ On me demande la page d'accueil, il est {heure}")
    # on remplit le trou {{ heure }} de la page, puis on l'envoie
    return render_template("index.html", heure=heure)

@app.route("/api/heure")
def api_heure():
    heure = datetime.now().strftime("%H:%M:%S")
    print(f"→ Le JavaScript me demande l'heure, je réponds {heure}")
    return heure          # juste le texte, pas une page entière

@app.route("/cpu")
def page_cpu():
    return render_template("cpu.html")        # la page avec le bouton

@app.route("/api/cpu")
def api_cpu():
    print("→ On me demande les infos CPU : je lis le fichier /proc/cpuinfo")
    infos = {}
    with open("/proc/cpuinfo") as fichier:
        # chaque ligne ressemble à « model name : Intel Core i5 »
        for ligne in fichier:
            if ":" in ligne:
                nom, valeur = ligne.split(":", 1)    # on coupe autour du « : »
                infos[nom.strip()] = valeur.strip()
    # on renvoie 4 infos ; Flask transforme ce dictionnaire en JSON
    return {
        "modele": infos.get("model name", "inconnu"),
        "coeurs": infos.get("cpu cores", "inconnu"),
        "frequence": infos.get("cpu MHz", "inconnue"),
        "cache": infos.get("cache size", "inconnu"),
    }

if __name__ == "__main__":
    app.run(debug=True)