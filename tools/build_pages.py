"""Build the industry landing pages in English and Spanish.

Run from the repo root:  python3 tools/build_pages.py
Writes hvac/, plumbing/, roofing/ and es/hvac/, es/plomeria/, es/techos/.
Edit the text below, then re-run. The home pages (index.html, es/index.html) are edited by hand.
"""
import json, os, html
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://dudeitsjustai.com/"
EMAIL = "caiatrid@gmail.com"
e = html.escape

# ---------------------------------------------------------------- interface text
UI = {
  "en": {
    "locale": "en_US", "og_image": "og-image.png",
    "nav": ["Industries", "Calculator", "Pricing", "Questions", "Free missed-call check"], "menu": "Menu",
    "home": "Home", "cta1": "See what missed calls cost you", "cta2": "Get a free missed-call check",
    "call_title": "What a call sounds like", "ai": "AI assistant", "caller": "Caller",
    "call_note": "An example call. Your assistant uses your company name, services and rules.",
    "stats": ["of calls to home-service businesses go unanswered, depending on the study", "of callers sent to voicemail actually leave a message",
              "of home-service owners reply to new leads within an hour"],
    "stats_label": "Why missed calls matter",
    "does_h2": "What your AI answering service does",
    "disclose": "Every call starts by saying it's an AI assistant and that the call may be recorded. Callers can always ask for a person.",
    "calc_h2": "What are missed calls costing your {b} business?",
    "calc_intro": "Put in your own numbers. We start with cautious defaults for a typical {b} company.",
    "your_calls": "Your calls", "calls": "Calls from potential customers per week",
    "missed": "Share of calls that go unanswered", "missed_hint": "Studies put it between 14% and 27%. Count after-hours and busy times.",
    "recover": "How many of those we could win back", "recover_hint": "Not every caller waits. Half is a cautious guess.",
    "your_time": "Your time", "hours": "Hours saved per week",
    "hours_hint": 'Phone tag, reminders and follow-ups. The <a href="{home}#time-calc">time calculator</a> can help.',
    "wage": "Cost of an hour of that time", "wage_hint": "Pay plus taxes. Your own time counts too.",
    "cost": "The cost", "fee": "Monthly fee", "setup": "One-time setup",
    "res_label": "You could come out ahead by about", "res_sub": "in the first year",
    "res": ["Jobs won back per month", "Value of those jobs (year)", "Value of time saved (year)",
            "Monthly fee (12 months)", "Setup", "Pays for itself in"],
    "res_note": "An estimate, not a promise. In your free missed-call check we'll use your real call numbers instead.",
    "price_h2": "Simple, honest pricing",
    "price_text": "Three plans from <strong>$147/month</strong>. Month-to-month, no long contracts. If the jobs it books don't cover the monthly fee in the first 30 days, you don't pay it. <strong>Founding customers:</strong> $297 setup on any plan.",
    "compare": "Compare plans", "faq_h2": "Questions from {b} business owners", "more_faq": "More common questions",
    "contact_h2": "Free missed-call &amp; follow-up audit",
    "contact_text": "We'll call your business after hours and ask for an estimate online, just like a new customer would, time how long it takes to hear back, and send you a short video of what we found. Free, whether or not you work with us.",
    "contact_btn": "Get my free audit", "subject": "Free missed-call audit", "or_email": "Or email",
    "footer": "Phone and text help for", "sources": ["CallRail 2025 benchmark of 1.1 million leads (14%); Invoca home-services call data (27%).", "Invoca, home-services call data.", "Jobber survey of 1,050 home service business owners, December 2025."],
    "service_name": "AI answering service for {s} businesses", "service_type": "AI answering service",
  },
  "es": {
    "locale": "es_US", "og_image": "og-image-es.png",
    "nav": ["Industrias", "Calculadora", "Precios", "Preguntas", "Revisión gratis"], "menu": "Menú",
    "home": "Inicio", "cta1": "Vea cuánto le cuestan las llamadas perdidas", "cta2": "Pida una revisión gratis",
    "call_title": "Así suena una llamada", "ai": "Asistente con IA", "caller": "Cliente",
    "call_note": "Una llamada de ejemplo. Su asistente usa el nombre, los servicios y las reglas de su empresa.",
    "stats": ["de las llamadas a negocios de servicios para el hogar no se contestan, según el estudio", "de quienes caen al buzón de voz dejan un mensaje",
              "de los dueños de servicios para el hogar responden a clientes nuevos en menos de una hora"],
    "stats_label": "Por qué importan las llamadas perdidas",
    "does_h2": "Lo que hace su recepcionista con IA",
    "disclose": "Cada llamada empieza diciendo que es un asistente con IA y que la llamada puede ser grabada. Quien llama siempre puede pedir hablar con una persona.",
    "calc_h2": "¿Cuánto le cuestan las llamadas perdidas a su negocio de {b}?",
    "calc_intro": "Ponga sus propios números. Empezamos con valores prudentes para una empresa típica de {b}.",
    "your_calls": "Sus llamadas", "calls": "Llamadas de posibles clientes por semana",
    "missed": "Parte de las llamadas que no se contestan", "missed_hint": "Los estudios lo ponen entre 14% y 27%. Cuente las de fuera de horario y horas pico.",
    "recover": "Cuántas de esas podríamos recuperar", "recover_hint": "No todos esperan. La mitad es un cálculo prudente.",
    "your_time": "Su tiempo", "hours": "Horas ahorradas por semana",
    "hours_hint": 'Llamadas, recordatorios y seguimientos. La <a href="{home}#time-calc">calculadora de tiempo</a> le puede ayudar.',
    "wage": "Costo de una hora de ese tiempo", "wage_hint": "Sueldo más impuestos. Su propio tiempo también cuenta.",
    "cost": "El costo", "fee": "Mensualidad", "setup": "Instalación (un solo pago)",
    "res_label": "Podría salir ganando cerca de", "res_sub": "en el primer año",
    "res": ["Trabajos recuperados al mes", "Valor de esos trabajos (año)", "Valor del tiempo ahorrado (año)",
            "Mensualidad (12 meses)", "Instalación", "Se paga solo en"],
    "res_note": "Es un cálculo, no una promesa. En su revisión gratis usaremos sus números reales de llamadas.",
    "price_h2": "Precios sencillos y honestos",
    "price_text": "Tres planes desde <strong>$147/mes</strong>. Mes a mes, sin contratos largos. Si los trabajos que agenda no cubren la mensualidad en los primeros 30 días, no la paga. <strong>Clientes fundadores:</strong> instalación de $297 en cualquier plan.",
    "compare": "Comparar planes", "faq_h2": "Preguntas de dueños de negocios de {b}", "more_faq": "Más preguntas frecuentes",
    "contact_h2": "Revisión gratis de llamadas y seguimiento",
    "contact_text": "Llamamos a su negocio fuera de horario y pedimos un estimado en línea, como lo haría un cliente nuevo, medimos cuánto tardan en responder y le mandamos un video corto de lo que encontramos. Gratis, trabaje o no con nosotros.",
    "contact_btn": "Quiero mi revisión gratis", "subject": "Revisión gratis de llamadas", "or_email": "O escriba a",
    "footer": "Ayuda con llamadas y textos para", "sources": ["Estudio CallRail 2025 de 1.1 millones de clientes potenciales (14%); datos de llamadas de Invoca para servicios del hogar (27%).", "Invoca, datos de llamadas de servicios para el hogar.", "Encuesta de Jobber a 1,050 dueños de negocios de servicios para el hogar, diciembre de 2025."],
    "service_name": "Recepcionista con IA para negocios de {s}", "service_type": "Recepcionista con IA",
  },
}

# ---------------------------------------------------------------- page content
# Each industry has an English and a Spanish version. "slug" is the folder name.
PAGES = [
  {
    "calls": 50, "missed": 20, "book": 25, "job": 450, "recover": 50,
    "en": {
      "slug": "hvac", "short": "HVAC", "in_text": "HVAC",
      "title": "AI Answering Service for HVAC Companies | Dude, It's Just AI",
      "desc": "AI answering service for HVAC companies. No-heat and no-AC calls answered 24/7, missed calls texted back in a minute, service calls booked for you.",
      "og_title": "AI answering for HVAC companies: never miss a no-heat call",
      "eyebrow": "For heating & air conditioning companies",
      "h1": "When the AC dies at 9 p.m., your phone should still answer.",
      "lead": "Heat waves and cold snaps bring a flood of calls exactly when your techs are busiest. Our AI answering service picks up every one, sorts emergencies from tune-ups, and books the job, so the customer doesn't call the next HVAC company on Google.",
      "pains_h2": "Where HVAC companies lose jobs",
      "pains": [
        ("Peak-season overload", "On the first hot week of summer the phone rings more than the office can handle. Calls that hit voicemail usually end up with a competitor."),
        ("After-hours emergencies", "No heat, no cooling, water leaking from the air handler. These are your highest-value calls, and they rarely come during office hours."),
        ("Tune-ups that slip", "Maintenance reminders and plan renewals get forgotten when everyone is busy, and the slow season ends up emptier than it should be."),
      ],
      "does": [
        "Answers every call 24/7, in English or Spanish, and asks about the system, the problem and the address",
        "Sends true emergencies (no heat, no cooling in extreme weather) straight to your on-call tech",
        "If a caller smells gas, tells them to leave the house and call the gas company or 911 first, then alerts you",
        "Books tune-ups and estimates into your calendar or job software",
        "Texts back every missed call within a minute",
        "Follows up on every replacement estimate on day 1, 3, 7 and 21",
        "Sends seasonal tune-up and maintenance-plan reminders",
      ],
      "call": [
        ("ai", "Thanks for calling Acme Heating & Air. I'm the company's AI assistant, and this call may be recorded. How can I help?"),
        ("caller", "Our AC stopped working and it's 95 degrees in the house."),
        ("ai", "I'm sorry, that's miserable. Is anyone in the home elderly, an infant, or unwell in the heat?"),
        ("caller", "My mom is 82."),
        ("ai", "Thank you. I'm marking this urgent and texting our on-call technician now. Can I confirm your address?"),
      ],
      "book_label": "Of those missed callers, how many would have booked",
      "book_hint": "Some were just asking a question. Be honest.",
      "job_label": "Average value of a service call or repair",
      "faqs": [
        ("Can it tell a real emergency from a routine call?", "Yes. You decide what counts as an emergency: no heat below a certain temperature, no cooling with elderly people at home, water leaks, and so on. Those go straight to your on-call phone. Everything else is booked for the next open slot."),
        ("Does it work with my scheduling software?", "It can book into most calendars and popular field-service software. On the free call we'll check yours. If it can't connect directly, it texts you the booking details instantly so nothing is lost."),
        ("What happens in a heat wave when 20 people call at once?", "It answers them all at the same time. Nobody gets a busy signal or voicemail, and you see every request in one list."),
      ],
    },
    "es": {
      "slug": "hvac", "short": "HVAC", "in_text": "HVAC",
      "title": "Recepcionista con IA para empresas de HVAC | Dude, It's Just AI",
      "desc": "Recepcionista con IA para empresas de HVAC. Llamadas sin calefacción o sin aire contestadas 24/7, respuesta por texto en un minuto y servicios agendados.",
      "og_title": "Recepcionista con IA para HVAC: no pierda ni una llamada de emergencia",
      "eyebrow": "Para empresas de calefacción y aire acondicionado",
      "h1": "Si el aire se descompone a las 9 p. m., su teléfono debe seguir contestando.",
      "lead": "Las olas de calor y de frío traen una avalancha de llamadas justo cuando sus técnicos están más ocupados. Nuestra recepcionista con IA contesta cada una, separa las emergencias del mantenimiento y agenda el trabajo, para que el cliente no llame a la siguiente empresa de HVAC en Google.",
      "pains_h2": "Dónde pierden trabajos las empresas de HVAC",
      "pains": [
        ("Temporada alta", "En la primera semana de calor el teléfono suena más de lo que la oficina puede atender. Las llamadas que caen al buzón de voz casi siempre terminan con la competencia."),
        ("Emergencias fuera de horario", "Sin calefacción, sin aire, agua goteando de la unidad. Son sus llamadas más valiosas, y casi nunca llegan en horario de oficina."),
        ("Mantenimientos que se olvidan", "Los recordatorios de mantenimiento y las renovaciones de planes se olvidan cuando todos están ocupados, y la temporada baja queda más vacía de lo necesario."),
      ],
      "does": [
        "Contesta cada llamada 24/7, en inglés o en español, y pregunta por el equipo, el problema y la dirección",
        "Envía las verdaderas emergencias (sin calefacción, sin aire en clima extremo) directo a su técnico de guardia",
        "Si alguien huele a gas, le dice que salga de la casa y llame primero a la compañía de gas o al 911, y luego le avisa a usted",
        "Agenda mantenimientos y estimados en su calendario o programa de trabajo",
        "Responde por texto cada llamada perdida en menos de un minuto",
        "Da seguimiento a cada estimado de reemplazo el día 1, 3, 7 y 21",
        "Envía recordatorios de mantenimiento de temporada y de renovación de planes",
      ],
      "call": [
        ("ai", "Gracias por llamar a Acme Heating & Air. Soy el asistente con IA de la empresa, y esta llamada puede ser grabada. ¿En qué le puedo ayudar?"),
        ("caller", "Se nos descompuso el aire y en la casa hace 95 grados."),
        ("ai", "Lo siento mucho, eso es muy pesado. ¿Hay alguien en casa de edad avanzada, un bebé o alguien enfermo por el calor?"),
        ("caller", "Mi mamá tiene 82 años."),
        ("ai", "Gracias. Lo marco como urgente y le mando un texto a nuestro técnico de guardia ahora mismo. ¿Me confirma su dirección?"),
      ],
      "book_label": "De esas llamadas perdidas, cuántas habrían agendado",
      "book_hint": "Algunos solo tenían una pregunta. Sea honesto.",
      "job_label": "Valor promedio de un servicio o reparación",
      "faqs": [
        ("¿Puede distinguir una emergencia real de una llamada de rutina?", "Sí. Usted decide qué es una emergencia: sin calefacción por debajo de cierta temperatura, sin aire con personas mayores en casa, fugas de agua, etc. Esas van directo a su teléfono de guardia. Todo lo demás se agenda en el siguiente espacio libre."),
        ("¿Funciona con mi programa de citas?", "Puede agendar en la mayoría de los calendarios y programas de servicio populares. En la llamada gratis revisamos el suyo. Si no se puede conectar directo, le manda por texto los detalles al instante para que no se pierda nada."),
        ("¿Qué pasa en una ola de calor cuando llaman 20 personas a la vez?", "Las contesta a todas al mismo tiempo. Nadie recibe tono de ocupado ni buzón de voz, y usted ve todas las solicitudes en una sola lista."),
      ],
    },
  },
  {
    "calls": 35, "missed": 20, "book": 25, "job": 350, "recover": 50,
    "en": {
      "slug": "plumbing", "short": "Plumbing", "in_text": "plumbing",
      "title": "AI Answering Service for Plumbers | Dude, It's Just AI",
      "desc": "AI answering service for plumbers. Emergency calls answered 24/7, missed calls texted back in a minute, jobs booked while you're under the sink.",
      "og_title": "AI answering for plumbers: catch every emergency call",
      "eyebrow": "For plumbing companies & owner-operators",
      "h1": "Burst pipes don't wait for business hours. Neither should your phone.",
      "lead": "When water is coming through the ceiling, people call the first plumber who picks up. Our AI answering service makes sure that's you, day, night or weekend, and books the routine jobs too.",
      "pains_h2": "Where plumbers lose jobs",
      "pains": [
        ("You're under a sink when it rings", "If you run the truck yourself, you can't answer mid-job. Most callers won't leave a voicemail. They just call the next plumber."),
        ("Emergencies after hours", "Burst pipes, sewer backups and no hot water happen at night and on weekends, and they're the jobs customers pay the most for."),
        ("Quotes that go quiet", "Water heater and repipe quotes often get no answer. A friendly follow-up text a few days later wins back a share of them."),
      ],
      "does": [
        "Answers every call 24/7, in English or Spanish, and asks what's wrong, where, and how urgent it is",
        "Sends emergencies (active leaks, sewer backups) straight to your phone",
        "Reminds callers with an active leak to turn off the main water valve if they can",
        "Books drain cleaning, water heater estimates and other routine jobs",
        "Texts back every missed call within a minute",
        "Follows up on open quotes and asks happy customers for a review",
      ],
      "call": [
        ("ai", "Thanks for calling Acme Plumbing. I'm the company's AI assistant, and this call may be recorded. What's going on?"),
        ("caller", "There's water coming out from under my kitchen sink and it won't stop."),
        ("ai", "Okay, let's get that handled. If you can, turn the small valves under the sink clockwise to shut the water off. I'm sending this to our plumber as an emergency right now."),
        ("caller", "Okay, I turned them. It slowed down."),
        ("ai", "Great job. What's the address? Someone will call you back within 15 minutes."),
      ],
      "book_label": "Of those missed callers, how many would have booked",
      "book_hint": "Some were just asking a question. Be honest.",
      "job_label": "Average value of a job",
      "faqs": [
        ("I'm a one-truck operation. Is this worth it for me?", "Often it's worth the most for you, because there's nobody else to answer the phone. One emergency job a month that you would have missed usually covers the cost. The calculator above shows your numbers."),
        ("Will it give prices over the phone?", "Only what you tell it to, like your standard service call fee. It never makes binding quotes. Anything that needs a real estimate gets booked for you or your tech."),
        ("Can it reach me only for real emergencies?", "Yes. You choose what's urgent enough to text or call you right away. Everything else waits in a booking list you check when you're ready."),
      ],
    },
    "es": {
      "slug": "plomeria", "short": "Plomería", "in_text": "plomería",
      "title": "Recepcionista con IA para plomeros | Dude, It's Just AI",
      "desc": "Recepcionista con IA para plomeros. Emergencias contestadas 24/7, respuesta por texto a llamadas perdidas en un minuto y trabajos agendados por usted.",
      "og_title": "Recepcionista con IA para plomeros: no pierda ni una emergencia",
      "eyebrow": "Para empresas de plomería y plomeros independientes",
      "h1": "Las tuberías rotas no esperan al horario de oficina. Su teléfono tampoco debería.",
      "lead": "Cuando el agua está saliendo por el techo, la gente llama al primer plomero que contesta. Nuestra recepcionista con IA se asegura de que sea usted, de día, de noche o en fin de semana, y también agenda los trabajos de rutina.",
      "pains_h2": "Dónde pierden trabajos los plomeros",
      "pains": [
        ("Está debajo de un lavabo cuando suena", "Si usted mismo maneja la camioneta, no puede contestar a mitad de un trabajo. Casi nadie deja mensaje; simplemente llaman al siguiente plomero."),
        ("Emergencias fuera de horario", "Tuberías rotas, drenajes tapados y falta de agua caliente pasan de noche y en fin de semana, y son los trabajos por los que los clientes más pagan."),
        ("Estimados sin respuesta", "Muchos estimados de calentadores y cambios de tubería se quedan sin respuesta. Un texto amable de seguimiento unos días después recupera una parte."),
      ],
      "does": [
        "Contesta cada llamada 24/7, en inglés o en español, y pregunta qué pasa, dónde y qué tan urgente es",
        "Envía las emergencias (fugas activas, drenajes que se regresan) directo a su teléfono",
        "Recuerda a quien tiene una fuga activa que cierre la llave principal del agua si puede",
        "Agenda destapes de drenaje, estimados de calentadores y otros trabajos de rutina",
        "Responde por texto cada llamada perdida en menos de un minuto",
        "Da seguimiento a estimados pendientes y pide reseñas a clientes contentos",
      ],
      "call": [
        ("ai", "Gracias por llamar a Acme Plumbing. Soy el asistente con IA de la empresa, y esta llamada puede ser grabada. ¿Qué está pasando?"),
        ("caller", "Está saliendo agua debajo del fregadero de la cocina y no para."),
        ("ai", "Muy bien, vamos a resolverlo. Si puede, gire las llavecitas debajo del fregadero hacia la derecha para cerrar el agua. Le estoy enviando esto a nuestro plomero como emergencia ahora mismo."),
        ("caller", "Listo, ya las cerré. Ya salió menos."),
        ("ai", "Muy bien hecho. ¿Cuál es la dirección? Alguien le regresará la llamada en menos de 15 minutos."),
      ],
      "book_label": "De esas llamadas perdidas, cuántas habrían agendado",
      "book_hint": "Algunos solo tenían una pregunta. Sea honesto.",
      "job_label": "Valor promedio de un trabajo",
      "faqs": [
        ("Trabajo solo con una camioneta. ¿Me conviene?", "Muchas veces es a quien más le conviene, porque no hay nadie más que conteste el teléfono. Una emergencia al mes que habría perdido normalmente cubre el costo. La calculadora de arriba muestra sus números."),
        ("¿Va a dar precios por teléfono?", "Solo lo que usted le indique, como su tarifa normal de visita. Nunca da precios definitivos. Todo lo que necesita un estimado real se agenda para usted o su técnico."),
        ("¿Puede avisarme solo en emergencias reales?", "Sí. Usted decide qué es lo bastante urgente para mandarle un texto o llamarle de inmediato. Todo lo demás espera en una lista que usted revisa cuando pueda."),
      ],
    },
  },
  {
    "calls": 25, "missed": 25, "book": 5, "job": 6000, "recover": 50,
    "en": {
      "slug": "roofing", "short": "Roofing", "in_text": "roofing",
      "title": "AI Answering Service for Roofers | Dude, It's Just AI",
      "desc": "AI answering service for roofing companies. Storm-surge calls answered 24/7, missed calls texted back in a minute, inspections booked for you.",
      "og_title": "AI answering for roofers: catch every storm call",
      "eyebrow": "For roofing & storm restoration companies",
      "h1": "After a storm, the phones explode. Catch every call.",
      "lead": "Hail and high winds bring weeks of calls in a few days. Our AI answering service picks up every one, collects the address and damage details, and books inspections, while your crews are up on roofs.",
      "pains_h2": "Where roofers lose jobs",
      "pains": [
        ("Storm surges", "After a big storm, call volume can jump overnight. Every unanswered call is a homeowner who will sign with whoever calls back first."),
        ("Missed inspections", "Inspections booked by phone and never confirmed turn into wasted trips. Automatic reminders keep homeowners home."),
        ("Long decisions", "Roof replacements take weeks to decide, often waiting on insurance. Steady, polite follow-up keeps you top of mind until they're ready."),
      ],
      "does": [
        "Answers every call 24/7, in English or Spanish, even when 50 people call the morning after a storm",
        "Collects the address, type of damage and whether there's an insurance claim",
        "Sends active leaks straight to your phone",
        "Books inspections into your calendar and sends reminders",
        "Texts back every missed call within a minute",
        "Follows up on estimates and asks finished customers for a review",
      ],
      "call": [
        ("ai", "Thanks for calling Acme Roofing. I'm the company's AI assistant, and this call may be recorded. How can I help?"),
        ("caller", "The hail last night took shingles off my roof. I think I need someone to look at it."),
        ("ai", "I can set that up. Is water coming into the house right now?"),
        ("caller", "No, not yet."),
        ("ai", "Good. Have you opened an insurance claim? Either way, I have inspection times tomorrow at 10 a.m. or 2 p.m. Which works better?"),
      ],
      "book_label": "Of those missed callers, how many would have become a signed job",
      "book_hint": "Many callers want an inspection but won't sign. Keep this low.",
      "job_label": "Average value of a signed job",
      "faqs": [
        ("Can it handle a sudden storm surge?", "Yes. It answers many calls at the same time, so a storm that brings 50 calls in a morning doesn't mean 40 voicemails. You get one clear list of inspection requests."),
        ("Can it ask about insurance claims?", "Yes. It can ask whether the homeowner has filed a claim and note their insurance company, so you know what you're walking into. It doesn't give insurance or legal advice."),
        ("We're seasonal. Can I pause it?", "Yes. Plans are month-to-month, and many roofers keep a basic plan in the slow season so storm calls are never missed."),
      ],
    },
    "es": {
      "slug": "techos", "short": "Techos", "in_text": "techos",
      "title": "Recepcionista con IA para empresas de techos | Dude, It's Just AI",
      "desc": "Recepcionista con IA para empresas de techos (roofing). Llamadas de tormenta contestadas 24/7, respuesta por texto en un minuto e inspecciones agendadas.",
      "og_title": "Recepcionista con IA para techos: no pierda ni una llamada de tormenta",
      "eyebrow": "Para empresas de techos (roofing) y restauración por tormentas",
      "h1": "Después de una tormenta, los teléfonos no paran. Conteste cada llamada.",
      "lead": "El granizo y los vientos fuertes traen semanas de llamadas en pocos días. Nuestra recepcionista con IA contesta cada una, toma la dirección y los detalles del daño, y agenda inspecciones mientras sus cuadrillas están arriba de los techos.",
      "pains_h2": "Dónde pierden trabajos las empresas de techos",
      "pains": [
        ("Avalanchas por tormenta", "Después de una tormenta fuerte, las llamadas pueden multiplicarse de un día para otro. Cada llamada sin contestar es un dueño de casa que firmará con quien le regrese la llamada primero."),
        ("Inspecciones perdidas", "Las inspecciones agendadas por teléfono y nunca confirmadas se vuelven viajes perdidos. Los recordatorios automáticos hacen que el cliente esté en casa."),
        ("Decisiones largas", "Cambiar un techo toma semanas de decisión, muchas veces esperando al seguro. Un seguimiento constante y amable lo mantiene presente hasta que estén listos."),
      ],
      "does": [
        "Contesta cada llamada 24/7, en inglés o en español, aunque llamen 50 personas la mañana después de una tormenta",
        "Toma la dirección, el tipo de daño y si hay un reclamo al seguro",
        "Envía las goteras activas directo a su teléfono",
        "Agenda inspecciones en su calendario y manda recordatorios",
        "Responde por texto cada llamada perdida en menos de un minuto",
        "Da seguimiento a estimados y pide reseñas a clientes con trabajos terminados",
      ],
      "call": [
        ("ai", "Gracias por llamar a Acme Roofing. Soy el asistente con IA de la empresa, y esta llamada puede ser grabada. ¿En qué le puedo ayudar?"),
        ("caller", "El granizo de anoche me arrancó tejas del techo. Creo que necesito que alguien lo revise."),
        ("ai", "Con gusto lo agendo. ¿Está entrando agua a la casa en este momento?"),
        ("caller", "No, todavía no."),
        ("ai", "Qué bueno. ¿Ya abrió un reclamo con su seguro? De cualquier forma, tengo inspecciones mañana a las 10 a. m. o a las 2 p. m. ¿Cuál le acomoda mejor?"),
      ],
      "book_label": "De esas llamadas perdidas, cuántas se habrían vuelto un trabajo firmado",
      "book_hint": "Muchos quieren una inspección pero no firman. Mantenga este número bajo.",
      "job_label": "Valor promedio de un trabajo firmado",
      "faqs": [
        ("¿Aguanta una avalancha de llamadas por tormenta?", "Sí. Contesta muchas llamadas al mismo tiempo, así que una tormenta que trae 50 llamadas en una mañana no se convierte en 40 mensajes de voz. Usted recibe una lista clara de solicitudes de inspección."),
        ("¿Puede preguntar por reclamos al seguro?", "Sí. Puede preguntar si el dueño ya presentó un reclamo y anotar su compañía de seguros, para que usted sepa a qué va. No da asesoría de seguros ni legal."),
        ("Trabajamos por temporada. ¿Lo puedo pausar?", "Sí. Los planes son mes a mes, y muchas empresas de techos mantienen un plan básico en temporada baja para no perder llamadas de tormenta."),
      ],
    },
  },
  {
    "calls": 40, "missed": 15, "book": 30, "job": 400, "recover": 50,
    "en": {
      "slug": "auto-repair", "short": "Auto repair", "in_text": "auto repair",
      "title": "Auto Repair Follow-Up & AI Answering | Dude, It's Just AI",
      "desc": "Follow up on every declined repair, answer “is my car ready?” calls and text customers in English or Spanish, so your advisor can sell.",
      "og_title": "Auto repair shops: win back the work customers put off",
      "eyebrow": "For independent auto repair shops",
      "h1": "Half your customers are putting off work. Don't let them forget you.",
      "lead": "We follow up on every declined repair at 30, 60 and 90 days, answer the “is my car ready?” calls, and text customers in English or Spanish, so your service advisor can spend the day selling instead of on the phone.",
      "pains_h2": "Where auto shops lose money",
      "pains": [
        ("Declined work nobody follows up", "Brakes, belts and fluid services get a “not today” at the counter, and then nobody calls back. That work goes to whoever reminds them first."),
        ("An advisor buried in status calls", "Every “is it ready?” call pulls your advisor away from the customer in front of them, and you can't hire another one."),
        ("Missed calls from new customers", "When the front desk is busy, new customers get voicemail and call the next shop on Google."),
      ],
      "does": [
        "Texts every declined repair at 30, 60 and 90 days, in the customer's language",
        "Answers “is my car ready?” calls and sends status texts with photos",
        "Answers and books new customers when the front desk is busy, in English or Spanish",
        "Never quotes prices, only books appointments and passes questions to your advisor",
        "Sends service-due reminders and asks happy customers for a review",
      ],
      "call": [
        ("ai", "Thanks for calling Acme Auto Repair. I'm the shop's AI assistant, and this call may be recorded. How can I help?"),
        ("caller", "Hi, I dropped off a silver Camry this morning. Is it ready?"),
        ("ai", "Let me check. Can I have the last name on the work order?"),
        ("caller", "Lopez."),
        ("ai", "Thanks, Ms. Lopez. It's on the lift now and should be ready by 4 p.m. I'll text you as soon as it's done. Anything else?"),
      ],
      "book_label": "Of those missed callers, how many would have booked",
      "book_hint": "Some were just asking a question. Be honest.",
      "job_label": "Average repair order",
      "faqs": [
        ("Does it work with my shop software?", "We work alongside Tekmetric, Shopmonkey, Mitchell 1 and other shop systems, and many already have texting built in. If yours does, we set up and run the follow-up there. If not, we use our own texting and send you the details. We'll check yours on the free call."),
        ("Won't declined-work texts annoy my customers?", "Three friendly texts over three months, with an easy way to say stop, is about the same as a good advisor calling back. Customers who don't want them reply STOP and never hear from it again."),
        ("Can it tell customers what's wrong with their car?", "It can share what your advisor already wrote on the work order, in plain words and in their language. It doesn't diagnose and never quotes prices. Anything else goes to your advisor."),
      ],
    },
    "es": {
      "slug": "taller-mecanico", "short": "Talleres", "in_text": "taller mecánico",
      "title": "Seguimiento y contestador para talleres | Dude, It's Just AI",
      "desc": "Seguimiento a cada reparación no aprobada, respuesta a “¿ya está mi carro?” y textos en inglés o español, para que su asesor pueda vender.",
      "og_title": "Talleres mecánicos: recupere los trabajos que el cliente dejó para después",
      "eyebrow": "Para talleres mecánicos independientes",
      "h1": "La mitad de sus clientes está posponiendo trabajos. Que no se olviden de usted.",
      "lead": "Le damos seguimiento a cada reparación no aprobada a los 30, 60 y 90 días, contestamos las llamadas de “¿ya está mi carro?” y les mandamos textos a sus clientes en inglés o en español, para que su asesor pase el día vendiendo y no en el teléfono.",
      "pains_h2": "Dónde pierden dinero los talleres",
      "pains": [
        ("Trabajos no aprobados sin seguimiento", "Frenos, bandas y servicios de fluidos reciben un “hoy no” en el mostrador, y luego nadie vuelve a llamar. Ese trabajo se lo lleva quien se los recuerde primero."),
        ("Un asesor atrapado en llamadas", "Cada llamada de “¿ya está?” le quita al asesor tiempo con el cliente que tiene enfrente, y no puede contratar a otro."),
        ("Llamadas perdidas de clientes nuevos", "Cuando la recepción está ocupada, los clientes nuevos caen al buzón de voz y llaman al siguiente taller en Google."),
      ],
      "does": [
        "Manda un texto por cada reparación no aprobada a los 30, 60 y 90 días, en el idioma del cliente",
        "Contesta las llamadas de “¿ya está mi carro?” y manda textos de avance con fotos",
        "Contesta y agenda clientes nuevos cuando la recepción está ocupada, en inglés o en español",
        "Nunca da precios: solo agenda citas y le pasa las preguntas a su asesor",
        "Manda recordatorios de servicio y pide reseñas a los clientes contentos",
      ],
      "call": [
        ("ai", "Gracias por llamar a Acme Auto Repair. Soy el asistente con IA del taller, y esta llamada puede ser grabada. ¿En qué le puedo ayudar?"),
        ("caller", "Hola, dejé un Camry plateado esta mañana. ¿Ya está listo?"),
        ("ai", "Déjeme revisar. ¿Me da el apellido de la orden de trabajo?"),
        ("caller", "López."),
        ("ai", "Gracias, señora López. Está en el elevador y debe estar listo a las 4 p. m. Le mando un texto en cuanto esté. ¿Algo más?"),
      ],
      "book_label": "De esas llamadas perdidas, cuántas habrían agendado",
      "book_hint": "Algunos solo tenían una pregunta. Sea honesto.",
      "job_label": "Valor promedio de una orden de reparación",
      "faqs": [
        ("¿Funciona con el programa de mi taller?", "Trabajamos junto con Tekmetric, Shopmonkey, Mitchell 1 y otros sistemas, y muchos ya traen mensajes de texto. Si el suyo los tiene, configuramos y manejamos el seguimiento ahí. Si no, usamos nuestro propio sistema de textos y le mandamos los detalles. Lo revisamos en la llamada gratis."),
        ("¿No les van a molestar los textos a mis clientes?", "Tres textos amables en tres meses, con una forma fácil de pedir que paren, es lo mismo que un buen asesor que vuelve a llamar. Quien no los quiera responde STOP y no vuelve a recibir nada."),
        ("¿Puede decirle al cliente qué tiene su carro?", "Puede compartir lo que su asesor ya escribió en la orden de trabajo, en palabras sencillas y en su idioma. No diagnostica y nunca da precios. Todo lo demás pasa a su asesor."),
      ],
    },
  },
]

# ---------------------------------------------------------------- template
def url(lang, slug):
    return f"{BASE}{'es/' if lang == 'es' else ''}{slug}/"

def page(p, lang):
    c, u, other = p[lang], UI[lang], ("es" if lang == "en" else "en")
    up = "../" if lang == "en" else "../../"          # path to site root
    home = up if lang == "en" else "../"               # this language's home page
    self_url, other_url = url(lang, c["slug"]), url(other, p[other]["slug"])
    alt_rel = (f"../es/{p['es']['slug']}/" if lang == "en" else f"../../{p['en']['slug']}/")
    en_rel = "./" if lang == "en" else alt_rel
    es_rel = "./" if lang == "es" else alt_rel

    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": self_url + "#service", "name": u["service_name"].format(s=c["in_text"]),
         "serviceType": u["service_type"], "url": self_url, "description": c["desc"], "inLanguage": lang,
         "provider": {"@id": BASE + "#business"}, "areaServed": {"@type": "Country", "name": "United States"},
         "availableLanguage": ["English", "Spanish"],
         "offers": [{"@type": "Offer", "price": "297", "priceCurrency": "USD"}, {"@type": "Offer", "price": "497", "priceCurrency": "USD"}]},
        {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faqs"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": u["home"], "item": BASE + ("es/" if lang == "es" else "")},
            {"@type": "ListItem", "position": 2, "name": c["short"], "item": self_url}]},
    ]}

    pains = "\n".join(f"        <li><h3>{e(t)}</h3><p>{e(d)}</p></li>" for t, d in c["pains"])
    does = "\n".join(f"          <li>{e(x)}</li>" for x in c["does"])
    call = "\n".join(f'          <div class="bubble bubble-{w}"><span class="bubble-who">{u["ai"] if w == "ai" else u["caller"]}</span>{e(t)}</div>' for w, t in c["call"])
    faqs = "\n".join(f'      <details class="faq">\n        <summary>{e(q)}</summary>\n        <p>{e(a)}</p>\n      </details>' for q, a in c["faqs"])
    others = " · ".join(f'<a href="../{q[lang]["slug"]}/">{e(q[lang]["short"])}</a>' for q in PAGES)
    stats = "\n".join(f'      <div class="big-stat"><strong>{n}</strong><span>{e(t)}<sup><a href="#sources">{s}</a></sup></span></div>'
                      for n, t, s in zip(["14–27%", "&lt; 3%", "20%"], u["stats"], [1, 2, 3]))
    legal = (f'<a href="{home}privacy/">Privacy</a> · <a href="{home}terms/">Terms</a>' if lang == "en"
             else f'<a href="{home}privacidad/">Privacidad</a> · <a href="{home}terminos/">Términos</a>')
    srcs = "\n".join(f"      <li>{e(s)}</li>" for s in u["sources"])
    res = u["res"]
    detect = ('    if (!want && cur === "en" && !/bot|crawl|spider|slurp|preview/i.test(navigator.userAgent)) {\n'
              '      var l = (navigator.languages && navigator.languages[0]) || navigator.language || "";\n'
              '      if (/^es\\b/i.test(l)) want = "es";\n    }\n') if lang == "en" else ""
    i18n_script = f'<script src="{up}i18n-es.js"></script>\n' if lang == "es" else ""
    nav = u["nav"]

    return f"""<!doctype html>
<html lang="{lang}" data-alt="{alt_rel}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(c['title'])}</title>
  <meta name="description" content="{e(c['desc'])}">
  <link rel="canonical" href="{self_url}">
  <link rel="alternate" hreflang="en" href="{url('en', p['en']['slug'])}">
  <link rel="alternate" hreflang="es" href="{url('es', p['es']['slug'])}">
  <link rel="alternate" hreflang="x-default" href="{url('en', p['en']['slug'])}">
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
  <meta property="og:title" content="{e(c['og_title'])}">
  <meta property="og:description" content="{e(c['desc'])}">
  <meta property="og:url" content="{self_url}">
  <meta property="og:image" content="{BASE}{u['og_image']}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="{u['locale']}">
  <meta property="og:locale:alternate" content="{UI[other]['locale']}">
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
    <a href="{home}" class="brand">
      <span class="brand-mark" aria-hidden="true">D</span>
      <span>Dude, It's Just AI</span>
    </a>
    <nav id="nav-links" class="nav-links">
      <a href="{home}#industries">{nav[0]}</a>
      <a href="#money-calc">{nav[1]}</a>
      <a href="#pricing">{nav[2]}</a>
      <a href="#faq">{nav[3]}</a>
      <a href="#contact" class="btn btn-small">{nav[4]}</a>
    </nav>
    <div class="lang-switch" role="group" aria-label="Language / Idioma">
      <a href="{en_rel}" hreflang="en" lang="en"{' aria-current="page"' if lang == 'en' else ''}>EN</a>
      <a href="{es_rel}" hreflang="es" lang="es"{' aria-current="page"' if lang == 'es' else ''}>ES</a>
    </div>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav-links">{u['menu']}</button>
  </div>
</header>

<main id="top">

  <section class="hero">
    <div class="wrap">
      <nav class="breadcrumb" aria-label="Breadcrumb"><a href="{home}">{u['home']}</a> <span aria-hidden="true">›</span> <span aria-current="page">{e(c['short'])}</span></nav>
      <div class="hero-grid">
        <div>
          <p class="eyebrow">{e(c['eyebrow'])}</p>
          <h1>{e(c['h1'])}</h1>
          <p class="lead">{e(c['lead'])}</p>
          <div class="hero-actions">
            <a href="#money-calc" class="btn">{u['cta1']}</a>
            <a href="#contact" class="btn btn-ghost">{u['cta2']}</a>
          </div>
        </div>
        <aside class="hero-card call-sample" aria-label="{u['call_title']}">
          <p class="hero-card-title">{u['call_title']}</p>
{call}
          <p class="hero-card-foot">{u['call_note']}</p>
        </aside>
      </div>
    </div>
  </section>

  <section class="stats-strip" aria-label="{u['stats_label']}">
    <div class="wrap stats-grid">
{stats}
    </div>
  </section>

  <section class="section" id="problems">
    <div class="wrap">
      <h2>{e(c['pains_h2'])}</h2>
      <ul class="steps pains">
{pains}
      </ul>
    </div>
  </section>

  <section class="section section-alt" id="what-it-does">
    <div class="wrap narrow">
      <h2>{u['does_h2']}</h2>
      <ul class="checklist checklist-lg">
{does}
      </ul>
      <p class="fine-print">{u['disclose']}</p>
    </div>
  </section>

  <section class="section" id="money-calc">
    <div class="wrap">
      <h2>{e(u['calc_h2'].format(b=c['in_text']))}</h2>
      <p class="section-intro">{e(u['calc_intro'].format(b=c['in_text']))}</p>
      <div class="calc">
        <div class="calc-inputs">
          <h3 class="calc-sub">{u['your_calls']}</h3>
          <div class="field-row">
            <label for="m-calls">{u['calls']}</label>
            <input type="number" id="m-calls" min="0" step="1" value="{p['calls']}" inputmode="numeric">
          </div>
          <div class="field-row">
            <label for="m-missed">{u['missed']}: <output id="m-missed-out">{p['missed']}%</output>
              <span class="hint">{u['missed_hint']}</span>
            </label>
            <input type="range" id="m-missed" min="0" max="60" step="1" value="{p['missed']}">
          </div>
          <div class="field-row">
            <label for="m-book">{e(c['book_label'])}: <output id="m-book-out">{p['book']}%</output>
              <span class="hint">{e(c['book_hint'])}</span>
            </label>
            <input type="range" id="m-book" min="0" max="100" step="1" value="{p['book']}">
          </div>
          <div class="field-row">
            <label for="m-job">{e(c['job_label'])}</label>
            <div class="input-prefix"><span>$</span><input type="number" id="m-job" min="0" step="25" value="{p['job']}" inputmode="decimal"></div>
          </div>
          <div class="field-row">
            <label for="m-recover">{u['recover']}: <output id="m-recover-out">{p['recover']}%</output>
              <span class="hint">{u['recover_hint']}</span>
            </label>
            <input type="range" id="m-recover" min="0" max="100" step="5" value="{p['recover']}">
          </div>
          <h3 class="calc-sub">{u['your_time']}</h3>
          <div class="field-row">
            <label for="m-hours">{u['hours']}
              <span class="hint">{u['hours_hint'].format(home=home)}</span>
            </label>
            <input type="number" id="m-hours" min="0" step="0.5" value="5" inputmode="decimal">
          </div>
          <div class="field-row">
            <label for="m-wage">{u['wage']}
              <span class="hint">{u['wage_hint']}</span>
            </label>
            <div class="input-prefix"><span>$</span><input type="number" id="m-wage" min="0" step="1" value="25" inputmode="decimal"></div>
          </div>
          <h3 class="calc-sub">{u['cost']}</h3>
          <div class="field-row">
            <label for="m-tools">{u['fee']}</label>
            <div class="input-prefix"><span>$</span><input type="number" id="m-tools" min="0" step="1" value="297" inputmode="decimal"></div>
          </div>
          <div class="field-row">
            <label for="m-setup">{u['setup']}</label>
            <div class="input-prefix"><span>$</span><input type="number" id="m-setup" min="0" step="1" value="497" inputmode="decimal"></div>
          </div>
        </div>
        <div class="calc-results" aria-live="polite">
          <p class="result-label">{u['res_label']}</p>
          <p class="result-big" id="m-net">$0</p>
          <p class="result-label result-sub">{u['res_sub']}</p>
          <dl class="result-list">
            <div><dt>{res[0]}</dt><dd id="m-jobs">0</dd></div>
            <div><dt>{res[1]}</dt><dd id="m-revenue">$0</dd></div>
            <div><dt>{res[2]}</dt><dd id="m-time-value">$0</dd></div>
            <div><dt>{res[3]}</dt><dd id="m-tool-cost">−$0</dd></div>
            <div><dt>{res[4]}</dt><dd id="m-setup-cost">−$0</dd></div>
            <div><dt>{res[5]}</dt><dd id="m-payback">—</dd></div>
          </dl>
          <p class="result-note">{u['res_note']}</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-alt" id="pricing">
    <div class="wrap narrow center">
      <h2>{u['price_h2']}</h2>
      <p class="section-intro">{u['price_text']}</p>
      <a href="{home}#pricing" class="btn btn-ghost">{u['compare']}</a>
    </div>
  </section>

  <section class="section" id="faq">
    <div class="wrap narrow">
      <h2>{e(u['faq_h2'].format(b=c['in_text']))}</h2>
{faqs}
      <p class="fine-print"><a href="{home}#faq">{u['more_faq']}</a></p>
    </div>
  </section>

  <section class="section cta" id="contact">
    <div class="wrap narrow center">
      <h2>{u['contact_h2']}</h2>
      <p class="section-intro">{u['contact_text']}</p>
      <a class="btn btn-light btn-large" href="mailto:{EMAIL}?subject={quote(u['subject'] + ' (' + c['short'] + ')')}">{u['contact_btn']}</a>
      <p class="cta-sub">{u['or_email']} <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
  </section>

</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <p><strong>Dude, It's Just AI</strong> — {u['footer']} {others}<br>{legal}</p>
      <p>© <span id="year"></span> Dude, It's Just AI</p>
    </div>
    <ol class="sources" id="sources">
{srcs}
    </ol>
  </div>
</footer>

{i18n_script}<script src="{up}app.js"></script>
</body>
</html>
"""

if __name__ == "__main__":
    for p in PAGES:
        for lang in ("en", "es"):
            d = os.path.join(ROOT, "es" if lang == "es" else "", p[lang]["slug"])
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "index.html"), "w") as f:
                f.write(page(p, lang))
            print("wrote", os.path.relpath(d, ROOT) + "/")
