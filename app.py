from flask import Flask, render_template, request, redirect
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

app = Flask(__name__)

# ===== DATABASE CONNECTION =====
def get_db():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="changeme",
        database="pricing_monitor"
    )

# ===== DASHBOARD HOME =====
@app.route("/")
def home():

    db = get_db()

    df = pd.read_sql(
        "SELECT * FROM prices ORDER BY date_update DESC",
        db
    )

    # Graphique prix évolution
    if not df.empty:
        plt.figure(figsize=(10,4))
        plt.plot(df["date_update"], df["price"])
        plt.xlabel("Date")
        plt.ylabel("Prix")
        plt.title("Pricing Monitor Dashboard")
        plt.tight_layout()
        plt.savefig("static/prix.png")
        plt.close()

    table_html = df.to_html(classes="table table-bordered", index=False)

    return render_template("index.html", table_html=table_html)

# ===== OPERATOR PAGE =====
@app.route("/operator")
def operator():
    return render_template("operator.html")

# ===== ADD PRICE FROM OPERATOR FORM =====
@app.route("/add_price", methods=["POST"])
def add_price():

    url = request.form["url"]
    price = request.form["price"]
    date_update = datetime.now()

    db = get_db()
    cursor = db.cursor()

    sql = """
    INSERT INTO prices (url, price, date_update)
    VALUES (%s, %s, %s)
    """

    cursor.execute(sql, (url, price, date_update))
    db.commit()

    cursor.close()
    db.close()

    return redirect("/operator")

# ===== RUN APP =====
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)