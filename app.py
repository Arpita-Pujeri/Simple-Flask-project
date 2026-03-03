from flask import Flask, render_template, request, abort

app = Flask(__name__)

# Store last 5 calculations
calculation_history = []

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    try:
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        operation = request.form["operation"]

        if operation == "add":
            result = num1 + num2
            op_symbol = "+"

        elif operation == "subtract":
            result = num1 - num2
            op_symbol = "-"

        elif operation == "multiply":
            result = num1 * num2
            op_symbol = "*"

        elif operation == "divide":
            if num2 == 0:
                result = "Cannot divide by zero"
            else:
                result = num1 / num2
            op_symbol = "/"

        else:
            result = "Invalid Operation"
            op_symbol = "?"

        # Store in history (only if valid calculation)
        history_item = {
            "num1": num1,
            "num2": num2,
            "operation": op_symbol,
            "result": result
        }

        calculation_history.insert(0, history_item)

        # Keep only last 5
        if len(calculation_history) > 5:
            calculation_history.pop()

        return render_template("result.html",
                               num1=num1,
                               num2=num2,
                               operation=op_symbol,
                               result=result)

    except:
        return "Invalid Input"


@app.route("/greet/<username>")
def greet(username):
    return render_template("greet.html", username=username)


@app.route("/history")
def history():
    return render_template("history.html", history=calculation_history)


# Proper error handling for GET on /calculate
@app.errorhandler(405)
def method_not_allowed(e):
    return "<h2>Method Not Allowed</h2>", 405


if __name__ == "__main__":
    app.run(debug=True, port=5001)