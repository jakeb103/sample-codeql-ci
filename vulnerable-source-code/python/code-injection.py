import ast

from flask import Flask, request
app = Flask(__name__)

@app.route("/code-execution")
def code_execution():
    code = request.args.get("code")
    tree = ast.parse(code, mode="eval")
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Expression, ast.Constant, ast.BinOp, ast.UnaryOp,
                                 ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Mod, ast.Pow,
                                 ast.USub, ast.UAdd, ast.Num, ast.Str)):
            raise ValueError("Disallowed expression")
    result = eval(compile(tree, filename="<user>", mode="eval"))
    return str(result)
    
