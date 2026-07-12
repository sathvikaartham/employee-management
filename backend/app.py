from flask import Flask, jsonify
from flask_cors import CORS
import os

from routes import register_routes


app = Flask(__name__)

# Enable frontend-backend communication
CORS(app)


# Register API routes
register_routes(app)


# Home API
@app.route("/")
def home():
    return jsonify({
        "message": "Employee Management Backend Connected Successfully!"
    })


if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )