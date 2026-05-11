from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "This is my home page."

@app.route("/login")
def login():
    return "You are in the login page."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)