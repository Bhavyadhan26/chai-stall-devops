from flask import Flask, abort, redirect, render_template, request
import psycopg

app = Flask(__name__)
MENU = [("Masala Chai", 25), ("Ginger Chai", 20), ("Bun Maska", 35), ("Cardamom Chai", 30)]

with psycopg.connect() as db:
    db.execute("CREATE TABLE IF NOT EXISTS menu(name text PRIMARY KEY, price int NOT NULL)")
    db.execute("""CREATE TABLE IF NOT EXISTS orders(
        id serial PRIMARY KEY, item text REFERENCES menu(name),
        qty int CHECK(qty BETWEEN 1 AND 20), total int NOT NULL)""")
    for item in MENU:
        db.execute("INSERT INTO menu VALUES (%s,%s) ON CONFLICT DO NOTHING", item)


@app.get("/")
def home():
    with psycopg.connect() as db:
        menu = db.execute("SELECT name, price FROM menu ORDER BY name").fetchall()
        order = db.execute("SELECT * FROM orders WHERE id=%s",
                           (request.args.get("order", type=int),)).fetchone()
    return render_template("index.html", menu=menu, order=order)


@app.post("/order")
def place_order():
    qty = request.form.get("qty", type=int)
    if not qty or not 1 <= qty <= 20:
        abort(400)
    with psycopg.connect() as db:
        row = db.execute("""INSERT INTO orders(item,qty,total)
            SELECT name,%s,price*%s FROM menu WHERE name=%s RETURNING id""",
            (qty, qty, request.form.get("item"))).fetchone()
        if not row:
            abort(400)
    return redirect(f"/?order={row[0]}", code=303)

