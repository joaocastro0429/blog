from flask import Flask

app =  Flask(__name__)

@app.route("/")
def home():
    return "Olá bem vindo a home"


if "__name__" == "__main__":
    app.run(debug=True)


    