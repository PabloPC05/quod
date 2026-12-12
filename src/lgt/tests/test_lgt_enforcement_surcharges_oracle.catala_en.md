> Using Lgt_enforcement_surcharges

# Tests (Oracle) — W6-LGT-03 Recargos del período ejecutivo: 5, 10 y 20 por ciento, incompatibilidad entre sí y compatibilidad con los intereses de demora

**Oracle ciego.** Ningún valor esperado de este fichero sale de una ejecución del módulo: todos
están deducidos a mano del texto legal fijado, con la aritmética escrita al lado de cada caso
(`AGENTS.md` §2, fila 4, y §5.2). La puerta de este fichero es `clerk typecheck` contra la
`catala-metadata` congelada; el `clerk test` del módulo se corre después, en el cruce ciego de
`scripts/cross_check_wave2.py`, y se anota en el cierre JSON del ticket. Si un caso falla, el
hallazgo es que la implementación o la especificación congelada no reproducen el BOE, y se escala
sin tocar la cifra del caso.

## 0. Texto fijado y contrato

Norma fijada: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`) artículo 28 en las líneas 582 a 598;
`sources/lgt_58_2003/2026/BOE-A-2005-14803.md` (BOE-A-2005-14803, commit
`29f6c742991b269ffbfb6d301a3172d0ed9f8a10`) artículo 72 en las líneas 1556 a 1582. La interfaz que
se prueba es la `catala-metadata` congelada por el Planner en `docs/wave6_backlog/lgt_deuda.json`,
huella `9c77d191e1d98e9450e6b72aafd28e2c26870167f41d4a9074d5579ad713c3b7`.

Los preceptos se citan por sus apartados; el texto literal vive en `sources/` y no se reproduce
aquí (el módulo es quien lo copia byte a byte, `AGENTS.md` §1.1). Los entrecomillados de la tabla
son fragmentos del BOE para anclar cada magnitud, no párrafos completos.

| Precepto | Magnitud del texto | Campo del `scope` |
| :--- | :--- | :--- |
| 28.1 | «son de tres tipos» y «Dichos recargos son incompatibles entre sí» | `enforcement_surcharge_type` sale de una sola rama; el scope no suma recargos |
| 28.1 | «se calculan sobre la totalidad de la deuda no ingresada en período voluntario» | `unpaid_in_voluntary_period_amount` es la base única de los tres tipos |
| 28.2 | «será del cinco por ciento» y «antes de la notificación de la providencia de apremio» | `paid_before_enforcement_notice` → 5 % |
| 28.3 | «será del 10 por ciento» y «antes de la finalización del plazo previsto en el apartado 5 del artículo 62» | `paid_before_reduced_enforcement_deadline` → 10 % |
| 28.4 | «será del 20 por ciento» y «cuando no concurran las circunstancias» de los apartados 2 y 3 | rama residual → 20 % |
| 28.5 | «compatible con los intereses de demora» y «no se exigirán los intereses de demora devengados desde el inicio del período ejecutivo» | `interest_chargeable_from_enforcement_start` |
| 28.6 | «No se devengarán los recargos del periodo ejecutivo en el caso de deudas de titularidad de otros Estados o de entidades internacionales o supranacionales cuya actuación recaudatoria se realice en el marco de la asistencia mutua» | `mutual_assistance_debt` → `NoEnforcementSurcharge` |
| RGR 72.1 | «desde el inicio del periodo ejecutivo hasta la fecha de su ingreso» | `enforcement_interest_start_date` / `enforcement_interest_end_date` |
| RGR 72.2 | «La base sobre la que se aplicará el tipo de interés no incluirá el recargo de apremio» | `enforcement_interest_base` |

Tres reglas de lectura gobiernan la aritmética y se aplican en todos los casos:

1. **Un solo redondeo por resultado legal** (`AGENTS.md` §1.4, ADR 003 §3.d.1). El porcentaje se
   aplica en un solo producto sobre la base y se convierte a `money` una única vez, al céntimo más
   próximo. Los casos están elegidos sin empates al medio céntimo para que la aserción no dependa
   de si el redondeo es al alza o al par: 5 % de 12,34 = 0,617 → 0,62 y 20 % de 1.234,56 = 246,912
   → 246,91, ninguno en el quinto decimal exacto.
2. **Un porcentaje es una fracción en `[0, 1]`** (ADR 003 §3.e.2 y divergencia D-4): el campo se
   llama `…_percentage` y no `…_percent`, así que 5 % se publica como `0.05`, 10 % como `0.10` y
   20 % como `0.20`. Un módulo que devolviera la escala 0–100 tendría que decirlo en el nombre del
   campo, y este no lo dice.
3. **La prelación del texto es la del pago, y el 28.6 es un supuesto de no devengo.** El 28.2 se
   lee antes que el 28.3 («El recargo de apremio reducido … cuando se satisfaga la totalidad de la
   deuda no ingresada en periodo voluntario y el propio recargo»), y el 28.4 solo entra «cuando no
   concurran las circunstancias» de los dos anteriores. El 28.6 no es un cuarto tipo de recargo: es
   la exclusión del devengo, así que prevalece sobre los tres (nota del ticket y `AGENTS.md` §1.2).
   Los tres supuestos del 28.6 son casos distintos y se prueban por separado.

## 1. Art. 28.2 — recargo ejecutivo: 5 %

El apartado 2 exige una sola circunstancia —la totalidad de la deuda no ingresada satisfecha
«antes de la notificación de la providencia de apremio»— y fija el tipo en el cinco por ciento.

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Executive_Five_Percent:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Executive_Five_Percent:
  # 5 % x 1.000,00 = 50,00. Pago total antes de la notificación de la providencia de apremio.
  # La base es la deuda no ingresada, sin añadir nada (art. 28.1).
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  definition result.paid_before_enforcement_notice equals true
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = Executive
  assertion result.applicable_surcharge_percentage = 0.05
  assertion result.enforcement_surcharge_amount = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Executive_Five_Percent_Small_Base:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Executive_Five_Percent_Small_Base:
  # 5 % x 100,00 = 5,00. El tipo no depende del tamaño de la deuda (art. 28.1 y 28.2).
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $100.00
  definition result.paid_before_enforcement_notice equals true
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = Executive
  assertion result.applicable_surcharge_percentage = 0.05
  assertion result.enforcement_surcharge_amount = $5.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Executive_Five_Percent_Rounds_Half_Up:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Executive_Five_Percent_Rounds_Half_Up:
  # 5 % x 12,34 = 0,6170 → 0,62 al céntimo más próximo (ADR 003 §3.d.1). El producto se hace una
  # sola vez y se convierte a money al final, así que no hay un primer redondeo a 0,61.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $12.34
  definition result.paid_before_enforcement_notice equals true
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = Executive
  assertion result.applicable_surcharge_percentage = 0.05
  assertion result.enforcement_surcharge_amount = $0.62
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Executive_Base_One_Cent:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Executive_Base_One_Cent:
  # Frontera inferior del umbral $0: un céntimo de deuda no ingresada ya devenga recargo del 5 %
  # (art. 28.1: «sobre la totalidad de la deuda no ingresada»). 5 % x 0,01 = 0,0005 → 0,00: el
  # recargo existe (tipo ejecutivo, 5 %) pero no llega al céntimo.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $0.01
  definition result.paid_before_enforcement_notice equals true
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = Executive
  assertion result.applicable_surcharge_percentage = 0.05
  assertion result.enforcement_surcharge_amount = $0.00
```

## 2. Art. 28.3 — recargo de apremio reducido: 10 %

El apartado 3 exige dos cosas: satisfacción total de la deuda no ingresada **y** del propio recargo
antes de que concluya el plazo del art. 62.5, que entra como hecho ya calificado del llamador
(ADR 018 §10). El tipo es el 10 por ciento.

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Reduced_Ten_Percent:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Reduced_Ten_Percent:
  # 10 % x 2.000,00 = 200,00. Pago total antes de que concluya el plazo del art. 62.5 y después de
  # la notificación de la providencia de apremio (si fuera antes, sería el 5 % del art. 28.2).
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $2,000.00
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals true
  assertion result.enforcement_surcharge_type = ReducedEnforcement
  assertion result.applicable_surcharge_percentage = 0.10
  assertion result.enforcement_surcharge_amount = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Reduced_Ten_Percent_Rounds:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Reduced_Ten_Percent_Rounds:
  # 10 % x 1.234,57 = 123,457 → 123,46 al céntimo más próximo (ADR 003 §3.d.1).
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $1,234.57
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals true
  assertion result.enforcement_surcharge_type = ReducedEnforcement
  assertion result.applicable_surcharge_percentage = 0.10
  assertion result.enforcement_surcharge_amount = $123.46
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Reduced_Base_One_Cent:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Reduced_Base_One_Cent:
  # Frontera inferior del umbral $0 con el tipo del 10 %: 10 % x 0,01 = 0,001 → 0,00.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $0.01
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals true
  assertion result.enforcement_surcharge_type = ReducedEnforcement
  assertion result.applicable_surcharge_percentage = 0.10
  assertion result.enforcement_surcharge_amount = $0.00
```

## 3. Art. 28.4 — recargo de apremio ordinario: 20 % y la incompatibilidad del art. 28.1

El apartado 4 es la rama residual —«cuando no concurran las circunstancias a las que se refieren
los apartados 2 y 3»— y fija el tipo en el 20 por ciento. El art. 28.1 añade que los tres recargos
«son incompatibles entre sí»: el scope devuelve **un** tipo y **un** importe, nunca la suma.

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Ordinary_Twenty_Percent:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Ordinary_Twenty_Percent:
  # 20 % x 3.000,00 = 600,00. Ni pago antes de la notificación ni pago antes del plazo del 62.5:
  # rama residual del art. 28.4.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $3,000.00
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = OrdinaryEnforcement
  assertion result.applicable_surcharge_percentage = 0.20
  assertion result.enforcement_surcharge_amount = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Ordinary_Twenty_Percent_Rounds:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Ordinary_Twenty_Percent_Rounds:
  # 20 % x 1.234,56 = 246,912 → 246,91 al céntimo más próximo (ADR 003 §3.d.1).
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $1,234.56
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = OrdinaryEnforcement
  assertion result.applicable_surcharge_percentage = 0.20
  assertion result.enforcement_surcharge_amount = $246.91
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Ordinary_Base_One_Cent:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Ordinary_Base_One_Cent:
  # Frontera inferior del umbral $0 con el tipo del 20 %: 20 % x 0,01 = 0,002 → 0,00.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $0.01
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = OrdinaryEnforcement
  assertion result.applicable_surcharge_percentage = 0.20
  assertion result.enforcement_surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Incompatible_Never_Added:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Incompatible_Never_Added:
  # Art. 28.1: «Dichos recargos son incompatibles entre sí». Con la rama residual, 20 % x 1.000,00
  # = 200,00; sumar los tres tipos daría 35 % = 350,00, y el texto lo prohíbe expresamente.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = OrdinaryEnforcement
  assertion result.applicable_surcharge_percentage = 0.20
  assertion result.enforcement_surcharge_amount = $200.00
```

## 4. Prelación del art. 28.2 sobre el 28.3 y exclusión del art. 28.6

La cadena de excepciones que el texto hace prevalecer, caso por caso:

- El 28.2 se lee antes que el 28.3: si el pago total fue anterior a la notificación de la
  providencia de apremio, el 10 % no entra aunque también se hubiera pagado antes del plazo del
  art. 62.5. Es la única lectura compatible con que el 28.3 pida además «el propio recargo».
- El 28.6 excluye el devengo de los tres recargos: no es un cuarto tipo, es un supuesto de no
  devengo (nota del ticket). Prevalece sobre cualquier combinación de los dos hechos de pago.

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Five_Percent_Precedes_Ten_Percent:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Five_Percent_Precedes_Ten_Percent:
  # Los dos hechos de pago son ciertos y el art. 28.2 se lee primero: 5 % x 4.321,00 = 216,05,
  # no 10 % = 432,10.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $4,321.00
  definition result.paid_before_enforcement_notice equals true
  definition result.paid_before_reduced_enforcement_deadline equals true
  assertion result.enforcement_surcharge_type = Executive
  assertion result.applicable_surcharge_percentage = 0.05
  assertion result.enforcement_surcharge_amount = $216.05
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Mutual_Assistance_Before_Notice:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Mutual_Assistance_Before_Notice:
  # Art. 28.6: «No se devengarán los recargos del periodo ejecutivo» en las deudas de la asistencia
  # mutua, aunque el pago total fuera anterior a la providencia de apremio. Deuda 5.000,00 →
  # recargo 0,00, no 250,00.
  definition result.mutual_assistance_debt equals true
  definition result.unpaid_in_voluntary_period_amount equals $5,000.00
  definition result.paid_before_enforcement_notice equals true
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = NoEnforcementSurcharge
  assertion result.applicable_surcharge_percentage = 0.00
  assertion result.enforcement_surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Mutual_Assistance_Before_Deadline:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Mutual_Assistance_Before_Deadline:
  # Art. 28.6 sobre la rama del 28.3: la deuda de la asistencia mutua no devenga el 10 %;
  # 10 % x 5.000,00 = 500,00 sería el resultado sin la exclusión.
  definition result.mutual_assistance_debt equals true
  definition result.unpaid_in_voluntary_period_amount equals $5,000.00
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals true
  assertion result.enforcement_surcharge_type = NoEnforcementSurcharge
  assertion result.applicable_surcharge_percentage = 0.00
  assertion result.enforcement_surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Mutual_Assistance_Residual_Branch:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Mutual_Assistance_Residual_Branch:
  # Art. 28.6 sobre la rama residual del 28.4: 20 % x 9.999,99 = 1.999,998 → 2.000,00 sería el
  # resultado sin la exclusión; con ella, 0,00.
  definition result.mutual_assistance_debt equals true
  definition result.unpaid_in_voluntary_period_amount equals $9,999.99
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = NoEnforcementSurcharge
  assertion result.applicable_surcharge_percentage = 0.00
  assertion result.enforcement_surcharge_amount = $0.00
```

## 5. Frontera del umbral $0: sin deuda no ingresada no hay recargo

El art. 28.1 ancla el recargo en «la totalidad de la deuda no ingresada en período voluntario»: con
cero de deuda no hay magnitud sobre la que devengar. En los tres casos de base nula se fija el
importe —el único resultado que el texto determina con certeza— y se deja sin aseverar la
tipificación, porque la spec congelada no dice si una base nula es `NoEnforcementSurcharge` o el
tipo del supuesto con importe cero; la duda queda abierta en el cierre del ticket (severidad
media). El cuarto caso es el importe negativo literal: el art. 28 no acota nada a cero, así que la
base conserva su signo y el recargo se calcula sobre ella con el mismo producto, sin sanearla
(ADR 003 §4.1 y ADR 023 §2).

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Zero_Base_Before_Notice:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Zero_Base_Before_Notice:
  # Umbral $0: deuda no ingresada 0,00 → recargo 0,00. 5 % x 0,00 = 0,00.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $0.00
  definition result.paid_before_enforcement_notice equals true
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Zero_Base_Before_Deadline:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Zero_Base_Before_Deadline:
  # Umbral $0 sobre la rama del 28.3: 10 % x 0,00 = 0,00.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $0.00
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals true
  assertion result.enforcement_surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Zero_Base_Residual_Branch:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Zero_Base_Residual_Branch:
  # Umbral $0 sobre la rama residual del 28.4: 20 % x 0,00 = 0,00.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $0.00
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Surcharge_Negative_Base_Conserves_Sign:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge
scope Test_Oracle_Lgt_W6LGT03_Surcharge_Negative_Base_Conserves_Sign:
  # Importe negativo literal: el art. 28 no tiene cláusula de no negatividad —no dice «no podrá ser
  # negativo» ni «sin que pueda resultar negativa»—, así que la base conserva su signo (ADR 003
  # §4.1: solo se acota a $0 donde la ley lo dice; ADR 023 §2) y el recargo sale con él. 20 % x
  # -1.234,56 = -246,912 → -246,91 al céntimo más próximo, en un solo producto (ADR 003 §3.d).
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals -$1,234.56
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_amount = -$246.91
```

## 6. Art. 28.5 y RGR 72 — compatibilidad con los intereses de demora y base sin el recargo

El art. 28.5 dice que el recargo de apremio ordinario «es compatible con los intereses de demora» y
que, cuando resulte exigible el recargo ejecutivo o el de apremio reducido, «no se exigirán los
intereses de demora devengados desde el inicio del período ejecutivo». El RGR 72.1 fija la ventana
—«desde el inicio del periodo ejecutivo hasta la fecha de su ingreso»— y el 72.2 la base —«no
incluirá el recargo de apremio»—. El `scope` solo publica la compatibilidad y la ventana: el tipo de
interés y su liquidación son de otro ticket (ADR 013 §2).

### 6.1 Compatibilidad según el tipo de recargo exigible

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Interest_Ordinary_Compatible:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility
scope Test_Oracle_Lgt_W6LGT03_Interest_Ordinary_Compatible:
  # Art. 28.5, primera frase: con el recargo de apremio ordinario los intereses de demora son
  # exigibles desde el inicio del período ejecutivo. Base = deuda 3.000,00 sin el recargo de 600,00
  # (RGR 72.2). Ventana: del 31-01-2026 al 30-06-2026 (RGR 72.1).
  definition result.enforcement_surcharge_type equals OrdinaryEnforcement
  definition result.enforcement_period_start_date equals |2026-01-31|
  definition result.payment_date equals |2026-06-30|
  definition result.unpaid_in_voluntary_period_amount equals $3,000.00
  assertion result.interest_chargeable_from_enforcement_start = true
  assertion result.enforcement_interest_base = $3,000.00
  assertion result.enforcement_interest_start_date = |2026-01-31|
  assertion result.enforcement_interest_end_date = |2026-06-30|
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Interest_Executive_Not_Chargeable:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility
scope Test_Oracle_Lgt_W6LGT03_Interest_Executive_Not_Chargeable:
  # Art. 28.5, segunda frase: «Cuando resulte exigible el recargo ejecutivo … no se exigirán los
  # intereses de demora devengados desde el inicio del período ejecutivo».
  definition result.enforcement_surcharge_type equals Executive
  definition result.enforcement_period_start_date equals |2026-01-31|
  definition result.payment_date equals |2026-06-30|
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  assertion result.interest_chargeable_from_enforcement_start = false
  assertion result.enforcement_interest_base = $1,000.00
  assertion result.enforcement_interest_start_date = |2026-01-31|
  assertion result.enforcement_interest_end_date = |2026-06-30|
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Interest_Reduced_Not_Chargeable:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility
scope Test_Oracle_Lgt_W6LGT03_Interest_Reduced_Not_Chargeable:
  # Art. 28.5, segunda frase: el recargo de apremio reducido tampoco devenga intereses desde el
  # inicio del período ejecutivo.
  definition result.enforcement_surcharge_type equals ReducedEnforcement
  definition result.enforcement_period_start_date equals |2026-04-30|
  definition result.payment_date equals |2026-05-31|
  definition result.unpaid_in_voluntary_period_amount equals $2,000.00
  assertion result.interest_chargeable_from_enforcement_start = false
  assertion result.enforcement_interest_base = $2,000.00
  assertion result.enforcement_interest_start_date = |2026-04-30|
  assertion result.enforcement_interest_end_date = |2026-05-31|
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Interest_No_Surcharge_General_Rule:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility
scope Test_Oracle_Lgt_W6LGT03_Interest_No_Surcharge_General_Rule:
  # El art. 28.6 excluye el recargo, no los intereses: la deuda de la asistencia mutua sigue la
  # regla general del RGR 72.1 («Las cantidades adeudadas devengarán interés de demora desde el
  # inicio del periodo ejecutivo hasta la fecha de su ingreso») y el RGR 72 bis la confirma para la
  # asistencia mutua. No concurre ninguna de las dos excepciones del art. 28.5, que solo hablan del
  # recargo ejecutivo y del reducido.
  definition result.enforcement_surcharge_type equals NoEnforcementSurcharge
  definition result.enforcement_period_start_date equals |2026-01-31|
  definition result.payment_date equals |2026-12-31|
  definition result.unpaid_in_voluntary_period_amount equals $5,000.00
  assertion result.interest_chargeable_from_enforcement_start = true
  assertion result.enforcement_interest_base = $5,000.00
  assertion result.enforcement_interest_start_date = |2026-01-31|
  assertion result.enforcement_interest_end_date = |2026-12-31|
```

### 6.2 La base no incluye el recargo (RGR 72.2) y su frontera en $0

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Interest_Base_Excludes_Surcharge:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility
scope Test_Oracle_Lgt_W6LGT03_Interest_Base_Excludes_Surcharge:
  # RGR 72.2: «La base sobre la que se aplicará el tipo de interés no incluirá el recargo de
  # apremio». Deuda 1.234,56 con recargo ordinario de 246,91 (20 %, art. 28.4): la base de los
  # intereses es 1.234,56 y no 1.481,47.
  definition result.enforcement_surcharge_type equals OrdinaryEnforcement
  definition result.enforcement_period_start_date equals |2026-01-31|
  definition result.payment_date equals |2026-06-30|
  definition result.unpaid_in_voluntary_period_amount equals $1,234.56
  assertion result.interest_chargeable_from_enforcement_start = true
  assertion result.enforcement_interest_base = $1,234.56
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Interest_Base_Zero:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility
scope Test_Oracle_Lgt_W6LGT03_Interest_Base_Zero:
  # Umbral $0: sin deuda no ingresada no hay base sobre la que aplicar el tipo (RGR 72.2).
  definition result.enforcement_surcharge_type equals OrdinaryEnforcement
  definition result.enforcement_period_start_date equals |2026-01-31|
  definition result.payment_date equals |2026-06-30|
  definition result.unpaid_in_voluntary_period_amount equals $0.00
  assertion result.interest_chargeable_from_enforcement_start = true
  assertion result.enforcement_interest_base = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Interest_Base_One_Cent:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility
scope Test_Oracle_Lgt_W6LGT03_Interest_Base_One_Cent:
  # Frontera superior del umbral $0: un céntimo de deuda ya es base de los intereses, y la base no
  # se redondea (RGR 72.2: es la deuda, sin el recargo, que aquí sería 0,00 al céntimo).
  definition result.enforcement_surcharge_type equals OrdinaryEnforcement
  definition result.enforcement_period_start_date equals |2026-01-31|
  definition result.payment_date equals |2026-06-30|
  definition result.unpaid_in_voluntary_period_amount equals $0.01
  assertion result.interest_chargeable_from_enforcement_start = true
  assertion result.enforcement_interest_base = $0.01
```

### 6.3 Ventana de devengo: fechas de borde y día de ingreso

El RGR 72.1 fija los dos extremos: el inicio del período ejecutivo y «la fecha de su ingreso». Las
fechas de borde que rompen los cómputos de plazos son el fin de mes y el 29 de febrero bisiesto
(ADR 003, divergencia D-2).

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Interest_Window_Leap_Day:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility
scope Test_Oracle_Lgt_W6LGT03_Interest_Window_Leap_Day:
  # 2028 es bisiesto: el 29 de febrero existe y es el último día de su mes. Inicio y pago el mismo
  # día → la ventana del RGR 72.1 no se invierte ni se desplaza al 28.
  definition result.enforcement_surcharge_type equals OrdinaryEnforcement
  definition result.enforcement_period_start_date equals |2028-02-29|
  definition result.payment_date equals |2028-02-29|
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  assertion result.interest_chargeable_from_enforcement_start = true
  assertion result.enforcement_interest_base = $1,000.00
  assertion result.enforcement_interest_start_date = |2028-02-29|
  assertion result.enforcement_interest_end_date = |2028-02-29|
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Interest_Window_Month_Ends:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility
scope Test_Oracle_Lgt_W6LGT03_Interest_Window_Month_Ends:
  # Del 31 de enero al 28 de febrero de 2026 (2026 no es bisiesto): los dos extremos son fin de mes
  # y el fin del devengo es la fecha del ingreso, no el último día del mes del ingreso.
  definition result.enforcement_surcharge_type equals OrdinaryEnforcement
  definition result.enforcement_period_start_date equals |2026-01-31|
  definition result.payment_date equals |2026-02-28|
  definition result.unpaid_in_voluntary_period_amount equals $7,500.00
  assertion result.interest_chargeable_from_enforcement_start = true
  assertion result.enforcement_interest_base = $7,500.00
  assertion result.enforcement_interest_start_date = |2026-01-31|
  assertion result.enforcement_interest_end_date = |2026-02-28|
```

```catala
#[test]
declaration scope Test_Oracle_Lgt_W6LGT03_Interest_Window_Published_When_Not_Chargeable:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility
scope Test_Oracle_Lgt_W6LGT03_Interest_Window_Published_When_Not_Chargeable:
  # Lo que el art. 28.5 excluye es el interés «devengado desde el inicio del período ejecutivo», no
  # la ventana del RGR 72.1 ni la base del 72.2: el scope publica los tres datos aunque el tipo sea
  # el ejecutivo, para que el consumidor que liquide otra parte del período sepa desde cuándo y
  # sobre qué. Deuda 1.000,00, recargo 50,00: base 1.000,00.
  definition result.enforcement_surcharge_type equals Executive
  definition result.enforcement_period_start_date equals |2026-01-31|
  definition result.payment_date equals |2026-12-31|
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  assertion result.interest_chargeable_from_enforcement_start = false
  assertion result.enforcement_interest_base = $1,000.00
  assertion result.enforcement_interest_start_date = |2026-01-31|
  assertion result.enforcement_interest_end_date = |2026-12-31|
```

## 7. Lo que este fichero no prueba, y por qué

- **No hay escala ni cuota íntegra.** El art. 28 fija tres tipos planos sobre una base única, sin
  tramos, así que la comprobación de límites de tramo de ADR 003 §1.2 no tiene objeto aquí. Los
  «tramos» del ticket son los tres tipos y se prueban en sus valores exactos (5 %, 10 % y 20 %).
- **No hay divisores.** Los dos scopes no dividen por ningún campo —ni meses, ni días, ni
  cotitulares—: los únicos productos son el tipo por la base. Por eso la clase `zero_divisor` no
  aplica y el ticket no la declara.
- **No hay listas.** Ningún campo de los dos scopes es una lista, así que la clase
  `empty_and_singleton_list` tampoco aplica.
- **No hay `label` que probar en el fichero de tests.** La prelación se prueba por su efecto: los
  casos del apartado 4 fijan qué supuesto prevalece (28.2 sobre 28.3; 28.6 sobre los tres). El
  mecanismo interno —`label` y `exception` encadenados en vez de `not cond_B`— es de la
  implementación y lo revisa el auditor, no este fichero.
- **El plazo del art. 62.5 y el tipo de interés no se modelan** (nota del ticket y ADR 013 §2): los
  dos hechos de pago y la ventana de devengo entran como datos ya calificados del llamador.
