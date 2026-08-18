from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

MENU = [
    {"id": 1, "name": "Margherita Pizza", "category": "Pizza", "price": 12.99},
    {"id": 2, "name": "Classic Cheeseburger", "category": "Burgers", "price": 8.99},
    {"id": 3, "name": "Caesar Salad", "category": "Salads", "price": 7.50},
    {"id": 4, "name": "Chocolate Lava Cake", "category": "Desserts", "price": 5.99}
]

ORDERS = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/menu')
def menu_page():
    return render_template('menu.html', menu=MENU)

@app.route('/cart')
def cart_page():
    return render_template('cart.html')

@app.route('/api/order', methods=['POST'])
def place_order():
    data = request.json
    cart_items = data.get('cart', [])
    total = data.get('total', 0.0)
    
    if not cart_items:
        return jsonify({"success": False, "message": "Cart is empty"}), 400
    
    order_id = len(ORDERS) + 1
    new_order = {
        "order_id": order_id,
        "items": cart_items,
        "total": total,
        "status": "Paid & Confirmed"
    }
    ORDERS.append(new_order)
    
    return jsonify({"success": True, "order_id": order_id, "message": "Order placed successfully!"})

if __name__ == '__main__':
    app.run(debug=True)

