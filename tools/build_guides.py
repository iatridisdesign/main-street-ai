"""Build the free guides (EN under guides/, ES under es/guias/) plus an index page for each language.

Run from the repo root:  python3 tools/build_guides.py
Each guide is written for one search a shop owner actually types. To add a guide, add an entry to GUIDES
with both languages, re-run this script, then re-run tools/build_site.py (the home page lists the guides)
and add the two new URLs to sitemap.xml.
"""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://dudeitsjustai.com/"
EMAIL = "caiatrid@gmail.com"
AUTHOR = "Chris Iatridis"
PUBLISHED = "2026-12-04"
e = html.escape

DIR = {"en": "guides", "es": "es/guias"}

UI = {
 "en": {"home": "Home", "guides": "Guides", "menu": "Menu", "cta_nav": "Book a shop visit",
        "index_title": "Free guides for auto repair shop owners",
        "index_desc": "Plain-English guides for independent auto repair shops: declined-work follow-up, AI phone answering and Google reviews. Written in New Bern, NC.",
        "index_lead": "Practical, no-jargon guides for independent shops. Take what's useful, whether or not you ever hire me.",
        "by": "By", "updated": "Updated", "read": "Read the guide →",
        "author_line": "I'm based in New Bern, North Carolina, and I help independent auto repair shops across eastern NC use AI and simple automation, in English and Spanish.",
        "about_link": "More about me", "cta_h": "Want help setting this up?",
        "cta_p": "I'll spend a day in your shop for free and give you a written plan. Yours to keep, even if you don't hire me.",
        "cta_btn": "Book a free shop visit", "more": "More guides", "footer": "AI and automation for auto repair shops in eastern North Carolina."},
 "es": {"home": "Inicio", "guides": "Guías", "menu": "Menú", "cta_nav": "Pida una visita",
        "index_title": "Guías gratis para dueños de talleres mecánicos",
        "index_desc": "Guías claras para talleres mecánicos independientes: seguimiento a reparaciones rechazadas, contestador con IA y reseñas de Google. Escritas en New Bern, Carolina del Norte.",
        "index_lead": "Guías prácticas y sin tecnicismos para talleres independientes. Tome lo que le sirva, me contrate o no.",
        "by": "Por", "updated": "Actualizado", "read": "Leer la guía →",
        "author_line": "Vivo en New Bern, Carolina del Norte, y ayudo a talleres mecánicos independientes del este de Carolina del Norte a usar IA y automatización sencilla, en inglés y en español.",
        "about_link": "Más sobre mí", "cta_h": "¿Quiere ayuda para hacerlo?",
        "cta_p": "Paso un día en su taller gratis y le dejo un plan por escrito. Es suyo, aunque no me contrate.",
        "cta_btn": "Pida una visita gratis", "more": "Más guías", "footer": "IA y automatización para talleres mecánicos en el este de Carolina del Norte."},
}

GUIDES = [
# ------------------------------------------------------------------ 1. declined work
{"en": {
  "slug": "declined-repair-follow-up",
  "title": "How to Follow Up on Declined Auto Repairs (Texts You Can Copy)",
  "desc": "A simple follow-up plan for declined auto repair work: when to reach out, what to text, and how to automate it in your shop software. With copy-and-paste messages.",
  "summary": "When to reach out about the brakes, belts and fluid services customers said “not today” to, and exactly what to text.",
  "body": """
<p>Every shop has a pile of “not today.” You inspected the car, found worn brakes or a leaking hose, wrote it up, and the customer said they'd think about it. Most of that work never comes back, not because the customer went somewhere else on purpose, but because nobody reminded them.</p>
<p>Following up on declined work is usually the fastest money a shop can find, because the hard part is already done: the customer trusts you, the car is already inspected, and the repair still needs doing.</p>

<h2>When to follow up</h2>
<ul>
  <li><strong>Safety items</strong> (brakes, tires, steering, leaks): 2 to 3 days later. Short and friendly, not scary.</li>
  <li><strong>Maintenance items</strong> (fluids, filters, belts): around 30, 60 and 90 days.</li>
  <li><strong>Stop</strong> as soon as they book, say no, or reply STOP. Three messages is plenty.</li>
</ul>

<h2>What to text</h2>
<p>Keep it short, use their name and their car, name the one repair, and make it easy to reply. Copy these and change the details:</p>
<blockquote class="template">Hi Maria, this is Tony at Eastside Auto. When your Camry was in, we noted the front brakes were getting low. Want me to get you on the schedule this week? Just reply with a day that works.</blockquote>
<blockquote class="template">Hi James, Eastside Auto here. It's been about a month since we recommended the coolant flush on your F-150. We have openings Thursday and Friday if you'd like to knock it out. Reply STOP to opt out.</blockquote>
<blockquote class="template">Hi Ana, last reminder from Eastside Auto about the serpentine belt on your Civic. No pressure, just don't want it to leave you stuck. Reply here or call 252-555-0100 when you're ready.</blockquote>
<p>If the customer speaks Spanish, send it in Spanish. In a lot of North Carolina towns, that alone sets you apart.</p>

<h2>Keep it legal and polite</h2>
<ul>
  <li>Only text customers who gave you their number for their own service, and say who you are in every message.</li>
  <li>Give a way to opt out (“Reply STOP”) and respect it right away.</li>
  <li>Send during normal hours, not at 10 p.m.</li>
</ul>
<p>This isn't legal advice. If you send a lot of texts, ask your texting provider about consent and registration rules.</p>

<h2>How to automate it</h2>
<p>Most shop systems already track declined work. Tekmetric, Shopmonkey and Mitchell 1 all have some way to see recommended or declined jobs, and some can send follow-up messages on their own once they're set up. If yours can't, a weekly export and a simple texting tool works fine.</p>
<p>Whatever you use, count one number every month: how many follow-ups turned into booked jobs. That tells you whether it's working better than any dashboard.</p>
"""},
 "es": {
  "slug": "seguimiento-reparaciones-rechazadas",
  "title": "Cómo dar seguimiento a reparaciones rechazadas (textos para copiar)",
  "desc": "Un plan sencillo para dar seguimiento a los trabajos que el cliente no aprobó: cuándo escribir, qué mandar por texto y cómo automatizarlo en el sistema de su taller.",
  "summary": "Cuándo volver a escribirle al cliente sobre los frenos, bandas y fluidos que dijo “hoy no”, y exactamente qué mandarle.",
  "body": """
<p>Todos los talleres tienen un montón de “hoy no”. Usted revisó el carro, encontró frenos gastados o una manguera con fuga, lo anotó, y el cliente dijo que lo iba a pensar. La mayoría de ese trabajo nunca regresa, no porque el cliente se fue a otro lado a propósito, sino porque nadie se lo recordó.</p>
<p>Dar seguimiento a esos trabajos suele ser el dinero más rápido que un taller puede encontrar, porque lo difícil ya está hecho: el cliente le tiene confianza, el carro ya está revisado y la reparación sigue haciendo falta.</p>

<h2>Cuándo dar seguimiento</h2>
<ul>
  <li><strong>Cosas de seguridad</strong> (frenos, llantas, dirección, fugas): 2 o 3 días después. Corto y amable, sin asustar.</li>
  <li><strong>Mantenimiento</strong> (fluidos, filtros, bandas): más o menos a los 30, 60 y 90 días.</li>
  <li><strong>Pare</strong> en cuanto agende, diga que no o conteste STOP. Tres mensajes es suficiente.</li>
</ul>

<h2>Qué mandar por texto</h2>
<p>Corto, con el nombre del cliente y su carro, una sola reparación y fácil de contestar. Copie estos y cambie los detalles:</p>
<blockquote class="template">Hola María, le habla Tony de Eastside Auto. Cuando trajo su Camry vimos que los frenos de adelante ya estaban bajos. ¿Le busco un espacio esta semana? Contésteme con el día que le quede bien.</blockquote>
<blockquote class="template">Hola José, le escribe Eastside Auto. Ya pasó un mes desde que le recomendamos el cambio de anticongelante de su F-150. Tenemos espacio el jueves y el viernes si quiere hacerlo. Conteste STOP para no recibir más mensajes.</blockquote>
<blockquote class="template">Hola Ana, último recordatorio de Eastside Auto sobre la banda de su Civic. Sin presión, solo no queremos que lo deje tirado. Contésteme aquí o llame al 252-555-0100 cuando guste.</blockquote>
<p>Si el cliente habla inglés, mándelo en inglés. Lo importante es escribirle en el idioma en que se siente cómodo.</p>

<h2>Que sea legal y respetuoso</h2>
<ul>
  <li>Solo mande textos a clientes que le dieron su número para su propio servicio, y diga quién es en cada mensaje.</li>
  <li>Dé una forma de dejar de recibir mensajes (“Conteste STOP”) y respétela de inmediato.</li>
  <li>Mande en horario normal, no a las 10 de la noche.</li>
</ul>
<p>Esto no es asesoría legal. Si manda muchos textos, pregúntele a su proveedor de mensajes sobre las reglas de consentimiento y registro.</p>

<h2>Cómo automatizarlo</h2>
<p>La mayoría de los sistemas para talleres ya guardan los trabajos rechazados. Tekmetric, Shopmonkey y Mitchell 1 tienen forma de ver los trabajos recomendados o no aprobados, y algunos pueden mandar los mensajes solos una vez configurados. Si el suyo no puede, una lista semanal y una herramienta sencilla de textos funciona bien.</p>
<p>Use lo que use, cuente un número cada mes: cuántos seguimientos se convirtieron en trabajos agendados. Eso le dice si funciona mejor que cualquier reporte.</p>
"""}},

# ------------------------------------------------------------------ 2. AI phone answering
{"en": {
  "slug": "ai-phone-answering-auto-repair-shop",
  "title": "AI Phone Answering for Auto Repair Shops: What It Can and Can't Do",
  "desc": "What an AI phone assistant can really do for an independent auto repair shop, what it shouldn't do, and the questions to ask before you pay for one.",
  "summary": "What an AI phone assistant really handles, where it should hand off to a person, and what to ask before you sign up.",
  "body": """
<p>If your service advisor is on the phone half the day, you've probably seen ads for an “AI receptionist.” Some are good. Some will annoy your customers. Here's what to expect, in plain English.</p>

<h2>What it does well</h2>
<ul>
  <li><strong>Picks up when you can't:</strong> busy counter, lunch, after hours, Saturdays.</li>
  <li><strong>Answers the same questions every time:</strong> hours, address, whether you work on diesels or do alignments.</li>
  <li><strong>Books appointments</strong> or takes a detailed message with name, car and problem.</li>
  <li><strong>Handles “is it ready?”</strong> if it's connected to your shop software, or texts the customer when it is.</li>
  <li><strong>Speaks Spanish.</strong> A good one switches to the customer's language without anyone pressing a button.</li>
</ul>

<h2>What it shouldn't do</h2>
<ul>
  <li>Quote prices for diagnosis or repairs. That's your call, after you've seen the car.</li>
  <li>Promise a finish time it can't see.</li>
  <li>Take credit card numbers over the phone.</li>
  <li>Pretend to be a person. It should say it's an AI assistant at the start of the call, and anyone who asks for a human should get one or leave a message.</li>
</ul>

<h2>Questions to ask before you pay</h2>
<ol>
  <li>Does it connect to my shop software, or is it just a fancy voicemail?</li>
  <li>Can it transfer a call to my advisor when someone asks for a person?</li>
  <li>How does it handle Spanish? Can I hear a sample call?</li>
  <li>How am I billed: flat monthly, per minute or per call? What happens in a busy month?</li>
  <li>Can I listen to recordings and read transcripts?</li>
  <li>Is it month-to-month, or am I signing a long contract?</li>
</ol>

<h2>Start small</h2>
<p>You don't have to hand it your whole phone line. Most shops do best starting with overflow and after-hours calls only. Listen to a week of calls, fix what it gets wrong, and only then let it do more.</p>
"""},
 "es": {
  "slug": "contestador-ia-taller-mecanico",
  "title": "Contestador con IA para talleres mecánicos: qué puede hacer y qué no",
  "desc": "Lo que un asistente telefónico con IA de verdad puede hacer por un taller mecánico independiente, lo que no debe hacer y qué preguntar antes de pagar.",
  "summary": "Lo que de verdad resuelve un asistente telefónico con IA, cuándo debe pasarle la llamada a una persona y qué preguntar antes de contratarlo.",
  "body": """
<p>Si su asesor de servicio pasa medio día en el teléfono, seguro ya vio anuncios de “recepcionista con IA”. Algunos son buenos. Otros van a molestar a sus clientes. Esto es lo que puede esperar, en palabras sencillas.</p>

<h2>Lo que hace bien</h2>
<ul>
  <li><strong>Contesta cuando usted no puede:</strong> mostrador lleno, hora de comida, después de cerrar, sábados.</li>
  <li><strong>Responde las mismas preguntas siempre igual:</strong> horario, dirección, si trabaja diésel o hace alineaciones.</li>
  <li><strong>Agenda citas</strong> o toma un mensaje completo con nombre, carro y problema.</li>
  <li><strong>Atiende el “¿ya está mi carro?”</strong> si está conectado al sistema del taller, o le manda un texto al cliente cuando esté listo.</li>
  <li><strong>Habla español.</strong> Uno bueno cambia al idioma del cliente sin que nadie tenga que apretar un botón.</li>
</ul>

<h2>Lo que no debe hacer</h2>
<ul>
  <li>Dar precios de diagnóstico o reparaciones. Eso lo decide usted, después de ver el carro.</li>
  <li>Prometer una hora de entrega que no puede ver.</li>
  <li>Tomar números de tarjeta por teléfono.</li>
  <li>Hacerse pasar por persona. Debe decir que es un asistente con IA al principio de la llamada, y quien pida hablar con una persona debe poder hacerlo o dejar un mensaje.</li>
</ul>

<h2>Qué preguntar antes de pagar</h2>
<ol>
  <li>¿Se conecta al sistema de mi taller, o es solo un buzón de voz elegante?</li>
  <li>¿Puede pasarle la llamada a mi asesor cuando alguien pide una persona?</li>
  <li>¿Cómo maneja el español? ¿Puedo escuchar una llamada de ejemplo?</li>
  <li>¿Cómo me cobran: fijo al mes, por minuto o por llamada? ¿Qué pasa en un mes con mucho trabajo?</li>
  <li>¿Puedo escuchar las grabaciones y leer las transcripciones?</li>
  <li>¿Es mes a mes, o tengo que firmar un contrato largo?</li>
</ol>

<h2>Empiece poco a poco</h2>
<p>No tiene que entregarle toda su línea. A la mayoría de los talleres les va mejor empezando solo con las llamadas que no alcanzan a contestar y las de fuera de horario. Escuche una semana de llamadas, corrija lo que hace mal y solo entonces déjelo hacer más.</p>
"""}},

# ------------------------------------------------------------------ 3. Google reviews
{"en": {
  "slug": "more-google-reviews-auto-repair-shop",
  "title": "How to Get More Google Reviews for Your Auto Repair Shop",
  "desc": "A simple, rule-following way for independent auto repair shops to get more Google reviews, set up their Google Business Profile and reply to bad reviews.",
  "summary": "How to set up your Google profile, ask every customer the right way, and answer the bad reviews without making it worse.",
  "body": """
<p>In a small town, a new customer with a check-engine light does one thing: searches “mechanic near me” and picks from the three shops Google shows. Reviews decide a lot of that choice. Here's how to get more of them without breaking Google's rules.</p>

<h2>1. Fix your Google Business Profile first</h2>
<ul>
  <li>Main category: <strong>Auto repair shop</strong>. Add others that fit, like Brake shop or Oil change service.</li>
  <li>Correct hours, including holidays. Wrong hours cost you more trust than a bad review.</li>
  <li>List your services and the towns you serve.</li>
  <li>Add real photos: the front of the shop, the bays, your team. Not stock pictures.</li>
  <li>If you or your staff speak Spanish, say so in the description: “Se habla español.”</li>
</ul>

<h2>2. Ask every customer, at the right moment</h2>
<p>The best time is right after a good pickup. Ask in person, then send a text within a couple of hours with a direct link to your review page (you'll find the link in your Google Business Profile under “Ask for reviews”).</p>
<blockquote class="template">Thanks for trusting us with your truck today, Mike. If we did right by you, a quick Google review helps a small shop like ours more than you'd think: [link]</blockquote>

<h2>3. What not to do</h2>
<ul>
  <li>Don't offer discounts or gifts in exchange for reviews. Google's rules don't allow it.</li>
  <li>Don't only ask the customers you think are happy. Asking everyone is what Google expects, and it keeps you honest.</li>
  <li>Never buy reviews or write them for customers.</li>
</ul>

<h2>4. Reply to every review</h2>
<p>A short thank-you on good reviews shows you're paying attention. On a bad review, stay calm, don't argue the details in public, and invite them to call:</p>
<blockquote class="template">Sorry to hear this, Linda. That's not the experience we want anyone to have. Please call me directly at the shop so I can make it right. — Tony</blockquote>
<p>People reading reviews care less about one bad review than about how you handled it.</p>

<h2>5. Make it automatic</h2>
<p>Many shop systems can send a review request after each paid invoice. Set it once, check it monthly, and your review count grows while you work on cars.</p>
"""},
 "es": {
  "slug": "resenas-google-taller-mecanico",
  "title": "Cómo conseguir más reseñas de Google para su taller mecánico",
  "desc": "Una forma sencilla y dentro de las reglas para que un taller mecánico consiga más reseñas en Google, arregle su perfil de negocio y conteste las reseñas malas.",
  "summary": "Cómo arreglar su perfil de Google, pedirle reseña a cada cliente de la forma correcta y contestar las reseñas malas sin empeorar las cosas.",
  "body": """
<p>En un pueblo chico, un cliente nuevo con la luz de “check engine” prendida hace una sola cosa: busca “mecánico cerca de mí” y escoge entre los tres talleres que le muestra Google. Las reseñas deciden mucho de esa elección. Así puede conseguir más sin romper las reglas de Google.</p>

<h2>1. Primero arregle su perfil de negocio en Google</h2>
<ul>
  <li>Categoría principal: <strong>Taller mecánico</strong> (Auto repair shop). Agregue otras que apliquen, como frenos o cambio de aceite.</li>
  <li>Horario correcto, también en días festivos. Un horario equivocado le quita más confianza que una mala reseña.</li>
  <li>Ponga sus servicios y los pueblos donde trabaja.</li>
  <li>Suba fotos reales: el frente del taller, las bahías, su equipo. No fotos de internet.</li>
  <li>Si usted o su personal hablan español, dígalo en la descripción: “Se habla español.”</li>
</ul>

<h2>2. Pídale reseña a cada cliente, en el momento correcto</h2>
<p>El mejor momento es justo después de una buena entrega. Pídalo en persona y mande un texto en las siguientes horas con el enlace directo a su página de reseñas (lo encuentra en su perfil de negocio de Google, en “Pedir reseñas”).</p>
<blockquote class="template">Gracias por confiarnos su camioneta hoy, Miguel. Si lo atendimos bien, una reseña rápida en Google ayuda mucho a un taller pequeño como el nuestro: [enlace]</blockquote>

<h2>3. Lo que no debe hacer</h2>
<ul>
  <li>No ofrezca descuentos ni regalos a cambio de reseñas. Las reglas de Google no lo permiten.</li>
  <li>No le pida solo a los clientes que cree que quedaron contentos. Pedirle a todos es lo que Google espera, y lo mantiene honesto.</li>
  <li>Nunca compre reseñas ni las escriba por sus clientes.</li>
</ul>

<h2>4. Conteste cada reseña</h2>
<p>Un “gracias” corto en las reseñas buenas muestra que está pendiente. En una reseña mala, mantenga la calma, no discuta los detalles en público e invite al cliente a llamar:</p>
<blockquote class="template">Lamentamos mucho esto, Linda. No es la experiencia que queremos para nadie. Por favor llámeme directo al taller para arreglarlo. — Tony</blockquote>
<p>A la gente que lee reseñas le importa menos una reseña mala que la forma en que usted la manejó.</p>

<h2>5. Hágalo automático</h2>
<p>Muchos sistemas para talleres pueden mandar la solicitud de reseña después de cada factura pagada. Configúrelo una vez, revíselo cada mes, y sus reseñas crecen mientras usted trabaja en los carros.</p>
"""}},
]


def head(lang, title, desc, url, en_url, es_url, alt_rel, up, ld, og_type="article"):
    other_locale = "es_US" if lang == "en" else "en_US"
    return f"""<!doctype html>
<html lang="{lang}" data-alt="{alt_rel}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)} | Dude, It's Just AI</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{en_url}">
  <link rel="alternate" hreflang="es" href="{es_url}">
  <link rel="alternate" hreflang="x-default" href="{en_url}">
  <script>
  (function () {{ try {{
    var h = document.documentElement, cur = h.lang.slice(0, 2), alt = h.getAttribute("data-alt"), want = null;
    try {{ want = localStorage.getItem("msai-lang"); }} catch (e) {{}}
    if (want && want !== cur) location.replace(alt);
  }} catch (e) {{}} }})();
  </script>
  <meta name="robots" content="index, follow">
  <meta name="theme-color" content="#235347">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="Dude, It's Just AI">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}{'og-image.png' if lang == 'en' else 'og-image-es.png'}">
  <meta property="og:locale" content="{'en_US' if lang == 'en' else 'es_US'}">
  <meta property="og:locale:alternate" content="{other_locale}">
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">
{json.dumps(ld, indent=2, ensure_ascii=False)}
  </script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{up}styles.css">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='%23235347'/><path d='M11 9v14h4a7 7 0 0 0 0-14z' stroke='%23f6f1e7' stroke-width='3' fill='none' stroke-linejoin='round'/></svg>">
</head>
<body>
"""


def header(lang, home, guides_href, en_href, es_href):
    u = UI[lang]
    return f"""<header class="site-header">
  <div class="wrap nav">
    <a href="{home}" class="brand"><span class="brand-mark" aria-hidden="true">D</span><span>Dude, It's Just AI</span></a>
    <nav id="nav-links" class="nav-links">
      <a href="{guides_href}">{u['guides']}</a>
      <a href="{home}#about">{'About me' if lang == 'en' else 'Quién soy'}</a>
      <a href="{home}#contact" class="btn btn-small">{u['cta_nav']}</a>
    </nav>
    <div class="lang-switch" role="group" aria-label="Language / Idioma">
      <a href="{en_href}" hreflang="en" lang="en"{' aria-current="page"' if lang == 'en' else ''}>EN</a>
      <a href="{es_href}" hreflang="es" lang="es"{' aria-current="page"' if lang == 'es' else ''}>ES</a>
    </div>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav-links">{u['menu']}</button>
  </div>
</header>
"""


def footer(lang, up):
    u = UI[lang]
    priv = ("privacy/", "Privacy", "terms/", "Terms") if lang == "en" else ("es/privacidad/", "Privacidad", "es/terminos/", "Términos")
    return f"""<footer class="site-footer">
  <div class="wrap footer-grid">
    <p><strong>Dude, It's Just AI</strong> — {e(u['footer'])}<br><a href="{up}{priv[0]}">{priv[1]}</a> · <a href="{up}{priv[2]}">{priv[3]}</a></p>
    <p>© <span id="year">2026</span> Dude, It's Just AI</p>
  </div>
</footer>
<script src="{up}site.js"></script>
</body>
</html>
"""


def person():
    return {"@type": "Person", "name": AUTHOR, "url": BASE + "#about", "image": BASE + "founder.jpg",
            "homeLocation": {"@type": "Place", "name": "New Bern, North Carolina"}}


def guide_page(g, lang):
    d, other = g[lang], ("es" if lang == "en" else "en")
    od = g[other]
    u = UI[lang]
    path = f"{DIR[lang]}/{d['slug']}/"
    opath = f"{DIR[other]}/{od['slug']}/"
    up = "../../" if lang == "en" else "../../../"
    home = up if lang == "en" else "../../"
    url = BASE + path
    en_url, es_url = (url, BASE + opath) if lang == "en" else (BASE + opath, url)
    alt_rel = up + opath
    en_href, es_href = ("./", alt_rel) if lang == "en" else (alt_rel, "./")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": d["title"], "description": d["desc"], "inLanguage": lang,
         "datePublished": PUBLISHED, "dateModified": PUBLISHED, "mainEntityOfPage": url,
         "author": person(), "image": BASE + ("og-image.png" if lang == "en" else "og-image-es.png"),
         "publisher": {"@type": "Organization", "name": "Dude, It's Just AI", "url": BASE}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": u["home"], "item": BASE + ("" if lang == "en" else "es/")},
            {"@type": "ListItem", "position": 2, "name": u["guides"], "item": BASE + DIR[lang] + "/"},
            {"@type": "ListItem", "position": 3, "name": d["title"], "item": url}]},
    ]}
    more = "\n".join(f'        <li><a href="../{x[lang]["slug"]}/">{e(x[lang]["title"])}</a></li>' for x in GUIDES if x is not g)
    return (head(lang, d["title"], d["desc"], url, en_url, es_url, alt_rel, up, ld)
            + header(lang, home, "../", en_href, es_href)
            + f"""
<main class="section legal article">
  <div class="wrap narrow">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="{home}">{u['home']}</a> <span aria-hidden="true">›</span> <a href="../">{u['guides']}</a></nav>
    <h1>{e(d['title'])}</h1>
    <p class="byline"><img src="{up}founder.jpg" alt="" width="40" height="40"> <span>{u['by']} <a href="{home}#about">{AUTHOR}</a> · New Bern, NC · {u['updated']} <time datetime="{PUBLISHED}">{PUBLISHED}</time></span></p>
{d['body'].strip()}

    <aside class="article-cta">
      <h2>{e(u['cta_h'])}</h2>
      <p>{e(u['cta_p'])}</p>
      <a class="btn" href="{home}#contact">{e(u['cta_btn'])}</a>
    </aside>

    <aside class="author-box">
      <img src="{up}founder.jpg" alt="{AUTHOR}" width="96" height="96">
      <div><p class="founder-name">{AUTHOR}</p><p>{e(u['author_line'])} <a href="{home}#about">{e(u['about_link'])}</a></p></div>
    </aside>

    <h2>{e(u['more'])}</h2>
    <ul>
{more}
    </ul>
  </div>
</main>
""" + footer(lang, up))


def index_page(lang):
    u, other = UI[lang], ("es" if lang == "en" else "en")
    path, opath = DIR[lang] + "/", DIR[other] + "/"
    up = "../" if lang == "en" else "../../"
    home = up if lang == "en" else "../"
    url = BASE + path
    en_url, es_url = (url, BASE + opath) if lang == "en" else (BASE + opath, url)
    alt_rel = up + opath
    en_href, es_href = ("./", alt_rel) if lang == "en" else (alt_rel, "./")
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": u["index_title"], "url": url, "inLanguage": lang,
          "hasPart": [{"@type": "Article", "headline": g[lang]["title"], "url": BASE + DIR[lang] + "/" + g[lang]["slug"] + "/"} for g in GUIDES]}
    cards = "\n".join(f"""        <li class="guide-card"><h2><a href="{g[lang]['slug']}/">{e(g[lang]['title'])}</a></h2><p>{e(g[lang]['summary'])}</p><a href="{g[lang]['slug']}/">{u['read']}</a></li>""" for g in GUIDES)
    return (head(lang, u["index_title"], u["index_desc"], url, en_url, es_url, alt_rel, up, ld, og_type="website")
            + header(lang, home, "./", en_href, es_href)
            + f"""
<main class="section">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="{home}">{u['home']}</a> <span aria-hidden="true">›</span> <span aria-current="page">{u['guides']}</span></nav>
    <h1>{e(u['index_title'])}</h1>
    <p class="section-intro">{e(u['index_lead'])}</p>
    <ul class="guide-grid">
{cards}
    </ul>
  </div>
</main>
""" + footer(lang, up))


def write(rel, text):
    p = os.path.join(ROOT, rel, "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(text)
    print("wrote", os.path.relpath(p, ROOT))


if __name__ == "__main__":
    for lang in ("en", "es"):
        write(DIR[lang], index_page(lang))
        for g in GUIDES:
            write(f"{DIR[lang]}/{g[lang]['slug']}", guide_page(g, lang))
