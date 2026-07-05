from flask import Flask, request, jsonify
from data import inventory
from open_food import fetch_product

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome!</h1>"

# GET all products in the inventory
@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory), 200

# GET product by id
@app.route("/inventory/<int:product_id>", methods=["GET"])
def get_product(product_id):
    for product in inventory:
        if product["id"] == product_id:
            return jsonify(product), 200
    return jsonify({"error": "Product not found"}), 404

# create a new product (POST)
@app.route("/inventory", methods=["POST"])
def add_product():
    data = request.get_json()
    barcode = data.get("barcode")

    product = fetch_product(barcode)
    if product is None:
        return jsonify({"error": "Product not found"}), 404

    new_product = {
        "id": len(inventory) + 1,
        "barcode": barcode,
        "product_name": product.get("product_name", "Unknown"),
        "brand": product.get("brands", ""),
        "ingredients": product.get("ingredients_text", ""),
        "price": data.get("price", 0.0),
        "stock": data.get("stock", 0)
    }

    inventory.append(new_product)
    return jsonify(new_product), 201

# updating one or more product fields (PATCH)
@app.route("/inventory/<int:product_id>", methods=["PATCH"])
def update_item(product_id):
    data = request.get_json()

    for product in inventory:
        if product["id"] == product_id:

            product["product_name"] = data.get("product_name", product["product_name"])
            product["brand"] = data.get("brand", product["brand"])
            product["barcode"] = data.get("barcode", product["barcode"])
            product["ingredients"] = data.get("ingredients", product["ingredients"])
            product["price"] = data.get("price", product["price"])
            product["stock"] = data.get("stock", product["stock"])

            return jsonify(product), 200

    return jsonify({"error": "Product not found"}), 404


#removing a product fro inventory
@app.route("/inventory/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    for product in inventory:
        if product["id"] == product_id:
            inventory.remove(product)
            return jsonify({"message": "Product deleted successfully"}), 200

    return jsonify({"error": "Product not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
