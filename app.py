import re
import sqlite3
from pathlib import Path

from flask import Flask, render_template, request

app = Flask(__name__)
BANCO = Path(__file__).with_name("banco.db")


def consultar(sql, parametros=()):
    con = sqlite3.connect(BANCO)
    con.row_factory = sqlite3.Row
    linhas = con.execute(sql, parametros).fetchall()
    con.close()
    return linhas


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/conteudos")
def conteudos():
    topicos = {}
    for linha in consultar("SELECT DISTINCT area, topico FROM materiais ORDER BY topico"):
        topicos.setdefault(linha["area"], []).append(linha["topico"])
    return render_template("cont.html", topicos=topicos)


@app.route("/topico/<nome>")
def topico(nome):
    resultados = consultar("SELECT * FROM materiais WHERE topico = ?", (nome,))
    return render_template("resultados.html", titulo=nome, resultados=resultados)


@app.route("/buscar")
def buscar():
    termo = request.args.get("q", "").strip()
    palavras = re.findall(r"\w+", termo)
    resultados = []
    if palavras:
        consulta = " ".join(f'"{p}"*' for p in palavras)
        resultados = consultar(
            "SELECT * FROM materiais WHERE materiais MATCH ? ORDER BY rank", (consulta,)
        )
    return render_template(
        "resultados.html", titulo=f"Busca: {termo}", termo=termo, resultados=resultados
    )

@app.route("/simulados")
def simulados():
    resultados = consultar("SELECT * FROM materiais WHERE tipo = 'Simulado'")
    return render_template("resultados.html", titulo="Simulados", resultados=resultados)


@app.route("/exercicios")
def exercicios():
    resultados = consultar("SELECT * FROM materiais WHERE tipo IN ('Lista', 'Questões')")
    return render_template("resultados.html", titulo="Exercícios", resultados=resultados)

@app.route("/teoria/<nome>")
def teoria(nome):
    return render_template(f"teoria/{nome}.html")


if __name__ == "__main__":
    app.run(debug=False)
