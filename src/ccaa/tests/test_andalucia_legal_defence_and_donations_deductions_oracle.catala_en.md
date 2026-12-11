> Using Andalucia_legal_defence_and_donations_deductions

# Tests (Oracle) — W2-AN-10 Deducciones por gastos de defensa jurídica de la relación laboral y por donativos con finalidad ecológica

Oracle ciego del ticket `W2-AN-10` (arts. 21 y 22 de la Ley 5/2021 de Andalucía). Los valores
esperados de este fichero están deducidos **a mano** del texto fijado, con la aritmética escrita
junto a cada caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Texto fijado:
`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (BOE-A-2021-17915, commit
`feeb17585f1e3df312b83aae43ad8f81ce6f41f2`), artículos 21, 22 y 60. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave2_backlog/andalucia.json`, con huella
`27cf1848d071a7836269292e9c3912278962162e3e0faa408473adaf7cb226f8`.

## 1. El texto que fija las deducciones

Artículo 21, copiado literalmente del texto fijado (`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`, líneas 431 a 436):

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas por el importe que hayan satisfecho, en concepto de gastos de defensa jurídica derivados de la relación laboral en procedimientos judiciales de despido, extinción de contrato y reclamación de cantidades, con el límite de 200 euros.

2\. El derecho a disfrutar de la deducción se justificará de acuerdo con lo previsto en el artículo 60.

Artículo 22, copiado literalmente del texto fijado (`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`, líneas 437 a 448):

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas del 10% de las cantidades donadas durante el período impositivo a favor de cualquiera de las siguientes instituciones:

a) Las entidades públicas dependientes de la Comunidad Autónoma de Andalucía o de corporaciones locales de Andalucía, cuya finalidad sea la defensa y conservación del medio ambiente, quedando afectos dichos recursos al desarrollo de programas de esta naturaleza.

b) Las entidades sin fines lucrativos y las entidades beneficiarias del mecenazgo, reguladas respectivamente en los artículos 2 y 16 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de incentivos fiscales al mecenazgo, siempre que su fin exclusivo sea la defensa del medio ambiente y se hallen inscritas en los correspondientes registros de la Comunidad Autónoma de Andalucía.

2\. El límite de deducción aplicable será de 150 euros.

3\. La efectividad de la donación prevista en este artículo se justificará de conformidad con lo previsto en el artículo 24 de la Ley 49/2002, de 23 de diciembre, y en sus normas de desarrollo.

Artículo 60, copiado literalmente del texto fijado (`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`, líneas 1231 a 1236), al que remite el art. 21.2:

1\. Los contribuyentes del impuesto sobre la renta de las personas físicas estarán obligados a conservar durante el plazo máximo de prescripción los justificantes y documentos que acrediten el derecho a disfrutar de las deducciones de la cuota íntegra autonómica que se contemplan en la presente Ley y que hayan aplicado en sus declaraciones por dicho impuesto.

2\. Mediante orden del titular de la Consejería competente en materia de Hacienda podrán establecerse obligaciones específicas de justificación, destinadas al control de las deducciones a que se refiere el apartado anterior.

## 2. Los dos scopes que se prueban

| Scope | Entradas | Salidas |
| :--- | :--- | :--- |
| `AndaluciaLegalDefenceExpensesDeduction` | `legal_defence_expenses` (`money`, art. 21.1) | `legal_defence_expenses_deduction` (`money`) |
| `AndaluciaEcologicalDonationsDeduction` | `ecological_donations_amount` (`money`, art. 22.1) | `ecological_donations_deduction` (`money`) |

No hay `internal` que probar (`maximum_deduction` en los dos *scopes* y `coefficient` en el de
donativos son internos de la implementación) y no hay condición personal, familiar ni límite de
renta: las dos deducciones dependen solo del importe satisfecho o donado.

## 3. Convenciones con las que se calculan los esperados

- **Art. 21: la deducción es el importe satisfecho, no un porcentaje.** «por el importe que hayan
  satisfecho … con el límite de 200 euros» (21.1): no hay producto que redondear, de modo que la
  salida es idéntica a la entrada hasta el tope y el tope después. Es lo que la
  `rounding_notes` del backlog describe como «acotado en el límite legal con `Money.min`».
- **El tope de 200 euros se prueba sobre el propio importe deducible**, porque el tope y la base
  coinciden en la misma magnitud: `u - 0,01 = 199,99`, `u = 200,00` y `u + 0,01 = 200,01`, donde
  el exceso lo absorbe el tope (200,01 → 200,00).
- **Art. 22: el 10 % se compone en `decimal` y se convierte a `money` una sola vez**, antes de
  acotar en 150 euros (ADR 003 §3.d.1 y la nota de redondeo del backlog: «el 10 por ciento se
  compone en `decimal` sobre la donación y se convierte a `money` una sola vez antes de acotar en
  150 euros»). Prohibido redondear el producto parcial y volver a operar sobre él.
- **El tope de 150 euros es de la deducción, no de la donación**, y por eso la frontera se traduce
  a la donación que la produce: `150 ÷ 0,10 = 1.500,00`. Con donaciones de dos decimales,
  `u - 0,01 = 149,99` sale de `1.499,90 × 10 % = 149,990`; `u = 150,00` sale de
  `1.500,00 × 10 % = 150,000`; y `u + 0,01 = 150,01` sale de `1.500,10 × 10 % = 150,010`, que el
  tope devuelve a 150,00.
- **Redondeo al céntimo más próximo, mitad alejándose de cero** (`src/core/fiscal_types.catala_en.md`
  §4). Los casos de la sección 8 lo aíslan en el medio céntimo exacto que produce el 10 %:
  `0,05 × 10 % = 0,005` → **0,01** y `1.000,05 × 10 % = 100,005` → **100,01**, que descartan tanto
  el truncamiento como el redondeo al par.
- **Suelo en `$0` de cada deducción** (ADR 003 §4.1: una deducción en cuota es una minoración y su
  importe nunca es negativo). Un importe satisfecho o donado negativo es un dato fuera de dominio
  del llamador (ADR 003 §4.4) y el *scope* solo se compromete a no devolver una deducción negativa.
- **Los dos artículos no tienen escala ni cadena de excepciones.** No hay tabla de tramos, ni
  columna «Cuota íntegra» que cerrar (las fronteras de la escala autonómica son del ticket
  `andalucia_scale`, y estos preceptos no traen cuadro alguno), ni dos `label` que se hagan
  prevalecer: la estructura es un importe acotado y un producto porcentual acotado. Tampoco hay
  divisores, listas ni fechas en la interfaz congelada, así que de las clases de entrada solo
  aplica `negative_money` (secciones 5 y 9); `zero_divisor`, `empty_and_singleton_list` y
  `boundary_dates` no tienen objeto porque ningún campo divide, ni enumera, ni devenga por fecha.
- **La justificación documental (21.2 por remisión al art. 60, y 22.3 por remisión al art. 24 de la
  Ley 49/2002) no es aritmética.** Son hechos acreditados del llamador (ADR 003 §4.2) y no alteran
  ningún céntimo; por eso ningún caso de este fichero los introduce.

## 4. Artículo 21: el importe satisfecho y su tope de 200 euros

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Lower_Bound_Zero:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Lower_Bound_Zero:
  # legal_defence_expenses = 0,00 (frontera inferior del importe deducible).
  # Art. 21.1: no hay gasto satisfecho → 0,00, muy por debajo del tope de 200,00.
  definition result.legal_defence_expenses equals $0.00
  assertion result.legal_defence_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Zero_Plus_One_Cent:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Zero_Plus_One_Cent:
  # legal_defence_expenses = 0,01 (el céntimo siguiente a la frontera inferior).
  # Art. 21.1: se deduce «el importe que hayan satisfecho» entero → 0,01, sin redondeo de por medio.
  definition result.legal_defence_expenses equals $0.01
  assertion result.legal_defence_expenses_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Ordinary_Amount:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Ordinary_Amount:
  # legal_defence_expenses = 150,00 (importe corriente de una defensa jurídica laboral).
  # Art. 21.1: 150,00 < 200,00 → se deduce el importe íntegro, 150,00.
  definition result.legal_defence_expenses equals $150.00
  assertion result.legal_defence_expenses_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Cap_Minus_One_Cent:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Cap_Minus_One_Cent:
  # legal_defence_expenses = 199,99 = u - 0,01 del tope de 200,00.
  # Art. 21.1: 199,99 todavía cabe entero bajo el límite → 199,99 y no 200,00.
  definition result.legal_defence_expenses equals $199.99
  assertion result.legal_defence_expenses_deduction = $199.99
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Cap_Exactly:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Cap_Exactly:
  # legal_defence_expenses = 200,00 = u del tope.
  # Art. 21.1: «con el límite de 200 euros» → 200,00 se deduce íntegro, 200,00.
  definition result.legal_defence_expenses equals $200.00
  assertion result.legal_defence_expenses_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Cap_Plus_One_Cent:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Cap_Plus_One_Cent:
  # legal_defence_expenses = 200,01 = u + 0,01 del tope.
  # Art. 21.1: el céntimo de más ya no se deduce → $200.00, no $200.01.
  definition result.legal_defence_expenses equals $200.01
  assertion result.legal_defence_expenses_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Far_Above_Cap:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Far_Above_Cap:
  # legal_defence_expenses = 1.250,00, muy por encima del tope.
  # Art. 21.1: el límite no prorratea ni desaparece, satura → $200.00.
  definition result.legal_defence_expenses equals $1,250.00
  assertion result.legal_defence_expenses_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Multiple_Proceedings_Aggregated:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Multiple_Proceedings_Aggregated:
  # legal_defence_expenses = 330,00 (tres procedimientos de 110,00 sumados por el llamador).
  # Art. 21.1: el límite es único para el contribuyente, no por procedimiento («por el importe
  # que hayan satisfecho … con el límite de 200 euros») → 330,00 se corta en $200.00.
  definition result.legal_defence_expenses equals $330.00
  assertion result.legal_defence_expenses_deduction = $200.00
```

## 5. Artículo 21: importes negativos (`negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Negative_One_Cent:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Negative_One_Cent:
  # legal_defence_expenses = -0,01 (importe negativo literal mínimo).
  # ADR 003 §4.1: la deducción no puede ser negativa → $0.00.
  definition result.legal_defence_expenses equals -$0.01
  assertion result.legal_defence_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Negative_Ordinary:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Negative_Ordinary:
  # legal_defence_expenses = -150,00 (un abono o una rectificación mal signada).
  # ADR 003 §4.1: el suelo en $0 se aplica antes del tope → $0.00.
  definition result.legal_defence_expenses equals -$150.00
  assertion result.legal_defence_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Negative_Far:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Negative_Far:
  # legal_defence_expenses = -1.000,00, negativo y además por encima del tope en valor absoluto.
  # ADR 003 §4.1: el suelo en $0 manda sobre el tope, que no convierte el negativo en 200,00 → $0.00.
  # (Un `Money.min of (gasto, $200)` sin suelo devolvería -1.000,00 y este caso lo cazaría.)
  definition result.legal_defence_expenses equals -$1,000.00
  assertion result.legal_defence_expenses_deduction = $0.00
```

## 6. Artículo 22: el 10 por ciento de la donación

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Lower_Bound_Zero:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Lower_Bound_Zero:
  # ecological_donations_amount = 0,00 (frontera inferior de la donación).
  # Art. 22.1: 10 % × 0,00 = 0,00.
  definition result.ecological_donations_amount equals $0.00
  assertion result.ecological_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Zero_Plus_One_Cent:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Zero_Plus_One_Cent:
  # ecological_donations_amount = 0,01 (el céntimo siguiente a la frontera inferior).
  # Art. 22.1: 10 % × 0,01 = 0,001 → redondeo al céntimo → $0.00 (el 10 % de un céntimo no llega
  # al medio céntimo).
  definition result.ecological_donations_amount equals $0.01
  assertion result.ecological_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Ten_Percent_Ordinary:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Ten_Percent_Ordinary:
  # ecological_donations_amount = 1.000,00 (donación corriente).
  # Art. 22.1: 10 % × 1.000,00 = 100,000 → $100.00, por debajo del tope de 150,00.
  definition result.ecological_donations_amount equals $1,000.00
  assertion result.ecological_donations_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Exact_Cents_No_Rounding:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Exact_Cents_No_Rounding:
  # ecological_donations_amount = 1.440,00 (múltiplo de 10, el 10 % cae en céntimos exactos).
  # Art. 22.1: 10 % × 1.440,00 = 144,000 → $144.00 exactos.
  definition result.ecological_donations_amount equals $1,440.00
  assertion result.ecological_donations_deduction = $144.00
```

## 7. Artículo 22: la frontera del tope de 150 euros

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Minus_One_Cent:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Minus_One_Cent:
  # ecological_donations_amount = 1.499,90, la donación que produce u - 0,01 del tope.
  # Art. 22.1 y 22.2: 10 % × 1.499,90 = 149,990 → $149.99, un céntimo por debajo del límite.
  definition result.ecological_donations_amount equals $1,499.90
  assertion result.ecological_donations_deduction = $149.99
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Exactly:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Exactly:
  # ecological_donations_amount = 1.500,00, la donación que produce u del tope.
  # Art. 22.2: «El límite de deducción aplicable será de 150 euros» → 10 % × 1.500,00 = 150,000
  # → $150.00, que cabe justo.
  definition result.ecological_donations_amount equals $1,500.00
  assertion result.ecological_donations_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Plus_One_Cent:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Plus_One_Cent:
  # ecological_donations_amount = 1.500,10, la donación que produce u + 0,01 del tope.
  # Art. 22.1 y 22.2: 10 % × 1.500,10 = 150,010; el tope absorbe el céntimo → $150.00, no $150.01.
  # Es el caso que separa «producto exacto en decimal y tope encima» de «redondear a money y luego
  # topar», porque aquí las dos lecturas coinciden pero el céntimo ya existe antes del tope.
  definition result.ecological_donations_amount equals $1,500.10
  assertion result.ecological_donations_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Saturated_Cents_Above:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Saturated_Cents_Above:
  # ecological_donations_amount = 1.500,06, seis centésimas por encima de la frontera exacta.
  # Art. 22.1 y 22.2: 10 % × 1.500,06 = 150,006 → si se redondea antes de topar serían 150,01;
  # con el tope sobre el producto exacto son $150.00. Fija que el tope no se rebasa nunca.
  definition result.ecological_donations_amount equals $1,500.06
  assertion result.ecological_donations_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Far_Above:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Far_Above:
  # ecological_donations_amount = 10.000,00, muy por encima de la frontera.
  # Art. 22.1 y 22.2: 10 % × 10.000,00 = 1.000,00 → el tope no prorratea, satura en $150.00.
  definition result.ecological_donations_amount equals $10,000.00
  assertion result.ecological_donations_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Absorbs_Rounded_Up_Cents:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Absorbs_Rounded_Up_Cents:
  # ecological_donations_amount = 1.499,99, un céntimo por debajo de la frontera exacta de la donación.
  # Art. 22.1: 10 % × 1.499,99 = 149,999 → redondeo al céntimo más próximo → 150,00, que ya está
  # justo en el límite del art. 22.2 y no lo rebasa → $150.00.
  definition result.ecological_donations_amount equals $1,499.99
  assertion result.ecological_donations_deduction = $150.00
```

## 8. Artículo 22: el céntimo y la dirección del redondeo

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Round_Half_Up_Cent:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Round_Half_Up_Cent:
  # ecological_donations_amount = 0,05.
  # Art. 22.1: 10 % × 0,05 = 0,005, medio céntimo exacto → mitad alejándose de cero → $0.01.
  # Descarta el truncamiento (0,00) y el redondeo al par (0,00).
  definition result.ecological_donations_amount equals $0.05
  assertion result.ecological_donations_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Round_Half_Up_Hundred:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Round_Half_Up_Hundred:
  # ecological_donations_amount = 1.000,05.
  # Art. 22.1: 10 % × 1.000,05 = 100,005, medio céntimo exacto → $100.01 (y no 100,00).
  definition result.ecological_donations_amount equals $1,000.05
  assertion result.ecological_donations_deduction = $100.01
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Round_Up_Third_Decimal:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Round_Up_Third_Decimal:
  # ecological_donations_amount = 1.234,57.
  # Art. 22.1: 10 % × 1.234,57 = 123,457 → tercera decimal ≥ 5 → $123.46.
  definition result.ecological_donations_amount equals $1,234.57
  assertion result.ecological_donations_deduction = $123.46
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Round_Down_Third_Decimal:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Round_Down_Third_Decimal:
  # ecological_donations_amount = 1.234,53.
  # Art. 22.1: 10 % × 1.234,53 = 123,453 → tercera decimal < 5 → $123.45.
  definition result.ecological_donations_amount equals $1,234.53
  assertion result.ecological_donations_deduction = $123.45
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Round_Up_To_Integer:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Round_Up_To_Integer:
  # ecological_donations_amount = 999,99.
  # Art. 22.1: 10 % × 999,99 = 99,999 → sube a la unidad → $100.00.
  definition result.ecological_donations_amount equals $999.99
  assertion result.ecological_donations_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Single_Conversion_Not_Truncation:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Single_Conversion_Not_Truncation:
  # ecological_donations_amount = 1.000,01.
  # Art. 22.1: 10 % × 1.000,01 = 100,001 → $100.00. Una sola conversión a `money` (ADR 003 §3.d.1):
  # ni 100,001 truncado a un céntimo de más (100,01) ni un producto intermedio redondeado.
  definition result.ecological_donations_amount equals $1,000.01
  assertion result.ecological_donations_deduction = $100.00
```

## 9. Artículo 22: importes negativos (`negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Negative_One_Cent:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Negative_One_Cent:
  # ecological_donations_amount = -0,01 (importe negativo literal mínimo).
  # Art. 22.1 y ADR 003 §4.1: 10 % × (-0,01) = -0,001 → la deducción no puede ser negativa → $0.00.
  definition result.ecological_donations_amount equals -$0.01
  assertion result.ecological_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Negative_Ordinary:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Negative_Ordinary:
  # ecological_donations_amount = -1.000,00.
  # Art. 22.1: 10 % × (-1.000,00) = -100,000 → ADR 003 §4.1, suelo en $0 → $0.00.
  definition result.ecological_donations_amount equals -$1,000.00
  assertion result.ecological_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Negative_Far:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Negative_Far:
  # ecological_donations_amount = -100.000,00, negativo que además supera el tope en valor absoluto.
  # Art. 22.1 y 22.2: 10 % × (-100.000,00) = -10.000,00; el suelo en $0 (ADR 003 §4.1) manda sobre
  # el tope, que no puede convertir el negativo en 150,00 → $0.00.
  definition result.ecological_donations_amount equals -$100,000.00
  assertion result.ecological_donations_deduction = $0.00
```

## 10. Casos de control de las dos lecturas prohibidas

```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Not_A_Flat_150:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Not_A_Flat_150:
  # ecological_donations_amount = 1.200,00, ya por encima del punto en que el 10 % alcanzaría 120,00.
  # Art. 22.1 y 22.2: 10 % × 1.200,00 = 120,000 → $120.00. El límite de 150 euros es un techo, no
  # una deducción fija: leer el 22.2 como «150 euros» daría 150,00 y este caso lo rechaza.
  definition result.ecological_donations_amount equals $1,200.00
  assertion result.ecological_donations_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Not_A_Percentage:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Not_A_Percentage:
  # legal_defence_expenses = 50,00.
  # Art. 21.1: no hay porcentaje, se deduce el importe satisfecho íntegro → $50.00. Aplicar el 10 %
  # del artículo vecino, o cualquier otro tipo, daría 5,00 y este caso lo rechaza.
  definition result.legal_defence_expenses equals $50.00
  assertion result.legal_defence_expenses_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Legal_Defence_Art21_Cap_Not_Of_The_Donation:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaLegalDefenceExpensesDeduction
scope Test_Oracle_Andalucia_Legal_Defence_Art21_Cap_Not_Of_The_Donation:
  # legal_defence_expenses = 150,00, justo el importe del tope del art. 22.2.
  # Art. 21.1: el tope de este artículo es 200,00, así que 150,00 se deduce íntegro → $150.00, y no
  # 0,00 ni 200,00: los dos topes del ticket no se cruzan.
  definition result.legal_defence_expenses equals $150.00
  assertion result.legal_defence_expenses_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Not_Of_Legal_Defence:
  output result scope Andalucia_legal_defence_and_donations_deductions.AndaluciaEcologicalDonationsDeduction
scope Test_Oracle_Andalucia_Ecological_Donations_Art22_Cap_Not_Of_Legal_Defence:
  # ecological_donations_amount = 2.000,00, la donación que produce 200,00 (el tope del art. 21.1).
  # Art. 22.1 y 22.2: 10 % × 2.000,00 = 200,000 → el tope de este artículo son 150,00 → $150.00 y
  # no 200,00: confirma que cada artículo lleva su propio límite.
  definition result.ecological_donations_amount equals $2,000.00
  assertion result.ecological_donations_deduction = $150.00
```

## 11. Lo que este ticket no puede probar

- **Escala y cuota íntegra.** Los arts. 21 y 22 no traen cuadro de tramos ni columna «Cuota
  íntegra», así que la comprobación de que el límite pertenece al tramo inferior (ADR 003 §1.2) no
  tiene objeto aquí: las dos deducciones son minoraciones de la cuota íntegra autonómica ya
  calculada en `Andalucia_scale` / `Andalucia_tax_liability`.
- **Cadena de excepciones.** Ninguno de los dos artículos hace prevalecer un supuesto sobre otro con
  `label`, así que no hay prelación que fijar.
- **Clases de entrada `zero_divisor`, `empty_and_singleton_list` y `boundary_dates`.** La interfaz
  congelada no tiene divisores (`zero_divisor_fields` está vacío en el backlog), ni listas, ni
  fechas: son dos entradas `money` y dos salidas `money`. La única clase declarada por el ticket,
  `negative_money`, queda cubierta en las secciones 5 y 9.
- **Cotitularidad y prorrateo.** Ninguna de las dos deducciones se reparte entre declarantes ni se
  prorratea por período: el tope es del contribuyente que satisface el gasto o realiza la donación y
  no hay campo de porcentaje de titularidad en la `catala-metadata` congelada.
- **Justificación documental.** El art. 21.2 (por remisión al art. 60) y el art. 22.3 (por remisión
  al art. 24 de la Ley 49/2002) exigen conservar justificantes y acreditar la efectividad de la
  donación; son hechos del llamador y ningún caso los introduce.
