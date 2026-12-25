import pathlib

code = '''import json, pathlib
from flask import Flask, request, render_template_string

app = Flask(__name__)
DATA_FILE = pathlib.Path.home() / "projects/notes-app/notes.json"

HTML = """<!doctype html>
<html>
<head><meta name="viewport" content="width=device-width,initial-scale=1"><title>Notes Search</title></head>
<body style="font-family:sans-serif;max-width:600px;margin:30px auto;padding:0 16px;">
  <h2>Notes Search</h2>
  <form method="get">
    <input name="q" value="{{q}}" placeholder="Search notes..." style="padding:8px;width:70%;">
    <button type="submit" style="padding:8px 14px;">Search</button>
  </form>
  <ul>
  {% for n in notes %}
    <li>{{ "[x]" if n.get("done") else "[ ]" }} {{ n.get("text", "") }}</li>
  {% else %}
    <li>Koi note nahi mila.</li>
  {% endfor %}
  </ul>
</body>
</html>"""

def load_notes():
    if not DATA_FILE.exists():
        return []
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []

@app.route("/")
def home():
    q = request.args.get("q", "").strip()
    notes = load_notes()
    if q:
        notes = [n for n in notes if q.lower() in str(n.get("text", "")).lower()]
    return render_template_string(HTML, q=q, notes=notes)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
'''

pathlib.Path("app.py").write_text(code, encoding="utf-8")
print("app.py ready")
