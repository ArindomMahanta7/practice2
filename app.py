from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Experiment 7 - GitHub Actions</h1>
    <p>Docker image built successfully!</p>
    <p>Welcome to the Flask application.</p>
    """

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "message": "Application is running"
    })

@app.route('/about')
def about():
    return jsonify({
        "experiment": 7,
        "topic": "Docker and GitHub Actions",
        "version": "1.0"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
