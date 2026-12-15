# Oracle ciego del reparto por cobros del art. 14.2.d) LIRPF (`ART-14-2-D`)

- **Rol:** Oracle. Los casos se calculan **a mano** desde el texto del BOE y desde el contrato
  congelado, sin leer ni deducir nada de una implementación: **no existe**.
- **Spec congelada:** `docs/ADR/057-imputacion-precio-aplazado-art-14-2-d.md` (contrato, invariantes
  `I1`–`I6` y clases de frontera `E1`–`E9`), con `catala-metadata` cuya huella es
  `20bc8f472258513c06c0e1f00ca5e0f1983827f2a2b4d3d9d10bc8534f7c0de8`.
- **Texto fijado:** `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, art. 14.2.d) (línea 560):

  > d) En el caso de operaciones a plazos o con precio aplazado, el contribuyente podrá optar por
  > imputar proporcionalmente las rentas obtenidas en tales operaciones, a medida que se hagan
  > exigibles los cobros correspondientes. Se considerarán operaciones a plazos o con precio
  > aplazado aquellas cuyo precio se perciba, total o parcialmente, mediante pagos sucesivos,
  > siempre que el período transcurrido entre la entrega o la puesta a disposición y el vencimiento
  > del último plazo sea superior al año.

  De la primera frase salen las dos piezas que el caso mide: la **opción** (hecho del contribuyente)
  y el **reparto proporcional a los cobros** (magnitud). De la segunda, la condición del año, que
  decide `TemporalImputation` y que aquí solo se consume como entrada.
- **Datos legibles por máquina:** `docs/vertical/oracle_art14_2_d_cases.json` (13 casos, céntimos).
- **Estado:** congelado y **no ejecutable todavía**. Todo fichero de `src/lirpf/tests/` lo compila el
  target `lirpf_2026`, así que un `#[test]` contra `DeferredPriceIncomeAllocation` rompería
  `clerk typecheck` mientras el *scope* no exista. Estos casos se transcriben a
  `src/lirpf/tests/test_deferred_price_allocation_oracle.catala_en.md` en la PR del Coder, sin
  cambios y sin leer su código.

## 1. Cómo se ha calculado cada cifra

Solo cuatro operaciones, todas a mano y comprobables con papel:

1. `cobros(año)` = suma de los plazos con vencimiento en ese año.
2. `renta del año` = `total × cobros(año) / precio`, en fracción exacta y **un solo** redondeo al
   céntimo (ADR 003 §3.d), al alza en el medio céntimo.
3. `renta del último año` = `total − suma de los años anteriores` (absorbe el residuo).
4. `pendiente(año)` = `total − suma de las rentas imputadas hasta ese año incluido`.

## 2. Los casos

| id | clase | entrada (renta / precio / plazos por año) | reparto | renta por año | pendiente por año |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `O1` | reparto básico | 13.900.000 / 20.000.000 / 2026: 10.000.000, 2027: 10.000.000 | sí | 2026: 6.950.000 · 2027: 6.950.000 | 2026: 6.950.000 · 2027: 0 |
| `O2` | tres plazos | 13.900.000 / 20.000.000 / 2026: 3.000.000, 2027: 7.000.000, 2028: 10.000.000 | sí | 2026: 2.085.000 · 2027: 4.865.000 · 2028: 6.950.000 | 2026: 11.815.000 · 2027: 6.950.000 · 2028: 0 |
| `O3` | `E3` residuo | 1.000 / 300 / 2026: 100, 2027: 200 | sí | 2026: 333 · 2027: 667 | 2026: 667 · 2027: 0 |
| `O4` | opción descartada | 13.900.000 / 20.000.000 / 2026: 10.000.000, 2027: 10.000.000, `election = false` | no | 2026: 13.900.000 · 2027: 0 | 2026: 0 · 2027: 0 |
| `O5` | `E1` un año exacto | 13.900.000 / 20.000.000 / 2026: 10.000.000, 2027: 10.000.000, `deferral = false` | no | 2026: 13.900.000 · 2027: 0 | 2026: 0 · 2027: 0 |
| `O6` | `E2` un año y un día | 13.900.000 / 20.000.000 / 2026: 10.000.000, 2027-07-01: 10.000.000 | sí | 2026: 6.950.000 · 2027: 6.950.000 | 2026: 6.950.000 · 2027: 0 |
| `O7` | `E4` renta cero | 0 / 20.000.000 / 2026: 10.000.000, 2027: 10.000.000 | sí | 2026: 0 · 2027: 0 | 2026: 0 · 2027: 0 |
| `O8` | `E5` pérdida | −13.900.000 / 20.000.000 / 2026: 10.000.000, 2027: 10.000.000 | sí | 2026: −6.950.000 · 2027: −6.950.000 | 2026: −6.950.000 · 2027: 0 |
| `O9` | `E7` cobro cero | 13.900.000 / 20.000.000 / 2026: 5.000.000, 2027: 0, 2028: 15.000.000 | sí | 2026: 3.475.000 · 2027: 0 · 2028: 10.425.000 | 2026: 10.425.000 · 2027: 10.425.000 · 2028: 0 |
| `O10` | `E6` contado | 13.900.000 / 20.000.000 / 2026: 20.000.000 | no | 2026: 13.900.000 | 2026: 0 |
| `O11` | `E8` precondición | 13.900.000 / 20.000.000 / 2026: 19.000.000 | — | **rechazo**: 19.000.000 ≠ 20.000.000 | — |
| `O12` | `E3` un céntimo | 100 / 300 / 2026: 100, 2027: 200 | sí | 2026: 33 · 2027: 67 | 2026: 67 · 2027: 0 |
| `O13` | `E9` medio céntimo | 301 / 200 / 2026: 100, 2027: 100 | sí | 2026: 151 · 2027: 150 | 2026: 150 · 2027: 0 |

Aritmética de los casos que no son una división exacta, escrita para poder rehacerla:

- `O3`: 1.000 × 100 / 300 = 333,333… → **333**; último: 1.000 − 333 = **667**.
- `O12`: 100 × 100 / 300 = 33,333… → **33**; último: 100 − 33 = **67**.
- `O13`: 301 × 100 / 200 = **150,5** → al alza **151**; último: 301 − 151 = **150**.
- `O2`: 13.900.000 × 3 / 20 = 2.085.000 y 13.900.000 × 7 / 20 = 4.865.000, ambos exactos; último:
  13.900.000 − 6.950.000 = **6.950.000**.
- `O9`: 13.900.000 × 5 / 20 = 3.475.000 y 13.900.000 × 15 / 20 = 10.425.000, ambos exactos; el año
  2027 no cambia el residuo porque su cobro es cero.

## 3. Aserciones que el Oracle exige (además de las cifras)

1. `Σ renta imputada = total` en los trece casos (`I1`). Sin esa igualdad, el reparto ha perdido
   céntimos y la cuota del último año sería otra.
2. `allocation_applies = deferral ∧ election` (`I2` con la condición): `O4`, `O5` y `O10` lo niegan
   por tres motivos distintos (opción, plazo y cobro único) y los tres dan la renta entera en el año
   de la alteración.
3. `O9` prueba `I4`: un año sin cobro imputa exactamente `0`, no «lo que falte».
4. `O8` prueba `I3`: el signo se conserva y el reparto de una pérdida no se convierte en renta.
5. `O11` prueba `E8`: la precondición se rechaza. Ajustar el precio o el último plazo para que cuadre
   sería tapar el error del llamador.
6. `O13` prueba `I5` y el sentido del redondeo: medio céntimo al alza, y el último plazo por
   diferencia, no por redondeo propio. Si el Coder redondease también el último plazo, el total no
   cuadraría y `I1` fallaría.

## 4. Lo que este Oracle no hace

- No decide la condición del año (`E1`/`E2` entran como dato de `TemporalImputation`).
- No calcula la renta total: en `O1`–`O13` es la del ejemplo sintético de
  `engine/vertical_share_transfer.py` (13.900.000 = 200.000,00 − 61.000,00), que a su vez la produce
  `Capital_gains_rules`.
- No modela la cuota de ningún año: la normativa de 2027 y posteriores no está fijada en `sources/`.
- No acredita nada ante la AEAT ni cierra cobertura: los casos son sintéticos.
