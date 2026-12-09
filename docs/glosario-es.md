# Glosario EN → ES, referencia canónica del proyecto

> **Sembrado inicial (2026-12-09), gemelo español de [`kinti/wcag22-gl`](https://github.com/kinti/wcag22-gl).**
> **Consolidado 2026-12-09** tras los lotes b1-b4 (sc/20-22), t1-t6 (terms/20-22) y la pasada de
> consolidación: las columnas «ES (Sidar)» de las tablas de títulos y definiciones reflejan AHORA lo que
> el árbol `work/guidelines` dice realmente (h4 reales y `<dt>` reales, extraídos mecánicamente), no la
> propuesta semilla. Cada decisión nueva se añade aquí ANTES de entrar en un borrador; el QA de
> coherencia grepea contra este fichero. La única fuente normativa y de traducción es la original
> inglesa; el gallego (`docs/glosario-gl.md`, que se conserva como referencia de método) NUNCA es fuente
> de traducción.
>
> **Semilla:** la referencia española 2.0 de **Fundación Sidar** (caché local
> `docs/es-sidar/`, extraída con `tools/gen_es_cache.py`; material con
> copyright propio, no se reparte). El mapa Sidar (`es.json`, 61 entradas) cubre los SC 2.0; no cubre
> 2.1/2.2 ni la voz «criterio»: esas filas quedan con ⚠️ y la forma en uso.
>
> Marcas: ✅ forma ratificada — el mapa Sidar respalda la forma en uso (recuento en la Nota) ·
> ⚠️ abierta a revisión (la forma indicada «en uso» es la que dice el texto hoy). Lo «Propuesto» nunca
> es decisión; solo entra cuando se mueve a la columna ES con su marca.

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
- **Separador decimal: PUNTO** (no coma), igual que el EN; los numerales EN
  permanecen byte-idénticos (regla de paridad numérica del checker). Decisión de
  consolidación; los lotes t-batch la aplicaron así y sc/20-terms/20-21 se corrigieron
  (1,5→1.5; 1,2/1,5→1.2/1.5; 0,0213→0.0213).

## Decisiones de consolidación (2026-12-09, vinculantes hasta revisión humana)

| EN | ES fijada | Evidencia |
|---|---|---|
| Success Criterion (SC) | **criterio de conformidad** | El mapa Sidar (`es.json`) no usa la palabra «criterio» (0); se aplica la primera opción por regla del proyecto y el dt Sidar «satisface un criterio de conformidad» ya estaba en el árbol. Unificado 64× («criterio(s) de éxito» 63 → conformidad; 1 «Criterio de Conformidad» normalizado). El gallego usa «criterio de éxito»: divergencia entre proyectos, no interna. |
| prerecorded | **grabado** | Mapa Sidar: «grabad» ×17, «pregrabad» ×0. dt `dfn-prerecorded` «pregrabado»→«grabado»; «no está pregrabada»→«no está grabada» (real-time-event). Los títulos SC ya usaban «(grabado/grabada)». |
| relied upon (technologies) | **de las que se depende (tecnologías)** | es.json silencio (0); primera opción por regla. dt `dfn-relied-upon` ya lo tenía; unificados los 2 enlaces inline («en las que se confía» en index.html:492; «no sean <a>imprescindibles</a>» en accessibility-supported). El «imprescindibles» sin enlace de la nota sigue siendo prosa normal («pueden ser imprescindibles»), no término. |
| down-event / up-event | **evento de bajada / evento de subida** | es.json silencio; forma ya usada en 2.5.1/2.5.2 (4+3). dt de terms/21 fijado; también los `<a>` inline de dragging-movement. |
| Reflow | **Reorganización** | Duda del lote b4 («Reajuste») resuelta por decisión de consolidación; h4 y prosa ya usaban «Reorganización» (1 forma, 0 variantes). |
| Parsing (Obsolete and removed) | **Procesamiento (Obsoleto y eliminado)** | h4 de sc/20 corregido («Procesamiento» a secas) y mención del índice («4.1.1 Procesamiento») alineadas con el fragmento. |
| Títulos: spine vs fragmento | **el fragmento manda** | 11 menciones del índice corregidas: Autenticación accesible (mínima)/(mejorada) ×5 + paréntesis sobrante (línea 791), Foco no ocultado (mínimo)/(mejorado) ×4. Concordancia de género según núcleo: (mínima)/(mejorada) para «autenticación» (f.), (mínimo)/(mejorado) para «tamaño/contraste» (m.). |

## Estructura y principios

| EN | ES (Sidar) | | Propuesto | Nota |
|---|---|---|---|---|
| Web Content Accessibility Guidelines (WCAG) | Pautas de Accesibilidad para el Contenido Web (WCAG) | ✅ |  | Título Sidar 2.0; el título EN completo queda con lang="en" en el disclaimer. |
| guideline | pauta | ✅ |  | Sidar: «Pauta N.N». |
| principle | principio | ✅ |  | Sidar: «Principio N». |
| Success Criterion (SC) | criterio de conformidad | ⚠️ |  | es.json silencio (0 «criterio»); fijado por decisión de consolidación (ver tabla anterior). El dt Sidar «satisfies a success criterion» ya decía «criterio de conformidad». Paralelo GL «criterio de éxito»: divergencia entre proyectos. |
| Level A / AA / AAA | Nivel A / AA / AAA | ✅ |  | «Level»→«Nivel» siempre; las letras quedan intactas. |
| conformance | conformidad | ✅ |  |  |
| conforms / meeting a SC | satisface / cumplir | ⚠️ |  | Sidar: «satisface un criterio de conformidad»; el dt del árbol usa exactamente esa forma. |
| requirement | requisito | ✅ |  | Sidar: «Requisitos de conformidad». |
| conformance claim / statement | declaración / enunciado | ⚠️ |  | Sidar: «Declaraciones de conformidad» pero «Enunciado de conformidad parcial»; el árbol usa ambos igual que Sidar. Decidir si se unifica. |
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

| EN | ES en uso (dt real) | | Propuesto | Nota |
|---|---|---|---|---|
| user agent | agente de usuario | ⚠️ |  | Divergencia real: lotes usan «agente de usuario» (dt terms/20 y prosa); Sidar usó «aplicaciones de usuario» (es.json ×1, «agente de usuario» ×0). GL: «axente de usuario». Decidir. |
| assistive technology (AT) | tecnología de apoyo | ⚠️ |  | dt terms/20 real. Sidar 1.4.4: «ayudas técnicas»; GL 24-nov: «tecnoloxía de apoio». ⚠️ confirmar cuál se canoniza. |
| author |  | ⚠️ | autor (en uso; sc22: «usuario / autor», sin estilo inclusivo) | Estilo inclusivo por decidir (ver fila «user»). |
| content | contenido | ✅ |  |  |
| web page | página web | ✅ |  |  |
| web site |  | ⚠️ | sitio web (candidata) | Sidar no lo glosa como término. |
| set of web pages | conjunto de páginas web | ✅ |  |  |
| programmatically determined | determinado por software | ⚠️ |  | dt real añade «(determinable por software)», como Sidar. |
| accessibility-supported | con apoyo de accesibilidad | ⚠️ |  | dt real usa la decisión GL 24-nov; Sidar decía «compatible con la accesibilidad» (es.json 0 para la forma en uso). Decidir. |
| platform |  | ⚠️ | plataforma (candidata) |  |
| technology (web technology) | tecnología | ✅ |  | dt «tecnología (contenido web)», como Sidar. |
| user | usuario / autora | ⚠️ |  | sc22: Sidar «usuario» ×23, «usuaria» ×0; el árbol usa «usuario» en general y formas fem. puntuales («autora»). Decidir estilo único. |
| disability |  | ⚠️ | discapacidad (candidata) |  |

## Contenidos y medios (términos transversales)

| EN | ES en uso (dt real) | | Propuesto | Nota |
|---|---|---|---|---|
| text alternative | alternativa de texto | ⚠️ | alternativa textual | dt real diverge de Sidar («alternativa textual»). Decidir. |
| non-text content | contenido no textual | ✅ |  |  |
| time-based media | medios basados en tiempo | ⚠️ |  | dt real diverge de Sidar «medios tempodependientes» (es.json ×3). Decidir. |
| audio-only / video-only | sólo audio / sólo vídeo | ✅ |  | es.json respalda «sólo» con tilde (×5/×3), estilo Sidar (t1 la aplicó). |
| captions | subtítulos | ⚠️ |  | dt real: «subtítulos» (es.json ×5); en el cuerpo del término se conserva «captions»/«subtitles» EN entre «» (t1: ambos traducen igual). Decidir si se simplifica. |
| audio description | audiodescripción | ✅ |  | es.json ×7. |
| transcript |  | ⚠️ | transcripción (candidata) |  |
| data table |  | ⚠️ | tabla de datos (candidata) |  |
| link |  | ⚠️ | enlace (candidata) | Sidar usa «enlace» en «propósito del enlace», «contexto del enlace…». |
| label | etiqueta | ✅ |  |  |
| error |  | ⚠️ | error (candidata) |  |
| heading |  | ⚠️ | encabezado (candidata) | Sidar SC 2.4.6: «Encabezados y etiquetas». |
| keyboard interface | interfaz de teclado | ✅ |  |  |
| keyboard shortcut | atajo de teclado | ⚠️ |  | SC 2.1.4: «Atajos de teclas de caracteres» (b4). |
| focus | foco | ✅ |  | Títulos Sidar 2.4.7/2.4.3/2.1.2. |
| focus indicator | indicador de foco | ⚠️ |  | dt terms/22 real; sc22 lo tomó del término 2.1 del GL. |
| pointer |  | ⚠️ | puntero (en uso) | sc22: «Gestos del puntero» (h4 real), «Cancelación del puntero», «puntero único». |
| dragging movement | movimiento de arrastre | ⚠️ |  | dt terms/22 real, igual que GL. |
| target (pointer) | objetivo | ⚠️ |  | dt terms/21 real («objetivo»); GL 6-nov descartó «diana». |
| minimum bounding box | caja delimitadora mínima | ⚠️ |  | dt terms/22 real (data-lt EN intacto). |
| perimeter | perímetro | ⚠️ |  | dt terms/22 real. |
| cognitive function test | prueba de función cognitiva | ⚠️ |  | dt terms/22 real (sc22: igual que GL; rompecabezas, contraseña). |
| session |  | ⚠️ | sesión (candidata) |  |
| relative luminance | luminancia relativa | ⚠️ |  | dt real y calculadora usan «luminancia»; Sidar «luminosidad» (es.json 0). Decidir. |
| contrast ratio | relación de contraste | ⚠️ |  | dt real y sc22; es.json la respalda (×2). GL 24-nov: «ratio». Divergencia entre proyectos; ⚠️ hasta decisión conjunta. |
| CSS pixels | píxel CSS | ⚠️ |  | dt terms/21 real. Confirmar convención lang="en" para «CSS». |
| viewport | viewport (sin traducir) | ⚠️ |  | Préstamo mantenido (t1: uso Sidar; sc22: ninguno de los 9 SC nuevos lo contiene). dt real: «viewport». Decidir. |
| zoom |  | ⚠️ | zoom (candidata) |  |
| orientation | orientación | ⚠️ |  | h4 real 1.3.4. |
| input purpose | propósito de la entrada | ⚠️ |  | h4 real 1.3.5 «Identificar el propósito de la entrada» (sentence case). Coherente con Sidar «propósito del enlace». |
| consistent help | ayuda coherente | ⚠️ |  | h4 real 3.2.6; sc22: familia «coherent»→«coherente» (diverge del GL «consistente»). |
| redundant entry | entrada redundante | ⚠️ |  | h4 real 3.3.7. |
| accessible authentication | autenticación accesible | ⚠️ |  | h4 reales: (mínima)/(mejorada) — concordancia con núcleo femenino (sc22/b4). |
| language of a page | idioma | ⚠️ | idioma de la página | Sidar SC 3.1.1 «Idioma de la página»; mezcla idioma/lenguaje. Decidir. |

## Cadena UI de fixup.js (las únicas 3 cadenas)

| EN | ES | | Propuesto | Nota |
|---|---|---|---|---|
| Collapse Sidebar | | ⚠️ | | Sin traducir aún en ES. Referencia GL: «Contraer/Despregar a barra lateral». |
| Pop Out Sidebar | | ⚠️ | | Sin traducir aún en ES. |
| Jump to Table of Contents | | ⚠️ | | Sin traducir aún en ES. |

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
| Success Criterion N (secno generado) | | ⚠️ | Criterio de conformidad N | Etiqueta fijada en la consolidación (coherente con la prosa); pendiente de generar el export ES (`make_export.py` aún inyecta «Criterio de Éxito» para GL). |
| definition / Activate to close this dialog | | ⚠️ | definición / Activar para cerrar este diálogo | Candidata, sin decidir. |
| New (clase change, sólo 2.2) | | ⚠️ | Nuevo | Candidata, sin decidir. |

## Criterios de conformidad (títulos EN → ES)

### SC WCAG 2.0 (base Sidar): `guidelines/sc/20` (61 fragmentos)

| SC | EN | ES (h4 real) | | Propuesto | Nota |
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
| 3.3.3 | Error Suggestion | Sugerencias ante errores | ⚠️ |  | Sidar usa plural; GL: singular. Decidir. |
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
| 4.1.2 | Name, Role, Value | Nombre, función, valor | ⚠️ |  | «función» por role; es.json ×3; GL 24-nov decidió «rol». Divergencia entre proyectos. |
| 2.1.2 | No Keyboard Trap | Sin trampas para el foco del teclado | ⚠️ |  | GL 6-nov eligió «Sin Trampa de Teclado»; Sidar más literal. Decidir. |
| 2.2.3 | No Timing | Sin tiempo | ✅ |  |  |
| 1.1.1 | Non-text Content | Contenido no textual | ✅ |  |  |
| 3.2.1 | On Focus | Al recibir el foco | ✅ |  |  |
| 3.2.2 | On Input | Al recibir entradas | ✅ |  |  |
| 2.4.2 | Page Titled | Titulado de páginas | ⚠️ |  | Forzado; propuesto «Páginas con título». |
| 4.1.1 | Parsing (Obsolete and removed) | Procesamiento (Obsoleto y eliminado) | ⚠️ |  | h4 corregido en la consolidación (era «Procesamiento» a secas); el índice alineado. GL: «Análise». Decidir definitivo. |
| 2.2.2 | Pause, Stop, Hide | Poner en pausa, detener, ocultar | ⚠️ |  | GL: «Pausar, Deter, Ocultar». Decidir. |
| 3.1.6 | Pronunciation | Pronunciación | ✅ |  |  |
| 2.2.5 | Re-authenticating | Re-autentificación | ⚠️ |  | Ortografía vigente: «Reautenticación» (GL usó esa forma). Decidir. |
| 3.1.5 | Reading Level | Nivel de lectura | ✅ |  |  |
| 1.4.4 | Resize Text | Cambio de tamaño del texto | ✅ |  |  |
| 2.4.10 | Section Headings | Encabezados de sección | ✅ |  |  |
| 1.3.3 | Sensory Characteristics | Características sensoriales | ✅ |  |  |
| 1.2.6 | Sign Language (Prerecorded) | Lengua de señas (grabado) | ✅ |  |  |
| 2.3.1 | Three Flashes or Below Threshold | Umbral de tres destellos o menos | ✅ |  |  |
| 2.3.2 | Three Flashes | Tres destellos | ✅ |  |  |
| 2.2.1 | Timing Adjustable | Tiempo ajustable | ✅ |  |  |
| 3.1.3 | Unusual Words | Palabras inusuales | ✅ |  |  |
| 1.4.1 | Use of Color | Uso del color | ✅ |  |  |
| 1.4.8 | Visual Presentation | Presentación visual | ✅ |  |  |

### SC añadidos en 2.1: `guidelines/sc/21` (18 fragmentos)

| SC | EN | ES (h4 real) | | Propuesto | Nota |
|---|---|---|---|---|---|
| 2.3.3 | Animation from Interactions | Animación a partir de las interacciones | ⚠️ |  | h4 real (b1-b4, sentence case Sidar). |
| — | Change of Content | Cambio de contenido | ⚠️ |  | Fragmento sin SC en wcag.json (residuo del fuente w3c). |
| 2.1.4 | Character Key Shortcuts | Atajos de teclas de caracteres | ⚠️ |  | h4 real (b4). |
| 2.5.6 | Concurrent Input Mechanisms | Mecanismos de entrada concurrentes | ⚠️ |  | h4 real; alternativa b4: «simultáneos». Descartado «Entrada Simultánea» de la semilla. |
| 1.4.13 | Content on Hover or Focus | Contenido al pasar el puntero o al enfocar | ⚠️ |  | h4 real; dt Hoverable «Permite el hover», préstamo «hover» (b4). |
| 1.3.5 | Identify Input Purpose | Identificar el propósito de la entrada | ⚠️ |  | h4 real (sentence case). |
| 1.3.6 | Identify Purpose | Identificar el propósito | ⚠️ |  | h4 real. |
| 2.5.3 | Label in Name | Etiqueta en el nombre | ⚠️ |  | h4 real. |
| 2.5.4 | Motion Actuation | Activación por movimiento | ⚠️ |  | h4 real. |
| 1.4.11 | Non-text Contrast | Contraste sin texto | ⚠️ |  | h4 real; la semilla proponía «Contraste de elementos no textuales». Decidir definitivo. |
| 1.3.4 | Orientation | Orientación | ⚠️ |  | h4 real. |
| 2.5.2 | Pointer Cancellation | Cancelación del puntero | ⚠️ |  | h4 real. |
| 2.5.1 | Pointer Gestures | Gestos del puntero | ⚠️ |  | h4 real. |
| 1.4.10 | Reflow | Reorganización | ⚠️ |  | Fijado en consolidación (duda b4 «Reajuste» descartada). |
| 4.1.3 | Status Messages | Mensajes de estado | ⚠️ |  | h4 real. |
| 2.5.5 | Target Size (Enhanced) | Tamaño del objetivo (mejorado) | ⚠️ |  | h4 real; género con el núcleo «tamaño» (m.), no con el ejemplo (mejorada) (b4). |
| 1.4.12 | Text Spacing | Espaciado del texto | ⚠️ |  | h4 real. |
| 2.2.6 | Timeouts | Tiempos de espera | ⚠️ |  | h4 real; descartado «Tiempos Límite» de la semilla. |

### SC añadidos en 2.2: `guidelines/sc/22` (9 fragmentos)

| SC | EN | ES (h4 real) | | Propuesto | Nota |
|---|---|---|---|---|---|
| 3.3.9 | Accessible Authentication (Enhanced) | Autenticación accesible (mejorada) | ⚠️ |  | h4 real; índice alineado en la consolidación. |
| 3.3.8 | Accessible Authentication (Minimum) | Autenticación accesible (mínima) | ⚠️ |  | h4 real; índice alineado (incluido el paréntesis sobrante de la línea 791). |
| 3.2.6 | Consistent Help | Ayuda coherente | ⚠️ |  | h4 real; familia «coherente» (sc22). |
| 2.5.7 | Dragging Movements | Movimientos de arrastre | ⚠️ |  | h4 real. |
| 2.4.13 | Focus Appearance | Apariencia del foco | ⚠️ |  | h4 real. |
| 2.4.12 | Focus Not Obscured (Enhanced) | Foco no ocultado (mejorado) | ⚠️ |  | h4 real; «ocultado» (matiz de agencia, sc22); índice corregido («El foco no está oculto» descartado). |
| 2.4.11 | Focus Not Obscured (Minimum) | Foco no ocultado (mínimo) | ⚠️ |  | h4 real; índice corregido. |
| 3.3.7 | Redundant Entry | Entrada redundante | ⚠️ |  | h4 real. |
| 2.5.8 | Target Size (Minimum) | Tamaño del objetivo (mínimo) | ⚠️ |  | h4 real. |

## Definiciones (términos EN → ES)

### Definiciones WCAG 2.0 (base Sidar): `guidelines/terms/20` (83 fragmentos)

| EN | ES (dt real) | | Propuesto | Nota |
|---|---|---|---|---|
| abbreviation | abreviatura | ✅ |  | dt real en singular (Sidar «abreviaturas»); title de SC 3.1.4 «Abreviaturas». |
| accessibility supported | con apoyo de accesibilidad | ⚠️ |  | Decisión GL 24-nov; Sidar: «compatible con la accesibilidad». Decidir. |
| alternative for time-based media | alternativa para los medios basados en tiempo | ⚠️ |  | dt real diverge de Sidar «tempodependientes» (es.json ×3). Decidir. |
| ambiguous to users in general | ambiguo para los usuarios en general | ✅ |  |  |
| ASCII art | arte ASCII | ✅ |  |  |
| assistive technology (as used in this document) | tecnología de apoyo (tal como se usa en este documento) | ⚠️ |  | dt real (decisión GL 24-nov); Sidar: «ayudas técnicas». Decidir. |
| audio description | audiodescripción | ✅ |  | es.json ×7. |
| audio-only | sólo audio | ✅ |  | es.json respalda «sólo» con tilde (×5). |
| audio | audio | ✅ |  |  |
| blinking | parpadeo | ✅ |  |  |
| blocks of text | bloques de texto | ✅ |  |  |
| CAPTCHA | CAPTCHA | ✅ |  |  |
| captions | subtítulos | ⚠️ |  | Cuerpo del término mantiene «captions»/«subtitles» EN entre «» (t1). Decidir. |
| changes of context | cambios de contexto | ✅ |  | dt real = forma moderna (GL); Sidar: «cambios en el contexto». |
| conformance | conformidad | ✅ |  |  |
| conforming alternate version | versión alternativa conforme | ✅ |  | t1: «mecanismo <a>con apoyo de accesibilidad</a>» (anclas permutadas para leer natural). |
| content | contenido (contenido web) | ✅ |  | Como Sidar. |
| context-sensitive help | ayuda sensible al contexto | ⚠️ |  | dt real = alternativa GL; Sidar: «ayuda dependiente del contexto». Decidir. |
| contrast ratio | relación de contraste | ⚠️ |  | es.json ×2 respalda la forma en uso; GL: «ratio». Decidir. |
| correct reading sequence | secuencia de lectura correcta | ✅ |  | Orden real del dt; Sidar: «secuencia correcta de lectura». |
| emergency | emergencia | ✅ |  |  |
| essential | esencial | ✅ |  |  |
| extended audio description | audiodescripción ampliada | ✅ |  |  |
| flash | destello | ⚠️ |  | es.json respalda «destello» (×5) y los títulos 2.3.x lo usan; GL mantuvo «flash» (decisión 24-nov). Divergencia entre proyectos: ⚠️. |
| functionality | funcionalidad | ✅ |  |  |
| general flash and red flash thresholds | umbrales de destello general y de destello rojo | ⚠️ |  | dt real en plural encaja con los títulos 2.3.1. Ligado a flash/destello. |
| human language | lengua humana | ⚠️ |  | dt real diverge de Sidar «idioma» (es.json 0). Decidir. |
| idiom | modismo | ⚠️ |  | dt real diverge de Sidar «expresión idiomática» (es.json 0). Ejemplos intraducibles se conservan en su idioma (t1). Decidir. |
| image of text | imagen de texto | ⚠️ |  | dt real en singular (EN también singular); Sidar en plural. Decidir. |
| informative | informativo | ✅ |  |  |
| input error | error de entrada | ⚠️ |  | dt real (forma corta GL); Sidar: «error en la entrada de datos». Decidir. |
| jargon | jerga | ✅ |  |  |
| keyboard interface | interfaz de teclado | ✅ |  | MouseKeys y valores de teclado quedan en inglés. |
| label | etiqueta | ✅ |  |  |
| large scale (text) | texto grande | ⚠️ |  | dt real diverge de Sidar «gran tamaño (texto)» (es.json 0). Decidir. |
| legal commitments | compromisos legales | ✅ |  |  |
| link purpose | propósito del enlace | ✅ |  |  |
| live | en directo | ✅ |  |  |
| lower secondary education level | nivel de educación secundaria inferior | ⚠️ |  | dt real = literal EN (GL); Sidar: «nivel mínimo de educación secundaria». Decidir. |
| mechanism | mecanismo | ✅ |  |  |
| media alternative for text | medio alternativo para el texto | ⚠️ |  | dt real diverge de Sidar «contenido multimedia alternativo al texto». Decidir. |
| name | nombre | ✅ |  |  |
| navigated sequentially | navegado secuencialmente | ⚠️ |  | dt real; Sidar: «navegada secuencialmente». Concordancia por decidir. |
| non-text content | contenido no textual | ✅ |  |  |
| normative | normativo | ✅ |  |  |
| on a full-screen window | en una ventana a pantalla completa | ✅ |  |  |
| paused | en pausa | ✅ |  | es.json ×1 respalda «en pausa»; Sidar usó infinitivo «pausar» en el dt. |
| prerecorded | grabado | ✅ |  | dt unificado en la consolidación («pregrabado»→«grabado»); es.json «grabad» ×17 / «pregrabad» ×0. |
| presentation | presentación | ✅ |  |  |
| primary education level | nivel de educación primaria | ⚠️ |  | dt real = alternativa GL (concordancia); Sidar: «nivel de educación primario». Decidir. |
| process | proceso | ✅ |  |  |
| programmatically determined link context | contexto del enlace determinado por software | ⚠️ |  | Ligado a programmatically determined. |
| programmatically determined | determinado por software (determinable por software) | ⚠️ |  | dt real añade el inciso, como Sidar. |
| programmatically set | establecido por software | ⚠️ |  | dt real (forma GL); Sidar: «especificado por software». Decidir. |
| pure decoration | decoración pura | ⚠️ |  | dt real = alternativa GL; Sidar: «simple decoración». Decidir. |
| real-time event | evento en tiempo real | ✅ |  | Ejemplo corregido en consolidación: «no está grabada» (antes «pregrabada»). |
| relationships | relaciones | ✅ |  |  |
| relative luminance | luminancia relativa | ⚠️ |  | dt real y calculadora: «luminancia»; Sidar: «luminosidad» (es.json 0). Decidir. |
| relied upon (technologies that are) | de las que se depende (tecnologías) | ⚠️ |  | dt canónico; 2 enlaces inline unificados en consolidación (index «en las que se confía» y accsup «imprescindibles»); Sidar: «de la que se depende (tecnología)» singular; t1 había propuesto «imprescindibles». Decidir definitivo. |
| role | función | ⚠️ |  | dt real + título 4.1.2; es.json ×3; GL 24-nov: «rol». En código `role=` intacto. Divergencia entre proyectos. |
| same functionality | misma funcionalidad | ✅ |  |  |
| same relative order | mismo orden relativo | ✅ |  |  |
| satisfies a success criterion | satisface un criterio de conformidad | ⚠️ |  | dt real coherente con la etiqueta SC fijada (criterio de conformidad). |
| section | sección | ✅ |  |  |
| set of web pages | conjunto de páginas web | ✅ |  |  |
| sign language interpretation | interpretación en lengua de señas | ⚠️ |  | Ligado a sign language. |
| sign language | lengua de señas | ⚠️ |  | es.json ×2 respalda; España también usa «lengua de signos». Decidir. |
| specific sensory experience | experiencia sensorial específica | ✅ |  |  |
| structure | estructura | ✅ |  |  |
| supplemental content | contenido complementario | ⚠️ |  | dt real (forma GL); Sidar: «contenido suplementario» (es.json 0). Decidir. |
| synchronized media | medios sincronizados | ⚠️ |  | dt real (forma GL); Sidar: «multimedia sincronizado» (es.json 0 para la forma en uso). Decidir. |
| technology | tecnología (contenido web) | ✅ |  | Como Sidar. |
| text alternative | alternativa de texto | ⚠️ |  | dt real diverge de Sidar «alternativa textual». Decidir. |
| text | texto | ✅ |  |  |
| used in an unusual or restricted way | usadas de una manera inusual o restringida | ⚠️ |  | dt real (participio plural fem.); EN singular. Decidir concordancia. |
| user agent | agente de usuario | ⚠️ |  | dt real del lote; Sidar: «aplicaciones de usuario» (es.json ×1). Divergencia: ver sección Actores. |
| user-controllable | controlable por el usuario | ⚠️ |  | dt real en singular; Sidar en plural. Decidir concordancia. |
| user interface component | componente de interfaz de usuario | ✅ |  | dt real sin «de la»; Sidar: «componente de la interfaz de usuario». |
| video-only | sólo vídeo | ✅ |  | es.json ×3 respalda «sólo» con tilde. |
| video | vídeo | ⚠️ |  | «vídeo» (España) vs «video» (América); decidir convención. |
| viewport | viewport | ⚠️ |  | Préstamo sin traducir (t1, uso Sidar). Decidir. |
| visually customized | personalizable visualmente | ⚠️ |  | dt real diverge de Sidar «visualmente configurable». Decidir. |
| web page | página web | ✅ |  |  |

### Definiciones añadidas en 2.1: `guidelines/terms/21` (14 fragmentos)

| EN | ES (dt real) | | Propuesto | Nota |
|---|---|---|---|---|
| CSS pixel | píxel CSS | ⚠️ |  | dt real. Confirmar lang="en" para «CSS». |
| down-event | evento de bajada | ⚠️ |  | dt fijado en consolidación; en uso en 2.5.1/2.5.2 (×4) y en dragging-movement. |
| keyboard shortcut | atajo de teclado | ⚠️ |  | dt real. |
| motion animation | animación de movimiento | ⚠️ |  | dt real. |
| pointer input | entrada de puntero | ⚠️ |  | dt real. |
| region | región | ⚠️ |  | dt real. |
| set of web pages | conjunto de páginas web | ✅ |  |  |
| single pointer | puntero único | ⚠️ |  | dt real (sc22). |
| state | estado | ⚠️ |  | dt real. |
| status message | mensaje de estado | ⚠️ |  | dt real. |
| style property | propiedad de estilo | ⚠️ |  | dt real. |
| target | objetivo | ⚠️ |  | dt real; GL 6-nov descartó «diana». |
| up-event | evento de subida | ⚠️ |  | dt fijado en consolidación; en uso ×3. |
| user inactivity | inactividad del usuario | ⚠️ |  | dt real. |

### Definiciones añadidas en 2.2: `guidelines/terms/22` (5 fragmentos)

| EN | ES (dt real) | | Propuesto | Nota |
|---|---|---|---|---|
| cognitive function test | prueba de función cognitiva | ⚠️ |  | dt real (data-lt EN intacto). |
| dragging movements | movimiento de arrastre | ⚠️ |  | dt real (data-lt EN intacto). |
| focus indicator | indicador de foco | ⚠️ |  | dt real. |
| bounding boxes | caja delimitadora mínima | ⚠️ |  | dt real (data-lt «bounding boxes|bounding box» EN intacto). |
| perimeter | perímetro | ⚠️ |  | dt real. |

## Registro de decisiones

Formato heredado de `docs/glosario-gl.md`: cada resolución (revisión
humana, consulta externa o decisión de coordinación) se añade aquí como
tabla fechada, se marca en su fila (✅/⚠️) y sólo entonces se propaga a
los borradores.

### 2026-12-09 — consolidación lotes b1-b4 + t1-t6

1. **criterio de conformidad** unificado en todo el árbol (64 sustituciones; ver tabla de arriba).
2. **grabado** para *prerecorded* (dt + prosa; palabra del mapa Sidar).
3. **de las que se depende** para *relied upon* (dt + 2 enlaces inline; «imprescindibles» sin enlace sigue siendo prosa).
4. **evento de bajada / evento de subida** como dt de down-event/up-event (terms/21) y en `<a>` inline.
5. **Reorganización** para *Reflow* (duda b4 resuelta).
6. h4 4.1.1 «Procesamiento (Obsoleto y eliminado)» + mención del índice alineada.
7. 11 menciones de títulos del índice corregidas (fragmento manda): auth (mínima)/(mejorada), foco no ocultado, paréntesis sobrante de la línea 791.
8. **Separador decimal: punto** (4 numerales corregidos: 1,5→1.5 ×2; 1,2→1.2 y 1,5→1.5 en large-scale; 0,0213→0.0213 en css-pixel). Numerales EN byte-idénticos; paridad numérica verificada (0 fallos).
9. Glosario recalibrado contra los h4 y dt REALES del árbol (esta pasada); columnas «Propuesto» contaminadas de la semilla eliminadas.
