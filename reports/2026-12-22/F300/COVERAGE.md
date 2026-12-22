# Matriz de cobertura normativa — LIRPF (Ley 35/2006, 2026)

Estados: `pendiente` | `en_curso` | `contrastado` | `auditado` | `validado_aeat` | `no_computacional`

- `contrastado`: Coder y Oracle ciegos cruzados y fusionados (`integrate_wave2.py`); **sin** cierre del Blind Auditor todavía.
- `auditado`: además, existe `docs/ticket_reports/<ticket>__auditor.json` válido y aprobado (`integrate_wave2.py --audited`). `integrate_wave2.py --sync-coverage` lista las filas `auditado` heredadas que no lo cumplen.
- `validado_aeat`: solo la Wave Gate (`AGENTS.md` §3); ningún paso automático lo escribe ni lo rebaja.

<!-- BEGIN:NORMATIVE_COVERAGE_PROGRESS -->
## Progreso normativo verificable (`legalize-es` → Catala)

Sección generada de forma determinista por `scripts/build_coverage.py` a partir de `sources/MANIFEST.json`, `docs/NORMATIVE_COVERAGE_MAP.json`, los backlogs, `docs/ticket_reports/` y las tablas de este documento. **No editar a mano:** regenerar con `python3 scripts/build_coverage.py` y verificar con `python3 scripts/build_coverage.py --check`. Artefacto máquina-legible e índice inverso (`legalize_path` + precepto → módulos Catala): `docs/NORMATIVE_COVERAGE.json`.

Leyenda de barras (ancho fijo 20): `█` verificados (`validado_aeat` + `auditado` + `contrastado`), `▓` en progreso (`en_curso` + `pendiente` con código Catala efectivo en `src/`), `░` pendiente sin formalizar. Las 4 instantáneas (`snapshot_of`/`historical_of`) se enlazan a su norma primaria sin duplicar el denominador; las normas sin índice Markdown (`CCAA_BIZKAIA`) se reportan explícitamente sin fingir un índice vacío.

### Resumen global

| Dimensión | Barra | Verificados | Con módulo en `src/` | Denominador | Desglose por estado |
| :--- | :--- | ---: | ---: | ---: | :--- |
| Preceptos **computacionales** (39 normas indexadas) | `█▓▓░░░░░░░░░░░░░░░░░` | 459/6898 (6.7%) | 909/6898 (13.2%) | 6898 | `validado_aeat`: 0 · `auditado`: 459 · `contrastado`: 0 · `en_curso`: 14 · `pendiente`: 6425 (436 en `src/`, 107 planif.) |
| Universo **total** `legalize-es` (39 normas indexadas) | `█▓░░░░░░░░░░░░░░░░░░` | 459/7343 (6.3%) | 909/7343 (12.4%) | 7343 | `computacionales`: 6898 · `no_computacional`: 445 (6.1%; 420 auto, 25 expl.) |
| Módulos Catala (`src/` + backlog planificado) | `███████▓▓▓▓▓▓▓▓▓▓░░░` | 281/787 (35.7%) | 694/787 (88.2%) | 787 | `validado_aeat`: 0 · `auditado`: 281 (65 con `__auditor.json`, 216 heredados) · `pendiente`: 413 (384 con código, 29 esqueletos) · planif. sin `src/`: 93 |

Índice inverso determinista: **1016 preceptos** vinculados a módulos/tickets en **34 ficheros `legalize-es`**.

### Progreso por oleada

| Oleada | Módulos (barra) | Verificados / Alcance | Preceptos del alcance (barra) | Verificados / Alcance | Desglose preceptos |
| :--- | :--- | ---: | :--- | ---: | :--- |
| Oleada 0 — Núcleo base (`src/core/`) | `████████████████████` | 1/1 (100.0%) | `████████████████████` | 4/4 (100.0%) | `val`: 0 · `aud`: 4 · `con`: 0 · `cur`: 0 · `pen`: 0 |
| Oleada 1 — LIRPF / RIRPF estatal y Modelo 100 | `████████████████████` | 21/21 (100.0%) | `████████████████████` | 177/177 (100.0%) | `val`: 0 · `aud`: 177 · `con`: 0 · `cur`: 0 · `pen`: 0 |
| Oleada 2 — Capa autonómica y foral (17 CCAA) | `██████████████▓░░░░░` | 227/320 (70.9%) | `██████████████▓░░░░░` | 242/354 (68.4%) | `val`: 0 · `aud`: 242 · `con`: 0 · `cur`: 8 · `pen`: 104 |
| Oleada 4 — LIS, IVA, LSC, LGSS y pagos a cuenta | `██████▓▓▓▓▓▓▓▓░░░░░░` | 17/57 (29.8%) | `██████▓▓▓▓▓▓▓▓▓░░░░░` | 29/92 (31.5%) | `val`: 0 · `aud`: 29 · `con`: 0 · `cur`: 1 · `pen`: 62 |
| Oleada 5 — ISD donaciones, IP e ITSGF | `███▓▓▓░░░░░░░░░░░░░░` | 7/42 (16.7%) | `████▓▓░░░░░░░░░░░░░░` | 12/56 (21.4%) | `val`: 0 · `aud`: 12 · `con`: 0 · `cur`: 1 · `pen`: 43 |
| Oleada 6 — LGT deuda y sanciones | `███████████▓▓▓▓▓▓▓▓▓` | 8/14 (57.1%) | `███████████▓▓▓▓▓▓▓▓▓` | 11/20 (55.0%) | `val`: 0 · `aud`: 11 · `con`: 0 · `cur`: 0 · `pen`: 9 |
| Oleada F300 | `▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓` | 0/300 (0.0%) | `▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓` | 0/300 (0.0%) | `val`: 0 · `aud`: 0 · `con`: 0 · `cur`: 0 · `pen`: 300 |
| Piloto fiscal aislado (`src/pilot/`) | `▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓` | 0/32 (0.0%) | `▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓` | 0/29 (0.0%) | `val`: 0 · `aud`: 0 · `con`: 0 · `cur`: 0 · `pen`: 29 |

### Progreso por norma / ley (`sources/MANIFEST.json`)

| Norma (`norm_id`) | `legalize_path` / fuente | Total | `no_comp` | Comp. | Barra (computacionales) | Verif. / Comp. | Verif. / Total | Desglose (`val`/`aud`/`con`/`cur`/`pen`) |
| :--- | :--- | ---: | ---: | ---: | :--- | ---: | ---: | :--- |
| `CCAA_ANDALUCIA` | `es-an/ea/BOE-A-2021-17915.md` | 94 | 3 | 91 | `████▓▓▓▓▓░░░░░░░░░░░` | 19/91 (20.9%) | 19/94 (20.2%) | 0/19/0/0/72 |
| `CCAA_ARAGON` | `es-ar/a8/BOA-d-2005-90006.md` | 118 | 10 | 108 | `████▓▓▓▓▓▓░░░░░░░░░░` | 22/108 (20.4%) | 22/118 (18.6%) | 0/22/0/0/86 |
| `CCAA_ASTURIAS` | `es-as/57/BOE-A-2015-945.md` | 97 | 6 | 91 | `███████▓▓▓▓▓░░░░░░░░` | 32/91 (35.2%) | 32/97 (33.0%) | 0/32/0/0/59 |
| `CCAA_BIZKAIA` | `foral_official_pdf` (`sources/ccaa/2026/bizkaia/NF-13-2013.md`) | n/d | n/d | n/d | *sin índice Markdown* | n/d | n/d | 0 en `src/`, 29 tickets planificados |
| `CCAA_CANARIAS` | `es-cn/3c/BOC-j-2009-90008.md` | 93 | 2 | 91 | `███████▓▓▓▓▓░░░░░░░░` | 34/91 (37.4%) | 34/93 (36.6%) | 0/34/0/0/57 |
| `CCAA_CANTABRIA` | `es-cb/34/BOCT-c-2008-90028.md` | 34 | 3 | 31 | `█▓▓░░░░░░░░░░░░░░░░░` | 2/31 (6.5%) | 2/34 (5.9%) | 0/2/0/0/29 |
| `CCAA_CASTILLA_LA_MANCHA` | `es-cm/98/BOE-A-2014-1368.md` | 59 | 8 | 51 | `███████████▓▓▓▓░░░░░` | 27/51 (52.9%) | 27/59 (45.8%) | 0/27/0/0/24 |
| `CCAA_CASTILLA_Y_LEON` | `es-cl/9c/BOCL-h-2013-90254.md` | 88 | 23 | 65 | `███▓▓▓░░░░░░░░░░░░░░` | 10/65 (15.4%) | 10/88 (11.4%) | 0/10/0/0/55 |
| `CCAA_CATALUNA` | `es-ct/4a/BOE-A-2024-6951.md` | 167 | 5 | 162 | `██░░░░░░░░░░░░░░░░░░` | 18/162 (11.1%) | 18/167 (10.8%) | 0/18/0/0/144 |
| `CCAA_COMUNITAT_VALENCIANA` | `es-vc/d1/BOE-A-1998-8202.md` | 52 | 8 | 44 | `█▓░░░░░░░░░░░░░░░░░░` | 3/44 (6.8%) | 3/52 (5.8%) | 0/3/0/1/40 |
| `CCAA_EXTREMADURA` | `es-ex/a1/BOE-A-2018-8159.md` | 133 | 12 | 121 | `████░░░░░░░░░░░░░░░░` | 25/121 (20.7%) | 25/133 (18.8%) | 0/25/0/0/96 |
| `CCAA_GALICIA` | `es-ga/5e/BOE-A-2011-18161.md` | 55 | 6 | 49 | `██▓░░░░░░░░░░░░░░░░░` | 5/49 (10.2%) | 5/55 (9.1%) | 0/5/0/1/43 |
| `CCAA_ILLES_BALEARS` | `es-ib/ad/BOE-A-2014-6925.md` | 154 | 5 | 149 | `█▓▓▓░░░░░░░░░░░░░░░░` | 6/149 (4.0%) | 6/154 (3.9%) | 0/6/0/0/143 |
| `CCAA_LA_RIOJA` | `es-ri/f9/BOE-A-2017-13750.md` | 99 | 4 | 95 | `█▓░░░░░░░░░░░░░░░░░░` | 1/95 (1.1%) | 1/99 (1.0%) | 0/1/0/3/91 |
| `CCAA_MADRID` | `es-md/c3/BOCM-m-2010-90068.md` | 94 | 7 | 87 | `███████▓▓░░░░░░░░░░░` | 30/87 (34.5%) | 30/94 (31.9%) | 0/30/0/0/57 |
| `CCAA_MURCIA` | `es-mc/a5/BOE-A-2011-10542.md` | 33 | 3 | 30 | `██░░░░░░░░░░░░░░░░░░` | 3/30 (10.0%) | 3/33 (9.1%) | 0/3/0/0/27 |
| `CCAA_NAVARRA` | `es-nc/4c/BON-n-2008-90013.md` | 202 | 6 | 196 | `░░░░░░░░░░░░░░░░░░░░` | 0/196 (0.0%) | 0/202 (0.0%) | 0/0/0/0/196 |
| `CODIGO_CIVIL` | `es/df/BOE-A-1889-4763.md` | 1997 | 83 | 1914 | `█░░░░░░░░░░░░░░░░░░░` | 2/1914 (0.1%) | 2/1997 (0.1%) | 0/2/0/0/1912 |
| `IP_19_1991` | `es/48/BOE-A-1991-14392.md` | 47 | 3 | 44 | `░░░░░░░░░░░░░░░░░░░░` | 0/44 (0.0%) | 0/47 (0.0%) | 0/0/0/0/44 |
| `ISD_29_1987` | `es/cc/BOE-A-1987-28141.md` | 53 | 6 | 47 | `███▓▓░░░░░░░░░░░░░░░` | 7/47 (14.9%) | 7/53 (13.2%) | 0/7/0/0/40 |
| `ITSGF_38_2022` | `es/08/BOE-A-2022-22684.md` | 21 | 9 | 12 | `░░░░░░░░░░░░░░░░░░░░` | 0/12 (0.0%) | 0/21 (0.0%) | 0/0/0/0/12 |
| `LETA_20_2007` | `es/cf/BOE-A-2007-13409.md` | 76 | 20 | 56 | `▓▓▓▓░░░░░░░░░░░░░░░░` | 0/56 (0.0%) | 0/76 (0.0%) | 0/0/0/0/56 |
| `LEY_16_1985_PATRIMONIO_HISTORICO` | `es/ad/BOE-A-1985-12534.md` | 101 | 4 | 97 | `░░░░░░░░░░░░░░░░░░░░` | 0/97 (0.0%) | 0/101 (0.0%) | 0/0/0/0/97 |
| `LEY_22_2009_FINANCIACION_CCAA` | `es/e8/BOE-A-2009-20375.md` | 91 | 6 | 85 | `█░░░░░░░░░░░░░░░░░░░` | 1/85 (1.2%) | 1/91 (1.1%) | 0/1/0/0/84 |
| `LEY_31_2022_IPREM` | `es/55/BOE-A-2022-22128.md` | 298 | 40 | 258 | `░░░░░░░░░░░░░░░░░░░░` | 0/258 (0.0%) | 0/298 (0.0%) | 0/0/0/0/258 |
| `LEY_49_2002_MECENAZGO` | `es/e7/BOE-A-2002-25039.md` | 54 | 4 | 50 | `▓▓▓░░░░░░░░░░░░░░░░░` | 0/50 (0.0%) | 0/54 (0.0%) | 0/0/0/0/50 |
| `LGSS_8_2015` | `es/e8/BOE-A-2015-11724.md` | 513 | 18 | 495 | `█▓░░░░░░░░░░░░░░░░░░` | 4/495 (0.8%) | 4/513 (0.8%) | 0/4/0/0/491 |
| `LGT_58_2003` | `es/62/BOE-A-2003-23186.md` | 335 | 18 | 317 | `█▓▓░░░░░░░░░░░░░░░░░` | 11/317 (3.5%) | 11/335 (3.3%) | 0/11/0/0/306 |
| `LIRPF_35_2006` | `es/7f/BOE-A-2006-20764.md` | 227 | 25 | 202 | `████████▓░░░░░░░░░░░` | 81/202 (40.1%) | 81/227 (35.7%) | 0/81/0/5/116 |
| `LIS_27_2014` | `es/8b/BOE-A-2014-12328.md` | 213 | 16 | 197 | `█▓▓▓░░░░░░░░░░░░░░░░` | 2/197 (1.0%) | 2/213 (0.9%) | 0/2/0/0/195 |
| `LIVA_37_1992` | `es/e6/BOE-A-1992-28740.md` | 242 | 12 | 230 | `█▓▓░░░░░░░░░░░░░░░░░` | 11/230 (4.8%) | 11/242 (4.5%) | 0/11/0/0/219 |
| `LSC_1_2010` | `es/da/BOE-A-2010-10544.md` | 628 | 25 | 603 | `█▓░░░░░░░░░░░░░░░░░░` | 8/603 (1.3%) | 8/628 (1.3%) | 0/8/0/0/595 |
| `ORDEN_HFP_792_2023_DIETAS` | `es/aa/BOE-A-2023-16461.md` | 2 | 1 | 1 | `░░░░░░░░░░░░░░░░░░░░` | 0/1 (0.0%) | 0/2 (0.0%) | 0/0/0/0/1 |
| `ORDEN_HFP_793_2023_VEHICULO` | `es/55/BOE-A-2023-16462.md` | 3 | 2 | 1 | `░░░░░░░░░░░░░░░░░░░░` | 0/1 (0.0%) | 0/3 (0.0%) | 0/0/0/0/1 |
| `RDL_13_2022_COTIZACION_AUTONOMOS` | `es/71/BOE-A-2022-12482.md` | 29 | 6 | 23 | `░░░░░░░░░░░░░░░░░░░░` | 0/23 (0.0%) | 0/29 (0.0%) | 0/0/0/0/23 |
| `RDL_1_2002_PLANES_PENSIONES` | `es/b9/BOE-A-2002-24252.md` | 119 | 6 | 113 | `░░░░░░░░░░░░░░░░░░░░` | 0/113 (0.0%) | 0/119 (0.0%) | 0/0/0/0/113 |
| `RGAT_1065_2007` | `es/97/BOE-A-2007-15984.md` | 264 | 7 | 257 | `▓▓░░░░░░░░░░░░░░░░░░` | 0/257 (0.0%) | 0/264 (0.0%) | 0/0/0/0/257 |
| `RGR_939_2005` | `es/aa/BOE-A-2005-14803.md` | 147 | 4 | 143 | `▓░░░░░░░░░░░░░░░░░░░` | 0/143 (0.0%) | 0/147 (0.0%) | 0/0/0/0/143 |
| `RIRPF_439_2007` | `es/34/BOE-A-2007-6820.md` | 166 | 8 | 158 | `████████████▓░░░░░░░` | 95/158 (60.1%) | 95/166 (57.2%) | 0/95/0/4/59 |
| `RIVA_1624_1992` | `es/8a/BOE-A-1992-28925.md` | 145 | 11 | 134 | `░░░░░░░░░░░░░░░░░░░░` | 0/134 (0.0%) | 0/145 (0.0%) | 0/0/0/0/134 |

### Progreso por comunidad autónoma (CCAA)

| CCAA | Norma | Módulos (barra) | Módulos verif. / total | Preceptos norma (barra comp.) | Verif. / Comp. |
| :--- | :--- | :--- | ---: | :--- | ---: |
| `andalucia` | `CCAA_ANDALUCIA` | `████████████████████` | 12/12 (100.0%) | `████▓▓▓▓▓░░░░░░░░░░░` | 19/91 (20.9%) |
| `aragon` | `CCAA_ARAGON` | `████████████████████` | 14/14 (100.0%) | `████▓▓▓▓▓▓░░░░░░░░░░` | 22/108 (20.4%) |
| `asturias` | `CCAA_ASTURIAS` | `████████████████████` | 20/20 (100.0%) | `███████▓▓▓▓▓░░░░░░░░` | 32/91 (35.2%) |
| `bizkaia` | `CCAA_BIZKAIA` | `░░░░░░░░░░░░░░░░░░░░` | 0/29 (0.0%) | *sin índice Markdown (`foral_official_pdf`)* | n/d |
| `canarias` | `CCAA_CANARIAS` | `████████████████████` | 18/18 (100.0%) | `███████▓▓▓▓▓░░░░░░░░` | 34/91 (37.4%) |
| `cantabria` | `CCAA_CANTABRIA` | `████████████████████` | 18/18 (100.0%) | `█▓▓░░░░░░░░░░░░░░░░░` | 2/31 (6.5%) |
| `castilla_la_mancha` | `CCAA_CASTILLA_LA_MANCHA` | `████████████████████` | 14/14 (100.0%) | `███████████▓▓▓▓░░░░░` | 27/51 (52.9%) |
| `castilla_y_leon` | `CCAA_CASTILLA_Y_LEON` | `████████████████████` | 15/15 (100.0%) | `███▓▓▓░░░░░░░░░░░░░░` | 10/65 (15.4%) |
| `cataluna` | `CCAA_CATALUNA` | `████████████████████` | 13/13 (100.0%) | `██░░░░░░░░░░░░░░░░░░` | 18/162 (11.1%) |
| `comunitat_valenciana` | `CCAA_COMUNITAT_VALENCIANA` | `███████████████████░` | 23/24 (95.8%) | `█▓░░░░░░░░░░░░░░░░░░` | 3/44 (6.8%) |
| `extremadura` | `CCAA_EXTREMADURA` | `████████████████████` | 16/16 (100.0%) | `████░░░░░░░░░░░░░░░░` | 25/121 (20.7%) |
| `galicia` | `CCAA_GALICIA` | `████████████████▓▓▓▓` | 18/22 (81.8%) | `██▓░░░░░░░░░░░░░░░░░` | 5/49 (10.2%) |
| `illes_balears` | `CCAA_ILLES_BALEARS` | `███████▓▓▓▓▓▓▓▓▓▓▓▓▓` | 5/15 (33.3%) | `█▓▓▓░░░░░░░░░░░░░░░░` | 6/149 (4.0%) |
| `la_rioja` | `CCAA_LA_RIOJA` | `██████████▓▓▓▓▓▓▓▓▓▓` | 8/16 (50.0%) | `█▓░░░░░░░░░░░░░░░░░░` | 1/95 (1.1%) |
| `madrid` | `CCAA_MADRID` | `████████████████▓░░░` | 18/23 (78.3%) | `███████▓▓░░░░░░░░░░░` | 30/87 (34.5%) |
| `murcia` | `CCAA_MURCIA` | `████████████████████` | 18/18 (100.0%) | `██░░░░░░░░░░░░░░░░░░` | 3/30 (10.0%) |
| `navarra` | `CCAA_NAVARRA` | `░░░░░░░░░░░░░░░░░░░░` | 0/45 (0.0%) | `░░░░░░░░░░░░░░░░░░░░` | 0/196 (0.0%) |
<!-- END:NORMATIVE_COVERAGE_PROGRESS -->

| Norma | Artículo | Descripción | Módulo Catala | Estado | Golden AEAT | Notas |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| LIRPF | Arts. 4.2 y 4.3 | Ámbito de aplicación y regímenes forales | `src/core/fiscal_types.catala_en.md` | `auditado` | 0 | Enumeraciones de territorio (ADR 001) |
| LIRPF | Arts. 12 y 13 | Período impositivo y devengo | `src/core/fiscal_types.catala_en.md` | `auditado` | 0 | `TaxPeriod` |
| LIRPF | Art. 61.3.ª | Circunstancias personales a la fecha de devengo | `src/core/fiscal_types.catala_en.md` | `auditado` | 1 | `CompletedAge` (ADR 002, validado con el cap. 14 ej. 3 de la AEAT) |
| LIRPF | Arts. 6, 7 y 14 | Rentas exentas e imputación temporal (W1-01) | `src/lirpf/2026/exemptions_and_accrual.catala_en.md` | `auditado` | 0 | |
| LIRPF | Arts. 17, 18, 42 y 43 | Rendimientos íntegros del trabajo (W1-02) | `src/lirpf/2026/employment_gross.catala_en.md` | `auditado` | 1 | Golden cap. 3 caso práctico |
| LIRPF | Arts. 19 y 20 | Rendimiento neto y reducción del trabajo (W1-03) | `src/lirpf/2026/employment_net.catala_en.md` | `auditado` | 1 | Golden cap. 3 caso práctico |
| LIRPF | Arts. 22–24 | Capital inmobiliario (W1-04) | `src/lirpf/2026/real_estate_income.catala_en.md` | `auditado` | 0 | Art. 24 en redacción 2026 (`pre2027/`) |
| LIRPF | Arts. 25 y 26 | Capital mobiliario (W1-05) | `src/lirpf/2026/movable_capital_income.catala_en.md` | `auditado` | 0 | |
| LIRPF | Arts. 27–30 | Estimación directa (W1-06) | `src/lirpf/2026/business_direct_estimation.catala_en.md` | `auditado` | 0 | |
| LIRPF | Arts. 31 y 32 | Estimación objetiva y reducciones (W1-07) | `src/lirpf/2026/business_objective_and_reductions.catala_en.md` | `auditado` | 0 | |
| LIRPF | Arts. 33–37 | Ganancias y pérdidas patrimoniales (W1-08) | `src/lirpf/2026/capital_gains_rules.catala_en.md` | `auditado` | 0 | Bloque 0 (ADR 010): B0-A (art. 37.1.b, párr. 5.º, valor del adquirente) y B0-B (contrato del prorrateo), con Coder, Oracle ciego y Auditor ciego cerrados |
| LIRPF | Arts. 38, 39 y DT 9.ª | Exenciones por reinversión (W1-09) | `src/lirpf/2026/capital_gains_exemptions.catala_en.md` | `auditado` | 0 | |
| LIRPF | Arts. 85–92 | Imputación de rentas y transparencia (W1-10) | `src/lirpf/2026/imputed_income.catala_en.md` | `auditado` | 0 | Art. 85 en redacción 2026 (`pre2027/`) |
| LIRPF | Arts. 56–61 | Mínimo personal y familiar (W1-11) | `src/lirpf/2026/minimo_personal.catala_en.md` | `auditado` | 2 | Golden cap. 14 ej. 3 y cap. 15 |
| LIRPF | Arts. 82–84 | Tributación conjunta (W1-12) | `src/lirpf/2026/joint_filing.catala_en.md` | `auditado` | 1 | Golden cap. 14 ej. 3 |
| LIRPF | Arts. 44–49 | Integración y compensación de rentas (W1-13) | `src/lirpf/2026/tax_bases_integration.catala_en.md` | `auditado` | 1 | Golden cap. 3 caso práctico |
| LIRPF | Arts. 50–55 | Base liquidable y reducciones (W1-14) | `src/lirpf/2026/tax_base_reductions.catala_en.md` | `auditado` | 2 | |
| LIRPF | Arts. 62–66 | Cuota íntegra estatal (W1-15) | `src/lirpf/2026/state_gross_tax.catala_en.md` | `auditado` | 1 | Golden cap. 15 |
| LIRPF | Arts. 67–70, DT 18.ª, DA 50.ª y 58.ª | Cuota líquida estatal (W1-16) | `src/lirpf/2026/state_deductions.catala_en.md` | `auditado` | 1 | |
| LIRPF | Arts. 80, 81 y 81 bis | Deducciones en cuota diferencial (W1-17) | `src/lirpf/2026/differential_deductions.catala_en.md` | `auditado` | 1 | Golden cap. 18 (art. 80.2) |
| LIRPF / RIRPF | Arts. 99–101 LIRPF; 74–112 RIRPF | Retenciones y Modelo 130 (W1-18) | `src/lirpf/2026/withholdings.catala_en.md` | `auditado` | 0 | Art. 101.11 y RIRPF 85/109/110 en redacción 2026 |
| LIRPF / RIRPF | Art. 93 LIRPF; 113–120 RIRPF | Régimen de impatriados (W1-19) | `src/lirpf/2026/beckham_regime.catala_en.md` | `auditado` | 0 | |
| LIRPF / RIRPF | Art. 96 LIRPF; 61 RIRPF; Modelo 100 | Obligación de declarar e integrador estatal (W1-20) | `src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md` | `auditado` | 2 | |

## Oleada 1 — módulos esqueleto (tickets de `docs/WAVE1_BACKLOG.json`)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| B0-02 | `Fiscal_math` | `src/core/fiscal_math.catala_en.md` | `auditado` |
| W1-01 | `Exemptions_and_accrual` | `src/lirpf/2026/exemptions_and_accrual.catala_en.md` | `auditado` |
| W1-02 | `Employment_gross` | `src/lirpf/2026/employment_gross.catala_en.md` | `auditado` |
| W1-03 | `Employment_net` | `src/lirpf/2026/employment_net.catala_en.md` | `auditado` |
| W1-04 | `Real_estate_income` | `src/lirpf/2026/real_estate_income.catala_en.md` | `auditado` |
| W1-05 | `Movable_capital_income` | `src/lirpf/2026/movable_capital_income.catala_en.md` | `auditado` |
| W1-06 | `Business_direct_estimation` | `src/lirpf/2026/business_direct_estimation.catala_en.md` | `auditado` |
| W1-07 | `Business_objective_and_reductions` | `src/lirpf/2026/business_objective_and_reductions.catala_en.md` | `auditado` |
| W1-08 | `Capital_gains_rules` | `src/lirpf/2026/capital_gains_rules.catala_en.md` | `auditado` |
| W1-09 | `Capital_gains_exemptions` | `src/lirpf/2026/capital_gains_exemptions.catala_en.md` | `auditado` |
| W1-10 | `Imputed_income` | `src/lirpf/2026/imputed_income.catala_en.md` | `auditado` |
| W1-12 | `Joint_filing` | `src/lirpf/2026/joint_filing.catala_en.md` | `auditado` |
| W1-13 | `Tax_bases_integration` | `src/lirpf/2026/tax_bases_integration.catala_en.md` | `auditado` |
| W1-14 | `Tax_base_reductions` | `src/lirpf/2026/tax_base_reductions.catala_en.md` | `auditado` |
| W1-15 | `State_gross_tax` | `src/lirpf/2026/state_gross_tax.catala_en.md` | `auditado` |
| W1-16 | `State_deductions` | `src/lirpf/2026/state_deductions.catala_en.md` | `auditado` |
| W1-17 | `Differential_deductions` | `src/lirpf/2026/differential_deductions.catala_en.md` | `auditado` |
| W1-18 | `Withholdings` | `src/lirpf/2026/withholdings.catala_en.md` | `auditado` |
| W1-19 | `Beckham_regime` | `src/lirpf/2026/beckham_regime.catala_en.md` | `auditado` |
| W1-20 | `Filing_obligation_and_modelo100` | `src/lirpf/2026/filing_obligation_and_modelo100.catala_en.md` | `auditado` |

Nota (2026-12-10, tras la Fase II): `auditado` = texto literal verificado contra `sources/` por `scripts/check_legal_text.py`, sin hacks anti-conflicto, suite completa en ocaml/python/c. «Golden AEAT» cuenta los casos de `tests/golden_aeat/` que recorren el módulo. Para `validado_aeat` falta la Wave Gate 3 (≥15 golden, fuzzing y testing diferencial).

## Oleada 2A — Galicia y Madrid (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-GA-01 | `Galicia_scale` | `src/ccaa/2026/galicia/galicia_scale.catala_en.md` | `auditado` |
| W2-GA-02 | `Galicia_minimum` | `src/ccaa/2026/galicia/galicia_minimum.catala_en.md` | `auditado` |
| W2-GA-03 | `Galicia_birth_deduction` | `src/ccaa/2026/galicia/galicia_birth_deduction.catala_en.md` | `auditado` |
| W2-GA-04 | `Galicia_family_deductions` | `src/ccaa/2026/galicia/galicia_family_deductions.catala_en.md` | `auditado` |
| W2-GA-05 | `Galicia_care_and_rent_deductions` | `src/ccaa/2026/galicia/galicia_care_and_rent_deductions.catala_en.md` | `auditado` |
| W2-GA-06 | `Galicia_assistance_and_internet_deductions` | `src/ccaa/2026/galicia/galicia_assistance_and_internet_deductions.catala_en.md` | `auditado` |
| W2-GA-07 | `Galicia_new_company_deductions` | `src/ccaa/2026/galicia/galicia_new_company_deductions.catala_en.md` | `auditado` |
| W2-GA-08 | `Galicia_market_and_project_deductions` | `src/ccaa/2026/galicia/galicia_market_and_project_deductions.catala_en.md` | `auditado` |
| W2-GA-09 | `Galicia_donations_and_agrarian_deductions` | `src/ccaa/2026/galicia/galicia_donations_and_agrarian_deductions.catala_en.md` | `auditado` |
| W2-GA-10 | `Galicia_energy_deductions` | `src/ccaa/2026/galicia/galicia_energy_deductions.catala_en.md` | `auditado` |
| W2-GA-11 | `Galicia_heritage_and_village_deductions` | `src/ccaa/2026/galicia/galicia_heritage_and_village_deductions.catala_en.md` | `auditado` |
| W2-GA-12 | `Galicia_empty_dwelling_deductions` | `src/ccaa/2026/galicia/galicia_empty_dwelling_deductions.catala_en.md` | `auditado` |
| W2-GA-13 | `Galicia_subsidy_deductions` | `src/ccaa/2026/galicia/galicia_subsidy_deductions.catala_en.md` | `auditado` |
| W2-GA-14 | `Galicia_school_materials_deduction` | `src/ccaa/2026/galicia/galicia_school_materials_deduction.catala_en.md` | `auditado` |
| W2-GA-15 | `Galicia_tax_liability` | `src/ccaa/2026/galicia/galicia_tax_liability.catala_en.md` | `auditado` |
| W2-M-01 | `Madrid_regional_gross_tax` | `src/ccaa/2026/madrid/madrid_regional_gross_tax.catala_en.md` | `auditado` |
| W2-M-02 | `Madrid_taxpayer_and_ascendants_minimum` | `src/ccaa/2026/madrid/madrid_taxpayer_and_ascendants_minimum.catala_en.md` | `auditado` |
| W2-M-03 | `Madrid_descendants_minimum` | `src/ccaa/2026/madrid/madrid_descendants_minimum.catala_en.md` | `auditado` |
| W2-M-04 | `Madrid_disability_minimum` | `src/ccaa/2026/madrid/madrid_disability_minimum.catala_en.md` | `auditado` |
| W2-M-05 | `Madrid_birth_and_adoption_deductions` | `src/ccaa/2026/madrid/madrid_birth_and_adoption_deductions.catala_en.md` | `auditado` |
| W2-M-06 | `Madrid_foster_care_deductions` | `src/ccaa/2026/madrid/madrid_foster_care_deductions.catala_en.md` | `auditado` |
| W2-M-07 | `Madrid_housing_lease_deductions` | `src/ccaa/2026/madrid/madrid_housing_lease_deductions.catala_en.md` | `auditado` |
| W2-M-08 | `Madrid_ascendants_and_selfemployment_deductions` | `src/ccaa/2026/madrid/madrid_ascendants_and_selfemployment_deductions.catala_en.md` | `auditado` |
| W2-M-09 | `Madrid_vacant_and_depopulation_housing_deductions` | `src/ccaa/2026/madrid/madrid_vacant_and_depopulation_housing_deductions.catala_en.md` | `auditado` |
| W2-M-10 | `Madrid_deferred_housing_deductions` | `src/ccaa/2026/madrid/madrid_deferred_housing_deductions.catala_en.md` | `auditado` |
| W2-M-11 | `Madrid_education_deductions` | `src/ccaa/2026/madrid/madrid_education_deductions.catala_en.md` | `auditado` |
| W2-M-12 | `Madrid_mortgage_interest_deductions` | `src/ccaa/2026/madrid/madrid_mortgage_interest_deductions.catala_en.md` | `auditado` |
| W2-M-13 | `Madrid_studies_deductions` | `src/ccaa/2026/madrid/madrid_studies_deductions.catala_en.md` | `auditado` |
| W2-M-14 | `Madrid_large_family_deductions` | `src/ccaa/2026/madrid/madrid_large_family_deductions.catala_en.md` | `auditado` |
| W2-M-15 | `Madrid_investment_deductions` | `src/ccaa/2026/madrid/madrid_investment_deductions.catala_en.md` | `auditado` |
| W2-M-16 | `Madrid_donations_deduction` | `src/ccaa/2026/madrid/madrid_donations_deduction.catala_en.md` | `auditado` |
| W2-M-17 | `Madrid_deduction_limits` | `src/ccaa/2026/madrid/madrid_deduction_limits.catala_en.md` | `auditado` |
| W2-M-18 | `Madrid_regional_settlement` | `src/ccaa/2026/madrid/madrid_regional_settlement.catala_en.md` | `auditado` |

## Oleada 2 — andalucia (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-AN-01 | `Andalucia_scale` | `src/ccaa/2026/andalucia/andalucia_scale.catala_en.md` | `auditado` |
| W2-AN-02 | `Andalucia_minimum` | `src/ccaa/2026/andalucia/andalucia_minimum.catala_en.md` | `auditado` |
| W2-AN-03 | `Andalucia_housing_deductions` | `src/ccaa/2026/andalucia/andalucia_housing_deductions.catala_en.md` | `auditado` |
| W2-AN-04 | `Andalucia_birth_and_adoption_deductions` | `src/ccaa/2026/andalucia/andalucia_birth_and_adoption_deductions.catala_en.md` | `auditado` |
| W2-AN-05 | `Andalucia_family_deductions` | `src/ccaa/2026/andalucia/andalucia_family_deductions.catala_en.md` | `auditado` |
| W2-AN-06 | `Andalucia_education_deduction` | `src/ccaa/2026/andalucia/andalucia_education_deduction.catala_en.md` | `auditado` |
| W2-AN-07 | `Andalucia_disability_deductions` | `src/ccaa/2026/andalucia/andalucia_disability_deductions.catala_en.md` | `auditado` |
| W2-AN-08 | `Andalucia_care_deductions` | `src/ccaa/2026/andalucia/andalucia_care_deductions.catala_en.md` | `auditado` |
| W2-AN-09 | `Andalucia_company_investment_deduction` | `src/ccaa/2026/andalucia/andalucia_company_investment_deduction.catala_en.md` | `auditado` |
| W2-AN-10 | `Andalucia_legal_defence_and_donations_deductions` | `src/ccaa/2026/andalucia/andalucia_legal_defence_and_donations_deductions.catala_en.md` | `auditado` |
| W2-AN-11 | `Andalucia_sport_veterinary_and_celiac_deductions` | `src/ccaa/2026/andalucia/andalucia_sport_veterinary_and_celiac_deductions.catala_en.md` | `auditado` |
| W2-AN-12 | `Andalucia_tax_liability` | `src/ccaa/2026/andalucia/andalucia_tax_liability.catala_en.md` | `auditado` |

## Oleada 2 — cataluna (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-CT-01 | `Catalonia_scale` | `src/ccaa/2026/cataluna/catalonia_scale.catala_en.md` | `auditado` |
| W2-CT-02 | `Catalonia_minimum` | `src/ccaa/2026/cataluna/catalonia_minimum.catala_en.md` | `auditado` |
| W2-CT-03 | `Catalonia_birth_and_foster_deductions` | `src/ccaa/2026/cataluna/catalonia_birth_and_foster_deductions.catala_en.md` | `auditado` |
| W2-CT-04 | `Catalonia_widowhood_and_celiac_deductions` | `src/ccaa/2026/cataluna/catalonia_widowhood_and_celiac_deductions.catala_en.md` | `auditado` |
| W2-CT-05 | `Catalonia_rent_deductions` | `src/ccaa/2026/cataluna/catalonia_rent_deductions.catala_en.md` | `auditado` |
| W2-CT-06 | `Catalonia_housing_deductions` | `src/ccaa/2026/cataluna/catalonia_housing_deductions.catala_en.md` | `auditado` |
| W2-CT-07 | `Catalonia_master_loan_and_multipayer_deductions` | `src/ccaa/2026/cataluna/catalonia_master_loan_and_multipayer_deductions.catala_en.md` | `auditado` |
| W2-CT-08 | `Catalonia_language_and_research_donations_deductions` | `src/ccaa/2026/cataluna/catalonia_language_and_research_donations_deductions.catala_en.md` | `auditado` |
| W2-CT-09 | `Catalonia_environment_and_forest_deductions` | `src/ccaa/2026/cataluna/catalonia_environment_and_forest_deductions.catala_en.md` | `auditado` |
| W2-CT-10 | `Catalonia_angel_investor_deduction` | `src/ccaa/2026/cataluna/catalonia_angel_investor_deduction.catala_en.md` | `auditado` |
| W2-CT-11 | `Catalonia_cooperative_deduction` | `src/ccaa/2026/cataluna/catalonia_cooperative_deduction.catala_en.md` | `auditado` |
| W2-CT-12 | `Catalonia_thalidomide_deduction` | `src/ccaa/2026/cataluna/catalonia_thalidomide_deduction.catala_en.md` | `auditado` |
| W2-CT-13 | `Catalonia_tax_liability` | `src/ccaa/2026/cataluna/catalonia_tax_liability.catala_en.md` | `auditado` |

## Oleada 2 — comunitat_valenciana (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-CV-01 | `Valencia_scale` | `src/ccaa/2026/comunitat_valenciana/valencia_scale.catala_en.md` | `auditado` |
| W2-CV-02 | `Valencia_minimum` | `src/ccaa/2026/comunitat_valenciana/valencia_minimum.catala_en.md` | `auditado` |
| W2-CV-03 | `Valencia_deduction_limits` | `src/ccaa/2026/comunitat_valenciana/valencia_deduction_limits.catala_en.md` | `auditado` |
| W2-CV-04 | `Valencia_birth_and_foster_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_birth_and_foster_deductions.catala_en.md` | `auditado` |
| W2-CV-05 | `Valencia_family_structure_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_family_structure_deductions.catala_en.md` | `auditado` |
| W2-CV-06 | `Valencia_childcare_and_reconciliation_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_childcare_and_reconciliation_deductions.catala_en.md` | `auditado` |
| W2-CV-07 | `Valencia_disabled_and_ascendants_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_disabled_and_ascendants_deductions.catala_en.md` | `auditado` |
| W2-CV-08 | `Valencia_household_employee_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_household_employee_deduction.catala_en.md` | `auditado` |
| W2-CV-09 | `Valencia_rental_income_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_rental_income_deduction.catala_en.md` | `auditado` |
| W2-CV-10 | `Valencia_home_acquisition_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_home_acquisition_deductions.catala_en.md` | `auditado` |
| W2-CV-11 | `Valencia_home_lease_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_home_lease_deductions.catala_en.md` | `auditado` |
| W2-CV-12 | `Valencia_energy_installation_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_energy_installation_deduction.catala_en.md` | `auditado` |
| W2-CV-13 | `Valencia_ecological_and_heritage_donations` | `src/ccaa/2026/comunitat_valenciana/valencia_ecological_and_heritage_donations.catala_en.md` | `auditado` |
| W2-CV-14 | `Valencia_cultural_patronage_donations` | `src/ccaa/2026/comunitat_valenciana/valencia_cultural_patronage_donations.catala_en.md` | `auditado` |
| W2-CV-15 | `Valencia_housing_loan_cost_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_housing_loan_cost_deduction.catala_en.md` | `auditado` |
| W2-CV-16 | `Valencia_school_materials_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_school_materials_deduction.catala_en.md` | `auditado` |
| W2-CV-17 | `Valencia_home_works_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_home_works_deduction.catala_en.md` | `auditado` |
| W2-CV-18 | `Valencia_cultural_and_music_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_cultural_and_music_deductions.catala_en.md` | `auditado` |
| W2-CV-19 | `Valencia_electric_vehicle_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_electric_vehicle_deduction.catala_en.md` | `auditado` |
| W2-CV-20 | `Valencia_business_investment_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_business_investment_deduction.catala_en.md` | `auditado` |
| W2-CV-21 | `Valencia_depopulation_residence_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_depopulation_residence_deduction.catala_en.md` | `auditado` |
| W2-CV-22 | `Valencia_health_and_sport_deductions` | `src/ccaa/2026/comunitat_valenciana/valencia_health_and_sport_deductions.catala_en.md` | `auditado` |
| W2-CV-23 | `Valencia_fertility_treatment_deduction` | `src/ccaa/2026/comunitat_valenciana/valencia_fertility_treatment_deduction.catala_en.md` | `auditado` |
| W2-CV-24 | `Valencia_tax_liability` | `src/ccaa/2026/comunitat_valenciana/valencia_tax_liability.catala_en.md` | `pendiente` |

## Oleada 2 — cantabria (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-CB-01 | `Cantabria_scale` | `src/ccaa/2026/cantabria/cantabria_scale.catala_en.md` | `auditado` |
| W2-CB-02 | `Cantabria_rent_deductions` | `src/ccaa/2026/cantabria/cantabria_rent_deductions.catala_en.md` | `auditado` |
| W2-CB-03 | `Cantabria_childcare_deductions` | `src/ccaa/2026/cantabria/cantabria_childcare_deductions.catala_en.md` | `auditado` |
| W2-CB-04 | `Cantabria_family_care_and_birth_deductions` | `src/ccaa/2026/cantabria/cantabria_family_care_and_birth_deductions.catala_en.md` | `auditado` |
| W2-CB-05 | `Cantabria_foster_and_single_parent_deductions` | `src/ccaa/2026/cantabria/cantabria_foster_and_single_parent_deductions.catala_en.md` | `auditado` |
| W2-CB-06 | `Cantabria_health_expense_deductions` | `src/ccaa/2026/cantabria/cantabria_health_expense_deductions.catala_en.md` | `auditado` |
| W2-CB-07 | `Cantabria_education_deduction` | `src/ccaa/2026/cantabria/cantabria_education_deduction.catala_en.md` | `auditado` |
| W2-CB-08 | `Cantabria_household_employee_deduction` | `src/ccaa/2026/cantabria/cantabria_household_employee_deduction.catala_en.md` | `auditado` |
| W2-CB-09 | `Cantabria_home_improvement_deduction` | `src/ccaa/2026/cantabria/cantabria_home_improvement_deduction.catala_en.md` | `auditado` |
| W2-CB-10 | `Cantabria_young_home_acquisition_deduction` | `src/ccaa/2026/cantabria/cantabria_young_home_acquisition_deduction.catala_en.md` | `auditado` |
| W2-CB-11 | `Cantabria_donations_deduction` | `src/ccaa/2026/cantabria/cantabria_donations_deduction.catala_en.md` | `auditado` |
| W2-CB-12 | `Cantabria_investment_deductions` | `src/ccaa/2026/cantabria/cantabria_investment_deductions.catala_en.md` | `auditado` |
| W2-CB-13 | `Cantabria_vacant_dwelling_deduction` | `src/ccaa/2026/cantabria/cantabria_vacant_dwelling_deduction.catala_en.md` | `auditado` |
| W2-CB-14 | `Cantabria_depopulation_relocation_deductions` | `src/ccaa/2026/cantabria/cantabria_depopulation_relocation_deductions.catala_en.md` | `auditado` |
| W2-CB-15 | `Cantabria_depopulation_residence_deduction` | `src/ccaa/2026/cantabria/cantabria_depopulation_residence_deduction.catala_en.md` | `auditado` |
| W2-CB-16 | `Cantabria_new_residents_deductions` | `src/ccaa/2026/cantabria/cantabria_new_residents_deductions.catala_en.md` | `auditado` |
| W2-CB-17 | `Cantabria_sport_and_environment_deductions` | `src/ccaa/2026/cantabria/cantabria_sport_and_environment_deductions.catala_en.md` | `auditado` |
| W2-CB-18 | `Cantabria_tax_liability` | `src/ccaa/2026/cantabria/cantabria_tax_liability.catala_en.md` | `auditado` |

## Oleada 2 — extremadura (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-EX-01 | `Extremadura_scale` | `src/ccaa/2026/extremadura/extremadura_scale.catala_en.md` | `auditado` |
| W2-EX-02 | `Extremadura_employment_and_widowhood_deductions` | `src/ccaa/2026/extremadura/extremadura_employment_and_widowhood_deductions.catala_en.md` | `auditado` |
| W2-EX-03 | `Extremadura_birth_and_foster_deductions` | `src/ccaa/2026/extremadura/extremadura_birth_and_foster_deductions.catala_en.md` | `auditado` |
| W2-EX-04 | `Extremadura_care_deductions` | `src/ccaa/2026/extremadura/extremadura_care_deductions.catala_en.md` | `auditado` |
| W2-EX-05 | `Extremadura_primary_housing_deductions` | `src/ccaa/2026/extremadura/extremadura_primary_housing_deductions.catala_en.md` | `auditado` |
| W2-EX-06 | `Extremadura_vacant_housing_and_rehabilitation_deductions` | `src/ccaa/2026/extremadura/extremadura_vacant_housing_and_rehabilitation_deductions.catala_en.md` | `auditado` |
| W2-EX-07 | `Extremadura_school_materials_deduction` | `src/ccaa/2026/extremadura/extremadura_school_materials_deduction.catala_en.md` | `auditado` |
| W2-EX-08 | `Extremadura_business_investment_deduction` | `src/ccaa/2026/extremadura/extremadura_business_investment_deduction.catala_en.md` | `auditado` |
| W2-EX-09 | `Extremadura_rural_housing_deductions` | `src/ccaa/2026/extremadura/extremadura_rural_housing_deductions.catala_en.md` | `auditado` |
| W2-EX-10 | `Extremadura_small_municipality_deduction` | `src/ccaa/2026/extremadura/extremadura_small_municipality_deduction.catala_en.md` | `auditado` |
| W2-EX-11 | `Extremadura_patronage_donations_deduction` | `src/ccaa/2026/extremadura/extremadura_patronage_donations_deduction.catala_en.md` | `auditado` |
| W2-EX-12 | `Extremadura_relocation_deduction` | `src/ccaa/2026/extremadura/extremadura_relocation_deduction.catala_en.md` | `auditado` |
| W2-EX-13 | `Extremadura_als_deductions` | `src/ccaa/2026/extremadura/extremadura_als_deductions.catala_en.md` | `auditado` |
| W2-EX-14 | `Extremadura_veterinary_expenses_deduction` | `src/ccaa/2026/extremadura/extremadura_veterinary_expenses_deduction.catala_en.md` | `auditado` |
| W2-EX-15 | `Extremadura_deduction_limits` | `src/ccaa/2026/extremadura/extremadura_deduction_limits.catala_en.md` | `auditado` |
| W2-EX-16 | `Extremadura_tax_liability` | `src/ccaa/2026/extremadura/extremadura_tax_liability.catala_en.md` | `auditado` |

## Oleada 2 — illes_balears (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-IB-01 | `BalearicIslands_scale` | `src/ccaa/2026/illes_balears/balearicislands_scale.catala_en.md` | `auditado` |
| W2-IB-02 | `BalearicIslands_minimum` | `src/ccaa/2026/illes_balears/balearicislands_minimum.catala_en.md` | `auditado` |
| W2-IB-03 | `BalearicIslands_home_sustainability_and_mortgage_deductions` | `src/ccaa/2026/illes_balears/balearicislands_home_sustainability_and_mortgage_deductions.catala_en.md` | `pendiente` |
| W2-IB-04 | `BalearicIslands_rent_deductions` | `src/ccaa/2026/illes_balears/balearicislands_rent_deductions.catala_en.md` | `auditado` |
| W2-IB-05 | `BalearicIslands_landlord_and_occupied_home_deductions` | `src/ccaa/2026/illes_balears/balearicislands_landlord_and_occupied_home_deductions.catala_en.md` | `pendiente` |
| W2-IB-06 | `BalearicIslands_subsidy_average_rate_deductions` | `src/ccaa/2026/illes_balears/balearicislands_subsidy_average_rate_deductions.catala_en.md` | `pendiente` |
| W2-IB-07 | `BalearicIslands_education_deductions` | `src/ccaa/2026/illes_balears/balearicislands_education_deductions.catala_en.md` | `pendiente` |
| W2-IB-08 | `BalearicIslands_cultural_and_research_donations_deductions` | `src/ccaa/2026/illes_balears/balearicislands_cultural_and_research_donations_deductions.catala_en.md` | `pendiente` |
| W2-IB-09 | `BalearicIslands_language_and_third_sector_donations_deductions` | `src/ccaa/2026/illes_balears/balearicislands_language_and_third_sector_donations_deductions.catala_en.md` | `pendiente` |
| W2-IB-10 | `BalearicIslands_disability_and_ela_deductions` | `src/ccaa/2026/illes_balears/balearicislands_disability_and_ela_deductions.catala_en.md` | `pendiente` |
| W2-IB-11 | `BalearicIslands_care_deductions` | `src/ccaa/2026/illes_balears/balearicislands_care_deductions.catala_en.md` | `pendiente` |
| W2-IB-12 | `BalearicIslands_birth_and_adoption_deductions` | `src/ccaa/2026/illes_balears/balearicislands_birth_and_adoption_deductions.catala_en.md` | `pendiente` |
| W2-IB-13 | `BalearicIslands_company_investment_deduction` | `src/ccaa/2026/illes_balears/balearicislands_company_investment_deduction.catala_en.md` | `pendiente` |
| W2-IB-14 | `BalearicIslands_selfemployment_and_hard_to_fill_deductions` | `src/ccaa/2026/illes_balears/balearicislands_selfemployment_and_hard_to_fill_deductions.catala_en.md` | `auditado` |
| W2-IB-15 | `BalearicIslands_tax_liability` | `src/ccaa/2026/illes_balears/balearicislands_tax_liability.catala_en.md` | `auditado` |

## Oleada 2 — asturias (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-AS-01 | `Asturias_scale` | `src/ccaa/2026/asturias/asturias_scale.catala_en.md` | `auditado` |
| W2-AS-02 | `Asturias_taxpayer_and_ascendants_minimum` | `src/ccaa/2026/asturias/asturias_taxpayer_and_ascendants_minimum.catala_en.md` | `auditado` |
| W2-AS-03 | `Asturias_descendants_minimum` | `src/ccaa/2026/asturias/asturias_descendants_minimum.catala_en.md` | `auditado` |
| W2-AS-04 | `Asturias_disability_minimum` | `src/ccaa/2026/asturias/asturias_disability_minimum.catala_en.md` | `auditado` |
| W2-AS-05 | `Asturias_foster_care_deductions` | `src/ccaa/2026/asturias/asturias_foster_care_deductions.catala_en.md` | `auditado` |
| W2-AS-06 | `Asturias_home_acquisition_deductions` | `src/ccaa/2026/asturias/asturias_home_acquisition_deductions.catala_en.md` | `auditado` |
| W2-AS-07 | `Asturias_rent_deductions` | `src/ccaa/2026/asturias/asturias_rent_deductions.catala_en.md` | `auditado` |
| W2-AS-08 | `Asturias_birth_and_adoption_deductions` | `src/ccaa/2026/asturias/asturias_birth_and_adoption_deductions.catala_en.md` | `auditado` |
| W2-AS-09 | `Asturias_family_deductions` | `src/ccaa/2026/asturias/asturias_family_deductions.catala_en.md` | `auditado` |
| W2-AS-10 | `Asturias_childcare_deductions` | `src/ccaa/2026/asturias/asturias_childcare_deductions.catala_en.md` | `auditado` |
| W2-AS-11 | `Asturias_school_materials_deduction` | `src/ccaa/2026/asturias/asturias_school_materials_deduction.catala_en.md` | `auditado` |
| W2-AS-12 | `Asturias_selfemployment_and_transport_deductions` | `src/ccaa/2026/asturias/asturias_selfemployment_and_transport_deductions.catala_en.md` | `auditado` |
| W2-AS-13 | `Asturias_qualification_and_relocation_deductions` | `src/ccaa/2026/asturias/asturias_qualification_and_relocation_deductions.catala_en.md` | `auditado` |
| W2-AS-14 | `Asturias_housing_and_vehicle_deductions` | `src/ccaa/2026/asturias/asturias_housing_and_vehicle_deductions.catala_en.md` | `auditado` |
| W2-AS-15 | `Asturias_emancipation_and_vital_expenses_deductions` | `src/ccaa/2026/asturias/asturias_emancipation_and_vital_expenses_deductions.catala_en.md` | `auditado` |
| W2-AS-16 | `Asturias_subsidy_and_celiac_deductions` | `src/ccaa/2026/asturias/asturias_subsidy_and_celiac_deductions.catala_en.md` | `auditado` |
| W2-AS-17 | `Asturias_forest_certification_deduction` | `src/ccaa/2026/asturias/asturias_forest_certification_deduction.catala_en.md` | `auditado` |
| W2-AS-18 | `Asturias_work_accident_descendants_deduction` | `src/ccaa/2026/asturias/asturias_work_accident_descendants_deduction.catala_en.md` | `auditado` |
| W2-AS-19 | `Asturias_company_investment_deduction` | `src/ccaa/2026/asturias/asturias_company_investment_deduction.catala_en.md` | `auditado` |
| W2-AS-20 | `Asturias_tax_liability` | `src/ccaa/2026/asturias/asturias_tax_liability.catala_en.md` | `auditado` |

## Oleada 2 — castilla_la_mancha (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-CM-01 | `CastileLaMancha_scale` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_scale.catala_en.md` | `auditado` |
| W2-CM-02 | `CastileLaMancha_birth_and_family_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_birth_and_family_deductions.catala_en.md` | `auditado` |
| W2-CM-03 | `CastileLaMancha_education_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_education_deductions.catala_en.md` | `auditado` |
| W2-CM-04 | `CastileLaMancha_disability_and_elderly_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_disability_and_elderly_deductions.catala_en.md` | `auditado` |
| W2-CM-05 | `CastileLaMancha_foster_care_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_foster_care_deductions.catala_en.md` | `auditado` |
| W2-CM-06 | `CastileLaMancha_rent_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_rent_deductions.catala_en.md` | `auditado` |
| W2-CM-07 | `CastileLaMancha_family_rent_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_family_rent_deductions.catala_en.md` | `auditado` |
| W2-CM-08 | `CastileLaMancha_donations_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_donations_deductions.catala_en.md` | `auditado` |
| W2-CM-09 | `CastileLaMancha_housing_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_housing_deductions.catala_en.md` | `auditado` |
| W2-CM-10 | `CastileLaMancha_rural_residence_deduction` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_rural_residence_deduction.catala_en.md` | `auditado` |
| W2-CM-11 | `CastileLaMancha_relocation_deduction` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_relocation_deduction.catala_en.md` | `auditado` |
| W2-CM-12 | `CastileLaMancha_investment_deductions` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_investment_deductions.catala_en.md` | `auditado` |
| W2-CM-13 | `CastileLaMancha_assistance_dog_deduction` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_assistance_dog_deduction.catala_en.md` | `auditado` |
| W2-CM-14 | `CastileLaMancha_tax_liability` | `src/ccaa/2026/castilla_la_mancha/castilelamancha_tax_liability.catala_en.md` | `auditado` |

## Oleada 2 — aragon (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-AR-01 | `Aragon_scale` | `src/ccaa/2026/aragon/aragon_scale.catala_en.md` | `auditado` |
| W2-AR-02 | `Aragon_birth_and_disability_deductions` | `src/ccaa/2026/aragon/aragon_birth_and_disability_deductions.catala_en.md` | `auditado` |
| W2-AR-03 | `Aragon_adoption_and_first_child_deductions` | `src/ccaa/2026/aragon/aragon_adoption_and_first_child_deductions.catala_en.md` | `auditado` |
| W2-AR-04 | `Aragon_dependent_care_deduction` | `src/ccaa/2026/aragon/aragon_dependent_care_deduction.catala_en.md` | `auditado` |
| W2-AR-05 | `Aragon_ecological_and_research_donations_deduction` | `src/ccaa/2026/aragon/aragon_ecological_and_research_donations_deduction.catala_en.md` | `auditado` |
| W2-AR-06 | `Aragon_rural_housing_deductions` | `src/ccaa/2026/aragon/aragon_rural_housing_deductions.catala_en.md` | `auditado` |
| W2-AR-07 | `Aragon_investment_deductions` | `src/ccaa/2026/aragon/aragon_investment_deductions.catala_en.md` | `auditado` |
| W2-AR-08 | `Aragon_school_materials_deduction` | `src/ccaa/2026/aragon/aragon_school_materials_deduction.catala_en.md` | `auditado` |
| W2-AR-09 | `Aragon_rent_deductions` | `src/ccaa/2026/aragon/aragon_rent_deductions.catala_en.md` | `auditado` |
| W2-AR-10 | `Aragon_senior_and_transport_deductions` | `src/ccaa/2026/aragon/aragon_senior_and_transport_deductions.catala_en.md` | `auditado` |
| W2-AR-11 | `Aragon_childcare_deduction` | `src/ccaa/2026/aragon/aragon_childcare_deduction.catala_en.md` | `auditado` |
| W2-AR-12 | `Aragon_support_classes_and_autonomy_training_deductions` | `src/ccaa/2026/aragon/aragon_support_classes_and_autonomy_training_deductions.catala_en.md` | `auditado` |
| W2-AR-13 | `Aragon_depopulation_residence_deduction` | `src/ccaa/2026/aragon/aragon_depopulation_residence_deduction.catala_en.md` | `auditado` |
| W2-AR-14 | `Aragon_tax_liability` | `src/ccaa/2026/aragon/aragon_tax_liability.catala_en.md` | `auditado` |

## Oleada 2 — canarias (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-CA-01 | `Canarias_scale` | `src/ccaa/2026/canarias/canarias_scale.catala_en.md` | `auditado` |
| W2-CA-02 | `Canarias_minimum` | `src/ccaa/2026/canarias/canarias_minimum.catala_en.md` | `auditado` |
| W2-CA-03 | `Canarias_deduction_limits` | `src/ccaa/2026/canarias/canarias_deduction_limits.catala_en.md` | `auditado` |
| W2-CA-04 | `Canarias_ecological_and_heritage_donations` | `src/ccaa/2026/canarias/canarias_ecological_and_heritage_donations.catala_en.md` | `auditado` |
| W2-CA-05 | `Canarias_cultural_and_nonprofit_donations` | `src/ccaa/2026/canarias/canarias_cultural_and_nonprofit_donations.catala_en.md` | `auditado` |
| W2-CA-06 | `Canarias_built_heritage_and_home_investment_deductions` | `src/ccaa/2026/canarias/canarias_built_heritage_and_home_investment_deductions.catala_en.md` | `auditado` |
| W2-CA-07 | `Canarias_home_works_deductions` | `src/ccaa/2026/canarias/canarias_home_works_deductions.catala_en.md` | `auditado` |
| W2-CA-08 | `Canarias_primary_residence_rent_deductions` | `src/ccaa/2026/canarias/canarias_primary_residence_rent_deductions.catala_en.md` | `auditado` |
| W2-CA-09 | `Canarias_landlord_expense_deductions` | `src/ccaa/2026/canarias/canarias_landlord_expense_deductions.catala_en.md` | `auditado` |
| W2-CA-10 | `Canarias_rental_market_placement_deduction` | `src/ccaa/2026/canarias/canarias_rental_market_placement_deduction.catala_en.md` | `auditado` |
| W2-CA-11 | `Canarias_birth_and_large_family_deductions` | `src/ccaa/2026/canarias/canarias_birth_and_large_family_deductions.catala_en.md` | `auditado` |
| W2-CA-12 | `Canarias_personal_circumstances_deductions` | `src/ccaa/2026/canarias/canarias_personal_circumstances_deductions.catala_en.md` | `auditado` |
| W2-CA-13 | `Canarias_foster_care_and_childcare_deductions` | `src/ccaa/2026/canarias/canarias_foster_care_and_childcare_deductions.catala_en.md` | `auditado` |
| W2-CA-14 | `Canarias_study_expense_deductions` | `src/ccaa/2026/canarias/canarias_study_expense_deductions.catala_en.md` | `auditado` |
| W2-CA-15 | `Canarias_company_investment_deduction` | `src/ccaa/2026/canarias/canarias_company_investment_deduction.catala_en.md` | `auditado` |
| W2-CA-16 | `Canarias_relocation_and_unemployment_deductions` | `src/ccaa/2026/canarias/canarias_relocation_and_unemployment_deductions.catala_en.md` | `auditado` |
| W2-CA-17 | `Canarias_health_and_care_deductions` | `src/ccaa/2026/canarias/canarias_health_and_care_deductions.catala_en.md` | `auditado` |
| W2-CA-18 | `Canarias_tax_liability` | `src/ccaa/2026/canarias/canarias_tax_liability.catala_en.md` | `auditado` |

## Oleada 2 — murcia (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-MU-01 | `Murcia_scale` | `src/ccaa/2026/murcia/murcia_scale.catala_en.md` | `auditado` |
| W2-MU-02 | `Murcia_housing_deductions` | `src/ccaa/2026/murcia/murcia_housing_deductions.catala_en.md` | `auditado` |
| W2-MU-03 | `Murcia_transitional_housing_deductions` | `src/ccaa/2026/murcia/murcia_transitional_housing_deductions.catala_en.md` | `auditado` |
| W2-MU-04 | `Murcia_rent_deduction` | `src/ccaa/2026/murcia/murcia_rent_deduction.catala_en.md` | `auditado` |
| W2-MU-05 | `Murcia_donations_deductions` | `src/ccaa/2026/murcia/murcia_donations_deductions.catala_en.md` | `auditado` |
| W2-MU-06 | `Murcia_childcare_deduction` | `src/ccaa/2026/murcia/murcia_childcare_deduction.catala_en.md` | `auditado` |
| W2-MU-07 | `Murcia_water_and_charging_deductions` | `src/ccaa/2026/murcia/murcia_water_and_charging_deductions.catala_en.md` | `auditado` |
| W2-MU-08 | `Murcia_energy_and_electric_vehicle_deductions` | `src/ccaa/2026/murcia/murcia_energy_and_electric_vehicle_deductions.catala_en.md` | `auditado` |
| W2-MU-09 | `Murcia_business_investment_deductions` | `src/ccaa/2026/murcia/murcia_business_investment_deductions.catala_en.md` | `auditado` |
| W2-MU-10 | `Murcia_school_materials_deduction` | `src/ccaa/2026/murcia/murcia_school_materials_deduction.catala_en.md` | `auditado` |
| W2-MU-11 | `Murcia_birth_and_disability_deductions` | `src/ccaa/2026/murcia/murcia_birth_and_disability_deductions.catala_en.md` | `auditado` |
| W2-MU-12 | `Murcia_household_care_deductions` | `src/ccaa/2026/murcia/murcia_household_care_deductions.catala_en.md` | `auditado` |
| W2-MU-13 | `Murcia_foster_care_deduction` | `src/ccaa/2026/murcia/murcia_foster_care_deduction.catala_en.md` | `auditado` |
| W2-MU-14 | `Murcia_single_parent_family_deduction` | `src/ccaa/2026/murcia/murcia_single_parent_family_deduction.catala_en.md` | `auditado` |
| W2-MU-15 | `Murcia_working_women_deduction` | `src/ccaa/2026/murcia/murcia_working_women_deduction.catala_en.md` | `auditado` |
| W2-MU-16 | `Murcia_education_and_health_expense_deductions` | `src/ccaa/2026/murcia/murcia_education_and_health_expense_deductions.catala_en.md` | `auditado` |
| W2-MU-17 | `Murcia_sport_veterinary_and_internet_deductions` | `src/ccaa/2026/murcia/murcia_sport_veterinary_and_internet_deductions.catala_en.md` | `auditado` |
| W2-MU-18 | `Murcia_tax_liability` | `src/ccaa/2026/murcia/murcia_tax_liability.catala_en.md` | `auditado` |

## Oleada 2 — castilla_y_leon (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-CL-01 | `CastileAndLeon_scale` | `src/ccaa/2026/castilla_y_leon/castileandleon_scale.catala_en.md` | `auditado` |
| W2-CL-02 | `CastileAndLeon_minimum` | `src/ccaa/2026/castilla_y_leon/castileandleon_minimum.catala_en.md` | `auditado` |
| W2-CL-03 | `CastileAndLeon_large_family_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_large_family_deduction.catala_en.md` | `auditado` |
| W2-CL-04 | `CastileAndLeon_birth_and_adoption_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_birth_and_adoption_deductions.catala_en.md` | `auditado` |
| W2-CL-05 | `CastileAndLeon_multiple_birth_and_adoption_expenses_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_multiple_birth_and_adoption_expenses_deductions.catala_en.md` | `auditado` |
| W2-CL-06 | `CastileAndLeon_childcare_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_childcare_deductions.catala_en.md` | `auditado` |
| W2-CL-07 | `CastileAndLeon_household_employee_contributions_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_household_employee_contributions_deduction.catala_en.md` | `auditado` |
| W2-CL-08 | `CastileAndLeon_disability_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_disability_deduction.catala_en.md` | `auditado` |
| W2-CL-09 | `CastileAndLeon_housing_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_housing_deductions.catala_en.md` | `auditado` |
| W2-CL-10 | `CastileAndLeon_young_tenant_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_young_tenant_deductions.catala_en.md` | `auditado` |
| W2-CL-11 | `CastileAndLeon_entrepreneurship_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_entrepreneurship_deduction.catala_en.md` | `auditado` |
| W2-CL-12 | `CastileAndLeon_heritage_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_heritage_deductions.catala_en.md` | `auditado` |
| W2-CL-13 | `CastileAndLeon_donations_deductions` | `src/ccaa/2026/castilla_y_leon/castileandleon_donations_deductions.catala_en.md` | `auditado` |
| W2-CL-14 | `CastileAndLeon_electric_vehicle_deduction` | `src/ccaa/2026/castilla_y_leon/castileandleon_electric_vehicle_deduction.catala_en.md` | `auditado` |
| W2-CL-15 | `CastileAndLeon_tax_liability` | `src/ccaa/2026/castilla_y_leon/castileandleon_tax_liability.catala_en.md` | `auditado` |

## Oleada 2 — la_rioja (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-LR-01 | `LaRioja_scale` | `src/ccaa/2026/la_rioja/larioja_scale.catala_en.md` | `pendiente` |
| W2-LR-02 | `LaRioja_minimum` | `src/ccaa/2026/la_rioja/larioja_minimum.catala_en.md` | `auditado` |
| W2-LR-03 | `LaRioja_deduction_limits` | `src/ccaa/2026/la_rioja/larioja_deduction_limits.catala_en.md` | `auditado` |
| W2-LR-04 | `LaRioja_birth_and_adoption_deduction` | `src/ccaa/2026/la_rioja/larioja_birth_and_adoption_deduction.catala_en.md` | `pendiente` |
| W2-LR-05 | `LaRioja_small_municipality_home_deduction` | `src/ccaa/2026/la_rioja/larioja_small_municipality_home_deduction.catala_en.md` | `auditado` |
| W2-LR-06 | `LaRioja_childcare_deductions` | `src/ccaa/2026/la_rioja/larioja_childcare_deductions.catala_en.md` | `pendiente` |
| W2-LR-07 | `LaRioja_foster_care_deduction` | `src/ccaa/2026/la_rioja/larioja_foster_care_deduction.catala_en.md` | `auditado` |
| W2-LR-08 | `LaRioja_vehicle_deductions` | `src/ccaa/2026/la_rioja/larioja_vehicle_deductions.catala_en.md` | `auditado` |
| W2-LR-09 | `LaRioja_emancipated_young_deductions` | `src/ccaa/2026/la_rioja/larioja_emancipated_young_deductions.catala_en.md` | `pendiente` |
| W2-LR-10 | `LaRioja_young_home_deductions` | `src/ccaa/2026/la_rioja/larioja_young_home_deductions.catala_en.md` | `auditado` |
| W2-LR-11 | `LaRioja_patronage_and_heritage_deductions` | `src/ccaa/2026/la_rioja/larioja_patronage_and_heritage_deductions.catala_en.md` | `pendiente` |
| W2-LR-12 | `LaRioja_sport_and_ela_deductions` | `src/ccaa/2026/la_rioja/larioja_sport_and_ela_deductions.catala_en.md` | `pendiente` |
| W2-LR-13 | `LaRioja_agrarian_and_celiac_deductions` | `src/ccaa/2026/la_rioja/larioja_agrarian_and_celiac_deductions.catala_en.md` | `pendiente` |
| W2-LR-14 | `LaRioja_transitional_home_deductions` | `src/ccaa/2026/la_rioja/larioja_transitional_home_deductions.catala_en.md` | `pendiente` |
| W2-LR-15 | `LaRioja_rural_and_disability_works_deductions` | `src/ccaa/2026/la_rioja/larioja_rural_and_disability_works_deductions.catala_en.md` | `auditado` |
| W2-LR-16 | `LaRioja_tax_liability` | `src/ccaa/2026/la_rioja/larioja_tax_liability.catala_en.md` | `auditado` |

## Oleada 4B — Impuesto sobre Sociedades (spec congelada, sin módulo)

`W4-IS-07` está **recongelado en su revisión r5** el 2026-12-15, coordinada con la revisión de las PR
#29, #28 y #26 y con la revisión principal `6354542133` de #31 por
`docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §17 (huella
`81f6cd09e788203e7ce8c1c001fe8010c97f39f3689a6a2d1086a5f8af4d7c89`). Sobre el núcleo determinista de la
r4, la r5 no cambia ninguna lectura del BOE y corrige tres cosas de contrato: el ordinal 2.º del art.
11.3.1.º gana el estado `ImputationEvidenceIncomplete` —con la excepción material y la evidencia de cuotas
incompleta la determinación es `Absent`, y la evidencia tiene que comparar todos los períodos afectados,
sin duplicados ni ausencias—, la certificación del agregado de correcciones no puede declararse completa si
al período le corresponde una reversión de los arts. 11.5 o 11.6 que su dueño único no ha publicado, y las
rutas de planificación, prompt, expansión y ejecución pasan a leer `launch` y `contract_state` (ADR 038
§17.9 y §17.10). Sigue en pie lo de la r4: la base del art. 10 no publica una cifra suelta sino
`LisTaxableBaseOutcome` con estado y bloque opcional —solo hay base con el agregado de correcciones
certificado completo y la compensación de bases imponibles negativas con su límite acreditado—, y el
ordinal 2.º no recibe ni publica la reversión del art. 11.5 (ADR 038 §17.2 y §17.3). La reversión mantiene
**propietario único** en `W4-IS-11`, con el contrato escrito en
`docs/ADR/039-propuesta-techo-y-reversion.md` y sin congelar: `contract_state: bloqueado`, `launch: false`
y tres dudas abiertas (D-11 a D-13, severidad `alta` y `needs_adr: true`) que bloquean su validación. El
art. 11.6 tiene dueño declarado en `W4-IS-11` y su contrato tampoco está congelado. `W4-IS-10` queda
reservado a las cuestiones del art. 11.4 y `W4-IS-09` al art. 11.3.2.º. Las entregas de las PR #14 y #15
siguen anuladas por el recongelado y sus dos PR abiertas como evidencia. Ningún ticket de esta tanda se
declara auditado ni validado, y el lanzamiento sigue parado hasta la revisión personal del diff.

El 2026-12-15 se recuperaron sobre `origin/main` los dos commits de rol de la r5 (`bd4d8e50` del Coder y
`7d46fff9` del Oracle) en un worktree aislado. El cruce ciego da 44 casos del Coder y 54 del Oracle en
verde en `interpret`, `ocaml`, `python` y `c`, y la revisión independiente del Integrador —21 casos
calculados desde el BOE— demostró un defecto material que el rol Coder corrigió: la materialidad del
ordinal 2.º del art. 11.3.1.º se decidía por fecha y no por período impositivo, de modo que el caso
ordinario de un gasto devengado y contabilizado en el mismo ejercicio devolvía
`ImputationEvidenceIncomplete` sin cifra. Tras la corrección son 47 del Coder (44 originales intactas más
tres de la frontera corregida) y 54 del Oracle, en los cuatro backends. La fila de `W4-IS-07` **sigue en
`pendiente`**: implementar y cruzar no es auditar, no hay golden AEAT ni fuzzing, y la duda residual de la
materialidad cuando las dos fechas caen fuera del período calculado necesita un dato más en el contrato,
que es decisión del Planner. Evidencia en `docs/reports/W4-IS-07_cruce_ciego_20261215.md` e interfaz de
consumo en `docs/W4-IS-07_INTERFAZ_VERTICAL.md`.

El 2026-12-15, tras la revisión `6358194205` del PR #66 —auditoría independiente de la r5 con 49 casos
propios en verde y una sonda que falló como debía—, `W4-IS-07` queda **recongelado en su revisión r6
(con la corrección de redacción r7)** por `docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §18
(huella `e3b42581398017f758ad01835602996486555a508c17f701a1ac22211a0d25d4`). Cambia solo el contrato
de la materialidad del ordinal 2.º del art. 11.3.1.º, no la letra de los arts. 10, 11.3.1.º y 11.4 ni
el contrato de cuotas: cada fecha entra con el cierre del período impositivo al que pertenece, el
conjunto afectado se deriva de los dos cierres, la evidencia tiene que ser exactamente ese conjunto
—sin duplicados, sin ausencias y sin períodos ajenos— y con los dos cierres iguales no hay prueba que
aportar. Cierra los hallazgos A-1 (los dos hechos en el mismo período, fuera del período calculado, ya
no devuelven `Absent`), A-2 y A-3 (la cuota de un ejercicio no afectado ya no puede mover la deducción
de período) sin tocar `W4-IS-10` ni `W4-IS-11`, que siguen bloqueados. La fila de `W4-IS-07` **sigue en
`pendiente`**: implementar, cruzar y revisar no es auditar, no hay golden AEAT ni fuzzing y el
lanzamiento sigue pendiente de la revisión personal del diff. Evidencia en
`docs/reports/W4-IS-07_materialidad_ordinal2_20261215.md`.

El adaptador `Lis_gross_tax` cierra el hueco de la cuota **íntegra** del art. 30.1 componiendo `LisTaxableBase`
(W4-IS-07) y `LisTaxRate` (W4-IS-06) con `Fiscal_math.ProgressiveScale`: no crea preceptos, no reimplementa
ningún tipo y no publica cuota líquida. Su fila de la tabla es de adaptador y queda `pendiente`: implementado y
cruzado no es auditado, no hay golden AEAT, no hay fuzzing y no hay auditor independiente. Las filas de
`W4-IS-06` y `W4-IS-07` no cambian por este adaptador (ADR 050).

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W4-IS-01 | `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` | `pendiente` |
| W4-IS-02 | `Lis_provisions` | `src/lis/2026/lis_provisions.catala_en.md` | `auditado` |
| W4-IS-03 | `Lis_non_deductible_expenses` | `src/lis/2026/lis_non_deductible_expenses.catala_en.md` | `pendiente` |
| W4-IS-04 | `Lis_related_party_transactions` | `src/lis/2026/lis_related_party_transactions.catala_en.md` | `pendiente` |
| W4-IS-05 | `Lis_loss_offset` | `src/lis/2026/lis_loss_offset.catala_en.md` | `pendiente` |
| W4-IS-06 | `Lis_tax_rate` | `src/lis/2026/lis_tax_rate.catala_en.md` | `auditado` |
| W4-IS-07 | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` | `pendiente` |
| W4-IS-08 | `Lis_instalment_payment` | `src/lis/2026/lis_instalment_payment.catala_en.md` | `pendiente` |
| W4-IS-09 | `Lis_accounting_policy_change` | `src/lis/2026/lis_accounting_policy_change.catala_en.md` | `pendiente` |
| W4-IS-10 | `Lis_deferred_price_open_interpretations` | `src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md` | `pendiente` |
| W4-IS-11 | `Lis_non_deductible_expense_reversal` | `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md` | `pendiente` |
| — (adaptador) | `Lis_gross_tax` | `src/lis/2026/lis_gross_tax.catala_en.md` | `pendiente` |
| — (adaptador, art. 30.2) | `Lis_net_tax` | `src/lis/2026/lis_net_tax.catala_en.md` | `pendiente` |

## Oleada 5B — Impuesto sobre Sucesiones y Donaciones, solo donaciones

Los once módulos están congelados en `docs/wave5_backlog/isd_donaciones.json` (spec del Planner, huella `97dba0f7963e978285513dcc421084ed964e98ad4b3a570e542169cd7a58e89b` de la recongelación del ADR 024, con la recongelación de `W5-ISD-02` del ADR 042) y las decisiones de modelado en `docs/ADR/012-dudas-planner-isd-donaciones.md`, `docs/ADR/024-dudas-oracle-isd-donaciones.md` y `docs/ADR/042-recongelado-isd-02-ga-01-y-base-no-sujeta.md`. Los once ficheros existen en `src/` y están cableados en los targets `isd_2026` y `ccaa_2026` de `clerk.toml`, junto con el adaptador de liquidación ordinaria `Galicia_isd_ordinary_liquidation`. La evidencia ejecutada de cada fila y el motivo de lo que sigue `pendiente` están en `docs/AUDIT_W5_ISD_2026-12-15.md` y, para la entrega ordinaria de ISD-02 y GA-01, en `docs/AUDIT_W5_ISD_PAZOS_2026-12-15.md`.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W5-ISD-01 | `Isd_transfer_and_taxable_event` | `src/isd/2026/isd_transfer_and_taxable_event.catala_en.md` | `auditado` |
| W5-ISD-02 | `Isd_donation_taxpayer` | `src/isd/2026/isd_donation_taxpayer.catala_en.md` | `pendiente` |
| W5-ISD-03 | `Isd_donation_taxable_base` | `src/isd/2026/isd_donation_taxable_base.catala_en.md` | `auditado` |
| W5-ISD-04 | `Isd_donation_reductions` | `src/isd/2026/isd_donation_reductions.catala_en.md` | `auditado` |
| W5-ISD-05 | `Isd_state_tariff_and_tax` | `src/isd/2026/isd_state_tariff_and_tax.catala_en.md` | `auditado` |
| W5-ISD-GA-01 | `Galicia_isd_donation_reduction_rules` | `src/ccaa/2026/galicia/galicia_isd_donation_reduction_rules.catala_en.md` | `auditado` |
| W5-ISD-GA-02 | `Galicia_isd_home_and_family_business_reductions` | `src/ccaa/2026/galicia/galicia_isd_home_and_family_business_reductions.catala_en.md` | `pendiente` |
| W5-ISD-GA-03 | `Galicia_isd_agrarian_and_forest_reductions` | `src/ccaa/2026/galicia/galicia_isd_agrarian_and_forest_reductions.catala_en.md` | `pendiente` |
| W5-ISD-GA-04 | `Galicia_isd_new_business_and_fire_reductions` | `src/ccaa/2026/galicia/galicia_isd_new_business_and_fire_reductions.catala_en.md` | `pendiente` |
| W5-ISD-GA-05 | `Galicia_isd_tariff` | `src/ccaa/2026/galicia/galicia_isd_tariff.catala_en.md` | `auditado` |
| W5-ISD-GA-06 | `Galicia_isd_multiplier_coefficient` | `src/ccaa/2026/galicia/galicia_isd_multiplier_coefficient.catala_en.md` | `auditado` |
| — (adaptador) | `Galicia_isd_ordinary_liquidation` | `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md` | `pendiente` |

## Oleada 4D — Ley de Sociedades de Capital, preceptos calculables (módulos cableados; cinco auditados)

Los ocho módulos están congelados en `docs/wave4_backlog/lsc.json` (spec del Planner, huella de la
`catala-metadata` `c3d15015e0187d1126390b43d39f13afc1d5ec145f73192b13f1bd2c42d9e3fb`, recongelada el
2026-12-15 por los ADR 048 y 049 sobre la del ADR 030) y las decisiones de modelado, con la tabla «artículo LSC → norma fiscal
con la que se encadena», en `docs/ADR/020-dudas-planner-lsc.md`. Solo entran los preceptos
calculables con efecto directo en la carga fiscal (ADR 013 §3). Los ocho ficheros existen en
`src/` y están registrados en el target `lsc_2026` de `clerk.toml`.

Cinco pasan a `auditado` con la auditoría del 2026-12-15 (`docs/AUDIT_W4-LSC_2026-12-15.md`): texto
literal verificado contra `sources/`, lógica derivada del precepto, y los 548 casos de
`src/lsc/tests/` en verde en los backends `ocaml`, `python` y `c`. Los otros tres siguen en
`pendiente` con el defecto localizado y documentado en el mismo informe (§3): W4-LSC-05 por dos citas
que no son el BOE y un `input` sin consecuencia, W4-LSC-06 por una doble detracción de la reserva
legal en el art. 218.3 y W4-LSC-08 porque el test del Oracle llama «mínimo legal» a los tres mil
euros. **Ninguno es `validado_aeat`.**

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W4-LSC-01 | `Lsc_minimum_capital` | `src/lsc/2026/lsc_minimum_capital.catala_en.md` | `auditado` |
| W4-LSC-02 | `Lsc_legal_reserve` | `src/lsc/2026/lsc_legal_reserve.catala_en.md` | `pendiente` |
| W4-LSC-03 | `Lsc_dividend_distribution` | `src/lsc/2026/lsc_dividend_distribution.catala_en.md` | `auditado` |
| W4-LSC-04 | `Lsc_interim_dividend` | `src/lsc/2026/lsc_interim_dividend.catala_en.md` | `auditado` |
| W4-LSC-05 | `Lsc_director_remuneration` | `src/lsc/2026/lsc_director_remuneration.catala_en.md` | `pendiente` |
| W4-LSC-06 | `Lsc_profit_sharing_remuneration` | `src/lsc/2026/lsc_profit_sharing_remuneration.catala_en.md` | `pendiente` |
| W4-LSC-07 | `Lsc_own_shares` | `src/lsc/2026/lsc_own_shares.catala_en.md` | `auditado` |
| W4-LSC-08 | `Lsc_losses_and_dissolution` | `src/lsc/2026/lsc_losses_and_dissolution.catala_en.md` | `pendiente` |

- **W4-LSC-05 no pasa a `auditado`** en la segunda pasada
  (`docs/ADR/049-remuneracion-lsc-05-por-conceptos-y-estado-de-validez.md`). El art. 249.4 se modela por
  conceptos y **sin acotar los datos inválidos**: un devengo negativo, unos conceptos no previstos mayores que
  lo devengado o una cuantía contractual negativa ya no se convierten en `$0,00`; se publican como
  `InputOutOfDomain` y las dos cuantías del art. 249.4 (`payable_executive_remuneration` y
  `non_contractual_remuneration`) quedan `Absent`, con una salida nueva `remuneration_status`. Los esperados de
  los casos válidos conservan su importe y los cuatro de magnitud inválida pasan a esperar `Absent`. **Falta la
  auditoría independiente del contrato recongelado.** El art. 218.3 de `W4-LSC-06` se corrige en su propia rama
  (`ADR 048`), no aquí. **Ninguno es `validado_aeat`.**
- **W4-LSC-06 no pasa a `auditado`** en la segunda pasada
  (`docs/ADR/048-base-del-art-218-3-beneficios-liquidos-del-ejercicio.md`). El art. 218.3 pasa a detraerse
  de los beneficios líquidos del ejercicio (`profit_for_the_year`) y no del máximo distribuible del art.
  273.2, que incluye reservas de libre disposición: con beneficio cero y reservas positivas la
  participación es `$0,00`. Ningún esperado anterior cambia de valor; los casos nuevos son el de beneficio
  cero con reservas de libre disposición y su gemelo del Oracle. `W4-LSC-05` se corrige en su propia rama
  y con su propio ADR. **Falta la auditoría independiente del contrato recongelado** y, en el art. 218.2,
  la decisión del Planner sobre si «beneficios repartibles» incluye también las reservas de libre
  disposición en la limitada. **Ninguno es `validado_aeat`.**

## Oleada 4C — IVA, núcleo

Los catorce módulos están congelados en `docs/wave4_backlog/iva_nucleo.json` (spec del Planner, huella `8cabd2cac57f62d9829ca015baa46a3560ca8ab92a6b197280d1c0d8bf6951be` de la recongelación del ADR 026) y las decisiones de modelado en `docs/ADR/014-dudas-planner-iva-nucleo.md`, `docs/ADR/022-dudas-oracle-iva-nucleo.md` y `docs/ADR/026-arbitraje-iva-nucleo.md`. Los catorce ficheros existen en `src/iva/2026/` y están cableados en el target `iva_2026` de `clerk.toml`; seis tienen código efectivo (W4-IVA-01, 02, 04, 06, 07 y 09) y ocho siguen esqueleto con la `catala-metadata` congelada. El estado de cada módulo es el de su fila: `auditado` aquí no acredita exactitud frente a la AEAT ni sustituye a la Wave Gate 3 (ver `docs/AUDIT_W4_IVA_IVR_2026-12-15.md`). W4-IVA-01 se cierra en su propia auditoría del 2026-12-15 (`docs/AUDIT_W4-IVA-01_2026-12-15.md`): base imponible del art. 78 en la prestación de servicios con devengo ordinario y deducción de la cuota solo en el caso ordinario, sin regímenes especiales, sin modificación de base (W4-IVA-03) y sin prorrata. Los 67 casos de sus dos ficheros pasan en `interpret`, `ocaml`, `python` y `c`.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W4-IVA-01 | `Iva_taxable_base` | `src/iva/2026/iva_taxable_base.catala_en.md` | `auditado` |
| W4-IVA-02 | `Iva_base_special_rules` | `src/iva/2026/iva_base_special_rules.catala_en.md` | `auditado` |
| W4-IVA-03 | `Iva_base_modification` | `src/iva/2026/iva_base_modification.catala_en.md` | `pendiente` |
| W4-IVA-04 | `Iva_tax_rate` | `src/iva/2026/iva_tax_rate.catala_en.md` | `auditado` |
| W4-IVA-05 | `Iva_deduction_right` | `src/iva/2026/iva_deduction_right.catala_en.md` | `pendiente` |
| W4-IVA-06 | `Iva_deduction_limits` | `src/iva/2026/iva_deduction_limits.catala_en.md` | `auditado` |
| W4-IVA-07 | `Iva_deduction_requirements` | `src/iva/2026/iva_deduction_requirements.catala_en.md` | `auditado` |
| W4-IVA-08 | `Iva_deduction_exercise` | `src/iva/2026/iva_deduction_exercise.catala_en.md` | `pendiente` |
| W4-IVA-09 | `Iva_prorrata_general` | `src/iva/2026/iva_prorrata_general.catala_en.md` | `pendiente` |
| W4-IVA-10 | `Iva_prorrata_special` | `src/iva/2026/iva_prorrata_special.catala_en.md` | `pendiente` |
| W4-IVA-11 | `Iva_investment_goods_regularisation` | `src/iva/2026/iva_investment_goods_regularisation.catala_en.md` | `pendiente` |
| W4-IVA-12 | `Iva_investment_goods_delivery` | `src/iva/2026/iva_investment_goods_delivery.catala_en.md` | `pendiente` |
| W4-IVA-13 | `Iva_refund` | `src/iva/2026/iva_refund.catala_en.md` | `pendiente` |
| W4-IVA-14 | `Iva_period_settlement` | `src/iva/2026/iva_period_settlement.catala_en.md` | `pendiente` |

## Oleada 4C — IVA, regímenes especiales

Los nueve módulos están congelados en `docs/wave4_backlog/iva_regimenes.json` (spec del Planner, huella
`71ebc9d612610ff1a95e96e5e44d2f3ef98b2b3456ed3770d933bf24c29fe48f`) y las decisiones de modelado en
`docs/ADR/015-dudas-planner-iva-regimenes.md`. Los nueve ficheros existen en `src/iva/2026/` y están
cableados en el target `iva_2026` de `clerk.toml`; seis tienen código efectivo (W4-IVR-01, 02, 04, 06, 07
y 08) y tres siguen esqueleto (W4-IVR-03, 05 y 09). El núcleo del IVA es otro fragmento
(`docs/wave4_backlog/iva_nucleo.json`, tickets `W4-IVA-*`) y no aparece en esta tabla.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W4-IVR-01 | `Iva_simplified_scope` | `src/iva/2026/iva_simplified_scope.catala_en.md` | `pendiente` |
| W4-IVR-02 | `Iva_simplified_settlement` | `src/iva/2026/iva_simplified_settlement.catala_en.md` | `pendiente` |
| W4-IVR-03 | `Iva_agriculture_scope` | `src/iva/2026/iva_agriculture_scope.catala_en.md` | `pendiente` |
| W4-IVR-04 | `Iva_agriculture_compensation` | `src/iva/2026/iva_agriculture_compensation.catala_en.md` | `pendiente` |
| W4-IVR-05 | `Iva_retail_trader` | `src/iva/2026/iva_retail_trader.catala_en.md` | `pendiente` |
| W4-IVR-06 | `Iva_retail_surcharge_subjection` | `src/iva/2026/iva_retail_surcharge_subjection.catala_en.md` | `pendiente` |
| W4-IVR-07 | `Iva_retail_surcharge_rate` | `src/iva/2026/iva_retail_surcharge_rate.catala_en.md` | `pendiente` |
| W4-IVR-08 | `Iva_cash_basis_scope` | `src/iva/2026/iva_cash_basis_scope.catala_en.md` | `auditado` |
| W4-IVR-09 | `Iva_cash_basis_accrual` | `src/iva/2026/iva_cash_basis_accrual.catala_en.md` | `pendiente` |

## Oleada 6A — LGT, deuda tributaria (módulos cableados; seis auditados)

Los siete módulos están congelados en `docs/wave6_backlog/lgt_deuda.json` (spec del Planner, huella `e9885a5c24b43a33d702e2fa6a1ec048b9b892c97bf1b9becb1424e62d9f8fb8`) y las decisiones de modelado en `docs/ADR/018-dudas-planner-lgt-deuda.md`. Los catorce módulos de la oleada 6 están cableados: hay fichero en `src/lgt/2026/`, target `lgt_2026` en `clerk.toml` con `tests = ["src/lgt/tests/"]` y sus dos ficheros de test por ticket. La evidencia de la revisión de esta tanda está en `docs/AUDIT_W6_LGT_SAN_2026-12-15.md` para el art. 26 y el art. 67 en `docs/AUDIT_W6_LGT_DEUDA_016_2026-12-15.md` y, para el art. 68, en `docs/AUDIT_W6_LGT07_EFECTOS_2026-12-15.md` junto con `docs/AUDIT_W6_LGT_REV6356628204_2026-12-15.md`; el del art. 68 documenta el contrato y su revisión, no el cierre de auditoría del ticket.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W6-LGT-01 | `Lgt_late_payment_interest` | `src/lgt/2026/lgt_late_payment_interest.catala_en.md` | `auditado` |
| W6-LGT-02 | `Lgt_late_filing_surcharge` | `src/lgt/2026/lgt_late_filing_surcharge.catala_en.md` | `auditado` |
| W6-LGT-03 | `Lgt_enforcement_surcharges` | `src/lgt/2026/lgt_enforcement_surcharges.catala_en.md` | `auditado` |
| W6-LGT-04 | `Lgt_voluntary_period_deadlines` | `src/lgt/2026/lgt_voluntary_period_deadlines.catala_en.md` | `auditado` |
| W6-LGT-05 | `Lgt_prescription_periods` | `src/lgt/2026/lgt_prescription_periods.catala_en.md` | `auditado` |
| W6-LGT-06 | `Lgt_prescription_computation` | `src/lgt/2026/lgt_prescription_computation.catala_en.md` | `auditado` |
| W6-LGT-07 | `Lgt_prescription_interruption` | `src/lgt/2026/lgt_prescription_interruption.catala_en.md` | `pendiente` |

- **W6-LGT-02 a W6-LGT-05 pasan a `auditado`** en `docs/AUDIT_W6_LGT_SAN_2026-12-15.md`: texto literal byte a byte
  contra `sources/lgt_58_2003/2026/` (`check_legal_text.py`), sin condiciones negativas artificiales, cierres de
  Coder, Oracle y Auditor presentes y posteriores al código, y suite `lgt_2026` en verde en interpret, OCaml,
  Python y C (741/741 en cada uno). **No es `validado_aeat`**: no hay ningún caso de `tests/golden_aeat/` que
  recorra un módulo de LGT, ni perfiles de fuzzing sobre él.
- **W6-LGT-01 y W6-LGT-06 pasan a `auditado`** en `docs/AUDIT_W6_LGT_DEUDA_016_2026-12-15.md`, con la evidencia
  que ya existía para los dos: el art. 26 se modela con sus cinco scopes y la salvedad del art. 27.2 auditada
  (`docs/AUDIT_W6_LGT_ART26_ORDINARIO_2026-12-15.md`), y la salida del art. 67 deja de rellenarse con la fecha del
  caso a) cuando la regla consume una fecha que no consta. **No es `validado_aeat`**: no hay caso del Manual
  Práctico AEAT ni de Renta WEB Open sobre la LGT, ni perfil de fuzzing sobre ella; el techo sigue siendo
  `auditado`. El recongelado acotado de los dos tickets está en
  `docs/ADR/043-recongelado-lgt-deuda-art68-art67-art26.md` (Partes 2, 3 y 4).
- **W6-LGT-07 sigue `pendiente`** aunque el módulo, sus dos ficheros de test y el recongelado acotado del
  ADR 054 entran en `main`: la interrupción se filtra por derecho, el reinicio espera al hito del art. 68.7, no
  se publica fecha sin el vencimiento acreditado y el alcance del efecto del art. 68.8 y 68.9 se deduce de una
  interrupción **acreditada** (`LgtInterruptionExtension`: `Extends`, `DoesNotExtend` o
  `IndeterminateNotAccredited`). **No se declara `auditado`** porque el cierre de
  `docs/ticket_reports/W6-LGT-07__auditor.json` está firmado sobre la instantánea anterior del módulo
  (`9501b7ba…`) y sobre la huella de `catala_metadata` del ADR 044 (`83189add…`), y la decisión que añade
  sobre el ADR 054 se apoya en esas mismas ejecuciones, no en una prueba de rol posterior al recongelado
  (huella vigente `39472eae3c7a250bbd042960afbaa2e0379469629dfb43fba4277ca44cecd861`). Falta un auditor
  independiente acreditado sobre `docs/ADR/054-recongelado-lgt07-alcance-del-efecto.md` y sobre esta rama.
  **No se certifica la prescripción completa**: el módulo publica el reinicio y el alcance del efecto, no la
  composición del período final, y no hay caso del Manual Práctico AEAT ni de Renta WEB Open sobre la LGT.

## Oleada 6A — LGT, sanciones y calificación (módulos cableados; dos auditados)

Los siete módulos están congelados en `docs/wave6_backlog/lgt_sanciones.json` (spec del Planner,
huella `fd7982fb48664a171794606f1fcb07391f3895b321ee124fb32615790733f8e8`) y las decisiones de modelado en
`docs/ADR/019-dudas-planner-lgt-sanciones.md`. Los siete están cableados en `src/lgt/2026/` y en el target
`lgt_2026` de `clerk.toml`. La evidencia de la revisión de esta tanda está en
`docs/AUDIT_W6_LGT_SAN_2026-12-15.md`.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W6-SAN-01 | `Lgt_qualification_abuse_and_simulation` | `src/lgt/2026/lgt_qualification_abuse_and_simulation.catala_en.md` | `auditado` |
| W6-SAN-02 | `Lgt_penalty_common_rules` | `src/lgt/2026/lgt_penalty_common_rules.catala_en.md` | `auditado` |
| W6-SAN-03 | `Lgt_penalty_failure_to_pay` | `src/lgt/2026/lgt_penalty_failure_to_pay.catala_en.md` | `pendiente` |
| W6-SAN-04 | `Lgt_penalty_assessment_and_refunds` | `src/lgt/2026/lgt_penalty_assessment_and_refunds.catala_en.md` | `pendiente` |
| W6-SAN-05 | `Lgt_penalty_improper_requests_and_offsets` | `src/lgt/2026/lgt_penalty_improper_requests_and_offsets.catala_en.md` | `pendiente` |
| W6-SAN-06 | `Lgt_penalty_norm_conflict` | `src/lgt/2026/lgt_penalty_norm_conflict.catala_en.md` | `pendiente` |
| W6-SAN-07 | `Lgt_penalty_gradation_and_reductions` | `src/lgt/2026/lgt_penalty_gradation_and_reductions.catala_en.md` | `pendiente` |

- **W6-SAN-01 y W6-SAN-02 pasan a `auditado`** en `docs/AUDIT_W6_LGT_SAN_2026-12-15.md`, con el mismo criterio que
  los cuatro de deuda: literalidad byte a byte, sin hacks anti-conflicto, los tres cierres presentes y posteriores
  al código, y la suite `lgt_2026` en verde en interpret, OCaml, Python y C. **Tampoco aquí hay AEAT**: los dos
  módulos publican clasificación y reglas comunes, no cuotas contrastadas con Renta WEB.
- **W6-SAN-02 deja una duda de severidad `media`** abierta y documentada en su cierre: la enumeración
  `LgtInfringementClass` se declara pero ningún scope la publica, así que `unitary_classification` es una salida
  constante y la clase concreta de cada infracción la fijan los arts. 191 a 206 (`W6-SAN-03` a `W6-SAN-07`). No
  exige ADR ni invierte el veredicto, pero el Integrador que necesite publicar la clase tiene que recongelar la
  spec.
- **W6-SAN-03, W6-SAN-05, W6-SAN-06 y W6-SAN-07** tienen sus cuatro cierres, pero esta revisión no los audita: se
  quedan `pendiente` para una tanda posterior. `W6-SAN-03` arrastra además la única condición negativa avisada por
  `check_legal_text.py` en `src/lgt/` (`lgt_penalty_failure_to_pay.catala_en.md:320`), que hay que confirmar literal
  contra el art. 191 antes de auditarlo.
- **W6-SAN-04** tiene Coder y Oracle y módulo con código, pero le falta el cierre de auditoría, igual que
  `W6-LGT-06`.

## Oleada 4A — Pagos fraccionados y retenciones

Los seis módulos están congelados en `docs/wave4_backlog/pagos_a_cuenta.json` (spec del Planner, huella `55a400ecde8142644b2edacbc8ff53938c147c6d022a89913886b8ff1474b409`) y las decisiones de modelado en `docs/ADR/017-dudas-planner-pagos-a-cuenta.md`. Los seis tienen módulo con código registrado en el target `lirpf_2026` de `clerk.toml` (W4-PF-01 a PF-06). `W4-PF-03` se recupera en `docs/AUDIT_W4_SS_PF_2026-12-15.md` §10: sus ramas de Coder y Oracle están en `main` y el ticket cierra con la reparación del tipo de `withholding_rate` (0,06 y 0,028, no 0,076, que es 0,19 × 0,40 de otras clases de renta) y un cierre de auditor nuevo. La retención del trabajo, los tipos fijos del art. 101 LIRPF y el pago fraccionado del Modelo 130 siguen en `src/lirpf/2026/withholdings.catala_en.md` (W1-18) y no se repiten aquí.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W4-PF-01 | `Pf_objective_estimation_installment` | `src/lirpf/2026/pf_objective_estimation_installment.catala_en.md` | `pendiente` |
| W4-PF-02 | `Pf_urban_lease_withholding` | `src/lirpf/2026/pf_urban_lease_withholding.catala_en.md` | `auditado` |
| W4-PF-03 | `Pf_professional_activity_withholding` | `src/lirpf/2026/pf_professional_activity_withholding.catala_en.md` | `auditado` |
| W4-PF-04 | `Pf_farming_forestry_and_objective_withholding` | `src/lirpf/2026/pf_farming_forestry_and_objective_withholding.catala_en.md` | `pendiente` |
| W4-PF-05 | `Pf_other_income_withholding` | `src/lirpf/2026/pf_other_income_withholding.catala_en.md` | `pendiente` |
| W4-PF-06 | `Pf_payments_in_kind_on_account` | `src/lirpf/2026/pf_payments_in_kind_on_account.catala_en.md` | `auditado` |

## Oleada 4A — Cotizaciones a la Seguridad Social

Los siete módulos están congelados en `docs/wave4_backlog/cotizaciones.json` (spec del Planner, huella `3fab14cf435053b04d3f662c6036fb249c00ac0f12937508f502c1df663a80ac`, recongelada el 2026-12-15 por el ADR 052) y las decisiones de modelado en `docs/ADR/016-dudas-planner-cotizaciones.md`. Cuatro tienen módulo con código registrado en el target `lgss_2026` de `clerk.toml` (W4-SS-01, SS-02, SS-03 y SS-07); `W4-SS-04`, `W4-SS-05` y `W4-SS-06` siguen con el esqueleto de `scripts/wire_wave2.py` (solo `catala-metadata`, sin código), así que sus filas no acreditan implementación. Las tablas de tramos, las bases y los tipos de cotización de 2026 no están en `sources/` y entran como parámetros del llamador (ADR 016 §1).

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W4-SS-01 | `Ss_general_regime_contribution_base` | `src/lgss/2026/ss_general_regime_contribution_base.catala_en.md` | `auditado` |
| W4-SS-02 | `Ss_contribution_quota` | `src/lgss/2026/ss_contribution_quota.catala_en.md` | `auditado` |
| W4-SS-03 | `Ss_reta_computable_income` | `src/lgss/2026/ss_reta_computable_income.catala_en.md` | `pendiente` |
| W4-SS-04 | `Ss_reta_contribution` | `src/lgss/2026/ss_reta_contribution.catala_en.md` | `pendiente` |
| W4-SS-05 | `Ss_reta_annual_regularisation` | `src/lgss/2026/ss_reta_annual_regularisation.catala_en.md` | `pendiente` |
| W4-SS-06 | `Ss_reta_reduced_quota` | `src/lgss/2026/ss_reta_reduced_quota.catala_en.md` | `pendiente` |
| W4-SS-07 | `Ss_autonomo_societario` | `src/lgss/2026/ss_autonomo_societario.catala_en.md` | `pendiente` |

- **W4-SS-01 pasa a `auditado`** con su cierre único de auditoría
  (`docs/ticket_reports/W4-SS-01__auditor.json`), extraído como PR propio de la segunda pasada de la
  tanda SS/PF: la base es `origin/main` `a8471d18`, las dos ramas de arreglo
  (`t3/fix-ss01-sixth-boundaries` `1e435274` y `t3/fix-ss01-oracle-quote` `0e389da3`) ya están en
  `main` y el único contenido que faltaba —la cita del art. 19.2 del comentario del test del Coder— lo
  devuelve esta rama a la forma del BOE, «incrementadas en un sexto, salvo disposición expresa en
  contrario» (`sources/lgss_8_2015/2026/BOE-A-2015-11724.md:375`). Sin cambios de aritmética: los
  cuatro `clerk test` dan 100/100 y el recálculo independiente de las 179 aserciones desde el texto no
  encuentra ninguna divergencia. **No es `validado_aeat`**: el Modelo 111 se aprueba por Orden y no hay
  casilla del Manual Práctico en `tests/golden_aeat/`.
- **W4-SS-07 sigue `pendiente`** aunque su contrato se recongela en
  `docs/ADR/046-base-elegida-negativa-w4-ss-07.md`. Una base de cotización elegida negativa deja de
  convertirse en cuantía: `definitive_base_status` la publica como `ChosenBaseOutOfDomain` y
  `definitive_base` queda `Absent`, con cota del grupo 7 y sin ella, porque elevar a la cota una base
  negativa fabricaba una cotización válida sobre un dato inválido. El consumidor recibe el resultado como
  `optional` y debe desenvolverlo y rechazarlo en vez de tratarlo como cuantía. El cierre de auditor
  anterior y los esperados ciegos de las entradas válidas se conservan como evidencia. La fila espera la
  auditoría independiente del contrato nuevo y el cruce de sus expectativas ciegas; **no es**
  `validado_aeat`.
- **W4-SS-07 publica los datos fuera de dominio en lugar de acotarlos**
  (`docs/ADR/052-datos-fuera-de-dominio-w4-ss-07.md`, sucesor del ADR 046 y de la PR #60, que se conserva
  aprobada y separada). `SsDefinitiveBaseStatus` distingue ya cada caso: `BaseDeterminedWithGroup7Minimum`,
  `Group7MinimumNotApplicableInsufficientDays` (0 a 89 días: no hay cota que publicar), `ChosenBaseOutOfDomain`,
  `DaysOutOfDomain` y `Group7MinimumOutOfDomain`. `minimum_contribution_base` pasa a `optional of money` y deja
  de valer `$0,00` cuando no hay cota; con cualquiera de los tres datos inválidos las dos cuantías quedan
  `Absent`. El módulo **no** certifica que la base elegida pertenezca al tramo de cotización: el contrato no
  recibe el máximo del tramo ni un hecho de pertenencia, así que la acreditación es del llamador y el
  consumidor (`W4-SS-04`, todavía sin código) tiene que desenvolver el `optional`, rechazar los estados de
  invalidez y exigir esa acreditación. **No es `auditado` ni `validado_aeat`.**

## Oleada 5B — ISD donaciones, capa de Madrid (spec congelada, sin módulo)

Los cinco módulos están congelados en `docs/wave5_backlog/isd_donaciones_madrid.json` (spec del Planner, huella `0751b3fdd1d6c9f6ca477403e15c2350700c6d4cee55325a4cc5d04b41ec562f`) y las decisiones de modelado en `docs/ADR/021-dudas-planner-isd-madrid.md`. Se encadenan con los mismos `scope` estatales que la capa de Galicia (`isd_donaciones.json`). Todavía no hay fichero en `src/` ni entrada en `clerk.toml`: los crea el Integrador al cablear la tanda.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W5-ISD-MD-01 | `Isd_madrid_relationship_assimilation` | `src/ccaa/2026/madrid/isd_madrid_relationship_assimilation.catala_en.md` | `pendiente` |
| W5-ISD-MD-02 | `Isd_madrid_cash_donation_reduction` | `src/ccaa/2026/madrid/isd_madrid_cash_donation_reduction.catala_en.md` | `pendiente` |
| W5-ISD-MD-03 | `Isd_madrid_inter_vivos_business_reductions` | `src/ccaa/2026/madrid/isd_madrid_inter_vivos_business_reductions.catala_en.md` | `pendiente` |
| W5-ISD-MD-04 | `Isd_madrid_tariff_and_coefficient` | `src/ccaa/2026/madrid/isd_madrid_tariff_and_coefficient.catala_en.md` | `pendiente` |
| W5-ISD-MD-05 | `Isd_madrid_donation_bonification_and_liability` | `src/ccaa/2026/madrid/isd_madrid_donation_bonification_and_liability.catala_en.md` | `pendiente` |

## Oleada 5 — ip_itsgf (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W5-IP-01 | `Ip_taxable_event` | `src/ip/2026/ip_taxable_event.catala_en.md` | `pendiente` |
| W5-IP-02 | `Ip_taxpayer` | `src/ip/2026/ip_taxpayer.catala_en.md` | `pendiente` |
| W5-IP-03 | `Ip_exempt_assets` | `src/ip/2026/ip_exempt_assets.catala_en.md` | `pendiente` |
| W5-IP-04 | `Ip_business_and_shareholding_exemption` | `src/ip/2026/ip_business_and_shareholding_exemption.catala_en.md` | `pendiente` |
| W5-IP-05 | `Ip_primary_residence_exemption` | `src/ip/2026/ip_primary_residence_exemption.catala_en.md` | `pendiente` |
| W5-IP-06 | `Ip_asset_attribution` | `src/ip/2026/ip_asset_attribution.catala_en.md` | `pendiente` |
| W5-IP-07 | `Ip_taxable_base` | `src/ip/2026/ip_taxable_base.catala_en.md` | `pendiente` |
| W5-IP-08 | `Ip_real_estate_and_business_valuation` | `src/ip/2026/ip_real_estate_and_business_valuation.catala_en.md` | `pendiente` |
| W5-IP-09 | `Ip_deposits_and_fixed_income` | `src/ip/2026/ip_deposits_and_fixed_income.catala_en.md` | `pendiente` |
| W5-IP-10 | `Ip_shares_valuation` | `src/ip/2026/ip_shares_valuation.catala_en.md` | `pendiente` |
| W5-IP-11 | `Ip_insurance_and_market_assets` | `src/ip/2026/ip_insurance_and_market_assets.catala_en.md` | `pendiente` |
| W5-IP-12 | `Ip_art_and_residual_assets` | `src/ip/2026/ip_art_and_residual_assets.catala_en.md` | `pendiente` |
| W5-IP-13 | `Ip_rights_and_options` | `src/ip/2026/ip_rights_and_options.catala_en.md` | `pendiente` |
| W5-IP-14 | `Ip_concessions_and_intangible_rights` | `src/ip/2026/ip_concessions_and_intangible_rights.catala_en.md` | `pendiente` |
| W5-IP-15 | `Ip_assessment_regime` | `src/ip/2026/ip_assessment_regime.catala_en.md` | `pendiente` |
| W5-IP-16 | `Ip_liquidable_base` | `src/ip/2026/ip_liquidable_base.catala_en.md` | `pendiente` |
| W5-IP-17 | `Ip_gross_tax` | `src/ip/2026/ip_gross_tax.catala_en.md` | `pendiente` |
| W5-IP-18 | `Ip_foreign_tax_and_ceuta_bonus` | `src/ip/2026/ip_foreign_tax_and_ceuta_bonus.catala_en.md` | `pendiente` |
| W5-IP-19 | `Ip_irpf_joint_limit` | `src/ip/2026/ip_irpf_joint_limit.catala_en.md` | `pendiente` |
| W5-IP-20 | `Ip_filing_obligation` | `src/ip/2026/ip_filing_obligation.catala_en.md` | `pendiente` |
| W5-IP-21 | `Itsgf_taxable_event` | `src/ip/2026/itsgf_taxable_event.catala_en.md` | `pendiente` |
| W5-IP-22 | `Itsgf_taxable_base` | `src/ip/2026/itsgf_taxable_base.catala_en.md` | `pendiente` |
| W5-IP-23 | `Itsgf_gross_tax` | `src/ip/2026/itsgf_gross_tax.catala_en.md` | `pendiente` |
| W5-IP-24 | `Itsgf_joint_limit` | `src/ip/2026/itsgf_joint_limit.catala_en.md` | `pendiente` |
| W5-IP-25 | `Itsgf_tax_due` | `src/ip/2026/itsgf_tax_due.catala_en.md` | `pendiente` |

## Motor de optimización (Oleada 7) — cobertura exigida en producción

El motor de `engine/` (`levers.py`, `solver.py`, `cert_verifier.py`, `marginal.py`) **no publica ninguna
cifra sin certificado**: el solver busca y `cert_verifier` reevalúa por su cuenta. Desde esta tanda la
cobertura deja de ser opcional en la vía de producción:

- **`engine/solver.solve_in_production`** es la entrada de producción. Lee esta tabla
  (`verification_context_from_repo`) y no admite el «sin cobertura»: `coverage=None` significa «la matriz
  real», no «no la cruces».
- **Matriz ausente o vacía** → `NoRecommendation` con `cobertura_obligatoria_en_produccion`. Sin estados
  de cobertura no hay recomendación que certificar: un despliegue sin esta tabla falla cerrado.
- **Simulación incompleta** → `NoRecommendation` con `simulacion_incompleta` y el inventario
  módulo → estado real (`Minimo_personal`: `auditado`, `Employment_net`: `auditado`, …). No se publica
  ninguna cifra y no se recorre el espacio de búsqueda: se evalúa el baseline para el trust budget y se
  para. Recomendar sobre módulos sin Wave Gate sería vender una simulación como validación.
- Con todos los módulos Catala citados en `validado_aeat` y sus `golden_cases` acreditados contra
  `tests/golden_aeat/`, el certificado pasa por `verify_certificate` y se devuelve
  `VerifiedRecommendation` con el desglose reevaluado. No hay un tercer camino.

### Estado hoy (2026-12-19)

Ninguna fila de esta tabla está en `validado_aeat` (303 `auditado`, 100 `pendiente`, 1 `en_curso`): en
producción **toda** recomendación del motor es hoy `simulacion_incompleta`. Es la lectura correcta de
AGENTS.md («integrar no es validar») y no rebaja ni sube ninguna fila: la matriz solo se lee.

### Migración

- Quien ya llama a `engine/solver.solve` (tests, informes, pilotos) sigue igual: su defecto
  `coverage=None` es el contrato de **laboratorio** y no cruza la matriz. No se cambia para no romper a los
  llamadores existentes ni para decidir por código lo que es una puerta de producto.
- La producción cambia `solve(...)` por `solve_in_production(...)` y deja de pasar `coverage=` explícito:
  la matriz y el registro de contraste los lee el propio módulo. Quien inyecte una matriz de prueba
  (tests) sigue pudiendo pasarla.
- El día que la Wave Gate suba una fila a `validado_aeat`, la vía de producción empieza a certificar sin
  tocar código; mientras no haya ninguna, el código no puede inventar esa validación.

### Límites que esta cobertura no tapa

1. **El certificado no atestigua la optimalidad global**: acredita al céntimo las cifras del ganador y que
   la carga baja, no que no exista otra combinación mejor fuera de los puntos evaluados. La búsqueda es
   exacta entre las rupturas que recibe, así que el llamador debe inyectar cada umbral legal en
   `SolverConfig.extra_breakpoints`; con una discontinuidad no declarada la diferencia es de céntimos, no
   de euros.
2. **La matriz se indexa por ruta y por nombre de módulo** (`trust_budget.parse_coverage_states`). Una fila
   cuya celda de módulo sea la ruta —las tablas de la LIRPF— no aporta nombre, así que `Minimo_personal`
   aparece como «ausente» aunque su fila esté `auditado`. Las dos formas fallan cerradas y el mensaje de
   producción dice el estado que se leyó, sin inventar uno.
3. **El detector marginal no es evidencia fiscal**: clasifica a escala de rejilla (`step_cents`,
   `min_jump_cents`), publica el umbral al céntimo solo cuando hay discontinuidad y necesita `step_cents`
   menor para separar dos saltos del mismo tramo. `marginal.py` no cita módulos Catala ni cambia
   `validado_aeat`.
4. **Backend C**: `bridge_evaluator` está probado con un doble del contrato del puente; en un checkout sin
   `_target/c` la evaluación real no se ejercita, y ese hueco no lo cierra la cobertura normativa.

## Piloto fiscal de 2026

| Ticket | Módulo | Ruta | Estado |
|---|---|---|---|
| — | `Galicia_ip_minimum` | `src/pilot/2026/galicia_ip_minimum.catala_en.md` | `pendiente` |
| — | `Lirpf_estimated_income_criterion` | `src/pilot/2026/lirpf_estimated_income_criterion.catala_en.md` | `pendiente` |
| — | `Madrid_ip_minimum` | `src/pilot/2026/madrid_ip_minimum.catala_en.md` | `pendiente` |
| — | `Madrid_notarial_residual_rate` | `src/pilot/2026/madrid_notarial_residual_rate.catala_en.md` | `pendiente` |
| — | `Madrid_notarial_vat_waiver` | `src/pilot/2026/madrid_notarial_vat_waiver.catala_en.md` | `pendiente` |
| — | `Madrid_charge_adjustment` | `src/pilot/2026/madrid_charge_adjustment.catala_en.md` | `pendiente` |
| — | `Madrid_transfer_charge` | `src/pilot/2026/madrid_transfer_charge.catala_en.md` | `pendiente` |
| — | `Andalucia_disability_minimum` | `src/pilot/2026/andalucia_disability_minimum.catala_en.md` | `pendiente` |
| — | `Andalucia_inheritance_relief` | `src/pilot/2026/andalucia_inheritance_relief.catala_en.md` | `pendiente` |
| — | `Andalucia_property_transfer` | `src/pilot/2026/andalucia_property_transfer.catala_en.md` | `pendiente` |
| — | `Andalucia_transport_rate` | `src/pilot/2026/andalucia_transport_rate.catala_en.md` | `pendiente` |
| — | `Aragon_general_notarial_charge` | `src/pilot/2026/aragon_general_notarial_charge.catala_en.md` | `pendiente` |
| — | `Aragon_waiver_charge` | `src/pilot/2026/aragon_waiver_charge.catala_en.md` | `pendiente` |
| — | `Aragon_guarantee_charge` | `src/pilot/2026/aragon_guarantee_charge.catala_en.md` | `pendiente` |
| — | `Aragon_minor_child_reduction` | `src/pilot/2026/aragon_minor_child_reduction.catala_en.md` | `pendiente` |
| — | `Aragon_sibling_reduction` | `src/pilot/2026/aragon_sibling_reduction.catala_en.md` | `pendiente` |
| — | `Aragon_personal_minimum` | `src/pilot/2026/aragon_personal_minimum.catala_en.md` | `pendiente` |
| — | `Asturias_kinship_reduction` | `src/pilot/2026/asturias_kinship_reduction.catala_en.md` | `pendiente` |
| — | `Asturias_transfer_charge` | `src/pilot/2026/asturias_transfer_charge.catala_en.md` | `pendiente` |
| — | `Asturias_priority_farm_rate` | `src/pilot/2026/asturias_priority_farm_rate.catala_en.md` | `pendiente` |
| — | `Asturias_waiver_rate` | `src/pilot/2026/asturias_waiver_rate.catala_en.md` | `pendiente` |
| — | `Rioja_wealth_minimum` | `src/pilot/2026/rioja_wealth_minimum.catala_en.md` | `pendiente` |
| — | `Rioja_guarantee_rate` | `src/pilot/2026/rioja_guarantee_rate.catala_en.md` | `pendiente` |
| — | `Corporate_advance_settlement` | `src/pilot/2026/corporate_advance_settlement.catala_en.md` | `pendiente` |
| — | `Corporate_group_rate` | `src/pilot/2026/corporate_group_rate.catala_en.md` | `pendiente` |
| — | `General_liquidable_base` | `src/pilot/2026/general_liquidable_base.catala_en.md` | `pendiente` |
| — | `Withholding_certificate_penalty` | `src/pilot/2026/withholding_certificate_penalty.catala_en.md` | `pendiente` |
| — | `Madrid_notarial_charge` | `src/pilot/2026/madrid_notarial_charge.catala_en.md` | `pendiente` |
| — | `Madrid_property_general_rate` | `src/pilot/2026/madrid_property_general_rate.catala_en.md` | `pendiente` |
| — | `Madrid_property_general_charge` | `src/pilot/2026/madrid_property_general_charge.catala_en.md` | `pendiente` |
| — | `Madrid_notarial_general_charge` | `src/pilot/2026/madrid_notarial_general_charge.catala_en.md` | `pendiente` |
| — | `Lirpf_estimated_income_valuation` | `src/pilot/2026/lirpf_estimated_income_valuation.catala_en.md` | `pendiente` |

## Lote F300 de 2026

| Ticket | Módulo | Archivo | Estado |
| --- | --- | --- | --- |
| F300-001 | `Batch_areductionandaluciaart27` | `src/f300/2026/batch_areductionandaluciaart27.catala_en.md` | `pendiente` |
| F300-002 | `Batch_areductionandaluciaart30` | `src/f300/2026/batch_areductionandaluciaart30.catala_en.md` | `pendiente` |
| F300-003 | `Batch_areductionandaluciaart31` | `src/f300/2026/batch_areductionandaluciaart31.catala_en.md` | `pendiente` |
| F300-004 | `Batch_areductionandaluciaart32` | `src/f300/2026/batch_areductionandaluciaart32.catala_en.md` | `pendiente` |
| F300-005 | `Batch_areductionandaluciaart33` | `src/f300/2026/batch_areductionandaluciaart33.catala_en.md` | `pendiente` |
| F300-006 | `Batch_areductionandaluciaart34` | `src/f300/2026/batch_areductionandaluciaart34.catala_en.md` | `pendiente` |
| F300-007 | `Batch_areductionandaluciaart35` | `src/f300/2026/batch_areductionandaluciaart35.catala_en.md` | `pendiente` |
| F300-008 | `Batch_areductionandaluciaart36` | `src/f300/2026/batch_areductionandaluciaart36.catala_en.md` | `pendiente` |
| F300-009 | `Batch_areductionaragonart1312` | `src/f300/2026/batch_areductionaragonart1312.catala_en.md` | `pendiente` |
| F300-010 | `Batch_areductionaragonart1313` | `src/f300/2026/batch_areductionaragonart1313.catala_en.md` | `pendiente` |
| F300-011 | `Batch_areductionaragonart1314` | `src/f300/2026/batch_areductionaragonart1314.catala_en.md` | `pendiente` |
| F300-012 | `Batch_areductionaragonart1315` | `src/f300/2026/batch_areductionaragonart1315.catala_en.md` | `pendiente` |
| F300-013 | `Batch_areductionaragonart1316` | `src/f300/2026/batch_areductionaragonart1316.catala_en.md` | `pendiente` |
| F300-014 | `Batch_areductionaragonart1317` | `src/f300/2026/batch_areductionaragonart1317.catala_en.md` | `pendiente` |
| F300-015 | `Batch_areductionaragonart1318` | `src/f300/2026/batch_areductionaragonart1318.catala_en.md` | `pendiente` |
| F300-016 | `Batch_areductionaragonart1321` | `src/f300/2026/batch_areductionaragonart1321.catala_en.md` | `pendiente` |
| F300-017 | `Batch_areductionaragonart1322` | `src/f300/2026/batch_areductionaragonart1322.catala_en.md` | `pendiente` |
| F300-018 | `Batch_areductionaragonart1323` | `src/f300/2026/batch_areductionaragonart1323.catala_en.md` | `pendiente` |
| F300-019 | `Batch_areductionaragonart1324` | `src/f300/2026/batch_areductionaragonart1324.catala_en.md` | `pendiente` |
| F300-020 | `Batch_areductionaragonart1325` | `src/f300/2026/batch_areductionaragonart1325.catala_en.md` | `pendiente` |
| F300-021 | `Batch_areductionaragonart1328` | `src/f300/2026/batch_areductionaragonart1328.catala_en.md` | `pendiente` |
| F300-022 | `Batch_areductionasturiasart18` | `src/f300/2026/batch_areductionasturiasart18.catala_en.md` | `pendiente` |
| F300-023 | `Batch_areductionasturiasart18bis` | `src/f300/2026/batch_areductionasturiasart18bis.catala_en.md` | `pendiente` |
| F300-024 | `Batch_areductionasturiasart18ter` | `src/f300/2026/batch_areductionasturiasart18ter.catala_en.md` | `pendiente` |
| F300-025 | `Batch_areductionasturiasart18quater` | `src/f300/2026/batch_areductionasturiasart18quater.catala_en.md` | `pendiente` |
| F300-026 | `Batch_areductionasturiasart19` | `src/f300/2026/batch_areductionasturiasart19.catala_en.md` | `pendiente` |
| F300-027 | `Batch_areductionasturiasart19bis` | `src/f300/2026/batch_areductionasturiasart19bis.catala_en.md` | `pendiente` |
| F300-028 | `Batch_areductionasturiasart19ter` | `src/f300/2026/batch_areductionasturiasart19ter.catala_en.md` | `pendiente` |
| F300-029 | `Batch_areductionasturiasart19quater` | `src/f300/2026/batch_areductionasturiasart19quater.catala_en.md` | `pendiente` |
| F300-030 | `Batch_areductionasturiasart20` | `src/f300/2026/batch_areductionasturiasart20.catala_en.md` | `pendiente` |
| F300-031 | `Batch_acreditandaluciaart40` | `src/f300/2026/batch_acreditandaluciaart40.catala_en.md` | `pendiente` |
| F300-032 | `Batch_acreditandaluciaart48` | `src/f300/2026/batch_acreditandaluciaart48.catala_en.md` | `pendiente` |
| F300-033 | `Batch_acreditaragonart1214` | `src/f300/2026/batch_acreditaragonart1214.catala_en.md` | `pendiente` |
| F300-034 | `Batch_acreditaragonart1215` | `src/f300/2026/batch_acreditaragonart1215.catala_en.md` | `pendiente` |
| F300-035 | `Batch_acreditaragonart1217` | `src/f300/2026/batch_acreditaragonart1217.catala_en.md` | `pendiente` |
| F300-036 | `Batch_acreditaragonart12110` | `src/f300/2026/batch_acreditaragonart12110.catala_en.md` | `pendiente` |
| F300-037 | `Batch_acreditaragonart1223` | `src/f300/2026/batch_acreditaragonart1223.catala_en.md` | `pendiente` |
| F300-038 | `Batch_acreditaragonart1227` | `src/f300/2026/batch_acreditaragonart1227.catala_en.md` | `pendiente` |
| F300-039 | `Batch_acreditaragonart12210` | `src/f300/2026/batch_acreditaragonart12210.catala_en.md` | `pendiente` |
| F300-040 | `Batch_acreditaragonart13110` | `src/f300/2026/batch_acreditaragonart13110.catala_en.md` | `pendiente` |
| F300-041 | `Batch_acreditaragonart1326` | `src/f300/2026/batch_acreditaragonart1326.catala_en.md` | `pendiente` |
| F300-042 | `Batch_acreditaragonart1501` | `src/f300/2026/batch_acreditaragonart1501.catala_en.md` | `pendiente` |
| F300-043 | `Batch_achargeandaluciaart43` | `src/f300/2026/batch_achargeandaluciaart43.catala_en.md` | `pendiente` |
| F300-044 | `Batch_achargeandaluciaart44` | `src/f300/2026/batch_achargeandaluciaart44.catala_en.md` | `pendiente` |
| F300-045 | `Batch_achargeandaluciaart45` | `src/f300/2026/batch_achargeandaluciaart45.catala_en.md` | `pendiente` |
| F300-046 | `Batch_achargeandaluciaart46` | `src/f300/2026/batch_achargeandaluciaart46.catala_en.md` | `pendiente` |
| F300-047 | `Batch_achargeandaluciaart49` | `src/f300/2026/batch_achargeandaluciaart49.catala_en.md` | `pendiente` |
| F300-048 | `Batch_achargeandaluciaart50` | `src/f300/2026/batch_achargeandaluciaart50.catala_en.md` | `pendiente` |
| F300-049 | `Batch_achargeandaluciaart51` | `src/f300/2026/batch_achargeandaluciaart51.catala_en.md` | `pendiente` |
| F300-050 | `Batch_achargearagonart1213` | `src/f300/2026/batch_achargearagonart1213.catala_en.md` | `pendiente` |
| F300-051 | `Batch_bclientincomeshare` | `src/f300/2026/batch_bclientincomeshare.catala_en.md` | `pendiente` |
| F300-052 | `Batch_bextraactivitylimit` | `src/f300/2026/batch_bextraactivitylimit.catala_en.md` | `pendiente` |
| F300-053 | `Batch_bcarerelativedisability` | `src/f300/2026/batch_bcarerelativedisability.catala_en.md` | `pendiente` |
| F300-054 | `Batch_bcapitalizedunemploymentadvice` | `src/f300/2026/batch_bcapitalizedunemploymentadvice.catala_en.md` | `pendiente` |
| F300-055 | `Batch_bcollaboratingrelativediscount` | `src/f300/2026/batch_bcollaboratingrelativediscount.catala_en.md` | `pendiente` |
| F300-056 | `Batch_bcitycontributiondiscount` | `src/f300/2026/batch_bcitycontributiondiscount.catala_en.md` | `pendiente` |
| F300-057 | `Batch_bfarmrelativediscount` | `src/f300/2026/batch_bfarmrelativediscount.catala_en.md` | `pendiente` |
| F300-058 | `Batch_breturntoworkdiscount` | `src/f300/2026/batch_breturntoworkdiscount.catala_en.md` | `pendiente` |
| F300-059 | `Batch_bchildcarediscount` | `src/f300/2026/batch_bchildcarediscount.catala_en.md` | `pendiente` |
| F300-060 | `Batch_bcapitalizedcessationadvice` | `src/f300/2026/batch_bcapitalizedcessationadvice.catala_en.md` | `pendiente` |
| F300-061 | `Batch_badultchilddisability` | `src/f300/2026/batch_badultchilddisability.catala_en.md` | `pendiente` |
| F300-062 | `Batch_bdeferreddebtsurcharge` | `src/f300/2026/batch_bdeferreddebtsurcharge.catala_en.md` | `pendiente` |
| F300-063 | `Batch_blatepaymentsurcharge` | `src/f300/2026/batch_blatepaymentsurcharge.catala_en.md` | `pendiente` |
| F300-064 | `Batch_bsettlementpenalty` | `src/f300/2026/batch_bsettlementpenalty.catala_en.md` | `pendiente` |
| F300-065 | `Batch_benforcementcosts` | `src/f300/2026/batch_benforcementcosts.catala_en.md` | `pendiente` |
| F300-066 | `Batch_boccupationalreserveminimum` | `src/f300/2026/batch_boccupationalreserveminimum.catala_en.md` | `pendiente` |
| F300-067 | `Batch_boccupationalfundtransfer` | `src/f300/2026/batch_boccupationalfundtransfer.catala_en.md` | `pendiente` |
| F300-068 | `Batch_boccupationalreserveshortfall` | `src/f300/2026/batch_boccupationalreserveshortfall.catala_en.md` | `pendiente` |
| F300-069 | `Batch_bseniorsicknessreduction` | `src/f300/2026/batch_bseniorsicknessreduction.catala_en.md` | `pendiente` |
| F300-070 | `Batch_bemploymentsolidarity` | `src/f300/2026/batch_bemploymentsolidarity.catala_en.md` | `pendiente` |
| F300-071 | `Batch_bartistemploymentsolidarity` | `src/f300/2026/batch_bartistemploymentsolidarity.catala_en.md` | `pendiente` |
| F300-072 | `Batch_bchildcarehoursreduction` | `src/f300/2026/batch_bchildcarehoursreduction.catala_en.md` | `pendiente` |
| F300-073 | `Batch_bassistanceminimumcomponent` | `src/f300/2026/batch_bassistanceminimumcomponent.catala_en.md` | `pendiente` |
| F300-074 | `Batch_bshortcontributionbase` | `src/f300/2026/batch_bshortcontributionbase.catala_en.md` | `pendiente` |
| F300-075 | `Batch_bearlyretirementdisability` | `src/f300/2026/batch_bearlyretirementdisability.catala_en.md` | `pendiente` |
| F300-076 | `Batch_binitialretirementshare` | `src/f300/2026/batch_binitialretirementshare.catala_en.md` | `pendiente` |
| F300-077 | `Batch_bactiveretirementfirstyear` | `src/f300/2026/batch_bactiveretirementfirstyear.catala_en.md` | `pendiente` |
| F300-078 | `Batch_bpartialretirementminimum` | `src/f300/2026/batch_bpartialretirementminimum.catala_en.md` | `pendiente` |
| F300-079 | `Batch_bwidowguaranteedshare` | `src/f300/2026/batch_bwidowguaranteedshare.catala_en.md` | `pendiente` |
| F300-080 | `Batch_bwidowrateexception` | `src/f300/2026/batch_bwidowrateexception.catala_en.md` | `pendiente` |
| F300-081 | `Batch_binactiveartistcontribution` | `src/f300/2026/batch_binactiveartistcontribution.catala_en.md` | `pendiente` |
| F300-082 | `Batch_bfarminactivityratio` | `src/f300/2026/batch_bfarminactivityratio.catala_en.md` | `pendiente` |
| F300-083 | `Batch_bfarmwageguarantee` | `src/f300/2026/batch_bfarmwageguarantee.catala_en.md` | `pendiente` |
| F300-084 | `Batch_bmandatoryreinsuranceminimum` | `src/f300/2026/batch_bmandatoryreinsuranceminimum.catala_en.md` | `pendiente` |
| F300-085 | `Batch_bpartialunemploymentmaximum` | `src/f300/2026/batch_bpartialunemploymentmaximum.catala_en.md` | `pendiente` |
| F300-086 | `Batch_binitialunemploymentbenefit` | `src/f300/2026/batch_binitialunemploymentbenefit.catala_en.md` | `pendiente` |
| F300-087 | `Batch_bsubsidyincomelimit` | `src/f300/2026/batch_bsubsidyincomelimit.catala_en.md` | `pendiente` |
| F300-088 | `Batch_binitialunemploymentsubsidy` | `src/f300/2026/batch_binitialunemploymentsubsidy.catala_en.md` | `pendiente` |
| F300-089 | `Batch_bseniorunemploymentsubsidy` | `src/f300/2026/batch_bseniorunemploymentsubsidy.catala_en.md` | `pendiente` |
| F300-090 | `Batch_bfarmunemploymentcontribution` | `src/f300/2026/batch_bfarmunemploymentcontribution.catala_en.md` | `pendiente` |
| F300-091 | `Batch_bselfemploymentsolidarity` | `src/f300/2026/batch_bselfemploymentsolidarity.catala_en.md` | `pendiente` |
| F300-092 | `Batch_bselfemployedartistsolidarity` | `src/f300/2026/batch_bselfemployedartistsolidarity.catala_en.md` | `pendiente` |
| F300-093 | `Batch_bconcurrentworkrefund` | `src/f300/2026/batch_bconcurrentworkrefund.catala_en.md` | `pendiente` |
| F300-094 | `Batch_bfarmincomeshare` | `src/f300/2026/batch_bfarmincomeshare.catala_en.md` | `pendiente` |
| F300-095 | `Batch_bfarmbasethreshold` | `src/f300/2026/batch_bfarmbasethreshold.catala_en.md` | `pendiente` |
| F300-096 | `Batch_bcessationcontributionshare` | `src/f300/2026/batch_bcessationcontributionshare.catala_en.md` | `pendiente` |
| F300-097 | `Batch_bcessationlossratio` | `src/f300/2026/batch_bcessationlossratio.catala_en.md` | `pendiente` |
| F300-098 | `Batch_bordinarycessationbenefit` | `src/f300/2026/batch_bordinarycessationbenefit.catala_en.md` | `pendiente` |
| F300-099 | `Batch_bcessationreserveminimum` | `src/f300/2026/batch_bcessationreserveminimum.catala_en.md` | `pendiente` |
| F300-100 | `Batch_bbirthsinglepayment` | `src/f300/2026/batch_bbirthsinglepayment.catala_en.md` | `pendiente` |
| F300-101 | `Batch_cfounderbenefitlimit` | `src/f300/2026/batch_cfounderbenefitlimit.catala_en.md` | `pendiente` |
| F300-102 | `Batch_cinitialsubscriptionminimum` | `src/f300/2026/batch_cinitialsubscriptionminimum.catala_en.md` | `pendiente` |
| F300-103 | `Batch_cdissentingmembershare` | `src/f300/2026/batch_cdissentingmembershare.catala_en.md` | `pendiente` |
| F300-104 | `Batch_creciprocalholdinglimit` | `src/f300/2026/batch_creciprocalholdinglimit.catala_en.md` | `pendiente` |
| F300-105 | `Batch_creciprocalreservetrigger` | `src/f300/2026/batch_creciprocalreservetrigger.catala_en.md` | `pendiente` |
| F300-106 | `Batch_csubsequentpurchasenotice` | `src/f300/2026/batch_csubsequentpurchasenotice.catala_en.md` | `pendiente` |
| F300-107 | `Batch_cessentialassetpresumption` | `src/f300/2026/batch_cessentialassetpresumption.catala_en.md` | `pendiente` |
| F300-108 | `Batch_cminoritymeetingrequest` | `src/f300/2026/batch_cminoritymeetingrequest.catala_en.md` | `pendiente` |
| F300-109 | `Batch_cmeetingsupplementrequest` | `src/f300/2026/batch_cmeetingsupplementrequest.catala_en.md` | `pendiente` |
| F300-110 | `Batch_cordinarymeetingquorum` | `src/f300/2026/batch_cordinarymeetingquorum.catala_en.md` | `pendiente` |
| F300-111 | `Batch_cspecialmeetingquorum` | `src/f300/2026/batch_cspecialmeetingquorum.catala_en.md` | `pendiente` |
| F300-112 | `Batch_cmemberinformationshare` | `src/f300/2026/batch_cmemberinformationshare.catala_en.md` | `pendiente` |
| F300-113 | `Batch_cabsolutemajoritytrigger` | `src/f300/2026/batch_cabsolutemajoritytrigger.catala_en.md` | `pendiente` |
| F300-114 | `Batch_cshareholderchallenge` | `src/f300/2026/batch_cshareholderchallenge.catala_en.md` | `pendiente` |
| F300-115 | `Batch_cwaivermeetingthreshold` | `src/f300/2026/batch_cwaivermeetingthreshold.catala_en.md` | `pendiente` |
| F300-116 | `Batch_csignificantinfluence` | `src/f300/2026/batch_csignificantinfluence.catala_en.md` | `pendiente` |
| F300-117 | `Batch_cgrouptransactionthreshold` | `src/f300/2026/batch_cgrouptransactionthreshold.catala_en.md` | `pendiente` |
| F300-118 | `Batch_cshortbalanceassetlimit` | `src/f300/2026/batch_cshortbalanceassetlimit.catala_en.md` | `pendiente` |
| F300-119 | `Batch_cnotesownershipthreshold` | `src/f300/2026/batch_cnotesownershipthreshold.catala_en.md` | `pendiente` |
| F300-120 | `Batch_cminorityauditorrequest` | `src/f300/2026/batch_cminorityauditorrequest.catala_en.md` | `pendiente` |
| F300-121 | `Batch_cauditorremovalrequest` | `src/f300/2026/batch_cauditorremovalrequest.catala_en.md` | `pendiente` |
| F300-122 | `Batch_cdocumentinspection` | `src/f300/2026/batch_cdocumentinspection.catala_en.md` | `pendiente` |
| F300-123 | `Batch_clatefilingturnover` | `src/f300/2026/batch_clatefilingturnover.catala_en.md` | `pendiente` |
| F300-124 | `Batch_coutstandingcapitallimit` | `src/f300/2026/batch_coutstandingcapitallimit.catala_en.md` | `pendiente` |
| F300-125 | `Batch_cdebtconversionminimum` | `src/f300/2026/batch_cdebtconversionminimum.catala_en.md` | `pendiente` |
| F300-126 | `Batch_creservecapitalizationfloor` | `src/f300/2026/batch_creservecapitalizationfloor.catala_en.md` | `pendiente` |
| F300-127 | `Batch_clossreductionobstacle` | `src/f300/2026/batch_clossreductionobstacle.catala_en.md` | `pendiente` |
| F300-128 | `Batch_cdividenddistributionfloor` | `src/f300/2026/batch_cdividenddistributionfloor.catala_en.md` | `pendiente` |
| F300-129 | `Batch_cmemberexclusionthreshold` | `src/f300/2026/batch_cmemberexclusionthreshold.catala_en.md` | `pendiente` |
| F300-130 | `Batch_cbondsyndicateexpenses` | `src/f300/2026/batch_cbondsyndicateexpenses.catala_en.md` | `pendiente` |
| F300-131 | `Batch_ceuropeanmeetingrequest` | `src/f300/2026/batch_ceuropeanmeetingrequest.catala_en.md` | `pendiente` |
| F300-132 | `Batch_ceuropeanagendarequest` | `src/f300/2026/batch_ceuropeanagendarequest.catala_en.md` | `pendiente` |
| F300-133 | `Batch_cassociationidentification` | `src/f300/2026/batch_cassociationidentification.catala_en.md` | `pendiente` |
| F300-134 | `Batch_cbeneficiaryidentification` | `src/f300/2026/batch_cbeneficiaryidentification.catala_en.md` | `pendiente` |
| F300-135 | `Batch_csubscriptionexperttrigger` | `src/f300/2026/batch_csubscriptionexperttrigger.catala_en.md` | `pendiente` |
| F300-136 | `Batch_cdelegatedincreaselimit` | `src/f300/2026/batch_cdelegatedincreaselimit.catala_en.md` | `pendiente` |
| F300-137 | `Batch_ctreasurysharelimit` | `src/f300/2026/batch_ctreasurysharelimit.catala_en.md` | `pendiente` |
| F300-138 | `Batch_cconvertibleexpertexemption` | `src/f300/2026/batch_cconvertibleexpertexemption.catala_en.md` | `pendiente` |
| F300-139 | `Batch_cdelegatedconversionlimit` | `src/f300/2026/batch_cdelegatedconversionlimit.catala_en.md` | `pendiente` |
| F300-140 | `Batch_clistedessentialassets` | `src/f300/2026/batch_clistedessentialassets.catala_en.md` | `pendiente` |
| F300-141 | `Batch_clistedagendarequest` | `src/f300/2026/batch_clistedagendarequest.catala_en.md` | `pendiente` |
| F300-142 | `Batch_ctakeovervotingthreshold` | `src/f300/2026/batch_ctakeovervotingthreshold.catala_en.md` | `pendiente` |
| F300-143 | `Batch_cloyaltyvotingmajority` | `src/f300/2026/batch_cloyaltyvotingmajority.catala_en.md` | `pendiente` |
| F300-144 | `Batch_cexecutivecoolingperiod` | `src/f300/2026/batch_cexecutivecoolingperiod.catala_en.md` | `pendiente` |
| F300-145 | `Batch_crelatedshareholder` | `src/f300/2026/batch_crelatedshareholder.catala_en.md` | `pendiente` |
| F300-146 | `Batch_crelateddisclosure` | `src/f300/2026/batch_crelateddisclosure.catala_en.md` | `pendiente` |
| F300-147 | `Batch_crelatedapproval` | `src/f300/2026/batch_crelatedapproval.catala_en.md` | `pendiente` |
| F300-148 | `Batch_cacquisitionagreementterm` | `src/f300/2026/batch_cacquisitionagreementterm.catala_en.md` | `pendiente` |
| F300-149 | `Batch_cassociationexclusion` | `src/f300/2026/batch_cassociationexclusion.catala_en.md` | `pendiente` |
| F300-150 | `Batch_cremunerationprivacy` | `src/f300/2026/batch_cremunerationprivacy.catala_en.md` | `pendiente` |
| F300-151 | `Batch_ddebtorpublicationthreshold` | `src/f300/2026/batch_ddebtorpublicationthreshold.catala_en.md` | `pendiente` |
| F300-152 | `Batch_dallegationsminimum` | `src/f300/2026/batch_dallegationsminimum.catala_en.md` | `pendiente` |
| F300-153 | `Batch_dnoticeappearancewindow` | `src/f300/2026/batch_dnoticeappearancewindow.catala_en.md` | `pendiente` |
| F300-154 | `Batch_dappraisalabsolutelimit` | `src/f300/2026/batch_dappraisalabsolutelimit.catala_en.md` | `pendiente` |
| F300-155 | `Batch_devidencemeasureratification` | `src/f300/2026/batch_devidencemeasureratification.catala_en.md` | `pendiente` |
| F300-156 | `Batch_dordinaryinspectionterm` | `src/f300/2026/batch_dordinaryinspectionterm.catala_en.md` | `pendiente` |
| F300-157 | `Batch_dtreasuryawardceiling` | `src/f300/2026/batch_dtreasuryawardceiling.catala_en.md` | `pendiente` |
| F300-158 | `Batch_djointinspectionnotice` | `src/f300/2026/batch_djointinspectionnotice.catala_en.md` | `pendiente` |
| F300-159 | `Batch_drepeatedoffencefinethreshold` | `src/f300/2026/batch_drepeatedoffencefinethreshold.catala_en.md` | `pendiente` |
| F300-160 | `Batch_dincomeallocationfine` | `src/f300/2026/batch_dincomeallocationfine.catala_en.md` | `pendiente` |
| F300-161 | `Batch_dcreditallocationfine` | `src/f300/2026/batch_dcreditallocationfine.catala_en.md` | `pendiente` |
| F300-162 | `Batch_dlatereturnfine` | `src/f300/2026/batch_dlatereturnfine.catala_en.md` | `pendiente` |
| F300-163 | `Batch_dinaccuratereturnfine` | `src/f300/2026/batch_dinaccuratereturnfine.catala_en.md` | `pendiente` |
| F300-164 | `Batch_daccountingdefaultfine` | `src/f300/2026/batch_daccountingdefaultfine.catala_en.md` | `pendiente` |
| F300-165 | `Batch_dmissinginvoicefine` | `src/f300/2026/batch_dmissinginvoicefine.catala_en.md` | `pendiente` |
| F300-166 | `Batch_dsoftwaresalefine` | `src/f300/2026/batch_dsoftwaresalefine.catala_en.md` | `pendiente` |
| F300-167 | `Batch_didentificationdefaultfine` | `src/f300/2026/batch_didentificationdefaultfine.catala_en.md` | `pendiente` |
| F300-168 | `Batch_dobstructiondefaultfine` | `src/f300/2026/batch_dobstructiondefaultfine.catala_en.md` | `pendiente` |
| F300-169 | `Batch_dwithholdersecrecyfine` | `src/f300/2026/batch_dwithholdersecrecyfine.catala_en.md` | `pendiente` |
| F300-170 | `Batch_dwithholdingdatafine` | `src/f300/2026/batch_dwithholdingdatafine.catala_en.md` | `pendiente` |
| F300-171 | `Batch_dlargebusinessregister` | `src/f300/2026/batch_dlargebusinessregister.catala_en.md` | `pendiente` |
| F300-172 | `Batch_dminoridentificationage` | `src/f300/2026/batch_dminoridentificationage.catala_en.md` | `pendiente` |
| F300-173 | `Batch_dnonresidentexchangelimit` | `src/f300/2026/batch_dnonresidentexchangelimit.catala_en.md` | `pendiente` |
| F300-174 | `Batch_dexternalreportingexclusion` | `src/f300/2026/batch_dexternalreportingexclusion.catala_en.md` | `pendiente` |
| F300-175 | `Batch_dcounterpartyreportingthreshold` | `src/f300/2026/batch_dcounterpartyreportingthreshold.catala_en.md` | `pendiente` |
| F300-176 | `Batch_dcashreportingthreshold` | `src/f300/2026/batch_dcashreportingthreshold.catala_en.md` | `pendiente` |
| F300-177 | `Batch_dloanbalancereporting` | `src/f300/2026/batch_dloanbalancereporting.catala_en.md` | `pendiente` |
| F300-178 | `Batch_dcardreportingexclusion` | `src/f300/2026/batch_dcardreportingexclusion.catala_en.md` | `pendiente` |
| F300-179 | `Batch_dcashchequereporting` | `src/f300/2026/batch_dcashchequereporting.catala_en.md` | `pendiente` |
| F300-180 | `Batch_dforeignaccountexclusion` | `src/f300/2026/batch_dforeignaccountexclusion.catala_en.md` | `pendiente` |
| F300-181 | `Batch_dforeignsecuritiesexclusion` | `src/f300/2026/batch_dforeignsecuritiesexclusion.catala_en.md` | `pendiente` |
| F300-182 | `Batch_dforeignvirtualcurrencyexclusion` | `src/f300/2026/batch_dforeignvirtualcurrencyexclusion.catala_en.md` | `pendiente` |
| F300-183 | `Batch_dnearzeronominalrate` | `src/f300/2026/batch_dnearzeronominalrate.catala_en.md` | `pendiente` |
| F300-184 | `Batch_dforeignpropertyexclusion` | `src/f300/2026/batch_dforeignpropertyexclusion.catala_en.md` | `pendiente` |
| F300-185 | `Batch_dinformationrequestminimum` | `src/f300/2026/batch_dinformationrequestminimum.catala_en.md` | `pendiente` |
| F300-186 | `Batch_dbankingrequestminimum` | `src/f300/2026/batch_dbankingrequestminimum.catala_en.md` | `pendiente` |
| F300-187 | `Batch_dcertificateissuewindow` | `src/f300/2026/batch_dcertificateissuewindow.catala_en.md` | `pendiente` |
| F300-188 | `Batch_dinitiationnoticeminimum` | `src/f300/2026/batch_dinitiationnoticeminimum.catala_en.md` | `pendiente` |
| F300-189 | `Batch_dtaxaccountcreditratio` | `src/f300/2026/batch_dtaxaccountcreditratio.catala_en.md` | `pendiente` |
| F300-190 | `Batch_dinspectionappearanceminimum` | `src/f300/2026/batch_dinspectionappearanceminimum.catala_en.md` | `pendiente` |
| F300-191 | `Batch_dinspectionpauseminimum` | `src/f300/2026/batch_dinspectionpauseminimum.catala_en.md` | `pendiente` |
| F300-192 | `Batch_dsettlementguaranteesupplement` | `src/f300/2026/batch_dsettlementguaranteesupplement.catala_en.md` | `pendiente` |
| F300-193 | `Batch_dgroupinspectionpauselimit` | `src/f300/2026/batch_dgroupinspectionpauselimit.catala_en.md` | `pendiente` |
| F300-194 | `Batch_dcriminalassessmenthearing` | `src/f300/2026/batch_dcriminalassessmenthearing.catala_en.md` | `pendiente` |
| F300-195 | `Batch_dmutualassistanceresponse` | `src/f300/2026/batch_dmutualassistanceresponse.catala_en.md` | `pendiente` |
| F300-196 | `Batch_ddeferralguaranteesupplement` | `src/f300/2026/batch_ddeferralguaranteesupplement.catala_en.md` | `pendiente` |
| F300-197 | `Batch_delectronicauctionminimum` | `src/f300/2026/batch_delectronicauctionminimum.catala_en.md` | `pendiente` |
| F300-198 | `Batch_dmovableauctiondeposit` | `src/f300/2026/batch_dmovableauctiondeposit.catala_en.md` | `pendiente` |
| F300-199 | `Batch_dauctionopeningbid` | `src/f300/2026/batch_dauctionopeningbid.catala_en.md` | `pendiente` |
| F300-200 | `Batch_dauctionboardwindow` | `src/f300/2026/batch_dauctionboardwindow.catala_en.md` | `pendiente` |
| F300-201 | `Batch_einheritancerelief` | `src/f300/2026/batch_einheritancerelief.catala_en.md` | `pendiente` |
| F300-202 | `Batch_evaluationfine` | `src/f300/2026/batch_evaluationfine.catala_en.md` | `pendiente` |
| F300-203 | `Batch_epurposeallocation` | `src/f300/2026/batch_epurposeallocation.catala_en.md` | `pendiente` |
| F300-204 | `Batch_eancillaryturnover` | `src/f300/2026/batch_eancillaryturnover.catala_en.md` | `pendiente` |
| F300-205 | `Batch_esymbolicbenefit` | `src/f300/2026/batch_esymbolicbenefit.catala_en.md` | `pendiente` |
| F300-206 | `Batch_erealestateusufruct` | `src/f300/2026/batch_erealestateusufruct.catala_en.md` | `pendiente` |
| F300-207 | `Batch_edonationfirstband` | `src/f300/2026/batch_edonationfirstband.catala_en.md` | `pendiente` |
| F300-208 | `Batch_ecorporatedonation` | `src/f300/2026/batch_ecorporatedonation.catala_en.md` | `pendiente` |
| F300-209 | `Batch_enonresidentdonation` | `src/f300/2026/batch_enonresidentdonation.catala_en.md` | `pendiente` |
| F300-210 | `Batch_eeventadvertising` | `src/f300/2026/batch_eeventadvertising.catala_en.md` | `pendiente` |
| F300-211 | `Batch_emanagedholding` | `src/f300/2026/batch_emanagedholding.catala_en.md` | `pendiente` |
| F300-212 | `Batch_edividendholding` | `src/f300/2026/batch_edividendholding.catala_en.md` | `pendiente` |
| F300-213 | `Batch_eforeignbranchrate` | `src/f300/2026/batch_eforeignbranchrate.catala_en.md` | `pendiente` |
| F300-214 | `Batch_esocialworkallocation` | `src/f300/2026/batch_esocialworkallocation.catala_en.md` | `pendiente` |
| F300-215 | `Batch_ecapitalreserve` | `src/f300/2026/batch_ecapitalreserve.catala_en.md` | `pendiente` |
| F300-216 | `Batch_ecorporateperiod` | `src/f300/2026/batch_ecorporateperiod.catala_en.md` | `pendiente` |
| F300-217 | `Batch_eforeigndividendholding` | `src/f300/2026/batch_eforeigndividendholding.catala_en.md` | `pendiente` |
| F300-218 | `Batch_eterritorialincomerelief` | `src/f300/2026/batch_eterritorialincomerelief.catala_en.md` | `pendiente` |
| F300-219 | `Batch_elocalservicesrelief` | `src/f300/2026/batch_elocalservicesrelief.catala_en.md` | `pendiente` |
| F300-220 | `Batch_eresearchexpense` | `src/f300/2026/batch_eresearchexpense.catala_en.md` | `pendiente` |
| F300-221 | `Batch_efilmfirstband` | `src/f300/2026/batch_efilmfirstband.catala_en.md` | `pendiente` |
| F300-222 | `Batch_eemployerpension` | `src/f300/2026/batch_eemployerpension.catala_en.md` | `pendiente` |
| F300-223 | `Batch_erentalcontinuity` | `src/f300/2026/batch_erentalcontinuity.catala_en.md` | `pendiente` |
| F300-224 | `Batch_erentalincomerelief` | `src/f300/2026/batch_erentalincomerelief.catala_en.md` | `pendiente` |
| F300-225 | `Batch_eventurecapitalexemption` | `src/f300/2026/batch_eventurecapitalexemption.catala_en.md` | `pendiente` |
| F300-226 | `Batch_egroupagreementfine` | `src/f300/2026/batch_egroupagreementfine.catala_en.md` | `pendiente` |
| F300-227 | `Batch_emergercashlimit` | `src/f300/2026/batch_emergercashlimit.catala_en.md` | `pendiente` |
| F300-228 | `Batch_ecancelledholding` | `src/f300/2026/batch_ecancelledholding.catala_en.md` | `pendiente` |
| F300-229 | `Batch_econtributionholding` | `src/f300/2026/batch_econtributionholding.catala_en.md` | `pendiente` |
| F300-230 | `Batch_eoperationnoticefine` | `src/f300/2026/batch_eoperationnoticefine.catala_en.md` | `pendiente` |
| F300-231 | `Batch_eminingdepletion` | `src/f300/2026/batch_eminingdepletion.catala_en.md` | `pendiente` |
| F300-232 | `Batch_eminingreinvestment` | `src/f300/2026/batch_eminingreinvestment.catala_en.md` | `pendiente` |
| F300-233 | `Batch_eforeigncontrol` | `src/f300/2026/batch_eforeigncontrol.catala_en.md` | `pendiente` |
| F300-234 | `Batch_ecommissionedasset` | `src/f300/2026/batch_ecommissionedasset.catala_en.md` | `pendiente` |
| F300-235 | `Batch_einsolvencyprovision` | `src/f300/2026/batch_einsolvencyprovision.catala_en.md` | `pendiente` |
| F300-236 | `Batch_eequalisationreserve` | `src/f300/2026/batch_eequalisationreserve.catala_en.md` | `pendiente` |
| F300-237 | `Batch_emovablelease` | `src/f300/2026/batch_emovablelease.catala_en.md` | `pendiente` |
| F300-238 | `Batch_echarteredfleet` | `src/f300/2026/batch_echarteredfleet.catala_en.md` | `pendiente` |
| F300-239 | `Batch_erevaluationfine` | `src/f300/2026/batch_erevaluationfine.catala_en.md` | `pendiente` |
| F300-240 | `Batch_ecorporatewithholding` | `src/f300/2026/batch_ecorporatewithholding.catala_en.md` | `pendiente` |
| F300-241 | `Batch_eadvertisinggoods` | `src/f300/2026/batch_eadvertisinggoods.catala_en.md` | `pendiente` |
| F300-242 | `Batch_econstructionmaterials` | `src/f300/2026/batch_econstructionmaterials.catala_en.md` | `pendiente` |
| F300-243 | `Batch_eplatformshipment` | `src/f300/2026/batch_eplatformshipment.catala_en.md` | `pendiente` |
| F300-244 | `Batch_eprioracquisitions` | `src/f300/2026/batch_eprioracquisitions.catala_en.md` | `pendiente` |
| F300-245 | `Batch_eweddinggift` | `src/f300/2026/batch_eweddinggift.catala_en.md` | `pendiente` |
| F300-246 | `Batch_etravellerluggage` | `src/f300/2026/batch_etravellerluggage.catala_en.md` | `pendiente` |
| F300-247 | `Batch_eprivateshipment` | `src/f300/2026/batch_eprivateshipment.catala_en.md` | `pendiente` |
| F300-248 | `Batch_egroupcontrol` | `src/f300/2026/batch_egroupcontrol.catala_en.md` | `pendiente` |
| F300-249 | `Batch_eimportsales` | `src/f300/2026/batch_eimportsales.catala_en.md` | `pendiente` |
| F300-250 | `Batch_eimportpayment` | `src/f300/2026/batch_eimportpayment.catala_en.md` | `pendiente` |
| F300-251 | `Batch_freductioncanariasart21` | `src/f300/2026/batch_freductioncanariasart21.catala_en.md` | `pendiente` |
| F300-252 | `Batch_freductioncanariasart22` | `src/f300/2026/batch_freductioncanariasart22.catala_en.md` | `pendiente` |
| F300-253 | `Batch_freductioncanariasart22bis` | `src/f300/2026/batch_freductioncanariasart22bis.catala_en.md` | `pendiente` |
| F300-254 | `Batch_freductioncanariasart22ter` | `src/f300/2026/batch_freductioncanariasart22ter.catala_en.md` | `pendiente` |
| F300-255 | `Batch_freductioncanariasart23` | `src/f300/2026/batch_freductioncanariasart23.catala_en.md` | `pendiente` |
| F300-256 | `Batch_freductioncanariasart23bis` | `src/f300/2026/batch_freductioncanariasart23bis.catala_en.md` | `pendiente` |
| F300-257 | `Batch_freductioncanariasart24` | `src/f300/2026/batch_freductioncanariasart24.catala_en.md` | `pendiente` |
| F300-258 | `Batch_freductioncanariasart26` | `src/f300/2026/batch_freductioncanariasart26.catala_en.md` | `pendiente` |
| F300-259 | `Batch_freductioncanariasart26bis` | `src/f300/2026/batch_freductioncanariasart26bis.catala_en.md` | `pendiente` |
| F300-260 | `Batch_freductioncanariasart26ter` | `src/f300/2026/batch_freductioncanariasart26ter.catala_en.md` | `pendiente` |
| F300-261 | `Batch_freductioncanariasart26quater` | `src/f300/2026/batch_freductioncanariasart26quater.catala_en.md` | `pendiente` |
| F300-262 | `Batch_freductioncanariasart26quinquies` | `src/f300/2026/batch_freductioncanariasart26quinquies.catala_en.md` | `pendiente` |
| F300-263 | `Batch_freductioncantabriaart5` | `src/f300/2026/batch_freductioncantabriaart5.catala_en.md` | `pendiente` |
| F300-264 | `Batch_freductioncastillalamanchaart14` | `src/f300/2026/batch_freductioncastillalamanchaart14.catala_en.md` | `pendiente` |
| F300-265 | `Batch_freductioncastillalamanchaart16` | `src/f300/2026/batch_freductioncastillalamanchaart16.catala_en.md` | `pendiente` |
| F300-266 | `Batch_freductioncastillalamanchaart16bis` | `src/f300/2026/batch_freductioncastillalamanchaart16bis.catala_en.md` | `pendiente` |
| F300-267 | `Batch_freductioncastillayleonart14` | `src/f300/2026/batch_freductioncastillayleonart14.catala_en.md` | `pendiente` |
| F300-268 | `Batch_freductioncastillayleonart15` | `src/f300/2026/batch_freductioncastillayleonart15.catala_en.md` | `pendiente` |
| F300-269 | `Batch_freductioncastillayleonart16` | `src/f300/2026/batch_freductioncastillayleonart16.catala_en.md` | `pendiente` |
| F300-270 | `Batch_freductioncastillayleonart17` | `src/f300/2026/batch_freductioncastillayleonart17.catala_en.md` | `pendiente` |
| F300-271 | `Batch_freductioncastillayleonart18` | `src/f300/2026/batch_freductioncastillayleonart18.catala_en.md` | `pendiente` |
| F300-272 | `Batch_freductioncastillayleonart19` | `src/f300/2026/batch_freductioncastillayleonart19.catala_en.md` | `pendiente` |
| F300-273 | `Batch_freductioncastillayleonart20` | `src/f300/2026/batch_freductioncastillayleonart20.catala_en.md` | `pendiente` |
| F300-274 | `Batch_fcreditasturiasart32sexies` | `src/f300/2026/batch_fcreditasturiasart32sexies.catala_en.md` | `pendiente` |
| F300-275 | `Batch_fcreditasturiasart32septies` | `src/f300/2026/batch_fcreditasturiasart32septies.catala_en.md` | `pendiente` |
| F300-276 | `Batch_fcreditasturiasart39bis` | `src/f300/2026/batch_fcreditasturiasart39bis.catala_en.md` | `pendiente` |
| F300-277 | `Batch_fcreditcanariasart26sexies` | `src/f300/2026/batch_fcreditcanariasart26sexies.catala_en.md` | `pendiente` |
| F300-278 | `Batch_fcreditcanariasart35` | `src/f300/2026/batch_fcreditcanariasart35.catala_en.md` | `pendiente` |
| F300-279 | `Batch_fcreditcanariasart35bis` | `src/f300/2026/batch_fcreditcanariasart35bis.catala_en.md` | `pendiente` |
| F300-280 | `Batch_fcreditcantabriaart8` | `src/f300/2026/batch_fcreditcantabriaart8.catala_en.md` | `pendiente` |
| F300-281 | `Batch_fcreditcantabriaart15` | `src/f300/2026/batch_fcreditcantabriaart15.catala_en.md` | `pendiente` |
| F300-282 | `Batch_fcreditcastillalamanchaart17` | `src/f300/2026/batch_fcreditcastillalamanchaart17.catala_en.md` | `pendiente` |
| F300-283 | `Batch_fcreditcastillalamanchaart17bis` | `src/f300/2026/batch_fcreditcastillalamanchaart17bis.catala_en.md` | `pendiente` |
| F300-284 | `Batch_fcreditcastillalamanchaart23` | `src/f300/2026/batch_fcreditcastillalamanchaart23.catala_en.md` | `pendiente` |
| F300-285 | `Batch_fcreditcastillalamanchaart24` | `src/f300/2026/batch_fcreditcastillalamanchaart24.catala_en.md` | `pendiente` |
| F300-286 | `Batch_fcreditcastillalamanchaart25` | `src/f300/2026/batch_fcreditcastillalamanchaart25.catala_en.md` | `pendiente` |
| F300-287 | `Batch_fcreditcastillalamanchaart26` | `src/f300/2026/batch_fcreditcastillalamanchaart26.catala_en.md` | `pendiente` |
| F300-288 | `Batch_fcreditcastillalamanchaart27` | `src/f300/2026/batch_fcreditcastillalamanchaart27.catala_en.md` | `pendiente` |
| F300-289 | `Batch_fcreditcastillayleonart20bis` | `src/f300/2026/batch_fcreditcastillayleonart20bis.catala_en.md` | `pendiente` |
| F300-290 | `Batch_fchargeasturiasart27` | `src/f300/2026/batch_fchargeasturiasart27.catala_en.md` | `pendiente` |
| F300-291 | `Batch_fchargeasturiasart28` | `src/f300/2026/batch_fchargeasturiasart28.catala_en.md` | `pendiente` |
| F300-292 | `Batch_fchargeasturiasart31bis` | `src/f300/2026/batch_fchargeasturiasart31bis.catala_en.md` | `pendiente` |
| F300-293 | `Batch_fchargeasturiasart32` | `src/f300/2026/batch_fchargeasturiasart32.catala_en.md` | `pendiente` |
| F300-294 | `Batch_fchargeasturiasart35` | `src/f300/2026/batch_fchargeasturiasart35.catala_en.md` | `pendiente` |
| F300-295 | `Batch_fchargeasturiasart37` | `src/f300/2026/batch_fchargeasturiasart37.catala_en.md` | `pendiente` |
| F300-296 | `Batch_fchargeasturiasart38` | `src/f300/2026/batch_fchargeasturiasart38.catala_en.md` | `pendiente` |
| F300-297 | `Batch_fchargecanariasart31` | `src/f300/2026/batch_fchargecanariasart31.catala_en.md` | `pendiente` |
| F300-298 | `Batch_fchargecanariasart32` | `src/f300/2026/batch_fchargecanariasart32.catala_en.md` | `pendiente` |
| F300-299 | `Batch_fchargecanariasart33` | `src/f300/2026/batch_fchargecanariasart33.catala_en.md` | `pendiente` |
| F300-300 | `Batch_fchargecanariasart33bis` | `src/f300/2026/batch_fchargecanariasart33bis.catala_en.md` | `pendiente` |
