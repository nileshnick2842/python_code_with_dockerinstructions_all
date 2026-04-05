from flask import Flask
import os
import socket

app = Flask(__name__)

@app.route('/')
def home():
    app_name = os.environ.get('APP_NAME', 'DevOps Dashboard')
    version = os.environ.get('APP_VERSION', '1.0')
    author = os.environ.get('AUTHOR', 'Nilesh')
    hostname = socket.gethostname()

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{app_name}</title>
        <style>
            body {{
                background: linear-gradient(135deg, #1a1a2e, #16213e, #0f3460);
                color: white;
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                margin: 0;
            }}
            .dashboard {{
                background: rgba(255,255,255,0.1);
                border-radius: 20px;
                padding: 40px;
                text-align: center;
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255,255,255,0.2);
                max-width: 600px;
                width: 90%;
            }}
            h1 {{ color: #e94560; font-size: 2.5em; margin-bottom: 10px; }}
            .badge {{
                background: #e94560;
                padding: 5px 15px;
                border-radius: 20px;
                font-size: 0.9em;
                margin: 5px;
                display: inline-block;
            }}
            .info-box {{
                background: rgba(255,255,255,0.05);
                border-radius: 10px;
                padding: 20px;
                margin: 20px 0;
                text-align: left;
            }}
            .info-row {{
                display: flex;
                justify-content: space-between;
                padding: 8px 0;
                border-bottom: 1px solid rgba(255,255,255,0.1);
            }}
            .label {{ color: #a8a8b3; }}
            .value {{ color: #e94560; font-weight: bold; }}
        </style>
    </head>
    <body>
        <div class="dashboard">
            <h1>🐳 {app_name}</h1>
            <span class="badge">Version {version}</span>
            <span class="badge">Built by {author}</span>
            <div class="info-box">
                <div class="info-row">
                    <span class="label">App Name</span>
                    <span class="value">{app_name}</span>
                </div>
                <div class="info-row">
                    <span class="label">Version</span>
                    <span class="value">{version}</span>
                </div>
                <div class="info-row">
                    <span class="label">Author</span>
                    <span class="value">{author}</span>
                </div>
                <div class="info-row">
                    <span class="label">Container Hostname</span>
                    <span class="value">{hostname}</span>
                </div>
                <div class="info-row">
                    <span class="label">Environment</span>
                    <span class="value">Docker + AWS EC2</span>
                </div>
            </div>
            <p style="color: #a8a8b3; font-size: 0.9em;">
                Running inside Docker container on AWS EC2 🚀
            </p>
        </div>
    </body>
    </html>
    """
    return html

@app.route('/health')
def health():
    return {'status': 'healthy', 'app': os.environ.get('APP_NAME', 'DevOps Dashboard')}, 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
    