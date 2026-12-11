# ADR-008: Fuentes oficiales de los territorios forales (Oleada 2C)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (decisión del titular del proyecto, 2026-12-12)
- **Ámbito:** Navarra, Bizkaia, Gipuzkoa y Álava (Oleada 2C)
- **Modifica:** `AGENTS.md` §4 (fuentes autorizadas)
- **Fuentes:**
  - `sources/ccaa/2026/navarra/BON-n-2008-90013.md` (DFL 4/2008, TR de la Ley Foral del IRPF; `legalize-es`, commit `5e54720246ed`).
  - `sources/ccaa/2026/bizkaia/NF-13-2013_consolidada_2026-01-01.pdf` y su derivado `NF-13-2013.md` (Norma Foral 13/2013 de Bizkaia, texto consolidado de la Diputación Foral, «Actualizado a fecha de: 01/01/2026»).

## Contexto

`AGENTS.md` §4 solo autorizaba como fuente legal el BOE consolidado de `legalize-es`. Eso basta
para Navarra: el BOE consolida el DFL 4/2008 (`BON-n-2008-90013`, en `es-nc/4c/`), y se fijó con
`scripts/fetch_norm.sh` como cualquier ley autonómica de la 2B.

No basta para los Territorios Históricos del País Vasco. Sus Normas Forales del IRPF las aprueban las
Juntas Generales y se publican en el boletín de cada territorio (BOB, BOG, BOTHA), no en el BOE:
`legalize-es/es-pv/` solo trae leyes del Parlamento Vasco. Sin otra fuente, Bizkaia, Gipuzkoa y
Álava no se pueden modelar.

## Decisión

1. **Fuente autorizada nueva:** el texto consolidado oficial que publica la Diputación Foral de cada
   Territorio Histórico (o, en su defecto, el texto publicado en su boletín oficial: BOB para
   Bizkaia, BOG para Gipuzkoa, BOTHA para Álava). Ninguna recopilación privada (editoriales,
   bases de datos comerciales) es fuente.
2. **Siempre una instantánea fechada y fijada.** Se guarda en `sources/ccaa/2026/<territorio>/`
   el documento original **byte a byte** (normalmente PDF), y en `sources/MANIFEST.json` una
   entrada `source_kind: "foral_official_pdf"` con `source_url`, `retrieved_at`,
   `source_last_modified`, `consolidated_as_of`, `original_path` + `original_sha256` y
   `local_path` + `sha256` del texto derivado. `scripts/fetch_norm.sh --verify` y
   `scripts/check_repo.py` comprueban las dos huellas; el campo `commit` queda en `null`.
3. **Texto derivado determinista.** Los checkers (`check_legal_text.py`) leen Markdown, así que del
   PDF se deriva un `.md` con `pdftotext -layout -enc UTF-8` (poppler, versión anotada) y
   `scripts/normalize_foral_pdf.py`, que **solo toca espacios en blanco**: quita saltos y números de
   página, une líneas envueltas y pasa las tablas a filas `| … |` respetando las celdas vacías. El
   script se niega a escribir si la secuencia de palabras del `.md` difiere de la de `pdftotext`, y
   `--check` reproduce el `.md` desde el PDF. El texto que se copia en los módulos sale del `.md`;
   ante cualquier duda de lectura, manda el PDF.
4. **Vigencia 2026.** La consolidación de Bizkaia está «actualizada a 01/01/2026». Una modificación
   aprobada durante 2026 con efectos en el período 2026 no estaría dentro: el Planner de Bizkaia
   comprueba en el BOB de 2026 las Normas Forales y Decretos Forales Normativos que modifiquen la NF
   13/2013 y, si alguno afecta a un precepto que modela, lo anota en
   `docs/ADR/ADR_2C_navarra_bizkaia.md` y se fija como norma adicional con este mismo procedimiento.
5. **Gipuzkoa y Álava** quedan cubiertos por esta ADR: cuando `luffy` vuelva, fija la NF 3/2014
   (Gipuzkoa, BOG) y la NF 33/2013 (Álava, BOTHA) igual, y anota sus dudas en
   `docs/ADR/ADR_2C_gipuzkoa_alava.md`.

## Consecuencias

- `AGENTS.md` §4 incorpora la fuente 4 con remisión a esta ADR.
- La literalidad sigue siendo innegociable (§1.1): el `.md` derivado no cambia ninguna palabra y la
  huella del original permite auditarlo.
- Riesgo residual: una tabla del PDF con una disposición rara puede salir con las columnas mal
  partidas. Las palabras no cambian, pero el Planner debe contrastar cada tabla que congele (escala,
  mínimos, deducciones por discapacidad) con el PDF.
