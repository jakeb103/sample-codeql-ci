import ast

from flask import Flask, request, abort
app = Flask(__name__)

ALLOWED_OPERATIONS = {
    ast.Expression,
    ast.BinOp,
    ast.Num,
    ast.UnaryOp,
    ast.Add,
    ast.Sub,
    ast.Mult,
    ast.Div,
    ast.Mod,
    ast.Pow,
    ast.USub,
    ast.UAdd,
}


def validate_expression(code):
    try:
        tree = ast.parse(code, mode="eval")
    except SyntaxError:
        return False
    for node in ast.walk(tree):
        if type(node) not in ALLOWED_OPERATIONS:
            return False
    return True


@app.route("/code-execution")
def code_execution():
    code = request.args.get("code")
    if not code or not validate_expression(code):
        abort(400, description="Invalid expression")
    result = ast.literal_eval(code)
    return str(result)
    
