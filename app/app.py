from flask import Flask, render_template, request, redirect, url_for
from app.db import connect

app = Flask(__name__, template_folder="../templates")

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        return "Login recibido correctamente"

    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug=True)



@app.route("/dashboard")
def dashboard():
    return "<h1>Conectado correctamente</h1>"


if __name__ == "__main__":
    app.run(debug=True)
