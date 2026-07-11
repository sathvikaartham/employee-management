from flask import Flask
from flask_cors import CORS
from routes import register_routes

app = Flask(__name__)

# Enable CORS
CORS(app)

register_routes(app)

@app.route("/")
def home():
    return "✅ Employee Management Backend Connected to MySQL!"
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )