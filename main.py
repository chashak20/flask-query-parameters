from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def hello_world():
    name="chashak"
    tokens=50000
    if "name" in request.args.keys():
        name=request.args['name']
    if "tokens" in request.args.keys():
        tokens=request.args['tokens']
    return render_template("index.html", name=name, tokens=tokens)

app.run(debug=True)