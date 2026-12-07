"""Alle content van de site. Pas hier teksten/afbeeldingen aan en draai `python3 build.py`."""

IMG = "https://framerusercontent.com/images/"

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

PROJECTS = [
    {
        "slug": "pastorie-grubbenvorst",
        "title": "Pastorie Grubbenvorst",
        "type": "Herbestemming",
        "location": "Grubbenvorst",
        "cover": "jeRJgoGENXW5QUC0KcNTeHMd5M.jpg",
        "images": ["OoEWyOVXQ5zru7bOfptPu0krwZ8.jpg", "75po289deVGt62ZB3grgm7CUW7g.jpg",
                   "CYF9PJIfbjSFHrjfnZ9BkBJLq4.jpg", "n6cArJjsl25mgyErPZH5hd1CR8.jpg"],
        "opgave": "Een schoolvoorbeeld van duurzaamheid in architectuur. Oorspronkelijk gebouwd als pastorie, met hoge kamers en hoogwaardig materiaalgebruik.",
        "ontwerp": "Verbouwd tot woonhuis met een moderne toevoeging in de vorm van een luifel/wintertuin.",
        "uitwerking": "Monument en uitbreiding bijten elkaar niet maar versterken elkaars tijdsgeest juist.",
    },
    {
        "slug": "villa-familie-toebosch",
        "title": "Villa Familie Toebosch",
        "type": "Nieuwbouw",
        "location": "Venlo",
        "cover": "xRMBV7EN8FNcIlDR0QEWQT8juA.jpg",
        "images": ["LIo87tuciGp2swYeCroR2SMk.jpg", "6J0XieVdTazo3XQVoxjCMjTKsPk.jpg",
                   "vrA7ydSz91gyqrFtq2FfxD8bfJA.jpg", "Oc81SZsUAlqErqaKXkinYTnXVc.jpg"],
        "opgave": "Een levensloopbestendige, vrijstaande woning, met inpandig schildersatelier. Een nieuw gebouw, op een bekende plek. De wens van de opdrachtgever betrof een woonruimte voorzien van twee slaapkamers en een ruime badkamer. Voorts een inpandig schildersatelier en dienende ruimtes.",
        "ontwerp": "De omgeving vroeg om differentiatie in doorkijkjes en oriëntatie. Het gebouw behelst een tweetal steenachtige volumes, verbonden door een glazen tussenlid. In verbinding met de straat én de introverte tuin, die haast naar binnen lijkt te kruipen. Ruimtes zijn afwisselend open en gesloten. Ruimtelijkheid is alom aanwezig.",
        "uitwerking": "De steenachtige volumes zijn consequent gedetailleerd. Speciaal ontworpen vormstenen maken kwalitatief hoogwaardige details mogelijk. Functioneel gewenste voorzieningen zijn geïntegreerd in het gebouw zonder dat ze storend zijn in het geheel.",
    },
    {
        "slug": "autoshowroom-naar-kantoorlandschap",
        "title": "Autoshowroom naar kantoorlandschap",
        "type": "Transformatie",
        "location": "Venlo",
        "cover": "y9HG4kQfQM5e4Tlgpze0n28QTk.jpg",
        "images": ["XFbQ0QOYkzb1GkEl2MhLDfnZQ.jpg", "m4vsZ2OyZ2Sfo5MdEOoF37pD5wU.jpg",
                   "yXASFOuB39dyunpq6ih6eLoGss.jpg", "C7dtHExlz3r7c7it97rtrtI88.jpg"],
        "opgave": "Een lege autoshowroom ombouwen tot aantrekkelijke kantoorruimte, kan dat? Jazeker!",
        "ontwerp": "De doos-in-doos constructie is hierbij toegepast. Daardoor ontstaan er mogelijkheden voor een goed binnenklimaat.",
        "uitwerking": "Kantoorruimtes afwisselend op de grond alsmede afgehangen aan het dak. Alles samen in een spannend ruimtelijk spel.",
    },
    {
        "slug": "ijssalon-overloon",
        "title": "IJssalon Overloon",
        "type": "Verbouwing",
        "location": "Overloon",
        "cover": "DYLthO0tNGWdHqvvcuLrbaLZI.jpg",
        "images": ["68ZBxJgxJNVFeu5rqhMJR8Tvtk.jpg", "e5TnZs0H1bmGXb5A9Jn6XddI.jpg",
                   "ZKDQ58Cukbyyk4OWKzUi8S7BdUc.jpg", "xlRuGx2IkFcGcjmQ5pGYc5KkPKQ.jpg"],
        "opgave": "Uitbreiding van een bestaande ijssalon te Overloon.",
        "ontwerp": "Middels een glazen volume is er meer ruimte gecreëerd voor de uitgifte van handijs.",
        "uitwerking": "De harmonica-pui kan in de zomer compleet worden geopend.",
    },
    {
        "slug": "villa-venlo",
        "title": "Villa Venlo",
        "type": "Nieuwbouw",
        "location": "Venlo",
        "cover": "rQYWyaUyim1R3C8pnuVtKbZoNC0.jpg",
        "images": ["jn3gzS7HFyrDnMm0j2fQXo55jL0.jpg", "06yJL0k0KJzSTvBc8jLKh5286c.jpg",
                   "ZRlsD4d1EEJLn41dsHHmOcVER4.jpg", "1E2K2Hveuv49ng2Tmk08Ep5ZB5w.jpg"],
        "opgave": "Een messcherpe villa op de uitbreidingswijk Nieuw-Stalberg te Venlo.",
        "ontwerp": "Een helder steenachtig volume met een overdekte buitenruimte en een spannende binnenwereld.",
        "uitwerking": "Een ruime vide verbindt de begane grondvloer met de eerste verdieping.",
    },
    {
        "slug": "woonhuis-sevenum",
        "title": "Woonhuis Sevenum",
        "type": "Nieuwbouw",
        "location": "Sevenum",
        "cover": "EqXiKrde0uaaeA0VgucYVqR2bCM.jpg",
        "images": ["ipsMfeeRHdDcHhUiKZ1gvgdWM.jpg", "U3D0XC6aofQ2LpkixNvURmPawqE.jpg",
                   "V5ZbtnJ2kTUr10B5oXPLj89ucxA.jpg", "qrCBxaNJydW6OG35LvwaOx2zzng.jpg"],
        # In Framer is voor dit project nog geen tekst ingevuld.
        "opgave": "",
        "ontwerp": "",
        "uitwerking": "",
    },
    {
        "slug": "woonhuis-1651-grubbenvorst",
        "title": "Woonhuis 1651 Grubbenvorst",
        "type": "Reconstructie",
        "location": "Grubbenvorst",
        "cover": "Rq6YTl6bOeGpXlYYtZhas62o.jpg",
        "images": ["Rq6YTl6bOeGpXlYYtZhas62o.jpg", "1N9I41mA5vb6EV0kJDcKtpkz88.jpg",
                   "jgxcqq8vkBapk9UjjXFGvXhCA.jpg", "QPmtsNult22xIPsrSwOkYvf9I.jpg"],
        "opgave": "Een historisch gebouw als onderdeel van het beschermd dorpsgezicht van Grubbenvorst.",
        "ontwerp": "De gevel is blijven staan. Aan de binnenzijde een compleet nieuwe woning met een prachtige ruimtelijke verbinding van de twee bouwlagen.",
        "uitwerking": "Het gebouw kan weer honderden jaren mee.",
    },
]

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
