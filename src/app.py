from flask import Flask
app = Flask(__name__)

@app.route("/")
def index():
    return "MegaCorpOne Web App v1.0"

if __name__ == "__main__":
    app.run()

@app.route("/health")
def health():
    return {"status": "ok"}
