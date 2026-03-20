# app.py

from flask import Flask, jsonify, request

app = Flask(__name__)
app.json.compact = False


# TODO: Define mock data for a list of products
# Example: Each product should have id, name, price, and category
inventory = [
    # Electronics
    {
        "id": 1,
        "name": "Laptop",
        "price": 75000,
        "category": "electronics"
    },
    {
        "id": 2,
        "name": "Smartphone",
        "price": 35000,
        "category": "electronics"
    },

    # furniture
    {
        "id": 3,
        "name": "Office Chair",
        "price": 12000,
        "category": "furniture"
    },
    {
        "id": 4,
        "name": "Desk",
        "price": 15000,
        "category": "furniture"
    },

    # stationery
    {
        "id": 5,
        "name": "Notebook",
        "price": 200,
        "category": "stationery"
    },
    {
        "id": 6,
        "name": "Pen Pack",
        "price": 300,
        "category": "stationery"
    }
]

# TODO: Implement a homepage route that returns a JSON welcome message
@app.route('/')
def index():
    return jsonify({"Message": "Welcome to Click2Buy Electronics", "resource_endpoint": "/products"}), 200

# TODO: Implement GET /products to return all products or filter by category

@app.route("/products", methods=["GET"])
def get_products():
    category = request.args.get("category")
    if category:
        filtered = [item for item in inventory if item["category"].lower() == category.lower()]
        return jsonify(filtered), 200
    return jsonify(inventory), 200


# TODO: Implement GET /products/<id> to return a single product by ID
@app.route("/products/<int:id>", methods=["GET"])
def get_product(id):
    for p in inventory:
        if p["id"] == id:
            return jsonify(p), 200
    return jsonify({"message": "Product not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
