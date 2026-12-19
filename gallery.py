import json
import re
import time
from html import escape
from pathlib import Path


def render(db):
    cards = []
    for key, added, head, light, full in db.execute(
        "select * from clips order by added desc"
    ):
        if not re.fullmatch("[a-f0-9]{12}", key):
            continue
        video = next(Path(key).glob("original.*"), None)
        if not video:
            continue
        try:
            meta = json.loads(head.split(" | ", 3)[3])
        except (ValueError, IndexError):
            meta = {}
        author = meta.get("uploader") or Path(head.split(" | ")[2]).name
        speech = " ".join(
            line.strip()
            for line in light.splitlines()[2:]
            if line.strip() and not line.isdigit() and "-->" not in line
        )
        cat = (
            "Coding"
            if re.search(
                "vibe coding|engineering team|build software", speech, re.IGNORECASE
            )
            else "AI tools"
            if re.search(r"\b(ai|agent|claude|chatgpt)\b", speech, re.IGNORECASE)
            else "Apps"
            if re.search("messages|spotify|app ", speech, re.IGNORECASE)
            else "Other"
        )
        cards.append(f'''<article data-tag="{cat}"><a href="{video.as_uri() if video.is_absolute() else video.resolve().as_uri()}"><img loading="lazy" src="{(Path(key) / "001.jpg").resolve().as_uri()}" alt="Play original"><b>▶ Play</b></a>
<section><small>{cat.upper()}　 /　 {time.strftime("%d %b", time.localtime(added))}</small><h2>{escape(str(author))}</h2><p>{escape(speech[:140])}…</p>
<a href="{(Path(key) / "standard.txt").resolve().as_uri()}">Report ↗</a>　<button>Copy transcript</button>
<pre hidden>{escape(light)}</pre><div hidden>{escape(full)}</div></section></article>''')
    page = (
        """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>Video Inbox</title>
<style>*{box-sizing:border-box}body{background:#101315;color:#f5f4ee;font:16px system-ui;margin:6vh auto;padding:0 5%;max-width:1320px}h1{font-size:clamp(38px,6vw,70px);letter-spacing:-.055em;margin:12px 0 24px}small,a,button{color:#b4f89d}input,select,article{background:#1c2023;border:1px solid #343b3e;color:inherit;border-radius:17px;overflow:hidden}input,select{padding:16px;font:inherit}input{width:68%}select{width:30%}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(315px,100%),1fr));gap:20px;margin-top:20px}article>a{display:block;position:relative}img{width:100%;height:300px;object-fit:contain;background:#080909}b{position:absolute;bottom:12px;left:14px;padding:8px 14px;background:#151a17ed;border-radius:20px}section{padding:20px}h2{margin:8px 0}p{color:#c6caca;line-height:1.5;height:6em;overflow:hidden}button,a{background:none;border:none;cursor:pointer;font:inherit;text-decoration:none;padding:0}button:hover,a:hover{text-decoration:underline}</style>
<small>LOCAL LIBRARY　 /　 <span id=count></span></small><h1>Video Inbox</h1>
<input type=search placeholder="Search speech, creators or on-screen text"><select><option>All topics<option>Coding<option>AI tools<option>Apps<option>Other</select><main>"""
        + "".join(cards)
        + r"""</main>
<script>
const q=document.querySelector('input'),s=document.querySelector('select'),cards=[...document.querySelectorAll('article')];
function filter(){let n=0;for(const c of cards){c.hidden=(s.selectedIndex>0&&s.value!==c.dataset.tag)||!q.value.toLowerCase().trim().split(/\s+/).every(w=>c.textContent.toLowerCase().includes(w));if(!c.hidden)n++}document.querySelector('#count').textContent=n+' SAVED'}
q.oninput=s.onchange=filter;filter()
for(const c of cards)c.querySelector('button').onclick=async function(){const t=c.querySelector('pre').textContent;try{await navigator.clipboard.writeText(t);this.textContent='Copied ✓'}catch{prompt('Copy transcript',t)}}
</script>"""
    )
    temp = Path("gallery.tmp")
    temp.write_text(page)
    temp.replace("gallery.html")
