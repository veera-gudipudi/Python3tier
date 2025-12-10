from flask import Flask, render_template
import os
import requests

app = Flask(__name__)

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:5000")

@app.route("/")
def index():
    try:
        resp = requests.get(f"{API_BASE_URL}/api/products", timeout=5)
        products = resp.json()
    except Exception as e:
        products = []
        print("Error calling API:", e)

    return render_template("products.html", products=products)

if __name__ == "__main__":
    # web app will run on 8000 port
    app.run(host="0.0.0.0", port=8000)
