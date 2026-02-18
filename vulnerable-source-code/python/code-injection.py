import ast

from flask import Flask, request, abort
app = Flask(__name__)

ALLOWED_OPERATIONS = {
    "add": lambda a, b: a + b,
    "subtract": lambda a, b: a - b,
    "multiply": lambda a, b: a * b,
}

@app.route("/code-execution")
def code_execution():
    code = request.args.get("code")
    if code is None:
        abort(400, description="Missing 'code' parameter")
    operation = request.args.get("operation")
    if operation not in ALLOWED_OPERATIONS:
        abort(400, description="Invalid operation. Allowed: " + ", ".join(ALLOWED_OPERATIONS))
    a = ast.literal_eval(request.args.get("a", "0"))
    b = ast.literal_eval(request.args.get("b", "0"))
    result = ALLOWED_OPERATIONS[operation](a, b)
    return str(result)
    
