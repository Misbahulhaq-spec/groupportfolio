from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    # Local development only. Azure uses the Gunicorn startup command
    # documented in README.md.
    app.run(host="127.0.0.1", port=5000, debug=True)
