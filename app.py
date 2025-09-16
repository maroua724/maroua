from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "super_secret_key"  # change en production

# Données (exemple organisé par catégorie)
data = {
    "Automate d'analyse de coagulation": [
        {"marque": "Sysmex", "modele": "CS-2100i", "ref": "12332/HSOLAB240", "fournisseur": "Megaflex", "etat": "F", "obs": "R.A.S"},
        {"marque": "Sysmex", "modele": "CS-2100i", "ref": "/HSOLAB236", "fournisseur": "Megaflex", "etat": "F", "obs": "R.A.S"},
        {"marque": "Sysmex", "modele": "SP-1000i", "ref": "/HSOLAB351", "fournisseur": "Megaflex", "etat": "F", "obs": "R.A.S"}
    ],
    "Automate d'hématologie": [
        {"marque": "Sysmex", "modele": "XN1000", "ref": "A1588/HSOLAB348", "fournisseur": "Megaflex", "etat": "F", "obs": "R.A.S"},
        {"marque": "Sysmex", "modele": "XN1000", "ref": "A1589/HSOLAB349", "fournisseur": "Megaflex", "etat": "F", "obs": "R.A.S"},
        {"marque": "Sysmex", "modele": "XN1000", "ref": "A1590/HSOLAB350", "fournisseur": "Megaflex", "etat": "F", "obs": "R.A.S"}
    ],
    "Microscope": [
        {"marque": "Cellavision", "modele": "DM1200", "ref": "33518/HSOLAB808", "fournisseur": "Megaflex", "etat": "F", "obs": "R.A.S"},
        {"marque": "Leica", "modele": "DM2000", "ref": "372779", "fournisseur": "Cleas Medical / MasterLab", "etat": "F", "obs": "R.A.S"},
        {"marque": "Leica", "modele": "EC3", "ref": "45130005", "fournisseur": "Cleas Medical / MasterLab", "etat": "F", "obs": "R.A.S"}
    ],
    "Centrifugeuse": [
        {"marque": "Hittech", "modele": "ROTOFIR 32A", "ref": "/HSOLAB606", "fournisseur": "Cleas Medical", "etat": "F", "obs": "R.A.S"},
        {"marque": "Hittech", "modele": "ROTOFIR 32A", "ref": "/HSOLAB236", "fournisseur": "Cleas Medical", "etat": "F", "obs": "R.A.S"},
        {"marque": "BIORAD", "modele": "ID-Centrifuge", "ref": "", "fournisseur": "promalab", "etat": "F", "obs": "R.A.S"}
    ],
    "Appareil de groupage sanguin": [
        {"marque": "BIORAD", "modele": "SAXO", "ref": "/HSOLAB694", "fournisseur": "promalab", "etat": "NF", "obs": "Equip. non fonctionnel depuis 2022"}
    ],
    "Automate de vitesse de sédimentation": [
        {"marque": "ALIFAX", "modele": "TEST 1 THL", "ref": "T13575/HSOLAB427", "fournisseur": "", "etat": "F", "obs": "R.A.S"}
    ],
    "Incubateur": [
        {"marque": "BIORAD", "modele": "ID-Incubateur L", "ref": "0102914", "fournisseur": "MasterLab", "etat": "F", "obs": "R.A.S"}
    ]
}

# --- Routes ---
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form.get("username")
        pwd = request.form.get("password")
        if user == "admin" and pwd == "1234":
            session["user"] = user
            return redirect(url_for("dashboard"))
        return render_template("login.html", error="Identifiants incorrects")
    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("dashboard.html", categories=list(data.keys()))


@app.route("/details/<path:category>")
def details(category):
    if "user" not in session:
        return redirect(url_for("login"))
    items = data.get(category, [])
    nb_f = sum(1 for i in items if i.get("etat") == "F")
    nb_nf = sum(1 for i in items if i.get("etat") == "NF")
    return render_template("details.html", category=category, items=items, nb_f=nb_f, nb_nf=nb_nf)


@app.route("/toggle_etat/<path:category>/<int:index>")
def toggle_etat(category, index):
    if "user" not in session:
        return redirect(url_for("login"))
    items = data.get(category, [])
    if 0 <= index < len(items):
        items[index]["etat"] = "NF" if items[index].get("etat") == "F" else "F"
    return redirect(url_for("details", category=category))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
