from flask import Flask, render_template
import os

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)

# ======================
# PAGE ROUTES
# ======================

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")

@app.route("/weather")
def weather():
    return render_template("weather.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/signup")
def signup():
    return render_template("signup.html")

@app.route("/features")
def features():
    return render_template("features.html")

@app.route("/fertilizer")
def fertilizer():
    return render_template("fertilizer.html")


# ======================
# TEST ROUTE
# ======================

@app.route("/test")
def test():
    return "Smart Crop Advisory UI is Live 🚀"


# ======================
# RUN FOR RAILWAY
# ======================

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)