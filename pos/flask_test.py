from flask import Flask, render_template, request, abort, jsonify
import mysql.connector

app = Flask(__name__)

@app.route("/")
def root():
    return render_template("index.html")


@app.route("/products")
def products():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="pos",
            password="123456789",
            database="pos"
        )
        cursor = connection.cursor(dictionary=True)  # opcional: devuelve dicts accesibles por nombre
        cursor.execute("SELECT code_product, name_product, price_product FROM products WHERE code_product = '101'")
        products = cursor.fetchall()
        cursor.close()
        connection.close()

        # Devolver una sola respuesta con la lista completa
        return render_template("products.html", products=products)
    except mysql.connector.Error as err:
        return f"Error de conexión: {err}", 500
    
@app.route("/products/<code_product>")
def product(code_product):
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="pos",
            password="123456789",
            database="pos"
        )
        cursor = connection.cursor(dictionary=True)
        # consulta parametrizada (tupla de un elemento)
        cursor.execute("SELECT code_product, name_product, price_product FROM products WHERE code_product = %s", (code_product,))
        product = cursor.fetchone()
        cursor.close()
        connection.close()

        if not product:
            return jsonify(error="Producto no encontrado"), 404

        # devolver SOLO el producto (no lista)
        return jsonify(product=product), 200
    except mysql.connector.Error as err:
        return f"Error de conexión: {err}", 500

# Nueva ruta que usa GET ?code=...
@app.route("/product")
def product_get():
    code = request.args.get("code")
    if not code:
        return "Falta el parámetro 'code'", 400
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="pos",
            password="123456789",
            database="pos"
        )
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT code_product, name_product, price_product FROM products WHERE code_product = %s", (code,))
        product = cursor.fetchone()
        cursor.close()
        connection.close()

        if not product:
            return "Producto no encontrado", 404

        return render_template("product.html", products=[product])
    except mysql.connector.Error as err:
        return f"Error de conexión: {err}", 500