import ast

from flask import Flask, request

app = Flask(__name__)


@app.route("/code-execution")
def code_execution():
    code = request.args.get("code")
    result = ast.literal_eval(code)
    return {"result": result}
    
