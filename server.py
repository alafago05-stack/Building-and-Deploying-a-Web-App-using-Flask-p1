from flask import Flask, render_template, request, jsonify
# Import the Maths package here
from Maths.mathematics import summation, subtraction, multiplication
app = Flask("Mathematics Problem Solver")

@app.route("/sum")
def sum_route():
    try:
        num1 = float(request.args.get('num1'))
        num2 = float(request.args.get('num2'))
        result = summation(num1, num2)
        if result.is_integer():
            result = int(result)
        return jsonify({"result": result})
    except (TypeError, ValueError):
        # TypeError → request.args.get returned None
        # ValueError → float conversion failed
        return jsonify({"message": "Non-numerical entries"}), 400

@app.route("/sub")
def sub_route():
    try:
        num1 = float(request.args.get('num1'))
        num2 = float(request.args.get('num2'))
        result = subtraction(num1, num2)  # fixed typo here
        if result.is_integer():
            result = int(result)
        return jsonify({"result": result})
    except (TypeError, ValueError):
        return jsonify({"message": "Non-numerical entries"}), 400
@app.route("/mul")
def mul_route():
    try:
        num1 = float(request.args.get('num1'))
        num2 = float(request.args.get('num2'))
        result = multiplication(num1, num2)
        if result.is_integer():
            result = int(result)
        return jsonify({"result": result})
    except (TypeError, ValueError):
        return jsonify({"message": "Non-numerical entries"}), 400


# ---- INDEX PAGE ROUTE ----
@app.route("/index")
def render_index_page():
    return render_template('index.html')


# ---- ROOT ROUTE ----
@app.route("/")
def home():
    return "Flask app is running!"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
