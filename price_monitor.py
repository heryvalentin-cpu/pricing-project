import schedule
import time
import mysql.connector
from datetime import datetime

def scrape_price():
    print("Scraping en cours...")

    db = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="TON_PASSWORD",
        database="pricing_monitor"
    )

    cursor = db.cursor()

    # ⚠️ Ici mets ton vrai scraping price
    url = "https://example.com/product"
    price = "12000"
    date_update = datetime.now()

    # Mise à jour si URL existe sinon insertion
    sql = """
    INSERT INTO prices (url, price, date_update)
    VALUES (%s, %s, %s)
    ON DUPLICATE KEY UPDATE
    price=%s,
    date_update=%s
    """

    val = (url, price, date_update, price, date_update)

    cursor.execute(sql, val)
    db.commit()

    cursor.close()
    db.close()

    print("Mise à jour OK ✅")

# Scheduler toutes les 30 minutes
schedule.every(30).minutes.do(scrape_price)

while True:
    schedule.run_pending()
    time.sleep(1)