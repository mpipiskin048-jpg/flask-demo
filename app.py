import threading
import time
import webbrowser
from flask import Flask, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Flask + PyInstaller Demo</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: linear-gradient(135deg, #0f172a, #1e293b);
            color: #f8fafc;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 24px;
        }
        .card {
            max-width: 600px;
            width: 100%;
            background: rgba(30, 41, 59, 0.9);
            border: 1px solid rgba(148, 163, 184, 0.25);
            border-radius: 16px;
            padding: 32px;
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.4);
        }
        .badge {
            display: inline-block;
            background: rgba(34, 197, 94, 0.15);
            color: #4ade80;
            border: 1px solid rgba(74, 222, 128, 0.35);
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 13px;
            font-weight: 600;
            margin-bottom: 16px;
        }
        h1 { font-size: 26px; margin-bottom: 12px; }
        p { color: #cbd5e1; line-height: 1.6; margin-bottom: 20px; }
        .info {
            background: rgba(15, 23, 42, 0.7);
            border-radius: 10px;
            padding: 16px;
            font-family: Consolas, monospace;
            font-size: 13px;
            color: #93c5fd;
            margin-bottom: 20px;
        }
        button {
            background: #3b82f6;
            color: white;
            border: none;
            padding: 10px 18px;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
        }
        button:hover { background: #2563eb; }
        #ping-result { margin-top: 12px; font-size: 14px; color: #4ade80; }
    </style>
</head>
<body>
    <div class="card">
        <div class="badge">Сервер запущен</div>
        <h1>Локальный сервер на Flask работает</h1>
        <p>
            Демонстрационная страница собрана на Python + Flask и упакована в исполняемый файл через PyInstaller.
        </p>
        <div class="info">
            Host: 127.0.0.1<br>
            Port: 5000<br>
            Status: OK
        </div>
        <button onclick="checkPing()">Проверить отклик сервера</button>
        <div id="ping-result"></div>
    </div>

    <script>
        async function checkPing() {
            const res = await fetch('/api/status');
            const data = await res.json();
            document.getElementById('ping-result').textContent =
                `Ответ сервера: ${data.status} (${data.time})`;
        }
    </script>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML_PAGE)


@app.route("/api/status")
def status():
    return {
        "status": "running",
        "framework": "Flask",
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
    }


def open_browser():
    time.sleep(1.2)
    webbrowser.open("http://127.0.0.1:5000")


if __name__ == "__main__":
    threading.Thread(target=open_browser, daemon=True).start()
    app.run(host="127.0.0.1", port=5000, debug=False)