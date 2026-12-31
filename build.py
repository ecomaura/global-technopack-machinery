"""Builds the site into docs/. Edit products.json or add photos to images/, then run: python3 build.py"""
import json, html, pathlib, shutil, hashlib, re
D = json.load(open("products.json", encoding="utf-8")); e = html.escape
OUT = pathlib.Path("docs"); shutil.rmtree(OUT, ignore_errors=True); (OUT/"products").mkdir(parents=True)
for f in ("style.css","site.js"): shutil.copy(f, OUT)
shutil.copytree("images", OUT/"images")
V = hashlib.md5(b"".join(p.read_bytes() for p in [pathlib.Path("style.css"),pathlib.Path("site.js"),*sorted(pathlib.Path("images").iterdir())])).hexdigest()[:8]
TEL, TELH = "+91 79772 32678", "+917977232678"
ADDR = "Unit No. 3 (Ground Floor) & 205 (2nd Floor), Shiv Shakti Industrial Premises, Sitaram Mill Compound, J R Boricha Marg, Lower Parel, Mumbai 400011"
R = {r["id"]: r for r in D["ranges"]}; P = D["products"]

def icon(n, c="i"):
    s = pathlib.Path(f"icons/{n}.svg").read_text()
    s = s[s.index("<svg"):]
    s = re.sub(r'\s(class|width|height|role)="[^"]*"', "", s.split(">",1)[0]) + ">" + s.split(">",1)[1]
    if n == "whatsapp": s = s.replace("<svg", '<svg fill="currentColor"', 1)
    return s.replace("<svg", f'<svg class="{c}" aria-hidden="true"', 1)
def wa(text): return "https://wa.me/917977232678?text=" + e(__import__("urllib.parse").parse.quote(text))
def ph(name, up, key):
    """Real photo if images/<key>.jpg|png|webp exists, else a placeholder."""
    for x in ("jpg","png","webp"):
        if pathlib.Path(f"images/{key}.{x}").exists():
            return f'<div class="ph"><img src="{up}images/{key}.{x}?v={V}" alt="{e(name)}" loading="lazy"></div>'
    url = next((p["image"] for p in P if p["id"] == key and p.get("image")), None)
    if url: return f'<div class="ph"><img src="{e(url)}" alt="{e(name)}" loading="lazy" referrerpolicy="no-referrer"></div>'
    return f'<div class="ph">{icon("image")}<span>{e(name)}</span></div>'
def has(key): return any(pathlib.Path(f"images/{key}.{x}").exists() for x in ("jpg","png","webp"))
def head(tag, title, text=""):
    return f'<div class="head rv"><span class="tag">{tag}</span><h2>{title}</h2>{f"<p>{text}</p>" if text else ""}</div>'
def btn(href, label, kind=""): return f'<a class="btn {kind}" href="{href}">{label}{icon("arrow-right")}</a>'

def page(path, title, desc, body):
    up = "../" * path.count("/"); cur = path.split("/")[0]
    link = lambda h,t: f'<a href="{up}{h}?v={V}"{" aria-current=page" if cur==h or h.startswith(cur+".") else ""}>{t}</a>'
    drop = "".join(f'<a href="{up}products.html?v={V}#{r["id"]}">{e(r["name"])}</a>' for r in D["ranges"]) + link("services.html","Services")
    logo = f'<a class="logo" href="{up}index.html?v={V}"><img src="{up}images/logo.png?v={V}" alt="Global Technopack Machinery" width="900" height="256"></a>'
    s = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" type="image/png" href="{up}images/favicon.png?v={V}">
<meta name="theme-color" content="#011b52">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}style.css?v={V}"></head><body>
<div class="top"><div class="wrap"><span>{icon("map-pin")}Mumbai, India</span><span class="wide">Welcome to Global Technopack Machinery</span><a href="tel:{TELH}">{icon("phone")}{TEL}</a></div></div>
<header><div class="wrap">{logo}
<nav id="nav">{link("index.html","Home")}<div class="dd"><span class="ddh">{link("products.html","Products &amp; Services")}<button class="ddb" aria-label="Show product ranges" aria-expanded="false">{icon("chevron-down")}</button></span><div class="menu">{drop}</div></div>{link("industries.html","Industries")}{link("about.html","About Us")}{link("gallery.html","Gallery")}{link("contact.html","Contact Us")}</nav>
<a class="round" href="{up}products.html?v={V}#search" aria-label="Search products">{icon("search")}</a>
{btn(up+"contact.html?v="+V,"Get in Touch","cta")}
<button class="round burger" aria-label="Menu" aria-expanded="false" aria-controls="nav">{icon("menu")}</button></div></header>
<main>{body}
<section class="band"><div class="wrap split rv"><div><h2>Need a machine for your line?</h2><p>Tell us your product, container and output.</p></div><div class="actions"><a class="btn wa" href="{wa("Hi Global Technopack, I need a machine for my line.")}" target="_blank" rel="noopener">{icon("whatsapp")}Chat on WhatsApp</a><a class="btn light" href="tel:{TELH}">{icon("phone")}Call us</a></div></div></section></main>
<footer><div class="wrap cols"><div><span class="chip">{logo}</span><p>Packaging, filling, coding and pharma machinery.</p></div>
<div><h3>Pages</h3>{link("index.html","Home")}{link("about.html","About Us")}{link("services.html","Services")}{link("industries.html","Industries")}{link("gallery.html","Gallery")}{link("faq.html","FAQ")}{link("contact.html","Contact Us")}</div>
<div><h3>Products</h3>{"".join(link("products.html",e(r["name"])).replace(f"?v={V}",f"?v={V}#"+r["id"]).replace(" aria-current=page","") for r in D["ranges"][:6])}{link("products.html","All categories")}</div>
<div><h3>Reach us</h3><p>{icon("map-pin")} {e(ADDR)}</p><a href="tel:{TELH}">{icon("phone")} {TEL}</a></div></div>
<p class="wrap copy">&copy; 2026 Global Technopack Machinery</p></footer>
<a class="float" href="{wa("Hi Global Technopack, I have an enquiry.")}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{icon("whatsapp")}</a>
<script src="{up}site.js?v={V}"></script></body></html>'''
    (OUT/path).write_text(s, encoding="utf-8")

def price(p): return f'<p class="price">{e(p["price"])}</p>' if p.get("price") else ""
def photos(p, up):
    main, more = ph(p["name"],up,p["id"]), p.get("images", [])
    if len(more) < 2: return f'<div>{main}</div>'
    t = "".join(f'<button type="button" aria-label="Show photo {n}" aria-pressed="{str(n==1).lower()}"><img src="{e(u)}" alt="" loading="lazy" referrerpolicy="no-referrer"></button>' for n,u in enumerate(more,1))
    return f'<div class="photos">{main}<div class="thumbs">{t}</div></div>'
def card(p, up=""):
    return f'<article class="card rv" data-range="{p["range"]}"><a href="{up}products/{p["id"]}.html?v={V}">{ph(p["name"],up,p["id"])}<div class="cb"><h3>{e(p["name"])}</h3><p>{e(p["text"])}</p>{price(p)}<span class="more">View details{icon("arrow-right")}</span></div></a></article>'
def cards(items, up=""): return f'<div class="grid">{"".join(card(p,up) for p in items)}</div>'
def sec(inner, cls=""): return f'<section class="{cls}"><div class="wrap">{inner}</div></section>'
def tiles(items): return '<div class="grid four">' + "".join(f'<div class="tile rv">{icon(i,"big")}<h3>{e(t)}</h3><p>{e(x)}</p></div>' for i,t,x in items) + "</div>"
def banner(tag,title,text): return f'<section class="banner"><div class="wrap"><span class="tag">{tag}</span><h1>{title}</h1><p>{text}</p></div></section>'

IND_ICONS = ["pill","utensils","flask-conical","sparkles","package","milk"]
inds = tiles([(IND_ICONS[i],a,b) for i,(a,b) in enumerate(D["industries"])]).replace("four","")
steps = tiles([("clipboard-list","1. Share requirement","Product, container and output."),("search","2. Recommendation","We suggest the model that fits."),("wrench","3. Build and check","Prepared to specification."),("truck","4. Dispatch and support","Delivery and help getting started.")])
services = tiles([("cog","Machine supply","Filling, sealing, wrapping, coding, capping and labelling."),("wrench","Repair service","Repairs for packaging machines."),("clipboard-list","Model selection","Help matching a model to your output."),("headphones","Operating support","Guidance on getting started.")])
why = tiles([("layers","Wide range","Several machine types from one supplier."),("cog","Built to requirement","Customised machines can be made."),("check","Manual to automatic","Choose the level your line needs."),("shield-check","Spares and repairs","Band sealer belts and machine repair.")])
FAQ = [("What machines do you offer?","Filling, sealing, wrapping, shrink tunnel, coding, labelling, capping, vacuum packing and filtration machines, plus belts and repair service."),("Can a machine be customised?","Yes. Share your requirement and we can discuss it."),("How do I get a quote?","Send your product, container and output on WhatsApp or call us."),("Where are you located?","Lower Parel, Mumbai.")]
faq = '<div class="faq">' + "".join(f'<details class="rv"><summary>{q}{icon("chevron-down")}</summary><p>{a}</p></details>' for q,a in FAQ) + "</div>"
gallery = lambda items: '<div class="grid gal">' + "".join(f'<figure class="rv">{ph(p["name"],"","gallery-"+p["id"] if has("gallery-"+p["id"]) else p["id"])}<figcaption>{e(p["name"])}</figcaption></figure>' for p in items) + "</div>"
opts = "".join(f'<option data-id="{p["id"]}">{e(p["name"])}</option>' for p in P)
form = f'''<form class="form rv" data-wa><label>Your name<input name="Name" required autocomplete="name"></label>
<label>Company<input name="Company" autocomplete="organization"></label>
<label class="full">Machine<select name="Machine" id="machine"><option>Not sure yet</option>{opts}</select></label>
<label class="full">Product, container and output<textarea name="Requirement" rows="4"></textarea></label>
<button class="btn wa full">{icon("whatsapp")}Send on WhatsApp</button></form>'''

feats = "".join(f'<div>{icon(i,"big")}<p><b>{a}</b><br>{b}</p></div>' for i,a,b in [("cog","Since 1985","in Mumbai"),("layers","Custom Solutions","for various industries"),("shield-check","Manual to","automatic models"),("headphones","Selection &amp;","operating support")])
slides = "".join(f'<a class="card" href="products.html?v={V}#{r["id"]}">{ph(r["name"],"","range-"+r["id"] if has("range-"+r["id"]) else next(p["id"] for p in P if p["range"]==r["id"]))}<div class="cb"><h3>{e(r["name"])}</h3><span class="more">{sum(p["range"]==r["id"] for p in P)} {"product" if sum(p["range"]==r["id"] for p in P)==1 else "products"}{icon("arrow-right")}</span></div></a>' for r in D["ranges"])
page("index.html","Global Technopack Machinery | Packaging machinery, Mumbai","Packaging machinery for pharma, food, cosmetics and allied industries.",
f'''<section class="hero" style="--bg:url('images/hero-bg.{"jpg" if pathlib.Path("images/hero-bg.jpg").exists() else "svg"}?v={V}')"><div class="wrap"><div class="copyblock"><span class="tag">Packaging machinery solutions</span>
<h1>Complete Packaging Solutions for Your Business</h1><p>Packaging and process machinery for pharmaceuticals, food, cosmetics and allied industries.</p>
<div class="actions">{btn("products.html?v="+V,"Explore Products")}<a class="btn ghost" href="contact.html?v={V}">Request a Quote</a></div></div></div></section>
<div class="feats"><div class="wrap">{feats}</div></div>
{sec(head("Our products","Our Product Range","Packaging and process machinery for efficient, accurate production.")+f'<div class="carousel"><button class="round prev" aria-label="Previous">{icon("chevron-left")}</button><div class="track">{slides}</div><button class="round next" aria-label="Next">{icon("chevron-right")}</button></div>',"soft")}
{sec(head("Industries","Industries We Serve","Machinery for diverse industries and applications.")+inds,"dark")}
{sec(head("Featured","Popular Machines")+cards([q for i in ("automatic-liquid-filling-machine","flow-wrapping-machine","tij-batch-coding-machine") for q in P if q["id"]==i]))}
{sec(head("Why Global Technopack","Why Choose Us")+why,"soft")}
{sec(f'<div class="split rv">{ph("Workshop photo","","workshop")}<div><span class="tag">About us</span><h2>Packaging machinery from Mumbai</h2><p>Global Technopack Machinery is a supplier based in Lower Parel, serving pharma, food, chemical and cosmetic manufacturers since 1985.</p>{btn("about.html?v="+V,"More about us")}</div></div>')}
{sec(head("Process","How We Work")+steps,"soft")}
{sec(head("Services","What We Do")+services)}
{sec(head("Gallery","Machines in Focus")+gallery(P[:6])+f'<p class="center">{btn("gallery.html?v="+V,"See the gallery")}</p>',"soft")}
{sec(head("FAQ","Common Questions")+faq)}
{sec(head("Enquiry","Request a Quote")+form,"soft")}''')

chips = '<button data-f="" aria-pressed="true">All</button>' + "".join(f'<button data-f="{r["id"]}" aria-pressed="false">{e(r["name"])}</button>' for r in D["ranges"])
page("products.html","Products | Global Technopack Machinery","All Global Technopack machines.", banner("Our products","Our Product Range","Filter by range or search by name.")+
 sec(f'<label class="find">{icon("search")}<input id="q" type="search" placeholder="Search machines" aria-label="Search machines"></label><div class="chips">{chips}</div>{cards(P)}<p id="none" hidden>No machines match. Try another name or choose All.</p>',"soft"))
for p in P:
    spec = ('<table>'+"".join(f"<tr><th>{e(a)}</th><td>{e(b)}</td></tr>" for a,b in p["specs"])+'</table>') if p["specs"] else "<p>Ask us for specifications for your output and container.</p>"
    page(f'products/{p["id"]}.html', p["name"]+" | Global Technopack Machinery", p["text"],
     banner(e(R[p["range"]]["name"]), e(p["name"]), e(p["text"]))+
     sec(f'<div class="split top-a rv">{photos(p,"../")}<div>{price(p)}{f'<p>{e(p["about"])}</p>' if p.get("about") else ""}<h2>Specifications</h2>{spec}<div class="actions"><a class="btn wa" target="_blank" rel="noopener" href="{wa("Hi Global Technopack, please quote for: "+p["name"].replace("&amp;","&"))}">{icon("whatsapp")}Quote on WhatsApp</a>{btn("../contact.html?v="+V+"&machine="+p["id"],"Send enquiry","ghost")}</div></div></div>')+
     (sec(head("More","Related Products")+cards(rel,"../"),"soft") if (rel:=[q for q in P if q["range"]==p["range"] and q!=p]) else ""))
page("about.html","About Us | Global Technopack Machinery","About Global Technopack Machinery.", banner("About us","Packaging machinery since 1985","Global Technopack Machinery, Lower Parel, Mumbai.")+
 sec(f'<div class="split rv">{ph("Office photo","","office")}<div><h2>Who we are</h2><p>A Mumbai supplier of filling, sealing, wrapping, coding, labelling, capping and vacuum packing machines, filter presses and spares.</p><p>Tell us what you pack and we help you choose a suitable model.</p></div></div>')+sec(head("Why Global Technopack","Why Choose Us")+why,"soft"))
page("services.html","Services | Global Technopack Machinery","Machine supply, customisation and support.", banner("Services","What We Do","From choosing a model to getting it running.")+sec(services)+sec(head("Process","How We Work")+steps,"soft"))
page("industries.html","Industries | Global Technopack Machinery","Industries Global Technopack serves.", banner("Industries","Industries We Serve","Machinery for diverse applications.")+sec(inds,"soft"))
page("gallery.html","Gallery | Global Technopack Machinery","Global Technopack machine gallery.", banner("Gallery","Machines in Focus","Photos of our machines.")+sec(gallery(P),"soft"))
page("faq.html","FAQ | Global Technopack Machinery","Common questions.", banner("FAQ","Common Questions","Quick answers before you enquire.")+sec(faq,"soft"))
page("contact.html","Contact Us | Global Technopack Machinery","Contact Global Technopack by WhatsApp or phone.", banner("Contact","Get in Touch","Send your requirement on WhatsApp or call us.")+
 sec(f'<div class="split top-a"><div class="rv"><h2>Reach us</h2><p>{icon("phone")} <a href="tel:{TELH}">{TEL}</a></p><p>{icon("map-pin")} {e(ADDR)}</p><p>{icon("clock")} Message us on WhatsApp any time.</p><p><a class="btn ghost" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&query=Shiv+Shakti+Industrial+Premises+Lower+Parel+Mumbai">{icon("map-pin")}Open in Maps</a></p></div>{form}</div>',"soft"))
print(len(list(OUT.rglob("*.html"))),"pages, version",V)
