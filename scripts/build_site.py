"""Build the public Brain Library page from the paper notes in papers/.

Run:  python scripts/build_site.py
Output: _site/index.html  (this folder is what gets uploaded to swapnavaidya.com/brain/library/)

Rules:
- Every merged note in papers/ is published (merging the pull request is the approval).
- HTML comments in a note (the <!-- DRAFT ... --> hints) are never published.
- An empty section, such as an unwritten "Swapna's take", is left out of the page.
"""

import html
import pathlib
import re
from datetime import date

import markdown
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAPERS = ROOT / "papers"
OUT = ROOT / "_site"


def read_note(path):
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    if text.startswith("---"):
        _, front, body = text.split("---", 2)
        meta = yaml.safe_load(front) or {}
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)  # drop private drafting hints
    sections = []
    for block in re.split(r"^## ", body, flags=re.M)[1:]:
        heading, _, content = block.partition("\n")
        if content.strip():
            sections.append((heading.strip(), markdown.markdown(content.strip())))
    meta["sections"] = sections
    meta["slug"] = path.stem
    return meta


def card(n):
    tags = "".join(f'<span class="tag">{html.escape(str(t))}</span>' for t in n.get("tags") or [])
    doi = n.get("doi")
    link = f'<a href="https://doi.org/{html.escape(doi)}" target="_blank" rel="noopener">DOI</a>' if doi else ""
    pmid = n.get("pmid")
    pm = f' · <a href="https://pubmed.ncbi.nlm.nih.gov/{pmid}/" target="_blank" rel="noopener">PubMed</a>' if pmid else ""
    one_line = ""
    details = ""
    for heading, content in n["sections"]:
        if heading.lower() == "in one line":
            one_line = content
        else:
            cls = " take" if "take" in heading.lower() else ""
            details += f'<section class="sec{cls}"><h4>{html.escape(heading)}</h4>{content}</section>'
    search = " ".join(str(x) for x in [n.get("title"), n.get("authors"), n.get("journal"), " ".join(map(str, n.get("tags") or []))]).lower()
    return f"""
  <article class="paper" id="{n['slug']}" data-search="{html.escape(search)}" data-tags="{html.escape(' '.join(map(str, n.get('tags') or [])))}">
    <div class="meta">{html.escape(str(n.get('year', '')))} · {html.escape(str(n.get('journal', '')))} · {html.escape(str(n.get('study_type', '')))}</div>
    <h3>{html.escape(str(n.get('title', n['slug'])))}</h3>
    <div class="authors">{html.escape(str(n.get('authors', '')))}</div>
    <div class="oneline">{one_line}</div>
    <details><summary>Read the note</summary>{details}</details>
    <div class="foot"><div class="tags">{tags}</div><div class="links">{link}{pm}</div></div>
  </article>"""


def build():
    notes = [read_note(p) for p in sorted(PAPERS.glob("*.md"))]
    notes.sort(key=lambda n: (str(n.get("year", "")), n["slug"]), reverse=True)
    all_tags = sorted({str(t) for n in notes for t in (n.get("tags") or [])})
    chips = '<button class="chip on" data-tag="">All</button>' + "".join(
        f'<button class="chip" data-tag="{html.escape(t)}">{html.escape(t)}</button>' for t in all_tags
    )
    page = TEMPLATE.replace("{{CARDS}}", "".join(card(n) for n in notes))
    page = page.replace("{{CHIPS}}", chips).replace("{{COUNT}}", str(len(notes)))
    page = page.replace("{{UPDATED}}", date.today().strftime("%B %Y"))
    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(page, encoding="utf-8")
    print(f"Built {OUT / 'index.html'} with {len(notes)} papers")


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Evidence Library · Swapna's Brain</title>
<meta name="description" content="Short, clinician-written notes on the evidence in AI and psychiatry, consultation-liaison psychiatry and women's mental health.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root { --blush:#f7e4e1; --blush-deep:#e8c4be; --gold:#b8913a; --gold-soft:#d9bf7f; --ink:#3a2c2a; --muted:#7a6a66; --card:#fffaf8; }
  * { box-sizing:border-box; }
  body { margin:0; font-family:Inter,system-ui,sans-serif; color:var(--ink); background:linear-gradient(180deg,var(--blush) 0,#fdf6f4 320px); line-height:1.6; }
  header { max-width:880px; margin:0 auto; padding:56px 24px 24px; }
  .eyebrow { color:var(--gold); letter-spacing:.14em; text-transform:uppercase; font-size:12px; font-weight:600; }
  h1 { font-family:"Cormorant Garamond",serif; font-weight:600; font-size:clamp(34px,6vw,52px); margin:6px 0 10px; }
  .lede { color:var(--muted); max-width:640px; margin:0; }
  .back { display:inline-block; margin-bottom:18px; color:var(--gold); text-decoration:none; font-size:14px; }
  .tools { max-width:880px; margin:0 auto; padding:0 24px 8px; }
  input[type=search] { width:100%; padding:12px 16px; border:1px solid var(--blush-deep); border-radius:999px; font:inherit; background:#fff; }
  input[type=search]:focus { outline:2px solid var(--gold-soft); }
  .chips { display:flex; flex-wrap:wrap; gap:8px; margin:14px 0 4px; }
  .chip { border:1px solid var(--blush-deep); background:#fff; color:var(--ink); padding:5px 12px; border-radius:999px; font:inherit; font-size:13px; cursor:pointer; }
  .chip.on { background:var(--gold); border-color:var(--gold); color:#fff; }
  main { max-width:880px; margin:0 auto; padding:12px 24px 64px; display:grid; gap:18px; }
  .paper { background:var(--card); border:1px solid #f0dcd7; border-left:4px solid var(--gold-soft); border-radius:14px; padding:22px 24px; box-shadow:0 1px 2px rgba(58,44,42,.04); }
  .meta { font-size:12.5px; color:var(--gold); font-weight:600; text-transform:uppercase; letter-spacing:.06em; }
  .paper h3 { font-family:"Cormorant Garamond",serif; font-size:24px; line-height:1.25; margin:6px 0 4px; }
  .authors { font-size:13.5px; color:var(--muted); }
  .oneline p { margin:12px 0 4px; font-size:16px; }
  details { margin-top:8px; }
  summary { cursor:pointer; color:var(--gold); font-weight:500; font-size:14px; }
  .sec h4 { margin:16px 0 4px; font-size:13px; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); }
  .sec p, .sec ul { margin:4px 0; } .sec li { margin:2px 0; }
  .sec.take { background:var(--blush); border-radius:10px; padding:4px 14px 10px; margin-top:16px; }
  .sec.take h4 { color:var(--gold); }
  .foot { display:flex; justify-content:space-between; align-items:center; gap:12px; margin-top:14px; flex-wrap:wrap; }
  .tag { display:inline-block; font-size:12px; background:var(--blush); color:var(--ink); padding:2px 9px; border-radius:999px; margin:2px 4px 2px 0; }
  .links a { color:var(--gold); font-size:13.5px; font-weight:500; }
  .empty { text-align:center; color:var(--muted); display:none; }
  footer { text-align:center; color:var(--muted); font-size:13px; padding:0 24px 40px; }
</style>
</head>
<body>
<header>
  <a class="back" href="/brain/">← Swapna's Brain</a>
  <div class="eyebrow">Evidence Library · {{COUNT}} papers</div>
  <h1>What the evidence actually says</h1>
  <p class="lede">Short notes on papers worth knowing in AI and psychiatry, consultation-liaison psychiatry and women's mental health, each read and approved by a psychiatrist before it appears here.</p>
</header>
<div class="tools">
  <input type="search" id="q" placeholder="Search by title, author, journal or topic" aria-label="Search the library">
  <div class="chips" id="chips">{{CHIPS}}</div>
</div>
<main id="list">{{CARDS}}
  <p class="empty" id="empty">No papers match that search yet.</p>
</main>
<footer>Updated {{UPDATED}} · For education, not medical advice · Swapna Vaidya, MD, FAPA, FACLP</footer>
<script>
  const q = document.getElementById('q'), chips = document.querySelectorAll('.chip'), cards = document.querySelectorAll('.paper');
  let tag = '';
  function filter() {
    const term = q.value.trim().toLowerCase(); let shown = 0;
    cards.forEach(c => {
      const ok = (!term || c.dataset.search.includes(term)) && (!tag || c.dataset.tags.split(' ').includes(tag));
      c.style.display = ok ? '' : 'none'; if (ok) shown++;
    });
    document.getElementById('empty').style.display = shown ? 'none' : 'block';
  }
  q.addEventListener('input', filter);
  chips.forEach(b => b.addEventListener('click', () => { chips.forEach(x => x.classList.remove('on')); b.classList.add('on'); tag = b.dataset.tag; filter(); }));
</script>
</body>
</html>
"""

if __name__ == "__main__":
    build()
