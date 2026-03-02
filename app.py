from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Smart Crop Advisory is Live 🚀"

@app.route("/test")
def test():
    return jsonify({
        "status": "success",
        "message": "Railway deployment working!"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)