from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>🐳 Docker Day 1 Challenge</h1>
    <h2>Python Flask Application</h2>
    <p>Application is successfully running inside Docker.</p>
    """

@app.route('/health')
def health():
    return {
        "status": "Running",
        "Application": "Flask Docker Demo"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)