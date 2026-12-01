# Cliente Workana · A. Servicios Integrales Catoira

Primer cliente de Aicia cerrado por Workana. Objetivo: entregar impecable y conseguir 5 estrellas.

## Cliente
- Fernando Catoira (Uruguay), "Gestor técnico comercial". Emprendimiento que recién arranca, sin presencia online (Instagram vacío).
- Nombre comercial (según su brief): **A. Servicios Integrales Catoira**.
- Zonas: Montevideo y Ciudad de la Costa.
- Contacto que figura en sus piezas: Tel. 098 965 054 · a.servicios.integralesf@gmail.com. Web "en construcción" (no publicar la URL).
- Instagram: @a.servicios.integrales (https://www.instagram.com/a.servicios.integrales/). Estado al 19/11 (`insumos/instagram-hoy-19-11.png`):
  - 1 publicación (el flyer horizontal de grifería: en la grilla 3:4 queda cortado a los costados, no se lee), 3 seguidores, 6 seguidos.
  - Sin nombre visible, sin bio, sin categoría, sin botón de contacto ni enlace (no parece cuenta profesional), sin destacadas.
  - Foto de perfil: el logo completo con texto, que en el círculo chico no se lee. Conviene usar solo el símbolo.
  - Tiene Threads vinculado.
- Proyecto Workana (https://www.workana.com/app/job/gestor-de-redes-sociales-para-optimizacion-de-instagram-y-whatsapp-business): "Gestor de Redes Sociales para Optimización de Instagram y WhatsApp Business". UY$ 1.999,87. Comisión por cierre acordada (condiciones a confirmar).
- Alcance acordado por llamada (18/11): perfil de Facebook, Instagram y WhatsApp Business. Anuncios: a confirmar si entran ahora o en una segunda etapa.

## Lo que pidió en Workana (`insumos/workana-proyecto.png`)
- Presupuesto publicado: UYU 2.000–4.000. Plazo: no definido. Categoría: Community Management, "pocas publicaciones por semana o marca en crecimiento".
- Texto: "optimizar la presencia en Instagram y WhatsApp Business, así como **configurar campañas sencillas de mensajes directos para generar consultas reales** de clientes". Busca alguien "práctico y orientado a resultados", que transforme la actividad en redes "en oportunidades de negocio concretas".
- O sea: además del perfil lindo, **espera un sistema para conseguir consultas**. El kit tiene que traer una campaña de mensajes directos lista para usar (a quién escribirle, guiones y seguimientos, sobre todo para administradoras de edificios e inmobiliarias, su cliente B2B), y cómo medir cuántas consultas salen.

## Insumos (`insumos/`)
- `brief-marca-ventas.html`: **fuente principal**. Identidad, manifiesto, tono, servicios (sanitaria, construcción/reformas, visita diagnóstica, paquetes B2B), bio sugerida, pilares de contenido, 5 anuncios, guion de WhatsApp.
- `flyers/01–11`: 11 flyers horizontales que ya tiene (uno por servicio + un collage). Usan **fotos de banco o hechas con IA**, no trabajos reales.
- `logo-chico-con-contacto.jpg`: el logo (casa con herramientas y flecha, verde azulado y azul petróleo). Solo hay esta versión chica: hay que redibujarlo o pedir el original.
- `flyer-vertical-servicios.jpg`: flyer vertical "Soluciones Integrales para su Hogar y Comercio".
- `tarjeta-mockup-plantilla.jpg`: **no usar los datos**: tiene un teléfono +34 y una dirección de Madrid de plantilla.

## Reglas
- **Precios**: nunca publicar tarifas ni el valor de la visita (regla del brief). Siempre "Presupuesto a medida" / "Consultar según diagnóstico". El tope de la visita es interno: no va en ninguna pieza.
- **No inventar**: trabajos, reseñas, años de experiencia, garantías, horarios. Lo que falte va como "a confirmar" o un espacio para completar.
- **Trabajos reales**: no hay fotos de trabajos propios. La destacada "Trabajos" no se arma con fotos de banco como si fueran suyas: se deja la estructura lista y se le pide a Fernando fotos reales (antes / después).
- Tono (del brief): técnico, cercano, honesto, resolutivo. Nada de "el mejor precio", "rápido y barato", "somos los mejores".
- El kit se entregó por Workana. Desde el 26/11 Guille y Fernando hablan por WhatsApp (pedido de Guille: olvidarse de Workana para lo que sigue). Nunca pedir contraseñas.
- Guille no entra a las cuentas: el entregable es un **kit + guía paso a paso** para que Fernando lo cargue él.
- Español rioplatense (Uruguay), sin sonar a IA. Uruguay: "ustedes" (no "vosotros").

## Kit de presencia digital (entregable, esperando el OK de Guille)
- **Identidad** (la de su logo, no la de Aicia): noche petróleo #04141C, azul petróleo #0A2C4E, verde azulado #13857F, agua #5FD0C1 (acentos) y hueso #EEF3F1. Montserrat 800 en títulos (la letra del logo) con una frase en verde agua; Inter en textos. Motivo "plano técnico": grilla milimetrada que se desvanece, marcas de corte, vidrio, íconos de contorno e ilustraciones de línea propias (caño con parche y "origen"; humedad que entra por la junta de la azotea). Sin fotos de banco.
- **Símbolo en vector**: `logo/limpiar-simbolo.py` lo dibuja a mano (rectas y Bézier) sobre las medidas de `logo/trazar-simbolo.py` (trazado del JPG) → `logo/simbolo-limpio.json` + SVG (degradé original, blanco, azul petróleo). En fondo oscuro se usa el degradé luminoso (#3E8FE0 → #2FB3A5 → #8FE8DB).
- **Piezas** (`piezas/piezas.html` → `node clientes/catoira/render.mjs piezas/piezas.html [--prueba] [--solo texto]`, al doble y con lanczos, con QA de zona segura): perfil (oscuro y claro), 4 portadas de destacadas, 12 historias (Servicios 5, Trabajos 1 + plantilla que NO se publica, Cómo trabajamos 4, Contacto 1), 3 publicaciones, portada de Facebook 1702×630 (851×315 al doble; zona tapada por la foto de perfil abajo a la izquierda) y de WhatsApp Business 1920×1080 (medidas de aicia-whatsapp: círculo en 960,757 r 373), y 10 imágenes de catálogo. Los textos de historias y catálogo salen de `kit/textos.js`.
- **Textos** (`kit/textos.js`, fuente única → `kit/textos-para-copiar.txt` con `node clientes/catoira/kit/armar-textos.cjs`): perfil de WhatsApp, bienvenida, catálogo, bio de IG (138/150), 3 descripciones de publicaciones, Facebook y Google.
- **Guille (19/11): Fernando se encarga de responder, hacer seguimiento y mandar mensajes.** Se sacaron del kit las respuestas rápidas, las etiquetas, la campaña de mensajes directos (guiones, seguimientos, "¿cuánto sale?", recomendaciones y reseñas) y la planilla de prospección. Solo queda el **mensaje de bienvenida de WhatsApp** (Guille sacó también la ausencia y las respuestas automáticas de Instagram y Facebook). Portada del PDF: "Más consultas, *más clientes.*" y "Preparado por Guillermo García" (no Aicia).
- **Segunda ronda de Guille (19/11)**:
  - Nombre en WhatsApp: "Fernando Catoira · A. Servicios Integrales" (es su número personal y el del negocio). Bienvenida: "¡Hola! Gracias por escribir a A. Servicios Integrales Catoira. Te respondemos a la brevedad." Sitio web: solo el Instagram.
  - Fuera del PDF: el apartado de seguridad, los avisos de "una sola vía" y "cambiás de celular", la página de respuestas automáticas de IG/FB, el plan de 30 días, los guiones y los anuncios. La página de crecimiento habla solo de reels y recomienda sumar a alguien especializado. La última página ("Todo se puede ajustar") dice que se armó con lo que había y que Fernando puede cambiar servicios, nombre y textos. Las confirmaciones quedan solo en el mensaje de Workana.
  - Carpeta: todo en PNG (el logo sale de `node clientes/catoira/logo/exportar-png.mjs` → `logo/png/`), historias en una carpeta por destacada, sin la plantilla de Trabajos ni la portada de Facebook "prueba". `textos-para-copiar.txt` en texto plano, con cada texto entre "COPIÁ DESDE ACÁ" y "HASTA ACÁ".
  - **Nombres legibles en la carpeta** (Guille: "Foto de perfil", no "foto-de-perfil"): mayúscula, tildes y espacios ("1. Perfil/Foto de perfil.png", "2. Instagram/Historias/1. Servicios/Servicios 1 - Portada.png", "3. WhatsApp/Catálogo/01 - Visita diagnóstica.png", "Textos para copiar.txt"…). Están en `NOMBRES` de `armar-entrega.py` y el PDF los cita igual ("1. Perfil › Foto de perfil").
  - **PDF sin esquemas de celular** (Guille pidió sacar los dibujos de pantallas a la derecha): las páginas de pasos van a una sola columna. Facebook muestra la portada limpia (sin zonas marcadas). Títulos con -0,01em (antes -0,03em: las letras quedaban muy juntas), kerning normal, etiquetas y rutas sin cortarse entre renglones, y el punto pegado a los botones resaltados (`.pt`).
- **PDF** (`kit/kit.html` → `node clientes/catoira/kit/render-pdf.mjs [--capturas]`, 13 páginas A4, usa copias livianas de `kit/img/` que arma `kit/achicar-imagenes.py`). Pasos verificados en `kit/fuentes-verificadas.md`; lo no confirmado va marcado "puede variar".
- **Reel regalo** (`reel/reel.html`, 18,4 s, 1080×1920, 60 fps): gancho de la humedad → "Pintar no es solucionar" → "No ponemos parches" → servicios → el símbolo se arma + "Escribinos · 098 965 054". Motor: copia de `historias/clientes-proyectos/render-timeline.mjs` (sirve solo su carpeta, por eso las fuentes y el JSON del símbolo están copiados). Final: `node render-timeline.mjs reel.html --fresh --fps 60 --sub 4 --poster 7.4 --crf 14`.
- **Entrega**: `python3 clientes/catoira/armar-entrega.py` → `entrega/Kit de presencia digital - A. Servicios Integrales Catoira.zip` (con el reel; la guía y los textos en "0. Empezá acá"). Se entrega todo por el chat de Workana. Mensaje para Fernando: `mensaje-fernando-workana.md`.
- Ojo: los nombres de los flyers no coinciden con su contenido, y dos dicen "Garantía por escrito" / "Calidad garantizada": está en la lista de confirmaciones.

## Propuesta de reels (26/11)
- Fernando quiere mover su Instagram; Guille le ofreció reels animados (voz, música, efectos) y pidió propuesta formal con precio. Fernando no quiere gastar mucho (recién arranca como independiente).
- `propuesta/propuesta-reels.html` → `node clientes/catoira/propuesta/render-propuesta.mjs` → `propuesta/propuesta-reels-catoira.pdf` (5 págs A4, identidad del kit, firmada por Guillermo García, sin contactos externos).
- Planes mes a mes, sin permanencia: Arranque 4 reels/mes UYU 3.600 ($900 c/u, recomendado) · Crecimiento 8 reels/mes UYU 6.400 ($800 c/u) · reel suelto UYU 1.000. Guille le había dicho a Fernando que reels de gente más experta salen ~1.000 pesos por video: por eso ningún precio por reel pasa de 1.000. Anuncios pagos no incluidos. Se cobra directo (sin Workana); la forma de pago la arregla Guille con Fernando (no va en el PDF).
- Publicación: Fernando le dio acceso a su Instagram a Guille; Guille sube los reels él mismo. No se prometen números de seguidores.
- Lenguaje simple (Fernando tiene 45 años): nada de "brief", "voz en off" ni "grilla".

## WhatsApp, segunda parte (30/11)
- Fernando ya pasó a WhatsApp Business. Pidió de nuevo las fotos del catálogo en orden (se le habían bajado algunas) y el mensaje de bienvenida "no respondía": había puesto horario 24 h y probado con gente que ya le había escrito.
- Según la ayuda oficial de WhatsApp (faq.whatsapp.com, "How to use greeting messages"): la bienvenida llega solo a quien escribe por primera vez o vuelve después de 14 días; no depende del horario; se apaga si está activo Meta Business Agent; los destinatarios tienen que estar en "Todos".
- `kit/guia-catalogo-bienvenida.html` → `node clientes/catoira/kit/render-guia-catalogo.mjs` → `kit/guia-catalogo-bienvenida.pdf` (6 págs, letra grande: bienvenida, cómo cargar el catálogo y los 10 servicios con foto numerada, nombre y descripción para copiar, desde `textos.js`).
- `python3 clientes/catoira/armar-whatsapp.py` → `entrega/WhatsApp Fernando.zip` (guía + "1. Catálogo" 01–10 + "2. Perfil" con la foto de fondo liso y la portada).
- Fernando lo hace desde el celular: la guía ya no habla de carpetas. Se le manda el PDF como documento y las 12 fotos como fotos normales (van directo a la galería, de donde las toma el catálogo); cada foto tiene el nombre del servicio escrito, y en la guía cada servicio dice "La foto que dice <nombre>".
- Para el celular, lo que se manda es: el PDF de la guía + `entrega/Fotos WhatsApp Fernando.zip` (12 JPG sueltos numerados, ~2 MB), los dos como Documento para que no pierdan calidad. La portada de la guía explica cómo pasar las fotos a la galería (Android: Extraer; iPhone: Archivos → Guardar imágenes).

## Plan de reels: Arranque (1/12)
- Fernando eligió **Arranque: 4 reels por mes, UYU 3.600**. Primer mes: diciembre 2026. Estilo: el del reel de presentación (a Guille le gustó).
- **Calendario + guiones** para aprobar: `calendario/calendario-diciembre.html` → `node clientes/catoira/calendario/render-calendario.mjs` → `calendario/calendario-diciembre-catoira.pdf` (3 págs A4, QA de desborde). Salen los viernes; el último, el martes 22 (Navidad).
  1. Vie 4/12 · Consejo · "3 señales de que tu grasera necesita limpieza" (olor, desagota lento, gorgotea o vuelve). **Hecho**: `reel/r01-grasera.html`.
  2. Vie 11/12 · Trabajo real · la cámara, del pozo al trabajo terminado. **Falta**: foto del trabajo terminado y tapado + audio de Fernando con qué había que hacer y cómo lo resolvió (el guion tiene huecos marcados).
  3. Vie 18/12 · Consejo · antes del verano, revisá el tanque de agua (olor, color, restos, tapa).
  4. Mar 22/12 · Servicio · "Antes de gastar, un diagnóstico" (textos del catálogo de la visita diagnóstica).
  - Los consejos son conocimiento general del rubro: Fernando los valida (el PDF le pide que corrija lo que no sea así).
- **Reels del plan**: van en `reel/` con el mismo motor (`render-timeline.mjs`), fuentes y símbolo. Final: `node render-timeline.mjs rNN-*.html --fresh --fps 60 --sub 4 --poster <s> --crf 14`. Los titulares dicen lo mismo que la voz (sirven de subtítulos). Cierre igual al de presentación, con una línea del servicio del reel.
- **Regla de Guille para todos los reels**: voz **sincronizada escena por escena** y **música de fondo acorde** a cada video.
- **Voz y música**: ElevenLabs (conectado como conector MCP). Voz: "Claudiio Antoci" (`hVXoK5zuQfMOQB7NrIFY`, rioplatense madura), modelo eleven_v4; música: eleven_music_v2_5 (pedir "no vocals"; revisar que no cante). Flujo del reel 01: elevenlabs.io/app/flows/kKQi5vBLGxiocLqjXWTq. Los MP3 no se pueden bajar desde la sesión (permiso denegado): Guille los descarga y los pasa por el chat.
- **Sonido**: `reel/sonido.py`. 1) `python3 clientes/catoira/reel/sonido.py r01-grasera sync voz.mp3`: corta la voz en una frase por escena (por las pausas más largas), ubica cada frase cuando entra su escena y escribe `SYNC` en el HTML (el reel estira su tiempo de diseño entre anclas: `warp`). 2) Render final. 3) `python3 clientes/catoira/reel/sonido.py r01-grasera mezcla musica.mp3` → `reel/r01-grasera-final.mp4`: voz adelante, música que baja sola cuando habla (sidechain), efectos de earshot (tiempos de diseño, pasados a reales) y -14 LUFS.
- **Reel 01 entregado a Guille** (1/12): `reel/r01-grasera-final.mp4` (27 s, 60 fps, voz + música + efectos, -14 LUFS, crf 16, ~19 MB). Voz y música de ElevenLabs guardadas en `reel/audio/r01-voz.mp3` y `r01-musica.mp3` (primera toma de cada una; Guille las escuchó y aprobó). `sonido.py sync` corta la voz eligiendo, por programación dinámica, las pausas más cercanas al inicio de cada escena (una pausa dentro de una frase no la parte) y ancla también la salida de cada texto (`salidas`) para que no se vaya mientras la voz lo dice; el cierre ("Escribinos") se ancla a 17,5 de diseño. Render final ~33 min; con `--crf 16` sin `--fresh` re-codifica en ~4 min.
- **Reel 01, versión 2** (pedido de Guille): **sin música** (`sonido.py … mezcla -`), titular y voz "No esperes a que se tape" (en vez de "al tapón"; voz regenerada, misma voz y modelo, primera toma), y la ilustración rehecha para que la entienda cualquiera: corte de la cocina con **pileta** (mesada y canilla) → caño → **grasera** bajo el **patio** → **al desagüe**, con nombres grandes. Señal 1: olor que sale de la pileta y de la tapa; señal 2: la pileta se llena y baja lento ("LENTO…"), la grasa engorda; señal 3: la grasa llega al caño, el agua vuelve por el caño y la pileta sube y burbujea ("VUELVE ↑"); solución: sin grasa, la pileta se vacía, el agua corre rápido al desagüe y tilde.
- **Reel 01, versión 3** (Guille: "los caños no parecen conectados" y "mejorá el olor"): caños con puntas planas (`stroke-linecap="butt"`), el caño entra abierto a la pileta (su interior tapa el fondo de la pileta) y la pared de la grasera se abre donde entra y sale (`boca1`, `boca2`); la salida sigue fuera de cuadro. El olor es humo: volutas que suben en loop, ondean, se abren y se desvanecen, con halo difuso (`#fumo`, en unidades de usuario para que no se corte en rectángulos) y una nube suave sobre la pileta y la tapa (`#nube`). "COCINA" va dentro del mueble, abajo a la izquierda.
- **Reel 01, versión 4**: a Guille le gustaba más el olor de la v2 (rayitas onduladas). Volvió ese dibujo (sin halo ni nube), pero animado suave: una rayita por lugar (2 en la pileta, 3 en la tapa), cada una con su ritmo, aparece de a poco en la fuente, sube lento (~3 s por ciclo) ondeando apenas y se desvanece arriba.
