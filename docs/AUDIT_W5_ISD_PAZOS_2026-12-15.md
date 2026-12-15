# Auditoría de la entrega ordinaria de ISD-02 y GA-01 (2026-12-15)

Evidencia ejecutada de la extracción de la revisión #44. No es una declaración ante la AEAT: el
cierre es técnico —texto, contratos, aritmética y tres backends—, y ninguna cifra está contrastada con
el Manual Práctico ni con Renta WEB Open.

- **Rama:** `pazos/pazos-isd-20261215`, worktree aislado.
- **Base:** `origin/main` `e5bdd775`.
- **Decisión:** `docs/ADR/042-recongelado-isd-02-ga-01-y-base-no-sujeta.md`.
- **Alcance:** `W5-ISD-02` (contrato de la base con adquirente no sujeto) y `W5-ISD-GA-01` (frase de
  contrato y corrección documental del umbral), más el adaptador de liquidación ordinaria
  `Galicia_isd_ordinary_liquidation`. **No** entran `GA-02`, `GA-03`, `GA-04`, Madrid ni Illes
  Balears, y el PR #44 no se modifica.

## 1. Qué cambia en el código

| Fichero | Cambio |
| :--- | :--- |
| `src/isd/2026/isd_donation_taxpayer.catala_en.md` | Tercer valor `LegalEntityNotSubjectArticle3Two` (art. 3.2) en excepción encadenada sobre el art. 4.2; `presumed_taxable_base` pasa a `Absent` cuando el adquirente no es persona física; corrección de la premisa sobre la LGT y de las referencias al ADR 031 (§1.1 y §1.2). |
| `src/isd/tests/test_isd_donation_taxpayer.catala_en.md` | El caso de persona jurídica con los hechos del art. 4.2 asevera `presumed_taxable_base = Absent`. |
| `src/isd/tests/test_isd_donation_taxpayer_oracle.catala_en.md` | Misma aserción deducida del texto; huella de spec actualizada; R5 y la cobertura reescritas. |
| `docs/wave5_backlog/isd_donaciones.json` | Recongelación de `W5-ISD-02` (huella `7f7a1bc57866b144bb84da087ed5eb3bf8a196b00c4ef95fd7079a81b8a7f0ed`), notas del art. 3.2 y de la base; corrección del `threshold_articles["$0"]` de `GA-01`. |
| `src/ccaa/2026/galicia/galicia_isd_donation_reduction_rules.catala_en.md` | Frase de contrato sobre qué afirma `regional_reductions_available`; ninguna fórmula cambia. |
| `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md` | **Nuevo** adaptador acotado de liquidación ordinaria (calificación → base → cuota, una tarifa y un coeficiente). |
| `src/ccaa/tests/test_galicia_isd_ordinary_liquidation.catala_en.md` | **Nuevo** test con seis casos sintéticos. |
| `clerk.toml`, `docs/COVERAGE.md`, `docs/SYMBOLS_INDEX.md` | Registro del adaptador; `GA-01` a `auditado`; `ISD-02` sigue `pendiente`; índice regenerado. |

## 2. Puertas ejecutadas

Todas en local, con `scripts/clerk_slot.sh` (plazas globales de compilación) y el compilador de
Catala 1.3.2 del entorno. GitHub Actions sigue bloqueado por facturación: **no hay verde de CI**.

| Puerta | Resultado | Código |
| :--- | :--- | :---: |
| `clerk typecheck` (proyecto entero) | `Typechecking successful!` | 0 |
| `clerk test` · los 5 ficheros · backend interpretado | 77/77 | 0 |
| `clerk test --backend ocaml` · los 5 ficheros | 77/77 | 0 |
| `clerk test --backend python` · los 5 ficheros | 77/77 | 0 |
| `clerk test --backend c` · los 5 ficheros | 77/77 | 0 |
| `python3 scripts/check_repo.py` | OK, 50 avisos (ninguno nuevo salvo el de la condición negativa del art. 3.2, razonado en el ADR 042 §1.2) | 0 |
| `python3 scripts/check_contracts.py` | OK (105 `mismatch` y 709 `pending` ya registrados) | 0 |
| `python3 scripts/check_boundaries.py` | 238/244 con las tres fronteras, 302/302 con clases de entrada | 0 |
| `python3 scripts/collect_reports.py --strict` | 793 informes, 2338 dudas (alta 0), 0 errores | 0 |
| `check_legal_text.py` · `Isd_donation_taxpayer` | 18 párrafos, 9 idénticos, 1 aviso (la condición negativa del art. 3.2) | 0 |
| `check_legal_text.py` · `Galicia_isd_donation_reduction_rules` | 31 párrafos, 22 idénticos, 0 avisos | 0 |
| `check_legal_text.py` · `Galicia_isd_ordinary_liquidation` | 13 párrafos, 0 idénticos, 0 avisos (no transcribe preceptos) | 0 |
| `python3 scripts/generate_symbol_index.py` | 351 módulos, 777 scopes, 928 símbolos | 0 |

**Nota de reproducción del backend C.** El entorno del worktree necesita las cabeceras y la biblioteca
de GMP, que el `devShell` de `flake.nix` ya trae: sin `C_INCLUDE_PATH` y `LIBRARY_PATH` apuntando a
`gmp.h`/`libgmp.so`, `clerk test --backend c` falla al compilar `catala_runtime.h` antes de ejecutar
ningún test. No es un defecto del código; con las dos variables puestas, los 77 pasan.

## 3. Los casos sintéticos, a mano

Todos inventados, sin datos personales. Los tres primeros comparten base imponible de $100.000,00
(valor del bien $100.000,00 y ninguna carga, deuda ni reducción) y grupo II, y cambian una sola
variable cada uno.

1. **Escala gallega (art. 9.b) y coeficiente del art. 10).** Donación en escritura pública, grupos I o
   II: el primer tramo es 0–200.000 al 5 %. Cuota íntegra $5.000,00; coeficiente 1 con patrimonio
   preexistente $0; cuota tributaria $5.000,00.
2. **Escala estatal (art. 21.2).** La Comunidad no ha aprobado la escala. Hasta 79.880,52 la cuota
   acumulada es 9.166,06; el resto, 100.000,00 − 79.880,52 = 20.119,48 × 16,15 % = 3.249,30. Cuota
   íntegra **$12.415,36**. Si el adaptador sumara las dos escalas daría $17.415,36 y el caso fallaría.
3. **Coeficiente estatal sobre cuota gallega (art. 22.2).** Escala gallega aprobada, coeficientes no
   aprobados, patrimonio preexistente $500.000,00: tramo «más de 402.678,11 a 2.007.380,43», grupos I
   y II, coeficiente 1,0500. Cuota $5.000,00 × 1,0500 = **$5.250,00**; con el coeficiente gallego
   (1) habría sido $5.000,00.
4. **Adquirente persona jurídica (art. 3.2).** Con los hechos del art. 4.2 afirmados: `taxpayer_kind
   = LegalEntityNotSubjectArticle3Two`, `subject_to_tax = false` y las seis magnitudes `Absent`. Ni
   cuota cero ni base consumible.
5. **Fronteras de `$0`.** Base imponible $0,00 → cuota $0,00 con liquidación publicada; $0,01 →
   $0,01 × 5 % = $0,0005 → $0,00 de cuota, base publicada con su céntimo; −$1.234,56 → base imponible
   negativa publicada con su signo, base liquidable $0,00 (suelo del art. 20) y cuota $0,00.

El detalle de cada aserción está en los dos ficheros de test citados en §1.

## 4. Límites y lo que queda abierto

1. **`W5-ISD-02` sigue `pendiente`.** La entrega resuelve H-14 y deja la base no consumible, pero la
   firma de `auditado` exige una auditoría independiente del contrato nuevo, que esta rama no se
   atribuye.
2. **`W5-ISD-GA-01` pasa a `auditado`** porque su código no cambia, el bloqueo era documental y sus
   dos ficheros de test se han reejecutado en los tres backends.
3. **`W5-ISD-GA-02`** conserva su fracción fuera de dominio declarado (`ADR 003` §4.4): no se acota y
   no se eleva a `auditado`.
4. **`W5-ISD-GA-03` y `W5-ISD-GA-04`** siguen en el PR #44 y en `pendiente`, incluido H-11
   (documento público e importe de la reducción del art. 8.Diez).
5. **El reverso del contrato del art. 3.2** es más ancho que el precepto: los entes sin personalidad
   jurídica entran por «no persona física» y el contrato no los distingue.
6. **El adaptador no modela** el valor del bien (arts. 9.2 y 9.3), las cargas y deudas (arts. 16 y
   17) ni el importe de cada reducción: los recibe ya determinados. Tampoco entra en `mortis causa`,
   pactos sucesorios, Madrid ni Illes Balears.
7. **El adaptador no tiene ticket del Planner** y queda como fila de adaptador en `docs/COVERAGE.md`
   (`pendiente`), no como ticket auditado.
8. **Ningún módulo es `validado_aeat`.** Falta el contraste con ≥2 casos oficiales que exige
   `AGENTS.md` §3.
