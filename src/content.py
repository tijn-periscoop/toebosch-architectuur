"""Alle content van de site. Pas hier teksten/afbeeldingen aan en draai `python3 build.py`."""

import json
import re
import unicodedata
from pathlib import Path


IMG = "https://framerusercontent.com/images/"


def _slugify(text):
    text = unicodedata.normalize("NFD", str(text or "")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _load_projects():
    path = Path(__file__).resolve().parent.parent / "content" / "projects.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    items = data.get("projects", []) if isinstance(data, dict) else data
    projects, seen = [], set()
    for p in items or []:
        if not p or not (p.get("title") or "").strip():
            continue
        images = [i for i in (p.get("images") or []) if i]
        cover = p.get("cover") or (images[0] if images else "")
        if not cover:
            continue
        slug = _slugify(p.get("slug") or p["title"])
        while slug in seen:
            slug += "-2"
        seen.add(slug)
        projects.append({
            "slug": slug,
            "title": p["title"].strip(),
            "type": (p.get("type") or "").strip(),
            "location": (p.get("location") or "").strip(),
            "cover": cover,
            "images": images or [cover],
            "opgave": (p.get("opgave") or "").strip(),
            "ontwerp": (p.get("ontwerp") or "").strip(),
            "uitwerking": (p.get("uitwerking") or "").strip(),
        })
    return projects

SITE = {
    "name": "Toebosch Architectuur",
    "title": "Toebosch Architectuur – Architectuur vanuit menselijk perspectief",
    "description": (
        "Toebosch Architectuur levert architectonische en bouwkundige ontwerpen vanuit een "
        "menselijk perspectief. Gedurfde ontwerpen met veel aandacht voor de omgeving, waarbij "
        "de opdrachtgever voorop staat."
    ),
    "og_image": IMG + "JKDA1iMbkdJKLKhbU9bXK2gXe7Y.png",
    "favicon": IMG + "yL0Fm2qnYrjy1klWlzj6yBYjhw.png",
    "email": "louis@toebosch-architectuur.nl",
    "phone_display": "06 20 95 60 19",
    "phone_full": "+31 (0)6 20 95 60 19",
    "phone_href": "tel:+31620956019",
    "address": "Stalbergweg 302, 5913 BW Venlo",
    "city": "Venlo, Nederland",
    "btw": "BTW NL001847423B36",
    "credits": "Fotografie: Egon Notermans (Zebra Fotostudio’s), Erik Daems",
}

NAV = [
    ("About", "about.html"),
    ("Projecten", "projecten.html"),
    ("Services", "index.html#services"),
]

# Projecten staan in content/projects.json en worden beheerd via Pages CMS
# (https://app.pagescms.org). De volgorde daar is de volgorde op de site.
PROJECTS = _load_projects()


SERVICES = [
    ("Nieuwbouw & verbouw", "Gedurfde ontwerpen vanuit menselijk perspectief, met veel aandacht voor de omgeving.",
     "Nieuwbouw · Verbouw", "zU3HOItMDdrHrp9nQlfada9w41g.jpg"),
    ("Monumenten", "Herbestemming en reconstructie, waarbij monument en nieuwe toevoeging elkaar versterken.",
     "Monumenten · Herbestemming · Reconstructie", "4HdNPHeshnkG748ciAYklMARsaQ.jpg"),
    ("Inmeting & tekenwerk", "Technisch tekenwerk als communicatiemiddel tijdens ontwerp, aanbesteding en bouw.",
     "Inmeting · Tekenwerk", "AxJRQhgdpdEolEEQ1H3ohj5HU.jpg"),
    ("Vergunning & bouwbegeleiding", "Van vergunningaanvraag en welstand tot kwaliteitsborging en begeleiding tijdens de bouw.",
     "Vergunning · Welstand · Kwaliteitsborging · Bouwbegeleiding", "T73RDzY4YTBKLYXBFOZe8f6QCMQ.jpg"),
]

PROCESS = [
    ("Discover", "We understand your vision, lifestyle, and spatial requirements.", "9ZEWbgBycN2aHtECMXqUOq0uu8.png"),
    ("Concept", "We define the layout, atmosphere, and overall design direction.", "1MIUzNN1XNO3YCtFwqtUiuqpdZ4.png"),
    ("Developement", "We refine materials, lighting, furniture, and spatial details.", "cE5088JgyaKuK3KY2hltZ5Bz1yI.png"),
    ("Execution", "We execute the design with consistency and attention to detail.", "hyb4eTno1ijqnjwVrSlfbzqd8l8.png"),
]

FAQ = [
    ("How long does a project take?", "Most projects are completed within 4 to 12 weeks, depending on scope and requirements."),
    ("What services do you offer?", "We provide interior design, architecture, space planning, and renovation services."),
    ("Do you handle both residential and commercial projects?", "Yes, we work on a range of residential and commercial spaces tailored to client needs."),
    ("What is included in the design process?", "The process typically includes consultation, concept development, space planning, material selection, and final documentation."),
    ("How do we get started?", "Simply get in touch through our contact form, and we’ll schedule an initial consultation."),
]

INSPIRATION = [
    "FiEocoXrTvl97fAlXzaSurCQZs.jpg", "8yifg7DzqQnYo5NrPZQavmRzB8U.jpg", "mJ9zDgUz1qy1Q3AR1xoJHmfovq4.jpg",
    "2Kg3ybKVnnJoRQ3NC8yG4dJVY.jpg", "nokHwXkuMQjVQSUN2OdmELK6a7E.jpg", "eTWyvyuQnp3DgDrv8W17jyGb1jQ.jpg",
    "0cJAdeg73H9aPHCobuuc0dKyw.jpg", "SrwLni1jEMArWBiVL8hN8UtFt6w.jpg", "rDblieN6pN8g4d6Hyi4KCRHjhjs.jpg",
    "QmnsVDzsZu3xVSBlmiTQd4HB2Q.jpg", "iELr9hJZDUMzwtT1J1wfgf5CPo.jpg", "TITLcJT9aoSuhDqY14MBVxwIJdc.jpg",
    "qlAUvmf0f1UrfYsnU4vSiiSlbas.jpg", "ctLsozGBxwcVguIrZ4osKK9P43M.jpg",
]

EARLIER_WORK = [
    ("Villa Vals, Vals (Zwitserland)", "SeARCH – assistent ontwerper"),
    ("Synagoge LJG, Amsterdam · Handelsgebouw Tsekavshiri, Tbilisi · School Junior-College, Julianadorp", "SeARCH – assistent ontwerper"),
    ("Bed & Breakfast Ganzenstraat · Kunst-atelier Beckersweg, Venlo", "Mevissen+Partners – ontwerper"),
    ("Wettbewerb Clouth-Gelände, Köln (Duitsland)", "Verheijen-Smeets – architect"),
]

LEGAL = {
    "privacy-policy": {
        "title": "Privacy Policy",
        "updated": "12 March 2026",
        "intro": "We respect your privacy and are committed to handling your information responsibly. This website collects only the information necessary to respond to inquiries and improve the overall experience.",
        "sections": [
            ("Information We Collect", "We may collect personal information such as your name, email address, and any details you provide through contact forms. In addition, basic technical data such as browser type or usage patterns may be collected to help improve performance and usability."),
            ("How We Use Information", "The information collected is used to respond to inquiries, provide relevant communication, and improve the quality of our services. We do not sell, rent, or share your personal information with third parties for marketing purposes."),
            ("Third-Party Services", "We may use trusted third-party tools to support website functionality and performance. These services may process limited data as required to operate effectively."),
            ("Data Protection", "We take reasonable steps to protect your information and maintain its security. However, no method of data transmission or storage can be guaranteed to be completely secure."),
            ("Updates", "This policy may be updated periodically to reflect changes in practices or requirements. Any updates will be reflected on this page with a revised date."),
            ("Contact", "If you have any questions regarding this policy, please contact us at: {email}"),
        ],
    },
    "terms-conditions": {
        "title": "Terms & Conditions",
        "updated": "12 March 2026",
        "intro": "By accessing and using this website, you agree to comply with the following terms and conditions. These terms are intended to ensure a clear and fair use of the website and its content.",
        "sections": [
            ("Use of Website", "This website is provided for general informational purposes. You agree not to misuse the website, attempt to disrupt its functionality, or access it in any unauthorized way."),
            ("Intellectual Property", "All content on this website, including design, text, graphics, and visuals, is the property of the studio. It may not be copied, reproduced, or distributed without prior permission."),
            ("Services", "Any services presented on this website are subject to availability and may be modified or discontinued without prior notice."),
            ("Limitation of Liability", "We are not responsible for any direct or indirect damages resulting from the use or inability to use this website."),
            ("External Links", "This website may include links to third-party websites. We do not control or take responsibility for the content or policies of those external sites."),
            ("Updates", "These terms may be updated from time to time. Continued use of the website after changes are made constitutes acceptance of the updated terms."),
            ("Contact", "For any questions regarding these terms, please contact: {email}"),
        ],
    },
}
