from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    send_file,
)
from config import Config
from auth import login_required
from sheets import *
import pandas as pd
import io
import json

app = Flask(__name__)
app.config.from_object(Config)


# ========= LOGIN =========
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        user = request.form["usuario"]
        senha = request.form["senha"]

        if user == Config.ADMIN_USER and senha == Config.ADMIN_PASS:
            session["logado"] = True
            return redirect(url_for("dashboard"))

        flash("Login inválido")

    return render_template("login.html")


# ========= DASHBOARD =========
@app.route("/dashboard")
@login_required
def dashboard():

    registros = get_registros()

    total_pendente = sum(
        float(r["Valor"]) for r in registros if r["Status"] == "Pendente"
    )
    total_pago = sum(float(r["Valor"]) for r in registros if r["Status"] == "Pago")

    return render_template(
        "index.html",
        registros=registros,
        total_pendente=total_pendente,
        total_pago=total_pago,
    )


# ========= ADICIONAR =========
@app.route("/add", methods=["POST"])
@login_required
def add():

    adicionar_registro(
        request.form["nome"], request.form["descricao"], request.form["valor"]
    )

    return redirect(url_for("dashboard"))


# ========= PAGAR =========
@app.route("/pagar/<int:id>")
@login_required
def pagar(id):
    pagar_registro(id)
    return redirect(url_for("dashboard"))


# ========= EXCLUIR =========
@app.route("/excluir/<int:id>")
@login_required
def excluir(id):
    excluir_registro(id)
    return redirect(url_for("dashboard"))


# ========= EXPORT EXCEL =========
@app.route("/export/excel")
@login_required
def export_excel():

    df = pd.DataFrame(get_registros())

    output = io.BytesIO()
    df.to_excel(output, index=False)
    output.seek(0)

    return send_file(output, download_name="pindureta.xlsx", as_attachment=True)


# ========= EXPORT JSON =========
@app.route("/export/json")
@login_required
def export_json():

    data = json.dumps(get_registros(), indent=2, ensure_ascii=False)

    return send_file(
        io.BytesIO(data.encode()), download_name="pindureta.json", as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)
