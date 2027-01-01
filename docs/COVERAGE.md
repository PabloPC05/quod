# Matriz de cobertura normativa — LIRPF (Ley 35/2006, 2026)

Estados: `pendiente` | `en_curso` | `contrastado` | `auditado` | `validado_aeat` | `no_computacional`

- `contrastado`: Coder y Oracle ciegos cruzados y fusionados; **sin** cierre del Blind Auditor todavía.
- `auditado`: además, el cierre del Blind Auditor consta en `docs/AUDIT_REGISTRY.json`. `check_repo.py` lista las filas `auditado` heredadas que no lo cumplen.
- `validado_aeat`: solo la Wave Gate (`AGENTS.md` §3); ningún paso automático lo escribe ni lo rebaja.

<!-- BEGIN:NORMATIVE_COVERAGE_PROGRESS -->
## Progreso normativo verificable (`legalize-es` → Catala)

Sección generada de forma determinista por `scripts/build_coverage.py` a partir de `sources/MANIFEST.json`, `docs/NORMATIVE_COVERAGE_MAP.json`, `contracts/`, `docs/AUDIT_REGISTRY.json` y las tablas de este documento. **No editar a mano:** regenerar con `python3 scripts/build_coverage.py` y verificar con `python3 scripts/build_coverage.py --check`. Artefacto máquina-legible e índice inverso (`legalize_path` + precepto → módulos Catala): `docs/NORMATIVE_COVERAGE.json`.

Leyenda de barras (ancho fijo 20): `█` verificados (`validado_aeat` + `auditado` + `contrastado`), `▓` en progreso (`en_curso` + `pendiente` con código Catala efectivo en `src/`), `░` pendiente sin formalizar. Las 7 instantáneas (`snapshot_of`/`historical_of`) se enlazan a su norma primaria sin duplicar el denominador; las normas sin índice Markdown (`CCAA_ALAVA`, `CCAA_ALAVA_NF_28_2026`, `CCAA_BIZKAIA`) se reportan explícitamente sin fingir un índice vacío.

### Resumen global

| Dimensión | Barra | Verificados | Con módulo en `src/` | Denominador | Desglose por estado |
| :--- | :--- | ---: | ---: | ---: | :--- |
| Preceptos **computacionales** (43 normas indexadas) | `███░░░░░░░░░░░░░░░░░` | 1006/7259 (13.9%) | 1006/7259 (13.9%) | 7259 | `validado_aeat`: 38 · `auditado`: 968 · `contrastado`: 0 · `en_curso`: 0 · `pendiente`: 6253 (0 en `src/`, 0 planif.) |
| Universo **total** `legalize-es` (43 normas indexadas) | `███░░░░░░░░░░░░░░░░░` | 1006/7718 (13.0%) | 1006/7718 (13.0%) | 7718 | `computacionales`: 7259 · `no_computacional`: 459 (5.9%; 434 auto, 25 expl.) |
| Módulos Catala (`src/` + contratos planificados) | `████████████████████` | 725/725 (100.0%) | 725/725 (100.0%) | 725 | `validado_aeat`: 55 · `auditado`: 670 (622 con `__auditor.json`, 48 heredados) · `pendiente`: 0 (0 con código, 0 esqueletos) · planif. sin `src/`: 0 |

Índice inverso determinista: **1006 preceptos** vinculados a módulos/tickets en **33 ficheros `legalize-es`**.

### Progreso por oleada

| Oleada | Módulos (barra) | Verificados / Alcance | Preceptos del alcance (barra) | Verificados / Alcance | Desglose preceptos |
| :--- | :--- | ---: | :--- | ---: | :--- |
| Oleada 0 — Núcleo base (`src/core/`) | `████████████████████` | 1/1 (100.0%) | `████████████████████` | 4/4 (100.0%) | `val`: 0 · `aud`: 4 · `con`: 0 · `cur`: 0 · `pen`: 0 |
| Oleada 1 — LIRPF / RIRPF estatal y Modelo 100 | `████████████████████` | 47/47 (100.0%) | `████████████████████` | 177/177 (100.0%) | `val`: 0 · `aud`: 177 · `con`: 0 · `cur`: 0 · `pen`: 0 |
| Oleada 2 — Capa autonómica y foral (17 CCAA) | `████████████████████` | 366/366 (100.0%) | `████████████████████` | 354/354 (100.0%) | `val`: 0 · `aud`: 354 · `con`: 0 · `cur`: 0 · `pen`: 0 |
| Oleada 4 — LIS, IVA, LSC, LGSS y pagos a cuenta | `████████████████████` | 57/57 (100.0%) | `████████████████████` | 93/93 (100.0%) | `val`: 38 · `aud`: 55 · `con`: 0 · `cur`: 0 · `pen`: 0 |
| Oleada 5 — ISD donaciones, IP e ITSGF | `████████████████████` | 42/42 (100.0%) | `████████████████████` | 56/56 (100.0%) | `val`: 0 · `aud`: 56 · `con`: 0 · `cur`: 0 · `pen`: 0 |
| Oleada 6 — LGT deuda y sanciones | `████████████████████` | 14/14 (100.0%) | `████████████████████` | 20/20 (100.0%) | `val`: 0 · `aud`: 20 · `con`: 0 · `cur`: 0 · `pen`: 0 |
| Oleada 7 | `████████████████████` | 24/24 (100.0%) | `████████████████████` | 59/59 (100.0%) | `val`: 0 · `aud`: 59 · `con`: 0 · `cur`: 0 · `pen`: 0 |
| Oleada 8 | `████████████████████` | 174/174 (100.0%) | `████████████████████` | 266/266 (100.0%) | `val`: 0 · `aud`: 266 · `con`: 0 · `cur`: 0 · `pen`: 0 |

### Progreso por norma / ley (`sources/MANIFEST.json`)

| Norma (`norm_id`) | `legalize_path` / fuente | Total | `no_comp` | Comp. | Barra (computacionales) | Verif. / Comp. | Verif. / Total | Desglose (`val`/`aud`/`con`/`cur`/`pen`) |
| :--- | :--- | ---: | ---: | ---: | :--- | ---: | ---: | :--- |
| `CCAA_ALAVA` | `foral_official_pdf` (`sources/ccaa/2026/alava/NF-33-2013.md`) | n/d | n/d | n/d | *sin índice Markdown* | n/d | n/d | 12 en `src/`, 0 tickets planificados |
| `CCAA_ALAVA_NF_28_2026` | `foral_official_pdf` (`sources/ccaa/2026/alava/NF-28-2026.md`) | n/d | n/d | n/d | *sin índice Markdown* | n/d | n/d | 0 en `src/`, 0 tickets planificados |
| `CCAA_ANDALUCIA` | `es-an/ea/BOE-A-2021-17915.md` | 94 | 3 | 91 | `████████░░░░░░░░░░░░` | 36/91 (39.6%) | 36/94 (38.3%) | 0/36/0/0/55 |
| `CCAA_ARAGON` | `es-ar/a8/BOA-d-2005-90006.md` | 118 | 10 | 108 | `█████████░░░░░░░░░░░` | 49/108 (45.4%) | 49/118 (41.5%) | 0/49/0/0/59 |
| `CCAA_ASTURIAS` | `es-as/57/BOE-A-2015-945.md` | 97 | 6 | 91 | `███████████░░░░░░░░░` | 49/91 (53.8%) | 49/97 (50.5%) | 0/49/0/0/42 |
| `CCAA_BIZKAIA` | `foral_official_pdf` (`sources/ccaa/2026/bizkaia/NF-13-2013.md`) | n/d | n/d | n/d | *sin índice Markdown* | n/d | n/d | 29 en `src/`, 0 tickets planificados |
| `CCAA_CANARIAS` | `es-cn/3c/BOC-j-2009-90008.md` | 93 | 2 | 91 | `█████████████░░░░░░░` | 60/91 (65.9%) | 60/93 (64.5%) | 0/60/0/0/31 |
| `CCAA_CANTABRIA` | `es-cb/34/BOCT-c-2008-90028.md` | 34 | 3 | 31 | `██████░░░░░░░░░░░░░░` | 9/31 (29.0%) | 9/34 (26.5%) | 0/9/0/0/22 |
| `CCAA_CASTILLA_LA_MANCHA` | `es-cm/98/BOE-A-2014-1368.md` | 59 | 8 | 51 | `█████████████░░░░░░░` | 34/51 (66.7%) | 34/59 (57.6%) | 0/34/0/0/17 |
| `CCAA_CASTILLA_Y_LEON` | `es-cl/9c/BOCL-h-2013-90254.md` | 88 | 23 | 65 | `████████░░░░░░░░░░░░` | 25/65 (38.5%) | 25/88 (28.4%) | 0/25/0/0/40 |
| `CCAA_CATALUNA` | `es-ct/4a/BOE-A-2024-6951.md` | 167 | 5 | 162 | `███████████░░░░░░░░░` | 93/162 (57.4%) | 93/167 (55.7%) | 0/93/0/0/69 |
| `CCAA_COMUNITAT_VALENCIANA` | `es-vc/d1/BOE-A-1998-8202.md` | 52 | 8 | 44 | `██████░░░░░░░░░░░░░░` | 14/44 (31.8%) | 14/52 (26.9%) | 0/14/0/0/30 |
| `CCAA_EXTREMADURA` | `es-ex/a1/BOE-A-2018-8159.md` | 133 | 12 | 121 | `████████░░░░░░░░░░░░` | 51/121 (42.1%) | 51/133 (38.3%) | 0/51/0/0/70 |
| `CCAA_GALICIA` | `es-ga/5e/BOE-A-2011-18161.md` | 55 | 6 | 49 | `████░░░░░░░░░░░░░░░░` | 10/49 (20.4%) | 10/55 (18.2%) | 0/10/0/0/39 |
| `CCAA_ILLES_BALEARS` | `es-ib/ad/BOE-A-2014-6925.md` | 154 | 5 | 149 | `███████████░░░░░░░░░` | 81/149 (54.4%) | 81/154 (52.6%) | 0/81/0/0/68 |
| `CCAA_LA_RIOJA` | `es-ri/f9/BOE-A-2017-13750.md` | 99 | 4 | 95 | `████░░░░░░░░░░░░░░░░` | 19/95 (20.0%) | 19/99 (19.2%) | 0/19/0/0/76 |
| `CCAA_MADRID` | `es-md/c3/BOCM-m-2010-90068.md` | 94 | 7 | 87 | `█████████░░░░░░░░░░░` | 39/87 (44.8%) | 39/94 (41.5%) | 0/39/0/0/48 |
| `CCAA_MURCIA` | `es-mc/a5/BOE-A-2011-10542.md` | 33 | 3 | 30 | `██████░░░░░░░░░░░░░░` | 9/30 (30.0%) | 9/33 (27.3%) | 0/9/0/0/21 |
| `CCAA_NAVARRA` | `es-nc/4c/BON-n-2008-90013.md` | 202 | 6 | 196 | `████████░░░░░░░░░░░░` | 81/196 (41.3%) | 81/202 (40.1%) | 0/81/0/0/115 |
| `CODIGO_CIVIL` | `es/df/BOE-A-1889-4763.md` | 1997 | 83 | 1914 | `█░░░░░░░░░░░░░░░░░░░` | 2/1914 (0.1%) | 2/1997 (0.1%) | 0/2/0/0/1912 |
| `IP_19_1991` | `es/48/BOE-A-1991-14392.md` | 47 | 3 | 44 | `███████████████░░░░░` | 34/44 (77.3%) | 34/47 (72.3%) | 0/34/0/0/10 |
| `ISD_29_1987` | `es/cc/BOE-A-1987-28141.md` | 53 | 6 | 47 | `█████░░░░░░░░░░░░░░░` | 11/47 (23.4%) | 11/53 (20.8%) | 0/11/0/0/36 |
| `ITPAJD_1_1993` | `es/d1/BOE-A-1993-25359.md` | 75 | 5 | 70 | `██░░░░░░░░░░░░░░░░░░` | 6/70 (8.6%) | 6/75 (8.0%) | 0/6/0/0/64 |
| `ITSGF_38_2022` | `es/08/BOE-A-2022-22684.md` | 21 | 9 | 12 | `██░░░░░░░░░░░░░░░░░░` | 1/12 (8.3%) | 1/21 (4.8%) | 0/1/0/0/11 |
| `LETA_20_2007` | `es/cf/BOE-A-2007-13409.md` | 76 | 20 | 56 | `█░░░░░░░░░░░░░░░░░░░` | 1/56 (1.8%) | 1/76 (1.3%) | 0/1/0/0/55 |
| `LEY_16_1985_PATRIMONIO_HISTORICO` | `es/ad/BOE-A-1985-12534.md` | 101 | 4 | 97 | `░░░░░░░░░░░░░░░░░░░░` | 0/97 (0.0%) | 0/101 (0.0%) | 0/0/0/0/97 |
| `LEY_22_2009_FINANCIACION_CCAA` | `es/e8/BOE-A-2009-20375.md` | 91 | 6 | 85 | `█░░░░░░░░░░░░░░░░░░░` | 1/85 (1.2%) | 1/91 (1.1%) | 0/1/0/0/84 |
| `LEY_2_1994` | `es/75/BOE-A-1994-7556.md` | 15 | 1 | 14 | `░░░░░░░░░░░░░░░░░░░░` | 0/14 (0.0%) | 0/15 (0.0%) | 0/0/0/0/14 |
| `LEY_31_2022_IPREM` | `es/55/BOE-A-2022-22128.md` | 298 | 40 | 258 | `░░░░░░░░░░░░░░░░░░░░` | 0/258 (0.0%) | 0/298 (0.0%) | 0/0/0/0/258 |
| `LEY_49_2002_MECENAZGO` | `es/e7/BOE-A-2002-25039.md` | 54 | 4 | 50 | `░░░░░░░░░░░░░░░░░░░░` | 0/50 (0.0%) | 0/54 (0.0%) | 0/0/0/0/50 |
| `LGSS_8_2015` | `es/e8/BOE-A-2015-11724.md` | 513 | 18 | 495 | `█░░░░░░░░░░░░░░░░░░░` | 6/495 (1.2%) | 6/513 (1.2%) | 0/6/0/0/489 |
| `LGT_58_2003` | `es/62/BOE-A-2003-23186.md` | 335 | 18 | 317 | `█░░░░░░░░░░░░░░░░░░░` | 20/317 (6.3%) | 20/335 (6.0%) | 0/20/0/0/297 |
| `LIRPF_35_2006` | `es/7f/BOE-A-2006-20764.md` | 227 | 25 | 202 | `█████████░░░░░░░░░░░` | 86/202 (42.6%) | 86/227 (37.9%) | 0/86/0/0/116 |
| `LIS_27_2014` | `es/8b/BOE-A-2014-12328.md` | 213 | 16 | 197 | `█░░░░░░░░░░░░░░░░░░░` | 14/197 (7.1%) | 14/213 (6.6%) | 10/4/0/0/183 |
| `LIVA_37_1992` | `es/e6/BOE-A-1992-28740.md` | 242 | 12 | 230 | `████░░░░░░░░░░░░░░░░` | 45/230 (19.6%) | 45/242 (18.6%) | 27/18/0/0/185 |
| `LSC_1_2010` | `es/da/BOE-A-2010-10544.md` | 628 | 25 | 603 | `█░░░░░░░░░░░░░░░░░░░` | 16/603 (2.7%) | 16/628 (2.5%) | 0/16/0/0/587 |
| `ORDEN_HFP_792_2023_DIETAS` | `es/aa/BOE-A-2023-16461.md` | 2 | 1 | 1 | `░░░░░░░░░░░░░░░░░░░░` | 0/1 (0.0%) | 0/2 (0.0%) | 0/0/0/0/1 |
| `ORDEN_HFP_793_2023_VEHICULO` | `es/55/BOE-A-2023-16462.md` | 3 | 2 | 1 | `░░░░░░░░░░░░░░░░░░░░` | 0/1 (0.0%) | 0/3 (0.0%) | 0/0/0/0/1 |
| `RDL_13_2022_COTIZACION_AUTONOMOS` | `es/71/BOE-A-2022-12482.md` | 29 | 6 | 23 | `█░░░░░░░░░░░░░░░░░░░` | 1/23 (4.3%) | 1/29 (3.4%) | 0/1/0/0/22 |
| `RDL_1_2002_PLANES_PENSIONES` | `es/b9/BOE-A-2002-24252.md` | 119 | 6 | 113 | `░░░░░░░░░░░░░░░░░░░░` | 0/113 (0.0%) | 0/119 (0.0%) | 0/0/0/0/113 |
| `RGAT_1065_2007` | `es/97/BOE-A-2007-15984.md` | 264 | 7 | 257 | `░░░░░░░░░░░░░░░░░░░░` | 0/257 (0.0%) | 0/264 (0.0%) | 0/0/0/0/257 |
| `RGR_939_2005` | `es/aa/BOE-A-2005-14803.md` | 147 | 4 | 143 | `░░░░░░░░░░░░░░░░░░░░` | 0/143 (0.0%) | 0/147 (0.0%) | 0/0/0/0/143 |
| `RIRPF_439_2007` | `es/34/BOE-A-2007-6820.md` | 166 | 8 | 158 | `█████████████░░░░░░░` | 99/158 (62.7%) | 99/166 (59.6%) | 0/99/0/0/59 |
| `RISD_1629_1991` | `es/53/BOE-A-1991-27678.md` | 12 | 0 | 12 | `░░░░░░░░░░░░░░░░░░░░` | 0/12 (0.0%) | 0/12 (0.0%) | 0/0/0/0/12 |
| `RIVA_1624_1992` | `es/8a/BOE-A-1992-28925.md` | 145 | 11 | 134 | `█░░░░░░░░░░░░░░░░░░░` | 1/134 (0.7%) | 1/145 (0.7%) | 1/0/0/0/133 |
| `TRLRHL_2_2004` | `es/0f/BOE-A-2004-4214.md` | 273 | 8 | 265 | `█░░░░░░░░░░░░░░░░░░░` | 3/265 (1.1%) | 3/273 (1.1%) | 0/3/0/0/262 |

### Progreso por comunidad autónoma (CCAA)

| CCAA | Norma | Módulos (barra) | Módulos verif. / total | Preceptos norma (barra comp.) | Verif. / Comp. |
| :--- | :--- | :--- | ---: | :--- | ---: |
| `alava` | `CCAA_ALAVA` | `████████████████████` | 12/12 (100.0%) | *sin índice Markdown (`foral_official_pdf`)* | n/d |
| `andalucia` | `CCAA_ANDALUCIA` | `████████████████████` | 27/27 (100.0%) | `████████░░░░░░░░░░░░` | 36/91 (39.6%) |
| `aragon` | `CCAA_ARAGON` | `████████████████████` | 32/32 (100.0%) | `█████████░░░░░░░░░░░` | 49/108 (45.4%) |
| `asturias` | `CCAA_ASTURIAS` | `████████████████████` | 31/31 (100.0%) | `███████████░░░░░░░░░` | 49/91 (53.8%) |
| `bizkaia` | `CCAA_BIZKAIA` | `████████████████████` | 29/29 (100.0%) | *sin índice Markdown (`foral_official_pdf`)* | n/d |
| `canarias` | `CCAA_CANARIAS` | `████████████████████` | 34/34 (100.0%) | `█████████████░░░░░░░` | 60/91 (65.9%) |
| `cantabria` | `CCAA_CANTABRIA` | `████████████████████` | 23/23 (100.0%) | `██████░░░░░░░░░░░░░░` | 9/31 (29.0%) |
| `castilla_la_mancha` | `CCAA_CASTILLA_LA_MANCHA` | `████████████████████` | 19/19 (100.0%) | `█████████████░░░░░░░` | 34/51 (66.7%) |
| `castilla_y_leon` | `CCAA_CASTILLA_Y_LEON` | `████████████████████` | 24/24 (100.0%) | `████████░░░░░░░░░░░░` | 25/65 (38.5%) |
| `cataluna` | `CCAA_CATALUNA` | `████████████████████` | 52/52 (100.0%) | `███████████░░░░░░░░░` | 93/162 (57.4%) |
| `comunitat_valenciana` | `CCAA_COMUNITAT_VALENCIANA` | `████████████████████` | 40/40 (100.0%) | `██████░░░░░░░░░░░░░░` | 14/44 (31.8%) |
| `extremadura` | `CCAA_EXTREMADURA` | `████████████████████` | 30/30 (100.0%) | `████████░░░░░░░░░░░░` | 51/121 (42.1%) |
| `galicia` | `CCAA_GALICIA` | `████████████████████` | 32/32 (100.0%) | `████░░░░░░░░░░░░░░░░` | 10/49 (20.4%) |
| `illes_balears` | `CCAA_ILLES_BALEARS` | `████████████████████` | 42/42 (100.0%) | `███████████░░░░░░░░░` | 81/149 (54.4%) |
| `la_rioja` | `CCAA_LA_RIOJA` | `████████████████████` | 24/24 (100.0%) | `████░░░░░░░░░░░░░░░░` | 19/95 (20.0%) |
| `madrid` | `CCAA_MADRID` | `████████████████████` | 32/32 (100.0%) | `█████████░░░░░░░░░░░` | 39/87 (44.8%) |
| `murcia` | `CCAA_MURCIA` | `████████████████████` | 25/25 (100.0%) | `██████░░░░░░░░░░░░░░` | 9/30 (30.0%) |
| `navarra` | `CCAA_NAVARRA` | `████████████████████` | 45/45 (100.0%) | `████████░░░░░░░░░░░░` | 81/196 (41.3%) |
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

## Oleada 1 — módulos esqueleto (tickets de `contracts/irpf_estatal.json`)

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
| W2-CV-24 | `Valencia_tax_liability` | `src/ccaa/2026/comunitat_valenciana/valencia_tax_liability.catala_en.md` | `auditado` |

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
| W2-IB-03 | `BalearicIslands_home_sustainability_and_mortgage_deductions` | `src/ccaa/2026/illes_balears/balearicislands_home_sustainability_and_mortgage_deductions.catala_en.md` | `auditado` |
| W2-IB-04 | `BalearicIslands_rent_deductions` | `src/ccaa/2026/illes_balears/balearicislands_rent_deductions.catala_en.md` | `auditado` |
| W2-IB-05 | `BalearicIslands_landlord_and_occupied_home_deductions` | `src/ccaa/2026/illes_balears/balearicislands_landlord_and_occupied_home_deductions.catala_en.md` | `auditado` |
| W2-IB-06 | `BalearicIslands_subsidy_average_rate_deductions` | `src/ccaa/2026/illes_balears/balearicislands_subsidy_average_rate_deductions.catala_en.md` | `auditado` |
| W2-IB-07 | `BalearicIslands_education_deductions` | `src/ccaa/2026/illes_balears/balearicislands_education_deductions.catala_en.md` | `auditado` |
| W2-IB-08 | `BalearicIslands_cultural_and_research_donations_deductions` | `src/ccaa/2026/illes_balears/balearicislands_cultural_and_research_donations_deductions.catala_en.md` | `auditado` |
| W2-IB-09 | `BalearicIslands_language_and_third_sector_donations_deductions` | `src/ccaa/2026/illes_balears/balearicislands_language_and_third_sector_donations_deductions.catala_en.md` | `auditado` |
| W2-IB-10 | `BalearicIslands_disability_and_ela_deductions` | `src/ccaa/2026/illes_balears/balearicislands_disability_and_ela_deductions.catala_en.md` | `auditado` |
| W2-IB-11 | `BalearicIslands_care_deductions` | `src/ccaa/2026/illes_balears/balearicislands_care_deductions.catala_en.md` | `auditado` |
| W2-IB-12 | `BalearicIslands_birth_and_adoption_deductions` | `src/ccaa/2026/illes_balears/balearicislands_birth_and_adoption_deductions.catala_en.md` | `auditado` |
| W2-IB-13 | `BalearicIslands_company_investment_deduction` | `src/ccaa/2026/illes_balears/balearicislands_company_investment_deduction.catala_en.md` | `auditado` |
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
| W2-LR-01 | `LaRioja_scale` | `src/ccaa/2026/la_rioja/larioja_scale.catala_en.md` | `auditado` |
| W2-LR-02 | `LaRioja_minimum` | `src/ccaa/2026/la_rioja/larioja_minimum.catala_en.md` | `auditado` |
| W2-LR-03 | `LaRioja_deduction_limits` | `src/ccaa/2026/la_rioja/larioja_deduction_limits.catala_en.md` | `auditado` |
| W2-LR-04 | `LaRioja_birth_and_adoption_deduction` | `src/ccaa/2026/la_rioja/larioja_birth_and_adoption_deduction.catala_en.md` | `auditado` |
| W2-LR-05 | `LaRioja_small_municipality_home_deduction` | `src/ccaa/2026/la_rioja/larioja_small_municipality_home_deduction.catala_en.md` | `auditado` |
| W2-LR-06 | `LaRioja_childcare_deductions` | `src/ccaa/2026/la_rioja/larioja_childcare_deductions.catala_en.md` | `auditado` |
| W2-LR-07 | `LaRioja_foster_care_deduction` | `src/ccaa/2026/la_rioja/larioja_foster_care_deduction.catala_en.md` | `auditado` |
| W2-LR-08 | `LaRioja_vehicle_deductions` | `src/ccaa/2026/la_rioja/larioja_vehicle_deductions.catala_en.md` | `auditado` |
| W2-LR-09 | `LaRioja_emancipated_young_deductions` | `src/ccaa/2026/la_rioja/larioja_emancipated_young_deductions.catala_en.md` | `auditado` |
| W2-LR-10 | `LaRioja_young_home_deductions` | `src/ccaa/2026/la_rioja/larioja_young_home_deductions.catala_en.md` | `auditado` |
| W2-LR-11 | `LaRioja_patronage_and_heritage_deductions` | `src/ccaa/2026/la_rioja/larioja_patronage_and_heritage_deductions.catala_en.md` | `auditado` |
| W2-LR-12 | `LaRioja_sport_and_ela_deductions` | `src/ccaa/2026/la_rioja/larioja_sport_and_ela_deductions.catala_en.md` | `auditado` |
| W2-LR-13 | `LaRioja_agrarian_and_celiac_deductions` | `src/ccaa/2026/la_rioja/larioja_agrarian_and_celiac_deductions.catala_en.md` | `auditado` |
| W2-LR-14 | `LaRioja_transitional_home_deductions` | `src/ccaa/2026/la_rioja/larioja_transitional_home_deductions.catala_en.md` | `auditado` |
| W2-LR-15 | `LaRioja_rural_and_disability_works_deductions` | `src/ccaa/2026/la_rioja/larioja_rural_and_disability_works_deductions.catala_en.md` | `auditado` |
| W2-LR-16 | `LaRioja_tax_liability` | `src/ccaa/2026/la_rioja/larioja_tax_liability.catala_en.md` | `auditado` |

## Oleada 2C — bizkaia (régimen foral)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-BI-01 | `Bizkaia_residence` | `src/ccaa/2026/bizkaia/bizkaia_residence.catala_en.md` | `auditado` |
| W2-BI-02 | `Bizkaia_exempt_income` | `src/ccaa/2026/bizkaia/bizkaia_exempt_income.catala_en.md` | `auditado` |
| W2-BI-03 | `Bizkaia_employment_income` | `src/ccaa/2026/bizkaia/bizkaia_employment_income.catala_en.md` | `auditado` |
| W2-BI-04 | `Bizkaia_employment_net` | `src/ccaa/2026/bizkaia/bizkaia_employment_net.catala_en.md` | `auditado` |
| W2-BI-05 | `Bizkaia_business_income` | `src/ccaa/2026/bizkaia/bizkaia_business_income.catala_en.md` | `auditado` |
| W2-BI-06 | `Bizkaia_business_direct_estimation` | `src/ccaa/2026/bizkaia/bizkaia_business_direct_estimation.catala_en.md` | `auditado` |
| W2-BI-07 | `Bizkaia_real_estate_income` | `src/ccaa/2026/bizkaia/bizkaia_real_estate_income.catala_en.md` | `auditado` |
| W2-BI-08 | `Bizkaia_savings_capital_income` | `src/ccaa/2026/bizkaia/bizkaia_savings_capital_income.catala_en.md` | `auditado` |
| W2-BI-09 | `Bizkaia_capital_gains` | `src/ccaa/2026/bizkaia/bizkaia_capital_gains.catala_en.md` | `auditado` |
| W2-BI-10 | `Bizkaia_capital_gains_exemptions` | `src/ccaa/2026/bizkaia/bizkaia_capital_gains_exemptions.catala_en.md` | `auditado` |
| W2-BI-11 | `Bizkaia_benefit_in_kind` | `src/ccaa/2026/bizkaia/bizkaia_benefit_in_kind.catala_en.md` | `auditado` |
| W2-BI-12 | `Bizkaia_income_integration` | `src/ccaa/2026/bizkaia/bizkaia_income_integration.catala_en.md` | `auditado` |
| W2-BI-13 | `Bizkaia_social_security_reductions` | `src/ccaa/2026/bizkaia/bizkaia_social_security_reductions.catala_en.md` | `auditado` |
| W2-BI-14 | `Bizkaia_family_unit` | `src/ccaa/2026/bizkaia/bizkaia_family_unit.catala_en.md` | `auditado` |
| W2-BI-15 | `Bizkaia_taxable_base` | `src/ccaa/2026/bizkaia/bizkaia_taxable_base.catala_en.md` | `auditado` |
| W2-BI-16 | `Bizkaia_scale` | `src/ccaa/2026/bizkaia/bizkaia_scale.catala_en.md` | `auditado` |
| W2-BI-17 | `Bizkaia_tax_liability` | `src/ccaa/2026/bizkaia/bizkaia_tax_liability.catala_en.md` | `auditado` |
| W2-BI-18 | `Bizkaia_descendants_deduction` | `src/ccaa/2026/bizkaia/bizkaia_descendants_deduction.catala_en.md` | `auditado` |
| W2-BI-19 | `Bizkaia_ascendants_and_disability_deduction` | `src/ccaa/2026/bizkaia/bizkaia_ascendants_and_disability_deduction.catala_en.md` | `auditado` |
| W2-BI-20 | `Bizkaia_age_deduction` | `src/ccaa/2026/bizkaia/bizkaia_age_deduction.catala_en.md` | `auditado` |
| W2-BI-21 | `Bizkaia_care_deductions` | `src/ccaa/2026/bizkaia/bizkaia_care_deductions.catala_en.md` | `auditado` |
| W2-BI-22 | `Bizkaia_protected_assets_and_rent_deductions` | `src/ccaa/2026/bizkaia/bizkaia_protected_assets_and_rent_deductions.catala_en.md` | `auditado` |
| W2-BI-23 | `Bizkaia_housing_deductions` | `src/ccaa/2026/bizkaia/bizkaia_housing_deductions.catala_en.md` | `auditado` |
| W2-BI-24 | `Bizkaia_business_investment_deductions` | `src/ccaa/2026/bizkaia/bizkaia_business_investment_deductions.catala_en.md` | `auditado` |
| W2-BI-25 | `Bizkaia_social_security_deductions` | `src/ccaa/2026/bizkaia/bizkaia_social_security_deductions.catala_en.md` | `auditado` |
| W2-BI-26 | `Bizkaia_energy_and_vehicle_deductions` | `src/ccaa/2026/bizkaia/bizkaia_energy_and_vehicle_deductions.catala_en.md` | `auditado` |
| W2-BI-27 | `Bizkaia_double_taxation_and_dues_deductions` | `src/ccaa/2026/bizkaia/bizkaia_double_taxation_and_dues_deductions.catala_en.md` | `auditado` |
| W2-BI-28 | `Bizkaia_deduction_carryforward` | `src/ccaa/2026/bizkaia/bizkaia_deduction_carryforward.catala_en.md` | `auditado` |
| W2-BI-29 | `Bizkaia_settlement` | `src/ccaa/2026/bizkaia/bizkaia_settlement.catala_en.md` | `auditado` |

## Oleada 2C — navarra (régimen foral)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-NA-01 | `Navarre_taxable_event` | `src/ccaa/2026/navarra/navarre_taxable_event.catala_en.md` | `auditado` |
| W2-NA-02 | `Navarre_exempt_income` | `src/ccaa/2026/navarra/navarre_exempt_income.catala_en.md` | `auditado` |
| W2-NA-03 | `Navarre_income_estimation` | `src/ccaa/2026/navarra/navarre_income_estimation.catala_en.md` | `auditado` |
| W2-NA-04 | `Navarre_personal_scope` | `src/ccaa/2026/navarra/navarre_personal_scope.catala_en.md` | `auditado` |
| W2-NA-05 | `Navarre_tax_bases` | `src/ccaa/2026/navarra/navarre_tax_bases.catala_en.md` | `auditado` |
| W2-NA-06 | `Navarre_employment_gross` | `src/ccaa/2026/navarra/navarre_employment_gross.catala_en.md` | `auditado` |
| W2-NA-07 | `Navarre_in_kind_employment` | `src/ccaa/2026/navarra/navarre_in_kind_employment.catala_en.md` | `auditado` |
| W2-NA-08 | `Navarre_employment_net` | `src/ccaa/2026/navarra/navarre_employment_net.catala_en.md` | `auditado` |
| W2-NA-09 | `Navarre_capital_income` | `src/ccaa/2026/navarra/navarre_capital_income.catala_en.md` | `auditado` |
| W2-NA-10 | `Navarre_real_estate_income` | `src/ccaa/2026/navarra/navarre_real_estate_income.catala_en.md` | `auditado` |
| W2-NA-11 | `Navarre_movable_capital_gross` | `src/ccaa/2026/navarra/navarre_movable_capital_gross.catala_en.md` | `auditado` |
| W2-NA-12 | `Navarre_movable_capital_net` | `src/ccaa/2026/navarra/navarre_movable_capital_net.catala_en.md` | `auditado` |
| W2-NA-13 | `Navarre_income_individualization` | `src/ccaa/2026/navarra/navarre_income_individualization.catala_en.md` | `auditado` |
| W2-NA-14 | `Navarre_business_income` | `src/ccaa/2026/navarra/navarre_business_income.catala_en.md` | `auditado` |
| W2-NA-15 | `Navarre_business_estimation` | `src/ccaa/2026/navarra/navarre_business_estimation.catala_en.md` | `auditado` |
| W2-NA-16 | `Navarre_business_assets` | `src/ccaa/2026/navarra/navarre_business_assets.catala_en.md` | `auditado` |
| W2-NA-17 | `Navarre_capital_gains` | `src/ccaa/2026/navarra/navarre_capital_gains.catala_en.md` | `auditado` |
| W2-NA-18 | `Navarre_capital_gains_valuation` | `src/ccaa/2026/navarra/navarre_capital_gains_valuation.catala_en.md` | `auditado` |
| W2-NA-19 | `Navarre_capital_gains_specifics` | `src/ccaa/2026/navarra/navarre_capital_gains_specifics.catala_en.md` | `auditado` |
| W2-NA-20 | `Navarre_capital_gains_exemptions` | `src/ccaa/2026/navarra/navarre_capital_gains_exemptions.catala_en.md` | `auditado` |
| W2-NA-21 | `Navarre_attribution_regime` | `src/ccaa/2026/navarra/navarre_attribution_regime.catala_en.md` | `auditado` |
| W2-NA-22 | `Navarre_transparency` | `src/ccaa/2026/navarra/navarre_transparency.catala_en.md` | `auditado` |
| W2-NA-23 | `Navarre_collective_investment_and_image_rights` | `src/ccaa/2026/navarra/navarre_collective_investment_and_image_rights.catala_en.md` | `auditado` |
| W2-NA-24 | `Navarre_displaced_workers` | `src/ccaa/2026/navarra/navarre_displaced_workers.catala_en.md` | `auditado` |
| W2-NA-25 | `Navarre_taxable_base_reductions` | `src/ccaa/2026/navarra/navarre_taxable_base_reductions.catala_en.md` | `auditado` |
| W2-NA-26 | `Navarre_scale` | `src/ccaa/2026/navarra/navarre_scale.catala_en.md` | `auditado` |
| W2-NA-27 | `Navarre_housing_lease_deduction` | `src/ccaa/2026/navarra/navarre_housing_lease_deduction.catala_en.md` | `auditado` |
| W2-NA-28 | `Navarre_work_and_activity_deduction` | `src/ccaa/2026/navarra/navarre_work_and_activity_deduction.catala_en.md` | `auditado` |
| W2-NA-29 | `Navarre_unions_and_parties_deduction` | `src/ccaa/2026/navarra/navarre_unions_and_parties_deduction.catala_en.md` | `auditado` |
| W2-NA-30 | `Navarre_personal_and_family_minimum_deduction` | `src/ccaa/2026/navarra/navarre_personal_and_family_minimum_deduction.catala_en.md` | `auditado` |
| W2-NA-31 | `Navarre_care_deduction` | `src/ccaa/2026/navarra/navarre_care_deduction.catala_en.md` | `auditado` |
| W2-NA-32 | `Navarre_employee_shareholding_deduction` | `src/ccaa/2026/navarra/navarre_employee_shareholding_deduction.catala_en.md` | `auditado` |
| W2-NA-33 | `Navarre_energy_investment_deductions` | `src/ccaa/2026/navarra/navarre_energy_investment_deductions.catala_en.md` | `auditado` |
| W2-NA-34 | `Navarre_energy_efficiency_deduction` | `src/ccaa/2026/navarra/navarre_energy_efficiency_deduction.catala_en.md` | `auditado` |
| W2-NA-35 | `Navarre_primary_residence_investment_deduction` | `src/ccaa/2026/navarra/navarre_primary_residence_investment_deduction.catala_en.md` | `auditado` |
| W2-NA-36 | `Navarre_assisted_relative_deduction` | `src/ccaa/2026/navarra/navarre_assisted_relative_deduction.catala_en.md` | `auditado` |
| W2-NA-37 | `Navarre_deductions_limits` | `src/ccaa/2026/navarra/navarre_deductions_limits.catala_en.md` | `auditado` |
| W2-NA-38 | `Navarre_tax_liability` | `src/ccaa/2026/navarra/navarre_tax_liability.catala_en.md` | `auditado` |
| W2-NA-39 | `Navarre_double_taxation_deduction` | `src/ccaa/2026/navarra/navarre_double_taxation_deduction.catala_en.md` | `auditado` |
| W2-NA-40 | `Navarre_pension_deductions` | `src/ccaa/2026/navarra/navarre_pension_deductions.catala_en.md` | `auditado` |
| W2-NA-41 | `Navarre_energy_and_birth_deductions` | `src/ccaa/2026/navarra/navarre_energy_and_birth_deductions.catala_en.md` | `auditado` |
| W2-NA-42 | `Navarre_housing_access_deductions` | `src/ccaa/2026/navarra/navarre_housing_access_deductions.catala_en.md` | `auditado` |
| W2-NA-43 | `Navarre_family_unit` | `src/ccaa/2026/navarra/navarre_family_unit.catala_en.md` | `auditado` |
| W2-NA-44 | `Navarre_joint_filing` | `src/ccaa/2026/navarra/navarre_joint_filing.catala_en.md` | `auditado` |
| W2-NA-45 | `Navarre_tax_period_and_imputation` | `src/ccaa/2026/navarra/navarre_tax_period_and_imputation.catala_en.md` | `auditado` |

## Oleada 4B — Impuesto sobre Sociedades

La validación de W4-IS-08 cubre los pagos del art. 40.2 de la SL M publicados en el
[Manual de Sociedades 2025, cap. 15](https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/manual-sociedades-2025/capitulo-15-pago-fraccionado-is-2026/pago-fraccionado-is-2026/calculo-importe-pago-fraccionado/a-calculo-pago-fraccionado-modalidad-lis.html).
En [los tres pagos](../tests/golden_aeat/lis_official/cases.json) se observan la base [01] y
el ingreso [03] con diferencia de 0,00 €. Abril y octubre tienen bases distintas. Diciembre repite
octubre. El pago sobre la base del período (art. 40.3) solo cuenta con un supuesto propio.
El [contraste](../tests/engine/test_golden_lis_official.py) y el
[fuzzing](../tests/fuzzing/test_lis_instalment_payment.py) se ejecutan por separado.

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
| W4-IS-01 | `Lis_value_corrections` | `src/lis/2026/lis_value_corrections.catala_en.md` | `validado_aeat` |
| W4-IS-02 | `Lis_provisions` | `src/lis/2026/lis_provisions.catala_en.md` | `auditado` |
| W4-IS-03 | `Lis_non_deductible_expenses` | `src/lis/2026/lis_non_deductible_expenses.catala_en.md` | `auditado` |
| W4-IS-04 | `Lis_related_party_transactions` | `src/lis/2026/lis_related_party_transactions.catala_en.md` | `validado_aeat` |
| W4-IS-05 | `Lis_loss_offset` | `src/lis/2026/lis_loss_offset.catala_en.md` | `validado_aeat` |
| W4-IS-06 | `Lis_tax_rate` | `src/lis/2026/lis_tax_rate.catala_en.md` | `validado_aeat` |
| W4-IS-07 | `Lis_taxable_base` | `src/lis/2026/lis_taxable_base.catala_en.md` | `validado_aeat` |
| W4-IS-08 | `Lis_instalment_payment` | `src/lis/2026/lis_instalment_payment.catala_en.md` | `validado_aeat` |
| W4-IS-09 | `Lis_accounting_policy_change` | `src/lis/2026/lis_accounting_policy_change.catala_en.md` | `auditado` |
| W4-IS-10 | `Lis_deferred_price_open_interpretations` | `src/lis/2026/lis_deferred_price_open_interpretations.catala_en.md` | `auditado` |
| W4-IS-11 | `Lis_non_deductible_expense_reversal` | `src/lis/2026/lis_non_deductible_expense_reversal.catala_en.md` | `auditado` |
| — (adaptador) | `Lis_gross_tax` | `src/lis/2026/lis_gross_tax.catala_en.md` | `auditado` |
| — (adaptador, art. 30.2) | `Lis_net_tax` | `src/lis/2026/lis_net_tax.catala_en.md` | `auditado` |

## Oleada 5B — Impuesto sobre Sucesiones y Donaciones, solo donaciones

Los once módulos están congelados en `docs/wave5_backlog/isd_donaciones.json` (spec del Planner, huella `97dba0f7963e978285513dcc421084ed964e98ad4b3a570e542169cd7a58e89b` de la recongelación del ADR 024, con la recongelación de `W5-ISD-02` del ADR 042) y las decisiones de modelado en `docs/ADR/012-dudas-planner-isd-donaciones.md`, `docs/ADR/024-dudas-oracle-isd-donaciones.md` y `docs/ADR/042-recongelado-isd-02-ga-01-y-base-no-sujeta.md`. Los once ficheros existen en `src/` y están cableados en los targets `isd_2026` y `ccaa_2026` de `clerk.toml`, junto con el adaptador de liquidación ordinaria `Galicia_isd_ordinary_liquidation`. La evidencia ejecutada de cada fila y el motivo de lo que sigue `pendiente` están en `docs/AUDIT_W5_ISD_2026-12-15.md` y, para la entrega ordinaria de ISD-02 y GA-01, en `docs/AUDIT_W5_ISD_PAZOS_2026-12-15.md`.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W5-ISD-01 | `Isd_transfer_and_taxable_event` | `src/isd/2026/isd_transfer_and_taxable_event.catala_en.md` | `auditado` |
| W5-ISD-02 | `Isd_donation_taxpayer` | `src/isd/2026/isd_donation_taxpayer.catala_en.md` | `auditado` |
| W5-ISD-03 | `Isd_donation_taxable_base` | `src/isd/2026/isd_donation_taxable_base.catala_en.md` | `auditado` |
| W5-ISD-04 | `Isd_donation_reductions` | `src/isd/2026/isd_donation_reductions.catala_en.md` | `auditado` |
| W5-ISD-05 | `Isd_state_tariff_and_tax` | `src/isd/2026/isd_state_tariff_and_tax.catala_en.md` | `auditado` |
| W5-ISD-GA-01 | `Galicia_isd_donation_reduction_rules` | `src/ccaa/2026/galicia/galicia_isd_donation_reduction_rules.catala_en.md` | `auditado` |
| W5-ISD-GA-02 | `Galicia_isd_home_and_family_business_reductions` | `src/ccaa/2026/galicia/galicia_isd_home_and_family_business_reductions.catala_en.md` | `auditado` |
| W5-ISD-GA-03 | `Galicia_isd_agrarian_and_forest_reductions` | `src/ccaa/2026/galicia/galicia_isd_agrarian_and_forest_reductions.catala_en.md` | `auditado` |
| W5-ISD-GA-04 | `Galicia_isd_new_business_and_fire_reductions` | `src/ccaa/2026/galicia/galicia_isd_new_business_and_fire_reductions.catala_en.md` | `auditado` |
| W5-ISD-GA-05 | `Galicia_isd_tariff` | `src/ccaa/2026/galicia/galicia_isd_tariff.catala_en.md` | `auditado` |
| W5-ISD-GA-06 | `Galicia_isd_multiplier_coefficient` | `src/ccaa/2026/galicia/galicia_isd_multiplier_coefficient.catala_en.md` | `auditado` |
| — (adaptador) | `Galicia_isd_ordinary_liquidation` | `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md` | `auditado` |

## Oleada 7 — Sucesiones (mortis causa y pacto de mejora gallego), ITPAJD y Plusvalía Municipal (IIVTNU)

Congelados en `docs/wave7_backlog/{isd_sucesiones,itpajd,iivtnu}.json` y arbitrados en `docs/ADR/079-planner-sucesiones-itpajd-iivtnu.md`.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W7-SUC-01 | `Isd_inheritance_taxable_base` | `src/isd/2026/isd_inheritance_taxable_base.catala_en.md` | `auditado` |
| W7-SUC-02 | `Isd_inheritance_reductions` | `src/isd/2026/isd_inheritance_reductions.catala_en.md` | `auditado` |
| W7-SUC-03 | `Galicia_isd_inheritance_liquidation` | `src/ccaa/2026/galicia/galicia_isd_inheritance_liquidation.catala_en.md` | `auditado` |
| W7-ITP-01 | `Itpajd_onerous_transfer` | `src/itpajd/2026/itpajd_onerous_transfer.catala_en.md` | `auditado` |
| W7-ITP-02 | `Itpajd_notarial_and_corporate_duties` | `src/itpajd/2026/itpajd_notarial_and_corporate_duties.catala_en.md` | `auditado` |
| W7-PLV-01 | `Iivtnu_real_increase` | `src/iivtnu/2026/iivtnu_real_increase.catala_en.md` | `auditado` |
| W7-PLV-02 | `Iivtnu_objective_base_and_tax` | `src/iivtnu/2026/iivtnu_objective_base_and_tax.catala_en.md` | `auditado` |

## Oleada 7B — Impuesto sobre el Patrimonio autonómico (15/15 CCAA de régimen común)

Congelados en `docs/wave7_backlog/ip_autonomico.json` y arbitrados en `docs/ADR/080-planner-ip-autonomico-y-forales-vi-ss.md`.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W7-IPC-01 | `Ip_andalucia` | `src/ip/2026/ip_andalucia.catala_en.md` | `auditado` |
| W7-IPC-02 | `Ip_aragon` | `src/ip/2026/ip_aragon.catala_en.md` | `auditado` |
| W7-IPC-03 | `Ip_asturias` | `src/ip/2026/ip_asturias.catala_en.md` | `auditado` |
| W7-IPC-04 | `Ip_illes_balears` | `src/ip/2026/ip_illes_balears.catala_en.md` | `auditado` |
| W7-IPC-05 | `Ip_canarias` | `src/ip/2026/ip_canarias.catala_en.md` | `auditado` |
| W7-IPC-06 | `Ip_cantabria` | `src/ip/2026/ip_cantabria.catala_en.md` | `auditado` |
| W7-IPC-07 | `Ip_castilla_la_mancha` | `src/ip/2026/ip_castilla_la_mancha.catala_en.md` | `auditado` |
| W7-IPC-08 | `Ip_castilla_y_leon` | `src/ip/2026/ip_castilla_y_leon.catala_en.md` | `auditado` |
| W7-IPC-09 | `Ip_cataluna` | `src/ip/2026/ip_cataluna.catala_en.md` | `auditado` |
| W7-IPC-10 | `Ip_comunitat_valenciana` | `src/ip/2026/ip_comunitat_valenciana.catala_en.md` | `auditado` |
| W7-IPC-11 | `Ip_extremadura` | `src/ip/2026/ip_extremadura.catala_en.md` | `auditado` |
| W7-IPC-12 | `Ip_galicia` | `src/ip/2026/ip_galicia.catala_en.md` | `auditado` |
| W7-IPC-13 | `Ip_la_rioja` | `src/ip/2026/ip_la_rioja.catala_en.md` | `auditado` |
| W7-IPC-14 | `Ip_madrid` | `src/ip/2026/ip_madrid.catala_en.md` | `auditado` |
| W7-IPC-15 | `Ip_murcia` | `src/ip/2026/ip_murcia.catala_en.md` | `auditado` |
| W7-IPC-16 | `Ip_cantabria_bonuses` | `src/ip/2026/ip_cantabria_bonuses.catala_en.md` | `auditado` |
| W7-IPC-17 | `Ip_cataluna_bonuses` | `src/ip/2026/ip_cataluna_bonuses.catala_en.md` | `auditado` |

## Oleada 8 — Impuesto sobre Sucesiones y Donaciones autonómico (13 CCAA restantes de régimen común)

Los 174 módulos de las 13 comunidades autónomas restantes (Tanda 1: Murcia, Cantabria, Castilla-La Mancha y Comunitat Valenciana, `ADR 082`; Tanda 2: Andalucía, Asturias, Castilla y León, La Rioja y Canarias, `ADR 083`; Tanda 3: Aragón, Extremadura, Illes Balears y Cataluña, `ADR 084`) están congelados en `docs/wave8_backlog/`, implementados, cruzados en OCaml/Python/C contra Oracle ciego y aprobados por el Blind Auditor (`174/174 auditado`).

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W8-MU-01 | `Isd_murcia_relationship` | `src/ccaa/2026/murcia/isd_murcia_relationship.catala_en.md` | `auditado` |
| W8-MU-02 | `Isd_murcia_inheritance_reductions` | `src/ccaa/2026/murcia/isd_murcia_inheritance_reductions.catala_en.md` | `auditado` |
| W8-MU-03 | `Isd_murcia_donation_cash` | `src/ccaa/2026/murcia/isd_murcia_donation_cash.catala_en.md` | `auditado` |
| W8-MU-04 | `Isd_murcia_donation_reductions` | `src/ccaa/2026/murcia/isd_murcia_donation_reductions.catala_en.md` | `auditado` |
| W8-MU-05 | `Isd_murcia_tariff` | `src/ccaa/2026/murcia/isd_murcia_tariff.catala_en.md` | `auditado` |
| W8-MU-06 | `Isd_murcia_inheritance_bonus` | `src/ccaa/2026/murcia/isd_murcia_inheritance_bonus.catala_en.md` | `auditado` |
| W8-MU-07 | `Isd_murcia_donation_bonus` | `src/ccaa/2026/murcia/isd_murcia_donation_bonus.catala_en.md` | `auditado` |
| W8-CB-01 | `Isd_cantabria_relationship` | `src/ccaa/2026/cantabria/isd_cantabria_relationship.catala_en.md` | `auditado` |
| W8-CB-02 | `Isd_cantabria_inheritance_reductions` | `src/ccaa/2026/cantabria/isd_cantabria_inheritance_reductions.catala_en.md` | `auditado` |
| W8-CB-03 | `Isd_cantabria_donation_reductions` | `src/ccaa/2026/cantabria/isd_cantabria_donation_reductions.catala_en.md` | `auditado` |
| W8-CB-04 | `Isd_cantabria_tariff` | `src/ccaa/2026/cantabria/isd_cantabria_tariff.catala_en.md` | `auditado` |
| W8-CB-05 | `Isd_cantabria_multiplier` | `src/ccaa/2026/cantabria/isd_cantabria_multiplier.catala_en.md` | `auditado` |
| W8-CM-01 | `Isd_castilla_la_mancha_cultural_assignment` | `src/ccaa/2026/castilla_la_mancha/isd_castilla_la_mancha_cultural_assignment.catala_en.md` | `auditado` |
| W8-CM-02 | `Isd_castilla_la_mancha_inheritance_reductions` | `src/ccaa/2026/castilla_la_mancha/isd_castilla_la_mancha_inheritance_reductions.catala_en.md` | `auditado` |
| W8-CM-03 | `Isd_castilla_la_mancha_donation_reductions` | `src/ccaa/2026/castilla_la_mancha/isd_castilla_la_mancha_donation_reductions.catala_en.md` | `auditado` |
| W8-CM-04 | `Isd_castilla_la_mancha_inheritance_bonus` | `src/ccaa/2026/castilla_la_mancha/isd_castilla_la_mancha_inheritance_bonus.catala_en.md` | `auditado` |
| W8-CM-05 | `Isd_castilla_la_mancha_donation_bonus` | `src/ccaa/2026/castilla_la_mancha/isd_castilla_la_mancha_donation_bonus.catala_en.md` | `auditado` |
| W8-CV-01 | `Isd_comunitat_valenciana_filing_and_relationship` | `src/ccaa/2026/comunitat_valenciana/isd_comunitat_valenciana_filing_and_relationship.catala_en.md` | `auditado` |
| W8-CV-02 | `Isd_comunitat_valenciana_donation_documents` | `src/ccaa/2026/comunitat_valenciana/isd_comunitat_valenciana_donation_documents.catala_en.md` | `auditado` |
| W8-CV-03 | `Isd_comunitat_valenciana_inheritance_business` | `src/ccaa/2026/comunitat_valenciana/isd_comunitat_valenciana_inheritance_business.catala_en.md` | `auditado` |
| W8-CV-04 | `Isd_comunitat_valenciana_donation_business` | `src/ccaa/2026/comunitat_valenciana/isd_comunitat_valenciana_donation_business.catala_en.md` | `auditado` |
| W8-CV-05 | `Isd_comunitat_valenciana_inheritance_reductions` | `src/ccaa/2026/comunitat_valenciana/isd_comunitat_valenciana_inheritance_reductions.catala_en.md` | `auditado` |
| W8-CV-06 | `Isd_comunitat_valenciana_donation_reductions` | `src/ccaa/2026/comunitat_valenciana/isd_comunitat_valenciana_donation_reductions.catala_en.md` | `auditado` |
| W8-CV-07 | `Isd_comunitat_valenciana_tariff` | `src/ccaa/2026/comunitat_valenciana/isd_comunitat_valenciana_tariff.catala_en.md` | `auditado` |
| W8-CV-08 | `Isd_comunitat_valenciana_multiplier` | `src/ccaa/2026/comunitat_valenciana/isd_comunitat_valenciana_multiplier.catala_en.md` | `auditado` |
| W8-CV-09 | `Isd_comunitat_valenciana_inheritance_bonus` | `src/ccaa/2026/comunitat_valenciana/isd_comunitat_valenciana_inheritance_bonus.catala_en.md` | `auditado` |
| W8-CV-10 | `Isd_comunitat_valenciana_donation_bonus` | `src/ccaa/2026/comunitat_valenciana/isd_comunitat_valenciana_donation_bonus.catala_en.md` | `auditado` |
| W8-AN-01 | `Isd_andalucia_relationship` | `src/ccaa/2026/andalucia/isd_andalucia_relationship.catala_en.md` | `auditado` |
| W8-AN-02 | `Isd_andalucia_inheritance_personal` | `src/ccaa/2026/andalucia/isd_andalucia_inheritance_personal.catala_en.md` | `auditado` |
| W8-AN-03 | `Isd_andalucia_inheritance_business` | `src/ccaa/2026/andalucia/isd_andalucia_inheritance_business.catala_en.md` | `auditado` |
| W8-AN-04 | `Isd_andalucia_donation_home` | `src/ccaa/2026/andalucia/isd_andalucia_donation_home.catala_en.md` | `auditado` |
| W8-AN-05 | `Isd_andalucia_donation_startup` | `src/ccaa/2026/andalucia/isd_andalucia_donation_startup.catala_en.md` | `auditado` |
| W8-AN-06 | `Isd_andalucia_donation_business` | `src/ccaa/2026/andalucia/isd_andalucia_donation_business.catala_en.md` | `auditado` |
| W8-AN-07 | `Isd_andalucia_tariff` | `src/ccaa/2026/andalucia/isd_andalucia_tariff.catala_en.md` | `auditado` |
| W8-AN-08 | `Isd_andalucia_inheritance_bonus` | `src/ccaa/2026/andalucia/isd_andalucia_inheritance_bonus.catala_en.md` | `auditado` |
| W8-AN-09 | `Isd_andalucia_donation_bonus` | `src/ccaa/2026/andalucia/isd_andalucia_donation_bonus.catala_en.md` | `auditado` |
| W8-AS-01 | `Isd_asturias_relationship` | `src/ccaa/2026/asturias/isd_asturias_relationship.catala_en.md` | `auditado` |
| W8-AS-02 | `Isd_asturias_inheritance_personal` | `src/ccaa/2026/asturias/isd_asturias_inheritance_personal.catala_en.md` | `auditado` |
| W8-AS-03 | `Isd_asturias_inheritance_business` | `src/ccaa/2026/asturias/isd_asturias_inheritance_business.catala_en.md` | `auditado` |
| W8-AS-04 | `Isd_asturias_inheritance_farm` | `src/ccaa/2026/asturias/isd_asturias_inheritance_farm.catala_en.md` | `auditado` |
| W8-AS-05 | `Isd_asturias_inheritance_startup` | `src/ccaa/2026/asturias/isd_asturias_inheritance_startup.catala_en.md` | `auditado` |
| W8-AS-06 | `Isd_asturias_donation_business` | `src/ccaa/2026/asturias/isd_asturias_donation_business.catala_en.md` | `auditado` |
| W8-AS-07 | `Isd_asturias_donation_farm` | `src/ccaa/2026/asturias/isd_asturias_donation_farm.catala_en.md` | `auditado` |
| W8-AS-08 | `Isd_asturias_donation_startup` | `src/ccaa/2026/asturias/isd_asturias_donation_startup.catala_en.md` | `auditado` |
| W8-AS-09 | `Isd_asturias_donation_home` | `src/ccaa/2026/asturias/isd_asturias_donation_home.catala_en.md` | `auditado` |
| W8-AS-10 | `Isd_asturias_tariff` | `src/ccaa/2026/asturias/isd_asturias_tariff.catala_en.md` | `auditado` |
| W8-AS-11 | `Isd_asturias_inheritance_bonus` | `src/ccaa/2026/asturias/isd_asturias_inheritance_bonus.catala_en.md` | `auditado` |
| W8-CL-01 | `Isd_castilla_y_leon_common` | `src/ccaa/2026/castilla_y_leon/isd_castilla_y_leon_common.catala_en.md` | `auditado` |
| W8-CL-02 | `Isd_castilla_y_leon_inheritance_assets` | `src/ccaa/2026/castilla_y_leon/isd_castilla_y_leon_inheritance_assets.catala_en.md` | `auditado` |
| W8-CL-03 | `Isd_castilla_y_leon_inheritance_business` | `src/ccaa/2026/castilla_y_leon/isd_castilla_y_leon_inheritance_business.catala_en.md` | `auditado` |
| W8-CL-04 | `Isd_castilla_y_leon_inheritance_base` | `src/ccaa/2026/castilla_y_leon/isd_castilla_y_leon_inheritance_base.catala_en.md` | `auditado` |
| W8-CL-05 | `Isd_castilla_y_leon_inheritance_bonus` | `src/ccaa/2026/castilla_y_leon/isd_castilla_y_leon_inheritance_bonus.catala_en.md` | `auditado` |
| W8-CL-06 | `Isd_castilla_y_leon_donation_protection` | `src/ccaa/2026/castilla_y_leon/isd_castilla_y_leon_donation_protection.catala_en.md` | `auditado` |
| W8-CL-07 | `Isd_castilla_y_leon_donation_home` | `src/ccaa/2026/castilla_y_leon/isd_castilla_y_leon_donation_home.catala_en.md` | `auditado` |
| W8-CL-08 | `Isd_castilla_y_leon_donation_business` | `src/ccaa/2026/castilla_y_leon/isd_castilla_y_leon_donation_business.catala_en.md` | `auditado` |
| W8-CL-09 | `Isd_castilla_y_leon_donation_bonus` | `src/ccaa/2026/castilla_y_leon/isd_castilla_y_leon_donation_bonus.catala_en.md` | `auditado` |
| W8-LR-01 | `Isd_la_rioja_relationship` | `src/ccaa/2026/la_rioja/isd_la_rioja_relationship.catala_en.md` | `auditado` |
| W8-LR-02 | `Isd_la_rioja_inheritance_assets` | `src/ccaa/2026/la_rioja/isd_la_rioja_inheritance_assets.catala_en.md` | `auditado` |
| W8-LR-03 | `Isd_la_rioja_inheritance_base` | `src/ccaa/2026/la_rioja/isd_la_rioja_inheritance_base.catala_en.md` | `auditado` |
| W8-LR-04 | `Isd_la_rioja_inheritance_credit` | `src/ccaa/2026/la_rioja/isd_la_rioja_inheritance_credit.catala_en.md` | `auditado` |
| W8-LR-05 | `Isd_la_rioja_donation_assets` | `src/ccaa/2026/la_rioja/isd_la_rioja_donation_assets.catala_en.md` | `auditado` |
| W8-LR-06 | `Isd_la_rioja_donation_choice` | `src/ccaa/2026/la_rioja/isd_la_rioja_donation_choice.catala_en.md` | `auditado` |
| W8-LR-07 | `Isd_la_rioja_micropatronage` | `src/ccaa/2026/la_rioja/isd_la_rioja_micropatronage.catala_en.md` | `auditado` |
| W8-LR-08 | `Isd_la_rioja_donation_credit` | `src/ccaa/2026/la_rioja/isd_la_rioja_donation_credit.catala_en.md` | `auditado` |
| W8-CA-01 | `Isd_canarias_common` | `src/ccaa/2026/canarias/isd_canarias_common.catala_en.md` | `auditado` |
| W8-CA-02 | `Isd_canarias_inheritance_personal` | `src/ccaa/2026/canarias/isd_canarias_inheritance_personal.catala_en.md` | `auditado` |
| W8-CA-03 | `Isd_canarias_insurance` | `src/ccaa/2026/canarias/isd_canarias_insurance.catala_en.md` | `auditado` |
| W8-CA-04 | `Isd_canarias_inheritance_business` | `src/ccaa/2026/canarias/isd_canarias_inheritance_business.catala_en.md` | `auditado` |
| W8-CA-05 | `Isd_canarias_inheritance_home` | `src/ccaa/2026/canarias/isd_canarias_inheritance_home.catala_en.md` | `auditado` |
| W8-CA-06 | `Isd_canarias_inheritance_heritage` | `src/ccaa/2026/canarias/isd_canarias_inheritance_heritage.catala_en.md` | `auditado` |
| W8-CA-07 | `Isd_canarias_successive_transfers` | `src/ccaa/2026/canarias/isd_canarias_successive_transfers.catala_en.md` | `auditado` |
| W8-CA-08 | `Isd_canarias_inheritance_base` | `src/ccaa/2026/canarias/isd_canarias_inheritance_base.catala_en.md` | `auditado` |
| W8-CA-09 | `Isd_canarias_inheritance_bonus` | `src/ccaa/2026/canarias/isd_canarias_inheritance_bonus.catala_en.md` | `auditado` |
| W8-CA-10 | `Isd_canarias_donation_business` | `src/ccaa/2026/canarias/isd_canarias_donation_business.catala_en.md` | `auditado` |
| W8-CA-11 | `Isd_canarias_donation_home` | `src/ccaa/2026/canarias/isd_canarias_donation_home.catala_en.md` | `auditado` |
| W8-CA-12 | `Isd_canarias_donation_startup` | `src/ccaa/2026/canarias/isd_canarias_donation_startup.catala_en.md` | `auditado` |
| W8-CA-13 | `Isd_canarias_donation_protected` | `src/ccaa/2026/canarias/isd_canarias_donation_protected.catala_en.md` | `auditado` |
| W8-CA-14 | `Isd_canarias_donation_choice` | `src/ccaa/2026/canarias/isd_canarias_donation_choice.catala_en.md` | `auditado` |
| W8-CA-15 | `Isd_canarias_donation_bonus` | `src/ccaa/2026/canarias/isd_canarias_donation_bonus.catala_en.md` | `auditado` |
| W8-CA-16 | `Isd_canarias_filing` | `src/ccaa/2026/canarias/isd_canarias_filing.catala_en.md` | `auditado` |
| W8-AR-01 | `Isd_aragon_election` | `src/ccaa/2026/aragon/isd_aragon_election.catala_en.md` | `auditado` |
| W8-AR-02 | `Isd_aragon_filing` | `src/ccaa/2026/aragon/isd_aragon_filing.catala_en.md` | `auditado` |
| W8-AR-03 | `Isd_aragon_breach` | `src/ccaa/2026/aragon/isd_aragon_breach.catala_en.md` | `auditado` |
| W8-AR-04 | `Isd_aragon_fiduciary` | `src/ccaa/2026/aragon/isd_aragon_fiduciary.catala_en.md` | `auditado` |
| W8-AR-05 | `Isd_aragon_inheritance_personal` | `src/ccaa/2026/aragon/isd_aragon_inheritance_personal.catala_en.md` | `auditado` |
| W8-AR-06 | `Isd_aragon_inheritance_siblings` | `src/ccaa/2026/aragon/isd_aragon_inheritance_siblings.catala_en.md` | `auditado` |
| W8-AR-07 | `Isd_aragon_share_assets` | `src/ccaa/2026/aragon/isd_aragon_share_assets.catala_en.md` | `auditado` |
| W8-AR-08 | `Isd_aragon_inheritance_business` | `src/ccaa/2026/aragon/isd_aragon_inheritance_business.catala_en.md` | `auditado` |
| W8-AR-09 | `Isd_aragon_inheritance_startup` | `src/ccaa/2026/aragon/isd_aragon_inheritance_startup.catala_en.md` | `auditado` |
| W8-AR-10 | `Isd_aragon_inheritance_home` | `src/ccaa/2026/aragon/isd_aragon_inheritance_home.catala_en.md` | `auditado` |
| W8-AR-11 | `Isd_aragon_inheritance_family` | `src/ccaa/2026/aragon/isd_aragon_inheritance_family.catala_en.md` | `auditado` |
| W8-AR-12 | `Isd_aragon_inheritance_base` | `src/ccaa/2026/aragon/isd_aragon_inheritance_base.catala_en.md` | `auditado` |
| W8-AR-13 | `Isd_aragon_inheritance_tax` | `src/ccaa/2026/aragon/isd_aragon_inheritance_tax.catala_en.md` | `auditado` |
| W8-AR-14 | `Isd_aragon_donation_business` | `src/ccaa/2026/aragon/isd_aragon_donation_business.catala_en.md` | `auditado` |
| W8-AR-15 | `Isd_aragon_donation_startup` | `src/ccaa/2026/aragon/isd_aragon_donation_startup.catala_en.md` | `auditado` |
| W8-AR-16 | `Isd_aragon_donation_family` | `src/ccaa/2026/aragon/isd_aragon_donation_family.catala_en.md` | `auditado` |
| W8-AR-17 | `Isd_aragon_donation_base` | `src/ccaa/2026/aragon/isd_aragon_donation_base.catala_en.md` | `auditado` |
| W8-AR-18 | `Isd_aragon_donation_tax` | `src/ccaa/2026/aragon/isd_aragon_donation_tax.catala_en.md` | `auditado` |
| W8-EX-01 | `Isd_extremadura_common_rules` | `src/ccaa/2026/extremadura/isd_extremadura_common_rules.catala_en.md` | `auditado` |
| W8-EX-02 | `Isd_extremadura_special_relationship` | `src/ccaa/2026/extremadura/isd_extremadura_special_relationship.catala_en.md` | `auditado` |
| W8-EX-03 | `Isd_extremadura_filing` | `src/ccaa/2026/extremadura/isd_extremadura_filing.catala_en.md` | `auditado` |
| W8-EX-04 | `Isd_extremadura_inheritance_personal` | `src/ccaa/2026/extremadura/isd_extremadura_inheritance_personal.catala_en.md` | `auditado` |
| W8-EX-05 | `Isd_extremadura_inheritance_business` | `src/ccaa/2026/extremadura/isd_extremadura_inheritance_business.catala_en.md` | `auditado` |
| W8-EX-06 | `Isd_extremadura_inheritance_base` | `src/ccaa/2026/extremadura/isd_extremadura_inheritance_base.catala_en.md` | `auditado` |
| W8-EX-07 | `Isd_extremadura_inheritance_tax` | `src/ccaa/2026/extremadura/isd_extremadura_inheritance_tax.catala_en.md` | `auditado` |
| W8-EX-08 | `Isd_extremadura_donation_home` | `src/ccaa/2026/extremadura/isd_extremadura_donation_home.catala_en.md` | `auditado` |
| W8-EX-09 | `Isd_extremadura_donation_investment` | `src/ccaa/2026/extremadura/isd_extremadura_donation_investment.catala_en.md` | `auditado` |
| W8-EX-10 | `Isd_extremadura_donation_business` | `src/ccaa/2026/extremadura/isd_extremadura_donation_business.catala_en.md` | `auditado` |
| W8-EX-11 | `Isd_extremadura_donation_farm` | `src/ccaa/2026/extremadura/isd_extremadura_donation_farm.catala_en.md` | `auditado` |
| W8-EX-12 | `Isd_extremadura_donation_sponsorship` | `src/ccaa/2026/extremadura/isd_extremadura_donation_sponsorship.catala_en.md` | `auditado` |
| W8-EX-13 | `Isd_extremadura_donation_base` | `src/ccaa/2026/extremadura/isd_extremadura_donation_base.catala_en.md` | `auditado` |
| W8-EX-14 | `Isd_extremadura_donation_tax` | `src/ccaa/2026/extremadura/isd_extremadura_donation_tax.catala_en.md` | `auditado` |
| W8-IB-01 | `Isd_illes_balears_succession_titles` | `src/ccaa/2026/illes_balears/isd_illes_balears_succession_titles.catala_en.md` | `auditado` |
| W8-IB-02 | `Isd_illes_balears_fiduciary` | `src/ccaa/2026/illes_balears/isd_illes_balears_fiduciary.catala_en.md` | `auditado` |
| W8-IB-03 | `Isd_illes_balears_partnership` | `src/ccaa/2026/illes_balears/isd_illes_balears_partnership.catala_en.md` | `auditado` |
| W8-IB-04 | `Isd_illes_balears_inheritance_personal` | `src/ccaa/2026/illes_balears/isd_illes_balears_inheritance_personal.catala_en.md` | `auditado` |
| W8-IB-05 | `Isd_illes_balears_inheritance_home` | `src/ccaa/2026/illes_balears/isd_illes_balears_inheritance_home.catala_en.md` | `auditado` |
| W8-IB-06 | `Isd_illes_balears_inheritance_business` | `src/ccaa/2026/illes_balears/isd_illes_balears_inheritance_business.catala_en.md` | `auditado` |
| W8-IB-07 | `Isd_illes_balears_inheritance_startup` | `src/ccaa/2026/illes_balears/isd_illes_balears_inheritance_startup.catala_en.md` | `auditado` |
| W8-IB-08 | `Isd_illes_balears_inheritance_heritage` | `src/ccaa/2026/illes_balears/isd_illes_balears_inheritance_heritage.catala_en.md` | `auditado` |
| W8-IB-09 | `Isd_illes_balears_inheritance_repeat` | `src/ccaa/2026/illes_balears/isd_illes_balears_inheritance_repeat.catala_en.md` | `auditado` |
| W8-IB-10 | `Isd_illes_balears_inheritance_farm` | `src/ccaa/2026/illes_balears/isd_illes_balears_inheritance_farm.catala_en.md` | `auditado` |
| W8-IB-11 | `Isd_illes_balears_inheritance_vehicle` | `src/ccaa/2026/illes_balears/isd_illes_balears_inheritance_vehicle.catala_en.md` | `auditado` |
| W8-IB-12 | `Isd_illes_balears_inheritance_base` | `src/ccaa/2026/illes_balears/isd_illes_balears_inheritance_base.catala_en.md` | `auditado` |
| W8-IB-13 | `Isd_illes_balears_inheritance_tariff` | `src/ccaa/2026/illes_balears/isd_illes_balears_inheritance_tariff.catala_en.md` | `auditado` |
| W8-IB-14 | `Isd_illes_balears_property_deed` | `src/ccaa/2026/illes_balears/isd_illes_balears_property_deed.catala_en.md` | `auditado` |
| W8-IB-15 | `Isd_illes_balears_inheritance_bonus` | `src/ccaa/2026/illes_balears/isd_illes_balears_inheritance_bonus.catala_en.md` | `auditado` |
| W8-IB-16 | `Isd_illes_balears_inheritance_tax` | `src/ccaa/2026/illes_balears/isd_illes_balears_inheritance_tax.catala_en.md` | `auditado` |
| W8-IB-17 | `Isd_illes_balears_donation_retention` | `src/ccaa/2026/illes_balears/isd_illes_balears_donation_retention.catala_en.md` | `auditado` |
| W8-IB-18 | `Isd_illes_balears_donation_business` | `src/ccaa/2026/illes_balears/isd_illes_balears_donation_business.catala_en.md` | `auditado` |
| W8-IB-19 | `Isd_illes_balears_donation_startup` | `src/ccaa/2026/illes_balears/isd_illes_balears_donation_startup.catala_en.md` | `auditado` |
| W8-IB-20 | `Isd_illes_balears_donation_partition` | `src/ccaa/2026/illes_balears/isd_illes_balears_donation_partition.catala_en.md` | `auditado` |
| W8-IB-21 | `Isd_illes_balears_donation_heritage` | `src/ccaa/2026/illes_balears/isd_illes_balears_donation_heritage.catala_en.md` | `auditado` |
| W8-IB-22 | `Isd_illes_balears_donation_farm` | `src/ccaa/2026/illes_balears/isd_illes_balears_donation_farm.catala_en.md` | `auditado` |
| W8-IB-23 | `Isd_illes_balears_donation_home` | `src/ccaa/2026/illes_balears/isd_illes_balears_donation_home.catala_en.md` | `auditado` |
| W8-IB-24 | `Isd_illes_balears_donation_base` | `src/ccaa/2026/illes_balears/isd_illes_balears_donation_base.catala_en.md` | `auditado` |
| W8-IB-25 | `Isd_illes_balears_donation_tariff` | `src/ccaa/2026/illes_balears/isd_illes_balears_donation_tariff.catala_en.md` | `auditado` |
| W8-IB-26 | `Isd_illes_balears_donation_bonus` | `src/ccaa/2026/illes_balears/isd_illes_balears_donation_bonus.catala_en.md` | `auditado` |
| W8-IB-27 | `Isd_illes_balears_donation_tax` | `src/ccaa/2026/illes_balears/isd_illes_balears_donation_tax.catala_en.md` | `auditado` |
| W8-CT-01 | `Isd_cataluna_kinship` | `src/ccaa/2026/cataluna/isd_cataluna_kinship.catala_en.md` | `auditado` |
| W8-CT-02 | `Isd_cataluna_mutual_support` | `src/ccaa/2026/cataluna/isd_cataluna_mutual_support.catala_en.md` | `auditado` |
| W8-CT-03 | `Isd_cataluna_inheritance_asset_base` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_asset_base.catala_en.md` | `auditado` |
| W8-CT-04 | `Isd_cataluna_inheritance_maintenance` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_maintenance.catala_en.md` | `auditado` |
| W8-CT-05 | `Isd_cataluna_inheritance_personal` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_personal.catala_en.md` | `auditado` |
| W8-CT-06 | `Isd_cataluna_inheritance_insurance` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_insurance.catala_en.md` | `auditado` |
| W8-CT-07 | `Isd_cataluna_business_assets` | `src/ccaa/2026/cataluna/isd_cataluna_business_assets.catala_en.md` | `auditado` |
| W8-CT-08 | `Isd_cataluna_inheritance_business` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_business.catala_en.md` | `auditado` |
| W8-CT-09 | `Isd_cataluna_investment_company` | `src/ccaa/2026/cataluna/isd_cataluna_investment_company.catala_en.md` | `auditado` |
| W8-CT-10 | `Isd_cataluna_inheritance_shares` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_shares.catala_en.md` | `auditado` |
| W8-CT-11 | `Isd_cataluna_inheritance_employee_shares` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_employee_shares.catala_en.md` | `auditado` |
| W8-CT-12 | `Isd_cataluna_inheritance_home` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_home.catala_en.md` | `auditado` |
| W8-CT-13 | `Isd_cataluna_inheritance_forest` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_forest.catala_en.md` | `auditado` |
| W8-CT-14 | `Isd_cataluna_inheritance_farm` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_farm.catala_en.md` | `auditado` |
| W8-CT-15 | `Isd_cataluna_inheritance_heritage` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_heritage.catala_en.md` | `auditado` |
| W8-CT-16 | `Isd_cataluna_inheritance_nature` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_nature.catala_en.md` | `auditado` |
| W8-CT-17 | `Isd_cataluna_inheritance_repeat` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_repeat.catala_en.md` | `auditado` |
| W8-CT-18 | `Isd_cataluna_inheritance_base` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_base.catala_en.md` | `auditado` |
| W8-CT-19 | `Isd_cataluna_inheritance_tariff` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_tariff.catala_en.md` | `auditado` |
| W8-CT-20 | `Isd_cataluna_inheritance_tax` | `src/ccaa/2026/cataluna/isd_cataluna_inheritance_tax.catala_en.md` | `auditado` |
| W8-CT-21 | `Isd_cataluna_donation_maintenance` | `src/ccaa/2026/cataluna/isd_cataluna_donation_maintenance.catala_en.md` | `auditado` |
| W8-CT-22 | `Isd_cataluna_donation_business` | `src/ccaa/2026/cataluna/isd_cataluna_donation_business.catala_en.md` | `auditado` |
| W8-CT-23 | `Isd_cataluna_donation_shares` | `src/ccaa/2026/cataluna/isd_cataluna_donation_shares.catala_en.md` | `auditado` |
| W8-CT-24 | `Isd_cataluna_donation_employee_shares` | `src/ccaa/2026/cataluna/isd_cataluna_donation_employee_shares.catala_en.md` | `auditado` |
| W8-CT-25 | `Isd_cataluna_donation_investment` | `src/ccaa/2026/cataluna/isd_cataluna_donation_investment.catala_en.md` | `auditado` |
| W8-CT-26 | `Isd_cataluna_donation_heritage` | `src/ccaa/2026/cataluna/isd_cataluna_donation_heritage.catala_en.md` | `auditado` |
| W8-CT-27 | `Isd_cataluna_donation_forest` | `src/ccaa/2026/cataluna/isd_cataluna_donation_forest.catala_en.md` | `auditado` |
| W8-CT-28 | `Isd_cataluna_donation_home` | `src/ccaa/2026/cataluna/isd_cataluna_donation_home.catala_en.md` | `auditado` |
| W8-CT-29 | `Isd_cataluna_donation_protected` | `src/ccaa/2026/cataluna/isd_cataluna_donation_protected.catala_en.md` | `auditado` |
| W8-CT-30 | `Isd_cataluna_donation_nonprofit` | `src/ccaa/2026/cataluna/isd_cataluna_donation_nonprofit.catala_en.md` | `auditado` |
| W8-CT-31 | `Isd_cataluna_donation_relocation` | `src/ccaa/2026/cataluna/isd_cataluna_donation_relocation.catala_en.md` | `auditado` |
| W8-CT-32 | `Isd_cataluna_donation_farm` | `src/ccaa/2026/cataluna/isd_cataluna_donation_farm.catala_en.md` | `auditado` |
| W8-CT-33 | `Isd_cataluna_donation_base` | `src/ccaa/2026/cataluna/isd_cataluna_donation_base.catala_en.md` | `auditado` |
| W8-CT-34 | `Isd_cataluna_donation_tariff` | `src/ccaa/2026/cataluna/isd_cataluna_donation_tariff.catala_en.md` | `auditado` |
| W8-CT-35 | `Isd_cataluna_donation_tax` | `src/ccaa/2026/cataluna/isd_cataluna_donation_tax.catala_en.md` | `auditado` |

## Oleada 2C — IRPF Foral de Álava 2026 (NF 33/2013 + NF 28/2026)

Congelados en `docs/wave2_backlog/alava.json` y arbitrados en `docs/ADR/081-planner-alava-irpf-foral.md`.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W2-VI-01 | `Alava_employment_pay` | `src/ccaa/2026/alava/alava_employment_pay.catala_en.md` | `auditado` |
| W2-VI-02 | `Alava_employment_income` | `src/ccaa/2026/alava/alava_employment_income.catala_en.md` | `auditado` |
| W2-VI-03 | `Alava_employment_net` | `src/ccaa/2026/alava/alava_employment_net.catala_en.md` | `auditado` |
| W2-VI-04 | `Alava_listed_securities` | `src/ccaa/2026/alava/alava_listed_securities.catala_en.md` | `auditado` |
| W2-VI-05 | `Alava_income_integration` | `src/ccaa/2026/alava/alava_income_integration.catala_en.md` | `auditado` |
| W2-VI-06 | `Alava_social_security_reductions` | `src/ccaa/2026/alava/alava_social_security_reductions.catala_en.md` | `auditado` |
| W2-VI-07 | `Alava_taxable_base` | `src/ccaa/2026/alava/alava_taxable_base.catala_en.md` | `auditado` |
| W2-VI-08 | `Alava_scale` | `src/ccaa/2026/alava/alava_scale.catala_en.md` | `auditado` |
| W2-VI-09 | `Alava_gross_tax` | `src/ccaa/2026/alava/alava_gross_tax.catala_en.md` | `auditado` |
| W2-VI-10 | `Alava_family_deductions` | `src/ccaa/2026/alava/alava_family_deductions.catala_en.md` | `auditado` |
| W2-VI-11 | `Alava_age_deduction` | `src/ccaa/2026/alava/alava_age_deduction.catala_en.md` | `auditado` |
| W2-VI-12 | `Alava_settlement` | `src/ccaa/2026/alava/alava_settlement.catala_en.md` | `auditado` |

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
| W4-LSC-02 | `Lsc_legal_reserve` | `src/lsc/2026/lsc_legal_reserve.catala_en.md` | `auditado` |
| W4-LSC-03 | `Lsc_dividend_distribution` | `src/lsc/2026/lsc_dividend_distribution.catala_en.md` | `auditado` |
| W4-LSC-04 | `Lsc_interim_dividend` | `src/lsc/2026/lsc_interim_dividend.catala_en.md` | `auditado` |
| W4-LSC-05 | `Lsc_director_remuneration` | `src/lsc/2026/lsc_director_remuneration.catala_en.md` | `auditado` |
| W4-LSC-06 | `Lsc_profit_sharing_remuneration` | `src/lsc/2026/lsc_profit_sharing_remuneration.catala_en.md` | `auditado` |
| W4-LSC-07 | `Lsc_own_shares` | `src/lsc/2026/lsc_own_shares.catala_en.md` | `auditado` |
| W4-LSC-08 | `Lsc_losses_and_dissolution` | `src/lsc/2026/lsc_losses_and_dissolution.catala_en.md` | `auditado` |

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

W4-IVA-04, W4-IVA-14 y W4-IVR-07 intervienen en los [cuatro trimestres del régimen general](IVA_303_EXTERNAL_VALIDATION.md).
Aunque el artefacto externo marca los perfiles como `synthetic`, el
[Manual de IVA 2026, pp. 288–299](https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/Practicos/IVA/Manual_IVA_2026.pdf#page=288)
publica las cuotas, recargos y liquidaciones de los cuatro períodos. El
[contraste](../tests/engine/test_vertical_iva_303_official.py) de las casillas intermedias y finales
da 0,00 € de diferencia en Python y C. El [fuzzing](../tests/fuzzing/test_iva_303.py) cubre los tres
módulos. Queda fuera el caso de régimen simplificado.

### Contraste adicional del Modelo 303 de 2026

La [suite de contraste](../tests/golden_aeat/test_quod_bench_official_promotion.py) usa la
[copia local](../tests/golden_aeat/ref_aeat_iva_2026.jsonl) de `aeat-2026/iva.jsonl`, idéntica por
SHA-256 a la que el [manifiesto de quod-bench en f9c7631](https://github.com/PabloPC05/quod-bench/blob/f9c7631/data/aeat-2026/manifest.json)
clasifica como `official_manual`. Los números entre paréntesis identifican las operaciones del
[Manual práctico de IVA 2026, capítulo 9](https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/Practicos/IVA/Manual_IVA_2026.pdf#page=288).
La prueba incorpora los importes originales de las facturas, ejecuta cada módulo y lleva su
salida a la liquidación. El Δ máximo abarca todas las casillas publicadas del trimestre y el
resultado final en ambos backends.

| Módulo promovido | Caso oficial | Magnitud contrastada | Resultado del 303 | Δ máximo Python y C |
| :--- | :--- | :--- | ---: | ---: |
| `Iva_taxable_base` | `vat-2-2026` | (12) Base tras descuento 67.000,00 € | −2.106,00 € | 0,00 € |
| `Iva_taxable_base` | `vat-3-2026` | (33) Base con transporte y seguro 42.000,00 € | 18.258,00 € | 0,00 € |
| `Iva_base_modification` | `vat-2-2026` | (19/25) Rectificación por devolución parcial −1.260,00 € | −2.106,00 € | 0,00 € |
| `Iva_base_modification` | `vat-4-2026` | (30/46) Rectificación por devolución total −630,00 € | −2.226,00 € | 0,00 € |
| `Iva_deduction_right` | `vat-1-2026` | (6) Importación deducible 2.520,00 € | 3.288,00 € | 0,00 € |
| `Iva_deduction_right` | `vat-2-2026` | (11) Importación deducible 7.560,00 € | −2.106,00 € | 0,00 € |
| `Iva_deduction_right` | `vat-3-2026` | (31) Importación deducible 1.260,00 € | 18.258,00 € | 0,00 € |

El contraste cubre `IvaTaxableBase`, `IvaBaseReduction` e `IvaDeductionRight` en estas operaciones.
El cableado adicional vive en la prueba. Los cuatro cierres por ticket constan en
[`ticket_reports/`](https://github.com/PabloPC05/quod/tree/archive/2026-12/pre-limpieza-motor/docs/ticket_reports). La prueba de fronteras y las 10.000 entradas de fuzzing
se contabilizan aparte de la evidencia AEAT.

### Registro de módulos

Los catorce módulos están congelados en `docs/wave4_backlog/iva_nucleo.json` (spec del Planner, huella `8cabd2cac57f62d9829ca015baa46a3560ca8ab92a6b197280d1c0d8bf6951be` de la recongelación del ADR 026) y las decisiones de modelado en `docs/ADR/014-dudas-planner-iva-nucleo.md`, `docs/ADR/022-dudas-oracle-iva-nucleo.md` y `docs/ADR/026-arbitraje-iva-nucleo.md`. Los catorce ficheros existen en `src/iva/2026/` y están cableados en el target `iva_2026` de `clerk.toml`. El estado de cada módulo es el de su fila: `auditado` aquí no acredita exactitud frente a la AEAT ni sustituye a la Wave Gate 3 (ver `docs/AUDIT_W4_IVA_IVR_2026-12-15.md`). W4-IVA-01 se cierra en su propia auditoría del 2026-12-15 (`docs/AUDIT_W4-IVA-01_2026-12-15.md`): base imponible del art. 78 en la prestación de servicios con devengo ordinario y deducción de la cuota solo en el caso ordinario, sin regímenes especiales, sin modificación de base (W4-IVA-03) y sin prorrata. Los 67 casos de sus dos ficheros pasan en `interpret`, `ocaml`, `python` y `c`.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W4-IVA-01 | `Iva_taxable_base` | `src/iva/2026/iva_taxable_base.catala_en.md` | `validado_aeat` |
| W4-IVA-02 | `Iva_base_special_rules` | `src/iva/2026/iva_base_special_rules.catala_en.md` | `auditado` |
| W4-IVA-03 | `Iva_base_modification` | `src/iva/2026/iva_base_modification.catala_en.md` | `validado_aeat` |
| W4-IVA-04 | `Iva_tax_rate` | `src/iva/2026/iva_tax_rate.catala_en.md` | `validado_aeat` |
| W4-IVA-05 | `Iva_deduction_right` | `src/iva/2026/iva_deduction_right.catala_en.md` | `validado_aeat` |
| W4-IVA-06 | `Iva_deduction_limits` | `src/iva/2026/iva_deduction_limits.catala_en.md` | `auditado` |
| W4-IVA-07 | `Iva_deduction_requirements` | `src/iva/2026/iva_deduction_requirements.catala_en.md` | `validado_aeat` |
| W4-IVA-08 | `Iva_deduction_exercise` | `src/iva/2026/iva_deduction_exercise.catala_en.md` | `auditado` |
| W4-IVA-09 | `Iva_prorrata_general` | `src/iva/2026/iva_prorrata_general.catala_en.md` | `validado_aeat` |
| W4-IVA-10 | `Iva_prorrata_special` | `src/iva/2026/iva_prorrata_special.catala_en.md` | `auditado` |
| W4-IVA-11 | `Iva_investment_goods_regularisation` | `src/iva/2026/iva_investment_goods_regularisation.catala_en.md` | `validado_aeat` |
| W4-IVA-12 | `Iva_investment_goods_delivery` | `src/iva/2026/iva_investment_goods_delivery.catala_en.md` | `validado_aeat` |
| W4-IVA-13 | `Iva_refund` | `src/iva/2026/iva_refund.catala_en.md` | `auditado` |
| W4-IVA-14 | `Iva_period_settlement` | `src/iva/2026/iva_period_settlement.catala_en.md` | `validado_aeat` |

## Oleada 4C — IVA, regímenes especiales

Los nueve módulos están congelados en `docs/wave4_backlog/iva_regimenes.json` (spec del Planner, huella
`71ebc9d612610ff1a95e96e5e44d2f3ef98b2b3456ed3770d933bf24c29fe48f`) y las decisiones de modelado en
`docs/ADR/015-dudas-planner-iva-regimenes.md`. Los nueve ficheros existen en `src/iva/2026/` y están
cableados en el target `iva_2026` de `clerk.toml`. El núcleo del IVA es otro fragmento
(`docs/wave4_backlog/iva_nucleo.json`, tickets `W4-IVA-*`) y no aparece en esta tabla.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W4-IVR-01 | `Iva_simplified_scope` | `src/iva/2026/iva_simplified_scope.catala_en.md` | `auditado` |
| W4-IVR-02 | `Iva_simplified_settlement` | `src/iva/2026/iva_simplified_settlement.catala_en.md` | `auditado` |
| W4-IVR-03 | `Iva_agriculture_scope` | `src/iva/2026/iva_agriculture_scope.catala_en.md` | `auditado` |
| W4-IVR-04 | `Iva_agriculture_compensation` | `src/iva/2026/iva_agriculture_compensation.catala_en.md` | `validado_aeat` |
| W4-IVR-05 | `Iva_retail_trader` | `src/iva/2026/iva_retail_trader.catala_en.md` | `auditado` |
| W4-IVR-06 | `Iva_retail_surcharge_subjection` | `src/iva/2026/iva_retail_surcharge_subjection.catala_en.md` | `validado_aeat` |
| W4-IVR-07 | `Iva_retail_surcharge_rate` | `src/iva/2026/iva_retail_surcharge_rate.catala_en.md` | `validado_aeat` |
| W4-IVR-08 | `Iva_cash_basis_scope` | `src/iva/2026/iva_cash_basis_scope.catala_en.md` | `auditado` |
| W4-IVR-09 | `Iva_cash_basis_accrual` | `src/iva/2026/iva_cash_basis_accrual.catala_en.md` | `validado_aeat` |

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
| W6-LGT-07 | `Lgt_prescription_interruption` | `src/lgt/2026/lgt_prescription_interruption.catala_en.md` | `auditado` |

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
| W6-SAN-03 | `Lgt_penalty_failure_to_pay` | `src/lgt/2026/lgt_penalty_failure_to_pay.catala_en.md` | `auditado` |
| W6-SAN-04 | `Lgt_penalty_assessment_and_refunds` | `src/lgt/2026/lgt_penalty_assessment_and_refunds.catala_en.md` | `auditado` |
| W6-SAN-05 | `Lgt_penalty_improper_requests_and_offsets` | `src/lgt/2026/lgt_penalty_improper_requests_and_offsets.catala_en.md` | `auditado` |
| W6-SAN-06 | `Lgt_penalty_norm_conflict` | `src/lgt/2026/lgt_penalty_norm_conflict.catala_en.md` | `auditado` |
| W6-SAN-07 | `Lgt_penalty_gradation_and_reductions` | `src/lgt/2026/lgt_penalty_gradation_and_reductions.catala_en.md` | `auditado` |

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
| W4-PF-01 | `Pf_objective_estimation_installment` | `src/lirpf/2026/pf_objective_estimation_installment.catala_en.md` | `auditado` |
| W4-PF-02 | `Pf_urban_lease_withholding` | `src/lirpf/2026/pf_urban_lease_withholding.catala_en.md` | `auditado` |
| W4-PF-03 | `Pf_professional_activity_withholding` | `src/lirpf/2026/pf_professional_activity_withholding.catala_en.md` | `auditado` |
| W4-PF-04 | `Pf_farming_forestry_and_objective_withholding` | `src/lirpf/2026/pf_farming_forestry_and_objective_withholding.catala_en.md` | `auditado` |
| W4-PF-05 | `Pf_other_income_withholding` | `src/lirpf/2026/pf_other_income_withholding.catala_en.md` | `auditado` |
| W4-PF-06 | `Pf_payments_in_kind_on_account` | `src/lirpf/2026/pf_payments_in_kind_on_account.catala_en.md` | `auditado` |

## Oleada 4A — Cotizaciones a la Seguridad Social

Los siete módulos están congelados en `docs/wave4_backlog/cotizaciones.json` (spec del Planner, huella `3fab14cf435053b04d3f662c6036fb249c00ac0f12937508f502c1df663a80ac`, recongelada el 2026-12-15 por el ADR 052) y las decisiones de modelado en `docs/ADR/016-dudas-planner-cotizaciones.md`. Cuatro tienen módulo con código registrado en el target `lgss_2026` de `clerk.toml` (W4-SS-01, SS-02, SS-03 y SS-07); `W4-SS-04`, `W4-SS-05` y `W4-SS-06` siguen con el esqueleto de `scripts/wire_wave2.py` (solo `catala-metadata`, sin código), así que sus filas no acreditan implementación. Las tablas de tramos, las bases y los tipos de cotización de 2026 no están en `sources/` y entran como parámetros del llamador (ADR 016 §1).

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W4-SS-01 | `Ss_general_regime_contribution_base` | `src/lgss/2026/ss_general_regime_contribution_base.catala_en.md` | `auditado` |
| W4-SS-02 | `Ss_contribution_quota` | `src/lgss/2026/ss_contribution_quota.catala_en.md` | `auditado` |
| W4-SS-03 | `Ss_reta_computable_income` | `src/lgss/2026/ss_reta_computable_income.catala_en.md` | `auditado` |
| W4-SS-04 | `Ss_reta_contribution` | `src/lgss/2026/ss_reta_contribution.catala_en.md` | `auditado` |
| W4-SS-05 | `Ss_reta_annual_regularisation` | `src/lgss/2026/ss_reta_annual_regularisation.catala_en.md` | `auditado` |
| W4-SS-06 | `Ss_reta_reduced_quota` | `src/lgss/2026/ss_reta_reduced_quota.catala_en.md` | `auditado` |
| W4-SS-07 | `Ss_autonomo_societario` | `src/lgss/2026/ss_autonomo_societario.catala_en.md` | `auditado` |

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
| W5-ISD-MD-01 | `Isd_madrid_relationship_assimilation` | `src/ccaa/2026/madrid/isd_madrid_relationship_assimilation.catala_en.md` | `auditado` |
| W5-ISD-MD-02 | `Isd_madrid_cash_donation_reduction` | `src/ccaa/2026/madrid/isd_madrid_cash_donation_reduction.catala_en.md` | `auditado` |
| W5-ISD-MD-03 | `Isd_madrid_inter_vivos_business_reductions` | `src/ccaa/2026/madrid/isd_madrid_inter_vivos_business_reductions.catala_en.md` | `auditado` |
| W5-ISD-MD-04 | `Isd_madrid_tariff_and_coefficient` | `src/ccaa/2026/madrid/isd_madrid_tariff_and_coefficient.catala_en.md` | `auditado` |
| W5-ISD-MD-05 | `Isd_madrid_donation_bonification_and_liability` | `src/ccaa/2026/madrid/isd_madrid_donation_bonification_and_liability.catala_en.md` | `auditado` |

## Oleada 5 — ip_itsgf (esqueletos con la spec congelada del Planner)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| W5-IP-01 | `Ip_taxable_event` | `src/ip/2026/ip_taxable_event.catala_en.md` | `auditado` |
| W5-IP-02 | `Ip_taxpayer` | `src/ip/2026/ip_taxpayer.catala_en.md` | `auditado` |
| W5-IP-03 | `Ip_exempt_assets` | `src/ip/2026/ip_exempt_assets.catala_en.md` | `auditado` |
| W5-IP-04 | `Ip_business_and_shareholding_exemption` | `src/ip/2026/ip_business_and_shareholding_exemption.catala_en.md` | `auditado` |
| W5-IP-05 | `Ip_primary_residence_exemption` | `src/ip/2026/ip_primary_residence_exemption.catala_en.md` | `auditado` |
| W5-IP-06 | `Ip_asset_attribution` | `src/ip/2026/ip_asset_attribution.catala_en.md` | `auditado` |
| W5-IP-07 | `Ip_taxable_base` | `src/ip/2026/ip_taxable_base.catala_en.md` | `auditado` |
| W5-IP-08 | `Ip_real_estate_and_business_valuation` | `src/ip/2026/ip_real_estate_and_business_valuation.catala_en.md` | `auditado` |
| W5-IP-09 | `Ip_deposits_and_fixed_income` | `src/ip/2026/ip_deposits_and_fixed_income.catala_en.md` | `auditado` |
| W5-IP-10 | `Ip_shares_valuation` | `src/ip/2026/ip_shares_valuation.catala_en.md` | `auditado` |
| W5-IP-11 | `Ip_insurance_and_market_assets` | `src/ip/2026/ip_insurance_and_market_assets.catala_en.md` | `auditado` |
| W5-IP-12 | `Ip_art_and_residual_assets` | `src/ip/2026/ip_art_and_residual_assets.catala_en.md` | `auditado` |
| W5-IP-13 | `Ip_rights_and_options` | `src/ip/2026/ip_rights_and_options.catala_en.md` | `auditado` |
| W5-IP-14 | `Ip_concessions_and_intangible_rights` | `src/ip/2026/ip_concessions_and_intangible_rights.catala_en.md` | `auditado` |
| W5-IP-15 | `Ip_assessment_regime` | `src/ip/2026/ip_assessment_regime.catala_en.md` | `auditado` |
| W5-IP-16 | `Ip_liquidable_base` | `src/ip/2026/ip_liquidable_base.catala_en.md` | `auditado` |
| W5-IP-17 | `Ip_gross_tax` | `src/ip/2026/ip_gross_tax.catala_en.md` | `auditado` |
| W5-IP-18 | `Ip_foreign_tax_and_ceuta_bonus` | `src/ip/2026/ip_foreign_tax_and_ceuta_bonus.catala_en.md` | `auditado` |
| W5-IP-19 | `Ip_irpf_joint_limit` | `src/ip/2026/ip_irpf_joint_limit.catala_en.md` | `auditado` |
| W5-IP-20 | `Ip_filing_obligation` | `src/ip/2026/ip_filing_obligation.catala_en.md` | `auditado` |
| W5-IP-21 | `Itsgf_taxable_event` | `src/ip/2026/itsgf_taxable_event.catala_en.md` | `auditado` |
| W5-IP-22 | `Itsgf_taxable_base` | `src/ip/2026/itsgf_taxable_base.catala_en.md` | `auditado` |
| W5-IP-23 | `Itsgf_gross_tax` | `src/ip/2026/itsgf_gross_tax.catala_en.md` | `auditado` |
| W5-IP-24 | `Itsgf_joint_limit` | `src/ip/2026/itsgf_joint_limit.catala_en.md` | `auditado` |
| W5-IP-25 | `Itsgf_tax_due` | `src/ip/2026/itsgf_tax_due.catala_en.md` | `auditado` |

## Ejercicio 2025 — LIRPF estatal y CCAA (Fase 1.3)

Las ocho filas `official_rwo` de `rwo_extended.jsonl` en `quod-bench` (`f9c7631`) remiten a
[las mismas capturas](../tests/golden_aeat/rwo_2025_extended_cache/MANIFEST.json). La
[suite](../tests/golden_aeat/test_quod_bench_official_promotion.py) las contrasta una vez por
backend. Previsión social, mínimos y deducciones estatales ya estaban validados. Solo hay una
transmisión de acciones, un alquiler de local y una imputación del Manual (`irpf-2025-imputacion-playa-11`).
Los candidatos estatales de 2025 que siguen en `auditado` solo tienen cierre de auditoría por
ticket. Las referencias `boe_statutory_reference` quedan fuera. Los casos de Sociedades de 2025
no se trasladan a la LIS de 2026, cuyos pagos oficiales de M ya cubren W4-IS-08.

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| IR25-03 | `State_gross_tax_2025` | `src/lirpf/2025/state_gross_tax_2025.catala_en.md` | `validado_aeat` |
| IR25-04-EMP | `Employment_net_2025` | `src/lirpf/2025/employment_net_2025.catala_en.md` | `validado_aeat` |
| IR25-04-MIN | `Minimo_personal_2025` | `src/lirpf/2025/minimo_personal_2025.catala_en.md` | `validado_aeat` |
| IR25-05-RE | `Real_estate_income_2025` | `src/lirpf/2025/real_estate_income_2025.catala_en.md` | `auditado` |
| IR25-05-INT | `Tax_bases_integration_2025` | `src/lirpf/2025/tax_bases_integration_2025.catala_en.md` | `validado_aeat` |
| IR25-05-RED | `Tax_base_reductions_2025` | `src/lirpf/2025/tax_base_reductions_2025.catala_en.md` | `validado_aeat` |
| IR25-05-EG | `Employment_gross_2025` | `src/lirpf/2025/employment_gross_2025.catala_en.md` | `auditado` |
| IR25-05-MC | `Movable_capital_income_2025` | `src/lirpf/2025/movable_capital_income_2025.catala_en.md` | `auditado` |
| IR25-05-JF | `Joint_filing_2025` | `src/lirpf/2025/joint_filing_2025.catala_en.md` | `validado_aeat` |
| IR25-05-SD | `State_deductions_2025` | `src/lirpf/2025/state_deductions_2025.catala_en.md` | `validado_aeat` |
| IR25-05-DD | `Differential_deductions_2025` | `src/lirpf/2025/differential_deductions_2025.catala_en.md` | `auditado` |
| IR25-05-CG | `Capital_gains_rules_2025` | `src/lirpf/2025/capital_gains_rules_2025.catala_en.md` | `auditado` |
| IR25-05-CGE | `Capital_gains_exemptions_2025` | `src/lirpf/2025/capital_gains_exemptions_2025.catala_en.md` | `auditado` |
| IR25-05-IMP | `Imputed_income_2025` | `src/lirpf/2025/imputed_income_2025.catala_en.md` | `auditado` |
| IR25-06-EX | `Exemptions_and_accrual_2025` | `src/lirpf/2025/exemptions_and_accrual_2025.catala_en.md` | `auditado` |
| IR25-06-WH | `Withholdings_2025` | `src/lirpf/2025/withholdings_2025.catala_en.md` | `auditado` |
| IR25-06-FO | `Filing_obligation_and_modelo100_2025` | `src/lirpf/2025/filing_obligation_and_modelo100_2025.catala_en.md` | `auditado` |
| IR25-GA-01-SC | `Galicia_scale_2025` | `src/ccaa/2025/galicia/galicia_scale_2025.catala_en.md` | `validado_aeat` |
| IR25-GA-01 | `Galicia_minimum_2025` | `src/ccaa/2025/galicia/galicia_minimum_2025.catala_en.md` | `validado_aeat` |
| IR25-GA-02 | `Galicia_tax_liability_2025` | `src/ccaa/2025/galicia/galicia_tax_liability_2025.catala_en.md` | `validado_aeat` |
| IR25-MA-01-SC | `Madrid_scale_2025` | `src/ccaa/2025/madrid/madrid_scale_2025.catala_en.md` | `validado_aeat` |
| IR25-MA-01 | `Madrid_minimum_2025` | `src/ccaa/2025/madrid/madrid_minimum_2025.catala_en.md` | `validado_aeat` |
| IR25-MA-02 | `Madrid_regional_settlement_2025` | `src/ccaa/2025/madrid/madrid_regional_settlement_2025.catala_en.md` | `validado_aeat` |
| IR25-AN-01 | `Andalucia_scale_2025` | `src/ccaa/2025/andalucia/andalucia_scale_2025.catala_en.md` | `validado_aeat` |
| IR25-AN-02 | `Andalucia_minimum_2025` | `src/ccaa/2025/andalucia/andalucia_minimum_2025.catala_en.md` | `validado_aeat` |
| IR25-CT-01 | `Catalonia_scale_2025` | `src/ccaa/2025/cataluna/catalonia_scale_2025.catala_en.md` | `validado_aeat` |
| IR25-CT-02 | `Catalonia_minimum_2025` | `src/ccaa/2025/cataluna/catalonia_minimum_2025.catala_en.md` | `validado_aeat` |
| IR25-CV-01 | `Valencia_scale_2025` | `src/ccaa/2025/comunitat_valenciana/valencia_scale_2025.catala_en.md` | `validado_aeat` |
| IR25-CV-02 | `Valencia_minimum_2025` | `src/ccaa/2025/comunitat_valenciana/valencia_minimum_2025.catala_en.md` | `validado_aeat` |

## Ejercicios pasados no prescritos (2022–2024)

| Ticket | Módulo Catala | Archivo | Estado |
| :--- | :--- | :--- | :--- |
| IR24-01-SG | `State_gross_tax_2024` | `src/lirpf/2024/state_gross_tax_2024.catala_en.md` | `validado_aeat` |
| IR24-01-EMP | `Employment_net_2024` | `src/lirpf/2024/employment_net_2024.catala_en.md` | `validado_aeat` |
| IR24-01-MIN | `Minimo_personal_2024` | `src/lirpf/2024/minimo_personal_2024.catala_en.md` | `validado_aeat` |
| IR24-GA-01-SC | `Galicia_scale_2024` | `src/ccaa/2024/galicia/galicia_scale_2024.catala_en.md` | `validado_aeat` |
| IR24-GA-01-MIN | `Galicia_minimum_2024` | `src/ccaa/2024/galicia/galicia_minimum_2024.catala_en.md` | `validado_aeat` |
| IR24-MA-01-SC | `Madrid_scale_2024` | `src/ccaa/2024/madrid/madrid_scale_2024.catala_en.md` | `validado_aeat` |
| IR24-MA-01-MIN | `Madrid_minimum_2024` | `src/ccaa/2024/madrid/madrid_minimum_2024.catala_en.md` | `validado_aeat` |
| IR24-AN-01-SC | `Andalucia_scale_2024` | `src/ccaa/2024/andalucia/andalucia_scale_2024.catala_en.md` | `auditado` |
| IR24-AN-01-MIN | `Andalucia_minimum_2024` | `src/ccaa/2024/andalucia/andalucia_minimum_2024.catala_en.md` | `auditado` |
| IR24-CT-01-SC | `Catalonia_scale_2024` | `src/ccaa/2024/cataluna/catalonia_scale_2024.catala_en.md` | `auditado` |
| IR24-CT-01-MIN | `Catalonia_minimum_2024` | `src/ccaa/2024/cataluna/catalonia_minimum_2024.catala_en.md` | `auditado` |
| IR24-CV-01-SC | `Valencia_scale_2024` | `src/ccaa/2024/comunitat_valenciana/valencia_scale_2024.catala_en.md` | `auditado` |
| IR24-CV-01-MIN | `Valencia_minimum_2024` | `src/ccaa/2024/comunitat_valenciana/valencia_minimum_2024.catala_en.md` | `auditado` |
| IR23-01-SG | `State_gross_tax_2023` | `src/lirpf/2023/state_gross_tax_2023.catala_en.md` | `validado_aeat` |
| IR23-01-EMP | `Employment_net_2023` | `src/lirpf/2023/employment_net_2023.catala_en.md` | `validado_aeat` |
| IR23-01-MIN | `Minimo_personal_2023` | `src/lirpf/2023/minimo_personal_2023.catala_en.md` | `validado_aeat` |
| IR23-GA-01-SC | `Galicia_scale_2023` | `src/ccaa/2023/galicia/galicia_scale_2023.catala_en.md` | `auditado` |
| IR23-GA-01-MIN | `Galicia_minimum_2023` | `src/ccaa/2023/galicia/galicia_minimum_2023.catala_en.md` | `auditado` |
| IR23-MA-01-SC | `Madrid_scale_2023` | `src/ccaa/2023/madrid/madrid_scale_2023.catala_en.md` | `auditado` |
| IR23-MA-01-MIN | `Madrid_minimum_2023` | `src/ccaa/2023/madrid/madrid_minimum_2023.catala_en.md` | `auditado` |
| IR23-AN-01-SC | `Andalucia_scale_2023` | `src/ccaa/2023/andalucia/andalucia_scale_2023.catala_en.md` | `auditado` |
| IR23-AN-01-MIN | `Andalucia_minimum_2023` | `src/ccaa/2023/andalucia/andalucia_minimum_2023.catala_en.md` | `auditado` |
| IR23-CV-01-SC | `Valencia_scale_2023` | `src/ccaa/2023/comunitat_valenciana/valencia_scale_2023.catala_en.md` | `auditado` |
| IR23-CV-01-MIN | `Valencia_minimum_2023` | `src/ccaa/2023/comunitat_valenciana/valencia_minimum_2023.catala_en.md` | `auditado` |
| IR22-01-SG | `State_gross_tax_2022` | `src/lirpf/2022/state_gross_tax_2022.catala_en.md` | `validado_aeat` |
| IR22-01-EMP | `Employment_net_2022` | `src/lirpf/2022/employment_net_2022.catala_en.md` | `validado_aeat` |
| IR22-01-MIN | `Minimo_personal_2022` | `src/lirpf/2022/minimo_personal_2022.catala_en.md` | `validado_aeat` |
| IR22-GA-01-SC | `Galicia_scale_2022` | `src/ccaa/2022/galicia/galicia_scale_2022.catala_en.md` | `validado_aeat` |
| IR22-GA-01-MIN | `Galicia_minimum_2022` | `src/ccaa/2022/galicia/galicia_minimum_2022.catala_en.md` | `validado_aeat` |
| IR22-MA-01-SC | `Madrid_scale_2022` | `src/ccaa/2022/madrid/madrid_scale_2022.catala_en.md` | `validado_aeat` |
| IR22-MA-01-MIN | `Madrid_minimum_2022` | `src/ccaa/2022/madrid/madrid_minimum_2022.catala_en.md` | `validado_aeat` |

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

### Situación histórica del 2026-12-19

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
