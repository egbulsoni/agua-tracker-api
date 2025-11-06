# app.py
from flask import Flask, jsonify, request
import sqlite3
from datetime import date

app = Flask(__name__)

def db():
    conn = sqlite3.connect('agua.db')
    conn.execute('CREATE TABLE IF NOT EXISTS copos (data TEXT)')
    return conn

@app.route('/beber', methods=['POST'])
def beber():
    conn = db()
    conn.execute('INSERT INTO copos (data) VALUES (?)', (str(date.today()),))
    conn.commit()
    conn.close()
    return jsonify({"msg": "Copo registrado! 💧"})

@app.route('/hoje')
def hoje():
    conn = db()
    hoje = str(date.today())
    total = conn.execute('SELECT COUNT(*) FROM copos WHERE data = ?', (hoje,)).fetchone()[0]
    conn.close()
    return jsonify({"copos_hoje": total, "meta": max(0, 8 - total)})

@app.route('/streak')
def streak():
    # desafio pra tu implementar depois 😏
    return jsonify({"streak": "em breve..."})

if __name__ == '__main__':
    app.run()