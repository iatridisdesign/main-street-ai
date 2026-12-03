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
      id: "restaurants", icon: "🍽️", name: "Restaurantes y cafeterías",
      tasks: [
        "Contestar preguntas por teléfono y en la web sobre horario, menú y alergias",
        "Recibir reservaciones y pedidos de catering a cualquier hora",
        "Responder reseñas en línea con su propio estilo",
        "Escribir las publicaciones de especiales de la semana",
        "Pasar las facturas de proveedores a una hoja de costos sencilla"
      ],
      story: {
        title: "Una cafetería familiar deja de perder llamadas en la hora pico",
        who: "Cafetería familiar, 14 empleados",
        body: "En la hora de la cena nadie podía contestar el teléfono, y se perdían pedidos para llevar y mesas grandes. Ahora un asistente telefónico con IA contesta las preguntas comunes, recibe pedidos de catering y le manda los detalles por texto al gerente. El dueño también usa IA para responder reseñas los domingos en diez minutos en lugar de una hora.",
        stats: [["6 h", "ahorradas por semana"], ["~40", "llamadas por semana que antes nadie contestaba"], ["$90", "al mes en herramientas"]],
        tools: "Contestador telefónico con IA, borradores de respuestas a reseñas, redacción de publicaciones"
      }
    },
    {
      id: "retail", icon: "🛍️", name: "Tiendas",
      tasks: [
        "Escribir descripciones de productos para su tienda en línea",
        "Contestar mensajes de “¿lo tienen en existencia?”",
        "Preparar el boletín semanal por correo",
        "Detectar qué productos se venden poco",
        "Crear letreros, volantes y promociones de temporada"
      ],
      story: {
        title: "Una tienda de regalos por fin termina su tienda en línea",
        who: "Tienda independiente de regalos y hogar, 4 empleados",
        body: "La dueña tenía 300 productos sin publicar en línea porque escribir las descripciones tomaba demasiado tiempo. Con IA, ahora toma una foto, agrega unas notas y recibe una descripción lista para revisar en segundos. Un asistente de chat en la página contesta preguntas de existencias y envíos fuera de horario.",
        stats: [["300", "productos publicados en dos fines de semana"], ["5 h", "ahorradas por semana"], ["18%", "más pedidos en línea en 3 meses"]],
        tools: "Redactor de descripciones, asistente de chat en la página, borradores de boletín"
      }
    },
    {
      id: "home-services", icon: "🔧", name: "Plomería, HVAC y techos",
      tasks: [
        "Contestar todas las llamadas 24/7, incluso noches y fines de semana",
        "Responder por texto en menos de un minuto a quien no le contestaron, antes de que llame a la competencia",
        "Agendar trabajos directo en Jobber, Housecall Pro o su calendario",
        "Enviar las emergencias (sin calefacción, tubería rota, gotera) al técnico de guardia",
        "Dar seguimiento a cotizaciones y pedir reseñas a clientes contentos"
      ],
      story: {
        title: "Una empresa de plomería deja de perder llamadas fuera de horario",
        who: "Ejemplo: empresa familiar de plomería y calefacción, 7 técnicos",
        body: "Después de las 5 p. m. todas las llamadas iban al buzón de voz, y casi nadie dejaba mensaje. Ahora un asistente con IA contesta, avisa que es una IA, pregunta qué pasa y dónde, y agenda los trabajos de rutina para la mañana. Las tuberías rotas y las llamadas sin calefacción se envían por texto al técnico de guardia. Cada lunes el dueño recibe un reporte de una página con llamadas contestadas y trabajos agendados.",
        stats: [["0", "llamadas fuera de horario al buzón de voz"], ["~1 min", "para responder por texto una llamada perdida"], ["1 trabajo", "al mes cubre la tarifa"]],
        tools: "Contestador con IA, respuesta por texto a llamadas perdidas, agenda de trabajos, reporte semanal"
      }
    },
    {
      id: "salons", icon: "💇", name: "Salones y spas",
      tasks: [
        "Agendar, cambiar y confirmar citas por texto",
        "Llenar cancelaciones de último minuto con una lista de espera",
        "Enviar recordatorios de “ya toca su próxima cita”",
        "Escribir publicaciones mostrando trabajos recientes",
        "Contestar preguntas de precios y servicios"
      ],
      story: {
        title: "Un salón llena sus cancelaciones automáticamente",
        who: "Salón de belleza, 6 estilistas",
        body: "La recepción pasaba horas cambiando citas por texto. Ahora un asistente con IA maneja los cambios por mensaje, y cuando alguien cancela le ofrece el espacio a la lista de espera. Las estilistas pasan menos tiempo en el teléfono entre clientas.",
        stats: [["7 h", "de recepción ahorradas por semana"], ["70%", "de las cancelaciones se vuelven a llenar"], ["$45", "al mes en herramientas"]],
        tools: "Asistente de citas por texto, lista de espera automática, recordatorios"
      }
    },
    {
      id: "medical", icon: "🦷", name: "Consultorios dentales y médicos",
      tasks: [
        "Enviar recordatorios y confirmaciones de citas",
        "Ayudar a los pacientes a llenar formularios antes de llegar",
        "Preparar respuestas a preguntas comunes de cobros y seguros",
        "Resumir notas para el personal (con herramientas aprobadas para privacidad)",
        "Recordar a los pacientes que les toca su revisión"
      ],
      story: {
        title: "Un consultorio dental reduce las faltas y las llamadas perdidas",
        who: "Consultorio familiar con dos dentistas, 9 empleados",
        body: "Con una herramienta de mensajes para pacientes que cumple con las normas de privacidad, el consultorio envía recordatorios amables, los pacientes confirman por texto y reciben los formularios por adelantado. La recepción pasa menos tiempo en el teléfono y más con las personas en la sala de espera.",
        stats: [["−35%", "menos pacientes que faltan"], ["10 h", "de teléfono ahorradas por semana"], ["5 min", "menos en el registro"]],
        tools: "Recordatorios que cumplen con HIPAA, formularios digitales, campañas de revisión"
      }
    },
    {
      id: "accounting", icon: "📊", name: "Contabilidad y teneduría de libros",
      tasks: [
        "Leer recibos y facturas y capturarlos por usted",
        "Clasificar movimientos en la categoría correcta",
        "Pedir a los clientes los documentos que faltan",
        "Preparar resúmenes sencillos de los números del mes",
        "Contestar correos de rutina de los clientes"
      ],
      story: {
        title: "Una contadora pasa la temporada de impuestos sin trabajar fines de semana",
        who: "Contadora independiente con 40 clientes pequeños",
        body: "La mayor parte del trabajo era capturar números de recibos. Ahora la IA lee recibos y estados de cuenta y sugiere categorías; ella revisa y aprueba. Los recordatorios automáticos juntan los papeles que faltan, así que ya no manda el mismo correo cuarenta veces.",
        stats: [["12 h", "ahorradas por semana en temporada alta"], ["8", "clientes nuevos"], ["0", "fines de semana trabajados en abril"]],
        tools: "Lectura de recibos, clasificación de movimientos, recordatorios de documentos"
      }
    },
    {
      id: "real-estate", icon: "🏡", name: "Bienes raíces",
      tasks: [
        "Escribir descripciones de propiedades a partir de sus notas",
        "Responder a nuevos interesados en minutos, de día o de noche",
        "Mantenerse en contacto con clientes anteriores",
        "Resumir documentos largos e informes de inspección",
        "Crear publicaciones de nuevas propiedades y casas abiertas"
      ],
      story: {
        title: "Un agente responde a cada interesado en menos de 5 minutos",
        who: "Agente independiente con un asistente",
        body: "Los interesados que llegaban de portales esperaban horas una respuesta y se iban con otro agente. Ahora un asistente con IA responde de inmediato, hace unas preguntas y agenda una llamada en el calendario del agente. Las descripciones que tomaban una hora ahora toman diez minutos.",
        stats: [["< 5 min", "para responder a interesados"], ["6 h", "ahorradas por semana"], ["2", "ventas extra en 6 meses"]],
        tools: "Asistente de respuesta, redactor de descripciones, correos de seguimiento"
      }
    },
    {
      id: "auto", icon: "🚗", name: "Talleres mecánicos",
      tasks: [
        "Explicar las reparaciones a los clientes en palabras sencillas",
        "Enviar textos de “su carro está listo” y de servicio pendiente",
        "Contestar llamadas sobre horario, precios y disponibilidad",
        "Buscar información de reparación más rápido",
        "Pedir reseñas después de cada visita"
      ],
      story: {
        title: "Un taller mantiene informados a sus clientes sin tantas llamadas",
        who: "Taller independiente, 5 bahías",
        body: "Los asesores de servicio pasaban horas llamando a los clientes. Ahora el taller envía textos automáticos con fotos y una explicación sencilla de qué hay que arreglar y por qué. Los clientes aprueban el trabajo por texto, y los recordatorios de servicio los hacen regresar.",
        stats: [["9 h", "de llamadas ahorradas por semana"], ["+22%", "reparaciones aprobadas"], ["4.8★", "calificación promedio"]],
        tools: "Textos de actualización, explicaciones de reparaciones, recordatorios de servicio"
      }
    }
  ]
};
