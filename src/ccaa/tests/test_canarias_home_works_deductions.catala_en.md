> Using Canarias_home_works_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CA-07. Obras en la vivienda habitual: rehabilitación energética, adecuación por discapacidad y límite conjunto del 15 %

Los umbrales del ticket se prueban en sus tres puntos de frontera (`u - 0,01`, `u`, `u + 0,01`); en
los umbrales de edad y de grado de discapacidad, que son enteros, los tres puntos son `u - 1`, `u` y
`u + 1`:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$7,000.00` | art. 14 bis.3, base máxima anual | base de la deducción del art. 14 bis | 840,00 € en 6.999,99, 7.000,00 y 7.000,01 € de obras: el 12 % de 6.999,99 € es 839,9988 y redondea a 840,00, así que el céntimo de la base no mueve el resultado; el tope sí se ve en 10.000,00 € (840,00 y no 1.200,00) |
| `$15,000.00` | art. 14 ter.5, base máxima | base de la deducción del art. 14 ter | 2.100,00 € con el 14 % y 2.700,00 € con el 18 % en los tres puntos; el tope se ve en 20.000,00 € (2.100,00 y no 2.800,00) |
| `$35,735.00` | art. 14 ter.2, renta del familiar que convive | derecho a la deducción por la vía del apartado 2 | deducción en 35.734,99 y en 35.735,00 € de renta; `$0` en 35.735,01 € |
| `65 años` | art. 14 ter.1 y 2, «mayor de 65 años» | edad cumplida de la persona con discapacidad | 64 años deja el 14 %; 65 y 66 dan el 18 % (ADR 002: `completed_age >= 65`) |
| `65 %` | art. 14 ter.1, «igual o superior al 65%» | `Fiscal_types.DisabilityLevel` de la persona con discapacidad | `AtLeast65` da derecho; `Between33And65` y `None` no |
| `14 %` y `18 %` | art. 14 ter.1 y 2, tipo de la deducción | importe de la deducción del art. 14 ter | 140,00 € y 180,00 € sobre 1.000,00 € satisfechos |
| `10 %` | art. 14 bis.1, límite sobre la cuota íntegra autonómica | techo de la deducción del art. 14 bis | con cuota íntegra de 5.000,00 € el techo son 500,00 €: la deducción de 840,00 € se queda en 500,00 € y la de 480,00 € no se toca |
| `12 %` | art. 14 bis.1, tipo de la deducción | importe de la deducción del art. 14 bis | 120,00 € sobre 1.000,00 € de obras |
| `15 %` | art. 14 quater, límite conjunto | total aplicado del bloque de cuatro deducciones | con cuota íntegra de 800,00 € el límite son 120,00 € y el reparto a prorrata lo respeta al céntimo |

Las tres bases de las deducciones se prueban además en `$0` y en `$0.01`: el 12 %, el 14 % y el 18 %
de un céntimo no llegan al céntimo de deducción y las tres salidas quedan en `$0.00`.

Las cuatro clases de entrada del ticket se cubren así:

- `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del llamador y se
  acota en `$0` (ADR 003 §4.1); en el límite conjunto, un importe negativo tampoco resta de los demás
  sumandos.
- `zero_divisor`: `taxpayers_sharing_deduction_base` en `0` —el divisor del prorrateo del art. 14
  ter.6, campo `sharing` del ticket— se blinda con `Integer.max of (…, 1)` y la base máxima no se
  divide entre cero; una lista de deducciones con suma cero tampoco divide entre cero en el factor del
  art. 14 quater.
- `empty_and_singleton_list`: la lista del art. 14 quater vacía y con un solo importe.
- `boundary_dates`: la edad cumplida se calcula con `Fiscal_types.CompletedAge` sobre un nacimiento el
  29 de febrero de un año bisiesto (`|1960-02-29|`) y una fecha de referencia de fin de mes
  (`|2026-02-28|`), donde el aniversario se recorta al último día de febrero (ADR 001).

Los importes esperados están calculados a mano desde los tres artículos, con una sola conversión a
`money` por deducción (ADR 003 §3.c.1 y §3.d.1): art. 14 bis, `min(12 % × min(cantidades; 7.000);
10 % × cuota íntegra)`; art. 14 ter, `tipo × min(cantidades; 15.000 ÷ n)` con `tipo` del 14 % o del
18 %; art. 14 quater, reparto a prorrata con factor `límite ÷ suma` y el céntimo residual en la
deducción de mayor importe aplicado (ADR 006 §4).

## 1. Artículo 14 bis — base máxima de 7.000 euros (art. 14 bis.3)

```catala
#[test]
declaration scope Test_W2CA07_Art14bis_Base_Maxima_Frontera_Inferior:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Base_Maxima_Frontera_Inferior:
  # Frontera `u - 0,01`: 6.999,99 × 12 % = 839,9988 -> 840,00 euros, por debajo del techo del 10 %
  # de la cuota íntegra (2.000,00 euros).
  definition result.rehabilitation_expenses equals $6,999.99
  definition result.regional_gross_tax equals $20,000.00
  assertion result.energy_rehabilitation_deduction = $840.00

#[test]
declaration scope Test_W2CA07_Art14bis_Base_Maxima_En_El_Umbral:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Base_Maxima_En_El_Umbral:
  # Frontera `u`: 7.000,00 × 12 % = 840,00 euros exactos.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals $20,000.00
  assertion result.energy_rehabilitation_deduction = $840.00

#[test]
declaration scope Test_W2CA07_Art14bis_Base_Maxima_Frontera_Superior:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Base_Maxima_Frontera_Superior:
  # Frontera `u + 0,01`: 7.000,01 se acota en 7.000,00 y el 12 % vuelve a dar 840,00 euros.
  definition result.rehabilitation_expenses equals $7,000.01
  definition result.regional_gross_tax equals $20,000.00
  assertion result.energy_rehabilitation_deduction = $840.00

#[test]
declaration scope Test_W2CA07_Art14bis_Base_Maxima_Tope_Con_Cantidades_Altas:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Base_Maxima_Tope_Con_Cantidades_Altas:
  # 10.000,00 euros de obras: la base se acota en 7.000,00 y la deducción es 840,00 euros, no 1.200,00.
  definition result.rehabilitation_expenses equals $10,000.00
  definition result.regional_gross_tax equals $20,000.00
  assertion result.energy_rehabilitation_deduction = $840.00

#[test]
declaration scope Test_W2CA07_Art14bis_Base_Cero:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Base_Cero:
  # `$0` de obras: sin cantidades no hay deducción.
  definition result.rehabilitation_expenses equals $0
  definition result.regional_gross_tax equals $20,000.00
  assertion result.energy_rehabilitation_deduction = $0.00

#[test]
declaration scope Test_W2CA07_Art14bis_Base_Un_Centimo:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Base_Un_Centimo:
  # `$0.01` de obras: el 12 % de un céntimo es 0,0012 y no llega al céntimo de deducción.
  definition result.rehabilitation_expenses equals $0.01
  definition result.regional_gross_tax equals $20,000.00
  assertion result.energy_rehabilitation_deduction = $0.00

#[test]
declaration scope Test_W2CA07_Art14bis_Cantidades_Negativas:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Cantidades_Negativas:
  # Clase `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio y la
  # deducción en cuota no puede ser negativa (ADR 003 §4.1).
  definition result.rehabilitation_expenses equals -$1,000.00
  definition result.regional_gross_tax equals $20,000.00
  assertion result.energy_rehabilitation_deduction = $0.00
```

## 2. Artículo 14 bis — límite del 10 % de la cuota íntegra autonómica (art. 14 bis.1)

```catala
#[test]
declaration scope Test_W2CA07_Art14bis_Limite_Cuota_Muerde:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Limite_Cuota_Muerde:
  # Cuota íntegra 5.000,00 -> techo 500,00 euros; el 12 % de 7.000,00 son 840,00 y queda en el techo.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals $5,000.00
  assertion result.energy_rehabilitation_deduction = $500.00

#[test]
declaration scope Test_W2CA07_Art14bis_Limite_Cuota_No_Muerde:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Limite_Cuota_No_Muerde:
  # Misma cuota íntegra: el 12 % de 4.000,00 son 480,00 euros, por debajo del techo de 500,00.
  definition result.rehabilitation_expenses equals $4,000.00
  definition result.regional_gross_tax equals $5,000.00
  assertion result.energy_rehabilitation_deduction = $480.00

#[test]
declaration scope Test_W2CA07_Art14bis_Limite_Cuota_Frontera_Inferior:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Limite_Cuota_Frontera_Inferior:
  # Cuota íntegra 2.999,99 -> techo 299,999 -> 300,00 euros; el 12 % de las obras son 840,00.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals $2,999.99
  assertion result.energy_rehabilitation_deduction = $300.00

#[test]
declaration scope Test_W2CA07_Art14bis_Limite_Cuota_En_El_Umbral:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Limite_Cuota_En_El_Umbral:
  # Cuota íntegra 3.000,00 -> techo 300,00 euros exactos.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals $3,000.00
  assertion result.energy_rehabilitation_deduction = $300.00

#[test]
declaration scope Test_W2CA07_Art14bis_Limite_Cuota_Frontera_Superior:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Limite_Cuota_Frontera_Superior:
  # Cuota íntegra 3.000,01 -> techo 300,001 -> 300,00 euros.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals $3,000.01
  assertion result.energy_rehabilitation_deduction = $300.00

#[test]
declaration scope Test_W2CA07_Art14bis_Tipo_Doce_Por_Ciento:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Tipo_Doce_Por_Ciento:
  # Art. 14 bis.1: «la deducción del 12 %». 1.000,00 × 12 % = 120,00 euros, sin tocar el techo.
  definition result.rehabilitation_expenses equals $1,000.00
  definition result.regional_gross_tax equals $20,000.00
  assertion result.energy_rehabilitation_deduction = $120.00

#[test]
declaration scope Test_W2CA07_Art14bis_Cuota_Cero:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction

scope Test_W2CA07_Art14bis_Cuota_Cero:
  # Sin cuota íntegra autonómica el techo del 10 % es `$0` y no hay nada que minorar.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals $0
  assertion result.energy_rehabilitation_deduction = $0.00
```

## 3. Artículo 14 ter — base máxima de 15.000 euros (art. 14 ter.5)

```catala
#[test]
declaration scope Test_W2CA07_Art14ter_Base_Maxima_Frontera_Inferior:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Base_Maxima_Frontera_Inferior:
  # Frontera `u - 0,01` con el 14 %: 14.999,99 × 14 % = 2.099,9986 -> 2.100,00 euros.
  definition result.adaptation_expenses equals $14,999.99
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00

#[test]
declaration scope Test_W2CA07_Art14ter_Base_Maxima_En_El_Umbral:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Base_Maxima_En_El_Umbral:
  # Frontera `u` con el 14 %: 15.000,00 × 14 % = 2.100,00 euros exactos.
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00

#[test]
declaration scope Test_W2CA07_Art14ter_Base_Maxima_Frontera_Superior:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Base_Maxima_Frontera_Superior:
  # Frontera `u + 0,01`: 15.000,01 se acota en 15.000,00 y el 14 % vuelve a dar 2.100,00 euros.
  definition result.adaptation_expenses equals $15,000.01
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00

#[test]
declaration scope Test_W2CA07_Art14ter_Base_Maxima_Tope_Con_El_18:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Base_Maxima_Tope_Con_El_18:
  # Los mismos 15.000,00 euros con el 18 %: 2.700,00 euros exactos.
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 65
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,700.00

#[test]
declaration scope Test_W2CA07_Art14ter_Base_Maxima_Tope_Con_Cantidades_Altas:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Base_Maxima_Tope_Con_Cantidades_Altas:
  # 20.000,00 euros satisfechos: la base se acota en 15.000,00 y la deducción es 2.100,00, no 2.800,00.
  definition result.adaptation_expenses equals $20,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00

#[test]
declaration scope Test_W2CA07_Art14ter_Base_Cero:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Base_Cero:
  # `$0` satisfechos: sin cantidades no hay deducción.
  definition result.adaptation_expenses equals $0
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $0.00

#[test]
declaration scope Test_W2CA07_Art14ter_Base_Un_Centimo:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Base_Un_Centimo:
  # `$0.01` satisfechos: el 14 % de un céntimo es 0,0014 y no llega al céntimo de deducción.
  definition result.adaptation_expenses equals $0.01
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $0.00

#[test]
declaration scope Test_W2CA07_Art14ter_Cantidades_Negativas:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Cantidades_Negativas:
  # Clase `negative_money`: una cantidad satisfecha negativa se acota en `$0` (ADR 003 §4.1).
  definition result.adaptation_expenses equals -$500.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $0.00
```

## 4. Artículo 14 ter — tipo del 14 % y del 18 %, y umbral de 65 años (art. 14 ter.1 y 2)

```catala
#[test]
declaration scope Test_W2CA07_Art14ter_Edad_Frontera_Inferior:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Edad_Frontera_Inferior:
  # 64 años: todavía no es «mayor de 65 años», así que el tipo es el 14 %; 1.000,00 × 14 % = 140,00.
  definition result.adaptation_expenses equals $1,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 64
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $140.00

#[test]
declaration scope Test_W2CA07_Art14ter_Edad_En_El_Umbral:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Edad_En_El_Umbral:
  # 65 años: «mayor de 65 años» es `completed_age >= 65` (ADR 002), así que el tipo es el 18 %;
  # 1.000,00 × 18 % = 180,00 euros.
  definition result.adaptation_expenses equals $1,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 65
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $180.00

#[test]
declaration scope Test_W2CA07_Art14ter_Edad_Frontera_Superior:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Edad_Frontera_Superior:
  # 66 años: el 18 % sigue siendo el tipo; 1.000,00 × 18 % = 180,00 euros.
  definition result.adaptation_expenses equals $1,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 66
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $180.00

#[test]
declaration scope Test_W2CA07_Art14ter_Grado_Discapacidad_Between33And65:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Grado_Discapacidad_Between33And65:
  # Art. 14 ter.1: «un grado de discapacidad igual o superior al 65%». Un grado entre el 33 % y el
  # 65 % no abre el derecho y la deducción es `$0`.
  definition result.adaptation_expenses equals $1,000.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_completed_age equals 70
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $0.00

#[test]
declaration scope Test_W2CA07_Art14ter_Grado_Discapacidad_None:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Grado_Discapacidad_None:
  # Sin grado de discapacidad reconocido no hay derecho por ninguna de las dos vías del art. 14 ter.
  definition result.adaptation_expenses equals $1,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 70
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $0.00

#[test]
declaration scope Test_W2CA07_Art14ter_Fecha_Frontera_Fin_De_Mes:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Fecha_Frontera_Fin_De_Mes:
  # Clase `boundary_dates`: nacimiento el 29 de febrero de 1960 con fecha de referencia el 28 de
  # febrero de 2026 —último día de febrero, donde el aniversario se recorta (ADR 001)—. La edad
  # cumplida es 66, así que el tipo es el 18 %: 1.000,00 × 18 % = 180,00 euros.
  definition result.adaptation_expenses equals $1,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: |1960-02-29|
      -- reference_date: |2026-02-28|
    }).completed_age
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $180.00
```

## 5. Artículo 14 ter.2 — discapacidad del familiar que convive y límite de renta de 35.735 euros

```catala
#[test]
declaration scope Test_W2CA07_Art14ter_Renta_Conviviente_Frontera_Inferior:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Renta_Conviviente_Frontera_Inferior:
  # Frontera `u - 0,01` de la renta: 35.734,99 euros dan derecho; el familiar tiene 70 años, así que
  # el tipo es el 18 % y 1.000,00 × 18 % = 180,00 euros.
  definition result.adaptation_expenses equals $1,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 45
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 70
  definition result.cohabiting_disabled_person_non_exempt_income equals $35,734.99
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $180.00

#[test]
declaration scope Test_W2CA07_Art14ter_Renta_Conviviente_En_El_Umbral:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Renta_Conviviente_En_El_Umbral:
  # Frontera `u`: «no ... superiores a 35.735 euros» es `<=` (ADR 003 §1.1), así que 35.735,00 euros
  # exactos siguen dando derecho a la deducción del 18 %.
  definition result.adaptation_expenses equals $1,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 45
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 70
  definition result.cohabiting_disabled_person_non_exempt_income equals $35,735.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $180.00

#[test]
declaration scope Test_W2CA07_Art14ter_Renta_Conviviente_Frontera_Superior:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Renta_Conviviente_Frontera_Superior:
  # Frontera `u + 0,01`: con 35.735,01 euros de renta el familiar no cualifica y no hay deducción.
  definition result.adaptation_expenses equals $1,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 45
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 70
  definition result.cohabiting_disabled_person_non_exempt_income equals $35,735.01
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $0.00

#[test]
declaration scope Test_W2CA07_Art14ter_Renta_Conviviente_Edad_64:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Renta_Conviviente_Edad_64:
  # El familiar que convive tiene 64 años: la edad del 18 % se mide sobre él (art. 14 ter.2, párrafo
  # segundo), así que el tipo es el 14 %: 1.000,00 × 14 % = 140,00 euros.
  definition result.adaptation_expenses equals $1,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 45
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 64
  definition result.cohabiting_disabled_person_non_exempt_income equals $30,000.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $140.00

#[test]
declaration scope Test_W2CA07_Art14ter_Renta_Conviviente_Negativa:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Renta_Conviviente_Negativa:
  # Clase `negative_money`: una renta negativa —rendimientos con pérdida— está por debajo de los
  # 35.735 euros y no retira el derecho; el familiar tiene 70 años, así que el tipo es el 18 %.
  definition result.adaptation_expenses equals $1,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 45
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 70
  definition result.cohabiting_disabled_person_non_exempt_income equals -$1,000.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $180.00
```

## 6. Artículo 14 ter.6 — prorrateo de la base máxima entre los contribuyentes con derecho

```catala
#[test]
declaration scope Test_W2CA07_Art14ter_Prorrata_Dos_Contribuyentes:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Prorrata_Dos_Contribuyentes:
  # 15.000,00 entre dos contribuyentes son 7.500,00 de base máxima; 7.500,00 × 14 % = 1.050,00 euros.
  definition result.adaptation_expenses equals $10,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 2
  assertion result.disability_home_adaptation_deduction = $1,050.00

#[test]
declaration scope Test_W2CA07_Art14ter_Prorrata_Cuatro_Contribuyentes:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Prorrata_Cuatro_Contribuyentes:
  # 15.000,00 entre cuatro son 3.750,00 de base máxima; 5.000,00 se acotan en 3.750,00 y el 14 % da
  # 525,00 euros.
  definition result.adaptation_expenses equals $5,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 4
  assertion result.disability_home_adaptation_deduction = $525.00

#[test]
declaration scope Test_W2CA07_Art14ter_Prorrata_Divisor_Cero:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction

scope Test_W2CA07_Art14ter_Prorrata_Divisor_Cero:
  # Clase `zero_divisor`: el número de contribuyentes no puede ser cero —dato fuera de dominio del
  # llamador— y el divisor se blinda con `Integer.max of (…, 1)` (ADR 003 §3.e.2). La base máxima no
  # se prorratea y 10.000,00 × 14 % = 1.400,00 euros.
  definition result.adaptation_expenses equals $10,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0
  definition result.taxpayers_sharing_deduction_base equals 0
  assertion result.disability_home_adaptation_deduction = $1,400.00
```

## 7. Artículo 14 quater — límite conjunto del 15 % y reparto a prorrata del exceso

```catala
#[test]
declaration scope Test_W2CA07_Art14quater_Caso_De_Control_Adr_006:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap

scope Test_W2CA07_Art14quater_Caso_De_Control_Adr_006:
  # Caso de control de ADR 006 §4: cuota íntegra 800,00 -> límite 120,00; suma 130,00; factor
  # 120/130 = 0,923076923; los cuatro redondeos suman 119,99 y el céntimo residual va a la mayor
  # (art. 6, 60,00), que pasa a 55,39. Total aplicado: exactamente 120,00.
  definition result.housing_deductions equals [$60.00; $10.00; $40.00; $20.00]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = [$55.39; $9.23; $36.92; $18.46]
  assertion result.applied_housing_deductions_total = $120.00

#[test]
declaration scope Test_W2CA07_Art14quater_Sin_Recorte:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap

scope Test_W2CA07_Art14quater_Sin_Recorte:
  # Suma 120,00 igual al límite: no hay recorte y las dos deducciones se aplican íntegras.
  definition result.housing_deductions equals [$100.00; $20.00]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = [$100.00; $20.00]
  assertion result.applied_housing_deductions_total = $120.00

#[test]
declaration scope Test_W2CA07_Art14quater_Suma_Exacta_Al_Limite:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap

scope Test_W2CA07_Art14quater_Suma_Exacta_Al_Limite:
  # Frontera del tope: suma 120,00 = 15 % de 800,00. Factor 1 y ninguna deducción se recorta.
  definition result.housing_deductions equals [$60.00; $40.00; $20.00]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = [$60.00; $40.00; $20.00]
  assertion result.applied_housing_deductions_total = $120.00

#[test]
declaration scope Test_W2CA07_Art14quater_Suma_Un_Centimo_Por_Encima:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap

scope Test_W2CA07_Art14quater_Suma_Un_Centimo_Por_Encima:
  # Frontera del tope: suma 120,01, un céntimo por encima del límite. Los tres redondeos suman
  # 120,01, así que el residual es negativo y se resta de la mayor (60,00 -> 59,99). Total: 120,00.
  definition result.housing_deductions equals [$60.00; $40.00; $20.01]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = [$59.99; $40.00; $20.01]
  assertion result.applied_housing_deductions_total = $120.00

#[test]
declaration scope Test_W2CA07_Art14quater_Residual_Positivo_Con_Empate:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap

scope Test_W2CA07_Art14quater_Residual_Positivo_Con_Empate:
  # Cuota íntegra 6,67 -> límite 1,00 euro; suma 3,00; factor 1/3 = 0,333333, y los tres sumandos
  # redondean a 0,33 (suma 0,99). El céntimo residual va a la mayor: hay empate entre las tres, así
  # que se queda la del artículo de número menor, que es la primera de la lista (0,33 -> 0,34).
  # Total aplicado: exactamente 1,00.
  definition result.housing_deductions equals [$1.00; $1.00; $1.00]
  definition result.regional_gross_tax equals $6.67
  assertion result.applied_housing_deductions = [$0.34; $0.33; $0.33]
  assertion result.applied_housing_deductions_total = $1.00

#[test]
declaration scope Test_W2CA07_Art14quater_Lista_Vacia:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap

scope Test_W2CA07_Art14quater_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin deducciones del bloque no hay nada que repartir.
  definition result.housing_deductions equals []
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = []
  assertion result.applied_housing_deductions_total = $0.00

#[test]
declaration scope Test_W2CA07_Art14quater_Lista_De_Un_Elemento:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap

scope Test_W2CA07_Art14quater_Lista_De_Un_Elemento:
  # Clase `empty_and_singleton_list`: una sola deducción de 100,00 por debajo del límite de 120,00.
  definition result.housing_deductions equals [$100.00]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = [$100.00]
  assertion result.applied_housing_deductions_total = $100.00

#[test]
declaration scope Test_W2CA07_Art14quater_Importe_Negativo:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap

scope Test_W2CA07_Art14quater_Importe_Negativo:
  # Clase `negative_money`: un importe negativo se acota en `$0` y no resta del resto; sólo queda el
  # sumando de 200,00, que se recorta a 120,00 (15 % de 800,00 es el límite de 120,00 y el factor es
  # 120/200 = 0,6).
  definition result.housing_deductions equals [-$50.00; $200.00]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = [$0.00; $120.00]
  assertion result.applied_housing_deductions_total = $120.00

#[test]
declaration scope Test_W2CA07_Art14quater_Suma_Cero:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap

scope Test_W2CA07_Art14quater_Suma_Cero:
  # Clase `zero_divisor`: con la suma a cero no hay división que reventar en el factor; las dos
  # deducciones son nulas y el total también.
  definition result.housing_deductions equals [$0.00; $0.00]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = [$0.00; $0.00]
  assertion result.applied_housing_deductions_total = $0.00

#[test]
declaration scope Test_W2CA07_Art14quater_Cuota_Frontera_Inferior:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap

scope Test_W2CA07_Art14quater_Cuota_Frontera_Inferior:
  # Frontera `u - 0,01` del 15 %: cuota íntegra 799,99 -> límite 119,9985 -> 120,00 euros, así que la
  # suma de 120,00 cabe justa y no hay recorte.
  definition result.housing_deductions equals [$100.00; $20.00]
  definition result.regional_gross_tax equals $799.99
  assertion result.applied_housing_deductions = [$100.00; $20.00]
  assertion result.applied_housing_deductions_total = $120.00

#[test]
declaration scope Test_W2CA07_Art14quater_Cuota_Frontera_Superior:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap

scope Test_W2CA07_Art14quater_Cuota_Frontera_Superior:
  # Frontera `u + 0,01` del 15 %: cuota íntegra 800,01 -> límite 120,0015 -> 120,00 euros; la misma
  # suma de 120,00 cabe justa.
  definition result.housing_deductions equals [$100.00; $20.00]
  definition result.regional_gross_tax equals $800.01
  assertion result.applied_housing_deductions = [$100.00; $20.00]
  assertion result.applied_housing_deductions_total = $120.00

#[test]
declaration scope Test_W2CA07_Art14quater_Cuota_Cero:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap

scope Test_W2CA07_Art14quater_Cuota_Cero:
  # Sin cuota íntegra autonómica el límite es `$0` y ningún importe del bloque se aplica; el reparto a
  # prorrata deja la suma exactamente en el límite.
  definition result.housing_deductions equals [$60.00; $40.00]
  definition result.regional_gross_tax equals $0
  assertion result.applied_housing_deductions = [$0.00; $0.00]
  assertion result.applied_housing_deductions_total = $0.00
```
