import os
import socket

from flask import Flask

app = Flask(__name__)

VERSION = os.environ.get("APP_VERSION", "v1")
GIT_SHA = os.environ.get("GIT_SHA", "local")

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lab 7 CI/CD</title>
<style>
body { margin: 0; min-height: 100vh; display: grid; place-items: center;
       font-family: "Segoe UI", Arial, sans-serif; background: #0f172a; color: #e2e8f0; }
.card { background: #1e293b; padding: 32px 40px; border-radius: 14px;
        max-width: 520px; box-shadow: 0 10px 30px rgba(0, 0, 0, .4); }
h1 { margin: 0 0 6px; font-size: 1.6rem; }
p { margin: 4px 0; color: #94a3b8; }
.row { margin-top: 18px; display: grid; grid-template-columns: auto 1fr; gap: 6px 16px; }
.k { color: #38bdf8; font-weight: 600; }
</style>
</head>
<body>
<div class="card">
<h1>Hello from my CI/CD pipeline, version two</h1>
<p>This page was built and deployed automatically.</p>
<div class="row">
<span class="k">Version</span><span>__VERSION__</span>
<span class="k">Commit</span><span>__SHA__</span>
<span class="k">Served by</span><span>__HOST__</span>
</div>
</div>
</body>
</html>"""

@app.route("/")
def home():
    return (PAGE.replace("__VERSION__", VERSION)
                .replace("__SHA__", GIT_SHA[:7])
                .replace("__HOST__", socket.gethostname()))

@app.route("/health")
def health():
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)