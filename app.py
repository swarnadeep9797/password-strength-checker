from flask import Flask, render_template, request, jsonify
from strength import analyze_password

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/check")
def check_password():
    data = request.get_json(silent=True) or {}
    password = data.get("password", "")
    if not isinstance(password, str):
        return jsonify({"error": "Password must be text."}), 400
    if len(password) > 256:
        return jsonify({"error": "Please test a password of 256 characters or fewer."}), 400
    return jsonify(analyze_password(password))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)