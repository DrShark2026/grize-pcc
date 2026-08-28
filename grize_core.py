import sqlite3, os
from datetime import datetime
DB="grize.db"
EXPORT_DIR="exports"
os.makedirs(EXPORT_DIR, exist_ok=True)

def init():
    con=sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS notions (id INTEGER PRIMARY KEY, nom TEXT UNIQUE)")
    con.execute("CREATE TABLE IF NOT EXISTS operations (id INTEGER PRIMARY KEY, notion_id INTEGER, op_code TEXT, src TEXT, cible TEXT, imP TEXT, auteur TEXT, date TEXT, phrase TEXT)")
    con.commit(); con.close()
init()

def log(notion, op, src, cible, imP=""):
    con=sqlite3.connect(DB); cur=con.cursor()
    cur.execute("SELECT id FROM notions WHERE nom=?", (notion,))
    r=cur.fetchone()
    if not r:
        cur.execute("INSERT INTO notions (nom) VALUES (?)", (notion,))
        nid=cur.lastrowid
    else: nid=r[0]
    cur.execute("INSERT INTO operations VALUES (NULL,?,?,?,?,?,?,?,?)",(nid,op,src,cible,imP,"A",datetime.now().strftime("%H:%M"),""))
    con.commit(); con.close()
