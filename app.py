from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)

@app.route("/health")
def health():
    return {"status": "healthy"}

@app.route("/hello")
def hello():
    return {"message": "Hello from Python Web Application!"}
