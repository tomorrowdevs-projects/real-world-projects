from flask import Flask

app = Flask(__name__)


app.route("/forms", method=["GET"])
def get_forms():
    pass

app.route("/forms", method=["POST"])
def create_form():
    pass

app.route("/forms/<int:id>", method=["GET"])
def get_form(id):
    pass

app.route("/forms/<int:id>", method=["PUT"])
def update_form(id):
    pass

app.route("/forms<int:id>", method=["DELETE"])
def delete_form(id):
    pass


app.run()