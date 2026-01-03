from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Hello from Flask</h1>
    <p>Ad Soyad: Barış OCAK</p>
    """

if __name__ == "__main__":
    app.run(debug=True)
