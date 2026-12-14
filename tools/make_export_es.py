#!/usr/bin/env python3
"""Build the Spanish delivery from ReSpec's HTML export.

Spanish twin of tools/make_export.py (GL): same pipeline over a RAW ReSpec
export, with Spanish-calibrated head strings, generated sotd, UI strings and
translation disclaimer. The disclaimer carries id "traduccion-es":
check_translation_es.py requires delivery ids == DATA['ids'] | {'traduccion-es'}.
Nothing here mentions the Galician review partners (FAxPG, ILG, ADDAW).

Input : an unmodified HTML export from ReSpec (UI export or respec.toHTML()).
        Pass its path as the first argument. DOM captures are not recommended.
        Do NOT point it at an already-processed export.
Output: work/export/index.html post-processed: ReSpec chrome stripped, .head +
        generated sotd + section annotations + dfn panels + UI strings in
        Spanish, translation disclaimer inserted. Idempotence is NOT
        guaranteed: always run over a fresh capture.

Usage: python3 tools/make_export_es.py /path/to/raw-export.html
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

# python3 -I does not add the script's directory to sys.path: do it ourselves
# so the sibling export_helpers imports under isolation.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from export_helpers import finish_export, copy_companions

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "work" / "export" / "index.html"

ABBR = '<abbr title="World Wide Web Consortium">W3C</abbr>'


def rep(t: str, old: str, new: str, expect: int = 1) -> str:
    c = t.count(old)
    assert c >= expect, f"ANCHOR ({c}) missing: {old[:70]!r}"
    return t.replace(old, new)


def load_json(name: str):
    return json.loads((ROOT / "tools" / name).read_text(encoding="utf-8"))


HEADING_IDS = load_json("original-heading-ids.json")
DOCLINK_SLUGS = load_json("original-doclink-slugs.json")
DATA = load_json("original-published-data.json")


def restore_heading_ids(t: str) -> str:
    """Put the original English ReSpec-generated heading IDs back (x1-1-...)."""
    ids = sorted(HEADING_IDS, key=len, reverse=True)
    alt = "|".join(re.escape(i) for i in ids)
    pat = re.compile(
        r'(<section\b[^>]*\bid="(' + alt + r')"[^>]*>.*?<h[234]\b[^>]*\bid=")([^"]+)(")',
        re.S,
    )
    renamed: dict[str, str] = {}

    def sub(m):
        renamed[m.group(3)] = HEADING_IDS[m.group(2)]
        return f"{m.group(1)}{HEADING_IDS[m.group(2)]}{m.group(4)}"

    t = pat.sub(sub, t)
    # El índice y otros enlaces internos apuntan a los slugs de ReSpec lang="es":
    # actualízalos al id publicado restaurado.
    for old, new in renamed.items():
        t = t.replace(f'href="#{old}"', f'href="#{new}"')
    return t


def restore_doclink_urls(t: str) -> str:
    """Restore the original English Understanding/quickref URLs in doclinks."""
    ids = sorted(DOCLINK_SLUGS, key=len, reverse=True)
    alt = "|".join(re.escape(i) for i in ids)

    def slug(m):
        # 26 table values already end in ".html" and both patterns add the
        # suffix themselves: drop it here so it is never written twice.
        return DOCLINK_SLUGS[m.group(2)].removesuffix(".html")

    pat_u = re.compile(
        r'(<section\b[^>]*\bid="(' + alt + r')"[^>]*>.*?<div class="doclinks">.*?Understanding/)([^"?#]+)(\.html)',
        re.S,
    )
    t = pat_u.sub(lambda m: f"{m.group(1)}{slug(m)}{m.group(4)}", t)
    pat_q = re.compile(
        r'(<section\b[^>]*\bid="(' + alt + r')"[^>]*>.*?<div class="doclinks">.*?quickref/#)([^"?#]+)(")',
        re.S,
    )
    t = pat_q.sub(lambda m: f"{m.group(1)}{slug(m)}{m.group(4)}", t)
    return t


def remove_balanced(t: str, marker: str) -> str:
    i = t.find(marker)
    if i < 0:
        return t
    depth = 0
    for m in re.finditer(r"<div\b|</div>", t[i:], re.S):
        depth += -1 if m.group(0) == "</div>" else 1
        if depth == 0:
            return t[:i] + t[i + m.end():]
    return t


def replace_paragraph_containing(t: str, anchor: str, new_p: str) -> str:
    """Swap the whole <p>...</p> that contains `anchor` for `new_p`."""
    i = t.find(anchor)
    assert i > 0, f"ancla no encontrada: {anchor[:60]!r}"
    s = t.rfind("<p>", 0, i)
    e = t.find("</p>", i) + len("</p>")
    assert 0 < s < e
    return t[:s] + new_p + t[e:]


def main() -> int:
    raw = Path(sys.argv[1]) if len(sys.argv) > 1 else TARGET
    t = raw.read_text(encoding="utf-8")
    assert 'lang="es"' in t[:200], "la captura no es la vista española"

    # -- 1) chrome de ReSpec fuera -------------------------------------------
    t = remove_balanced(t, '<div id="respec-ui"')
    for pat in (r'<script[^>]*respec-w3c"[^>]*>\s*</script>', r'<script[^>]*wcag\.js"[^>]*>\s*</script>',
                r'<script[^>]*respec-config\.js"[^>]*>\s*</script>', r'<script[^>]*biblio\.js"[^>]*>\s*</script>',
                r'<link[^>]*sources\.css[^>]*>'):
        t = re.sub(pat, "", t)
    t = rep(t, '<script src="https://www.w3.org/scripts/TR/2021/fixup.js"></script>',
               '<script src="fixup.js"></script>')

    # -- 2) cabecera .head -----------------------------------------------------
    # ReSpec (lang="es") autolocaliza la mayor parte de la cabecera: «Esta
    # versión:», «Última versión publicada:», «Comentarios:», editores,
    # fechas... Solo queda inglés en lo que wcag.js/ReSpec no cubre.
    t = rep(t, "W3C Recommendation", "Recomendación del W3C")
    t, count = re.subn(r'(<time\b[^>]*datetime="2024-12-12"[^>]*>)[^<]*',
                       r'\g<1>del 12 de diciembre de 2024', t, count=1)
    assert count == 1, "publication date missing"
    t = t.replace('"generatedSubtitle": "Recomendación del W3C 12 de diciembre de 2024"',
                  '"generatedSubtitle": "Recomendación del W3C del 12 de diciembre de 2024"')
    t = rep(t, "Última Recomendación:", "Recomendación anterior:")
    t = rep(t, "Errata:", "Erratas:")
    t = rep(t, "Errata exists", "Existen erratas")
    t = rep(t, "new issue", "nueva incidencia")
    t = rep(t, "open issues", "incidencias abiertas")
    t = rep(t, "See also", "Véase también")
    t = rep(t, "<strong>translations</strong>", "<strong>traducciones</strong>")

    # -- 3) sotd generado (español, marcado conservado) ------------------------
    t = re.sub(
        r"<p><em>This section describes the status.*?</em>\s*</p>",
        "<p><em>Esta sección describe el estado de este documento en el momento de su publicación. "
        f"Puede encontrarse una lista de las publicaciones actuales del {ABBR} y la última revisión de este "
        f"informe técnico en el <a href=\"https://www.w3.org/TR/\">índice de estándares y borradores del {ABBR}</a>.</em></p>",
        t, count=1, flags=re.S)
    t = re.sub(
        r"<p>\s*This document was published by the.*?</p>",
        f"<p>Este documento ha sido publicado por el <a href=\"https://www.w3.org/groups/wg/ag\">Accessibility Guidelines Working Group</a> como "
        "una Recomendación usando la "
        "<a href=\"https://www.w3.org/policies/process/20231103/#recs-and-notes\">vía de Recomendaciones</a>. </p>",
        t, count=1, flags=re.S)
    t = replace_paragraph_containing(
        t, "recommends the wide deployment",
        f"<p>El {ABBR} recomienda el amplio despliegue de esta especificación como estándar para la Web.</p>")
    t = replace_paragraph_containing(
        t, "Recommendation is a specification that, after extensive",
        f"<p>Una Recomendación del {ABBR} es una especificación que, tras un amplio proceso de consenso, "
        f"cuenta con el respaldo del {ABBR} y de sus Miembros, y supone compromisos de los miembros del Grupo de Trabajo de "
        "<a href=\"https://www.w3.org/policies/patent-policy/#sec-Requirements\">licencias libres de regalías</a> "
        "para las implementaciones.</p>")
    # Preserve the published normative section; do not inject additional wording.
    # bloque RFC2119 generado (solo cuando wcag.js lo inyecta; si no, queda
    # nuestra frase fuente)
    if "The key words" in t:
        t = rep(t, "The key words", "Las palabras clave")
        t = rep(t, "in this document\n        are", "en este documento\n        han de")
        t = rep(t, " to be interpreted as described in", " interpretarse como se describe en")
        t = rep(t, "when, and only when, they appear", "cuando, y solo cuando, aparecen")
        t = rep(t, "capitals, as shown here.", "mayúsculas, como se muestra aquí.")
        t = rep(t, " in all\n        mayúsculas", " en mayúsculas")
    t = re.sub(
        r"<p>\s*This document was produced by a group.*?</p>",
        f"<p>Este documento ha sido producido por un grupo que opera bajo la "
        f"<a href=\"https://www.w3.org/policies/patent-policy/\">Política de Patentes del {ABBR}</a>. "
        f"El {ABBR} mantiene una "
        "<a rel=\"disclosure\" href=\"https://www.w3.org/groups/wg/ag/ipr\">lista pública de cualquier divulgación de patentes</a> "
        "hecha en relación con los entregables del grupo; esa página también incluye instrucciones para divulgar una patente. "
        "Quien tenga conocimiento real de una patente que crea que contiene "
        "<a href=\"https://www.w3.org/policies/patent-policy/#def-essential\">Reclamaciones Esenciales</a> "
        "debe divulgar la información de acuerdo con la "
        f"<a href=\"https://www.w3.org/policies/patent-policy/#sec-Disclosure\">sección 6 de la Política de Patentes del {ABBR}</a>.</p>",
        t, count=1, flags=re.S)
    t = re.sub(
        r"<p>\s*This document is governed by the.*?</p>",
        "<p>Este documento se rige por el "
        f"<a id=\"w3c_process_revision\" href=\"https://www.w3.org/policies/process/20231103/\">Documento de Proceso del {ABBR} del 3 de noviembre de 2023</a>.</p>",
        t, count=1, flags=re.S)

    # -- 4) encabezados + anotaciones + apéndices ------------------------------
    # ReSpec ya entrega «Resumen», «Tabla de Contenidos», «Referencias» y el
    # resto de encabezados autolocalizados; solo corrige su truncado «Document».
    t = rep(t, ">Estado de este Document<", ">Estado de este documento<", 1)
    t = t.replace("Jump to Table of Contents", "Ir al índice de contenidos")
    # las subsecciones de Referencias solo aparecen cuando wcag.js inyecta las
    # citas normativas canónicas (sección anónima → no ocurre); se traducen si existen
    if "Normative references" in t:
        t = rep(t, "Normative references", "Referencias normativas", 1)
    if "Informative references" in t:
        t = rep(t, "Informative references", "Referencias informativas", 1)
    t = rep(t, "This section is non-normative.", "Esta sección no es normativa.", 4)
    for L in "ABC":
        t = t.replace(f"Appendix {L}", f"Apéndice {L}")

    # -- 5) strings UI ----------------------------------------------------------
    # generados por wcag.js/ReSpec (no existen en el fuente); las etiquetas de
    # nota ya llegan autolocalizadas («Nota») por ReSpec lang="es"
    t = rep(t, '<bdi class="secno">Success Criterion ', '<bdi class="secno">Criterio de conformidad ', 40)
    t = rep(t, 'class="marker">Example', 'class="marker">Ejemplo', 42)
    t = t.replace("Understanding Success Criterion ", "Comprender el Criterio de conformidad ")
    t = t.replace("How to Meet Success Criterion ", "Cómo cumplir el Criterio de conformidad ")
    t = rep(t, "Permalink for this Section", "Enlace permanente para esta sección", 10)
    assert t.count(">Understanding ") >= 90 and t.count("How to Meet ") >= 80
    t = re.sub(r'<div class="doclinks">.*?</div>',
               lambda match: match[0].replace(">Understanding ", ">Comprender ")
                                     .replace("How to Meet ", "Cómo cumplir "),
               t, flags=re.S)
    assert t.count("Permalink for ") + t.count(">Permalink<") > 200
    t = t.replace(">Permalink</", ">Enlace permanente</").replace("Permalink for ", "Enlace permanente para ")
    t = rep(t, "Enlace permanente para Section ", "Enlace permanente para la sección ", 100)
    t = rep(t, "Referenced in:", "Mencionado en:")
    t = t.replace("Not referenced in this document.", "No mencionado en este documento.")
    t = t.replace("Links in this document to definition: ", "Enlaces en este documento a la definición: ")
    t = t.replace("Guideline ", "Pauta ")
    t = t.replace("(Level ", "(Nivel ")
    t = t.replace("Collapse Sidebar", "Contraer la barra lateral")
    t = t.replace("Pop Out Sidebar", "Desplegar la barra lateral")
    t = t.replace('aria-label="Select a color scheme"', 'aria-label="Seleccionar un esquema de colores"')
    t = t.replace(">light<", ">claro<")
    t = t.replace(">dark<", ">oscuro<")
    t = t.replace('title="theme toggle icon"', 'title="icono para alternar el tema"')

    # how-to: la sección de Conformidad debe tener id="conformance"; el render
    # autogenera "conformidad" (título ES): se renombra id y hrefs internos
    t = t.replace('id="conformidad"', 'id="conformance"')
    t = t.replace('href="#conformidad"', 'href="#conformance"')

    # -- 5b) ids de cabecera y doclinks en inglés -------------------------------
    t = restore_heading_ids(t)
    t = restore_doclink_urls(t)
    # slugs de ReSpec lang="es" sin sección en el mapa de ids publicados
    t = t.replace('id="introduccion"', 'id="introduction"')
    t = t.replace('href="#introduccion"', 'href="#introduction"')
    t = t.replace('id="tabla-de-contenidos"', 'id="table-of-contents"')
    t = t.replace('href="#tabla-de-contenidos"', 'href="#table-of-contents"')
    # la sección de referencias se sustituye en bloque por la publicada (ver
    # finish_export): actualiza los enlaces del índice a su slug español
    t = t.replace('href="#referencias-informativas"', 'href="#informative-references"')

    # -- 6) aviso de traducción --------------------------------------------------
    DISCLAIMER = '''<section id="traduccion-es" class="introductory">
      <h2 lang="en">Web Content Accessibility Guidelines (WCAG) 2.2</h2>
      <h2>Traducción al español</h2>
      <p>Esta es una traducción al español de
      <a href="https://www.w3.org/TR/2024/REC-WCAG22-20241212/" lang="en">Web Content Accessibility Guidelines (WCAG) 2.2</a>
      (<span lang="en">W3C Recommendation</span>, 12 de diciembre de 2024), y el original en inglés
      es la única versión normativa:
      <a href="https://www.w3.org/TR/2024/REC-WCAG22-20241212/" lang="en">https://www.w3.org/TR/2024/REC-WCAG22-20241212/</a>.</p>
      <p>Esta es una traducción voluntaria <strong>completada</strong> y registrada ante el W3C, actualmente en revisión.</p>
      <p>Erratas: <a href="errata.html">página de erratas de la traducción al español</a>
      (registro público a través de las
      <a href="https://github.com/kinti/wcag22-es/issues">incidencias del repositorio kinti/wcag22-es</a>).</p>
      <p>Traducción liderada por Jesús Quintana (<a href="https://achander.com/">achander.com</a>)
      como <span lang="en">Lead Translation Organization</span> (propuesta), con la referencia
      terminológica de la traducción española de WCAG 2.0 de la
      <a href="https://www.sidar.org/" hreflang="es">Fundación Sidar - Acceso Universal</a>.</p>
      <p>Revisión lingüística y técnica en marcha con la participación de
      <a href="https://addaw.org/" hreflang="es">ADDAW</a>
      (Asociación por la Defensa del Derecho de la Accesibilidad Web), de
      <a href="https://www.linkedin.com/in/chaals/" hreflang="en">Chaals Nevile</a>
      (<span lang="en">Charles McCathieNevile</span>), de la
      <a href="https://www.sidar.org/" hreflang="es">Fundación Sidar - Acceso Universal</a>
      y de
      Olga Carreras Montoto
      (<a href="https://www.usableyaccesible.com/" hreflang="es">Usable y Accesible</a>).
      Quien quiera sumarse a la revisión, tiene las puertas abiertas: toda aportación figurará
      en el equipo de revisión de la Candidata.</p>
    </section>
    '''
    t = re.sub(r"(<body\b[^>]*>)", r"\1\n" + DISCLAIMER, t, count=1)
    # -- 7) control final --------------------------------------------------------
    leftovers = {s: t.count(s) for s in (
        "W3C Recommendation<!--", "This version:", "More details",
        ">Abstract<", ">Status of This Document<", "How to Meet ", "Referenced in:",
        "Not referenced in this document.", "This section is non-normative.", "Normative references",
        "Permalink for this Section", "This section describes the status", "This document was published",
        "recommends the wide deployment", "As well as sections marked", "The key words",
        "para Section ", ">Note</span>", "Success Criterion ", "Guideline ",
        "(Level ", "Collapse Sidebar", "Pop Out Sidebar", "Select a color scheme", "theme toggle icon")}
    bad = {k: v for k, v in leftovers.items() if v}
    if bad:
        print("RESTOS EN:", bad, file=sys.stderr)
        return 1

    # -- 6b) enlaces dfn que ReSpec no resolvió ---------------------------------
    # La traducción a veces redacta el término del cuerpo distinto de la
    # definición; ReSpec deja esos <a> sin href (respec-offending-element) y el
    # entregable exige que no queden enlaces sin resolver. El orden del
    # documento es el del fuente inglés: cada <a> ofensor, en orden, se
    # corresponde con la siguiente referencia dfn publicada aún no usada.
    soup = BeautifulSoup(t, "html.parser")
    offenders = soup.select("a.respec-offending-element")
    used = {a.get("id") for a in soup.select('a[href^="#dfn-"]')}
    pending = [r for r in DATA["dfn_references"] if r["id"] not in used]
    if len(offenders) != len(pending):
        print(f"dfn sin casar: ofensores={len(offenders)} pendientes_publicadas={len(pending)}",
              file=sys.stderr)
        return 1
    for a, ref in zip(offenders, pending):
        a.attrs.pop("class", None)
        a.attrs.pop("id", None)
        a.attrs.pop("title", None)
        a["href"] = ref["href"]
    # ReSpec también marcó las propias <dfn> ("found definition but nothing
    # links to it"): con los enlaces restaurados el diagnóstico queda viejo.
    for d in soup.select("dfn.respec-offending-element"):
        d.attrs.pop("class", None)
        d.attrs.pop("title", None)
    t = str(soup)

    t = finish_export(t, locale="es")
    TARGET.write_text(t, encoding="utf-8")
    copy_companions(TARGET.parent)
    print(f"export OK: {len(t)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
