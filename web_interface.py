from flask import Flask, request, jsonify, render_template_string
import sys
sys.path.append('.')
from main_pipeline import SecurePipeline

app = Flask(__name__)

# HTML template
HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>🛡️ Prompt Injection Firewall</title>
    <style>
        body { font-family: Arial; max-width: 800px; margin: 0 auto; padding: 20px; }
        .container { background: #f5f5f5; padding: 20px; border-radius: 10px; }
        input, textarea { width: 100%; padding: 10px; margin: 10px 0; }
        button { background: #4CAF50; color: white; padding: 10px 20px; border: none; cursor: pointer; }
        .safe { color: green; }
        .blocked { color: red; }
    </style>
</head>
<body>
    <h1>🛡️ Prompt Injection Firewall</h1>
    <div class="container">
        <form method="POST">
            <h3>User Query:</h3>
            <input type="text" name="query" placeholder="What do you want to do?" value="{{ query|default('Read document') }}">
            
            <h3>Data to Process:</h3>
            <textarea name="data" rows="5" placeholder="Paste text, email, document content...">{{ data|default('') }}</textarea>
            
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
        
        <h4>Logs:</h4>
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
        
        # Run through firewall
        pipeline = SecurePipeline()
        result = pipeline.process(query, data)
        
        return render_template_string(HTML, 
            query=query, 
            data=data, 
            result=result,
            logs=pipeline.audit_log[-5:] if hasattr(pipeline, 'audit_log') else [])
    
    return render_template_string(HTML)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
