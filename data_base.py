import sqlite3

def db():
    con = sqlite3.connect("prices.db")
    cur = con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS component(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, price REAL, date TEXT) ")
    return con, cur 

def save_price( cur, name, price, date):
    cur.execute("INSERT INTO component(name,price,date) VALUES (?,?,?)",
        (name, price, date))
    