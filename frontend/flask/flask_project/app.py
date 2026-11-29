
from flask import Flask, jsonify

# Create Flask application
app = Flask(__name__)


# Home route
@app.route("/")
def home():
    return "Welcome to Flask Framework!"


# Health check API
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "framework": "Flask",
        "version": "1.0"
    })


# Application entry point
if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
