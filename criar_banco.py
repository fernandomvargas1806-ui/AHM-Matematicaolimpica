import sqlite3
from pathlib import Path

# (área, tópico, título, tipo, link)
# São EXEMPLOS: troque pelos seus materiais. PDFs podem ficar em static/listas/
# e o link fica assim: "/static/listas/nome.pdf"
MATERIAIS = [
    ("Combinatória", "Contagem dupla", "Teoria de contagem dupla", "Teoria", "/teoria/contagemdupla"),
    ("Álgebra", "Cálculo", "REGRA DE LEIBNIZ", "Teoria", "/teoria/RL"),
    ("Álgebra", "Cálculo", "limites e continuidade", "Teoria", "/teoria/limites"),
    ("Álgebra", "Desigualdades", "Desigualdade das Médias", "Teoria", "/teoria/MAMG"),
    ("Álgebra", "Desigualdades", "Lista de exercícios MA-MG", "Lista", "/static/listas/Desigualdade MA-MG  Lista de Exercícios e Soluções.pdf"),
    ("Álgebra", "Contagem dupla", " Lista de Exercícios sobre Contagem Dupla", "Lista", "static/listas/lista-contagem-dupla.pdf"),
]

con = sqlite3.connect(Path(__file__).with_name("banco.db"))
con.execute("DROP TABLE IF EXISTS materiais")
con.execute("""
    CREATE VIRTUAL TABLE materiais USING fts5(
        area, topico, titulo, tipo, url UNINDEXED,
        tokenize = "unicode61 remove_diacritics 2"
    )
""")
con.executemany("INSERT INTO materiais VALUES (?, ?, ?, ?, ?)", MATERIAIS)
con.commit()
con.close()
print("Banco criado com", len(MATERIAIS), "materiais.")
