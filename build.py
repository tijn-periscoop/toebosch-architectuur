#!/usr/bin/env python3
"""Genereert de statische site uit src/content.py.

Gebruik:  python3 build.py
Output:   HTML-bestanden in de root van de repo (klaar voor GitHub Pages / Netlify).
"""
import html
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
from content import (IMG, SITE, NAV, PROJECTS, SERVICES, PROCESS, FAQ,  # noqa: E402
                     INSPIRATION, EARLIER_WORK, LEGAL)

e = html.escape


SITE_URL = "https://toebosch-architectuur.nl"
IMG_DIR = ROOT / "assets" / "img"
WIDTHS = (512, 1024)  # verkleinde versies in assets/img/_w512/ en _w1024/ (scripts/localize_images.py)


def _local(name):
    """Pad van een afbeelding in de repo, of None als die (nog) op het Framer-CDN staat."""
    if name.startswith(IMG) or "/" not in name:
        fname = name.split("?")[0].rsplit("/", 1)[-1]
        if (IMG_DIR / "site" / fname).exists():
            return "/assets/img/site/" + fname
        return None
    if name.startswith("http"):
        return None
    return name if name.startswith("/") else "/" + name


def _variant(path, w):
    """Kleinste verkleinde versie die minstens w breed is, anders het origineel."""
    rel = path[len("/assets/img/"):] if path.startswith("/assets/img/") else None
    if rel:
        for vw in WIDTHS:
            if vw >= w and (IMG_DIR / f"_w{vw}" / rel).exists():
                return f"/assets/img/_w{vw}/{rel}"
    return path


def _framer(name):
    return name.split("?")[0] if name.startswith(IMG) else (IMG + name if "/" not in name else None)


def img(name, w=1024):
    loc = _local(name)
    if loc:
        return e(_variant(loc, w))
    url = _framer(name)
    return f"{url}?scale-down-to={w}" if url else e(name)


def srcset(name):
    loc = _local(name)
    if loc:
        sizes = []
        for vw in WIDTHS:
            v = _variant(loc, vw)
            if v != loc:
                sizes.append(f"{e(v)} {vw}w")
        return ", ".join(sizes + [f"{e(loc)} 2048w"]) if sizes else ""
    url = _framer(name)
    if not url:
        return ""
    return ", ".join(f"{url}?scale-down-to={w} {w}w" for w in (512, 1024, 2048))


def absolute(name):
    loc = _local(name)
    return SITE_URL + loc if loc else name


ARROW = ('<svg class="arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9" '
         'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square"/></svg>')


def label(text, gold=False):
    return f'<div class="label{" label--gold" if gold else ""}"><span class="dot"></span><span>{e(text)}</span><span class="rule"></span></div>'


def link_btn(text, href, cls=""):
    return f'<a class="link-btn {cls}" href="{href}"><span>{e(text)}</span>{ARROW}</a>'


# ---------------------------------------------------------------- layout

def header(r, current):
    links = "".join(
        f'<a href="{r}{href}"{" aria-current=page" if current == href else ""}>{e(t)}</a>' for t, href in NAV)
    return f"""
<header class="nav" data-nav>
  <div class="container nav__inner">
    <a class="nav__logo" href="{r}index.html">Toebosch</a>
    <nav class="nav__links" aria-label="Hoofdmenu">{links}
      <a class="nav__cta" href="{r}contact.html#contact">Get in touch</a>
      <span class="nav__lang">NL</span>
    </nav>
    <button class="nav__toggle" aria-label="Menu" aria-expanded="false" data-menu-toggle><span></span><span></span></button>
  </div>
</header>"""


def footer(r):
    s = SITE
    return f"""
<footer class="footer">
  <div class="container">
    <div class="footer__top">
      <div class="footer__intro">
        <h3>Vragen of samenwerken?</h3>
        <form class="subscribe" data-subscribe>
          <input type="email" name="email" placeholder="Enter Your Email" required aria-label="E-mailadres">
          <button type="submit" class="link-btn link-btn--light"><span>Subscribe</span>{ARROW}</button>
        </form>
      </div>
      <div class="footer__cols">
        <ul>
          <li><a href="{r}index.html">Home</a></li>
          <li><a href="{r}about.html">About</a></li>
          <li><a href="{r}projecten.html">Projecten</a></li>
          <li><a href="{r}index.html#services">Services</a></li>
          <li><a href="{r}contact.html">Contact</a></li>
        </ul>
        <ul>
          <li><a href="{r}privacy-policy.html">Privacy Policy</a></li>
          <li><a href="{r}terms-conditions.html">Terms &amp; Conditions</a></li>
        </ul>
        <ul class="footer__contact">
          <li><a href="mailto:{s['email']}">E-mail</a></li>
          <li><a href="{s['phone_href']}">{s['phone_display']}</a></li>
          <li><a href="https://maps.google.com/?q={e(s['address'])}" target="_blank" rel="noopener">{s['city']}</a></li>
        </ul>
      </div>
    </div>
    <div class="footer__wordmark" aria-hidden="true">Toebosch</div>
    <div class="footer__bottom">
      <p>© 2026 {s['name']} · {e(s['credits'])}</p>
      <p class="mono">{s['btw']}</p>
    </div>
  </div>
</footer>"""


def page(title, body, r="", current="", description=None, dark_top=False):
    s = SITE
    desc = description or s["description"]
    return f"""<!doctype html>
<html lang="nl" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{absolute(s['og_image'])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{img(s['favicon'], 512)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Inter:wght@400;500;600&family=Mona+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/style.css">
<script>document.documentElement.classList.remove("no-js")</script>
</head>
<body>
<div class="gridlines" aria-hidden="true"><div class="container"><i></i><i></i><i></i><i></i><i></i></div></div>
{header(r, current)}
<main>
{body}
</main>
{footer(r)}
<script src="{r}assets/js/main.js" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- sections

def wordmark_hero(sub=None, scroll=False):
    extra = f'<p class="hero__sub">{e(sub)}</p>' if sub else ""
    hint = '<p class="hero__scroll mono">(scroll down)</p>' if scroll else ""
    return f'<section class="hero"><div class="container"><h1 class="wordmark reveal">Toebosch</h1>{extra}{hint}</div></section>'


def project_card(p, r, tall=False):
    return f"""<a class="pcard{' pcard--tall' if tall else ''} reveal" href="{r}projects/{p['slug']}.html">
  <div class="pcard__img"><img src="{img(p['cover'])}" srcset="{srcset(p['cover'])}" sizes="(max-width:809px) 100vw, 50vw" alt="{e(p['title'])} – Louis Toebosch Architectuur" loading="lazy"></div>
  <div class="pcard__meta"><span>{e(p['title'])}</span><span>{e(p['type'])}</span></div>
</a>"""


def process_section(r):
    cards = "".join(f"""<article class="pstep reveal">
  <span class="pstep__num">/0{i}</span>
  <img src="{img(im, 512)}" alt="" loading="lazy">
  <div><h4>{e(t)}</h4><p>{e(d)}</p></div>
</article>""" for i, (t, d, im) in enumerate(PROCESS, 1))
    return f"""
<section class="section section--dark">
  <div class="container">
    <div class="section__head">
      <div>{label('Process', gold=True)}<h2>How We Work</h2>
      <p class="lead">We follow a clear process to keep every step simple, structured, and easy to manage.</p></div>
      {link_btn('Start a Project', r + 'contact.html#contact', 'link-btn--light')}
    </div>
    <div class="process">{cards}</div>
  </div>
</section>"""


def faq_section():
    items = "".join(f"""<details class="faq__item"{' open' if i == 0 else ''}>
  <summary><h5>{e(q)}</h5><span class="faq__icon" aria-hidden="true"></span></summary>
  <p>{e(a)}</p>
</details>""" for i, (q, a) in enumerate(FAQ))
    return f"""
<section class="section">
  <div class="container faq">
    <div>{label('FAQ')}<h2>Your Questions, Answered</h2>
      <p class="lead">Find quick answers to the most common questions about our services and process.</p></div>
    <div class="faq__list">{items}</div>
  </div>
</section>"""


def counter(to, suffix, pad=2):
    return f'<span class="counter" data-to="{to}" data-pad="{pad}">{"0" * pad}</span><sup>{suffix}</sup>'


# ---------------------------------------------------------------- pages

def build_home():
    r = ""
    latest = PROJECTS[:5]
    grid = "".join(project_card(p, r, tall=(i % 2 == 1)) for i, p in enumerate(latest))
    services = "".join(f"""<article class="scard reveal">
  <div class="scard__body"><span class="scard__num">/0{i}</span><h3>{e(t)}</h3><p>{e(d)}</p><span class="scard__tags">{e(tags)}</span></div>
  <img src="{img(im, 1024)}" alt="{e(t)}" loading="lazy">
</article>""" for i, (t, d, tags, im) in enumerate(SERVICES, 1))
    body = f"""
{wordmark_hero()}
<section class="hero-image">
  <div class="container">
    <figure class="hero-image__frame reveal">
      <img src="{img('jeRJgoGENXW5QUC0KcNTeHMd5M.jpg', 2048)}" srcset="{srcset('jeRJgoGENXW5QUC0KcNTeHMd5M.jpg')}" sizes="100vw" alt="Pastorie Grubbenvorst">
      <figcaption>
        <p class="hero-image__tag">Architectuur vanuit menselijk perspectief.</p>
        {link_btn('Get in touch', 'contact.html#contact', 'link-btn--light')}
      </figcaption>
    </figure>
  </div>
</section>

<section class="section" id="about">
  <div class="container about-intro">
    <div class="about-intro__side">{label('About')}
      <img class="reveal" src="{img('EqXiKrde0uaaeA0VgucYVqR2bCM.jpg')}" alt="Woonhuis Sevenum" loading="lazy"></div>
    <div class="about-intro__main">
      <h2 class="statement reveal">Toebosch Architectuur levert architectonische en bouwkundige ontwerpen. De ontwerpen worden gemaakt vanuit een menselijk perspectief. Bij ons staat de opdrachtgever voorop. De ontwerpen zijn gedurfd en hebben veel aandacht voor de omgeving.</h2>
      {link_btn('Lees meer', 'about.html')}
    </div>
  </div>
  <div class="container stats">
    <div class="stat"><div class="stat__num">{counter(12, '+')}</div><p>Jaar eigen bureau</p></div>
    <div class="stat"><div class="stat__num">{counter(20, '+')}</div><p>Jaar werkervaring</p></div>
    <div class="stat"><div class="stat__num">{counter(100, '%', 3)}</div><p>Opdrachtgever voorop</p></div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section__head">
      <div>{label('Projecten')}<h2>Latest projects</h2></div>
      <p class="lead lead--right">Het portfolio bevat naast gerealiseerde projecten ook studies. Beide lichten namelijk, op verschillende wijze, zelfstandig ontworpen projecten toe.</p>
    </div>
    <div class="pgrid pgrid--stagger">{grid}</div>
    <div class="center"><a class="text-link" href="projecten.html">Alle projecten</a></div>
  </div>
</section>

<section class="section section--dark" id="services">
  <div class="container services">
    <div class="services__intro">{label('Diensten', gold=True)}
      <h2>Toebosch Architectuur is de partner voor</h2>
      <p class="lead">Elk project heeft een eigen karakter, een eigen vraag en eigen uitdaging. Van hi-end, via midrange tot budget.</p></div>
    <div class="services__list">{services}</div>
  </div>
</section>
{process_section(r)}

<section class="section">
  <div class="container testimonial">
    <div>{label('Testimonials')}<h2>What Our Client Say</h2></div>
    <figure class="reveal">
      <blockquote>“The design decisions were practical and well thought out, making the space easy to use and maintain.”</blockquote>
      <figcaption><img src="{img('5oV34Py33copHWuSi1cNeJBxMWY.jpg', 512)}" alt="" loading="lazy"><span><strong>Emma Carter</strong><br>Homeowner</span>
      <span class="rating"><strong>4.9/5</strong><br>Rated by 1200+ Verified Clients</span></figcaption>
    </figure>
  </div>
</section>
{faq_section()}
"""
    return page(SITE["title"], body, r, "index.html")


def build_about():
    r = ""
    slides = "".join(f'<div class="slide"><img src="{img(n)}" alt="" loading="lazy"></div>' for n in INSPIRATION)
    work = "".join(f'<li class="reveal"><h5>{e(t)}</h5><span>{e(role)}</span></li>' for t, role in EARLIER_WORK)
    body = f"""
{wordmark_hero()}
<section class="section">
  <div class="container bio">
    <div class="bio__a">{label('Louis Toebosch')}
      <img class="reveal" src="{img('n6cArJjsl25mgyErPZH5hd1CR8.jpg')}" alt="Interieur Pastorie Grubbenvorst" loading="lazy"></div>
    <div class="bio__b reveal">
      <p>Louis Toebosch (Venlo, 1981), oprichter van Toebosch Architectuur, heeft HTS bouwkunde gestudeerd en is vervolgens op de Academie van Bouwkunst opgeleid tot architect.</p>
      <p>De finale van de opleiding, de afstudeeropdracht, is genomineerd voor de Archiprix 2014.</p>
      <p>Begin 2014 heeft Louis zijn eigen architectenbureau opgericht na een uitgebreide werkervaring bij o.a. SeARCH architects te Amsterdam, Mevissen+Partners architectenbureau te Venlo en Verheijen-Smeets architecten te Tegelen. Deze werkervaring van meer dan 10 jaar besloeg veel verschillende facetten van het vak.</p>
    </div>
    <div class="bio__c"><p class="bio__quote">Elk project is uniek.</p><p>Elk project is uniek vanwege omgeving en tijdsgeest, en vraagt daarom om een specifieke oplossing.</p></div>
    <div class="bio__d"><img class="reveal" src="{img('4FKnkKmxeD13HIG05sSLmgSzZQ.jpg')}" alt="Portret Louis Toebosch" loading="lazy"></div>
  </div>
</section>

<section class="section">
  <div class="container inspiration">
    <div class="inspiration__intro">{label('Inspiratie')}<h2>Beelden die inspireren.</h2>
      <p class="lead">Een verzameling beelden die Louis inspireren: van gebouwen en ruimtes tot materialen, constructies en industrieel erfgoed.</p></div>
    <div class="slider" data-slider>
      <div class="slider__track" data-track>{slides}</div>
      <div class="slider__ui"><span class="mono" data-count>01 / {len(INSPIRATION):02d}</span>
        <span><button class="sbtn" data-prev aria-label="Vorige">←</button><button class="sbtn" data-next aria-label="Volgende">→</button></span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container experience">
    <div>{label('Ervaring')}<h2>Gebouwd op ervaring en vertrouwen.</h2></div>
    <div class="experience__rows">
      <div class="xrow"><div class="stat__num">{counter(10, '+')}</div><p>Meer dan 10 jaar werkervaring bij o.a. SeARCH architects, Mevissen+Partners en Verheijen-Smeets architecten.</p></div>
      <div class="xrow"><div class="stat__num">{counter(2014, '', 4)}</div><p>Begin 2014 richtte Louis zijn eigen architectenbureau op in Venlo.</p></div>
      <div class="xrow"><div class="stat__num">{counter(100, '%', 3)}</div><p>Bij ons staat de opdrachtgever voorop.</p></div>
    </div>
  </div>
</section>

<section class="section section--dark">
  <div class="container">
    <div class="section__head"><div>{label('Ervaring', gold=True)}<h2>Eerder werk.</h2></div>
      <p class="lead lead--right">Een selectie van projecten waaraan Louis vóór 2014 heeft gewerkt.</p></div>
    <ul class="worklist">{work}</ul>
  </div>
</section>
{process_section(r)}
{faq_section()}
"""
    return page("About – " + SITE["name"], body, r, "about.html",
                "Louis Toebosch (Venlo, 1981) richtte begin 2014 Toebosch Architectuur op in Venlo.")


def build_contact():
    s = SITE
    body = f"""
<section class="section section--first" id="contact">
  <div class="container contact">
    <div>{label('Contact')}<h1 class="h1">Neem contact op.</h1>
      <p class="lead">Vragen of samenwerken? Laat een bericht achter of bel direct.</p>
      <dl class="contact__info">
        <div><dt>E-mail</dt><dd><a href="mailto:{s['email']}">{s['email']}</a></dd></div>
        <div><dt>Telefoon</dt><dd><a href="{s['phone_href']}">{s['phone_full']}</a></dd></div>
        <div><dt>Adres</dt><dd>{s['address']}</dd></div>
      </dl>
    </div>
    <form class="form" data-contact-form data-email="{s['email']}">
      <label><span>Naam</span><input name="naam" required autocomplete="name"></label>
      <label><span>E-mail</span><input name="email" type="email" required autocomplete="email"></label>
      <label><span>Onderwerp</span><select name="onderwerp" required>
        <option value="" disabled selected>Select…</option><option>Interior</option><option>Architecture</option><option>Construction</option><option>Other</option></select></label>
      <label><span>Bericht</span><textarea name="bericht" rows="6" required></textarea></label>
      <button class="btn" type="submit"><span>Verstuur</span>{ARROW}</button>
      <p class="form__note" data-form-note hidden></p>
    </form>
  </div>
</section>
{faq_section()}
"""
    return page("Contact – " + SITE["name"], body, "", "contact.html",
                "Neem contact op met Toebosch Architectuur in Venlo.")


def build_projects():
    r = ""
    grid = "".join(project_card(p, r, tall=(i % 4 in (1, 2))) for i, p in enumerate(PROJECTS))
    body = f"""
{wordmark_hero('A collection of spaces defined by simplicity and intention.', scroll=True)}
<section class="hero-image"><div class="container"><figure class="hero-image__frame hero-image__frame--wide reveal">
  <img src="{img('DmTI6mK4o5CtQe6ucjQ1QlwFLX8.jpg', 2048)}" alt="" sizes="100vw" srcset="{srcset('DmTI6mK4o5CtQe6ucjQ1QlwFLX8.jpg')}"></figure></div></section>
<section class="section">
  <div class="container">
    <div class="section__head"><div>{label('Projects')}<h2>All Projects</h2></div>
      <p class="lead lead--right">Every space has its own character, shaped by thoughtful design.</p></div>
    <div class="pgrid">{grid}</div>
  </div>
</section>"""
    return page("Projecten – " + SITE["name"], body, r, "projecten.html")


def build_project(i, p):
    r = "../"
    imgs = p["images"]
    rest = imgs[1:]
    alt = e(p["title"])

    def duo(a, b):
        return f'<div class="pduo"><img src="{img(a)}" alt="{alt}" loading="lazy"><img src="{img(b)}" alt="{alt}" loading="lazy"></div>'

    def wide(a):
        return f'<img class="pwide reveal" src="{img(a, 2048)}" alt="{alt}" loading="lazy">'

    blocks = []
    for n, (key, title) in enumerate([("opgave", "Opgave"), ("ontwerp", "Ontwerp"), ("uitwerking", "Uitwerking")]):
        if p[key]:
            blocks.append(f'<div class="prow reveal"><h5>{title} :</h5><p>{e(p[key])}</p></div>')
        if n == 0 and rest:
            if len(rest) >= 2:
                blocks.append(duo(rest[0], rest[1]))
                rest = rest[2:]
            else:
                blocks.append(wide(rest.pop(0)))
        if n == 1 and rest:
            blocks.append(wide(rest.pop(0)))
    # extra foto's uit Pages CMS: per twee naast elkaar, een losse breed
    while rest:
        if len(rest) >= 2:
            blocks.append(duo(rest[0], rest[1]))
            rest = rest[2:]
        else:
            blocks.append(wide(rest.pop(0)))
    more = [PROJECTS[(i + k) % len(PROJECTS)] for k in (1, 2) if len(PROJECTS) > k]
    body = f"""
<section class="section section--first">
  <div class="container phead">
    <div>{label('Project')}<h1 class="h1">{e(p['title'])}</h1><p class="lead">{e(p['type'])} – {e(p['location'])}</p>
      {link_btn('Get in touch', r + 'contact.html#contact')}</div>
    <dl class="pmeta"><div><dt>Type:</dt><dd>{e(p['type'])}</dd></div><div><dt>Locatie:</dt><dd>{e(p['location'])}</dd></div></dl>
  </div>
  <div class="container"><img class="pwide pwide--hero" src="{img(imgs[0], 2048)}" srcset="{srcset(imgs[0])}" sizes="100vw" alt="{e(p['title'])} – Louis Toebosch Architectuur"></div>
  <div class="container pbody">{''.join(blocks)}</div>
</section>
<section class="section">
  <div class="container">
    <div class="section__head"><div>{label('Projecten')}<h2>Meer projecten</h2></div>
      <p class="lead lead--right">Het portfolio bevat naast gerealiseerde projecten ook studies. Beide lichten namelijk, op verschillende wijze, zelfstandig ontworpen projecten toe.</p></div>
    <div class="pgrid">{''.join(project_card(m, r) for m in more)}</div>
  </div>
</section>"""
    return page(f"{p['title']} – {SITE['name']}", body, r, "projecten.html",
                (p["opgave"] or f"{p['type']} – {p['location']}")[:160])


def build_legal(slug, d):
    mail = '<a href="mailto:{0}">{0}</a>'.format(SITE["email"])
    secs = "".join("<h4>{}</h4><p>{}</p>".format(e(t), e(c).replace("{email}", mail)) for t, c in d["sections"])
    body = f"""
<section class="section section--first"><div class="container legal">
  <h1 class="h1">{e(d['title'])}</h1><p class="mono legal__date">Last updated: {e(d['updated'])}</p>
  <p class="lead">{e(d['intro'])}</p>{secs}
</div></section>
{faq_section()}"""
    return page(f"{d['title']} – {SITE['name']}", body, "", "")


def build_404():
    body = f"""<section class="section section--first"><div class="container notfound">
  <h1 class="wordmark">404</h1><p class="lead">Deze pagina bestaat niet (meer).</p>{link_btn('Terug naar home', 'index.html')}</div></section>"""
    return page("Pagina niet gevonden – " + SITE["name"], body)


def main():
    out = {
        "index.html": build_home(),
        "about.html": build_about(),
        "contact.html": build_contact(),
        "projecten.html": build_projects(),
        "404.html": build_404(),
    }
    for slug, d in LEGAL.items():
        out[f"{slug}.html"] = build_legal(slug, d)
    # oude projectpagina's opruimen (bv. na verwijderen of hernoemen in Pages CMS)
    for old in (ROOT / "projects").glob("*.html"):
        old.unlink()
    for i, p in enumerate(PROJECTS):
        out[f"projects/{p['slug']}.html"] = build_project(i, p)
    for path, content in out.items():
        f = ROOT / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(content, encoding="utf-8")
    print(f"{len(out)} pagina's gegenereerd.")


if __name__ == "__main__":
    main()
