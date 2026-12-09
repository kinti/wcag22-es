# Notas del lote EN→ES: SC nuevos de WCAG 2.2 (work/guidelines/sc/22/)

Fecha: 2026-12-09 · Agente: lote piloto de traducción de los 9 SC nuevos (2.2).
Fuente: texto INGLÉS de `source/guidelines/sc/22/` (instantánea de kinti/wcag22-gl,
fijada a WCAG22-20241212, la misma que fija `tools/check_translation.py`). Nunca se
tradujo desde el gallego; el fragmento GL solo se usó como esqueleto de formato
(estructura, ids, hrefs, sangrados, líneas en blanco con espacios, tabs de `p.change`,
espacios finales de los `<dt>`, colas de archivo), replicado byte a byte.
`docs/glosario-es.md` no existía al cerrar este lote (comprobado dos veces).
`docs/es-sidar/es.json` apareció a mitad de sesión (agente paralelo, 61 entradas,
solo WCAG 2.0); las decisiones de abajo se consultaron primero contra la copia
idéntica del checkout hermano y se revalidaron contra esta (3.2.3 «Navegación
coherente», 1.4.6 «Contraste (mejorado)», 2.4.7 «Foco visible» = sin cambios).

## Decisiones de terminología (Sidar primero)

| EN | ES usada | Nota / alternativas |
|---|---|---|
| Consistent (3.3.7 + familia) | coherente | Sidar 3.2.3/3.2.4. DIVERGE del GL («axuda consistente», glosario GL). Propuesta: «coherente» para toda la familia de SC consistent en ES. ⚠️ decisión de coordinación |
| target (puntero, 2.5.8) | objetivo | Coincide con la decisión GL 6-nov («diana» descartada). Alt.: destino |
| Focus Not Obscured | Foco no ocultado | Participio «ocultado» (matiz de agencia: lo oculta el contenido del autor) en título y cuerpo. Alts.: oculto, oscurecido |
| contrast ratio | relación de contraste | Sidar 1.4.3/1.4.6. El GL usa «ratio» (ni la RAG lo recoge); ES vuelve al término Sidar |
| (Minimum) / (Enhanced) en títulos | (mínimo)/(mejorado), concordancia de género: (mínima)/(mejorada) | Patrón Sidar «Contraste (mínimo)/(mejorado)»; minúsculas entre paréntesis; títulos SC en «sentence case» (estilo Sidar), no Title Case como el GL |
| user / author | usuario / autor | Sidar (usuario ×23, «usuaria» ×0). El GL fue inclusivo («persoa usuaria», decisión ILG pendiente allí también). ⚠️ decisión de proyecto para ES |
| keyboard focus / focus indicator | foco del teclado / indicador de foco | Sidar 2.4.7 («el indicador del foco del teclado»); «indicador de foco» coincide con el término 2.2 del GL |
| assistive technology | tecnología de apoyo | Coincide con la decisión GL 24-nov (que se alineó con el ES «apoyo»); Sidar 1.4.4 dice «ayudas técnicas». ⚠️ confirmar cuál de las dos se canoniza en ES |
| cognitive function test | prueba de función cognitiva | Igual que GL. puzzle → rompecabezas (alt.: puzle); password → contraseña |
| auto-populated | autocompletada | Alt.: rellenada/autorrellenada automáticamente |
| bounding box | caja delimitadora | Paralelo GL. Alt.: cuadro delimitador (MDN es) |
| single pointer / pointer inputs | puntero único / entradas de puntero | 2.5.8 y 2.5.7 (definiciones 2.1/2.2) |
| line-height | altura de línea | Alt.: interlineado (más tipográfico) |
| sliders / color pickers | controles deslizantes / selectores de color | GL: «deslizadores» literal; ES usa el término usual de interfaz |
| dragging movement | movimiento de arrastre | Igual que GL (término 2.1) |

## Decisiones de estilo

- Comillas latinas «» para citas dentro de la prosa (GL conservó comillas rectas);
  ninguna raya (—) en todo el lote, per norma del lote.
- Los `<dt>` en «sentence case» («Reconocimiento de objetos»), no Title Case GL.
- «de al menos 3:1» sin las comas parentéticas de Sidar («de, al menos, 4.5:1»),
  estilo RAE moderno. ⚠️ barrer por coherencia si se prefiere el estilo Sidar.
- 3.3.7 nota: «is likely to be consistent across pages» → «probablemente sea
  constante entre páginas»: «constante» evita chocar con el término SC «coherente».
- «legally required» → «legalmente exigida» (alt.: requerida).
- «zoom» y «CSS» quedan sin traducir y sin lang="en", igual que el GL; ninguno de
  los 9 fragmentos contiene «viewport».
- "unless a change is initiated by the user" → «a menos que el cambio sea iniciado
  por el usuario» (misma estructura que la frase Sidar de 3.2.3, «…sea provocado…»).

## Verificación hecha

- ids, hrefs (#dfn-*), clases y contador de etiquetas idénticos al fragmento GL.
- Paridad numérica contra la fuente EN (regla de check_translation.py): pasa en los 9.
- Esqueleto de espacios byte a byte contra el GL (líneas de solo espacios, tabs,
  espacios finales de `<dt>`/`<p>`, sangrado de 6 en dos `<dd>` de auth-minimum).
- Sin rayas, sin restos de gallego, sin lang= (el GL no usa ninguno aquí).
- 9 archivos, ~1 214 palabras traducidas.
