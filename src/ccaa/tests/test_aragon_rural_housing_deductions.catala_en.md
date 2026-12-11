> Using Aragon_rural_housing_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AR-06. Deducciones por vivienda habitual de víctimas del terrorismo y en núcleos rurales o análogos

Los cuatro umbrales del ticket se prueban en sus tres puntos de frontera (`u - 0,01`, `u`, `u + 0,01`),
y las dos bases de las deducciones en `$0` y `$0.01`:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$9,040.00` | art. 110-7.2 y art. 110-10.2, por remisión al art. 68.1 LIRPF de 2012 | base de las dos deducciones | el 3 % de 9.039,99 es 271,1997 y el 5 % es 451,9995: ambos redondean a 271,20 y 452,00, así que el céntimo de la base no mueve el resultado; el tope se ve en 20.000,00 (271,20 y 452,00, no 600,00 y 1.000,00) |
| `$21,000.00` | art. 110-10.1.d), límite en declaración individual | resta de bases menos mínimos, contribuyente individual | deducción con 26.549,99 y con 26.550,00 de base general (5.550,00 de mínimo); `$0` con 26.550,01 |
| `$35,000.00` | art. 110-10.1.d), límite en declaración conjunta | resta de bases menos mínimos, tributación conjunta | deducción con 40.549,99 y con 40.550,00; `$0` con 40.550,01 y con 40.000,00 de resta |
| `36 años` | art. 110-10.1.a), «menos de 36 años» | edad cumplida a la fecha de devengo | 35 años da derecho; 36 y 37 no (ADR 003 §1.1: `< 36`) |

Las dos clases de entrada del ticket se cubren así:

- `negative_money`: una base imponible general negativa —supuesto legal de los arts. 48.a y 50.3
  LIRPF— se conserva con su signo, el límite del art. 110-10.1.d) se cumple igual y la deducción se
  calcula sobre las cantidades satisfechas (ADR 003 §4.1). Una cantidad satisfecha negativa es un dato
  fuera de dominio del llamador y la salida se acota en `$0` porque ninguna deducción en cuota puede
  ser negativa (ADR 003 §4.1, regla de las deducciones).
- `boundary_dates`: nacimientos el 29 de febrero con fechas de devengo en el 28 de febrero de un año no
  bisiesto, en el 29 de un año bisiesto y en el 1 de marzo —donde el aniversario se recorta al último
  día de febrero (ADR 001)—, más nacimientos y devengos en fin de mes, que son los días que rompen los
  cómputos de edad.

Los importes esperados están calculados a mano desde los arts. 110-7 y 110-10 del Decreto Legislativo
1/2005 y el punto 5 del art. 160-2, con una sola conversión a `money` por deducción (ADR 003 §3.c.1 y
§3.d.1): art. 110-7, `3 % × min(cantidades; 9.040)`; art. 110-10, `5 % × min(cantidades; 9.040)`, o
`7,5 % × min(cantidades; 9.040)` con el régimen de fiscalidad diferenciada.

## 1. Artículo 110-7 — base máxima de 9.040 euros (art. 110-7.2)

```catala
#[test]
declaration scope Test_W2AR06_Art110_7_Base_Maxima_Frontera_Inferior:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction

scope Test_W2AR06_Art110_7_Base_Maxima_Frontera_Inferior:
  # Frontera `u - 0,01` de la base máxima: 9.039,99 × 3 % = 271,1997 -> 271,20 euros.
  definition result.eligible_housing_purchase_amount equals $9,039.99
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $271.20

#[test]
declaration scope Test_W2AR06_Art110_7_Base_Maxima_En_El_Umbral:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction

scope Test_W2AR06_Art110_7_Base_Maxima_En_El_Umbral:
  # Frontera `u` de la base máxima: 9.040,00 × 3 % = 271,20 euros exactos.
  definition result.eligible_housing_purchase_amount equals $9,040.00
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $271.20

#[test]
declaration scope Test_W2AR06_Art110_7_Base_Maxima_Frontera_Superior:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction

scope Test_W2AR06_Art110_7_Base_Maxima_Frontera_Superior:
  # Frontera `u + 0,01` de la base máxima: 9.040,01 se acota en 9.040,00 y el 3 % vuelve a dar
  # 271,20 euros; sin el tope serían 271,2003 y el redondeo único también daría 271,20, así que el
  # tope se prueba en el caso siguiente.
  definition result.eligible_housing_purchase_amount equals $9,040.01
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $271.20

#[test]
declaration scope Test_W2AR06_Art110_7_Base_Maxima_Absorbe_El_Producto:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction

scope Test_W2AR06_Art110_7_Base_Maxima_Absorbe_El_Producto:
  # El tope de la base visto desde arriba: 20.000,00 × 3 % serían 600,00 euros, pero la base se acota
  # en 9.040,00 y la deducción es 271,20 euros (decisión 1 del módulo).
  definition result.eligible_housing_purchase_amount equals $20,000.00
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $271.20

#[test]
declaration scope Test_W2AR06_Art110_7_Base_Por_Debajo_Del_Tope:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction

scope Test_W2AR06_Art110_7_Base_Por_Debajo_Del_Tope:
  # Sin tope a la vista: 1.234,56 × 3 % = 37,0368 -> 37,04 euros con un solo redondeo.
  definition result.eligible_housing_purchase_amount equals $1,234.56
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $37.04

#[test]
declaration scope Test_W2AR06_Art110_7_Base_Cero:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction

scope Test_W2AR06_Art110_7_Base_Cero:
  # Base `$0`: el 3 % de nada es `$0.00`.
  definition result.eligible_housing_purchase_amount equals $0.00
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Art110_7_Base_Un_Centimo:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction

scope Test_W2AR06_Art110_7_Base_Un_Centimo:
  # Base `$0.01`: el 3 % de un céntimo es 0,0003 euros y no llega al céntimo de deducción.
  definition result.eligible_housing_purchase_amount equals $0.01
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Art110_7_Sin_Condicion_De_Victima:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction

scope Test_W2AR06_Art110_7_Sin_Condicion_De_Victima:
  # Art. 110-7.1: sin la condición de víctima del terrorismo ni de derechohabiente no hay deducción,
  # aunque la vivienda sea nueva, protegida y primera residencia habitual.
  definition result.eligible_housing_purchase_amount equals $9,040.00
  definition result.victim_or_preferential_claimant equals false
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Art110_7_Sin_Vivienda_Protegida:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction

scope Test_W2AR06_Art110_7_Sin_Vivienda_Protegida:
  # Art. 110-7.1: «siempre que esté acogida a alguna modalidad de protección pública de la vivienda y
  # que constituya o vaya a constituir la primera residencia habitual»: sin ese requisito no hay
  # deducción aunque el contribuyente sea víctima del terrorismo.
  definition result.eligible_housing_purchase_amount equals $9,040.00
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals false
  assertion result.terrorism_victim_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Art110_7_Cantidad_Negativa:
  output result scope Aragon_rural_housing_deductions.AragonTerrorismVictimHousingDeduction

scope Test_W2AR06_Art110_7_Cantidad_Negativa:
  # `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del llamador y la
  # deducción en cuota se acota en `$0` (ADR 003 §4.1, regla de las deducciones).
  definition result.eligible_housing_purchase_amount equals -$1,000.00
  definition result.victim_or_preferential_claimant equals true
  definition result.protected_new_housing_for_primary_residence equals true
  assertion result.terrorism_victim_housing_deduction = $0.00
```

## 2. Artículo 110-10 — base máxima de 9.040 euros (art. 110-10.2)

```catala
#[test]
declaration scope Test_W2AR06_Art110_10_Base_Maxima_Frontera_Inferior:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Art110_10_Base_Maxima_Frontera_Inferior:
  # Frontera `u - 0,01` de la base máxima: 9.039,99 × 5 % = 451,9995 -> 452,00 euros.
  definition result.eligible_housing_amount equals $9,039.99
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Art110_10_Base_Maxima_En_El_Umbral:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Art110_10_Base_Maxima_En_El_Umbral:
  # Frontera `u` de la base máxima: 9.040,00 × 5 % = 452,00 euros exactos.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Art110_10_Base_Maxima_Frontera_Superior:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Art110_10_Base_Maxima_Frontera_Superior:
  # Frontera `u + 0,01` de la base máxima: 9.040,01 se acota en 9.040,00 y el 5 % vuelve a dar
  # 452,00 euros; sin el tope serían 452,0005 y el redondeo único también daría 452,00, así que el
  # tope se prueba en el caso siguiente.
  definition result.eligible_housing_amount equals $9,040.01
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Art110_10_Base_Maxima_Absorbe_El_Producto:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Art110_10_Base_Maxima_Absorbe_El_Producto:
  # El tope de la base visto desde arriba: 20.000,00 × 5 % serían 1.000,00 euros, pero la base se
  # acota en 9.040,00 y la deducción es 452,00 euros (decisión 1 del módulo).
  definition result.eligible_housing_amount equals $20,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Art110_10_Base_Por_Debajo_Del_Tope:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Art110_10_Base_Por_Debajo_Del_Tope:
  # Sin tope a la vista: 1.234,56 × 5 % = 61,728 -> 61,73 euros con un solo redondeo.
  definition result.eligible_housing_amount equals $1,234.56
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $61.73

#[test]
declaration scope Test_W2AR06_Art110_10_Base_Cero:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Art110_10_Base_Cero:
  # Base `$0`: el 5 % de nada es `$0.00`.
  definition result.eligible_housing_amount equals $0.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Art110_10_Base_Un_Centimo:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Art110_10_Base_Un_Centimo:
  # Base `$0.01`: el 5 % de un céntimo es 0,0005 euros y no llega al céntimo de deducción.
  definition result.eligible_housing_amount equals $0.01
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```

## 3. Artículo 110-10.1.d) — límite de 21.000 euros en declaración individual

```catala
#[test]
declaration scope Test_W2AR06_Limite_Individual_Frontera_Inferior:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Limite_Individual_Frontera_Inferior:
  # Frontera `u - 0,01`: 26.549,99 + 0,00 - 5.550,00 - 0,00 = 20.999,99 <= 21.000,00, cumple.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,999.99 + $5,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Limite_Individual_En_El_Umbral:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Limite_Individual_En_El_Umbral:
  # Frontera `u`: 26.550,00 - 5.550,00 = 21.000,00. «No sea superior» es `<=` (ADR 003 §1.1), así que
  # el límite exacto da derecho a la deducción.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $21,000.00 + $5,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Limite_Individual_Frontera_Superior:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Limite_Individual_Frontera_Superior:
  # Frontera `u + 0,01`: 26.550,01 - 5.550,00 = 21.000,01 > 21.000,00, no hay deducción.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $21,000.01 + $5,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Limite_Individual_Con_Base_Del_Ahorro_Y_Minimos:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Limite_Individual_Con_Base_Del_Ahorro_Y_Minimos:
  # Art. 110-10.1.d): la resta alcanza a las dos bases y a los dos mínimos: 25.000,00 + 4.000,00 -
  # 5.550,00 - 2.000,00 = 21.450,00 > 21.000,00, no hay deducción. Sin restar los mínimos la suma sería
  # 29.000,00 y el resultado no cambiaría, pero con 21.000,00 + 0,00 - 5.550,00 - 1.000,00 = 14.450,00
  # sí da derecho, como prueba el caso siguiente.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Limite_Individual_Los_Minimos_Salvan_El_Limite:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Limite_Individual_Los_Minimos_Salvan_El_Limite:
  # Art. 110-10.1.d): 21.000,00 + 0,00 - 5.550,00 - 1.000,00 = 14.450,00 <= 21.000,00. La suma de las
  # bases imponibles (21.000,00) está justo en el límite y la resta del mínimo del contribuyente y del
  # mínimo por descendientes la deja holgada.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $21,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00
```

## 4. Artículo 110-10.1.d) — límite de 35.000 euros en declaración conjunta

```catala
#[test]
declaration scope Test_W2AR06_Limite_Conjunto_Frontera_Inferior:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Limite_Conjunto_Frontera_Inferior:
  # Frontera `u - 0,01`: 40.549,99 - 5.550,00 = 34.999,99 <= 35.000,00, cumple.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $34,999.99 + $5,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Limite_Conjunto_En_El_Umbral:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Limite_Conjunto_En_El_Umbral:
  # Frontera `u`: 40.550,00 - 5.550,00 = 35.000,00. El límite exacto da derecho a la deducción.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $35,000.00 + $5,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Limite_Conjunto_Frontera_Superior:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Limite_Conjunto_Frontera_Superior:
  # Frontera `u + 0,01`: 40.550,01 - 5.550,00 = 35.000,01 > 35.000,00, no hay deducción.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $35,000.01 + $5,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Limite_Conjunto_Sin_Minimos:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Limite_Conjunto_Sin_Minimos:
  # El límite de la declaración conjunta sin restar mínimos: 30.000,00 + 10.000,00 = 40.000,00 >
  # 35.000,00, no hay deducción. Es el mismo límite que en individual se alcanzaría con 21.000,00, y
  # por eso el modo de tributación entra como entrada del *scope*.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```

## 5. Artículo 110-10.1.a) — «menos de 36 años» a la fecha de devengo

```catala
#[test]
declaration scope Test_W2AR06_Edad_Frontera_Inferior:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Edad_Frontera_Inferior:
  # Frontera `u - 1`: nacido el 15 de junio de 1990, devengo el 14 de junio de 2026: 35 años cumplidos,
  # menos de 36, da derecho.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-06-14|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Edad_En_El_Umbral:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Edad_En_El_Umbral:
  # Frontera `u`: el día del 36.º aniversario (15 de junio de 2026) el contribuyente ya tiene 36 años y
  # queda fuera del art. 110-10.1.a) (ADR 003 §1.1: `< 36`).
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-06-15|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Edad_Frontera_Superior:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Edad_Frontera_Superior:
  # Frontera `u + 1`: 37 años cumplidos el 16 de junio de 2027, tampoco da derecho.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2027-06-16|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```

## 6. `boundary_dates` — 29 de febrero y fin de mes

```catala
#[test]
declaration scope Test_W2AR06_Edad_29_Febrero_Ano_No_Bisiesto:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Edad_29_Febrero_Ano_No_Bisiesto:
  # `boundary_dates`: nacido el 29 de febrero de 2000 y devengo el 28 de febrero de 2035 (año no
  # bisiesto). El aniversario se recorta al último día de febrero (ADR 001), así que ese día cumple 35
  # años y da derecho.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |2000-02-29|
  definition result.accrual_date equals |2035-02-28|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Edad_29_Febrero_Ano_Bisiesto:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Edad_29_Febrero_Ano_Bisiesto:
  # `boundary_dates`: nacido el 29 de febrero de 2000 y devengo el 29 de febrero de 2036 (año
  # bisiesto): cumple 36 años justo ese día y queda fuera.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |2000-02-29|
  definition result.accrual_date equals |2036-02-29|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Edad_29_Febrero_Vespera_Del_Aniversario:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Edad_29_Febrero_Vespera_Del_Aniversario:
  # `boundary_dates`: nacido el 29 de febrero de 2000 y devengo el 28 de febrero de 2036 (año
  # bisiesto, víspera del aniversario): 35 años cumplidos, da derecho.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |2000-02-29|
  definition result.accrual_date equals |2036-02-28|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Edad_Fin_De_Mes_Vespera:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Edad_Fin_De_Mes_Vespera:
  # `boundary_dates`: nacido el 31 de enero de 1990 y devengo el 30 de enero de 2026: 35 años
  # cumplidos, da derecho.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1990-01-31|
  definition result.accrual_date equals |2026-01-30|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Edad_Fin_De_Mes_Aniversario:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Edad_Fin_De_Mes_Aniversario:
  # `boundary_dates`: nacido el 31 de enero de 1990 y devengo el 31 de enero de 2026: 36 años
  # cumplidos, queda fuera.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1990-01-31|
  definition result.accrual_date equals |2026-01-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```

## 7. Artículo 160-2.5 — «el 7,5 por 100» con el régimen de fiscalidad diferenciada

```catala
#[test]
declaration scope Test_W2AR06_Diferenciada_Base_Maxima_Frontera_Inferior:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Diferenciada_Base_Maxima_Frontera_Inferior:
  # Frontera `u - 0,01` de la base máxima con el 7,5 por 100: 9.039,99 × 7,5 % = 677,99925 ->
  # 678,00 euros.
  definition result.eligible_housing_amount equals $9,039.99
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $678.00

#[test]
declaration scope Test_W2AR06_Diferenciada_Base_Maxima_En_El_Umbral:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Diferenciada_Base_Maxima_En_El_Umbral:
  # Frontera `u` de la base máxima con el 7,5 por 100: 9.040,00 × 7,5 % = 678,00 euros exactos.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $678.00

#[test]
declaration scope Test_W2AR06_Diferenciada_Base_Maxima_Frontera_Superior:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Diferenciada_Base_Maxima_Frontera_Superior:
  # Frontera `u + 0,01` de la base máxima con el 7,5 por 100: 9.040,01 se acota en 9.040,00 y la
  # deducción vuelve a ser 678,00 euros.
  definition result.eligible_housing_amount equals $9,040.01
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $678.00

#[test]
declaration scope Test_W2AR06_Diferenciada_Base_Por_Debajo_Del_Tope:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Diferenciada_Base_Por_Debajo_Del_Tope:
  # 1.234,56 × 7,5 % = 92,592 -> 92,59 euros con un solo redondeo.
  definition result.eligible_housing_amount equals $1,234.56
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $92.59

#[test]
declaration scope Test_W2AR06_Diferenciada_Base_Cero:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Diferenciada_Base_Cero:
  # Base `$0` con el 7,5 por 100: `$0.00`.
  definition result.eligible_housing_amount equals $0.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Diferenciada_Base_Un_Centimo:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Diferenciada_Base_Un_Centimo:
  # Base `$0.01` con el 7,5 por 100: 0,00075 euros, no llega al céntimo de deducción.
  definition result.eligible_housing_amount equals $0.01
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.rural_housing_deduction = $0.00
```

## 8. Requisitos de las letras b) y c) y `negative_money` en el art. 110-10

```catala
#[test]
declaration scope Test_W2AR06_Art110_10_Sin_Primera_Vivienda:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Art110_10_Sin_Primera_Vivienda:
  # Art. 110-10.1.b): «Que se trate de su primera vivienda». Sin ese requisito no hay deducción.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals false
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Art110_10_Fuera_De_Nucleo_Rural:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Art110_10_Fuera_De_Nucleo_Rural:
  # Art. 110-10.1.c): la vivienda tiene que estar en un municipio de menos de 3.000 habitantes, en una
  # entidad local menor o en una entidad singular de población. Fuera de esos supuestos no hay
  # deducción.
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00

#[test]
declaration scope Test_W2AR06_Art110_10_Base_Imponible_Negativa:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Art110_10_Base_Imponible_Negativa:
  # `negative_money`: una base imponible general negativa (arts. 48.a y 50.3 LIRPF) se conserva con su
  # signo, el límite del art. 110-10.1.d) se cumple igual y la deducción se calcula sobre las
  # cantidades satisfechas (ADR 003 §4.1).
  definition result.eligible_housing_amount equals $9,040.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $452.00

#[test]
declaration scope Test_W2AR06_Art110_10_Cantidad_Negativa:
  output result scope Aragon_rural_housing_deductions.AragonRuralHousingDeduction

scope Test_W2AR06_Art110_10_Cantidad_Negativa:
  # `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del llamador y la
  # deducción en cuota se acota en `$0` (ADR 003 §4.1, regla de las deducciones).
  definition result.eligible_housing_amount equals -$1,000.00
  definition result.taxpayer_birth_date equals |1991-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_home equals true
  definition result.located_in_rural_nucleus equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.rural_housing_deduction = $0.00
```
