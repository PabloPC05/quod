> Using CastileLaMancha_housing_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CM-09. Intereses de la primera vivienda (art. 12), zonas rurales (art. 12 ter) y ahorro-inversión (art. 12 octies)

Los umbrales del texto legal que caen en este ticket se prueban en sus tres puntos de frontera
(`u - 0,01`, `u` y `u + 0,01`); los que se miden en años o en habitantes se prueban en `u - 1`, `u` y
`u + 1`, y las edades en `u - 1`, `u` y `u + 1`. Cada base se prueba además en `$0` y en `$0.01`.

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$12,500.00` | art. 12.a), límite individual del tramo de 150 euros | suma de las bases imponibles | 150,00 euros en 12.499,99 y en 12.500,00; 100,00 en 12.500,01 |
| `$27,000.00` | art. 12.b), límite individual | suma de las bases imponibles | 100,00 euros en 26.999,99 y en 27.000,00; `$0` en 27.000,01 |
| `$25,000.00` | art. 12.a), límite conjunto del tramo de 150 euros | suma de las bases imponibles | 150,00 euros en 24.999,99 y en 25.000,00; 100,00 en 25.000,01 |
| `$36,000.00` | art. 12.b) y art. 12 octies.5, límite conjunto | suma de las bases imponibles | art. 12: 100,00 euros en 35.999,99 y en 36.000,00; `$0` en 36.000,01. Art. 12 octies: 750,00 euros en 35.999,99 y en 36.000,00; `$0` en 36.000,01 |
| `$22,946.00` | art. 12 quater.1.a), base liquidable del traslado de vivienda (umbral ajeno a estos tres artículos que el fragmento declara) | suma de las bases imponibles del art. 12 | 100,00 euros en 22.945,99, 22.946,00 y 22.946,01: no es un umbral de estos artículos y la deducción no cambia (sección 8) |
| `$31,485.00` | art. 12 quater.1.a), límite conjunto del traslado de vivienda (umbral ajeno a estos tres artículos que el fragmento declara) | suma de las bases imponibles del art. 12 en tributación conjunta | 100,00 euros en 31.484,99, 31.485,00 y 31.485,01: tampoco es un umbral de estos artículos (sección 8) |
| `40 años` | art. 12, «menores de 40 años» | edad cumplida a la fecha de devengo | 39 años da derecho; 40 y 41 no (`< 40`, ADR 003 §1.1) |
| `$180,000.00` | art. 12 ter.2, base máxima total de la vivienda | base máxima total repartida por titularidad | el tope anual de 12.000 euros lo absorbe en el ejercicio (1.800,00 euros en los tres puntos), y se ve cuando la cuota de titularidad lo reduce por debajo de 12.000 euros (9.000,00 de base con el 5 % de titularidad → 1.350,00 euros) |
| `$12,000.00` | art. 12 ter.2, base máxima anual | base de la deducción | 1.800,00 euros en 11.999,99, 12.000,00 y 12.000,01; y también con 800.000,00 de inversión, donde sin el tope serían 27.000,00 |
| `5.000 habitantes` | art. 12 ter.1.a), «población … inferior a 5.000 habitantes» | población del padrón | 4.999 habitantes da derecho; 5.000 y 5.001 no (`< 5.000`, ADR 003 §1.1) |
| `$27,000.00` | art. 12 octies.5, límite individual | suma de las bases imponibles | 750,00 euros en 26.999,99 y en 27.000,00; `$0` en 27.000,01 |
| `$750.00` | art. 12 octies.2, deducción máxima anual | importe de la deducción | 749,99 euros con 4.999,93 de aportación; 750,00 con 5.000,00 y con 5.000,01 |
| `36 años` | art. 12 octies.1 y 3.a) | edad cumplida a la fecha de devengo | 35 y 36 años dan derecho —las aportaciones del ejercicio en que se cumplen los 36 son deducibles (art. 12 octies.3.a)—; 37 no |
| `15 %` | art. 12 ter.1 y art. 12 octies.1 | coeficiente de las dos deducciones | 15 % de 1.000,00 = 150,00 euros (art. 12 ter) y 15 % de 2.000,00 = 300,00 euros (art. 12 octies) |

La clase de entrada del ticket se cubre así:

- `negative_money`: una base imponible general negativa —supuesto legal de los arts. 48.a y 50.3
  LIRPF— se conserva con su signo, el límite de base imponible se cumple igual y la deducción no se
  altera (ADR 003 §4.1). Una cantidad satisfecha, depositada o invertida negativa es un dato fuera de
  dominio del llamador y la salida se acota en `$0`, porque ninguna deducción en cuota puede ser
  negativa (ADR 003 §4.1, regla de las deducciones).

Los dos últimos umbrales de la tabla —22.946 y 31.485 euros— son de otro artículo y se prueban como
puntos de continuidad en la sección 8: el fragmento del Planner los declara en este ticket, pero la
letra de los arts. 12, 12 ter y 12 octies no los usa.

Los importes esperados están calculados a mano desde los arts. 12, 12 ter y 12 octies de la Ley 8/2013,
con una sola conversión a `money` por deducción (ADR 003 §3.d.1): art. 12, `min(100 % × intereses;
150 o 100)`, sin ningún producto; art. 12 ter, `15 % × min(12.000; min(base máxima total; cantidades))`;
art. 12 octies, `min(15 % × aportación; 750)`.

## 1. Artículo 12 — suma de las bases imponibles en el límite individual (12.500 y 27.000 euros)

```catala
#[test]
declaration scope Test_W2CM09_Art12_Tramo150_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Tramo150_Frontera_Inferior:
  # Frontera `u - 0,01` del tramo de 150 euros: 12.499,99 entra en la letra a) y el límite es 150,00.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $150.00

#[test]
declaration scope Test_W2CM09_Art12_Tramo150_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Tramo150_En_El_Umbral:
  # Frontera `u`: «no sea superior a 12.500 euros» es `<=`, así que 12.500,00 sigue en la letra a).
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $150.00

#[test]
declaration scope Test_W2CM09_Art12_Tramo150_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Tramo150_Frontera_Superior:
  # Frontera `u + 0,01`: con 12.500,01 la letra a) ya no aplica y el límite baja al de la letra b).
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $100.00

#[test]
declaration scope Test_W2CM09_Art12_Limite100_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Limite100_Frontera_Inferior:
  # Frontera `u - 0,01` del límite individual de la letra b): 26.999,99 de base imponible general,
  # sin base del ahorro, sigue dando 100,00 euros.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $100.00

#[test]
declaration scope Test_W2CM09_Art12_Limite100_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Limite100_En_El_Umbral:
  # Frontera `u`: 27.000,00 exactos en la base imponible general todavía entran en la letra b)
  # (`<=`).
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $100.00

#[test]
declaration scope Test_W2CM09_Art12_Limite100_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Limite100_Frontera_Superior:
  # Frontera `u + 0,01`: con 27.000,01 la suma de las bases supera el límite de la letra b) y no hay
  # deducción.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00
```

## 2. Artículo 12 — suma de las bases imponibles en el límite conjunto (25.000 y 36.000 euros)

```catala
#[test]
declaration scope Test_W2CM09_Art12_Conjunta_Tramo150_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Conjunta_Tramo150_Frontera_Inferior:
  # Frontera `u - 0,01` del tramo de 150 euros en tributación conjunta.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $150.00

#[test]
declaration scope Test_W2CM09_Art12_Conjunta_Tramo150_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Conjunta_Tramo150_En_El_Umbral:
  # Frontera `u`: 25.000,00 de base imponible general en conjunta siguen en la letra a).
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $150.00

#[test]
declaration scope Test_W2CM09_Art12_Conjunta_Tramo150_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Conjunta_Tramo150_Frontera_Superior:
  # Frontera `u + 0,01`: 25.000,01 en conjunta baja el límite a 100,00 euros.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $100.00

#[test]
declaration scope Test_W2CM09_Art12_Conjunta_Limite100_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Conjunta_Limite100_Frontera_Inferior:
  # Frontera `u - 0,01` del límite conjunto de la letra b): 35.999,99 dan 100,00 euros.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $35,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $100.00

#[test]
declaration scope Test_W2CM09_Art12_Conjunta_Limite100_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Conjunta_Limite100_En_El_Umbral:
  # Frontera `u`: 36.000,00 en conjunta todavía dan derecho (letra b).
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $100.00

#[test]
declaration scope Test_W2CM09_Art12_Conjunta_Limite100_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Conjunta_Limite100_Frontera_Superior:
  # Frontera `u + 0,01`: 36.000,01 en conjunta dejan la deducción en `$0`.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $36,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $0.00
```

## 3. Artículo 12 — edad, interés variable y cuantía de los intereses

```catala
#[test]
declaration scope Test_W2CM09_Art12_Edad_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Edad_Frontera_Inferior:
  # Frontera `u - 1`: con 39 años cumplidos a la fecha de devengo hay derecho.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 39
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $150.00

#[test]
declaration scope Test_W2CM09_Art12_Edad_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Edad_En_El_Umbral:
  # Frontera `u`: «menores de 40 años» es `< 40` (ADR 003 §1.1), así que 40 años exactos no dan
  # derecho.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 40
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12_Edad_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Edad_Frontera_Superior:
  # Frontera `u + 1`: con 41 años tampoco hay derecho.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 41
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12_Interes_Fijo:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Interes_Fijo:
  # Art. 12: «siempre que el préstamo o crédito sea a interés variable». Un préstamo a interés fijo no
  # da derecho aunque se cumplan la edad y el límite de base imponible.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12_Intereses_Por_Debajo_Del_Limite:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Intereses_Por_Debajo_Del_Limite:
  # Art. 12 y Manual de Renta 2025: la deducción es el 100 por 100 de los intereses, así que con
  # 149,99 euros satisfechos el límite de 150,00 no llega a aplicarse.
  definition result.mortgage_interest_amounts_paid equals $149.99
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $149.99

#[test]
declaration scope Test_W2CM09_Art12_Intereses_En_El_Limite:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Intereses_En_El_Limite:
  # Frontera del límite de la letra a): 150,00 euros de intereses se deducen íntegros.
  definition result.mortgage_interest_amounts_paid equals $150.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $150.00

#[test]
declaration scope Test_W2CM09_Art12_Intereses_Cero:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Intereses_Cero:
  # Base `$0`: sin intereses satisfechos no hay deducción.
  definition result.mortgage_interest_amounts_paid equals $0.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12_Intereses_Un_Centimo:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Intereses_Un_Centimo:
  # Base `$0.01`: un céntimo de intereses se deduce íntegro, sin producto que redondear.
  definition result.mortgage_interest_amounts_paid equals $0.01
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.01

#[test]
declaration scope Test_W2CM09_Art12_Base_General_Negativa:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Base_General_Negativa:
  # Clase `negative_money`: una base imponible general negativa (arts. 48.a y 50.3 LIRPF) se conserva
  # con su signo y la suma −1.000,00 + 13.000,00 = 12.000,00 entra en la letra a) (ADR 003 §4.1).
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $150.00

#[test]
declaration scope Test_W2CM09_Art12_Intereses_Negativos:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Intereses_Negativos:
  # Clase `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del llamador
  # y la deducción se acota en `$0` (ADR 003 §4.1, regla de las deducciones).
  definition result.mortgage_interest_amounts_paid equals -$500.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $0.00
```

## 4. Artículo 12 ter — base máxima anual de 12.000 euros

```catala
#[test]
declaration scope Test_W2CM09_Art12Ter_Base_Anual_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Base_Anual_Frontera_Inferior:
  # Frontera `u - 0,01` de la base máxima anual: 11.999,99 × 15 % = 1.799,9985, que redondea a
  # 1.800,00 euros porque la cadena se convierte a `money` una sola vez (ADR 003 §3.d.1).
  definition result.housing_investment_amounts_paid equals $11,999.99
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Base_Anual_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Base_Anual_En_El_Umbral:
  # Frontera `u`: 12.000,00 de base anual dan 1.800,00 euros exactos.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Base_Anual_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Base_Anual_Frontera_Superior:
  # Frontera `u + 0,01`: 12.000,01 se acotan en la base máxima anual y el 15 % vuelve a dar 1.800,00.
  definition result.housing_investment_amounts_paid equals $12,000.01
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Base_Anual_Con_Inversion_Alta:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Base_Anual_Con_Inversion_Alta:
  # El tope anual de 12.000 euros es el que muerde aquí: sin él la base sería de 180.000 euros y la
  # deducción de 27.000,00.
  definition result.housing_investment_amounts_paid equals $800,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00
```

## 5. Artículo 12 ter — base máxima total de 180.000 euros y cuota de titularidad

```catala
#[test]
declaration scope Test_W2CM09_Art12Ter_Base_Total_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Base_Total_Frontera_Inferior:
  # Frontera `u - 0,01` de la base máxima total de la vivienda: con la titularidad íntegra, el tope
  # anual de 12.000 euros absorbe el de 180.000 y la deducción sigue siendo 1.800,00.
  definition result.housing_investment_amounts_paid equals $179,999.99
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Base_Total_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Base_Total_En_El_Umbral:
  # Frontera `u` de la base máxima total: 180.000,00 euros de inversión con la titularidad íntegra.
  definition result.housing_investment_amounts_paid equals $180,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Base_Total_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Base_Total_Frontera_Superior:
  # Frontera `u + 0,01`: 180.000,01 se acotan en la base máxima total de la vivienda.
  definition result.housing_investment_amounts_paid equals $180,000.01
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Base_Total_Prorrateada:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Base_Total_Prorrateada:
  # Art. 12 ter.2 y Manual de Renta 2025: el tope de 180.000 euros está «referido a la vivienda» y se
  # reparte por titularidad. Con el 5 % de titularidad el tope es de 9.000,00 euros, que quedan por
  # debajo del tope anual y fijan la base: 15 % × 9.000,00 = 1.350,00.
  definition result.housing_investment_amounts_paid equals $20,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 0.05
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,350.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Cuota_Titularidad_Cero:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Cuota_Titularidad_Cero:
  # Una cuota de titularidad nula deja el tope de la vivienda en `$0` y no hay base (ADR 003 §3.e.2).
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 0.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Cuota_Titularidad_Por_Encima_De_Uno:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Cuota_Titularidad_Por_Encima_De_Uno:
  # Una cuota de titularidad de 1,5 es un dato fuera de dominio del llamador y se acota en 1 (ADR 003
  # §3.e.2): el tope de la vivienda no puede ampliarse por encima de 180.000 euros.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.5
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Cuota_Titularidad_Negativa:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Cuota_Titularidad_Negativa:
  # Una cuota negativa también es un dato fuera de dominio y se acota en 0 (ADR 003 §3.e.2).
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals -0.5
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

## 6. Artículo 12 ter — población del municipio, zona, patrimonio y minoraciones

```catala
#[test]
declaration scope Test_W2CM09_Art12Ter_Poblacion_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Poblacion_Frontera_Inferior:
  # Frontera `u - 1`: con 4.999 habitantes el municipio entra en el art. 12 ter.1.a).
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 4999
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,800.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Poblacion_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Poblacion_En_El_Umbral:
  # Frontera `u`: «inferior a 5.000 habitantes» es `< 5.000` (ADR 003 §1.1), así que 5.000 exactos no
  # dan derecho.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 5000
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Poblacion_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Poblacion_Frontera_Superior:
  # Frontera `u + 1`: con 5.001 habitantes tampoco hay deducción.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 5001
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Fuera_De_Zona:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Fuera_De_Zona:
  # Art. 12 ter.1.a): un municipio que no está en las zonas del art. 12 de la Ley 2/2021 no da derecho
  # aunque cumpla la población.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals false
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Patrimonio_No_Incrementado:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Patrimonio_No_Incrementado:
  # Art. 12 ter.5: si el patrimonio comprobado no crece al menos en la inversión realizada, no hay
  # deducción.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals false
  assertion result.rural_home_acquisition_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Subvenciones_De_La_Junta:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Subvenciones_De_La_Junta:
  # Art. 12 ter.2: la base máxima total se minora en las subvenciones recibidas: 12.000,00 − 2.000,00
  # = 10.000,00 de base; 15 % × 10.000,00 = 1.500,00.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $2,000.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,500.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Viviendas_Anteriores:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Viviendas_Anteriores:
  # Art. 12 ter.3: la base se minora en las cantidades ya deducidas por viviendas anteriores:
  # 12.000,00 − 1.000,00 = 11.000,00 de base; 15 % = 1.650,00.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $1,000.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $1,650.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Subvencion_Agota_La_Base:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Subvencion_Agota_La_Base:
  # Art. 12 ter.2: una subvención que iguala la inversión deja la base en `$0` y no hay deducción.
  definition result.housing_investment_amounts_paid equals $12,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $12,000.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Quince_Por_Ciento:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Quince_Por_Ciento:
  # Art. 12 ter.1: el 15 por 100 de 1.000,00 euros satisfechos son 150,00 euros.
  definition result.housing_investment_amounts_paid equals $1,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $150.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Inversion_Cero:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Inversion_Cero:
  # Base `$0`: sin cantidades satisfechas no hay deducción.
  definition result.housing_investment_amounts_paid equals $0.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Inversion_Un_Centimo:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Inversion_Un_Centimo:
  # Base `$0.01`: 15 % × 0,01 = 0,0015, que no llega al céntimo y queda en `$0.00`.
  definition result.housing_investment_amounts_paid equals $0.01
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Ter_Inversion_Negativa:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaRuralHomeAcquisitionDeduction

scope Test_W2CM09_Art12Ter_Inversion_Negativa:
  # Clase `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del llamador
  # y la deducción se acota en `$0` (ADR 003 §4.1, regla de las deducciones).
  definition result.housing_investment_amounts_paid equals -$1,000.00
  definition result.municipality_population equals 1500
  definition result.municipality_in_article_12_zone equals true
  definition result.ownership_share equals 1.0
  definition result.previous_deducted_investment_amounts equals $0.00
  definition result.regional_subsidies_received equals $0.00
  definition result.patrimony_increase_met equals true
  assertion result.rural_home_acquisition_deduction = $0.00
```

## 7. Artículo 12 octies — base imponible, edad, saldo y cuantías depositadas

```catala
#[test]
declaration scope Test_W2CM09_Art12Octies_Limite_Individual_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Limite_Individual_Frontera_Inferior:
  # Frontera `u - 0,01` del límite individual del art. 12 octies.5: 26.999,99 de base imponible
  # general, sin base del ahorro, dan derecho.
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $750.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Limite_Individual_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Limite_Individual_En_El_Umbral:
  # Frontera `u`: 27.000,00 exactos entran (`<=`, ADR 003 §1.1).
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $750.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Limite_Individual_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Limite_Individual_Frontera_Superior:
  # Frontera `u + 0,01`: con 27.000,01 no hay derecho.
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Limite_Conjunto_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Limite_Conjunto_Frontera_Inferior:
  # Frontera `u - 0,01` del límite conjunto: 35.999,99 de base imponible general dan derecho.
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $35,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.home_savings_deduction = $750.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Limite_Conjunto_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Limite_Conjunto_En_El_Umbral:
  # Frontera `u`: 36.000,00 exactos entran.
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.home_savings_deduction = $750.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Limite_Conjunto_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Limite_Conjunto_Frontera_Superior:
  # Frontera `u + 0,01`: con 36.000,01 en conjunta no hay derecho.
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $36,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.home_savings_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Maximo_Anual_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Maximo_Anual_Frontera_Inferior:
  # Frontera `u - 0,01` del tope anual: 15 % × 4.999,93 = 749,9895, que redondea a 749,99 euros y aún
  # no toca el tope de 750,00.
  definition result.account_deposits_amounts equals $4,999.93
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $749.99

#[test]
declaration scope Test_W2CM09_Art12Octies_Maximo_Anual_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Maximo_Anual_En_El_Umbral:
  # Frontera `u`: 15 % × 5.000,00 = 750,00 euros exactos.
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $750.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Maximo_Anual_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Maximo_Anual_Frontera_Superior:
  # Frontera `u + 0,01`: con 5.000,01 depositados el tope anual absorbe el exceso y siguen 750,00.
  definition result.account_deposits_amounts equals $5,000.01
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $750.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Edad_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Edad_Frontera_Inferior:
  # Frontera `u - 1`: 35 años dan derecho sin necesidad de la precisión del art. 12 octies.3.a).
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 35
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $750.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Edad_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Edad_En_El_Umbral:
  # Frontera `u`: el art. 12 octies.3.a) incluye las aportaciones del ejercicio en que se cumplen los
  # 36 años, así que con 36 años cumplidos a la fecha de devengo todavía hay derecho.
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 36
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $750.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Edad_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Edad_Frontera_Superior:
  # Frontera `u + 1`: con 37 años cumplidos el ejercicio ya no es el del cumplimiento de los 36 y no
  # hay deducción.
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 37
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Saldo_No_Incrementado:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Saldo_No_Incrementado:
  # Art. 12 octies.3.c): si el saldo de la cuenta no crece al menos en el importe deducido, no hay
  # deducción.
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Quince_Por_Ciento:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Quince_Por_Ciento:
  # Art. 12 octies.1: el 15 por 100 de 2.000,00 euros depositados son 300,00 euros.
  definition result.account_deposits_amounts equals $2,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $300.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Aportacion_Cero:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Aportacion_Cero:
  # Base `$0`: sin cantidades depositadas no hay deducción.
  definition result.account_deposits_amounts equals $0.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Aportacion_Un_Centimo:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Aportacion_Un_Centimo:
  # Base `$0.01`: 15 % × 0,01 = 0,0015, que no llega al céntimo y queda en `$0.00`.
  definition result.account_deposits_amounts equals $0.01
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Aportacion_Negativa:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Aportacion_Negativa:
  # Clase `negative_money`: una aportación negativa es un dato fuera de dominio del llamador y la
  # deducción se acota en `$0` (ADR 003 §4.1, regla de las deducciones).
  definition result.account_deposits_amounts equals -$100.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $0.00

#[test]
declaration scope Test_W2CM09_Art12Octies_Base_General_Negativa:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaHomeSavingsAccountDeduction

scope Test_W2CM09_Art12Octies_Base_General_Negativa:
  # Clase `negative_money`: la base general negativa se conserva con su signo (ADR 003 §4.1) y la suma
  # −2.000,00 + 20.000,00 = 18.000,00 cumple el límite del art. 12 octies.5.
  definition result.account_deposits_amounts equals $5,000.00
  definition result.taxpayer_age equals 30
  definition result.account_balance_increase_met equals true
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.home_savings_deduction = $750.00
```

## 8. Artículo 12 — puntos de continuidad del umbral del art. 12 quater (22.946 y 31.485 euros)

El `boundary_thresholds` del ticket declara también 22.946 y 31.485 euros, que son los límites de base
liquidable del art. 12 quater.1.a) —traslado de la vivienda habitual, ticket W2-CM-11— y no un umbral de
los arts. 12, 12 ter ni 12 octies. Se prueban aquí como puntos de continuidad: en los tres puntos de
cada uno la deducción del art. 12 se mantiene en el límite de 100 euros de la letra b), de modo que el
fichero cubre las fronteras que declara el fragmento y deja constancia de que esos importes no cambian
el resultado de este módulo.

```catala
#[test]
declaration scope Test_W2CM09_Art12_Quater_Individual_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Quater_Individual_Frontera_Inferior:
  # 22.945,99 de base imponible general: por encima de 12.500 y por debajo de 27.000, el art. 12 da
  # 100,00 euros. El valor no es un umbral de este artículo (lo es del art. 12 quater.1.a), W2-CM-11).
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $22,945.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $100.00

#[test]
declaration scope Test_W2CM09_Art12_Quater_Individual_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Quater_Individual_En_El_Umbral:
  # 22.946,00 exactos: la continuidad se mantiene y la deducción sigue en 100,00 euros.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $22,946.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $100.00

#[test]
declaration scope Test_W2CM09_Art12_Quater_Individual_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Quater_Individual_Frontera_Superior:
  # 22.946,01 tampoco cambia nada en el art. 12: 100,00 euros.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $22,946.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_home_interest_deduction = $100.00

#[test]
declaration scope Test_W2CM09_Art12_Quater_Conjunta_Frontera_Inferior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Quater_Conjunta_Frontera_Inferior:
  # 31.484,99 en tributación conjunta: por encima de 25.000 y por debajo de 36.000, el art. 12 da
  # 100,00 euros. El valor es un umbral del art. 12 quater.1.a) (W2-CM-11), no de este artículo.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $31,484.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $100.00

#[test]
declaration scope Test_W2CM09_Art12_Quater_Conjunta_En_El_Umbral:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Quater_Conjunta_En_El_Umbral:
  # 31.485,00 exactos: la deducción del art. 12 sigue en 100,00 euros.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $31,485.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $100.00

#[test]
declaration scope Test_W2CM09_Art12_Quater_Conjunta_Frontera_Superior:
  output result scope CastileLaMancha_housing_deductions.CastileLaManchaFirstHomeInterestDeduction

scope Test_W2CM09_Art12_Quater_Conjunta_Frontera_Superior:
  # 31.485,01 tampoco mueve el límite de la letra b) del art. 12: 100,00 euros.
  definition result.mortgage_interest_amounts_paid equals $300.00
  definition result.taxpayer_age equals 35
  definition result.variable_interest_loan equals true
  definition result.general_tax_base equals $31,485.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_home_interest_deduction = $100.00
```
