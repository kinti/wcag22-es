# Cómo colaborar

Gracias por ayudar a que las WCAG 2.2 tengan una buena traducción al
español. Este repositorio es la **copia de trabajo en español** del método de
[`kinti/wcag22-gl`](https://github.com/kinti/wcag22-gl) (la primera
traducción de las WCAG al gallego), y pretende seguir la misma ruta hacia
una **Traducción Autorizada** del W3C, así que la calidad es el objetivo
número uno.

## Qué se necesita

- **Revisión técnica de accesibilidad**: personas que dominen WCAG y puedan
  comprobar que cada criterio dice exactamente lo que dice la original en
  inglés.
- **Revisión lingüística**: personas con formación en traducción al español
  y en terminología (el español cuenta con una referencia consolidada:
  la traducción 2.0 de [Fundación Sidar](https://www.sidar.org/) sembró
  nuestro [`docs/glosario-es.md`](docs/glosario-es.md); se buscan revisores
  para ratificar o corregir sus decisiones).
- **Organizaciones representativas**: entidades de personas usuarias de la
  lengua y de personas con discapacidad que quieran formar parte del grupo
  de revisión que la política W3C exige para una Traducción Autorizada.

## Cómo proponer correcciones

Abre una incidencia en el repositorio con este formato (permite evaluar y
aplicar rápido):

```
Apartado:        2.4.7 Foco visible / Glosario «contraseña» / §5 Conformidad
Texto actual:    «...texto español tal como está ahora...»
Propuesta:       «...texto español que propones...»
Justificación:   por qué (referencia Sidar, uso de la accesibilidad en español,
                 sentido del original EN, ...)
Referencia EN:   cita corta del original inglés, si procede
```

Puedes enviar lotes (una incidencia por pauta o capítulo). No hace falta
abrir un pull request para correcciones de texto: valen las incidencias; los
mantenedores las aplican y las registran en el glosario canónico
(`docs/glosario-es.md`), que es el documento que hace cumplir el control de
coherencia.

## Reglas del proyecto (las duras del W3C)

- **La original inglesa es la única versión normativa y la única fuente de
  traducción**: toda enmienda se justifica contra ella. Se traduce
  **EN→ES; nunca GL→ES** (el texto gallego heredado de `kinti/wcag22-gl` es
  referencia de método, no fuente).
- **No se traducen los ids ni se toca el CSS**: las anclas del original y de
  la traducción deben coincidir.
- Todo el texto que permanezca en inglés llevará `lang="en"`.
- El glosario (`docs/glosario-es.md`) es canónico: un cambio de término entra
  allí primero y luego se propaga. El QA de coherencia grepea contra él.
- Las cadenas de UI generadas (secno «Criterio de Éxito», notas, cabecera
  ReSpec) se traducen en el paso de export, igual que en el proyecto
  fuente.

## Cómo generar el documento

Ver `README.md` § «Cómo leer y generar el documento»: preview
determinista, captura del render y `tools/make_export.py` (autocomprueba
restos de inglés).

## Ruta hacia la Traducción Autorizada

1. Esta traducción voluntaria se propone como *Candidate Authorized
   Translation* (la política W3C permite promocionar una traducción
   existente).
2. Período de revisión pública de al menos 30 días en lista dedicada.
3. Decisión del W3C → publicación con endoso + página de erratas permanente.
