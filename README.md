# Toebosch Architectuur – website

Statische namaak van de Framer-site van Toebosch Architectuur (Venlo). Puur HTML/CSS/JS, geen framework of build-tools nodig.

## Structuur

```
index.html, about.html, contact.html, projecten.html   pagina's
projects/<slug>.html                                    projectdetailpagina's
privacy-policy.html, terms-conditions.html, 404.html
assets/css/style.css   alle styling
assets/js/main.js      menu, scroll-animaties, tellers, FAQ, slider, contactformulier
content/projects.json  projecten (beheerd via Pages CMS)
src/content.py         overige teksten en afbeeldingen
build.py               genereert de HTML uit src/content.py en content/projects.json
.pages.yml             formulieren voor Pages CMS
```

## Projecten beheren (Pages CMS)

De klant beheert projecten via https://app.pagescms.org (log in met GitHub, kies deze repo).
Na opslaan bouwt GitHub Actions (`.github/workflows/build.yml`) de site automatisch opnieuw:
Framer-foto's worden naar `assets/img/uploads/projecten/` gehaald, grote uploads verkleind en de HTML gegenereerd.

## Overige content aanpassen

1. Wijzig teksten of projecten in `src/content.py` (of de opmaak in `build.py` / `assets/`).
2. Draai `python3 build.py` (Python 3.8+).
3. Commit de gegenereerde HTML.

Lokaal bekijken: `python3 -m http.server` en open http://localhost:8000.

## Online zetten

**GitHub Pages:** Settings → Pages → Deploy from a branch → `main` / root.
Netlify, Vercel of Cloudflare Pages werken ook (geen build-command nodig).

## Let op

- **Afbeeldingen** worden nog geladen vanaf het Framer-CDN (`framerusercontent.com`). Als het Framer-project ooit verdwijnt, verdwijnen die ook. Download ze naar `assets/img/` en pas `IMG` in `src/content.py` aan om volledig onafhankelijk te zijn.
- **Contactformulier** opent het e-mailprogramma van de bezoeker (mailto). Voor echte verzending kun je bv. Formspree of Netlify Forms koppelen.
- **Nieuwsbriefveld** in de footer heeft nog geen backend.
- Sommige secties komen uit het oorspronkelijke Framer-template en zijn nog Engelstalig/placeholder (How We Work, testimonial, FAQ, juridische pagina's).
