# Site generator. Edit CONFIG and the SPEC lists, then run:  python3 build.py
import os, json
OUT = os.path.dirname(os.path.abspath(__file__))


# ------------------------------------------------------------------ EDIT THESE
CONFIG = {
    "company": "Divine Print Pack",
    "founder": "Gunjan Gupta",
    "founded": "2 January 2026",
    "domain": "https://divineprintpack.github.io",   # change after buying the domain
    "phone": "+91 97182 65401",
    "whatsapp": "919718265401",                       # digits only with country code
    "email": "printpackdivine@gmail.com",
    "sales": "Khushi Garg",
    "address": "2nd Floor (Back Side), Office No. 4, Master Space, Plot No. 27, Killa No. 19/2, Najafgarh, New Delhi 110043",
    "city": "Najafgarh, New Delhi",
    "maps": "",                                       # Google Maps link, add later
    "gst": "07CTZPG6739C1Z7",
    "hours": "Monday to Saturday, 9:30 am to 6:30 pm",
    "moq": "10,000 pieces",
    "lead": "15 to 20 days",
    "form_endpoint": "",                              # optional Formspree URL; empty sends enquiries to WhatsApp
    # Hindi versions
    "moq_hi": "10,000 पीस",
    "lead_hi": "15 से 20 दिन",
    # kept for older helpers
    "preview": False, "sample_time": "", "quote_time": "one working day", "clients": [],
}
FINISHES = ["Foiling", "Gloss lamination", "Matte lamination", "Gloss UV", "Crystal UV", "Embossing"]
BOARDS = ["SBS", "SAB", "Kappa board"]
# -----------------------------------------------------------------------------

C = CONFIG
WA = ("https://wa.me/" + C["whatsapp"]) if C["whatsapp"] else ""
TEL = "tel:" + C["phone"].replace(" ", "")

I = {
 'arrow': '<path d="M5 12h14m-6-6 6 6-6 6"/>',
 'plus': '<path d="M12 5v14M5 12h14"/>',
 'check': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
 'drop': '<path d="M12 3c3.2 4 6 7.4 6 11a6 6 0 0 1-12 0c0-3.6 2.8-7 6-11z"/>',
 'layers': '<path d="M12 3 3 8l9 5 9-5-9-5z"/><path d="m3 13 9 5 9-5"/>',
 'box': '<path d="M3.5 7.5 12 3l8.5 4.5v9L12 21l-8.5-4.5z"/><path d="M3.5 7.5 12 12l8.5-4.5M12 12v9"/>',
 'upload': '<path d="M12 16V4m-5 5 5-5 5 5"/><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/>',
 'eye': '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
 'print': '<path d="M7 8V3h10v5"/><rect x="3" y="8" width="18" height="9" rx="2"/><path d="M7 14h10v7H7z"/>',
 'truck': '<path d="M2.5 6h11v10h-11zM13.5 9h4l3 3.5V16h-7"/><circle cx="6.5" cy="17.5" r="2"/><circle cx="17" cy="17.5" r="2"/>',
 'chat': '<path d="M4 5h16v11H9.5L4 20z"/>',
 'phone': '<path d="M5 3.5h4l2 5-2.5 1.6a11 11 0 0 0 5.4 5.4L15.5 13l5 2v4a1.5 1.5 0 0 1-1.6 1.5A16.5 16.5 0 0 1 3.5 5.1 1.5 1.5 0 0 1 5 3.5z"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6 8.5 7 8.5-7"/>',
 'pin': '<path d="M12 21s7-6.2 7-11.5a7 7 0 0 0-14 0C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'book': '<path d="M4 4.5h6a2 2 0 0 1 2 2V20a2 2 0 0 0-2-2H4zM20 4.5h-6a2 2 0 0 0-2 2V20a2 2 0 0 1 2-2h6z"/>',
 'sample': '<rect x="4" y="7" width="10" height="14" rx="1"/><path d="M8 7V4h12v14h-6"/>',
 'tag': '<path d="M3 12V4h8l9.5 9.5-8 8z"/><circle cx="7.5" cy="8" r="1.5"/>',
 'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.6-3.6 3.3-6 6.5-6s5.9 2.4 6.5 6"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.4c2 .8 3.2 2.8 3.5 5.6"/>',
 'rocket': '<path d="M12 15c-2-2-3-4.5-2-8 1-2.8 3.6-4.5 6.5-4.5.2 2.9-1.5 5.5-4.3 6.5"/><path d="M12 15c2 2 4.5 3 8 2-.3-2.5-1.7-4-3.6-4.6M9 15l-3 6 3-1 1.5 1.5 1-3"/>',
 'factory': '<path d="M3 20V10l5 3V10l5 3V10l5 3V5h3v15z"/>',
 'swatch': '<path d="M5 3h6v14a3 3 0 0 1-6 0z"/><path d="M11 7.5 15.5 5l3 5.2L11 15"/><circle cx="8" cy="17" r="1"/>',
}
def ic(n, cls="ic", w="1.8"):
    return ('<svg class="' + cls + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="' + w +
            '" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + I[n] + '</svg>')

WA_ICON = ('<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.2a9.8 9.8 0 0 0-8.4 14.9L2.3 21.8l4.8-1.3A9.8 9.8 0 1 0 12 2.2zm0 17.9a8.1 8.1 0 0 1-4.2-1.2l-.3-.2-2.8.8.8-2.8-.2-.3A8.1 8.1 0 1 1 12 20.1zm4.5-6c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.6 6.6 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.2.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.2c0-.1-.2-.2-.4-.3z"/></svg>')

MARK = ('<svg class="mark" viewBox="0 0 30 30" aria-hidden="true"><circle cx="11" cy="11" r="8" fill="#009FDF" style="mix-blend-mode:multiply"/>'
        '<circle cx="19" cy="11" r="8" fill="#E0147A" style="mix-blend-mode:multiply"/><circle cx="15" cy="18" r="8" fill="#FFD100" style="mix-blend-mode:multiply"/></svg>')
REG = '<svg class="reg t" viewBox="0 0 26 26" aria-hidden="true"><circle cx="13" cy="13" r="7.5" fill="none" stroke="currentColor"/><path d="M13 0v26M0 13h26" stroke="currentColor"/></svg>'
CBAR = '<div class="cbar" aria-hidden="true">' + '<i></i>' * 8 + '</div>'
CROPS = '<span class="cm tl"></span><span class="cm tr"></span><span class="cm bl"></span><span class="cm br"></span>'

FONTS = 'https://fonts.googleapis.com/css2?family=Sora:wght@500;600;700&family=Instrument+Sans:wght@400;500;600&display=swap'


def org_ld():
    return {"@context": "https://schema.org", "@type": "LocalBusiness", "name": C["company"], "url": C["domain"],
            "telephone": C["phone"], "email": C["email"], "image": C["domain"].rstrip("/") + "/og-image.png",
            "description": "Manufacturer of printed labels and monocartons for cosmetics and FMCG brands.",
            "address": {"@type": "PostalAddress", "streetAddress": C["address"], "addressCountry": "IN"},
            "openingHours": "Mo-Sa 09:30-18:30"}


def ld_tag(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace('</', '<\\/') + '</script>\n'


def head(title, desc, path, search="", extra_ld=None, lang="en-IN", fonts=None):
    url = C["domain"].rstrip("/") + "/" + ("" if path == "index.html" else path)
    return ('<!DOCTYPE html>\n<html lang="' + lang + '">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<title>' + title + '</title>\n'
            + (('<meta name="claude:search" content="' + search + '">\n') if search else '') +
            '<meta name="claude:viewport-fit-sides" content="cover">\n'
            '<meta name="description" content="' + desc + '">\n'
            '<link rel="canonical" href="' + url + '">\n'
            + (('<link rel="alternate" hreflang="en-IN" href="' + C["domain"].rstrip("/") + '/">\n<link rel="alternate" hreflang="hi-IN" href="' + C["domain"].rstrip("/") + '/hindi.html">\n')
               if path in ("index.html", "hindi.html") else '') +
            '<meta property="og:type" content="website">\n<meta property="og:title" content="' + title + '">\n'
            '<meta property="og:description" content="' + desc + '">\n<meta property="og:url" content="' + url + '">\n'
            '<meta property="og:image" content="' + C["domain"].rstrip("/") + '/og-image.png">\n'
            '<meta name="theme-color" content="#3D0C2C">\n'
            '<link rel="icon" href="favicon.svg" type="image/svg+xml">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link href="' + (fonts or FONTS) + '" rel="stylesheet">\n<link rel="stylesheet" href="styles.css">\n'
            + ld_tag(org_ld()) + (ld_tag(extra_ld) if extra_ld else '') + '</head>\n<body' + (' class="hi"' if lang == "hi" else '') + '>\n')

def carton(cls, cat, name, size):
    return ('<div class="carton ' + cls + '"><div class="f front"><span class="cat">' + cat + '</span><span class="pn">' + name + '</span>'
            '<span class="rule"></span><div class="panel"><div class="uv"><i class="sheen"></i></div><span>' + size + '</span></div></div>'
            '<div class="f back"></div><div class="f right"></div><div class="f left"></div><div class="f top"></div><div class="f bottom"></div></div>')


DUST = [(14, 70, 0), (24, 40, 3), (33, 78, 6), (46, 26, 1), (58, 74, 4), (66, 36, 7), (78, 66, 2), (86, 40, 5), (90, 76, 8), (8, 30, 6), (52, 58, 2), (72, 22, 4)]


def fold_carton(cat, name, size):
    def P(cls, inner=''):
        return '<div class="fpn ' + cls + '"><div class="skin"></div><div class="inn"></div>' + inner + '</div>'
    front_skin = ('<div class="skin fp"><span class="cat">' + cat + '</span><span class="pn">' + name + '</span><span class="rule"></span>'
                  '<div class="panel"><div class="uv"><i class="sheen"></i></div><span>' + size + '</span></div></div>')
    return ('<div class="fold"><div class="fpn f0">' + front_skin + '<div class="inn"></div>' +
            P('f1', P('f2', P('f3'))) + P('f4') + P('f5') + '</div></div>')


def stage(sid, three=True, cls="", mode="", fold=False):
    main = fold_carton("Skincare", "Night<br>serum", "30 ml") if fold else carton("a", "Skincare", "Night<br>serum", "30 ml")
    cart = (carton("b", "Haircare", "Hair oil", "100 ml") + carton("c", "Lip care", "Lip balm", "4.5 g") if three else '') + main
    cls = cls + (' intro' if fold else '')
    dust = ''.join('<i class="dust" style="left:' + str(l) + '%;top:' + str(t) + '%;animation-delay:-' + str(d) + 's"></i>' for l, t, d in DUST)
    label = ('Three printed cartons on a turntable. Drag to turn them.' if three else 'A printed carton on a turntable.')
    return ('<div class="stage' + cls + '" id="' + sid + '" data-finish="matte"' + (' data-mode="' + mode + '"' if mode else '') +
            ' role="img" aria-label="' + label + '">' + (dust if not mode else '') +
            '<div class="scene"><div class="disc"></div><div class="bob">' + cart + '</div></div></div>')


def chips(for_id, hi=False):
    opts = [("matte", "मैट" if hi else "Matte"), ("soft", "सॉफ़्ट टच" if hi else "Soft touch"), ("emboss", "एम्बॉस" if hi else "Emboss"),
            ("deboss", "डीबॉस" if hi else "Deboss"), ("uv", "स्पॉट UV" if hi else "Spot UV")]
    return ('<div class="chips" role="radiogroup" aria-label="Preview a finish" data-for="' + for_id + '">' +
            ''.join('<button class="chip" role="radio" aria-checked="' + ('true' if k == "matte" else 'false') + '" data-f="' + k + '">' + n + '</button>' for k, n in opts) + '</div>')


def label_svg():
    ticks = ''.join('<rect x="296" y="40" width="8" height="12" rx="1" fill="#E0147A" transform="rotate(' + str(i * 30) + ' 300 136)"/>' for i in range(12))
    rings = ''.join('<circle cx="300" cy="136" r="' + str(r) + '" fill="none" stroke="#E2D6DD" stroke-width="1"/>' for r in (82, 70, 58, 46))
    labels = ''.join('<g transform="translate(' + str(x) + ' 0)"><rect y="229" width="52" height="16" rx="2" fill="#E0147A"/><rect x="6" y="239" width="22" height="3" fill="#FFD100"/><rect x="6" y="233" width="30" height="2" fill="#fff"/></g>' for x in (44, 108, 172))
    return ('<svg viewBox="0 0 420 300" preserveAspectRatio="xMidYMid meet" role="img" aria-label="A roll of printed labels feeding out beside a labelled bottle">'
            '<rect x="24" y="226" width="280" height="22" fill="#F7F3F5"/>' + labels +
            '<g class="roll"><circle cx="300" cy="136" r="96" fill="#F7F3F5"/>' + rings + ticks +
            '<circle cx="300" cy="136" r="30" fill="#2A0820"/><circle cx="300" cy="136" r="18" fill="#4A1037"/></g>'
            '<rect x="96" y="34" width="30" height="26" rx="4" fill="#1B1220"/>'
            '<path d="M100 60h22l8 24H92z" fill="#9AD8F2"/>'
            '<rect x="70" y="84" width="82" height="134" rx="16" fill="#9AD8F2"/>'
            '<rect x="70" y="112" width="82" height="70" fill="#E0147A"/>'
            '<rect x="70" y="170" width="82" height="7" fill="#FFD100"/>'
            '<rect x="82" y="124" width="40" height="5" rx="1" fill="#fff"/><rect x="82" y="134" width="56" height="10" rx="1" fill="#fff"/><rect x="82" y="150" width="30" height="4" rx="1" fill="#fff" opacity=".7"/>'
            '<rect x="138" y="92" width="6" height="110" rx="3" fill="#fff" opacity=".45"/></svg>')


def dieline_svg():
    ox, oy = 98, 0
    def P(pts):
        return ' '.join(str(x + ox) + ',' + str(y + oy) for x, y in pts)
    def R(x, y, w, h, c):
        return '<rect class="cut ' + c + '" pathLength="1" x="' + str(x + ox) + '" y="' + str(y + oy) + '" width="' + str(w) + '" height="' + str(h) + '"/>'
    def G(pts, c):
        return '<polygon class="cut ' + c + '" pathLength="1" points="' + P(pts) + '"/>'
    def T(d, c):
        return '<path class="cut ' + c + '" pathLength="1" transform="translate(' + str(ox) + ' ' + str(oy) + ')" d="' + d + '"/>'
    def L(x1, y1, x2, y2):
        return '<line class="fold" x1="' + str(x1 + ox) + '" y1="' + str(y1 + oy) + '" x2="' + str(x2 + ox) + '" y2="' + str(y2 + oy) + '"/>'
    s = ''
    s += G([(34, 96), (20, 104), (20, 196), (34, 204)], 'x')
    s += R(34, 90, 70, 120, 'm') + R(104, 90, 35, 120, 's') + R(139, 90, 70, 120, 'm') + R(209, 90, 35, 120, 's')
    s += R(139, 55, 70, 35, 'x') + T('M139 55Q141 40 155 40H193Q207 40 209 55Z', 'x')
    s += R(34, 210, 70, 35, 'x') + T('M34 245Q36 260 50 260H88Q102 260 104 245Z', 'x')
    for a, b in ((104, 139), (209, 244)):
        s += G([(a, 90), (a + 5, 68), (b - 5, 68), (b, 90)], 'x') + G([(a, 210), (a + 5, 232), (b - 5, 232), (b, 210)], 'x')
    for x in (34, 104, 139, 209):
        s += L(x, 90, x, 210)
    s += L(104, 90, 244, 90) + L(34, 210, 139, 210) + L(209, 210, 244, 210) + L(139, 55, 209, 55) + L(34, 245, 104, 245)
    return ('<svg class="dl" viewBox="0 0 440 290" preserveAspectRatio="xMidYMid meet" role="img" aria-label="A carton die-line drawing itself, then filling with colour">' + s + '</svg>'
            '<div class="legend" aria-hidden="true"><span><i></i>Cut</span><span><i class="d"></i>Fold</span></div>')


def press_svg():
    cols = [("#009FDF", "C", "#fff"), ("#E0147A", "M", "#fff"), ("#FFD100", "Y", "#1B1220"), ("#1B1220", "K", "#fff")]
    units = ''
    for i, (c, l, tc) in enumerate(cols):
        x = 150 + i * 130
        units += ('<rect x="' + str(x) + '" y="128" width="118" height="162" rx="12" fill="#F4EEF2" stroke="#E2D6DD"/>'
                  '<rect x="' + str(x + 14) + '" y="98" width="90" height="34" rx="6" fill="' + c + '"/>'
                  '<text x="' + str(x + 59) + '" y="121" text-anchor="middle" font-size="16" font-weight="600" fill="' + tc + '" font-family="Instrument Sans,system-ui,sans-serif">' + l + '</text>'
                  '<circle cx="' + str(x + 59) + '" cy="170" r="22" fill="#fff" stroke="#D8CBD3"/><circle cx="' + str(x + 59) + '" cy="170" r="8" fill="' + c + '"/>'
                  '<circle cx="' + str(x + 59) + '" cy="236" r="26" fill="#fff" stroke="#D8CBD3"/><circle cx="' + str(x + 59) + '" cy="236" r="9" fill="#CFC3CB"/>')
    feed = ''.join('<rect x="34" y="' + str(260 - k * 9) + '" width="96" height="6" rx="1" fill="' + ('#fff' if k % 2 else '#F4EEF2') + '" stroke="#E2D6DD"/>' for k in range(5))
    pile = ''.join('<rect x="680" y="' + str(260 - k * 9) + '" width="96" height="6" rx="1" fill="' + ['#E0147A', '#009FDF', '#FFD100', '#3D0C2C', '#E0147A'][k] + '"/>' for k in range(5))
    return ('<svg viewBox="0 0 810 330" preserveAspectRatio="xMidYMid meet" role="img" aria-label="A four colour offset press: sheets feed in on the left, pass the cyan, magenta, yellow and black units, and stack printed on the right">'
            '<rect x="20" y="290" width="770" height="4" rx="2" fill="#E8E1E6"/>' + feed + units + pile +
            '<g class="travel"><rect x="112" y="200" width="52" height="7" rx="1" fill="#fff" stroke="#E0147A" stroke-width="2"/></g>'
            '<rect x="146" y="206" width="534" height="2" fill="#E2D6DD"/></svg>')


def faq(items):
    return '<div class="faq">' + ''.join('<details class="qa"><summary><span>' + q + '</span>' + ic('plus') + '</summary><p>' + a + '</p></details>' for q, a in items) + '</div>'


def spec(rows):
    return '<dl class="spec">' + ''.join('<div class="row reveal" data-d="' + str(i * 60) + '"><dt>' + k + '</dt><dd>' + v + '</dd></div>' for i, (k, v) in enumerate(rows)) + '</dl>'


def cta(title=None, sub=None):
    title = title or ('Send your artwork. Get your quote in ' + C["quote_time"] + '.')
    sub = sub or 'Tell us the product, size, quantity and finish. We reply with pricing, a timeline and a sample plan.'
    call = ('<a class="btn ghost" href="' + WA + '">' + WA_ICON + 'WhatsApp us</a>') if WA else ('<a class="btn ghost" href="' + TEL + '">' + ic('phone') + 'Call ' + C["phone"] + '</a>')
    return ('<section class="band cta">' + CBAR + '<div class="wrap ctain"><div><h2 class="t2 reveal">' + title + '</h2>'
            '<p class="lead reveal" style="margin-top:16px">' + sub + '</p></div>'
            '<div class="btns reveal"><a class="btn white" href="contact.html#quote">Request a quote ' + ic('arrow') + '</a>' + call + '</div></div></section>\n')


FAQ_ALL = [
 ("What is your minimum order?", "Our minimum is " + C["moq"] + ". For a first launch we can suggest the most economical size and quantity."),
 ("What files should I send?", "A print ready PDF with fonts outlined and 3 mm bleed works best. For cartons, include the dieline. If you do not have one, tell us the product size and we will help."),
 ("How long do samples take?", "A physical sample takes " + C["sample_time"] + " after you approve the digital proof."),
 ("How long does production take?", "Typical lead time is " + C["lead"] + ". Tell us your launch date and we will plan around it."),
 ("Can you match our brand colours?", "Yes. Send your Pantone references or an approved printed sample and we match the run to it."),
 ("Which finishes can I choose?", "Soft touch lamination, embossing and debossing, and spot UV. You can combine them on one carton."),
 ("Do you deliver across India?", "We dispatch to your warehouse or filling line. Share the delivery address with your request and we include freight in the quote."),
 ("How fast will I get a quote?", "Within " + C["quote_time"] + " of receiving your artwork and quantities."),
]


THREE_PAGES = {"index.html", "rigid-boxes.html", "finishes.html", "design.html", "hindi.html"}
THREE_JS = "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"


def write(name, s):
    if name in THREE_PAGES:
        s = s.replace('<script src="site.js"></script>', '<script src="site.js"></script>\n<script src="' + THREE_JS + '" defer></script>\n<script src="three-scenes.js" defer></script>')
    with open(os.path.join(OUT, name), 'w') as fh:
        fh.write(s)



# ===================================================================== BRAND AND SHARED PARTS
def _logo(name, cls):
    svg = open(os.path.join(OUT, "brand", name)).read().strip()
    return svg.replace('<svg xmlns="http://www.w3.org/2000/svg" ', '<svg class="' + cls + '" role="img" aria-label="' + C["company"] + '" ', 1)


LOGO = _logo("divine-print-pack-logo.svg", "logoimg")
LOGO_W = _logo("divine-print-pack-logo-white.svg", "logoimg")
_fd = [0]


def foil_d():
    # unique gradient id per copy, so a hidden copy never breaks a visible one
    _fd[0] += 1
    g = "fd" + str(_fd[0])
    return ('<svg class="foild" viewBox="14 6 94 108" aria-hidden="true"><defs><linearGradient id="' + g + '" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#F3D48A"/><stop offset=".5" stop-color="#FFF1C9"/><stop offset="1" stop-color="#B8893A"/></linearGradient></defs>'
            '<path d="M22 14H54A46 46 0 0 1 54 106H22ZM40 32V88H54A28 28 0 0 0 54 32Z" fill-rule="evenodd" fill="url(#' + g + ')"/>'
            '<path d="M54 14A46 46 0 0 1 100 60L76 60A22 22 0 0 0 54 38Z" fill="url(#' + g + ')" opacity=".75"/></svg>')


WA_URL = "https://wa.me/" + C["whatsapp"]
WA_MSG = WA_URL + "?text=" + "Hello%20Divine%20Print%20Pack%2C%20I%20would%20like%20a%20quote%20for%20boxes."
TEL = "tel:" + C["phone"].replace(" ", "")
NAV = [("monocartons.html", "Monocartons"), ("rigid-boxes.html", "Rigid boxes"), ("finishes.html", "Finishes"),
       ("work.html", "Our work"), ("design.html", "Design your box")]
NAV_HI = ["मोनोकार्टन", "रिजिड बॉक्स", "फ़िनिश", "हमारा काम", "अपना बॉक्स डिज़ाइन करें"]
T = {
 "en": {"home": "Home", "quote": "Get a quote", "wa": "WhatsApp us", "switch": ("hindi.html", "हिन्दी", "hi"), "skip": "Skip to content",
        "tag": "Custom monocartons and kappa rigid boxes with premium finishes. Made to order in New Delhi, delivered across India.",
        "products": "Products", "company": "Company", "contact": "Contact", "guide": "Packaging buying guide", "industries": "Industries",
        "privacy": "Privacy policy", "terms": "Terms", "wa_chat": "Chat on WhatsApp", "gst": "GSTIN"},
 "hi": {"home": "होम", "quote": "कोटेशन पाएँ", "wa": "WhatsApp करें", "switch": ("index.html", "English", "en"), "skip": "सीधे कंटेंट पर जाएँ",
        "tag": "प्रीमियम फ़िनिश वाले कस्टम मोनोकार्टन और कप्पा रिजिड बॉक्स। नई दिल्ली में ऑर्डर पर बने, पूरे भारत में डिलीवरी।",
        "products": "प्रोडक्ट", "company": "कंपनी", "contact": "संपर्क", "guide": "पैकेजिंग गाइड (अंग्रेज़ी)", "industries": "इंडस्ट्रीज़",
        "privacy": "प्राइवेसी पॉलिसी", "terms": "शर्तें", "wa_chat": "WhatsApp पर बात करें", "gst": "GSTIN"},
}


def org_ld():
    return {"@context": "https://schema.org", "@type": "LocalBusiness", "name": C["company"], "url": C["domain"],
            "telephone": C["phone"], "email": C["email"], "founder": C["founder"], "foundingDate": "2026-01-02",
            "description": "Manufacturer of custom monocartons and kappa rigid boxes with foiling, lamination, gloss UV, crystal UV and embossing.",
            "address": {"@type": "PostalAddress", "streetAddress": "2nd Floor (Back Side), Office No. 4, Master Space, Plot No. 27, Killa No. 19/2",
                        "addressLocality": "Najafgarh, New Delhi", "postalCode": "110043", "addressCountry": "IN"},
            "areaServed": ["Delhi NCR", "India"], "openingHours": "Mo-Sa 09:30-18:30"}


def nav(cur, lang="en"):
    t = T[lang]
    names = NAV_HI if lang == "hi" else [n for _, n in NAV]
    items = [(h, names[i]) for i, (h, _) in enumerate(NAV)]
    def a(h, n, extra=""):
        return '<a href="' + h + '"' + (' aria-current="page"' if h == cur else '') + extra + '>' + n + '</a>'
    sw_h, sw_n, sw_l = t["switch"]
    links = ''.join(a(h, n) for h, n in items) + '<a href="' + sw_h + '" hreflang="' + sw_l + '" lang="' + sw_l + '" class="lang">' + sw_n + '</a>'
    home = "index.html" if lang == "en" else "hindi.html"
    menu = ''.join(a(h, n, ' style="--i:' + str(i) + '"') for i, (h, n) in enumerate([(home, t["home"])] + items))
    menu += '<a href="' + sw_h + '" hreflang="' + sw_l + '" lang="' + sw_l + '" style="--i:' + str(len(items) + 1) + '">' + sw_n + '</a>'
    return ('<div class="prog" aria-hidden="true"></div>\n<a class="skip" href="#main">' + t["skip"] + '</a>\n'
            '<header class="nav"><div class="navin"><a class="logo" href="' + home + '">' + LOGO + '</a>'
            '<nav class="links" aria-label="Primary">' + links + '</nav>'
            '<div class="navcta"><a class="btn pri" href="contact.html#quote">' + t["quote"] + '</a></div>'
            '<button class="tog" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span></span><span></span></button></div></header>\n'
            '<nav class="menu" id="menu" aria-label="Mobile" inert>' + menu +
            '<div class="btns"><a class="btn pri" href="contact.html#quote">' + t["quote"] + '</a><a class="btn ghost" href="' + WA_MSG + '">' + t["wa"] + '</a></div></nav>\n')


def footer(lang="en"):
    t = T[lang]
    names = NAV_HI if lang == "hi" else [n for _, n in NAV]
    prod = ''.join('<li><a href="' + h + '">' + names[i] + '</a></li>' for i, (h, _) in enumerate(NAV[:4]))
    comp = ('<li><a href="industries.html">' + t["industries"] + '</a></li><li><a href="guide.html">' + t["guide"] + '</a></li>'
            '<li><a href="contact.html">' + t["contact"] + '</a></li>')
    maps = ('<li><a href="' + C["maps"] + '">Open in Google Maps</a></li>') if C["maps"] else ''
    return ('<footer class="foot"><div class="fgrid">'
            '<div><a class="logo" href="' + ("index.html" if lang == "en" else "hindi.html") + '">' + LOGO_W + '</a>'
            '<p class="small" style="color:#B9A8B2;margin-top:16px;max-width:30em">' + t["tag"] + '</p></div>'
            '<div><h3>' + t["products"] + '</h3><ul>' + prod + '</ul></div>'
            '<div><h3>' + t["company"] + '</h3><ul>' + comp + '</ul></div>'
            '<div><h3>' + t["contact"] + '</h3><ul><li><a href="' + TEL + '">' + C["phone"] + '</a></li><li><a href="' + WA_MSG + '">WhatsApp</a></li>'
            '<li><a href="mailto:' + C["email"] + '">' + C["email"] + '</a></li><li>' + C["address"] + '</li>' + maps + '<li>' + C["hours"] + '</li></ul></div></div>'
            '<div class="fbot"><span>&copy; <span class="yr">2026</span> ' + C["company"] + '</span><span>' + t["gst"] + ' ' + C["gst"] + '</span>'
            '<a href="privacy.html">' + t["privacy"] + '</a><a href="terms.html">' + t["terms"] + '</a></div></footer>\n'
            '<a class="wa" href="' + WA_MSG + '" aria-label="' + t["wa_chat"] + '">' + WA_ICON + '<span>' + t["wa_chat"] + '</span></a>\n'
            '<script src="site.js"></script>\n</body>\n</html>\n')


def head(title, desc, path, search="", extra_ld=None, lang="en-IN", fonts=None):
    url = C["domain"].rstrip("/") + "/" + ("" if path == "index.html" else path)
    alt = ''
    if path in ("index.html", "hindi.html"):
        alt = ('<link rel="alternate" hreflang="en-IN" href="' + C["domain"].rstrip("/") + '/">\n'
               '<link rel="alternate" hreflang="hi-IN" href="' + C["domain"].rstrip("/") + '/hindi.html">\n')
    return ('<!DOCTYPE html>\n<html lang="' + lang + '">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<title>' + title + '</title>\n'
            + (('<meta name="claude:search" content="' + search + '">\n') if search else '') +
            '<meta name="claude:viewport-fit-sides" content="cover">\n'
            '<meta name="description" content="' + desc + '">\n<link rel="canonical" href="' + url + '">\n' + alt +
            '<meta property="og:type" content="website">\n<meta property="og:title" content="' + title + '">\n'
            '<meta property="og:description" content="' + desc + '">\n<meta property="og:url" content="' + url + '">\n'
            '<meta property="og:image" content="' + C["domain"].rstrip("/") + '/brand/divine-app-icon.svg">\n'
            '<meta name="theme-color" content="#3D0C2C">\n'
            '<link rel="icon" href="favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link href="' + (fonts or FONTS) + '" rel="stylesheet">\n<link rel="stylesheet" href="styles.css">\n'
            + ld_tag(org_ld()) + (ld_tag(extra_ld) if extra_ld else '') + '</head>\n<body' + (' class="hi"' if lang == "hi" else '') + '>\n')


def chips(for_id, hi=False):
    opts = [("foil", "फ़ॉइलिंग" if hi else "Foiling"), ("gloss", "ग्लॉस लैमिनेशन" if hi else "Gloss lamination"),
            ("matte", "मैट लैमिनेशन" if hi else "Matte lamination"), ("guv", "ग्लॉस UV" if hi else "Gloss UV"),
            ("cuv", "क्रिस्टल UV" if hi else "Crystal UV"), ("emboss", "एम्बॉसिंग" if hi else "Embossing")]
    return ('<div class="chips" role="radiogroup" aria-label="Preview a finish" data-for="' + for_id + '">' +
            ''.join('<button class="chip" role="radio" aria-checked="' + ('true' if k == "foil" else 'false') + '" data-f="' + k + '">' + n + '</button>' for k, n in opts) + '</div>')


FOPTS = {
 "en": {"lam": "Lamination", "lamd": "Covers the whole box", "matte": "Matte", "gloss": "Gloss",
        "items": [("foil", "Foiling", "Metallic gold pressed onto the logo, name and line"),
                  ("guv", "Gloss UV", "Clear gloss on a pattern, shining against the lamination"),
                  ("cuv", "Crystal UV", "Raised, sparkling texture on the panel"),
                  ("emb", "Embossing", "Logo, name and panel frame raised so you can feel them")],
        "full": "Full view", "hint": "Pick finishes to combine them. The view moves close to where each one goes. Drag to turn the box."},
 "hi": {"lam": "लैमिनेशन", "lamd": "पूरे बॉक्स पर", "matte": "मैट", "gloss": "ग्लॉस",
        "items": [("foil", "फ़ॉइलिंग", "लोगो, नाम और लाइन पर मेटैलिक गोल्ड"),
                  ("guv", "ग्लॉस UV", "पैटर्न पर साफ़ चमकदार कोटिंग"),
                  ("cuv", "क्रिस्टल UV", "पैनल पर उभरा, चमकता टेक्सचर"),
                  ("emb", "एम्बॉसिंग", "लोगो, नाम और पैनल का फ़्रेम उभरा हुआ")],
        "full": "पूरा बॉक्स देखें", "hint": "फ़िनिश चुनकर मिलाएँ। हर फ़िनिश की जगह पास से दिखेगी। बॉक्स घुमाने के लिए ड्रैग करें।"}}


def fctl(for_id, hi=False):
    t = FOPTS["hi" if hi else "en"]
    lam = ''.join('<label><input type="radio" name="lam-' + for_id + '" value="' + v + '"' + (' checked' if v == "matte" else '') + '><span>' + t[v] + '</span></label>' for v in ("matte", "gloss"))
    items = ''.join('<label class="fo"><input type="checkbox" data-k="' + k + '"' + (' checked' if k == "foil" else '') + '><span class="fot"><b>' + n + '</b><small>' + d + '</small></span></label>' for k, n, d in t["items"])
    return ('<div class="fctl" data-for="' + for_id + '"><div class="fgrp"><span class="flab">' + t["lam"] + ' <small>' + t["lamd"] + '</small></span>'
            '<div class="seg" role="radiogroup" aria-label="' + t["lam"] + '">' + lam + '</div></div>'
            '<div class="fopts">' + items + '</div><p class="small">' + t["hint"] + '</p></div>')


def studio(sid, hi=False):
    t = FOPTS["hi" if hi else "en"]
    return ('<div class="studio reveal"><div class="sheet sst">' + CROPS + REG +
            '<div class="stage one" id="' + sid + '" data-finish="foil" data-lam="matte" data-foil="1" data-guv="0" data-cuv="0" data-emb="0" role="img" aria-label="A plum carton showing the selected finishes. Drag to turn it.">'
            '<div class="scene"><div class="disc"></div><div class="bob">' + carton("a", "Skincare", "Night<br>serum", "30 ml") + '</div></div></div>'
            '<button class="btn ghost full" type="button" data-full hidden>' + t["full"] + '</button>' + CBAR + '</div>' + fctl(sid, hi) + '</div>')


_stage_old = stage


def stage(sid, three=True, cls="", mode="", fold=False):
    return _stage_old(sid, three, cls, mode, fold).replace('data-finish="matte"', 'data-finish="foil"', 1)


def cub(cls, w, h, d, top="", no_top=False, extra=""):
    faces = '<i class="c1"></i><i class="c2"></i><i class="c3"></i><i class="c4"></i>' + ('' if no_top else '<i class="c5">' + top + '</i>') + '<i class="c6"></i>'
    return '<div class="cub ' + cls + '" style="--w:' + str(w) + 'px;--h:' + str(h) + 'px;--d:' + str(d) + 'px' + extra + '">' + faces + '</div>'


def mini_carton(cls, name):
    return ('<div class="carton mini ' + cls + '"><div class="f front"><span class="pn">' + name + '</span><span class="rule"></span></div>'
            '<div class="f back"></div><div class="f right"></div><div class="f left"></div><div class="f top"></div><div class="f bottom"></div></div>')


def box_scene():
    base = cub("bw", 230, 120, 230, no_top=True) + '<div class="bin"></div><div class="bglow"></div>'
    risers = mini_carton("r1", "Root Serum") + mini_carton("r2", "Reginald Men") + mini_carton("r3", "Black Serum")
    lid = '<div class="lidg">' + cub("lw", 238, 44, 238, top=foil_d()) + '</div>'
    return ('<div class="bstage" role="img" aria-label="A plum kappa rigid box with a gold foil D on the lid. As you scroll the lid lifts, gold light spills out and cartons rise from inside.">'
            '<div class="beam"></div><div class="bscene"><div class="bfloor"></div><div class="bbase">' + base + risers + '</div>' + lid + '</div></div>')


def explode_scene():
    layers = [
        ('<div class="xplane">' + foil_d() + '</div>', -76),
        (cub("lw", 238, 44, 238), -52),
        (cub("gb", 228, 40, 228), -52),
        (cub("ins", 220, 30, 220, top='<span class="hole"></span>'), -20),
        (cub("gb", 222, 112, 222), 30),
        (cub("bw", 230, 120, 230, no_top=True) + '<div class="bin"></div>', 30),
    ]
    h = ''.join('<div class="xl" style="--i:' + str(i) + ';--y0:' + str(y) + 'px">' + el + '</div>' for i, (el, y) in enumerate(layers))
    return ('<div class="xstage" role="img" aria-label="A rigid box separated into its layers: foil, lid wrap, lid board, insert, base board and base wrap.">'
            '<div class="xscene">' + h + '</div></div>')


def iso_box_svg():
    return ('<svg viewBox="0 0 240 200" aria-hidden="true"><ellipse cx="120" cy="176" rx="86" ry="12" fill="#000" opacity=".18"/>'
            '<path d="M40 80 120 122 200 80 200 150 120 190 40 150Z" fill="#3D0C2C"/><path d="M120 122 200 80 200 150 120 190Z" fill="#2A0820"/>'
            '<path d="M34 64 120 106 206 64 120 22Z" fill="#5A1744"/><path d="M34 64 120 106 120 122 34 80Z" fill="#4A1037"/><path d="M120 106 206 64 206 80 120 122Z" fill="#3D0C2C"/>'
            '<path d="M104 50 120 42 146 55 130 63Z" fill="#E2C27F"/><path d="M130 63 146 55 146 60 130 68Z" fill="#B8893A"/></svg>')


def swatch_svg():
    return ('<svg viewBox="0 0 240 200" aria-hidden="true"><defs><linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E2C27F"/><stop offset=".5" stop-color="#FFF1C9"/><stop offset="1" stop-color="#B8893A"/></linearGradient>'
            '<pattern id="cr" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="2.2" fill="#fff" opacity=".7"/></pattern></defs>'
            '<rect x="34" y="40" width="80" height="120" rx="4" fill="#5A1744"/><rect x="48" y="60" width="52" height="10" fill="url(#sg)"/><rect x="48" y="78" width="36" height="6" fill="url(#sg)"/>'
            '<rect x="126" y="40" width="80" height="120" rx="4" fill="#0E6B68"/><rect x="138" y="96" width="56" height="52" fill="url(#cr)"/>'
            '<rect x="138" y="56" width="56" height="28" fill="#fff" opacity=".25"/></svg>')


# ===================================================================== PHOTOS (client confirmed these may be shown)
PHOTOS = {
 "floral-insert": ("Floral gift box with gold insert", "rigid"), "diwali-lid2": ("Diwali gift box", "rigid"),
 "diwali-open": ("Diwali gift box with two trays", "rigid"), "diwali-tray": ("Diwali gift box, inside", "rigid"),
 "glamveda-open": ("Glamveda rigid box", "rigid"), "glamveda-lid": ("Glamveda rigid box lid", "rigid"),
 "paragon": ("Paragon Beauty Garden facial kit", "rigid"), "zaika": ("Zaika gift box", "rigid"),
 "terraces-open": ("The Terraces kraft box", "rigid"), "terraces-closed": ("The Terraces kraft box, closed", "rigid"),
 "reginald": ("Reginald Men carton", "mono"), "aloe-range2": ("Aloe & Me skincare cartons", "mono")}
ORDER = ["floral-insert", "diwali-lid2", "glamveda-open", "aloe-range2", "terraces-open", "paragon", "reginald", "zaika", "diwali-open", "glamveda-lid", "terraces-closed", "diwali-tray"]


def gallery(keys, cls=""):
    items = ''.join('<li class="reveal" data-d="' + str((i % 3) * 80) + '"><button class="gi" type="button" data-src="photos/' + k + '.jpg" data-cap="' + PHOTOS[k][0] + '">'
                    '<img src="photos/' + k + '.jpg" alt="' + PHOTOS[k][0] + '" loading="lazy" decoding="async"><span>' + PHOTOS[k][0] + '</span></button></li>' for i, k in enumerate(keys))
    return ('<ul class="gal ' + cls + '">' + items + '</ul>'
            '<dialog class="lb" aria-label="Photo"><figure><img alt=""><figcaption></figcaption></figure>'
            '<button class="lbx" type="button" aria-label="Close">' + ic('plus') + '</button>'
            '<button class="lbp" type="button" aria-label="Previous photo">' + ic('arrow') + '</button>'
            '<button class="lbn" type="button" aria-label="Next photo">' + ic('arrow') + '</button></dialog>')


# ===================================================================== CONTENT
FAQ_ALL = [
 ("What is your minimum order quantity?", "Our minimum is " + C["moq"] + " per design, for both monocartons and kappa rigid boxes."),
 ("How long does an order take?", "Production and delivery take " + C["lead"] + " after you approve the artwork."),
 ("Which materials do you print on?", "SBS and SAB board for monocartons, and kappa board for rigid boxes."),
 ("Which finishes do you offer?", "Foiling, gloss and matte lamination, gloss UV, crystal UV and embossing. You can combine them on one box."),
 ("Which industries do you work with?", "All industries: cosmetics, skincare, pharma, food, FMCG, electronics, gifting and retail."),
 ("What do you need for a quote?", "The box style (monocarton or kappa rigid box), dimensions, material, quantity and the finishes you want."),
 ("Where do you deliver?", "Across New Delhi and Delhi NCR, and to customers anywhere in India."),
 ("Can I see my box before production?", "Yes. We share the artwork proof for your approval before anything is printed. Ask us about samples for your order."),
]
INDUSTRIES = [("drop", "Cosmetics and skincare"), ("swatch", "Pharma"), ("box", "Food and FMCG"), ("layers", "Electronics"), ("tag", "Gifting"), ("print", "Retail")]


def cta(title=None, sub=None):
    title = title or "Tell us your box. Get a quote on WhatsApp."
    sub = sub or "Share the style, size, material, quantity and finishes. Minimum order " + C["moq"] + ", delivered in " + C["lead"] + "."
    return ('<section class="band cta">' + CBAR + '<div class="wrap ctain"><div><h2 class="t2 reveal">' + title + '</h2>'
            '<p class="lead reveal" style="margin-top:16px">' + sub + '</p></div>'
            '<div class="btns reveal"><a class="btn white" href="contact.html#quote">Get a quote ' + ic('arrow') + '</a>'
            '<a class="btn ghost" href="' + WA_MSG + '">' + WA_ICON + 'WhatsApp us</a></div></div></section>\n')


def arches():
    cards = [("Monocartons", "Custom folding cartons printed in multi-colour offset on SBS or SAB board.", "monocartons.html", '<div class="pvis">' + dieline_svg() + '</div>'),
             ("Kappa rigid boxes", "Two-piece rigid boxes on kappa board, wrapped and finished for gifting and premium launches.", "rigid-boxes.html", '<div class="pvis iso">' + iso_box_svg() + '</div>'),
             ("Premium finishes", "Foiling, gloss and matte lamination, gloss UV, crystal UV and embossing.", "finishes.html", '<div class="pvis iso">' + swatch_svg() + '</div>')]
    return ''.join('<a class="arch reveal" data-d="' + str(i * 100) + '" href="' + h + '">' + v + '<div class="pbody"><h3 class="t3">' + t + '</h3><p class="body">' + d + '</p>'
                   '<span class="tlink">Explore ' + ic('arrow') + '</span></div></a>' for i, (t, d, h, v) in enumerate(cards))


ROUTE = [("tag", "Share your box", "Style, dimensions, material, quantity and finishes, on WhatsApp or the quote form."),
         ("chat", "Get your quote", "We reply with pricing and answer your questions directly."),
         ("eye", "Approve the artwork", "You check and approve the proof before anything goes to print."),
         ("truck", "Delivered in " + C["lead"], "Made to order and delivered across Delhi NCR and India.")]


def route_html(items=ROUTE):
    return '<ol class="route">' + ''.join('<li class="stop reveal" data-d="' + str(i * 100) + '"><span class="node">' + ic(n) + '</span><div><h3 class="t3">' + t + '</h3><p class="body">' + d + '</p></div></li>' for i, (n, t, d) in enumerate(items)) + '</ol>'


def fcards():
    items = [('<div class="demo"><div class="foilsw"><i class="sheen"></i></div></div>', "Foiling", "Gold, silver or coloured foil pressed into your logo and lettering."),
             ('<div class="demo"><div class="sw m">Matte</div><div class="sw g">Gloss</div></div>', "Gloss and matte lamination", "A thin film over the print. Gloss makes colours pop; matte reads calm and premium."),
             ('<div class="demo" tabindex="0" aria-label="Gloss UV. Hover to see the shine"><div class="uvd"><div class="patch"><i class="sheen"></i></div></div></div>', "Gloss UV", "A clear gloss coat on chosen areas, shining against the surface around it."),
             ('<div class="demo"><div class="crys"></div></div>', "Crystal UV", "A raised, textured coat that sparkles like crystal under light."),
             ('<div class="demo"><div class="big e">Aa</div></div>', "Embossing", "Your logo or pattern raised from the board, so it can be felt as well as seen.")]
    return '<div class="grid3 fgrid5">' + ''.join('<div class="fcard reveal" data-d="' + str(i * 80) + '">' + v + '<div class="fbody"><h3 class="t3">' + t + '</h3><p class="body">' + d + '</p></div></div>' for i, (v, t, d) in enumerate(items)) + '</div>'


# ===================================================================== HOME
steps = [("Lift the lid", "Scroll to open the box."),
         ("Monocartons", "Custom cartons in multi-colour offset, on SBS or SAB board."),
         ("Kappa rigid boxes", "Two-piece rigid boxes for gifting and premium launches."),
         ("Finished to be remembered", "Foiling, lamination, gloss UV, crystal UV and embossing.")]
steps_h = ''.join('<div class="bstep' + (' on' if i == 0 else '') + '"><h2 class="t3">' + t + '</h2><p class="body">' + d + '</p></div>' for i, (t, d) in enumerate(steps))
XL = [("Foil stamping", "Your logo pressed in gold foil onto the lid."),
      ("Lid wrap", "Printed paper, laminated, wrapped tight around the lid."),
      ("Lid board", "Kappa board that keeps the lid rigid and square."),
      ("Insert", "Cut to hold your product in place."),
      ("Base board", "The rigid kappa board walls of the base."),
      ("Base wrap", "Wrapped to match the lid, corners folded clean.")]
xl_h = ''.join('<li data-i="' + str(i) + '"' + (' class="on"' if i == 0 else '') + '><span class="xs xs' + str(i) + '"></span><div><b>' + t + '</b><span>' + d + '</span></div></li>' for i, (t, d) in enumerate(XL))

home = head(C["company"] + " | Custom monocartons and kappa rigid boxes in New Delhi",
            "Divine Print Pack makes custom monocartons and kappa rigid boxes with foiling, lamination, gloss UV, crystal UV and embossing. Minimum 10,000 pieces, delivered in 15 to 20 days across Delhi NCR and India.",
            "index.html",
            "Website for Divine Print Pack, a New Delhi maker of custom monocartons and kappa rigid boxes. A plum rigid box opens as you scroll with gold light and cartons rising out, then a box separates into its layers, and visitors preview finishes like foil and crystal UV and send a quote on WhatsApp. White pages with plum, magenta and gold, like a printer's proof sheet.",
            {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ_ALL]})
home += nav("index.html") + '<main id="main">\n'
home += ('<section class="boxhero" id="top"><div class="bsticky"><div class="bin2">'
         '<div class="bcopy"><h1 class="t1">Monocartons and rigid boxes, finished to be remembered</h1>'
         '<p class="lead">Custom packaging for brands across every industry, made to order in New Delhi with foiling, crystal UV and embossing. Delivered in ' + C["lead"] + '.</p>'
         '<div class="btns"><a class="btn pri" href="contact.html#quote">Get a quote ' + ic('arrow') + '</a><a class="btn ghost" href="' + WA_MSG + '">' + WA_ICON + 'WhatsApp us</a></div>'
         '<div class="bsteps" aria-live="polite">' + steps_h + '</div><div class="bdots" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i></div></div>'
         + box_scene() + '</div></div></section>\n')
home += ('<section class="band"><div class="wrap"><div class="head"><h2 class="t2 reveal">Two kinds of box, one standard of finish</h2>'
         '<p class="lead reveal">From a light carton for a serum to a rigid gift box for a launch, every order is printed and finished to the same care.</p></div>'
         '<div class="arches">' + arches() + '</div></div></section>\n')
home += ('<section class="band tint"><div class="wrap"><div class="head"><h2 class="t2 reveal">Boxes we have made</h2>'
         '<div><p class="lead reveal">Gift boxes, rigid boxes and cartons printed and finished for brands across India. Tap a photo to see it larger.</p>'
         '<p class="reveal" style="margin-top:16px"><a class="tlink" href="work.html">See all our work ' + ic('arrow') + '</a></p></div></div>' + gallery(ORDER[:6]) + '</div></section>\n')
home += ('<section class="xtrack"><div class="xsticky"><div class="xin">' + explode_scene() +
         '<div class="xcopy"><h2 class="t2">Inside a Divine rigid box</h2><p class="lead" style="margin-top:12px">Six layers, each one made for a reason.</p>'
         '<ol class="xlist">' + xl_h + '</ol></div></div></div></section>\n')
home += ('<section class="band tint"><div class="wrap"><div class="head"><h2 class="t2 reveal">Try a finish on the box</h2>'
         '<div><p class="lead reveal">Combine lamination with foiling, gloss UV, crystal UV and embossing. The view moves close to where each finish goes.</p>'
         '<p class="reveal" style="margin-top:16px"><a class="btn ink" href="design.html">Design your whole box ' + ic('arrow') + '</a></p></div></div>'
         + studio("fs") + '<div style="margin-top:28px">' + fcards() + '</div></div></section>\n')
home += ('<section class="band"><div class="wrap"><div class="head"><h2 class="t2 reveal">For every industry that ships in a box</h2>'
         '<p class="lead reveal">Brands, D2C startups and manufacturers, from a first launch to steady reorders.</p></div>'
         '<div class="inds">' + ''.join('<div class="ind reveal" data-d="' + str(i * 60) + '"><span class="bic">' + ic(n) + '</span><b>' + t + '</b></div>' for i, (n, t) in enumerate(INDUSTRIES)) + '</div></div></section>\n')
home += ('<section class="band tint"><div class="wrap"><div class="head"><h2 class="t2 reveal">How ordering works</h2>'
         '<p class="lead reveal">Four steps from your first message to boxes at your door.</p></div>' + route_html() + '</div></section>\n')
home += ('<section class="band on-dark"><div class="wrap split2"><div><h2 class="t2 reveal">A new company, built around three promises</h2>'
         '<p class="lead reveal" style="margin-top:16px">Divine Print Pack was founded on ' + C["founded"] + ' by ' + C["founder"] + ' in New Delhi to make premium packaging simple to order.</p></div>'
         '<ul class="promises">' + ''.join('<li class="reveal" data-d="' + str(i * 100) + '"><span class="node">' + ic(n) + '</span><div><b>' + t + '</b><span>' + d + '</span></div></li>' for i, (n, t, d) in enumerate([
             ("box", "Monocartons and kappa rigid boxes", "Both kinds of box from one team, so your range stays consistent."),
             ("swatch", "Premium finishes", "Foiling, crystal UV, gloss UV, embossing and lamination, done with care."),
             ("clock", "Reliable delivery", "Orders delivered in " + C["lead"] + " across Delhi NCR and India.")])) +
         '</ul></div></section>\n')
home += ('<section class="band" id="faq"><div class="wrap faqgrid"><div><h2 class="t2 reveal">Questions buyers ask first</h2>'
         '<p class="body reveal" style="margin-top:16px">Something else? Message ' + C["sales"] + ' on <a class="tlink" href="' + WA_MSG + '">WhatsApp</a> or call ' + C["phone"] + '.</p></div>' + faq(FAQ_ALL) + '</div></section>\n')
home += cta() + '</main>\n' + footer()
write('index.html', home)


# ===================================================================== INNER PAGES
def phead(h1, lead, fig):
    return ('<section class="phead"><div class="wrap"><div class="copy"><h1 class="t1 reveal">' + h1 + '</h1><p class="lead reveal" data-d="100">' + lead + '</p>'
            '<div class="btns reveal" data-d="180"><a class="btn pri" href="contact.html#quote">Get a quote ' + ic('arrow') + '</a>'
            '<a class="btn ghost" href="' + WA_MSG + '">' + WA_ICON + 'WhatsApp us</a></div></div>'
            '<div class="pfig reveal" data-d="120">' + fig + '</div></div></section>\n')


def cards3(items):
    return '<div class="grid3">' + ''.join('<div class="buyer reveal" data-d="' + str(i * 100) + '"><span class="bic">' + ic(n) + '</span><h3 class="t3">' + t + '</h3><p class="body">' + d + '</p></div>' for i, (n, t, d) in enumerate(items)) + '</div>'


mono = head("Custom monocartons in New Delhi | " + C["company"], "Custom monocartons printed in multi-colour offset on SBS or SAB board, with foiling, lamination, gloss UV, crystal UV and embossing. Minimum 10,000 pieces.", "monocartons.html")
mono += nav("monocartons.html") + '<main id="main">\n'
mono += phead("Custom monocartons for every product",
              "Folding cartons printed in multi-colour offset with specialised coatings, on SBS or SAB board, for any industry.",
              CROPS + stage("ms", False, " one", fold=True))
mono += ('<section class="band"><div class="wrap split2"><div><h2 class="t2 reveal">Every carton starts as a flat sheet</h2>'
         '<p class="lead reveal" style="margin-top:16px">Your carton is cut and creased from a die-line made to your product\'s size, then folded and glued ready to fill.</p></div>'
         '<div class="pcard reveal" style="pointer-events:none"><div class="pvis">' + dieline_svg() + '</div></div></div></section>\n')
mono += ('<section class="band tint"><div class="wrap split2" style="align-items:start"><div><h2 class="t2 reveal">What we make</h2>'
         '<p class="body reveal" style="margin-top:16px">New to cartons? Read our <a class="tlink" href="guide.html">packaging buying guide ' + ic('arrow') + '</a></p></div>' +
         spec([("Board", "SBS and SAB"), ("Style", "Custom monocartons, sized to your product"), ("Printing", "Multi-colour offset with specialised coatings"),
               ("Finishes", ", ".join(FINISHES)), ("Minimum order", C["moq"]), ("Delivery", C["lead"] + ", across Delhi NCR and India")]) + '</div></section>\n')
mono += '<section class="band"><div class="wrap"><div class="head"><h2 class="t2 reveal">Cartons we have made</h2></div>' + gallery([k for k in ORDER if PHOTOS[k][1] == "mono"], "two") + '</div></section>\n'
mono += '<section class="band tint"><div class="wrap faqgrid"><h2 class="t2 reveal">Carton questions</h2>' + faq([FAQ_ALL[0], FAQ_ALL[2], FAQ_ALL[3], FAQ_ALL[5]]) + '</div></section>\n'
mono += cta("Get a quote for your cartons") + '</main>\n' + footer()
write('monocartons.html', mono)

rig = head("Kappa rigid boxes in New Delhi | " + C["company"], "Two-piece kappa rigid boxes for gifting and premium launches, wrapped and finished with foiling, lamination, gloss UV, crystal UV and embossing.", "rigid-boxes.html")
rig += nav("rigid-boxes.html") + '<main id="main">\n'
rig += phead("Kappa rigid boxes that make the unboxing count",
             "Strong two-piece boxes on kappa board, wrapped in printed paper and finished with foil, UV or embossing. Made for gifting, launches and premium products.",
             '<div style="position:absolute;inset:0;background:var(--sheet)">' + box_scene() + '</div>')
rig += ('<section class="xtrack"><div class="xsticky"><div class="xin">' + explode_scene() +
        '<div class="xcopy"><h2 class="t2">How a rigid box is built</h2><p class="lead" style="margin-top:12px">Six layers, each one made for a reason.</p>'
        '<ol class="xlist">' + xl_h + '</ol></div></div></div></section>\n')
rig += ('<section class="band tint"><div class="wrap split2" style="align-items:start"><h2 class="t2 reveal">What we make</h2>' +
        spec([("Board", "Kappa board"), ("Style", "Two-piece lid and base rigid boxes, sized to your product"), ("Wrap", "Printed paper in multi-colour offset"),
              ("Finishes", ", ".join(FINISHES)), ("Minimum order", C["moq"]), ("Delivery", C["lead"] + ", across Delhi NCR and India")]) + '</div></section>\n')
rig += '<section class="band"><div class="wrap"><div class="head"><h2 class="t2 reveal">Rigid boxes we have made</h2></div>' + gallery([k for k in ORDER if PHOTOS[k][1] == "rigid"]) + '</div></section>\n'
rig += ('<section class="band tint"><div class="wrap"><div class="head"><h2 class="t2 reveal">Where rigid boxes shine</h2></div>' +
        cards3([("tag", "Gifting and festive packs", "Boxes people keep long after the gift is opened."),
                ("drop", "Premium beauty and fragrance", "A weighty, finished box that matches the price of what is inside."),
                ("layers", "Electronics and accessories", "A firm box and a fitted insert that protect the product.")]) + '</div></section>\n')
rig += cta("Get a quote for your rigid boxes") + '</main>\n' + footer()
write('rigid-boxes.html', rig)

fin = head("Packaging finishes: foiling, lamination, gloss UV, crystal UV, embossing | " + C["company"], "See the finishes Divine Print Pack offers on monocartons and kappa rigid boxes: foiling, gloss and matte lamination, gloss UV, crystal UV and embossing.", "finishes.html")
fin += nav("finishes.html") + '<main id="main">\n'
fin += ('<section class="phead"><div class="wrap" style="grid-template-columns:none"><div class="copy"><h1 class="t1 reveal">Finishes people notice before they read</h1>'
        '<p class="lead reveal" data-d="100">Combine lamination with foiling, gloss UV, crystal UV and embossing, and see where each one goes on the box.</p></div></div></section>\n')
fin += '<section class="band" style="padding-top:24px"><div class="wrap">' + studio("fs2") + '</div></section>\n'
fin += '<section class="band tint"><div class="wrap">' + fcards() + '<p class="body" style="margin-top:28px">Finishes can be combined on the same box, for example foil on a matte laminated carton with a crystal UV pattern.</p></div></section>\n'
fin += cta("Choose your finish, get your quote") + '</main>\n' + footer()
write('finishes.html', fin)

ind = head("Packaging for every industry | " + C["company"], "Monocartons and kappa rigid boxes for cosmetics, pharma, food, FMCG, electronics, gifting and retail brands across India.", "industries.html")
ind += nav("industries.html") + '<main id="main">\n'
ind += phead("Packaging for every industry that ships in a box",
             "Cosmetics, skincare, pharma, food, FMCG, electronics, gifting and retail. If your product goes in a box, we make it.",
             '<div style="position:absolute;inset:0;background:#4A1037">' + dieline_svg().replace('class="dl"', 'class="dl ill"', 1) + '</div>')
ind += ('<section class="band"><div class="wrap"><div class="inds">' + ''.join('<div class="ind reveal" data-d="' + str(i * 60) + '"><span class="bic">' + ic(n) + '</span><b>' + t + '</b></div>' for i, (n, t) in enumerate(INDUSTRIES)) + '</div></div></section>\n')
ind += ('<section class="band tint"><div class="wrap"><div class="head"><h2 class="t2 reveal">Built for how you buy</h2></div>' +
        cards3([("swatch", "Brands", "Consistent cartons and boxes across your range, reorder after reorder."),
                ("rocket", "D2C startups", "Premium finishes that make a new brand look established from day one."),
                ("factory", "Manufacturers", "Bulk orders delivered on a schedule you can plan around.")]) + '</div></section>\n')
ind += cta() + '</main>\n' + footer()
write('industries.html', ind)

# contact
fin_checks = ''.join('<label class="ck2"><input type="checkbox" name="finish" value="' + f + '"><span>' + f + '</span></label>' for f in FINISHES)
contacts = ('<a class="ccard" href="' + WA_MSG + '">' + WA_ICON + '<span><b>WhatsApp</b>' + C["phone"] + '</span></a>'
            '<a class="ccard" href="' + TEL + '">' + ic('phone') + '<span><b>Call ' + C["sales"] + '</b>' + C["phone"] + '</span></a>'
            '<a class="ccard" href="mailto:' + C["email"] + '">' + ic('mail') + '<span><b>Email</b>' + C["email"] + '</span></a>'
            '<div class="ccard">' + ic('pin') + '<span><b>Office</b>' + C["address"] + '</span></div>'
            '<div class="ccard">' + ic('clock') + '<span><b>Hours</b>' + C["hours"] + '</span></div>')
con = head("Get a quote | " + C["company"], "Get a quote for custom monocartons or kappa rigid boxes from Divine Print Pack, New Delhi. Share style, size, material, quantity and finishes.", "contact.html")
con += nav("contact.html") + '<main id="main">\n'
con += ('<section class="band tint" id="quote"><div class="wrap qwrap"><div style="display:flex;flex-direction:column;gap:28px">'
        '<h1 class="t1 reveal">Tell us about your box</h1><p class="lead reveal">Fill in what you know. The form opens WhatsApp with your details ready to send, and we reply with a quote.</p>'
        '<div class="contacts reveal">' + contacts + '</div></div>'
        '<form class="form reveal" id="qf" novalidate data-endpoint="' + C["form_endpoint"] + '" data-wa="' + C["whatsapp"] + '" data-email="' + C["email"] + '">'
        '<div class="fields">'
        '<div class="fld"><label for="qs1">Box style</label><select id="qs1" name="style"><option>Monocarton</option><option>Kappa rigid box</option><option>Not sure yet</option></select></div>'
        '<div class="fld"><label for="qm1">Material</label><select id="qm1" name="material"><option>SBS</option><option>SAB</option><option>Kappa board</option><option>Not sure yet</option></select></div>'
        '<div class="fld"><label for="qd">Dimensions (L × W × H)</label><input id="qd" name="size" placeholder="For example 60 × 40 × 150 mm"></div>'
        '<div class="fld"><label for="qq">Quantity</label><input id="qq" name="quantity" inputmode="numeric" placeholder="Minimum 10,000" aria-describedby="qq-e"><p class="err" id="qq-e" role="alert"></p></div>'
        '<fieldset class="fld wide"><legend>Finishes</legend><div class="cks">' + fin_checks + '</div></fieldset>'
        '<div class="fld"><label for="qn">Your name</label><input id="qn" name="name" autocomplete="name" aria-describedby="qn-e" required><p class="err" id="qn-e" role="alert"></p></div>'
        '<div class="fld"><label for="qc">Company</label><input id="qc" name="company" autocomplete="organization"></div>'
        '<div class="fld"><label for="qph">Phone or WhatsApp</label><input id="qph" name="phone" type="tel" autocomplete="tel" inputmode="tel" aria-describedby="qph-e" required><p class="err" id="qph-e" role="alert"></p></div>'
        '<div class="fld"><label for="qe">Email (optional)</label><input id="qe" name="email" type="email" autocomplete="email" aria-describedby="qe-e"><p class="err" id="qe-e" role="alert"></p></div>'
        '<div class="fld wide"><label for="qx">Anything else</label><textarea id="qx" name="details" rows="3" placeholder="Product, launch date, delivery city"></textarea></div>'
        '</div><div class="btns"><button class="btn pri" type="submit">' + WA_ICON + 'Send on WhatsApp</button></div><p class="ok" id="qs" role="status"></p></form>'
        '</div></section>\n')
con += '</main>\n' + footer()
write('contact.html', con)


def legal(fname, title, body):
    s = head(title + " | " + C["company"], title + " for " + C["company"] + ".", fname)
    s += nav("") + '<main id="main"><section class="band"><div class="wrap legal"><h1 class="t2">' + title + '</h1>'
    s += '<p class="small" style="margin-top:12px">' + C["company"] + ', ' + C["address"] + '. GSTIN ' + C["gst"] + '.</p>' + body + '</div></section></main>\n' + footer()
    write(fname, s)


legal("privacy.html", "Privacy policy",
      '<h2 class="t3">What we collect</h2><p>When you contact us we receive the details you choose to share: your name, company, phone number, email and the details of your packaging.</p>'
      '<h2 class="t3">How we use it</h2><p>Only to reply to you, prepare quotes and fulfil orders. We do not sell your details.</p>'
      '<h2 class="t3">How long we keep it</h2><p>As long as needed to serve you and to meet our legal and tax obligations.</p>'
      '<h2 class="t3">Your choices</h2><p>Write to ' + C["email"] + ' to see, correct or delete the details we hold about you.</p>')
legal("terms.html", "Terms",
      '<h2 class="t3">Quotes</h2><p>Quotes are based on the style, size, material, quantity and finishes you share. Our minimum order is ' + C["moq"] + '.</p>'
      '<h2 class="t3">Artwork</h2><p>Production starts after you approve the artwork proof. Please check text, colours and dimensions carefully before approving.</p>'
      '<h2 class="t3">Delivery</h2><p>Orders are delivered in ' + C["lead"] + ' from approval. We confirm the dispatch date with every order.</p>'
      '<h2 class="t3">Contact</h2><p>Questions about these terms: ' + C["email"] + ' or ' + C["phone"] + '.</p>')

nf = head("Page not found | " + C["company"], "This page does not exist.", "404.html")
nf += nav("") + ('<main id="main"><section class="band"><div class="wrap" style="min-height:52vh;display:flex;flex-direction:column;justify-content:center;gap:24px;align-items:flex-start">'
                 '<h1 class="t1">This box is empty</h1><p class="lead">The link may be old or mistyped. Head back to the home page, or tell us what you were looking for.</p>'
                 '<div class="btns"><a class="btn pri" href="index.html">Back to home</a><a class="btn ghost" href="contact.html#quote">Get a quote</a></div></div></section></main>\n') + footer()
write('404.html', nf)


# ===================================================================== OUR WORK
wk = head("Our work: gift boxes, rigid boxes and cartons | " + C["company"], "Photos of gift boxes, kappa rigid boxes and monocartons made by Divine Print Pack for brands across India.", "work.html")
wk += nav("work.html") + '<main id="main">\n'
wk += ('<section class="phead"><div class="wrap" style="grid-template-columns:none"><div class="copy"><h1 class="t1 reveal">Boxes we have made</h1>'
       '<p class="lead reveal" data-d="100">Rigid gift boxes, kraft boxes and printed cartons for skincare, festive gifting and lifestyle brands. Tap any photo to see it larger.</p></div></div></section>\n')
wk += '<section class="band" style="padding-top:24px"><div class="wrap">' + gallery(ORDER) + '</div></section>\n'
wk += cta("Want a box like these? Get a quote.") + '</main>\n' + footer()
write('work.html', wk)

# ===================================================================== DESIGN YOUR BOX
COLORS = [("plum", "Plum", "#4A1037"), ("ivory", "Ivory", "#F1EADB"), ("black", "Black", "#1A181C"), ("teal", "Teal", "#0E5E5C"), ("kraft", "Kraft", "#B48C5E"), ("magenta", "Magenta", "#C8106A")]


def rng(i, label, lo, hi, val):
    return ('<div class="bxr"><label for="' + i + '">' + label + '</label><div class="bxrr"><input type="range" id="' + i + '" min="' + str(lo) + '" max="' + str(hi) + '" step="5" value="' + str(val) + '">'
            '<input type="number" class="bxn" id="' + i + 'n" min="' + str(lo) + '" max="' + str(hi) + '" step="1" value="' + str(val) + '" aria-label="' + label + ' in millimetres"><span>mm</span></div></div>')


def seg(name, opts, checked):
    return '<div class="seg" role="radiogroup">' + ''.join('<label><input type="radio" name="' + name + '" value="' + v + '"' + (' checked' if v == checked else '') + '><span>' + t + '</span></label>' for v, t in opts) + '</div>'


ds = head("Design your box in 3D | " + C["company"], "Design a custom monocarton or kappa rigid box in 3D: choose size, board colour, material and finishes like foil and crystal UV, then get a quote on WhatsApp.", "design.html",
          "A 3D box designer for a packaging company. Visitors choose monocarton or rigid box, set the size in millimetres, pick a board colour, material and finishes such as foil, gloss UV, crystal UV and embossing, type their brand name to see it printed, and send the design for a quote on WhatsApp.")
ds += nav("design.html") + '<main id="main">\n'
ds += ('<section class="bxwrap"><div class="bxgrid">'
       '<div class="bxview" id="bxview" role="img" aria-label="Live 3D preview of your box. Drag to turn it.">'
       '<p class="bxfallback small">The live 3D preview needs a recent browser. Your choices still go into the quote.</p>'
       '<span class="bxsize" id="bxsize">60 × 40 × 150 mm</span><button class="btn ghost full" type="button" data-full hidden>Full view</button></div>'
       '<form class="bxpanel" id="bx" novalidate data-wa="' + C["whatsapp"] + '">'
       '<h1 class="t2">Design your box</h1><p class="body">Set it up the way you want it. Your brand name prints live on the box. Drag the box to turn it.</p>'
       '<fieldset><legend>Box style</legend>' + seg("bx-style", [("Monocarton", "Monocarton"), ("Kappa rigid box", "Kappa rigid box")], "Monocarton") + '</fieldset>'
       '<div class="fld"><label for="bx-name">Brand name on the box</label><input id="bx-name" maxlength="22" value="Your brand" autocomplete="organization"></div>'
       '<fieldset><legend>Size</legend>' + rng("bx-l", "Length", 30, 400, 60) + rng("bx-w", "Width", 20, 400, 40) + rng("bx-h", "Height", 20, 400, 150) + '</fieldset>'
       '<fieldset><legend>Board colour</legend><div class="cols">' + ''.join('<label class="col" title="' + n + '"><input type="radio" name="bx-color" value="' + k + '"' + (' checked' if k == "plum" else '') + '><i style="background:' + h + '"></i><span>' + n + '</span></label>' for k, n, h in COLORS) + '</div></fieldset>'
       '<div class="fld"><label for="bx-mat">Material</label><select id="bx-mat"><option>SBS</option><option>SAB</option><option>Kappa board</option></select></div>'
       '<fieldset><legend>Lamination <small class="mu">covers the whole box</small></legend>' + seg("bx-lam", [("matte", "Matte"), ("gloss", "Gloss"), ("none", "None")], "matte") + '</fieldset>'
       '<fieldset><legend>Finishes <small class="mu">combine as many as you like</small></legend><div class="fopts">'
       + ''.join('<label class="fo"><input type="checkbox" id="bx-' + k + '"' + (' checked' if k == "foil" else '') + '><span class="fot"><b>' + n + '</b><small>' + d + '</small></span></label>'
                 for k, n, d in [("foil", "Foiling", "Metallic gold pressed onto the logo, name and line"), ("guv", "Gloss UV", "Clear gloss on a pattern, shining against the lamination"),
                                 ("cuv", "Crystal UV", "Raised, sparkling texture on the panel"), ("emb", "Embossing", "Logo, name and panel frame raised so you can feel them")]) +
       '</div></fieldset>'
       '<div class="fld"><label for="bx-qty">Quantity</label><input id="bx-qty" inputmode="numeric" value="10000" aria-describedby="bx-qty-e"><p class="err" id="bx-qty-e" role="alert"></p></div>'
       '<div class="bxsum" id="bxsum" aria-live="polite"></div>'
       '<div class="fields"><div class="fld"><label for="bx-cn">Your name</label><input id="bx-cn" autocomplete="name" aria-describedby="bx-cn-e"><p class="err" id="bx-cn-e" role="alert"></p></div>'
       '<div class="fld"><label for="bx-ph">Phone or WhatsApp</label><input id="bx-ph" type="tel" inputmode="tel" autocomplete="tel" aria-describedby="bx-ph-e"><p class="err" id="bx-ph-e" role="alert"></p></div></div>'
       '<button class="btn pri" type="submit">' + WA_ICON + 'Send this design on WhatsApp</button>'
       '<p class="ok" id="bxok" role="status"></p><p class="small">Minimum order ' + C["moq"] + '. Delivery in ' + C["lead"] + '. The preview shows the finishes; your final artwork is approved before printing.</p>'
       '</form></div></section>\n')
ds += '</main>\n' + footer()
write('design.html', ds)

# ===================================================================== GUIDE
def table(head_cells, rows):
    return ('<div class="tbl reveal"><table><thead><tr>' + ''.join('<th>' + h + '</th>' for h in head_cells) + '</tr></thead><tbody>' +
            ''.join('<tr>' + ''.join('<td>' + c + '</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>')


toc = [("which", "Monocarton or rigid box"), ("board", "Choosing the board"), ("finish", "Finishes"), ("artwork", "Preparing artwork"), ("price", "What affects the price"), ("order", "Ordering with us")]
gd = head("Packaging buying guide: monocartons and rigid boxes | " + C["company"],
          "How to order custom boxes: choosing between monocartons and rigid boxes, board, finishes, artwork rules and what affects the price.",
          "guide.html", extra_ld={"@context": "https://schema.org", "@type": "Article", "headline": "Packaging buying guide: monocartons and rigid boxes",
                                   "author": {"@type": "Organization", "name": C["company"]}, "publisher": {"@type": "Organization", "name": C["company"]}})
gd += nav("") + '<main id="main">\n'
gd += ('<section class="phead"><div class="wrap" style="grid-template-columns:none"><div class="copy"><h1 class="t1 reveal">Packaging buying guide</h1>'
       '<p class="lead reveal" data-d="100">What to decide before you order custom boxes: the type of box, the board, the finish, the artwork and the budget.</p></div></div></section>\n')
gd += '<section class="band"><div class="wrap guide"><nav class="toc" aria-label="On this page"><p class="small">On this page</p><ul>' + ''.join('<li><a href="#' + k + '">' + t + '</a></li>' for k, t in toc) + '</ul></nav><article class="prose">'
gd += ('<h2 class="t2" id="which">Monocarton or rigid box</h2>' + table(["", "Monocarton", "Kappa rigid box"], [
          ["Build", "One sheet of board, folded and glued", "Kappa board wrapped in printed paper, lid and base"],
          ["Feel", "Light and crisp", "Heavy, firm and premium"],
          ["Ships", "Flat, folded on your filling line", "Ready made, in its final shape"],
          ["Best for", "Everyday products on a shelf", "Gifts, launches and premium products"]]))
gd += ('<h2 class="t2" id="board">Choosing the board</h2><p>Board weight is measured in gsm, grams per square metre. Small, light products suit thinner board; heavier products like glass bottles need stiffer board. '
       'We print monocartons on SBS and SAB board and make rigid boxes on kappa board. Tell us your product and its weight and we will suggest the right one.</p>')
gd += ('<h2 class="t2" id="finish">Finishes</h2><p>Finishes change how a box feels and catches the light. We offer ' + ", ".join(FINISHES[:-1]).lower() + ' and ' + FINISHES[-1].lower() + '. '
       'They can be combined, for example foil on matte lamination. Try them on our <a class="tlink" href="finishes.html">finishes page</a>.</p>')
gd += ('<h2 class="t2" id="artwork">Preparing artwork</h2><ul class="checks">' + ''.join('<li>' + ic('check') + '<span>' + t + '</span></li>' for t in [
       "Design on the die-line for your box size, on its own layer", "Set colours in CMYK, and give Pantone references for brand colours",
       "Add 3 mm bleed past every cut line", "Keep text and logos 2 to 3 mm inside cut and fold lines", "Use images at 300 dpi at the printed size",
       "Mark foil, UV and embossing areas on separate layers", "Proofread all text and the barcode before approving"]) + '</ul>')
gd += ('<h2 class="t2" id="price">What affects the price</h2><ul class="checks">' + ''.join('<li>' + ic('check') + '<span><b>' + k + '.</b> ' + v + '</span></li>' for k, v in [
       ("Quantity", "Setup costs are shared across the run, so the price per box drops as quantity rises"), ("Size and board", "Bigger boxes and stiffer board use more material"),
       ("Box type", "Rigid boxes take more material and hand work than monocartons"), ("Finishes", "Each finish is a separate step, and embossing needs its own die")]) + '</ul>')
gd += ('<h2 class="t2" id="order">Ordering with us</h2><p>Our minimum order is ' + C["moq"] + ' per design, and orders are delivered in ' + C["lead"] + ' across Delhi NCR and India. '
       'Send us the box style, dimensions, material, quantity and finishes for a quote.</p><p style="margin-top:20px"><a class="btn pri" href="contact.html#quote">Get a quote ' + ic('arrow') + '</a></p>')
gd += '</article></div></section>\n' + cta() + '</main>\n' + footer()
write('guide.html', gd)

# ===================================================================== HINDI HOME
FONTS_HI = FONTS.replace('&display=swap', '&family=Tiro+Devanagari+Hindi&family=Noto+Sans+Devanagari:wght@400;500;600&display=swap')
A = ic('arrow')
hi = head(C["company"] + " | नई दिल्ली में कस्टम मोनोकार्टन और कप्पा रिजिड बॉक्स",
          "डिवाइन प्रिंट पैक फ़ॉइलिंग, लैमिनेशन, ग्लॉस UV, क्रिस्टल UV और एम्बॉसिंग के साथ कस्टम मोनोकार्टन और कप्पा रिजिड बॉक्स बनाता है।",
          "hindi.html", lang="hi", fonts=FONTS_HI)
hi += nav("hindi.html", "hi") + '<main id="main">\n'
hi += ('<section class="hero"><div class="wrap"><div class="htop">'
       '<h1 class="t1 reveal">मोनोकार्टन और रिजिड बॉक्स, ऐसी फ़िनिश के साथ जो याद रह जाए</h1>'
       '<div class="hside"><p class="lead reveal" data-d="100">हर इंडस्ट्री के ब्रांड्स के लिए कस्टम पैकेजिंग, नई दिल्ली में ऑर्डर पर बनी। फ़ॉइलिंग, क्रिस्टल UV और एम्बॉसिंग के साथ, ' + C["lead_hi"] + ' में डिलीवरी।</p>'
       '<div class="btns reveal" data-d="180"><a class="btn pri" href="contact.html#quote">कोटेशन पाएँ ' + A + '</a><a class="btn ghost" href="' + WA_MSG + '">' + WA_ICON + 'WhatsApp करें</a></div></div></div>'
       + studio("hs2", True) +
       '</div></section>\n')
hi += ('<section class="band on-dark"><div class="wrap"><div class="head"><h2 class="t2 reveal">दो तरह के बॉक्स, एक जैसी फ़िनिश</h2>'
       '<p class="lead reveal">सीरम के हल्के कार्टन से लेकर लॉन्च के रिजिड गिफ़्ट बॉक्स तक, हर ऑर्डर उसी ध्यान से बनता है।</p></div><div class="prod">'
       '<a class="pcard reveal" href="monocartons.html"><div class="pvis">' + dieline_svg().replace('>Cut<', '>कट<').replace('>Fold<', '>फ़ोल्ड<') + '</div><div class="pbody"><h3 class="t3">मोनोकार्टन</h3>'
       '<p class="body">SBS या SAB बोर्ड पर मल्टी-कलर ऑफ़सेट प्रिंटिंग वाले कस्टम फ़ोल्डिंग कार्टन।</p><span class="tlink">मोनोकार्टन देखें ' + A + '</span></div></a>'
       '<a class="pcard reveal" data-d="120" href="rigid-boxes.html"><div class="pvis iso">' + iso_box_svg() + '</div><div class="pbody"><h3 class="t3">कप्पा रिजिड बॉक्स</h3>'
       '<p class="body">कप्पा बोर्ड पर बने दो हिस्सों वाले मज़बूत बॉक्स, गिफ़्टिंग और प्रीमियम लॉन्च के लिए।</p><span class="tlink">रिजिड बॉक्स देखें ' + A + '</span></div></a>'
       '</div></div></section>\n')
route_hi = [("tag", "अपने बॉक्स की जानकारी दें", "स्टाइल, साइज़, मटीरियल, मात्रा और फ़िनिश, WhatsApp या फ़ॉर्म पर।"),
            ("chat", "कोटेशन पाएँ", "हम कीमत के साथ जवाब देते हैं और आपके सवालों का सीधा जवाब देते हैं।"),
            ("eye", "आर्टवर्क अप्रूव करें", "प्रिंटिंग से पहले आप प्रूफ़ देखकर अप्रूव करते हैं।"),
            ("truck", C["lead_hi"] + " में डिलीवरी", "ऑर्डर पर बना, दिल्ली NCR और पूरे भारत में डिलीवरी।")]
hi += ('<section class="band"><div class="wrap"><div class="head"><h2 class="t2 reveal">ऑर्डर कैसे होता है</h2>'
       '<p class="lead reveal">पहले मैसेज से आपके दरवाज़े तक, चार कदम। मिनिमम ऑर्डर ' + C["moq_hi"] + '।</p></div>' + route_html(route_hi) + '</div></section>\n')
hi += ('<section class="band cta">' + CBAR + '<div class="wrap ctain"><div><h2 class="t2 reveal">अपने बॉक्स के बारे में बताइए। WhatsApp पर कोटेशन पाएँ।</h2>'
       '<p class="lead reveal" style="margin-top:16px">स्टाइल, साइज़, मटीरियल, मात्रा और फ़िनिश बताइए। ' + C["lead_hi"] + ' में डिलीवरी।</p></div>'
       '<div class="btns reveal"><a class="btn white" href="contact.html#quote">कोटेशन पाएँ ' + A + '</a><a class="btn ghost" href="' + WA_MSG + '">' + WA_ICON + 'WhatsApp करें</a></div></div></section>\n')
hi += '</main>\n' + footer("hi")
write('hindi.html', hi)

# ===================================================================== HOSTING FILES
pages = ["", "monocartons.html", "rigid-boxes.html", "work.html", "design.html", "finishes.html", "industries.html", "guide.html", "contact.html", "hindi.html", "privacy.html", "terms.html"]
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      ''.join('  <url><loc>' + C["domain"].rstrip("/") + '/' + p + '</loc></url>\n' for p in pages) + '</urlset>\n')
write('robots.txt', 'User-agent: *\nAllow: /\nSitemap: ' + C["domain"].rstrip("/") + '/sitemap.xml\n')
write('.nojekyll', '')
print("built")
