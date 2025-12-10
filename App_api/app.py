from flask import Flask, jsonify, request
import pymysql
import config

app = Flask(__name__)

def get_connection():
    return pymysql.connect(
        host=config.DB_HOST,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        database=config.DB_NAME,
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route("/api/products", methods=["GET"])
def get_products():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, name, price FROM products")
            rows = cursor.fetchall()
            return jsonify(rows)
    finally:
        conn.close()

@app.route("/api/products", methods=["POST"])
def create_product():
    data = request.json
    name = data.get("name")
    price = data.get("price")

    if not name or price is None:
        return jsonify({"error": "name and price are required"}), 400

    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            sql = "INSERT INTO products (name, price) VALUES (%s, %s)"
            cursor.execute(sql, (name, price))
            conn.commit()
            new_id = cursor.lastrowid
            return jsonify({"id": new_id, "name": name, "price": price}), 201
    finally:
        conn.close()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
