# Pautas de Accesibilidad para el Contenido Web (WCAG) 2.2: traducción al español

> **English summary.** This repository is the *Spanish working copy* of the
> Galician WCAG 2.2 translation project
> ([kinti/wcag22-gl](https://github.com/kinti/wcag22-gl)): the same method,
> tooling and QA gates, ported to produce an unofficial Spanish draft
> translation of [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/)
> (W3C Recommendation, 12 December 2024). The scaffold (`index.html`, docs,
> checklist, glossary) is already Spanish; the SC/term fragments are being
> translated from the English original in parallel — **the Galician text is
> never translated GL→ES**. Canonical term base: `docs/glosario-es.md`,
> seeded from the Fundación Sidar Spanish 2.0 reference. Contributions
> welcome: see `CONTRIBUTING.md`. Working-draft site:
> **<https://kinti.github.io/wcag22-es/>** (GitHub Pages serves the
> rendered preview in `work/export`).

## Qué es

**Copia de trabajo en español** del método de traducción WCAG del proyecto
gallego [`kinti/wcag22-gl`](https://github.com/kinti/wcag22-gl): misma
estructura, mismos herramientas y mismas reglas de calidad, adaptadas al
español. Se traduce el documento completo: los 87 criterios de éxito (más el
4.1.1 obsoleto que sigue en el documento), las definiciones del glosario
normativo, la introducción, la sección de conformidad y los reconocimientos
(199 piezas, listadas en `docs/checklist.md`).

Estado del andamiaje: `work/guidelines/index.html` (introducción,
conformidad, registro de cambios y estructura de datos-include) ya está en
español; los fragmentos de criterios (`work/guidelines/sc/`) y definiciones
(`work/guidelines/terms/`) están en traducción.

Es una traducción **no oficial**: no está revisada ni avalada por el W3C. La
única versión oficial y normativa es la
[original inglesa](https://www.w3.org/TR/WCAG22/).

## De dónde viene el método

Repositorio fuente: **[`kinti/wcag22-gl`](https://github.com/kinti/wcag22-gl)**,
la primera traducción de las WCAG al gallego (borrador completo de las 199
piezas, en revisión). Este repositorio es su gemelo español: hereda el
flujo de export reproducible, los controles de coherencia y la disciplina de
glosario canónico. Regla de oro heredada: **todo el texto se traduce
EN→ES contra la original inglesa; el gallego es solo referencia de método,
nunca fuente de traducción**.

## Referencia terminológica española

La base de términos canónica es [`docs/glosario-es.md`](docs/glosario-es.md):
EN→ES, sembrada con la referencia española 2.0 de
**Fundación Sidar** (caché local en `docs/es-sidar/`, generada con
`tools/gen_es_cache.py`). Donde Sidar 2.0 no cubre un término (2.1/2.2), la
celda ES queda vacía con columna «Propuesto» abierta; las marcas ✅/⚠️
siguen el formato del glosario gallego (`docs/glosario-gl.md`, que se conserva
aquí como referencia del método). El control de coherencia grepea contra el
glosario: una decisión de término entra allí primero y luego se propaga.

## Fuente

La **Recomendación inglesa del 12 de diciembre de 2024**: repositorio
[`w3c/wcag`](https://github.com/w3c/wcag), tag `WCAG22-20241212`. La copia de
trabajo está en `source/` (excluida de Git). Para reproducirla:

```sh
git clone --depth 1 --branch WCAG22-20241212 https://github.com/w3c/wcag source
```

## Estado

| Pieza | Estado |
|---|---|
| Andamiaje (index.html, README, CONTRIBUTING, checklist, glosario-es) | ✅ portado al español |
| 88 fragmentos de criterios + 102 definiciones + especiales + reconocimientos | ⏳ **pendiente** (199/199 en `docs/checklist.md`) |
| Glosario canónico EN→ES | ✅ sembrado desde Sidar 2.0; decisiones ⚠️ abiertas |
| Corrección humana y revisión externa | ⏳ pendiente |
| Validadores W3C (markup, enlaces, CSS, i18n) | ⏳ en la entrega |

## Cómo leer y generar el documento

Igual que en el proyecto gallego (ver
[`kinti/wcag22-gl`](https://github.com/kinti/wcag22-gl) § «Como ler e xerar o
documento»):

```sh
# 1) inline determinista de los data-include (el servidor suelto falla fetches al azar)
python3 tools/inline_preview.py work/guidelines/index.html work/guidelines work/guidelines/index-inlined.html

# 2) servir y capturar el render (ReSpec exige HTTP; el HTML final viene del render)
cd work/guidelines && python3 -m http.server 8080
# abrir http://localhost:8080/index-inlined.html y guardar el DOM renderizado
# en un fichero BRUTO fuera de work/export/ (p. ej.: /tmp/export-bruto.html)

# 3) post-proceso (cabecera, sotd, UI, disclaimer; autocomprueba restos de inglés)
python3 tools/make_export.py /tmp/export-bruto.html
# SIN argumento procesa work/export/index.html en el propio sitio (sobrescribe el
# export con el bruto): usa siempre la ruta explícita

# 4) comprobación de la entrega contra la publicación congelada
python3 tools/check_translation.py
```

Mientras el export heredado del proyecto gallego no se regenere, los
comprobadores calibrados para GL (`check_translation.py`) se aplican contra
el borrador gallego y sirven de prueba de humo del entorno, no de la
traducción española.

## Estructura del repositorio

```
├── README.md                  Este documento
├── LICENSE.md                 Licencia W3C del documento + condiciones de la traducción (heredado de wcag22-gl)
├── CONTRIBUTING.md            Cómo proponer correcciones
│
├── work/                      Fuentes y recursos de la traducción
│   ├── guidelines/            Fragmentos editables (sc/, terms/, index…)
│   ├── acknowledgements/      Reconocimientos
│   ├── css/ script/ biblio.js Infraestructura ReSpec
│   ├── fixup.js               3 cadenas de UI del sitio original
│   └── export/                Borrador HTML para leer y revisar
│
├── docs/
│   ├── glosario-es.md         Terminología inglés-español (canónica)
│   ├── glosario-gl.md         Glosario gallego del proyecto fuente (referencia de método)
│   ├── checklist.md           Estado de traducción y revisión (199 piezas)
│   ├── baseline-qa/           Auditoría base del original (referencia de calidad)
│   └── revisores/             Preguntas abiertas del proyecto fuente (referencia)
│
└── tools/                     Generación y comprobaciones
    ├── inline_preview.py      Inline determinista de los data-include
    ├── make_export.py         Post-proceso del export (autocomprobación)
    ├── check_translation.py   Entrega vs publicación congelada
    ├── gen_checklist.py       Regenera docs/checklist.md
    └── gen_es_cache.py        Extrae la caché Sidar (docs/es-sidar/es.json)
```

`docs/sbs/` (fichas EN|ES|GL) y `docs/es-sidar/` (caché de la referencia
española 2.0 de Fundación Sidar) son **material de trabajo local**: no se
reparten en el repositorio porque contienen texto de una traducción ajena
con copyright propio (disponibles bajo solicitud).

`source/` (copia inglesa del tag) está excluida de Git; descargable con la
orden de arriba.

## Licencia

Documento original © W3C bajo el
[W3C Document License](https://www.w3.org/copyright/document-license-2023/).
La traducción gallega de la que procede este método es © 2026 Jesús Quintana
Fernández (ver [LICENSE.md](LICENSE.md)); la traducción española se publica
bajo la misma licencia.
