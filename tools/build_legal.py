"""Build the privacy policy and terms pages in English and Spanish.

Run from the repo root:  python3 tools/build_legal.py
Writes privacy/, terms/, es/privacidad/, es/terminos/. Edit the text below, then re-run.
These are plain-language drafts, not legal advice. Have them reviewed before relying on them.
"""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://dudeitsjustai.com/"
EMAIL = "caiatrid@gmail.com"
UPDATED = {"en": "December 2, 2026", "es": "2 de diciembre de 2026"}
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

DOCS = {
  "privacy": {
    "en": {"slug": "privacy", "title": "Privacy Policy", "body": f"""
<p>Dude, It's Just AI (“we”, “us”) helps small businesses answer calls, reply to texts and follow up with their customers. This policy explains what information we collect, how we use it and the choices you have. Questions: {MAIL}.</p>

<h2>Who this covers</h2>
<ul>
<li><strong>Visitors and business owners</strong> who use this website or contact us.</li>
<li><strong>Customers of the businesses we serve</strong>, when you call or text one of those businesses and our system answers for them.</li>
</ul>

<h2>What we collect</h2>
<p><strong>On this website:</strong> we don't use accounts, analytics, advertising trackers or cookies. Your English/Spanish choice is saved in your own browser. Fonts load from Google Fonts, and the site is hosted on GitHub Pages; both receive your IP address and basic browser information to deliver the page. If you email us, we receive what you send.</p>
<p><strong>When we answer for a business:</strong> your phone number, your name, the address and details of the job you ask about, call recordings and transcripts, and the texts you exchange with that business.</p>

<h2>How we use it</h2>
<ul>
<li>To answer your call or message, book your appointment and pass the details to the business you contacted.</li>
<li>To send the follow-ups that business asked us to send, such as estimate reminders, appointment reminders or review requests.</li>
<li>To review and improve how the assistant works for that business.</li>
<li>To reply to business owners who contact us, provide our service and bill for it.</li>
<li>To meet legal requirements.</li>
</ul>

<h2>Who we share it with</h2>
<ul>
<li>The business you contacted. It's their customer relationship, not ours.</li>
<li>Service providers we use to run the service (phone, text messaging, AI processing, hosting), only so they can provide that service.</li>
<li>Authorities, when the law requires it.</li>
</ul>
<p><strong>We do not sell personal information</strong>, and we do not use it to advertise to you.</p>

<h2>Text messages (SMS)</h2>
<p>You may receive texts from a business we serve after you call or message it, or after you agree to receive updates. Message frequency varies. Message and data rates may apply. Reply <strong>STOP</strong> to stop receiving texts and <strong>HELP</strong> for help.</p>
<p><strong>Mobile information will not be shared with third parties or affiliates for marketing or promotional purposes.</strong> Text messaging opt-in data and consent will not be shared with any third parties, except the service providers that deliver the messages.</p>

<h2>Calls and AI</h2>
<p>Calls are answered by an AI assistant. Every call starts by saying so and that the call may be recorded. You can always ask for a person, and the assistant will take a message or forward your call.</p>

<h2>How long we keep it</h2>
<p>We keep call recordings, transcripts and messages only as long as the business we serve needs them to provide the service, and we delete them when that business stops using our service, unless the law requires us to keep them longer.</p>

<h2>Security</h2>
<p>We use established providers that encrypt data in transit, limit who can access information, and never collect card numbers over the phone.</p>

<h2>Your choices</h2>
<p>You can ask us to show you, correct or delete your information by emailing {MAIL}. If you're a customer of a business we serve, we'll work with that business to handle your request.</p>

<h2>Children</h2>
<p>Our service is for businesses and is not directed to children under 13.</p>

<h2>Changes</h2>
<p>If we change this policy, we'll update this page and the date below.</p>
"""},
    "es": {"slug": "privacidad", "title": "Política de privacidad", "body": f"""
<p>Dude, It's Just AI (“nosotros”) ayuda a pequeños negocios a contestar llamadas, responder textos y dar seguimiento a sus clientes. Esta política explica qué información recopilamos, cómo la usamos y qué opciones tiene usted. Preguntas: {MAIL}.</p>

<h2>A quién aplica</h2>
<ul>
<li><strong>Visitantes y dueños de negocios</strong> que usan este sitio o se comunican con nosotros.</li>
<li><strong>Clientes de los negocios que atendemos</strong>, cuando usted llama o escribe a uno de esos negocios y nuestro sistema contesta por ellos.</li>
</ul>

<h2>Qué recopilamos</h2>
<p><strong>En este sitio:</strong> no usamos cuentas, analíticas, rastreadores de publicidad ni cookies. Su elección de inglés o español se guarda en su propio navegador. Las fuentes se cargan desde Google Fonts y el sitio está alojado en GitHub Pages; ambos reciben su dirección IP e información básica del navegador para mostrar la página. Si nos escribe, recibimos lo que usted nos manda.</p>
<p><strong>Cuando contestamos por un negocio:</strong> su número de teléfono, su nombre, la dirección y los detalles del trabajo que pide, grabaciones y transcripciones de llamadas, y los textos que intercambia con ese negocio.</p>

<h2>Cómo la usamos</h2>
<ul>
<li>Para contestar su llamada o mensaje, agendar su cita y pasarle los detalles al negocio que usted contactó.</li>
<li>Para enviar los seguimientos que ese negocio nos pidió, como recordatorios de estimados, de citas o solicitudes de reseñas.</li>
<li>Para revisar y mejorar cómo funciona el asistente para ese negocio.</li>
<li>Para responder a los dueños de negocios que nos contactan, dar nuestro servicio y cobrarlo.</li>
<li>Para cumplir con la ley.</li>
</ul>

<h2>Con quién la compartimos</h2>
<ul>
<li>El negocio que usted contactó. La relación con el cliente es de ellos, no nuestra.</li>
<li>Proveedores que usamos para dar el servicio (teléfono, mensajes de texto, procesamiento con IA, alojamiento), solo para que puedan dar ese servicio.</li>
<li>Autoridades, cuando la ley lo exige.</li>
</ul>
<p><strong>No vendemos información personal</strong> ni la usamos para mandarle publicidad.</p>

<h2>Mensajes de texto (SMS)</h2>
<p>Puede recibir textos de un negocio que atendemos después de llamarle o escribirle, o después de aceptar recibir avisos. La frecuencia de los mensajes varía. Pueden aplicar tarifas de mensajes y datos. Responda <strong>STOP</strong> para dejar de recibir textos y <strong>HELP</strong> para pedir ayuda.</p>
<p><strong>La información móvil no se compartirá con terceros ni afiliados para fines de mercadeo o promoción.</strong> Los datos y el consentimiento para recibir mensajes de texto no se compartirán con terceros, excepto con los proveedores que entregan los mensajes.</p>

<h2>Llamadas e IA</h2>
<p>Las llamadas las contesta un asistente con IA. Cada llamada empieza diciéndolo y avisando que la llamada puede ser grabada. Usted siempre puede pedir hablar con una persona, y el asistente toma el mensaje o transfiere la llamada.</p>

<h2>Cuánto tiempo la guardamos</h2>
<p>Guardamos grabaciones, transcripciones y mensajes solo mientras el negocio que atendemos los necesite para dar el servicio, y los borramos cuando ese negocio deja de usar nuestro servicio, salvo que la ley nos pida guardarlos más tiempo.</p>

<h2>Seguridad</h2>
<p>Usamos proveedores establecidos que cifran los datos en tránsito, limitamos quién puede ver la información y nunca pedimos números de tarjeta por teléfono.</p>

<h2>Sus opciones</h2>
<p>Puede pedirnos ver, corregir o borrar su información escribiendo a {MAIL}. Si usted es cliente de un negocio que atendemos, trabajaremos con ese negocio para atender su solicitud.</p>

<h2>Menores</h2>
<p>Nuestro servicio es para negocios y no está dirigido a menores de 13 años.</p>

<h2>Cambios</h2>
<p>Si cambiamos esta política, actualizaremos esta página y la fecha de abajo.</p>
"""},
  },
  "terms": {
    "en": {"slug": "terms", "title": "Terms of Service", "body": f"""
<p>These terms apply to businesses that use the services of Dude, It's Just AI (“we”, “us”). By signing up, you agree to them. Questions: {MAIL}.</p>

<h2>The service</h2>
<p>We set up and manage call answering, missed-call text-back, follow-up messages, review requests and related tools for your business, as described in the plan you choose.</p>

<h2>Plans, billing and cancelling</h2>
<ul>
<li>Plans are month-to-month. The monthly fee is billed in advance to a card on file.</li>
<li>The one-time setup fee is due before we start and is not refundable.</li>
<li>You can cancel at any time. Service continues until the end of the month you've paid for, and we don't charge again.</li>
<li>Normal call and message volumes are included. If your volume is far above normal, we'll talk with you before charging anything extra.</li>
</ul>

<h2>The 30-day guarantee</h2>
<p>Every job the system books is listed in your weekly report. If, in your first 30 days, those booked jobs times your average job value don't add up to at least your monthly fee, you don't pay that first monthly fee. The setup fee isn't covered by the guarantee.</p>

<h2>What we ask of you</h2>
<ul>
<li>Give us accurate information about your business, services, hours and service area, and tell us when it changes.</li>
<li>Approve what the assistant says before it goes live.</li>
<li>Only ask us to send marketing texts, such as review requests or offers, to customers who agreed to receive them.</li>
<li>Don't use the service for cold calls, unsolicited texts or anything unlawful.</li>
<li>Your customer relationships and data belong to you.</li>
</ul>

<h2>What AI can and can't do</h2>
<p>The assistant can make mistakes. It never gives binding prices or quotes, it tells every caller it's an AI, and it passes emergencies and unusual requests to you. It is not an emergency service: anyone in danger should call 911. You remain responsible for the work you agree to do and the prices you charge.</p>

<h2>Other services we rely on</h2>
<p>The service runs on phone, messaging and AI providers. Their changes or outages can affect the service. We'll tell you about anything important and work to fix problems quickly.</p>

<h2>Limits of liability</h2>
<p>To the extent the law allows, our total liability to you for any claim is limited to the fees you paid us in the 3 months before the claim, and we are not liable for indirect or lost-profit damages.</p>

<h2>Changes</h2>
<p>If we change these terms, we'll tell you at least 30 days before the change takes effect.</p>
"""},
    "es": {"slug": "terminos", "title": "Términos del servicio", "body": f"""
<p>Estos términos aplican a los negocios que usan los servicios de Dude, It's Just AI (“nosotros”). Al contratar, usted los acepta. Preguntas: {MAIL}.</p>

<h2>El servicio</h2>
<p>Configuramos y manejamos para su negocio el contestador de llamadas, la respuesta por texto a llamadas perdidas, los mensajes de seguimiento, las solicitudes de reseñas y herramientas relacionadas, según el plan que usted elija.</p>

<h2>Planes, cobro y cancelación</h2>
<ul>
<li>Los planes son mes a mes. La mensualidad se cobra por adelantado a una tarjeta registrada.</li>
<li>La instalación es un solo pago que se hace antes de empezar y no se reembolsa.</li>
<li>Puede cancelar cuando quiera. El servicio sigue hasta el final del mes que ya pagó y no le volvemos a cobrar.</li>
<li>Se incluye un volumen normal de llamadas y mensajes. Si su volumen es mucho mayor de lo normal, lo hablamos con usted antes de cobrar algo extra.</li>
</ul>

<h2>La garantía de 30 días</h2>
<p>Cada trabajo que agenda el sistema aparece en su reporte semanal. Si en sus primeros 30 días esos trabajos agendados por el valor promedio de sus trabajos no suman al menos su mensualidad, no paga esa primera mensualidad. La instalación no está cubierta por la garantía.</p>

<h2>Lo que le pedimos</h2>
<ul>
<li>Darnos información correcta de su negocio, servicios, horario y zona de trabajo, y avisarnos cuando cambie.</li>
<li>Aprobar lo que dice el asistente antes de activarlo.</li>
<li>Pedirnos mensajes de mercadeo, como solicitudes de reseñas u ofertas, solo para clientes que aceptaron recibirlos.</li>
<li>No usar el servicio para llamadas en frío, textos no solicitados ni nada ilegal.</li>
<li>La relación con sus clientes y sus datos son de usted.</li>
</ul>

<h2>Lo que la IA puede y no puede hacer</h2>
<p>El asistente puede equivocarse. Nunca da precios ni cotizaciones definitivas, le dice a cada persona que es una IA y le pasa a usted las emergencias y lo inusual. No es un servicio de emergencias: quien esté en peligro debe llamar al 911. Usted sigue siendo responsable del trabajo que acepta y de los precios que cobra.</p>

<h2>Otros servicios de los que dependemos</h2>
<p>El servicio funciona con proveedores de teléfono, mensajes e IA. Sus cambios o fallas pueden afectar el servicio. Le avisaremos de lo importante y trabajaremos para resolver los problemas rápido.</p>

<h2>Límite de responsabilidad</h2>
<p>En la medida que la ley lo permita, nuestra responsabilidad total con usted por cualquier reclamo se limita a lo que nos pagó en los 3 meses anteriores al reclamo, y no respondemos por daños indirectos ni ganancias perdidas.</p>

<h2>Cambios</h2>
<p>Si cambiamos estos términos, le avisaremos al menos 30 días antes de que entren en vigor.</p>
"""},
  },
}

UI = {"en": {"updated": "Last updated", "home": "Home", "menu": "Menu", "back": "Back to home"},
      "es": {"updated": "Última actualización", "home": "Inicio", "menu": "Menú", "back": "Volver al inicio"}}

def page(doc, lang):
    d, other = DOCS[doc][lang], ("es" if lang == "en" else "en")
    od = DOCS[doc][other]
    path = ("es/" if lang == "es" else "") + d["slug"] + "/"
    opath = ("es/" if other == "es" else "") + od["slug"] + "/"
    up = "../" if lang == "en" else "../../"
    home = up if lang == "en" else "../"
    alt_rel = up + opath
    en_href = "./" if lang == "en" else alt_rel
    es_href = "./" if lang == "es" else alt_rel
    en_url, es_url = (BASE + path, BASE + opath) if lang == "en" else (BASE + opath, BASE + path)
    u = UI[lang]
    return f"""<!doctype html>
<html lang="{lang}" data-alt="{alt_rel}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{d['title']} | Dude, It's Just AI</title>
  <meta name="description" content="{d['title']} for Dude, It's Just AI.">
  <link rel="canonical" href="{BASE + path}">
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
  <meta name="theme-color" content="#235347">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{up}styles.css">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='%23235347'/><path d='M11 9v14h4a7 7 0 0 0 0-14z' stroke='%23f6f1e7' stroke-width='3' fill='none' stroke-linejoin='round'/></svg>">
</head>
<body>
<header class="site-header">
  <div class="wrap nav">
    <a href="{home}" class="brand"><span class="brand-mark" aria-hidden="true">D</span><span>Dude, It's Just AI</span></a>
    <div class="lang-switch" role="group" aria-label="Language / Idioma">
      <a href="{en_href}" hreflang="en" lang="en"{' aria-current="page"' if lang == 'en' else ''}>EN</a>
      <a href="{es_href}" hreflang="es" lang="es"{' aria-current="page"' if lang == 'es' else ''}>ES</a>
    </div>
  </div>
</header>
<main class="section legal">
  <div class="wrap narrow">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="{home}">{u['home']}</a> <span aria-hidden="true">›</span> <span aria-current="page">{d['title']}</span></nav>
    <h1>{d['title']}</h1>
    <p class="fine-print">{u['updated']}: {UPDATED[lang]}</p>
{d['body'].strip()}
    <p><a href="{home}">← {u['back']}</a></p>
  </div>
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <p><strong>Dude, It's Just AI</strong> · {MAIL}</p>
    <p>© 2026 Dude, It's Just AI</p>
  </div>
</footer>
<script>
document.querySelectorAll(".lang-switch a").forEach(function (a) {{ a.addEventListener("click", function () {{
  try {{ localStorage.setItem("msai-lang", a.getAttribute("hreflang")); }} catch (e) {{}}
}}); }});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    for doc in DOCS:
        for lang in ("en", "es"):
            d = os.path.join(ROOT, "es" if lang == "es" else "", DOCS[doc][lang]["slug"])
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "index.html"), "w") as f:
                f.write(page(doc, lang))
            print("wrote", os.path.relpath(d, ROOT) + "/")
