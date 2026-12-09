# Glosario EN → ES, referencia canónica del proyecto

> **Sembrado inicial (2026-12-09), gemelo español de [`kinti/wcag22-gl`](https://github.com/kinti/wcag22-gl).** Cada
> decisión nueva se añade aquí ANTES de entrar en un borrador; el QA de
> coherencia grepea contra este fichero. La única fuente normativa y de
> traducción es la original inglesa; el gallego (`docs/glosario-gl.md`, que
> se conserva como referencia de método) NUNCA es fuente de traducción.
>
> **Semilla:** la referencia española 2.0 de **Fundación Sidar** (caché local
> `docs/es-sidar/`, extraída con `tools/gen_es_cache.py`; material con
> copyright propio, no se reparte). Sidar 2.0 no cubre 2.1/2.2: esas filas
> quedan con celda **ES vacía** y columna **Propuesto** abierta.
>
> Marcas: ✅ forma de trabajo fijada (semilla Sidar adoptada tal cual) ·
> ⚠️ abierta a revisión. En filas ✅ la forma Sidar de la columna ES es LA QUE
> SE USA (cerrada salvo nueva evidencia); en filas ⚠️ con ES escrita, esa
> forma se usa mientras se decide; en filas ⚠️ con ES vacía, no hay forma
> aún: proponerla en «Propuesto». Lo «Propuesto» nunca es decisión; solo
> entra cuando se mueve a la columna ES con su marca.

Reglas duras que este glosario también fija (heredadas del proyecto fuente):

- Los **ids/anclas** y el **CSS** no se traducen ni se tocan.
- **WCAG, W3C, ARIA, HTML, CSS, URI/URL, UTF-8**, nombres de productos
  (ReSpec, fixup.js, JavaScript), numeración de SC (1.1.1 … 4.1.1) y
  niveles **A/AA/AAA** quedan en inglés (con `lang="en"` si aparecen en texto).
- **Palabras clave RFC2119** (MAY, MUST, MUST NOT, NOT RECOMMENDED,
  RECOMMENDED, SHOULD, SHOULD NOT): no se traducen; Sidar tampoco lo hizo.
- El título original EN del disclaimer y la referencia al LTO no se traducen;
  los nombres de personas de `acknowledgements/` quedan intactos; palabras
  reservadas de ejemplos de código intactas; el atributo `role=` y sus
  valores ARIA no se traducen (ver fila *role*).

## Estructura y principios

| EN | ES (Sidar) | | Propuesto | Nota |
|---|---|---|---|---|
| Web Content Accessibility Guidelines (WCAG) | Pautas de Accesibilidad para el Contenido Web (WCAG) | ✅ |  | Título Sidar 2.0; el título EN completo queda con lang="en" en el disclaimer. |
| guideline | pauta | ✅ |  | Sidar: «Pauta N.N». |
| principle | principio | ✅ |  | Sidar: «Principio N». |
| Success Criterion (SC) |  | ⚠️ | criterio de éxito (en uso en el andamiaje) | Sidar 2.0 no fija el término (los SC van por número+nombre). Coincide con la decisión validada del proyecto gallego (6-nov) y con el catalán autorizado («criteris d'èxit»). |
| Level A / AA / AAA | Nivel A / AA / AAA | ✅ |  | «Level»→«Nivel» siempre; las letras quedan intactas. |
| conformance | conformidad | ✅ |  |  |
| conforms / meeting a SC | satisface / cumplir | ⚠️ |  | Sidar: «satisface un criterio de conformidad» (ver fila de término); GL: «cumpre/cumprir con». Decidir el par verbo-sustantivo. |
| requirement | requisito | ✅ |  | Sidar: «Requisitos de conformidad». |
| conformance claim / statement | declaración / enunciado | ⚠️ |  | Sidar: «Declaraciones de conformidad» pero «Enunciado de conformidad parcial»; el andamiaje usa ambos igual que Sidar. Decidir si se unifica. |
| advisory technique |  | ⚠️ | técnica consultiva (en uso en el andamiaje) | Coincide con GL. |
| sufficient technique |  | ⚠️ | técnica suficiente (en uso en el andamiaje) |  |
| failure (technique) |  | ⚠️ | fallo (en uso en el andamiaje: «fallos comunes documentados») | Alternativa: «error común»; GL: «fallo». |

## Principios (nombres)

| EN | ES (Sidar) | | Propuesto | Nota |
|---|---|---|---|---|
| Perceivable | Perceptible | ✅ | | |
| Operable | Operable | ✅ | | |
| Understandable | Comprensible | ✅ | | |
| Robust | Robusto | ✅ | | |

## Actores y tecnología

| EN | ES (Sidar) | | Propuesto | Nota |
|---|---|---|---|---|
| user agent | aplicaciones de usuario | ⚠️ |  | Ver fila de término; uso actual «agentes de usuario». El andamiaje sigue a Sidar. |
| assistive technology (AT) | ayudas técnicas | ⚠️ |  | Ver fila de término; GL 24-nov: «tecnoloxía de apoio». |
| author |  | ⚠️ | persona autora (en uso en el andamiaje) | Estilo inclusivo por decidir (ver fila «user»). |
| content | contenido | ✅ |  |  |
| web page | página web | ✅ |  |  |
| web site |  | ⚠️ | sitio web (candidata) | Sidar no lo glosa como término. |
| set of web pages | conjunto de páginas web | ✅ |  |  |
| programmatically determined | determinado por software | ⚠️ |  | Ver fila de término. |
| accessibility-supported | compatible con la accesibilidad | ⚠️ |  | Ver fila de término. |
| platform |  | ⚠️ | plataforma (candidata) |  |
| technology (web technology) | tecnología | ✅ |  |  |
| user |  | ⚠️ | usuario / persona usuaria | El andamiaje sigue a Sidar («usuarios») en el discurso general y usa «personas autoras» para authors; el proyecto gallego dejó abierto usuario/usuaria. Decidir estilo único. |
| disability |  | ⚠️ | discapacidad (candidata) |  |

## Contenidos y medios (términos transversales)

| EN | ES (Sidar) | | Propuesto | Nota |
|---|---|---|---|---|
| text alternative | alternativa textual | ✅ |  |  |
| non-text content | contenido no textual | ✅ |  |  |
| time-based media | medios tempodependientes | ⚠️ |  | Alineado con Sidar (GL también se alineó). Alternativa: «medios dependientes del tiempo». |
| audio-only / video-only | sólo audio / sólo vídeo | ⚠️ |  | Actualizar «sólo»→«solo» (ortografía vigente). |
| captions | subtítulos (para sordos) | ⚠️ | subtítulos | Valorar si «(para sordos)» sobra. |
| audio description | audiodescripción | ✅ |  |  |
| transcript |  | ⚠️ | transcripción (candidata) |  |
| data table |  | ⚠️ | tabla de datos (candidata) |  |
| link |  | ⚠️ | enlace (candidata) | Sidar usa «enlace» en «propósito del enlace», «contexto del enlace…». |
| label | etiqueta | ✅ |  |  |
| error |  | ⚠️ | error (candidata) |  |
| heading |  | ⚠️ | encabezado (candidata) | Sidar SC 2.4.6: «Encabezados y etiquetas»; GL dejó abierto encabezado/cabeceira. |
| keyboard interface | interfaz de teclado | ✅ |  |  |
| keyboard shortcut |  | ⚠️ | atajo de teclado (candidata) | 2.1; SC 2.1.4 candidata «Atajos de teclas de caracteres». |
| focus | foco | ✅ |  | Atestiguado en títulos Sidar (2.4.7 «Foco visible», 2.4.3 «Orden del foco», 2.1.2 «Sin trampas para el foco del teclado»). |
| focus indicator |  | ⚠️ | indicador de foco (candidata) | 2.2. |
| pointer |  | ⚠️ | puntero (candidata) | 2.1; SC candidatas «Gestos de puntero», «Cancelación del puntero», «puntero único». |
| dragging movement |  | ⚠️ | movimiento de arrastre (en uso en el andamiaje) | 2.2. |
| target (pointer) |  | ⚠️ | objetivo (en uso en el andamiaje) | GL 6-nov descartó «diana» y fijó «obxectivo»; 2.5.5/2.5.8 candidatas «Tamaño del objetivo». |
| minimum bounding box |  | ⚠️ | caja delimitadora mínima (candidata) | 2.2. |
| perimeter |  | ⚠️ | perímetro (candidata) | 2.2. |
| cognitive function test |  | ⚠️ | prueba de función cognitiva (en uso en el andamiaje) | 2.2. |
| session |  | ⚠️ | sesión (candidata) |  |
| relative luminance | luminosidad relativa | ⚠️ | luminancia relativa | La calculadora y el uso técnico actual dicen «luminancia» (GL la usó). Decidir. |
| contrast ratio | relación de contraste | ⚠️ | ratio de contraste | GL 24-nov: «ratio de contraste». Decidir. |
| CSS pixels |  | ⚠️ | píxeles CSS | 2.1; ¿«CSS pixels» con lang="en"? Confirmar convención (GL dejó la duda abierta). |
| viewport | vista | ⚠️ | viewport (sin traducir) | GL mantuvo «viewport» como término definido y en la nota de 1.4.10. Decidir. |
| zoom |  | ⚠️ | zoom (candidata) |  |
| orientation |  | ⚠️ | orientación (candidata) | 2.1. |
| input purpose |  | ⚠️ | propósito de la entrada (en uso en el andamiaje) | Coherente con Sidar «propósito del enlace»; GL usó «finalidade da entrada». Decidir. |
| consistent help |  | ⚠️ | ayuda coherente (en uso en el andamiaje) | 2.2. |
| redundant entry |  | ⚠️ | entrada redundante (en uso en el andamiaje) | 2.2. |
| accessible authentication |  | ⚠️ | autenticación accesible (en uso en el andamiaje) | 2.2. |
| language of a page | idioma | ⚠️ | idioma de la página | Sidar SC 3.1.1 «Idioma de la página»; Sidar mezcla «idioma» y «lenguaje» (sección «…parcial - Lenguaje»). Decidir. |

## Cadena UI de fixup.js (las únicas 3 cadenas)

| EN | ES | | Propuesto | Nota |
|---|---|---|---|---|
| Collapse Sidebar | | ⚠️ | | Referencia GL: «Contraer/Despregar a barra lateral», «Ir ao índice de contidos». |
| Pop Out Sidebar | | ⚠️ | | Referencia GL: «Contraer/Despregar a barra lateral», «Ir ao índice de contidos». |
| Jump to Table of Contents | | ⚠️ | | Referencia GL: «Contraer/Despregar a barra lateral», «Ir ao índice de contidos». |

## Cadena UI del export (paso 5)

| EN | ES | | Propuesto | Nota |
|---|---|---|---|---|
| Permalink | | ⚠️ | Enlace permanente | Candidata, sin decidir. |
| Referenced in: | | ⚠️ | Mencionado en: | Candidata, sin decidir. |
| Understanding | | ⚠️ | Comprender | Candidata, sin decidir. |
| How to Meet | | ⚠️ | Cómo cumplir | Candidata, sin decidir. |
| Table of Contents | | ⚠️ | Índice de contenidos | Candidata, sin decidir. |
| Example / Example N (marcador de sección) | | ⚠️ | Ejemplo / Ejemplo N | Candidata, sin decidir. |
| Note / Note N (generado por ReSpec) | | ⚠️ | Nota / Nota N | Candidata, sin decidir. |
| Success Criterion N (secno generado) | | ⚠️ | Criterio de Éxito N (el andamiaje ya usa «Criterios de Éxito» en prosa) | Candidata, sin decidir. |
| definition / Activate to close this dialog | | ⚠️ | definición / Activar para cerrar este diálogo | Candidata, sin decidir. |
| New (clase change, sólo 2.2) | | ⚠️ | Nuevo | Candidata, sin decidir. |

## Criterios de éxito (títulos EN → ES)

### Criterios de éxito WCAG 2.0 (base Sidar): `guidelines/sc/20` (61 fragmentos)

| SC | EN | ES (Sidar) | | Propuesto | Nota |
|---|---|---|---|---|---|
| 3.1.4 | Abbreviations | Abreviaturas | ✅ |  |  |
| 1.4.2 | Audio Control | Control del audio | ✅ |  |  |
| 1.2.3 | Audio Description or Media Alternative (Prerecorded) | Audiodescripción o Medio Alternativo (grabado) | ✅ |  |  |
| 1.2.5 | Audio Description (Prerecorded) | Audiodescripción (grabado) | ✅ |  |  |
| 1.2.1 | Audio-only and Video-only (Prerecorded) | Sólo audio y sólo vídeo (grabado) | ✅ |  |  |
| 1.2.9 | Audio-only (Live) | Sólo audio (en directo) | ✅ |  |  |
| 2.4.1 | Bypass Blocks | Evitar bloques | ⚠️ |  | EN «Bypass Blocks»; GL: «Saltar Bloques». «Evitar bloques» puede ser ambiguo. |
| 1.2.4 | Captions (Live) | Subtítulos (en directo) | ✅ |  |  |
| 1.2.2 | Captions (Prerecorded) | Subtítulos (grabados) | ✅ |  |  |
| 3.2.5 | Change on Request | Cambios a petición | ✅ |  |  |
| 3.2.4 | Consistent Identification | Identificación coherente | ✅ |  |  |
| 3.2.3 | Consistent Navigation | Navegación coherente | ✅ |  |  |
| 1.4.6 | Contrast (Enhanced) | Contraste (mejorado) | ✅ |  |  |
| 1.4.3 | Contrast (Minimum) | Contraste (mínimo) | ✅ |  |  |
| 3.3.1 | Error Identification | Identificación de errores | ✅ |  |  |
| 3.3.6 | Error Prevention (All) | Prevención de errores (todos) | ✅ |  |  |
| 3.3.4 | Error Prevention (Legal, Financial, Data) | Prevención de errores (legales, financieros, datos) | ✅ |  |  |
| 3.3.3 | Error Suggestion | Sugerencias ante errores | ⚠️ |  | Sidar usa plural «Sugerencias ante errores»; GL: singular «Suxestión de Erro». Decidir. |
| 1.2.7 | Extended Audio Description (Prerecorded) | Audiodescripción ampliada (grabada) | ✅ |  |  |
| 2.4.3 | Focus Order | Orden del foco | ✅ |  |  |
| 2.4.7 | Focus Visible | Foco visible | ✅ |  |  |
| 2.4.6 | Headings and Labels | Encabezados y etiquetas | ✅ |  |  |
| 3.3.5 | Help | Ayuda | ✅ |  |  |
| 1.4.9 | Images of Text (No Exception) | Imágenes de texto (sin excepciones) | ✅ |  |  |
| 1.4.5 | Images of Text | Imágenes de texto | ✅ |  |  |
| 1.3.1 | Info and Relationships | Información y relaciones | ✅ |  |  |
| 2.2.4 | Interruptions | Interrupciones | ✅ |  |  |
| 2.1.3 | Keyboard (No Exception) | Teclado (sin excepciones) | ✅ |  |  |
| 2.1.1 | Keyboard | Teclado | ✅ |  |  |
| 3.3.2 | Labels or Instructions | Etiquetas o instrucciones | ✅ |  |  |
| 3.1.1 | Language of Page | Idioma de la página | ✅ |  |  |
| 3.1.2 | Language of Parts | Idioma de las partes | ✅ |  |  |
| 2.4.4 | Link Purpose (In Context) | Propósito de los enlaces (en contexto) | ✅ |  |  |
| 2.4.9 | Link Purpose (Link Only) | Propósito de los enlaces (sólo enlaces) | ✅ |  |  |
| 2.4.8 | Location | Ubicación | ✅ |  |  |
| 1.4.7 | Low or No Background Audio | Sonido de fondo bajo o ausente | ✅ |  |  |
| 1.3.2 | Meaningful Sequence | Secuencia significativa | ✅ |  |  |
| 1.2.8 | Media Alternative (Prerecorded) | Medio alternativo (grabado) | ✅ |  |  |
| 2.4.5 | Multiple Ways | Múltiples vías | ✅ |  |  |
| 4.1.2 | Name, Role, Value | Nombre, función, valor | ⚠️ |  | Sidar usa «función» por role (ver fila de término); GL 24-nov decidió «rol». |
| 2.1.2 | No Keyboard Trap | Sin trampas para el foco del teclado | ⚠️ |  | GL 6-nov eligió «Sin Trampa de Teclado»; Sidar es más literal. Decidir. |
| 2.2.3 | No Timing | Sin tiempo | ✅ |  |  |
| 1.1.1 | Non-text Content | Contenido no textual | ✅ |  |  |
| 3.2.1 | On Focus | Al recibir el foco | ✅ |  |  |
| 3.2.2 | On Input | Al recibir entradas | ✅ |  |  |
| 2.4.2 | Page Titled | Titulado de páginas | ⚠️ |  | «Titulado de páginas» es forzado; propuesto «Páginas con título» (GL: «Páxina con título»). |
| 4.1.1 | Parsing (Obsolete and removed) | Procesamiento | ⚠️ |  | Obsoleto y retirado; se traduce igualmente. GL: «Análise»; Sidar: «Procesamiento». Decidir. |
| 2.2.2 | Pause, Stop, Hide | Poner en pausa, detener, ocultar | ⚠️ |  | GL: «Pausar, Deter, Ocultar»; Sidar: «Poner en pausa…». Decidir. |
| 3.1.6 | Pronunciation | Pronunciación | ✅ |  |  |
| 2.2.5 | Re-authenticating | Re-autentificación | ⚠️ |  | Ortografía vigente: «Reautenticación» (GL usó esa forma); Sidar: «Re-autentificación». |
| 3.1.5 | Reading Level | Nivel de lectura | ✅ |  |  |
| 1.4.4 | Resize Text | Cambio de tamaño del texto | ✅ |  |  |
| 2.4.10 | Section Headings | Encabezados de sección | ✅ |  |  |
| 1.3.3 | Sensory Characteristics | Características sensoriales | ✅ |  |  |
| 1.2.6 | Sign Language (Prerecorded) | Lengua de señas (grabado) | ✅ |  |  |
| 2.3.1 | Three Flashes or Below Threshold | Umbral de tres destellos o menos | ✅ |  |  |
| 2.3.2 | Three Flashes | Tres destellos | ✅ |  |  |
| 2.2.1 | Timing Adjustable | Tiempo ajustable | ⚠️ |  | GL: «Temporización Axustable»; Sidar: «Tiempo ajustable». Decidir. |
| 3.1.3 | Unusual Words | Palabras inusuales | ✅ |  |  |
| 1.4.1 | Use of Color | Uso del color | ✅ |  |  |
| 1.4.8 | Visual Presentation | Presentación visual | ✅ |  |  |

### Criterios de éxito añadidos en 2.1: `guidelines/sc/21` (18 fragmentos)

| SC | EN | ES (Sidar) | | Propuesto | Nota |
|---|---|---|---|---|---|
| 2.3.3 | Animation from Interactions |  | ⚠️ | Animación de las interacciones (candidata) |  |
| — | Change of Content |  | ⚠️ |  | Fragmento sin SC asociado en wcag.json (residuo del fuente w3c); se lista como en el checklist. |
| 2.1.4 | Character Key Shortcuts |  | ⚠️ | Atajos de teclas de caracteres (candidata) |  |
| 2.5.6 | Concurrent Input Mechanisms |  | ⚠️ | Mecanismos de Entrada Simultánea (en uso en el andamiaje) |  |
| 1.4.13 | Content on Hover or Focus |  | ⚠️ | Contenido al pasar el puntero o recibir el foco (candidata) |  |
| 1.3.5 | Identify Input Purpose |  | ⚠️ | Identificar el Propósito de la Entrada (en uso en el andamiaje) |  |
| 1.3.6 | Identify Purpose |  | ⚠️ | Identificar el propósito (candidata) |  |
| 2.5.3 | Label in Name |  | ⚠️ | Etiqueta en el nombre (candidata) |  |
| 2.5.4 | Motion Actuation |  | ⚠️ | Activación por movimiento (candidata) |  |
| 1.4.11 | Non-text Contrast |  | ⚠️ | Contraste de elementos no textuales (candidata) |  |
| 1.3.4 | Orientation |  | ⚠️ | Orientación (candidata) |  |
| 2.5.2 | Pointer Cancellation |  | ⚠️ | Cancelación del puntero (candidata) |  |
| 2.5.1 | Pointer Gestures |  | ⚠️ | Gestos de puntero (candidata) |  |
| 1.4.10 | Reflow |  | ⚠️ | Reajuste (candidata) |  |
| 4.1.3 | Status Messages |  | ⚠️ | Mensajes de estado (candidata) |  |
| 2.5.5 | Target Size (Enhanced) |  | ⚠️ | Tamaño del objetivo (Mejorado) (candidata) |  |
| 1.4.12 | Text Spacing |  | ⚠️ | Espaciado del texto (candidata) |  |
| 2.2.6 | Timeouts |  | ⚠️ | Tiempos Límite (en uso en el andamiaje) |  |

### Criterios de éxito añadidos en 2.2: `guidelines/sc/22` (9 fragmentos)

| SC | EN | ES (Sidar) | | Propuesto | Nota |
|---|---|---|---|---|---|
| 3.3.9 | Accessible Authentication (Enhanced) |  | ⚠️ | Autenticación accesible (Mejorado) (en uso en el andamiaje) |  |
| 3.3.8 | Accessible Authentication (Minimum) |  | ⚠️ | Autenticación accesible (Mínimo) (en uso en el andamiaje) |  |
| 3.2.6 | Consistent Help |  | ⚠️ | Ayuda coherente (en uso en el andamiaje) |  |
| 2.5.7 | Dragging Movements |  | ⚠️ | Movimientos de arrastre (en uso en el andamiaje) |  |
| 2.4.13 | Focus Appearance |  | ⚠️ | Apariencia del foco (en uso en el andamiaje) |  |
| 2.4.12 | Focus Not Obscured (Enhanced) |  | ⚠️ | Foco no oculto (Mejorado) (en uso en el andamiaje) |  |
| 2.4.11 | Focus Not Obscured (Minimum) |  | ⚠️ | Foco no oculto (Mínimo) (en uso en el andamiaje) |  |
| 3.3.7 | Redundant Entry |  | ⚠️ | Entrada redundante (en uso en el andamiaje) |  |
| 2.5.8 | Target Size (Minimum) |  | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |

## Definiciones (términos EN → ES)

### Definiciones WCAG 2.0 (base Sidar): `guidelines/terms/20` (83 fragmentos)

| EN | ES (Sidar) | | Propuesto | Nota |
|---|---|---|---|---|
| abbreviation | abreviaturas | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Sidar la usa también como título de SC 3.1.4. |
| accessibility supported | compatible con la accesibilidad | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Uso posterior: «con soporte de accesibilidad»; GL: «compatibilidade coas tecnoloxías de apoio». |
| alternative for time-based media | alternativa para los medios tempodependientes | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | «tempodependiente» es calco de Sidar; alternativa «medios dependientes del tiempo». |
| ambiguous to users in general | ambiguo para los usuarios en general | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| ASCII art | arte ASCII | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| assistive technology | ayudas técnicas | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Uso actual mayoritario: «tecnologías de ayuda/asistencia/apoyo» (GL 24-nov: «tecnoloxía de apoio»). Decidir. |
| audio description | audiodescripción | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| audio-only | sólo audio | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Actualizar «sólo»→«solo» (ortografía vigente; Sidar es de 2009). |
| audio | audio | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| blinking | parpadeo | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| blocks of text | bloques de texto | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| CAPTCHA | CAPTCHA | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| captions | subtítulos (para sordos) | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Valorar si «(para sordos)» sobra en 2.2 (GL: «subtítulos»). |
| changes of context | cambios en el contexto | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Alternativa moderna: «cambios de contexto» (usada en GL). |
| conformance | conformidad | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| conforming alternate version | versión alternativa conforme | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| content | contenido | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Sidar glosa «contenido (contenido Web)». |
| context-sensitive help | ayuda dependiente del contexto | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Alternativa: «ayuda sensible al contexto» (usada en GL). |
| contrast ratio | relación de contraste | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | GL 24-nov: «ratio de contraste». Decidir entre «relación» y «ratio». |
| correct reading sequence | secuencia correcta de lectura | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| emergency | emergencia | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| essential | esencial | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| extended audio description | audiodescripción ampliada | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| flash | destello | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | GL mantuvo «flash» (plural «flashes», decisión 24-nov). «Destello» arrastra 1.2.x/2.3.x completos. Decidir. |
| functionality | funcionalidad | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| general flash and red flash thresholds | umbral de destello general y de destello rojo | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Plural en títulos: «umbrales…». Ligado a la decisión flash/destello. |
| human language | idioma | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Alternativa: «lenguaje humano». Ligado a language of a page. |
| idiom | expresión idiomática | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| image of text | imágenes de texto | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Sidar en plural; EN es singular «image of text». Decidir concordancia. |
| informative | informativo | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| input error | error en la entrada de datos | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Alternativa más corta: «error de entrada» (usada en GL). |
| jargon | jerga | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| keyboard interface | interfaz de teclado | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | MouseKeys y valores de teclado quedan en inglés. |
| label | etiqueta | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| large scale | gran tamaño (texto) | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | GL tanda 1: «a gran escala» / «Texto Grande». Decidir. |
| legal commitments | compromisos legales | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| link purpose | propósito del enlace | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| live | en directo | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| lower secondary education level | nivel mínimo de educación secundaria | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Literal EN: «nivel de educación secundaria inferior» (usado en GL). |
| mechanism | mecanismo | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| media alternative for text | contenido multimedia alternativo al texto | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| name | nombre | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| navigated sequentially | navegada secuencialmente | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| non-text content | contenido no textual | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| normative | normativo | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| on a full-screen window | en una ventana a pantalla completa | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| paused | pausar | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Sidar usa infinitivo; EN es participio «paused» («en pausa»/«pausado»). Decidir. |
| prerecorded | grabado | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Sidar usa «(grabado)» en títulos SC; valorar «grabado previamente» o mantener el estilo Sidar. |
| presentation | presentación | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| primary education level | nivel de educación primario | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Alternativa: «nivel de educación primaria». |
| process | proceso | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| programmatically determined link context | contexto del enlace determinado por software | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Ligado a programmatically determined. |
| programmatically determined | determinado por software | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Uso actual: «determinado programáticamente/por código» (GL: «determinado programaticamente»). Sidar añade «(determinable por software)». Decidir. |
| programmatically set | especificado por software | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | GL: «establecido programaticamente». Ligado a programmatically determined. |
| pure decoration | simple decoración | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Alternativa: «decoración pura» (usada en GL). |
| real-time event | evento en tiempo real | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| relationships | relaciones | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| relative luminance | luminosidad relativa | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Uso técnico actual: «luminancia relativa» (GL la usó; también la calculadora relative-luminance.html). Decidir. |
| relied upon | de la que se depende | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Sidar: «de la que se depende (tecnología)». GL: «basearse en». Decidir. |
| role | función | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | GL 24-nov: «rol» (título 4.1.2 y definición); en código role= no se traduce. Decidir. |
| same functionality | misma funcionalidad | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| same relative order | mismo orden relativo | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| satisfies a success criterion | satisface un criterio de conformidad | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Sidar llama «criterio de conformidad» al SC; el proyecto usa «criterio de éxito». Decidir y alinear. |
| section | sección | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| set of web pages | conjunto de páginas web | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Término 2.1 en el repositorio, pero Sidar 2.0 ya lo emplea. |
| sign language interpretation | interpretación en lengua de señas | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Ligado a sign language. |
| sign language | lengua de señas | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | España también usa «lengua de signos». Decidir. |
| specific sensory experience | experiencia sensorial específica | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| structure | estructura | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| supplemental content | contenido suplementario | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Alternativa: «contenido complementario» (usada en GL). |
| synchronized media | multimedia sincronizado | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | GL: «medios sincronizados». Decidir. |
| technology | tecnología | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Sidar glosa «tecnología (contenido web)». |
| text alternative | alternativa textual | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| text | texto | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| used in an unusual or restricted way | usadas de modo inusual o restringido | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Sidar en plural; EN singular «used…». Ajustar concordancia al aplicarla. |
| user agent | aplicaciones de usuario | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Uso actual mayoritario: «agentes de usuario» (GL: «axente de usuario»). Decidir. |
| user-controllable | controlables por el usuario | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Sidar en plural; EN singular. Ajustar concordancia al aplicarla. |
| user interface component | componente de la interfaz de usuario | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| video-only | sólo vídeo | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | Actualizar «sólo»→«solo» (ortografía vigente). |
| video | vídeo | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | «vídeo» (España) vs «video» (América); decidir convención para toda la traducción. |
| viewport | vista | ⚠️ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) | GL mantuvo «viewport» sin traducir (término definido y nota de 1.4.10). Decidir. |
| visually customized | visualmente configurable | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |
| web page | página web | ✅ | Tamaño del objetivo (Mínimo) (en uso en el andamiaje) |  |

### Definiciones añadidas en 2.1: `guidelines/terms/21` (14 fragmentos)

| EN | ES (Sidar) | | Propuesto | Nota |
|---|---|---|---|---|
| CSS pixel |  | ⚠️ | píxel CSS (candidata) |  |
| down-event |  | ⚠️ |  |  |
| keyboard shortcut |  | ⚠️ | atajo de teclado (candidata) |  |
| motion animation |  | ⚠️ | animación de movimiento (en uso en el andamiaje) |  |
| pointer input |  | ⚠️ | entrada de puntero (candidata) |  |
| region |  | ⚠️ | región (candidata) |  |
| set of web pages | conjunto de páginas web | ✅ | región (candidata) | Término 2.1 en el repositorio, pero Sidar 2.0 ya lo emplea. |
| single pointer |  | ⚠️ | puntero único (en uso en el andamiaje) |  |
| state |  | ⚠️ | estado (candidata) |  |
| status message |  | ⚠️ | mensaje de estado (candidata) |  |
| style property |  | ⚠️ | propiedad de estilo (candidata) |  |
| target |  | ⚠️ | objetivo (candidata) |  |
| up-event |  | ⚠️ |  |  |
| user inactivity |  | ⚠️ | inactividad del usuario (candidata) |  |

### Definiciones añadidas en 2.2: `guidelines/terms/22` (5 fragmentos)

| EN | ES (Sidar) | | Propuesto | Nota |
|---|---|---|---|---|
| cognitive function test |  | ⚠️ | prueba de función cognitiva (en uso en el andamiaje) |  |
| dragging movement |  | ⚠️ | movimiento de arrastre (en uso en el andamiaje) |  |
| focus indicator |  | ⚠️ | indicador de foco (candidata) |  |
| minimum bounding box |  | ⚠️ | caja delimitadora mínima (candidata) |  |
| perimeter |  | ⚠️ | perímetro (candidata) |  |

## Registro de decisiones

Formato heredado de `docs/glosario-gl.md`: cada resolución (revisión
humana, consulta externa o decisión de coordinación) se añade aquí como
tabla fechada, se marca en su fila (✅/⚠️) y sólo entonces se propaga a
los borradores. Nada registrado aún: el sembrado de hoy es el punto de
partida.

