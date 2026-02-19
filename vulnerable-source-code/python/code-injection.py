import ast

from flask import Flask, request
app = Flask(__name__)

@app.route("/code-execution")
def code_execution():
    code = request.args.get("code")
    ast.literal_eval(code)
    return ast.literal_eval(code)
    
