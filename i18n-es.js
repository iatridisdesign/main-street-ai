/* Spanish text for app.js. Loaded only on /es/ pages, before app.js. */
window.ES_DATA = {
  t: {
    whereHelps: n => `Dónde ayuda la IA: ${n.toLowerCase()}`,
    example: "Historia de ejemplo", used: "Qué usaron:",
    task: "Tarea", hoursWeek: "Horas / semana", taskName: "Nombre de la tarea",
    hoursAria: "Horas por semana para esta tarea", pctAria: "Parte que se puede automatizar", remove: "Quitar tarea",
    hours: " horas", days: " días laborales completos al año",
    underMonth: "menos de un mes", month: " mes", months: " meses", noPayoff: "todavía no se paga solo"
  },

  tasks: [
    { name: "Responder correos y mensajes", hours: 5, pct: 50 },
    { name: "Agendar citas y enviar recordatorios", hours: 3, pct: 75 },
    { name: "Facturas y cobros pendientes", hours: 2, pct: 60 },
    { name: "Captura de datos (recibos, pedidos, formularios)", hours: 4, pct: 70 },
    { name: "Contestar preguntas por teléfono", hours: 4, pct: 50 },
    { name: "Publicaciones en redes sociales", hours: 2, pct: 60 },
    { name: "Responder reseñas en línea", hours: 1, pct: 70 },
    { name: "Preparar cotizaciones y propuestas", hours: 3, pct: 50 },
    { name: "Reportes y preparación de contabilidad", hours: 2, pct: 50 },
    { name: "Otra tarea", hours: 1, pct: 30 }
  ],

  industries: [
    {
      "id": "home-services",
      "icon": "🔧",
      "name": "Contratistas y oficios",
      "also": "Plomería, HVAC, techos, electricidad, pintura, remodelación, jardinería, limpieza, control de plagas, grúas",
      "tasks": [
        "Contestar cada llamada 24/7, en inglés o en español, aunque usted esté en el techo",
        "Responder por texto cada llamada perdida en menos de un minuto, antes de que llamen a otra compañía",
        "Dar seguimiento a cada estimado el día 1, 3, 7 y 21 hasta que digan que sí o que no",
        "Enviar las emergencias directo a su teléfono y agendar lo demás en Jobber o Housecall Pro",
        "Pedir una reseña en Google después de cada trabajo pagado y recordar a quien no ha pagado"
      ],
      "story": {
        "title": "Una compañía de plomería deja de perder estimados que ya dio",
        "who": "Ejemplo: empresa familiar de plomería y calefacción, 7 técnicos",
        "body": "El dueño daba muchos estimados de calentadores y cambios de tubería, y luego estaba demasiado ocupado para volver a llamar. Ahora cada estimado recibe un texto amable en el idioma del cliente el día 1, 3, 7 y 21, y las llamadas que la oficina no contesta reciben un texto en menos de un minuto. Cada lunes el dueño ve qué estimados dijeron que sí y qué trabajos se agendaron.",
        "stats": [
          [
            "4 textos",
            "por estimado, en inglés o en español"
          ],
          [
            "~1 min",
            "para responder una llamada perdida"
          ],
          [
            "1 trabajo",
            "al mes normalmente cubre la tarifa"
          ]
        ],
        "tools": "Respuesta por texto, seguimiento de estimados, contestador bilingüe, reporte semanal"
      }
    },
    {
      "id": "auto",
      "icon": "🚗",
      "name": "Talleres mecánicos",
      "tasks": [
        "Dar seguimiento a cada reparación no aprobada a los 30, 60 y 90 días",
        "Contestar las llamadas de “¿ya está mi carro?” para que su asesor pueda vender",
        "Enviar textos de avance con fotos, en inglés o en español",
        "Contestar y agendar clientes nuevos cuando la recepción está ocupada",
        "Enviar recordatorios de servicio y pedir reseñas"
      ],
      "story": {
        "title": "Un taller recupera los trabajos que los clientes dejaron para después",
        "who": "Ejemplo: taller independiente, 5 bahías",
        "body": "Los clientes decían “hoy no” a frenos y bandas de distribución, y nadie les daba seguimiento. Ahora cada reparación no aprobada recibe un texto amable a los 30, 60 y 90 días, en el idioma del cliente. Los avances se mandan por texto, así que el asesor pasa menos tiempo contestando “¿ya está?” y más con los clientes en el mostrador.",
        "stats": [
          [
            "30·60·90",
            "días de seguimiento a cada reparación no aprobada"
          ],
          [
            "EN/ES",
            "textos de avance que el cliente entiende"
          ],
          [
            "0",
            "programas nuevos para su asesor"
          ]
        ],
        "tools": "Seguimiento de trabajos no aprobados, textos de avance, contestador, recordatorios"
      }
    },
    {
      "id": "salons",
      "icon": "💈",
      "name": "Barberías y salones",
      "tasks": [
        "Contestar mensajes de Instagram y WhatsApp a cualquier hora y mandar el enlace para agendar",
        "Avisar a la lista de espera cuando alguien cancela y llenar la silla",
        "Recordar a los clientes de siempre que ya les toca, a las 5 u 8 semanas",
        "Enviar recordatorios para que menos gente falte",
        "Pedir una reseña en Google a los clientes contentos"
      ],
      "story": {
        "title": "Una barbería deja de perder clientes en los mensajes",
        "who": "Ejemplo: barbería de barrio, 4 sillas",
        "body": "La mitad de las citas llegaban por mensajes de Instagram y WhatsApp que los barberos contestaban entre cortes, o se les olvidaba contestar. Ahora cada mensaje recibe una respuesta rápida con el enlace para agendar, las cancelaciones se ofrecen a la lista de espera y los clientes de siempre reciben un recordatorio cuando ya les toca. Los barberos siguen cortando.",
        "stats": [
          [
            "24/7",
            "respuestas en Instagram y WhatsApp"
          ],
          [
            "5–8 sem",
            "recordatorio para cada cliente de siempre"
          ],
          [
            "1 silla",
            "llena al día puede valer más de $1,500 al mes"
          ]
        ],
        "tools": "Respuesta a mensajes, lista de espera, recordatorios, solicitudes de reseñas"
      }
    },
    {
      "id": "accounting",
      "icon": "📊",
      "name": "Preparadores de impuestos y contadores",
      "tasks": [
        "Mandar a cada cliente su lista de documentos y recordatorios por texto",
        "Recibir documentos por un enlace seguro, no fotos por WhatsApp",
        "Contestar preguntas comunes y agendar citas fuera de horario",
        "Avisar el avance, como “su declaración ya fue enviada”",
        "Dejarlo listo en octubre, antes de que empiece la temporada"
      ],
      "story": {
        "title": "Una oficina de impuestos deja de perseguir documentos a mano",
        "who": "Ejemplo: oficina familiar de impuestos y contabilidad, 3 preparadores",
        "body": "Cada temporada la oficina mandaba cientos de veces el mismo mensaje de “todavía nos falta su W-2”, y los clientes mandaban fotos de documentos por WhatsApp. Ahora cada cliente recibe su lista y recordatorios en su idioma, sube todo por un enlace seguro y recibe un texto cuando su declaración se envía.",
        "stats": [
          [
            "1 enlace",
            "seguro en lugar de fotos por WhatsApp"
          ],
          [
            "oct–abr",
            "listo antes de la temporada"
          ],
          [
            "EN/ES",
            "recordatorios en el idioma del cliente"
          ]
        ],
        "tools": "Recordatorios de documentos, enlace seguro, citas fuera de horario, textos de avance"
      }
    },
    {
      "id": "real-estate",
      "icon": "🏡",
      "name": "Agentes de bienes raíces",
      "tasks": [
        "Responder a cada interesado en menos de 5 minutos, de día o de noche, en inglés o en español",
        "Configurar el seguimiento en el CRM que usted ya paga",
        "Escribir descripciones de propiedades en los dos idiomas",
        "Dar seguimiento después de las casas abiertas",
        "Nunca describir zonas por quién vive ahí (vivienda justa)"
      ],
      "story": {
        "title": "Un agente responde a cada interesado en minutos",
        "who": "Ejemplo: agente independiente con un asistente",
        "body": "Los interesados de portales y anuncios llegaban de noche y esperaban hasta la mañana. Ahora cada uno recibe una respuesta en minutos en el idioma del comprador, unas preguntas sencillas y un enlace para agendar una llamada. El seguimiento funciona dentro del CRM que el agente ya pagaba.",
        "stats": [
          [
            "< 5 min",
            "para responder a cada interesado"
          ],
          [
            "EN/ES",
            "descripciones en los dos idiomas"
          ],
          [
            "0",
            "CRM nuevo que aprender"
          ]
        ],
        "tools": "Respuesta a interesados, configuración del CRM, descripciones bilingües"
      }
    }
  ]
};
