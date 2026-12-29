"""Builds the site into docs/. Edit products.json, then run: python3 build.py"""
import json, html, pathlib, shutil
D = json.load(open("products.json", encoding="utf-8"))
OUT = pathlib.Path("docs"); shutil.rmtree(OUT, ignore_errors=True); (OUT/"machines").mkdir(parents=True)
shutil.copy("style.css", OUT); shutil.copy("site.js", OUT)
e = html.escape
TEL, WA = "+91 79772 32678", "https://wa.me/917977232678"
ADDR = "Unit No. 3 (Ground Floor) & 205 (2nd Floor), Shiv Shakti Industrial Premises, Sitaram Mill Compound, J R Boricha Marg, Lower Parel, Mumbai 400011"
RANGES = {r["id"]: r for r in D["ranges"]}

def page(path, title, desc, body):
    up = "../" * path.count("/")
    nav = "".join(f'<a href="{up}{h}"{" aria-current=page" if h==path else ""}>{t}</a>' for h,t in
                  [("machines.html","Machines"),("about.html","About"),("contact.html","Contact")])
    (OUT/path).write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..125,400..800&family=Doto:wght@800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}style.css"></head><body>
<header><a class="brand" href="{up}index.html">Trumark</a><nav>{nav}</nav></header>
<main>{body}</main>
<footer><p><b>Trumark Packaging Solutions LLP</b><br>{e(ADDR)}</p>
<p><a href="tel:+917977232678">{TEL}</a><br><a href="{WA}">WhatsApp us</a></p></footer>
<script src="{up}site.js"></script></body></html>''', encoding="utf-8")

def rows(items, up=""):
    return '<ul class="rows">' + "".join(
      f'<li data-range="{p["range"]}"><a href="{up}machines/{p["id"]}.html"><h3>{e(p["name"])}</h3><p>{e(p["text"])}</p><span>{e(RANGES[p["range"]]["name"])}</span></a></li>'
      for p in items) + "</ul>"

ranges = "".join(f'<a href="machines.html#{r["id"]}"><h3>{e(r["name"])}</h3><p>{e(r["text"])}</p></a>' for r in D["ranges"])

page("index.html","Trumark | Packaging and pharma machinery, Mumbai",
 "Batch coding, mixing, filling, sealing, filtration and labelling machines from Lower Parel, Mumbai.", f'''
<section class="hero"><div><h1>Machines that fill, seal and code what you make</h1>
<p>Built for pharma, food, chemical and cosmetic manufacturers. Based in Mumbai since 1985.</p>
<p><a class="btn" href="machines.html">See all machines</a> <a class="btn ghost" href="contact.html">Ask for a quote</a></p></div>
<div class="coder"><div class="carton" aria-live="polite"><div class="head"></div>
<dl><dt>B. No.</dt><dd id="o-b">TM2612</dd><dt>Mfg.</dt><dd id="o-m">12/2026</dd><dt>MRP ₹</dt><dd id="o-p">149.00</dd></dl></div>
<fieldset><legend>Try your own batch code</legend>
<label>Batch <input id="i-b" maxlength="10" value="TM2612"></label>
<label>Mfg. <input id="i-m" maxlength="7" value="12/2026"></label>
<label>MRP <input id="i-p" maxlength="8" value="149.00" inputmode="decimal"></label></fieldset>
<p><a href="machines/batch-printing.html">See the batch printing machine</a></p></div></section>
<section><h2>Four ranges, one supplier</h2><div class="ranges">{ranges}</div></section>
<section><h2>Industries we build for</h2><table>{"".join(f"<tr><th>{e(a)}</th><td>{e(b)}</td></tr>" for a,b in D["industries"])}</table></section>
<section><h2>How an order works</h2><ol class="steps">
<li><b>Share your requirement</b> Product, container and output.</li><li><b>Get a recommendation</b> We suggest the model that fits.</li>
<li><b>Build and check</b> The machine is prepared to specification.</li><li><b>Dispatch and support</b> Delivery and help getting started.</li></ol></section>''')

chips = '<button data-f="" aria-pressed="true">All</button>' + "".join(f'<button data-f="{r["id"]}" aria-pressed="false">{e(r["name"])}</button>' for r in D["ranges"])
page("machines.html","Machines | Trumark","Every Trumark machine, by range.",
 f'<section><h1>Machines</h1><div class="chips">{chips}</div>{rows(D["products"])}</section>')

for p in D["products"]:
    spec = ("<h2>Specifications</h2><table>" + "".join(f"<tr><th>{e(a)}</th><td>{e(b)}</td></tr>" for a,b in p["specs"]) + "</table>") if p["specs"] else "<p>Ask us for the specification sheet for your output and container.</p>"
    rel = [q for q in D["products"] if q["range"]==p["range"] and q!=p]
    page(f'machines/{p["id"]}.html', f'{p["name"]} | Trumark', p["text"], f'''
<section><h1>{e(p["name"])}</h1><p class="lead">{e(p["text"])}</p>{spec}
<p><a class="btn" href="../contact.html?machine={p["id"]}">Ask for a quote</a></p></section>
<section><h2>Also in {e(RANGES[p["range"]]["name"])}</h2>{rows(rel,"../")}</section>''')

page("about.html","About | Trumark","Trumark Packaging Solutions LLP, Mumbai.", '''
<section><h1>Packaging machinery from Lower Parel</h1>
<p class="lead">Trumark Packaging Solutions LLP has supplied pharma, food, chemical and cosmetic manufacturers since 1985, as a manufacturer and exporter based in Mumbai.</p>
<p>The range covers batch coding, blending, homogenizing, tube and liquid filling, sealing, filter presses and labelling, from manual to automatic models. Custom builds are available, and we help you choose the right model.</p></section>''')

opts = "".join(f'<option value="{p["id"]}">{e(p["name"])}</option>' for p in D["products"])
page("contact.html","Contact | Trumark","Send Trumark your machine requirement on WhatsApp.", f'''
<section><h1>Tell us what you need to pack</h1>
<form id="enq"><label>Your name <input name="n" required></label>
<label>Machine <select name="p" id="machine"><option value="">Not sure yet</option>{opts}</select></label>
<label>Product, container and output <textarea name="m" rows="4"></textarea></label>
<button class="btn">Continue on WhatsApp</button></form>
<p>Or call <a href="tel:+917977232678">{TEL}</a>.</p></section>''')
print(len(list(OUT.rglob("*.html"))), "pages built")
