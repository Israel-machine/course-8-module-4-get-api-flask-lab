from flask import Flask, jsonify, request
from data import products

app = Flask(__name__)

#Implement homepage route that returns a welcome message
@app.route("/")
def home():
    return jsonify({"message": "Welcome Home!"}), 200


#Implement GET /products route that returns all products or filters by category
@app.route("/products", methods=["GET"])
def get_products():
    category = request.args.get("category")
    if category:
        filtered = [item for item in products if item["category"] == category]
        return jsonify(filtered), 200
    return jsonify(products), 200

#Implement GET /products/<id> route that returns a specific product by ID or 404
@app.route("/products/<int:id>", methods=["GET"])
def get_product_by_id(id):
    for product in products:
        if product["id"] == id:
            return jsonify(product), 200
        
    return jsonify({"message": "Product not found"}), 404

#Returns by name
@app.route("/products/name/<string:name>", methods=["GET"])#will search for interger tied to ID, only for GET requests
def get_name(name): #accepts ID from URL Parameter
    for product in products:
        if product["name"].lower() == name.lower():
            return jsonify(product), 200 #for individual returns
        
    return jsonify({"message": "Product not found"}), 404 #returns product does not exist in data base

if __name__ == "__main__":
    app.run(debug=True)
