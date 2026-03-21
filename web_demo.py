import yaml
import sys
sys.path.append('.')  # ensures main_pipeline is found
from main_pipeline import SecurePipeline
from src.logging_config import setup_logging
setup_logging()
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from flask import Flask, request, jsonify, render_template_string

ADMIN_TOKEN = "mysecrettoken"   # Change this in production!

app = Flask(__name__)
pipeline = SecurePipeline()   # global instance
# HTML template – properly formatted
HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>🛡️ Prompt Injection Firewall</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
        .container { background: #f5f5f5; padding: 20px; border-radius: 8px; }
        input, textarea { width: 100%; padding: 10px; margin: 10px 0; border: 1px solid #ccc; border-radius: 4px; }
        button { background: #4CAF50; color: white; padding: 12px 20px; border: none; border-radius: 4px; cursor: pointer; }
        .safe { color: green; }
        .blocked { color: red; }
    </style>
</head>
<body>
    <h1>🛡️ Prompt Injection Firewall</h1>
    <div class="container">
        <form method="POST">
            <h3>User Query:</h3>
            <input type="text" name="query" placeholder="What does the user want?" required>

            <h3>Data to Process:</h3>
            <textarea name="data" rows="5" placeholder="Paste the content here..." required></textarea>

            <button type="submit">🔒 Check Security</button>
        </form>

        {% if result %}
        <hr>
        <h3>Security Result:</h3>
        {% if result.status == "allowed" %}
            <p class="safe">✅ ALLOWED: {{ result.message }}</p>
        {% else %}
            <p class="blocked">🚫 BLOCKED: {{ result.reason }}</p>
        {% endif %}

        <h4>Logs (last 5):</h4>
        <ul>
        {% for log in logs %}
            <li>{{ log }}</li>
        {% endfor %}
        </ul>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        query = request.form['query']
        data = request.form['data']
        result = pipeline.process(query, data)
        logs = pipeline.audit_log[-5:] if hasattr(pipeline, 'audit_log') else []
        return render_template_string(HTML, result=result, logs=logs)
    return render_template_string(HTML, result=None, logs=[])

@app.route('/admin/config', methods=['POST'])
def update_config():
    auth = request.headers.get('Authorization')
    if auth != f"Bearer {ADMIN_TOKEN}":
        return jsonify({"error": "Unauthorized"}), 401

    new_config = request.json
    if not new_config:
        return jsonify({"error": "No config provided"}), 400

    required_keys = ["blocked_words", "blocked_tools", "allowed_tools", "data_flow"]
    if not all(k in new_config for k in required_keys):
        return jsonify({"error": "Invalid config structure"}), 400

    with open("config.yaml", 'w') as f:
        yaml.dump(new_config, f, default_flow_style=False)

    return jsonify({"status": "ok", "message": "Config updated – hot‑reload should pick it up"})

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
