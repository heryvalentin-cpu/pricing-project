from flask import Flask, render_template
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="changeme",
        database="pricing_monitor"
    )

@app.route("/")
def home():

    db = get_db()

    df = pd.read_sql("SELECT * FROM prices ORDER BY date_update", db)

    # Graphique évolution prix
    plt.figure(figsize=(10,4))
    plt.plot(df["date_update"], df["price"])

    plt.xlabel("Date")
    plt.ylabel("Prix")
    plt.title("Dashboard Pricing Monitor")

    plt.tight_layout()
    plt.savefig("static/prix.png")
    plt.close()

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)