"""Build the home page in English (index.html) and Spanish (es/index.html).

Run from the repo root:  python3 tools/build_site.py
Edit the FOUNDER details and the text below, then re-run. Both languages share one layout,
so they always stay in sync.
"""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_guides import GUIDES
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://dudeitsjustai.com/"
EMAIL = "caiatrid@gmail.com"
# Where the call-request form sends its answers. None = the form opens the visitor's email app with the
# answers filled in, addressed to EMAIL. Set it to a form service's endpoint (e.g. a Formspree URL) to
# have requests land in your inbox without the visitor's email app.
FORM_ENDPOINT = None

FORM = {
 "en": {"name": "Your name", "shop": "Shop name", "phone": "Best phone number", "town": "Town",
        "when": "Best time to call", "when_opts": ["Morning", "Midday", "Afternoon", "Any time"],
        "lang": "Language", "lang_opts": ["English", "Español"],
        "msg": "What eats most of your day? (optional)", "submit": "Request a call",
        "privacy": "I'll only use this to call you about your shop.",
        "sent": "Thanks! I'll call you soon.", "error": "That didn't go through. Please email me instead.",
        "mail_note": "Your email app will open with your request filled in. Just press send."},
 "es": {"name": "Su nombre", "shop": "Nombre del taller", "phone": "Mejor número de teléfono", "town": "Pueblo o ciudad",
        "when": "Mejor hora para llamarle", "when_opts": ["En la mañana", "Al mediodía", "En la tarde", "A cualquier hora"],
        "lang": "Idioma", "lang_opts": ["Español", "English"],
        "msg": "¿Qué es lo que más tiempo le quita? (opcional)", "submit": "Pedir una llamada",
        "privacy": "Solo uso estos datos para llamarle sobre su taller.",
        "sent": "¡Gracias! Le llamo pronto.", "error": "No se pudo enviar. Por favor escríbame por correo.",
        "mail_note": "Se va a abrir su correo con su solicitud lista. Solo presione enviar."},
}

# ---------------------------------------------------------------- about you
# Fill these in. Anything left as None shows a dashed placeholder box, so don't publish until they're set.
FOUNDER = {
    "name": "Chris Iatridis",
    "city": "New Bern, North Carolina",
    "photo": "founder.jpg",  # square, at least 800x800, in the repo root
    "phone": None,         # US number you answer, e.g. "+1 252 555 0100" (adds a Call button)
    "whatsapp": None,      # WhatsApp number, digits only, e.g. "12525550100" (adds a WhatsApp button)
    # One string per paragraph, first person.
    "bio": {
        "en": [
            "I'm from North Carolina. After the 2008 financial crisis, my dad was changing brakes, and my brother and I were his marketing team: we told our school friends and their parents, and the work came in by word of mouth. That's where I first saw what a small shop is up against, and how much one more customer matters.",
            "Since then I've worked in the software industry and lived in Argentina, Uruguay and Mexico. Along the way I picked up people skills, Spanish, and a habit of asking questions until I understand the real problem, not just the first one you mention.",
            "Now I'm putting all of that to work for shops back home in North Carolina. I'll go out of my way to give you great service and find a fix for every problem, so you can focus on the cars.",
        ],
        "es": [
            "Soy de Carolina del Norte. Después de la crisis financiera de 2008, mi papá cambiaba frenos, y mi hermano y yo éramos su equipo de publicidad: les contábamos a nuestros amigos de la escuela y a sus papás, y el trabajo llegaba de boca en boca. Ahí vi por primera vez lo difícil que es sacar adelante un taller pequeño, y lo mucho que vale un cliente más.",
            "Después trabajé en la industria del software y viví en Argentina, Uruguay y México. En el camino aprendí a tratar con la gente, aprendí español y me quedó la costumbre de preguntar hasta entender el problema de fondo, no solo el primero que usted menciona.",
            "Ahora pongo todo eso al servicio de los talleres de mi tierra, Carolina del Norte. Voy a hacer lo necesario para darle un gran servicio y encontrar solución a cada problema, para que usted se enfoque en los carros.",
        ],
    },
}

# Towns I serve. Order matters: closest first. Anywhere in NC outside the Raleigh metro is fine.
TOWNS = ["New Bern", "Havelock", "Jacksonville", "Kinston", "Morehead City", "Beaufort", "Greenville",
         "Washington", "Goldsboro", "Wilson", "Rocky Mount", "Wilmington"]

e = html.escape

T = {
"en": {
  "locale": "en_US", "og_image": "og-image.png", "home": "./", "up": "",
  "title": "AI &amp; Automation for Auto Repair Shops in Eastern NC | Dude, It's Just AI",
  "desc": "From New Bern, I help independent auto repair shops across eastern North Carolina use AI for calls, follow-ups, reminders, reviews and paperwork, in English and Spanish.",
  "og_title": "AI and automation for North Carolina auto repair shops, set up by someone who learns your shop first",
  "nav": [("#services", "What I set up"), ("#about", "About me"), ("#pricing", "Pricing"), ("guides/", "Guides")],
  "nav_cta": "Book a call", "menu": "Menu",
  "eyebrow": "AI and automation for auto repair shops in eastern North Carolina",
  "h1": "More time on cars. Less time on the phone and paperwork.",
  "lead": "I help independent shops across eastern North Carolina put AI and simple automation to work on the jobs that eat your day: status calls, declined-work follow-up, reminders, reviews and back-office busywork. In English and Spanish. And I start by listening, not by selling you software.",
  "cta1": "Book a free call", "cta2": "See what I set up",
  "card_hi": "Hi, I'm {name}.", "card_hi_none": "Hi, I'm [your name].",
  "card_line": "I set it up, I watch it every week, and I answer my phone.",
  "pains_h2": "Sound familiar?",
  "pains": [
    ("The phone never stops", "Your service advisor spends half the day answering “is it ready?” instead of helping the customer at the counter."),
    ("“Not today” turns into never", "Brakes, belts and fluid services get declined, and nobody follows up. That work goes to whoever reminds them first."),
    ("Regulars drift away", "No service-due reminders, so customers forget, and the quick-lube down the street gets the oil change."),
    ("Software you pay for but barely use", "Your shop system can do a lot more than anyone has had time to set up."),
  ],
  "services_h2": "What I set up for your shop",
  "services_intro": "You don't need all of it. We pick the few things that matter most for your shop and start there.",
  "services": [
    ("📞", "Phones &amp; status updates", "An AI assistant answers when the counter is busy, books new customers and handles “is it ready?” Customers get status texts with photos."),
    ("🔁", "Declined-work follow-up", "A friendly text at 30, 60 and 90 days for every repair the customer said no to, so the work comes back to you."),
    ("📅", "Service reminders", "Oil changes, inspections and maintenance reminders that bring regulars back before they drift."),
    ("⭐", "Reviews &amp; your Google profile", "A review request after every visit and a Google profile that stays up to date, so new customers pick you."),
    ("🧰", "Your shop software, actually set up", "Digital inspections, texting and reminders in Tekmetric, Shopmonkey, Mitchell 1 or whatever you already pay for."),
    ("📄", "Back-office busywork", "Invoices, parts orders and bookkeeping prep, sped up with AI so you're not doing it at 9 p.m."),
  ],
  "services_note": "Everything works in English and Spanish. Every call starts by saying it's an AI assistant, and customers can always ask for a person.",
  "how_h2": "How it works",
  "how": [
    ("We talk for 30 minutes", "Free. You tell me how calls, estimates and pickups really work in your shop, and what drives you crazy. If it helps, you show me your screens on a video call."),
    ("We pick the 3 biggest fixes", "You get a short, plain-English plan: what to fix first, what it costs, and what it should save. Yours to keep."),
    ("I set it up and keep it running", "Nothing goes live until you've seen it. Then I watch it every week and send you a short report."),
  ],
  "about_h2": "Who's behind this",
  "about_honest": "I'm not a mechanic, and I won't pretend to be. What I know is phones, follow-up and making software actually work for the people using it. That's why I start by listening: I learn how your shop works before I touch anything.",
  "about_points": ["From New Bern, North Carolina", "I answer my phone", "Hablo español", "Month-to-month, no long contracts", "Nothing goes live without your OK"],
  "ph_photo": "Your photo", "ph_name": "Your name", "ph_city": "Your city", "ph_bio": "Your story: 2 to 4 short sentences about you, your background and why you do this.",
  "based_in": "From {city}",
  "area_h2": "Shops I work with",
  "area_text": "I work with independent shops across eastern North Carolina, mostly in smaller towns outside the Raleigh area. Everything happens by phone, video call and text, so it doesn't matter how far out your shop is. Somewhere else in the state? Ask.",
  "guides_h2": "Free guides for shop owners", "guides_intro": "Useful whether or not you ever hire me.", "guides_all": "All guides →", "guides_dir": "guides/",
  "pricing_h2": "Simple pricing",
  "prices": [
    ("First call", "Free", "A 30-minute call and a written plan. Yours to keep, even if you don't hire me."),
    ("Setup", "From $497", "One-time, depending on what we fix. Founding shops: <strong>$297</strong>."),
    ("Monthly", "From $297", "I keep it running, fix what breaks and send a weekly report. Month-to-month."),
  ],
  "guarantee": "If what I set up doesn't pay for itself in the first 30 days, you don't pay the monthly fee.",
  "faq_h2": "Questions shop owners ask",
  "faqs": [
    ("Are you a mechanic?", "No, and I won't pretend to be. I know phones, follow-up and software. That's why I start by learning how your shop works, and nothing goes live until you've seen it and said yes."),
    ("Where do you work?", "With shops across eastern North Carolina, in towns like New Bern, Havelock, Jacksonville, Kinston, Greenville, Goldsboro, Morehead City and Wilmington. We work by phone, video call and text, so you don't have to block out a day or have anyone come by. Somewhere else in North Carolina? Ask."),
    ("Do I need to buy new software?", "Usually not. I start with what you already pay for, like Tekmetric, Shopmonkey or Mitchell 1, and set up the parts you haven't had time to. I only add a tool when there's no way around it, and I'll tell you what it costs first."),
    ("Will my customers know they're talking to AI?", "Yes. Every call starts by saying it's an AI assistant and that the call may be recorded. Anyone who wants a person can ask, and the call goes to your advisor or becomes a message."),
    ("Does it work in Spanish?", "Yes. It answers and texts in English or Spanish, whichever the customer speaks. And you can talk to me in either one."),
    ("What if I only want one thing?", "That's fine. Plenty of shops start with just declined-work follow-up or status texts, see it work, and add more later."),
    ("What about my customers' information?", "I use established platforms with clear privacy terms, only collect what's needed, and never take card numbers over the phone. Read the <a href=\"{up}privacy/\">privacy policy</a>."),
  ],
  "contact_h2": "Book a free call",
  "contact_text": "Leave your name and number and I'll call you back, usually within one business day. 30 minutes, no pressure, and the plan is yours either way.",
  "contact_btn": "Email me", "subject": "Call request", "call": "Call", "text_wa": "WhatsApp", "or_email": "Or email",
  "footer_tag": "AI and automation for auto repair shops in eastern North Carolina, in English and Spanish.",
  "privacy": ("privacy/", "Privacy"), "terms": ("terms/", "Terms"),
},
"es": {
  "locale": "es_US", "og_image": "og-image-es.png", "home": "./", "up": "../",
  "title": "IA y automatización para talleres mecánicos en Carolina del Norte | Dude, It's Just AI",
  "desc": "Desde New Bern, ayudo a talleres mecánicos del este de Carolina del Norte a usar IA en llamadas, seguimientos, recordatorios, reseñas y papeleo, en inglés y español.",
  "og_title": "IA y automatización para talleres mecánicos en Carolina del Norte, de alguien que primero conoce su taller",
  "nav": [("#services", "Lo que instalo"), ("#about", "Quién soy"), ("#pricing", "Precios"), ("guias/", "Guías")],
  "nav_cta": "Agende una llamada", "menu": "Menú",
  "eyebrow": "IA y automatización para talleres mecánicos en el este de Carolina del Norte",
  "h1": "Más tiempo en los carros. Menos tiempo en el teléfono y el papeleo.",
  "lead": "Ayudo a talleres independientes del este de Carolina del Norte a poner la IA y la automatización a trabajar en lo que le come el día: llamadas de “¿ya está mi carro?”, seguimiento a trabajos no aprobados, recordatorios, reseñas y papeleo. En inglés y en español. Y empiezo escuchándolo, no vendiéndole un programa.",
  "cta1": "Agende una llamada gratis", "cta2": "Vea lo que instalo",
  "card_hi": "Hola, soy {name}.", "card_hi_none": "Hola, soy [su nombre].",
  "card_line": "Yo lo instalo, lo reviso cada semana y contesto mi teléfono.",
  "pains_h2": "¿Le suena conocido?",
  "pains": [
    ("El teléfono no para", "Su asesor de servicio pasa medio día contestando “¿ya está?” en lugar de atender al cliente que tiene enfrente."),
    ("El “hoy no” se vuelve nunca", "Frenos, bandas y servicios de fluidos se rechazan y nadie les da seguimiento. Ese trabajo se lo lleva quien se los recuerde primero."),
    ("Los clientes de siempre se van", "Sin recordatorios de servicio, los clientes se olvidan y el cambio de aceite se lo lleva el lugar de la esquina."),
    ("Un programa que paga pero casi no usa", "El sistema de su taller puede hacer mucho más de lo que nadie ha tenido tiempo de configurar."),
  ],
  "services_h2": "Lo que instalo en su taller",
  "services_intro": "No necesita todo. Escogemos lo que más importa para su taller y empezamos por ahí.",
  "services": [
    ("📞", "Llamadas y avisos de avance", "Un asistente con IA contesta cuando el mostrador está ocupado, agenda clientes nuevos y atiende el “¿ya está?”. Los clientes reciben textos de avance con fotos."),
    ("🔁", "Seguimiento a trabajos no aprobados", "Un texto amable a los 30, 60 y 90 días por cada reparación que el cliente rechazó, para que ese trabajo regrese a usted."),
    ("📅", "Recordatorios de servicio", "Cambios de aceite, inspecciones y mantenimiento que hacen regresar a los clientes antes de que se vayan."),
    ("⭐", "Reseñas y su perfil de Google", "Una solicitud de reseña después de cada visita y un perfil de Google al día, para que los clientes nuevos lo escojan a usted."),
    ("🧰", "El programa de su taller, bien configurado", "Inspecciones digitales, textos y recordatorios en Tekmetric, Shopmonkey, Mitchell 1 o el sistema que ya paga."),
    ("📄", "El papeleo de la oficina", "Facturas, pedidos de partes y preparación de la contabilidad, más rápido con IA, para que no lo haga a las 9 de la noche."),
  ],
  "services_note": "Todo funciona en inglés y en español. Cada llamada empieza diciendo que es un asistente con IA, y el cliente siempre puede pedir hablar con una persona.",
  "how_h2": "Cómo funciona",
  "how": [
    ("Platicamos 30 minutos", "Gratis. Usted me cuenta cómo funcionan de verdad las llamadas, los estimados y las entregas en su taller, y lo que más le desespera. Si ayuda, me muestra sus pantallas en una videollamada."),
    ("Escogemos los 3 arreglos más importantes", "Recibe un plan corto y claro: qué arreglar primero, cuánto cuesta y cuánto le debe ahorrar. El plan es suyo."),
    ("Lo instalo y lo mantengo funcionando", "No se activa nada hasta que usted lo vea. Luego lo reviso cada semana y le mando un reporte corto."),
  ],
  "about_h2": "Quién está detrás de esto",
  "about_honest": "No soy mecánico y no voy a fingir que lo soy. Lo que sé es de teléfonos, seguimiento y hacer que los programas de verdad le sirvan a quien los usa. Por eso empiezo escuchando: aprendo cómo funciona su taller antes de tocar algo.",
  "about_points": ["De New Bern, Carolina del Norte", "Contesto mi teléfono", "I speak English too", "Mes a mes, sin contratos largos", "No se activa nada sin su aprobación"],
  "ph_photo": "Su foto", "ph_name": "Su nombre", "ph_city": "Su ciudad", "ph_bio": "Su historia: 2 a 4 frases cortas sobre usted, su experiencia y por qué hace esto.",
  "based_in": "De {city}",
  "area_h2": "Dónde trabajo",
  "area_text": "Trabajo con talleres independientes en todo el este de Carolina del Norte, sobre todo en pueblos fuera del área de Raleigh. Todo se hace por teléfono, videollamada y texto, así que no importa qué tan lejos esté su taller. ¿Está en otra parte del estado? Pregúnteme.",
  "guides_h2": "Guías gratis para dueños de talleres", "guides_intro": "Le sirven me contrate o no.", "guides_all": "Todas las guías →", "guides_dir": "guias/",
  "pricing_h2": "Precios sencillos",
  "prices": [
    ("Primera llamada", "Gratis", "Una llamada de 30 minutos y un plan por escrito. Es suyo, aunque no me contrate."),
    ("Instalación", "Desde $497", "Un solo pago, según lo que arreglemos. Talleres fundadores: <strong>$297</strong>."),
    ("Mensualidad", "Desde $297", "Lo mantengo funcionando, arreglo lo que falle y le mando un reporte semanal. Mes a mes."),
  ],
  "guarantee": "Si lo que instalo no se paga solo en los primeros 30 días, no paga la mensualidad.",
  "faq_h2": "Preguntas de dueños de talleres",
  "faqs": [
    ("¿Usted es mecánico?", "No, y no voy a fingir que lo soy. Sé de teléfonos, seguimiento y sistemas. Por eso primero aprendo cómo funciona su taller, y no se activa nada hasta que usted lo vea y diga que sí."),
    ("¿Dónde trabaja?", "Con talleres de todo el este de Carolina del Norte, en pueblos como New Bern, Havelock, Jacksonville, Kinston, Greenville, Goldsboro, Morehead City y Wilmington. Trabajamos por teléfono, videollamada y texto, así que no tiene que apartar un día ni recibir a nadie en el taller. ¿Está en otra parte de Carolina del Norte? Pregúnteme."),
    ("¿Tengo que comprar un programa nuevo?", "Normalmente no. Empiezo con lo que ya paga, como Tekmetric, Shopmonkey o Mitchell 1, y configuro lo que no ha tenido tiempo de configurar. Solo agrego una herramienta si no hay otra forma, y le digo antes cuánto cuesta."),
    ("¿Mis clientes van a saber que hablan con una IA?", "Sí. Cada llamada empieza diciendo que es un asistente con IA y que la llamada puede ser grabada. Quien quiera hablar con una persona puede pedirlo, y la llamada pasa a su asesor o queda como mensaje."),
    ("¿Funciona en español?", "Sí. Contesta y manda textos en inglés o en español, según el idioma del cliente. Y conmigo puede hablar en cualquiera de los dos."),
    ("¿Y si solo quiero una cosa?", "Está bien. Muchos talleres empiezan solo con el seguimiento a trabajos no aprobados o con los textos de avance, ven que funciona y luego agregan más."),
    ("¿Qué pasa con la información de mis clientes?", "Uso plataformas establecidas con políticas de privacidad claras, solo pido lo necesario y nunca tomo números de tarjeta por teléfono. Lea la <a href=\"privacidad/\">política de privacidad</a>."),
  ],
  "contact_h2": "Agende una llamada gratis",
  "contact_text": "Déjeme su nombre y su número y yo le llamo, normalmente en un día hábil. 30 minutos, sin presión, y el plan es suyo de todas formas.",
  "contact_btn": "Escríbame", "subject": "Solicitud de llamada", "call": "Llamar", "text_wa": "WhatsApp", "or_email": "O escriba a",
  "footer_tag": "IA y automatización para talleres mecánicos en el este de Carolina del Norte, en inglés y en español.",
  "privacy": ("privacidad/", "Privacidad"), "terms": ("terminos/", "Términos"),
},
}

def ph(text, cls="placeholder"):
    return f'<span class="{cls}">{e(text)}</span>'

def page(lang):
    t, other = T[lang], ("es" if lang == "en" else "en")
    up = t["up"]
    self_url = BASE + ("es/" if lang == "es" else "")
    alt_rel = "es/" if lang == "en" else "../"
    F = FOUNDER
    name = e(F["name"]) if F["name"] else None
    photo_html = (f'<img src="{up}{e(F["photo"])}" alt="{name or ""}" width="800" height="800">' if F["photo"]
                  else f'<div class="photo-placeholder" aria-hidden="true">{e(t["ph_photo"])}</div>')
    hi = t["card_hi"].format(name=name) if name else t["card_hi_none"]
    city_line = (f'<p class="founder-city">{e(t["based_in"].format(city=F["city"]))}</p>' if F["city"]
                 else f'<p class="founder-city">{ph(t["ph_city"])}</p>')
    bio = ("\n        ".join(f'<p>{e(x)}</p>' for x in F["bio"][lang]) if F["bio"][lang] else f'<p>{ph(t["ph_bio"], "placeholder placeholder-block")}</p>')

    fm = FORM[lang]
    contact_btns = []
    if F["phone"]:
        tel = "".join(ch for ch in F["phone"] if ch.isdigit() or ch == "+")
        contact_btns.append(f'<a class="btn btn-light btn-large" href="tel:{tel}">{t["call"]} {e(F["phone"])}</a>')
    if F["whatsapp"]:
        contact_btns.append(f'<a class="btn btn-light btn-large" href="https://wa.me/{e(F["whatsapp"])}">{t["text_wa"]}</a>')
    contact_btns.append(f'<a class="btn btn-light btn-large" href="mailto:{EMAIL}?subject={quote(t["subject"])}">{t["contact_btn"]}</a>')

    pains = "\n".join(f'        <li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in t["pains"])
    services = "\n".join(f'        <li class="service"><span class="service-icon" aria-hidden="true">{i}</span><h3>{a}</h3><p>{b}</p></li>' for i, a, b in t["services"])
    how = "\n".join(f'        <li><span class="step-num">{n}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for n, (a, b) in enumerate(t["how"], 1))
    points = "\n".join(f"          <li>{e(p)}</li>" for p in t["about_points"])
    prices = "\n".join(f'        <div class="price"><h3>{e(a)}</h3><p class="price-amount">{e(b)}</p><p>{c}</p></div>' for a, b, c in t["prices"])
    faqs = "\n".join(f'      <details class="faq">\n        <summary>{e(q)}</summary>\n        <p>{a.format(up=up)}</p>\n      </details>' for q, a in t["faqs"])
    towns = "\n".join(f"        <li>{e(x)}</li>" for x in TOWNS)
    guides = "\n".join(f'        <li class="guide-card"><h3><a href="{t["guides_dir"]}{g[lang]["slug"]}/">{e(g[lang]["title"])}</a></h3><p>{e(g[lang]["summary"])}</p></li>' for g in GUIDES)
    nav = "\n".join(f'      <a href="{h}">{e(l)}</a>' for h, l in t["nav"])

    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "ProfessionalService", "@id": BASE + "#business", "name": "Dude, It's Just AI", "url": BASE,
         "email": EMAIL, "image": BASE + "og-image.png",
         "description": "AI and automation for independent auto repair shops in eastern North Carolina: call answering, status texts, declined-work follow-up, service reminders, reviews and back-office automation, in English and Spanish.",
         "areaServed": [{"@type": "State", "name": "North Carolina"}] + [{"@type": "City", "name": f"{x}, NC"} for x in TOWNS],
         "address": {"@type": "PostalAddress", "addressLocality": "New Bern", "addressRegion": "NC", "addressCountry": "US"},
         "founder": {"@id": BASE + "#founder"}, "availableLanguage": ["English", "Spanish"],
         "knowsAbout": ["Auto repair shop automation", "AI answering", "Declined work follow-up", "Service reminders"]},
        {"@type": "WebPage", "@id": self_url + "#webpage", "url": self_url, "inLanguage": lang,
         "name": t["title"].replace("&amp;", "&"), "about": {"@id": BASE + "#business"}},
        {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(__import__("re").sub("<[^>]+>", "", a))}} for q, a in t["faqs"]]},
    ]}
    if name:
        person = {"@type": "Person", "@id": BASE + "#founder", "name": F["name"], "worksFor": {"@id": BASE + "#business"},
                  "homeLocation": {"@type": "Place", "name": F["city"]}, "knowsLanguage": ["English", "Spanish"]}
        if F["photo"]:
            person["image"] = BASE + F["photo"]
        ld["@graph"].append(person)

    detect = ('    if (!want && cur === "en" && !/bot|crawl|spider|slurp|preview/i.test(navigator.userAgent)) {\n'
              '      var l = (navigator.languages && navigator.languages[0]) || navigator.language || "";\n'
              '      if (/^es\\b/i.test(l)) want = "es";\n    }\n') if lang == "en" else ""

    return f"""<!doctype html>
<html lang="{lang}" data-alt="{alt_rel}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t['title']}</title>
  <meta name="description" content="{e(t['desc'])}">
  <link rel="canonical" href="{self_url}">
  <link rel="alternate" hreflang="en" href="{BASE}">
  <link rel="alternate" hreflang="es" href="{BASE}es/">
  <link rel="alternate" hreflang="x-default" href="{BASE}">
  <script>
  (function () {{ try {{
    var h = document.documentElement, cur = h.lang.slice(0, 2), alt = h.getAttribute("data-alt"), want = null;
    try {{ want = localStorage.getItem("msai-lang"); }} catch (e) {{}}
{detect}    if (want && want !== cur) location.replace(alt + location.hash);
  }} catch (e) {{}} }})();
  </script>
  <meta name="robots" content="index, follow">
  <meta name="theme-color" content="#235347">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Dude, It's Just AI">
  <meta property="og:title" content="{e(t['og_title'])}">
  <meta property="og:description" content="{e(t['desc'])}">
  <meta property="og:url" content="{self_url}">
  <meta property="og:image" content="{BASE}{t['og_image']}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="{t['locale']}">
  <meta property="og:locale:alternate" content="{T[other]['locale']}">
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

<header class="site-header">
  <div class="wrap nav">
    <a href="#top" class="brand"><span class="brand-mark" aria-hidden="true">D</span><span>Dude, It's Just AI</span></a>
    <nav id="nav-links" class="nav-links">
{nav}
      <a href="#contact" class="btn btn-small">{t['nav_cta']}</a>
    </nav>
    <div class="lang-switch" role="group" aria-label="Language / Idioma">
      <a href="{'./' if lang == 'en' else '../'}" hreflang="en" lang="en"{' aria-current="page"' if lang == 'en' else ''}>EN</a>
      <a href="{'es/' if lang == 'en' else './'}" hreflang="es" lang="es"{' aria-current="page"' if lang == 'es' else ''}>ES</a>
    </div>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav-links">{t['menu']}</button>
  </div>
</header>

<main id="top">

  <section class="hero">
    <div class="wrap hero-grid">
      <div>
        <p class="eyebrow">{e(t['eyebrow'])}</p>
        <h1>{e(t['h1'])}</h1>
        <p class="lead">{e(t['lead'])}</p>
        <div class="hero-actions">
          <a href="#contact" class="btn">{t['cta1']}</a>
          <a href="#services" class="btn btn-ghost">{t['cta2']}</a>
        </div>
      </div>
      <aside class="hero-card founder-card" aria-label="{e(t['about_h2'])}">
        <div class="founder-card-photo">{photo_html}</div>
        <p class="hero-card-title">{hi}</p>
        <p>{e(t['card_line'])}</p>
        <a href="#about">{e(t['about_h2'])} →</a>
      </aside>
    </div>
  </section>

  <section class="section section-alt" id="pains">
    <div class="wrap">
      <h2>{e(t['pains_h2'])}</h2>
      <ul class="pain-grid">
{pains}
      </ul>
    </div>
  </section>

  <section class="section" id="services">
    <div class="wrap">
      <h2>{e(t['services_h2'])}</h2>
      <p class="section-intro">{e(t['services_intro'])}</p>
      <ul class="service-grid">
{services}
      </ul>
      <p class="fine-print">{e(t['services_note'])}</p>
    </div>
  </section>

  <section class="section section-alt" id="how">
    <div class="wrap">
      <h2>{e(t['how_h2'])}</h2>
      <ol class="steps">
{how}
      </ol>
    </div>
  </section>

  <section class="section" id="about">
    <div class="wrap founder">
      <div class="founder-photo">{photo_html}</div>
      <div>
        <h2>{e(t['about_h2'])}</h2>
        <p class="founder-name">{name or ph(t['ph_name'])}</p>
        {city_line}
        {bio}
        <p>{e(t['about_honest'])}</p>
        <ul class="checklist founder-points">
{points}
        </ul>
      </div>
    </div>
  </section>

  <section class="section section-alt" id="area">
    <div class="wrap">
      <h2>{e(t['area_h2'])}</h2>
      <p class="section-intro">{e(t['area_text'])}</p>
      <ul class="town-list">
{towns}
      </ul>
    </div>
  </section>

  <section class="section" id="guides">
    <div class="wrap">
      <h2>{e(t['guides_h2'])}</h2>
      <p class="section-intro">{e(t['guides_intro'])}</p>
      <ul class="guide-grid">
{guides}
      </ul>
      <p><a href="{t['guides_dir']}">{e(t['guides_all'])}</a></p>
    </div>
  </section>

  <section class="section section-alt" id="pricing">
    <div class="wrap">
      <h2>{e(t['pricing_h2'])}</h2>
      <div class="price-row">
{prices}
      </div>
      <p class="guarantee">{e(t['guarantee'])}</p>
    </div>
  </section>

  <section class="section" id="faq">
    <div class="wrap narrow">
      <h2>{e(t['faq_h2'])}</h2>
{faqs}
    </div>
  </section>

  <section class="section cta" id="contact">
    <div class="wrap narrow center">
      <h2>{e(t['contact_h2'])}</h2>
      <p class="section-intro">{e(t['contact_text'])}</p>
      <form class="call-form" data-call-form{f' data-endpoint="{e(FORM_ENDPOINT)}"' if FORM_ENDPOINT else ''} data-email="{EMAIL}" data-subject="{e(t['subject'])}" data-sent="{e(fm['sent'])}" data-error="{e(fm['error'])}" data-mail-note="{e(fm['mail_note'])}"{f' action="{e(FORM_ENDPOINT)}" method="POST"' if FORM_ENDPOINT else ''}>
        <div class="form-grid">
          <label>{e(fm['name'])}<input type="text" name="name" autocomplete="name" required></label>
          <label>{e(fm['shop'])}<input type="text" name="shop" autocomplete="organization" required></label>
          <label>{e(fm['phone'])}<input type="tel" name="phone" autocomplete="tel" inputmode="tel" required></label>
          <label>{e(fm['town'])}<input type="text" name="town" autocomplete="address-level2"></label>
          <label>{e(fm['when'])}<select name="best_time">{''.join(f'<option>{e(o)}</option>' for o in fm['when_opts'])}</select></label>
          <label>{e(fm['lang'])}<select name="language">{''.join(f'<option>{e(o)}</option>' for o in fm['lang_opts'])}</select></label>
          <label class="form-wide">{e(fm['msg'])}<textarea name="message" rows="3"></textarea></label>
        </div>
        <input type="text" name="_gotcha" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
        <button type="submit" class="btn btn-light btn-large">{e(fm['submit'])}</button>
        <p class="form-fine">{e(fm['privacy'])}</p>
        <p class="form-status" role="status" aria-live="polite"></p>
      </form>
      <div class="contact-buttons">
        {chr(10).join(contact_btns[:-1])}
      </div>
      <p class="cta-sub">{t['or_email']} <a href="mailto:{EMAIL}?subject={quote(t['subject'])}">{EMAIL}</a></p>
    </div>
  </section>

</main>

<footer class="site-footer">
  <div class="wrap footer-grid">
    <p><strong>Dude, It's Just AI</strong> — {e(t['footer_tag'])}<br><a href="{t['privacy'][0]}">{t['privacy'][1]}</a> · <a href="{t['terms'][0]}">{t['terms'][1]}</a></p>
    <p>© <span id="year">2026</span> Dude, It's Just AI</p>
  </div>
</footer>

<script src="{up}site.js"></script>
</body>
</html>
"""

if __name__ == "__main__":
    for lang in ("en", "es"):
        path = os.path.join(ROOT, "es", "index.html") if lang == "es" else os.path.join(ROOT, "index.html")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(page(lang))
        print("wrote", os.path.relpath(path, ROOT))
    missing = [k for k, v in FOUNDER.items() if not v or (isinstance(v, dict) and not all(v.values()))]
    if missing:
        print("placeholders still showing for:", ", ".join(missing))
