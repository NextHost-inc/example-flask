from flask import Flask, jsonify
import time

app = Flask(__name__)

@app.get("/")
def health():
    return jsonify({
        "status": "ok uwu 2",
        "timestamp": int(time.time())
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
