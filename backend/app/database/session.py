import sqlite3
from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent.parent.parent
DB_PATH = BASE_DIR / "data" / "investor_insight.db"


def conectar():
    return sqlite3.connect(DB_PATH)


def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS historico_patrimonio (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            patrimonio REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def historico_hoje_existe():
    conn = conectar()
    cursor = conn.cursor()

    hoje = datetime.now().strftime("%Y-%m-%d")

    cursor.execute(
        "SELECT COUNT(*) FROM historico_patrimonio WHERE data LIKE ?",
        (f"{hoje}%",)
    )

    quantidade = cursor.fetchone()[0]

    conn.close()

    return quantidade > 0