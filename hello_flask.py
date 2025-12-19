from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Flask!"

@app.route("/goodbye")
def goodbye():
    return "Goodbye, Flask!"

@app.route("/user")
def user():
    return "{id:1, user:username1}"

if __name__ == "__main__":
    app.run(debug=True)