import json
import pathlib
from flask import Flask, request, render_template_string

app = Flask(__name__)
BASE_DIR = pathlib.Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "notes.json"
IMG_DIR = BASE_DIR / "static" / "images"

PROFILE = {
    "name": "Danish",
    "role": "Carpenter & Interior Woodwork",
    "city": "Lucknow",
    "phone": "9616702008",
    "whatsapp_phone": "919616702008",
    "about": "Main doors, wooden partitions, arches, salon/office counters, LED mirrors aur custom furniture ka kaam."
}

CAPTIONS = {
    "3864.jpg": "Double wooden door & frame",
    "425ebf70-f06e-4929-8a28-5d54b3a976e9-1_all_314.jpg": "Site work & custom wood framing",
    "425ebf70-f06e-4929-8a28-5d54b3a976e9-1_all_568.jpg": "Arch cutout & plywood partition",
    "425ebf70-f06e-4929-8a28-5d54b3a976e9-1_all_583.jpg": "Cutting tools & measurement work",
    "425ebf70-f06e-4929-8a28-5d54b3a976e9-1_all_644.jpg": "Full room partition skeleton",
    "425ebf70-f06e-4929-8a28-5d54b3a976e9-1_all_749.jpg": "Reception counter & wall shelves",
    "425ebf70-f06e-4929-8a28-5d54b3a976e9-1_all_750.jpg": "Vanity cabinet & mirror fitting",
    "425ebf70-f06e-4929-8a28-5d54b3a976e9-1_all_751.jpg": "LED mirrors & grid shelf unit",
    "425ebf70-f06e-4929-8a28-5d54b3a976e9-1_all_752.jpg": "Wall cabinet & fluted paneling",
    "425ebf70-f06e-4929-8a28-5d54b3a976e9-1_all_753.jpg": "Finished counter & display rack"
}

HTML = """<!doctype html>
<html lang="hi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{{ profile.name }} — {{ profile.role }}</title>
  <style>
    :root{--bg:#f4f2ec;--card:#ffffff;--ink:#181816;--muted:#5c5a54;--line:#e2ded4;--accent:#1f6f4a;}
    *{box-sizing:border-box;}
    body{margin:0;background:var(--bg);color:var(--ink);font-family:system-ui,-apple-system,sans-serif;line-height:1.5;}
    .wrap{max-width:920px;margin:24px auto;padding:0 16px 48px;}
    .hero{background:linear-gradient(135deg,#1b1f1d,#2d3732);color:#fff;border-radius:16px;padding:24px;margin-bottom:18px;}
    .tag{display:inline-block;background:rgba(255,255,255,.14);padding:4px 12px;border-radius:999px;font-size:13px;margin-bottom:10px;}
    .hero h1{margin:0 0 8px;font-size:30px;}
    .hero p{margin:0 0 14px;color:#e6e6e0;}
    .actions{display:flex;gap:10px;flex-wrap:wrap;}
    .btn{display:inline-block;text-decoration:none;padding:10px 16px;border-radius:10px;font-weight:600;font-size:15px;}
    .btn-call{background:#fff;color:#181816;}
    .btn-wa{background:var(--accent);color:#fff;}
    .card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px;margin-bottom:18px;}
    h2{margin:0 0 12px;font-size:20px;}
    .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px;}
    .tile{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#faf9f5;cursor:pointer;}
    .tile img{width:100%;height:205px;object-fit:cover;display:block;}
    .cap{padding:9px 11px;font-size:13.5px;color:var(--ink);}
    .search-row{display:flex;gap:8px;flex-wrap:wrap;}
    input{flex:1;min-width:210px;padding:11px 12px;border:1px solid #cbc6b8;border-radius:10px;font-size:15px;}
    button{padding:11px 18px;border:0;border-radius:10px;background:#181816;color:#fff;font-size:15px;font-weight:600;cursor:pointer;}
    .notes{list-style:none;padding:0;margin:14px 0 0;}
    .notes li{padding:9px 12px;border:1px solid var(--line);border-radius:10px;margin-bottom:8px;background:#fcfbf8;}
    .muted{color:var(--muted);font-size:14px;}
    .modal{display:none;position:fixed;inset:0;background:rgba(0,0,0,.82);align-items:center;justify-content:center;padding:16px;z-index:50;}
    .modal.open{display:flex;}
    .modal img{max-width:95vw;max-height:85vh;border-radius:12px;box-shadow:0 12px 32px rgba(0,0,0,.5);}
  </style>
</head>
<body>
  <div class="wrap">
    <section class="hero">
      <div class="tag">{{ profile.role }} • {{ profile.city }}</div>
      <h1>{{ profile.name }}</h1>
      <p>{{ profile.about }}</p>
      <p class="muted" style="color:#d5d8d5;">Phone: {{ profile.phone }}</p>
      <div class="actions">
        <a class="btn btn-call" href="tel:{{ profile.phone }}">Call Karein</a>
        <a class="btn btn-wa" href="https://wa.me/{{ profile.whatsapp_phone }}?text=Namaste%20Danish%2C%20carpenter%20kaam%20ke%20liye%20baat%20karni%20thi." target="_blank" rel="noopener">WhatsApp</a>
      </div>
    </section>

    <section class="card">
      <h2>Kaam Ki Photos ({{ photos|length }})</h2>
      {% if photos %}
        <div class="grid">
          {% for item in photos %}
            <div class="tile" onclick="openModal('/static/images/{{ item.name }}')">
              <img src="/static/images/{{ item.name }}" alt="{{ item.caption }}" loading="lazy">
              <div class="cap">{{ item.caption }}</div>
            </div>
          {% endfor %}
        </div>
      {% else %}
        <p class="muted">Abhi <code>static/images</code> mein photos nahi hain. Phone se copy karke refresh karein.</p>
      {% endif %}
    </section>

    <section class="card">
      <h2>Notes Search</h2>
      <form class="search-row" method="get">
        <input name="q" value="{{ q }}" placeholder="Notes mein search karein...">
        <button type="submit">Search</button>
      </form>
      <ul class="notes">
        {% for n in notes %}
          <li>{{ "[x]" if n.get("done") else "[ ]" }} {{ n.get("text", "") }}</li>
        {% else %}
          <li class="muted">Koi note nahi mila.</li>
        {% endfor %}
      </ul>
    </section>
  </div>

  <div class="modal" id="modal" onclick="closeModal()">
    <img id="modalImg" src="" alt="Preview">
  </div>
  <script>
    function openModal(src){
      document.getElementById("modalImg").src = src;
      document.getElementById("modal").classList.add("open");
    }
    function closeModal(){
      document.getElementById("modal").classList.remove("open");
    }
  </script>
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

def load_photos():
    if not IMG_DIR.exists():
        return []
    exts = {".jpg", ".jpeg", ".png", ".webp"}
    files = sorted([p.name for p in IMG_DIR.iterdir() if p.suffix.lower() in exts])
    return [{"name": f, "caption": CAPTIONS.get(f, f)} for f in files]

@app.route("/")
def home():
    q = request.args.get("q", "").strip()
    notes = load_notes()
    if q:
        notes = [n for n in notes if q.lower() in str(n.get("text", "")).lower()]
    return render_template_string(HTML, profile=PROFILE, photos=load_photos(), q=q, notes=notes)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
