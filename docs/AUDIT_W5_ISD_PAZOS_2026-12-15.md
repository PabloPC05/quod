# Auditoría de la entrega ordinaria de ISD-02 y GA-01 (2026-12-15)

Evidencia ejecutada de la extracción de la revisión #44 y de la respuesta a la revisión 6356627577 del
PR #56. No es una declaración ante la AEAT: el cierre es técnico —texto, contratos, aritmética y tres
backends—, y ninguna cifra está contrastada con el Manual Práctico ni con Renta WEB Open.

- **Rama:** `pazos/pazos-isd-20261215`, worktree aislado.
- **Base:** `origin/main` `a8471d18`.
- **Decisión:** `docs/ADR/042-recongelado-isd-02-ga-01-y-base-no-sujeta.md`.
- **Alcance:** `W5-ISD-02` (contrato de la base con adquirente no sujeto) y `W5-ISD-GA-01` (frase de
  contrato y corrección documental del umbral), más el adaptador de liquidación ordinaria
  `Galicia_isd_ordinary_liquidation`. **No** entran `GA-02`, `GA-03`, `GA-04`, Madrid ni Illes
  Balears, y el PR #44 no se modifica.

## 1. Qué cambia en el código

| Fichero | Cambio |
| :--- | :--- |
| `src/isd/2026/isd_donation_taxpayer.catala_en.md` | Tercer valor `LegalEntityNotSubjectArticle3Two` (art. 3.2) en excepción encadenada sobre el art. 4.2; `presumed_taxable_base` pasa a `Absent` cuando el adquirente no está sujeto; corrección de la premisa sobre la LGT y de las referencias al ADR 031 (§1.1 y §1.2). |
| `src/isd/tests/test_isd_donation_taxpayer.catala_en.md` | El caso de persona jurídica con los hechos del art. 4.2 asevera `presumed_taxable_base = Absent`. |
| `src/isd/tests/test_isd_donation_taxpayer_oracle.catala_en.md` | Misma aserción deducida del texto; huella de spec actualizada; R5 y la cobertura reescritas. |
| `docs/wave5_backlog/isd_donaciones.json` | Recongelación de `W5-ISD-02` (huella `7f7a1bc57866b144bb84da087ed5eb3bf8a196b00c4ef95fd7079a81b8a7f0ed`), notas del art. 3.2 y de la base; corrección del `threshold_articles["$0"]` de `GA-01`. |
| `src/ccaa/2026/galicia/galicia_isd_donation_reduction_rules.catala_en.md` | Frase de contrato sobre qué afirma `regional_reductions_available`; ninguna fórmula cambia. |
| `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md` | Adaptador acotado: la calificación se **calcula** con `IsdTransferClassification` a partir de los hechos; `recipient_is_legal_person` explícito; `liquidation_status` de tres valores; dominio Galicia residente; escala/coeficiente decididos por separado (arts. 21 y 22). |
| `src/ccaa/tests/test_galicia_isd_ordinary_liquidation.catala_en.md` | 21 casos de Coder: cuatro combinaciones de escala y coeficiente, no sujeción, indeterminados por calificación, ente sin personalidad, contradicción, dominio territorial, negocio residual, `mortis causa`, letra a) sin escritura, persona jurídica sin competencia y fronteras. |
| `src/ccaa/tests/test_galicia_isd_ordinary_liquidation_oracle.catala_en.md` | **Nuevo** test del Oracle ciego con 12 casos calculados desde el BOE antes de leer el adaptador. |
| `clerk.toml`, `docs/COVERAGE.md`, `docs/SYMBOLS_INDEX.md` | Registro del adaptador; `GA-01` a `auditado`; `ISD-02` y el adaptador siguen `pendiente`; índice regenerado. |

## 2. Puertas ejecutadas

Todas en local, con `scripts/clerk_slot.sh` (plazas globales de compilación) y el compilador de
Catala 1.3.2 del entorno. GitHub Actions sigue bloqueado por facturación: **no hay verde de CI**.

| Puerta | Resultado | Código |
| :--- | :--- | :---: |
| `clerk typecheck` (proyecto entero) | `Typechecking successful!` | 0 |
| `clerk test` · los 6 ficheros · backend interpretado | 103/103 | 0 |
| `clerk test --backend ocaml` · los 6 ficheros | 103/103 | 0 |
| `clerk test --backend python` · los 6 ficheros | 103/103 | 0 |
| `clerk test --backend c` · los 6 ficheros | 103/103 | 0 |
| `python3 scripts/check_repo.py` | OK, 59 avisos (9 más que la base de la rama, todos de la fusión de `origin/main`; el de la condición negativa del art. 3.2 ya estaba razonado) | 0 |
| `python3 scripts/check_contracts.py` | OK (105 `mismatch` y 733 `pending` ya registrados) | 0 |
| `python3 scripts/check_boundaries.py` | 238/244 con tres fronteras, 303/303 con clases de entrada | 0 |
| `python3 scripts/collect_reports.py --strict` | 797 informes, 2358 dudas (alta 0), 0 errores | 0 |
| `check_legal_text.py` · `Isd_donation_taxpayer` | 18 párrafos, 9 idénticos, 1 aviso (la condición negativa del art. 3.2) | 0 |
| `check_legal_text.py` · `Galicia_isd_donation_reduction_rules` | 31 párrafos, 22 idénticos, 0 avisos | 0 |
| `check_legal_text.py` · `Galicia_isd_ordinary_liquidation` | 20 párrafos, 0 idénticos, 0 avisos (no transcribe preceptos) | 0 |
| `python3 scripts/generate_symbol_index.py` | 351 módulos, 777 scopes, 929 símbolos | 0 |

**Nota de reproducción del backend C.** El entorno del worktree necesita las cabeceras y la biblioteca
de GMP, que el `devShell` de `flake.nix` ya trae: sin `C_INCLUDE_PATH` y `LIBRARY_PATH` apuntando a
`gmp.h`/`libgmp.so`, `clerk test --backend c` falla al compilar `catala_runtime.h` antes de ejecutar
ningún test. No es un defecto del código; con las dos variables puestas, los 103 pasan.

## 3. Los casos sintéticos, a mano

Todos inventados, sin datos personales. Los cuatro primeros comparten base imponible de $100.000,00
(valor del bien $100.000,00 y ninguna carga, deuda ni reducción) y grupo II.

1. **Escala y coeficiente gallegos (art. 9.b y art. 10).** Donación en escritura pública: el primer
   tramo es 0–200.000 al 5 %. Cuota íntegra $5.000,00; coeficiente 1 con patrimonio preexistente $0;
   cuota tributaria $5.000,00.
2. **Escala y coeficiente estatales (arts. 21.2 y 22.2).** Hasta 79.880,52 la cuota acumulada es
   9.166,06; el resto, 100.000,00 − 79.880,52 = 20.119,48 × 16,15 % = 3.249,30. Cuota íntegra
   **$12.415,36**; coeficiente 1; cuota $12.415,36.
3. **Escala gallega con coeficiente estatal (art. 22.2).** Escala aprobada, coeficientes no
   aprobados, patrimonio preexistente $500.000,00: tramo «más de 402.678,11 a 2.007.380,43», grupos I
   y II, coeficiente 1,0500. Cuota $5.000,00 × 1,0500 = **$5.250,00**.
4. **Escala estatal con coeficiente gallego (art. 22.1).** Escala no aprobada, coeficientes
   aprobados, patrimonio preexistente $500.000,00: el coeficiente gallego del grupo II es 1,0000 y la
   cuota es **$12.415,36**; con el coeficiente estatal (1,0500) habría sido $13.036,13. Es el caso
   que la revisión 6356627577 exigía y el que discrimina la independencia de los arts. 21 y 22.
5. **Venta onerosa a persona física.** `onerous_consideration_paid`: la clasificación publica
   `OnerousTransmission`, el estado es `Indeterminate` y las seis magnitudes `Absent`.
6. **Pago de deuda exigible o retribución.** Méritos o servicios con deuda exigible:
   `PayableServicePayment`, `Indeterminate`, sin importes.
7. **Donación remuneratoria del art. 619 CC.** Méritos o servicios sin deuda exigible y con
   aceptación: `RemuneratoryInterVivos`, cuota $5.000,00. No se confunde con el caso 6.
8. **Persona jurídica (art. 3.2).** `NotSubjectArticle3Two` y las seis magnitudes `Absent`. Ni cuota
   cero ni base consumible.
9. **Ente sin personalidad jurídica.** Ninguna de las dos condiciones del perceptor:
   `Indeterminate`, sin tratarlo como sociedad.
10. **Hechos contradictorios.** Persona jurídica y persona física a la vez: `Indeterminate`, sin
    resolver por precedencia.
11. **Dominio territorial.** Obligación real, inmueble en el extranjero, no residente y competencia
    no aplicable (cuatro casos): `Indeterminate`, sin aplicar la tarifa estatal por defecto. La
    persona jurídica con competencia no acreditada es la excepción: `NotSubjectArticle3Two`, porque
    el art. 3.2 no depende de la tarifa.
12. **Negocio gratuito residual del art. 3.1.b).** Con escritura pública: `Indeterminate`; la duda
    entre la letra b) y la letra a) del art. 9 gallego queda declarada para el auditor de contrato.
13. **`mortis causa` y seguro sobre la vida.** `Indeterminate`: están sujetos al ISD, pero no son la
    donación «inter vivos» que este adaptador liquida.
14. **Fronteras de `$0`.** Base imponible $0,00 → cuota $0,00 con liquidación publicada; $0,01 →
    $0,01 × 5 % = $0,0005 → $0,00, base publicada con su céntimo; −$1.234,56 → base imponible
    negativa publicada con su signo, base liquidable $0,00 (suelo del art. 20) y cuota $0,00.
15. **Donación sin escritura pública.** La letra b) gallega exige la escritura; sin ella rige la
    letra a): $2.500,00 + $50.000,00 × 7 % = **$6.000,00**.
16. **Persona jurídica con competencia no acreditada.** `NotSubjectArticle3Two`: la no sujeción del
    art. 3.2 no depende de que la normativa gallega resulte aplicable.

El detalle de cada aserción está en los dos ficheros de test del adaptador.

### 3.1. Verificación independiente (Oracle ciego)

El Oracle ciego solo leyó el BOE y los módulos auditados de tarifa y coeficiente, sin abrir ni citar
el adaptador ni su test de Coder. Escribió su propio fichero
`src/ccaa/tests/test_galicia_isd_ordinary_liquidation_oracle.catala_en.md` (O1 a O11) con estos
valores: escala y coeficiente gallegos $5.000,00; estatales $12.415,36; gallega con coeficiente
estatal $5.250,00; estatal con coeficiente gallego $12.415,36 (frente a $13.036,13 con el estatal);
letra a) sin escritura $6.000,00; grupo IV $24.830,72; fronteras $0,00; base negativa $0,00. Coincide
al céntimo con los casos del Coder.

El Oracle declaró una duda que el Coder no resuelve: el negocio gratuito residual del art. 3.1.b)
ISD, formalizado en escritura pública, puede leer «la donación» del art. 9.b) gallego como el hecho
imponible del párrafo b) (letra b), $5.000,00 con base $100.000,00) o como la donación del Código
Civil (letra a), $6.000,00). El adaptador devuelve `Indeterminate` y la duda queda para el auditor de
contrato; no se elige una doctrina para completar un caso.

### 3.2. Auditoría ciega de contrato

Un auditor ciego revisó el diff completo contra la base y el BOE. No encontró hallazgos de severidad
alta y confirmó que no hay camino para que una venta onerosa, el pago de una deuda exigible o una
adquisición `mortis causa` obtenga `Determined`; que no hay doble tarifa, doble coeficiente ni suma de
escalas; que ningún estado no determinado publica magnitudes; y que los importes son correctos al
céntimo. Sus hallazgos medios se incorporaron:

1. **La calificación no era calculada.** El adaptador recibía `transfer_nature` ya etiquetada. Ahora
   recibe los hechos y los pasa por `IsdTransferClassification`, de modo que una contraprestación
   onerosa y una liberalidad a la vez no producen una donación.
2. **La presunción del art. 4.2 no tenía camino.** El adaptador no la modela; devuelve
   `Indeterminate` y se declara el límite. `W5-ISD-02` sigue `pendiente`.
3. **El contrato del integrador y la base declarada estaban desactualizados.** Se corrigieron §2.2 y
   §2.4 del ADR y la base `a8471d18`.
4. **El Oracle no tenía artefacto.** Se añadió su fichero propio (O1 a O11).
5. **Orden del art. 3.2 y del dominio territorial.** La no sujeción se comprueba antes que la
   tarifa, y hay caso 16 que lo fija.

## 4. Límites y lo que queda abierto

1. **`W5-ISD-02` sigue `pendiente`.** La entrega resuelve H-14 y deja la base no consumible, pero la
   firma de `auditado` exige una auditoría independiente del contrato nuevo, que esta rama no se
   atribuye. El adaptador ya no usa el reverso «no persona física» del módulo, pero el módulo sigue
   publicando `LegalEntityNotSubjectArticle3Two` cuando se le llama directamente con ese reverso.
2. **`W5-ISD-GA-01` pasa a `auditado`** porque su código no cambia, el bloqueo era documental y sus
   dos ficheros de test se han reejecutado en los tres backends.
3. **`W5-ISD-GA-02`** conserva su fracción fuera de dominio declarado (`ADR 003` §4.4): no se acota y
   no se eleva a `auditado`.
4. **`W5-ISD-GA-03` y `W5-ISD-GA-04`** siguen en el PR #44 y en `pendiente`, incluido H-11
   (documento público e importe de la reducción del art. 8.Diez).
5. **El adaptador no modela** el valor del bien (arts. 9.2 y 9.3), las cargas y deudas (arts. 16 y
   17), el importe de cada reducción, las presunciones del art. 4, el sujeto pasivo del art. 5.b), la
   obligación real, el inmueble en el extranjero, la no residencia, `mortis causa`, los pactos
   sucesorios, Madrid ni Illes Balears. Los hechos que no modela devuelven `Indeterminate`, no una
   cifra por defecto.
6. **El negocio gratuito residual del art. 3.1.b)** queda como duda de tarifa declarada (§3.1): el
   adaptador no lo liquida hasta que un auditor de contrato cierre la lectura del art. 9.b) gallego.
7. **El adaptador no tiene ticket del Planner** y queda como fila de adaptador en `docs/COVERAGE.md`
   (`pendiente`), no como ticket auditado. Su firma exige un auditor de contrato nuevo.
8. **Ningún módulo es `validado_aeat`.** Falta el contraste con ≥2 casos oficiales que exige
   `AGENTS.md` §3.
