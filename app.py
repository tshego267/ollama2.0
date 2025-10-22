from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from your_rag_script import query_rag

app = Flask(__name__)
app.secret_key = "your_secret_key_here"  # needed for flash messages

# Dummy credentials
VALID_USERNAME = "user"
VALID_PASSWORD = "pass"

@app.route("/")
def root():
    # Redirect to signin page
    return redirect(url_for("signin"))

@app.route("/signin", methods=["GET", "POST"])
def signin():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if username == VALID_USERNAME and password == VALID_PASSWORD:
            return redirect(url_for("home"))
        else:
            flash("Invalid username or password", "error")
            return render_template("signin.html")
    return render_template("signin.html")

@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/chat")
def chat_page():
    return render_template("chat.html")

@app.route("/chat_api", methods=["POST"])
def chat_api():
    message = request.json.get("message", "")
    if not message:
        return jsonify({"response": "Please enter a message."})
    response = query_rag(message)
    return jsonify({"response": response})

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/quiz")
def quiz():
    return render_template("quiz.html")


if __name__ == "__main__":
    app.run(debug=True)
