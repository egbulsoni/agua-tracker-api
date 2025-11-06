from flask import Flask, jsonify
import sqlite3
from datetime import date
import os  # OBRIGATÓRIO

app = Flask(__name__)

# Cria o banco se não existir
def init_db():
    conn = sqlite3.connect('agua.db')
    conn.execute('CREATE TABLE IF NOT EXISTS copos (data TEXT)')
    conn.commit()
    conn.close()

init_db()  # Roda na inicialização

@app.route('/')
def home():
    return jsonify({"msg": "API Água com Limão ON! POST /beber | GET /hoje"})

@app.route('/beber', methods=['POST'])
def beber():
    conn = sqlite3.connect('agua.db')
    conn.execute('INSERT INTO copos (data) VALUES (?)', (str(date.today()),))
    conn.commit()
    conn.close()
    return jsonify({"msg": "Copo registrado!"})

@app.route('/hoje')
def hoje():
    conn = sqlite3.connect('agua.db')
    hoje = str(date.today())
    total = conn.execute('SELECT COUNT(*) FROM copos WHERE data = ?', (hoje,)).fetchone()[0]
    conn.close()
    return jsonify({"copos_hoje": total, "meta": max(0, 8 - total)})

# ======================
# ESSA É A PARTE QUE CONSERTA O "no ports detected"
# ======================
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"SERVIDOR RODANDO NA PORTA {port} - ESCUTANDO EM 0.0.0.0")
    app.run(
        host='0.0.0.0',   # OBRIGATÓRIO
        port=port,        # OBRIGATÓRIO
        debug=False       # NUNCA use True no Render (free)
    )