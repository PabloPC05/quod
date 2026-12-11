> Using CastileAndLeon_housing_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CL-09 Deducciones en materia de vivienda: adquisición por jóvenes en el medio rural y rehabilitaciones (arts. 7.1, 7.2 y 7.3)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del
módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla,
el hallazgo es que el módulo o la `catala-metadata` congelada están mal, y se escala con el
cierre JSON del ticket. Los escenarios no se copian entre sí: cada uno lleva su propio
cálculo al lado, repetido desde el BOE, y ningún valor esperado se ha arrastrado del caso
vecino.

Texto fijado: `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (BOCL-h-2013-90254,
commit `fc8b325b6bc25f43f1be19f97fd7af0dec512274`), artículo 7, apartados 1 (líneas 306-322),
2 (líneas 324-338) y 3 (líneas 340-352), con el concepto de rehabilitación del apartado 6
(líneas 364-366), las definiciones de las letras e), f) y g) del apartado 10.2 (líneas
486-490) y el límite de renta del apartado 10.1. La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/castilla_y_leon.json`, con
huella `961a19fa625a017db18dd81317a02f34f053059f166468dd5823faa98f3b32ed`.

## 0. Texto de los artículos probados (cita literal)

**Artículo 7.1. Por adquisición o rehabilitación de la vivienda habitual por jóvenes en el
medio rural.**

Los contribuyentes que durante el período impositivo satisfagan cantidades por la adquisición o rehabilitación de la vivienda que vaya a constituir su residencia habitual en el territorio de la Comunidad de Castilla y León podrán deducirse el 15 % de las cantidades satisfechas siempre que se cumplan, simultáneamente, los siguientes requisitos:

a) Que los contribuyentes tengan su residencia habitual en la Comunidad de Castilla y León y que a la fecha de devengo del impuesto tengan menos de 36 años.

b) Que se trate de su primera vivienda.

c) Que la vivienda esté situada en un municipio o en una entidad local menor de la Comunidad de Castilla y León que en el momento de la adquisición o rehabilitación no exceda de 10.000 habitantes, con carácter general, o de 3.000 habitantes, si dista menos de 30 kilómetros de la capital de la provincia, y tenga un valor, a efectos del impuesto que grave su adquisición, menor de 150.000,00 euros.

d) Que se trate de una vivienda de nueva construcción o de una rehabilitación conforme al concepto establecido en el apartado 6 de este artículo.

e) Que la adquisición o rehabilitación de la vivienda se produzca a partir del 1 de enero de 2023.

La base máxima de esta deducción será de 10.000 euros anuales y estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de Medidas de Reforma Económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

**Artículo 7.2. Por actuaciones de rehabilitación subvencionadas en el marco de planes
estatales o autonómicos de vivienda destinadas a la mejora de la eficiencia energética, la
sostenibilidad y la adecuación a la discapacidad de la vivienda habitual.**

Los contribuyentes que realicen actuaciones de rehabilitación de viviendas situadas en la Comunidad de Castilla y León que constituyan o vayan a constituir su vivienda habitual y que sean subvencionadas en el marco de programas regulados en planes estatales o autonómicos de vivienda, podrán deducirse el 15 % de las siguientes inversiones:

La base de esta deducción estará constituida por las cantidades realmente satisfechas por el contribuyente para la realización de las inversiones, con el límite máximo de 20.000 euros.

La deducción se practicará en el ejercicio en el que se perciba el pago de la subvención concedida para la actuación de rehabilitación de la vivienda habitual, en los términos previstos en la normativa reguladora de la citada subvención.

**Artículo 7.3. Por rehabilitación de viviendas en el medio rural destinadas a su alquiler.**

Los contribuyentes que realicen actuaciones de rehabilitación de viviendas que cumplan los requisitos establecidos en la letra c) del apartado 1 de este artículo podrán deducirse el 15 % de las cantidades invertidas cuando concurran las siguientes condiciones:

c) Que el importe del alquiler mensual no supere los 300 euros.

La base de esta deducción estará constituida por las cantidades realmente satisfechas por el contribuyente para la realización de las actuaciones de rehabilitación, con el límite máximo de 20.000 euros.

**Artículo 10.1.** Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.

**Artículo 10.2.g).** Se considera que el contribuyente adquiere primera vivienda cuando no dispusiera, ni hubiera dispuesto, de ningún derecho de plena propiedad igual o superior al cincuenta por ciento sobre otra vivienda.

## 1. Convenciones con las que se fijan los valores esperados

1. **Un solo producto y un solo redondeo** (`rounding_notes` del ticket y ADR 003 §3.d): en los
   tres apartados la base se acota primero con su máximo legal —`Money.min` de las cantidades
   y del tope, en `money`— y después el 15 % se compone en `decimal` y se convierte a `money`
   una sola vez. El tope es de **base**, no de deducción: por eso §2, §12 y §14 fijan las dos
   magnitudes por separado y prueban el tope donde muerde de verdad (un euro o el doble por
   encima), no solo en el punto exacto del umbral.
2. **`money` redondea en cada operación, alejándose de cero** (ADR 003 §1.4 y §3.d). El empate
   del medio céntimo se resuelve hacia arriba: 15 % × 0,10 = 0,015 → 0,02 (§3, §12 y §18).
3. **Desigualdades, según la tabla de ADR 003 §1.1:**
   - «menos de 36 años» → `completed_age < 36`: 35 cumple y 36 no (§7).
   - «menor de 150.000,00 euros» → `< $150,000`: el valor exacto queda fuera (§5 y §16).
   - «no exceda de 10.000 habitantes» y «no exceda de 3.000 habitantes» → `<=` (§6).
   - «si dista menos de 30 kilómetros» → `< 30`: a 30 km exactos rige el umbral general (§6).
   - «no supere los 300 euros» → `<= $300`: 300,00 cumple y 300,01 no (§15).
   - «a partir del 1 de enero de 2023» → `>= |2023-01-01|`, sobre el primer día incluido (§8).
   - «supere la cuantía de 18.900 / 31.500 euros» (art. 10.1) → el límite se cumple con `<=`,
     así que el valor exacto sí da derecho a la deducción (§9).
4. **La población y la distancia son enteros**: no existe «u − 0,01» de un número de
   habitantes ni de un kilómetro, así que esas fronteras se prueban en `u − 1`, `u` y `u + 1`
   (ADR 003 §1.2, regla 4).
5. **La segunda mitad de la letra c) no es decorativa.** «no exceda de 10.000 habitantes, con
   carácter general, o de 3.000 habitantes, si dista menos de 30 kilómetros» selecciona el
   umbral por la distancia: al municipio que dista menos de 30 km se le aplica el de 3.000. La
   lectura contraria —10.000 siempre, y 3.000 como alternativa acumulativa— dejaría la segunda
   mitad sin efecto, así que 5.000 habitantes a 29 km deben dar `$0.00` (§6), y por eso el
   mismo municipio a 30 km da `$150.00`.
6. **Edad a la fecha de devengo** (art. 7.1.a y art. 61.3.ª LIRPF): es la edad cumplida en
   `accrual_date`, con el aniversario recortado al 28 de febrero en los años no bisiestos
   cuando el nacimiento es un 29 de febrero (§7). Las fechas de devengo que no son 31 de
   diciembre se justifican por el art. 13.2 LIRPF: con fallecimiento en día distinto al 31 de
   diciembre, el devengo es la fecha de fallecimiento.
7. **El límite de renta solo alcanza al apartado 1.** El art. 10.1 exceptúa expresamente
   «artículo 7 (apartado 2 y 3)», de modo que los apartados 2 y 3 no reciben entradas de renta
   y ninguna aserción suya depende de ellas; el apartado 1 sí (§9).
8. **Importes negativos** (ADR 003 §4.1): toda deducción en cuota es una minoración y su
   importe nunca es negativo, así que una cantidad negativa —fuera del dominio del llamador—
   deja la deducción en `$0.00`. Es la evidencia de la clase `negative_money` (§11, §13 y §18).
9. **Sin cadena de excepciones y sin escalas.** Los arts. 7.1 a 7.3 no traen ningún `label` ni
   `exception` que haga prevalecer un supuesto sobre otro, y el ticket no modela ninguna escala
   autonómica: no hay, por tanto, ni tramos que probar en sus límites ni precedencias que
   ordenar. Lo único que se ordena es el tope de base antes del tipo, que es el punto 1.
10. **Solo se asertan las salidas.** Las magnitudes `internal` de la `catala-metadata`
    congelada —`taxpayer_age`, `municipality_requirement_met`, `income_limit_met`,
    `requirements_met`, `maximum_deduction_base` y `coefficient`— no son asertables desde un
    test: Catala rechaza `Variable … is not a declared output of scope …`. Cada una queda
    fijada por el importe que produce, y por eso los casos usan bases redondas de 1.000,00 €
    (150,00) y de 100,00 € (15,00), con las que el 15 % se distingue sin ambigüedad.

## 2. Art. 7.1 — la base máxima de 10.000 euros anuales

Con cantidades de `$10,000.00` o más la base se queda en `$10,000.00` y el 15 % da siempre
`$1,500.00`. La columna «sin tope» es lo que daría aplicar el 15 % a las cantidades sin
acotar la base y sirve para ver si el tope muerde de verdad.

| Caso | Cantidades | Base con tope | 15 % de la base | Sin tope | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: |
| u − 0,01 | `$9,999.99` | 9.999,99 | 1.499,9985 | 1.499,9985 | `$1,500.00` |
| u | `$10,000.00` | 10.000,00 | 1.500,00 | 1.500,00 | `$1,500.00` |
| u + 0,01 | `$10,000.01` | 10.000,00 | 1.500,00 | 1.500,0015 | `$1,500.00` |
| el tope corta 1,00 | `$10,001.00` | 10.000,00 | 1.500,00 | 1.500,15 | `$1,500.00` |
| el tope corta la mitad | `$20,000.00` | 10.000,00 | 1.500,00 | 3.000,00 | `$1,500.00` |

El caso `u + 0,01` no distingue por sí solo —el 15 % de 10.000,01 es 1.500,0015, que también
redondea a 1.500,00—, así que el tope se prueba donde sí se ve: con `$10,001.00`, donde la
diferencia con la base real ya vale 15 céntimos en el resultado, y con `$20,000.00`, donde sin
tope la deducción sería el doble.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Cap_Under:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Cap_Under:
  # u − 0,01 del tope de la base: 9.999,99 < 10.000,00, no hay recorte.
  # 15 % × 9.999,99 = 1.499,9985 → 1.500,00 al céntimo.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,999.99
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Cap_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Cap_At:
  # u del tope: la base es exactamente 10.000,00 y el tope no recorta nada.
  # 15 % × 10.000,00 = 1.500,00 exacto.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $10,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Cap_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Cap_Over:
  # u + 0,01: el céntimo de exceso no entra en la base, que se queda en 10.000,00.
  # 15 % × 10.000,00 = 1.500,00. Sin tope sería 1.500,0015, que redondea igual: el tope
  # se prueba también abajo, donde muerde.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $10,000.01
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Cap_Cuts_One_Euro:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Cap_Cuts_One_Euro:
  # Un euro por encima del tope y el resultado ya discrimina: con tope, 15 % ×
  # 10.000,00 = 1.500,00; sin tope, 15 % × 10.001,00 = 1.500,15.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $10,001.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Cap_Cuts_Half:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Cap_Cuts_Half:
  # El doble del tope: la base se queda en 10.000,00 y el resultado sigue siendo 1.500,00,
  # mientras que sin tope serían 3.000,00. El tope es de base, no de deducción.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $1,500.00
```

## 3. Art. 7.1 — el 15 % y el medio céntimo

Con los requisitos cumplidos y la base muy por debajo del tope, el único cálculo del artículo
es `15 % × base`. Los casos fijan el redondeo nativo de `money` (alejándose de cero; ADR 003
§1.4) y el punto `0` de la escala de fronteras.

| Caso | Cantidades | 15 % × base | En céntimos | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| cero | `$0.00` | 0 | 0 | `$0.00` |
| un céntimo | `$0.01` | 0,0015 | 0,15 | `$0.00` |
| diez céntimos (empate) | `$0.10` | 0,015 | 1,5 | `$0.02` |
| un euro | `$1.00` | 0,15 | 15 | `$0.15` |
| tres euros y 33 | `$3.33` | 0,4995 | 49,95 | `$0.50` |

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Zero:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Zero:
  # Punto 0 de la frontera: sin cantidades satisfechas no hay deducción.
  # 15 % × 0,00 = 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_One_Cent:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_One_Cent:
  # $0,01: 15 % × 0,01 = 0,0015, muy por debajo del medio céntimo → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0.01
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Ten_Cents_Tie:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Ten_Cents_Tie:
  # $0,10: 15 % × 0,10 = 0,015 = 1,5 céntimos, empate exacto que se resuelve alejándose
  # de cero (ADR 003 §1.4) → 0,02.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0.10
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_One_Euro:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_One_Euro:
  # $1,00: 15 % × 1,00 = 0,15 exacto, sin redondeo que aplicar.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.15
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Three_Thirty_Three:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Three_Thirty_Three:
  # $3,33: 15 % × 3,33 = 0,4995 = 49,95 céntimos → 0,50.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $3.33
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.50
```

## 4. Art. 7.1 — el tipo del 15 %

Dos bases redondas fijan el tipo sin que interfiera ningún tope: 100,00 € dan 15,00 €, y
666,66 € dan 99,999 €, que redondea a 100,00 € y demuestra que la cadena se convierte a
`money` una sola vez (ADR 003 §3.d).

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Rate_15:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Rate_15:
  # Base redonda de 100,00 con todos los requisitos cumplidos: 15 % × 100,00 = 15,00.
  # Es el punto donde se ve el tipo del art. 7.1 sin que interfiera ningún tope.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $100.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $15.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Rate_Rounds_Up_To_Euro:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Rate_Rounds_Up_To_Euro:
  # $666,66 sin llegar al tope: 15 % × 666,66 = 99,999 → 100,00 al céntimo. Prueba que el
  # 15 % se compone en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d).
  definition result.housing_acquisition_or_rehabilitation_amounts equals $666.66
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $100.00
```

## 5. Art. 7.1.c) — el valor de la vivienda «menor de 150.000,00 euros»

«Menor de» es `<` (ADR 003 §1.1): 149.999,99 € cumple y 150.000,00 €, el valor exacto, ya no.

| Caso | Valor | 15 % × 1.000,00 | Esperado |
| :--- | ---: | ---: | ---: |
| u − 0,01 | `$149,999.99` | 150,00 | `$150.00` |
| u | `$150,000.00` | no aplica (fuera del umbral) | `$0.00` |
| u + 0,01 | `$150,000.01` | no aplica (fuera del umbral) | `$0.00` |
| cero | `$0.00` | 150,00 | `$150.00` |

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Value_Under:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Value_Under:
  # Valor u − 0,01 = 149.999,99 < 150.000,00: cumple la letra c) del art. 7.1.
  # 15 % × 1.000,00 = 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $149,999.99
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Value_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Value_At:
  # Valor u = 150.000,00: «menor de 150.000,00 euros» es `<` (ADR 003 §1.1), así que el
  # valor exacto queda FUERA y no hay deducción.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $150,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Value_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Value_Over:
  # Valor u + 0,01 = 150.000,01: fuera del umbral, deducción 0.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $150,000.01
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Value_Zero:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Value_Zero:
  # Valor 0,00: cualquier valor por debajo de 150.000,00 cumple, incluido el extremo bajo.
  # 15 % × 1.000,00 = 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $0.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

## 6. Art. 7.1.c) — población, distancia a la capital de la provincia y los dos umbrales

La letra c) tiene dos umbrales de población y una condición que los separa: a menos de 30 km
de la capital de la provincia el umbral es de 3.000 habitantes; en el resto de los casos, de
10.000. Población y distancia son enteros, así que las fronteras son `u − 1`, `u` y `u + 1`.

| Caso | Distancia | Población | Umbral aplicable | ¿Cumple? | Esperado |
| :--- | ---: | ---: | ---: | :--- | ---: |
| general u − 1 | 45 km | 9.999 | 10.000 | sí | `$150.00` |
| general u | 45 km | 10.000 | 10.000 | sí | `$150.00` |
| general u + 1 | 45 km | 10.001 | 10.000 | no | `$0.00` |
| cercano u − 1 | 29 km | 2.999 | 3.000 | sí | `$150.00` |
| cercano u | 29 km | 3.000 | 3.000 | sí | `$150.00` |
| cercano u + 1 | 29 km | 3.001 | 3.000 | no | `$0.00` |
| cercano, 5.000 habitantes | 29 km | 5.000 | 3.000 | no | `$0.00` |
| distancia u | 30 km | 5.000 | 10.000 | sí | `$150.00` |
| distancia u, general u + 1 | 30 km | 10.001 | 10.000 | no | `$0.00` |
| distancia 0 | 0 km | 3.000 | 3.000 | sí | `$150.00` |

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_General_Under:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_General_Under:
  # Municipio a 45 km (≥ 30): rige el umbral general de 10.000 habitantes.
  # Población u − 1 = 9.999 ≤ 10.000 → cumple. 15 % × 1.000,00 = 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 9999
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_General_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_General_At:
  # Población u = 10.000: «no exceda de 10.000 habitantes» es `<=` (ADR 003 §1.1), el valor
  # exacto cumple → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 10000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_General_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_General_Over:
  # Población u + 1 = 10.001 > 10.000 → excede y no hay deducción.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 10001
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_Close_Under:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_Close_Under:
  # Municipio a 29 km (< 30): rige el umbral reducido de 3.000 habitantes.
  # Población u − 1 = 2.999 ≤ 3.000 → cumple → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2999
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_Close_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_Close_At:
  # Población u = 3.000 a 29 km: «no exceda de 3.000» es `<=`, el valor exacto cumple → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 3000
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_Close_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_Close_Over:
  # Población u + 1 = 3.001 a 29 km > 3.000 → no hay deducción.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 3001
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_Close_Five_Thousand:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Population_Close_Five_Thousand:
  # Caso que discrimina la lectura del precepto: 5.000 habitantes a 29 km. La letra c) pone
  # el umbral de 3.000 «si dista menos de 30 kilómetros», de modo que al municipio cercano se
  # le aplica el umbral reducido y no el general; con 5.000 habitantes excede → 0,00. La
  # lectura contraria dejaría vacía la segunda mitad de la letra c).
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Distance_At_Thirty:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Distance_At_Thirty:
  # Distancia exactamente 30 km: «si dista menos de 30 kilómetros» es `<` (ADR 003 §1.1), y
  # 30 no es menos de 30, así que rige el umbral general de 10.000 habitantes: 5.000 cumple
  # → 150,00. Es la frontera de la distancia por su lado alto.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 30
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Distance_Thirty_General_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Distance_Thirty_General_Over:
  # A 30 km rige el umbral general: 10.001 habitantes exceden y no hay deducción.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 10001
  definition result.distance_to_provincial_capital_km equals 30
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Distance_Zero:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Distance_Zero:
  # Distancia 0 km, el extremo bajo de la distancia: rige el umbral reducido y 3.000
  # habitantes lo cumplen exactamente → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 3000
  definition result.distance_to_provincial_capital_km equals 0
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

## 7. Art. 7.1.a) — «menos de 36 años» a la fecha de devengo

Es `completed_age < 36` (ADR 003 §1.1 y §1.3): 35 años cumple y 36 no. El par del fin de
febrero y el del 29 de febrero fijan el cómputo del aniversario, y el del fin de abril
confirma que la fecha de devengo no tiene por qué ser el 31 de diciembre.

| Caso | Nacimiento | Devengo | Edad | Esperado |
| :--- | :--- | :--- | ---: | ---: |
| 35 años | 1991-01-01 | 2026-12-31 | 35 | `$150.00` |
| 36 años | 1990-12-31 | 2026-12-31 | 36 | `$0.00` |
| 34 años | 1992-12-31 | 2026-12-31 | 34 | `$150.00` |
| fin de febrero, 35 | 1990-03-01 | 2026-02-28 | 35 | `$150.00` |
| fin de febrero, 36 | 1990-02-28 | 2026-02-28 | 36 | `$0.00` |
| 29 de febrero | 1992-02-29 | 2026-02-28 | 34 | `$150.00` |
| fin de abril | 1990-05-01 | 2026-04-30 | 35 | `$150.00` |

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Age_35:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Age_35:
  # Nacido el 01-01-1991 y devengo el 31-12-2026: 35 años cumplidos, «menos de 36» → cumple
  # → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Age_36:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Age_36:
  # Nacido el 31-12-1990 y devengo el 31-12-2026: cumple 36 años ese mismo día, así que a la
  # fecha de devengo ya NO tiene «menos de 36 años» (`completed_age < 36`) → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Age_34:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Age_34:
  # Nacido el 31-12-1992 y devengo el 31-12-2026: 34 años → cumple → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Accrual_End_Of_February_35:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Accrual_End_Of_February_35:
  # boundary_dates · devengo en fin de mes, |2026-02-28|. Nacido el 01-03-1990: el 28 de
  # febrero de 2026 todavía no ha cumplido 36, tiene 35 → cumple → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-03-01|
  definition result.accrual_date equals |2026-02-28|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Accrual_End_Of_February_36:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Accrual_End_Of_February_36:
  # El mismo devengo |2026-02-28| con nacimiento el 28-02-1990: cumple 36 años ese día y ya
  # no tiene menos de 36 → 0,00. El par fija que la edad se mide en la fecha de devengo.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-02-28|
  definition result.accrual_date equals |2026-02-28|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Leap_Day_Birth:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Leap_Day_Birth:
  # boundary_dates · 29 de febrero bisiesto: nacido el 29-02-1992, devengo el 28-02-2026.
  # En año no bisiesto el aniversario se recorta al 28 de febrero, de modo que ese día cumple
  # 34 años → cumple → 150,00. La misma edad daría el devengo del 29-02-2028 (bisiesto), que
  # no cambia el resultado; el caso documenta el recorte del aniversario.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Accrual_End_Of_April:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Accrual_End_Of_April:
  # boundary_dates · devengo en fin de mes, |2026-04-30|. Nacido el 01-05-1990: al 30 de abril
  # de 2026 tiene 35 años (los 36 los cumple al día siguiente) → cumple → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-05-01|
  definition result.accrual_date equals |2026-04-30|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

## 8. Art. 7.1.e) — «a partir del 1 de enero de 2023»

`>= |2023-01-01|`: el 31 de diciembre de 2022 queda fuera, y el 1 y el 2 de enero de 2023
entran. El último día del período impositivo también entra.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Date_Before:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Date_Before:
  # u − 1 día = 31-12-2022: la adquisición es anterior al 1 de enero de 2023 → no hay
  # deducción.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2022-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Date_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Date_At:
  # u = 01-01-2023: «a partir del 1 de enero de 2023» es `>=` sobre el primer día incluido
  # (ADR 003 §1.1) → cumple → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-01|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Date_After:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Date_After:
  # u + 1 día = 02-01-2023 → cumple → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2023-01-02|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Date_Last_Day_Of_Year:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Date_Last_Day_Of_Year:
  # boundary_dates · adquisición el 31-12-2026, último día del período impositivo: sigue
  # cumpliendo el art. 7.1.e) → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

## 9. Art. 10.1 — el límite de renta del art. 7.1 (18.900 / 31.500 euros)

Base imponible total menos el mínimo personal y familiar (art. 10.1 y art. 10.2.h). El
apartado 1 del art. 7 está sujeto al límite; los apartados 2 y 3 están exceptuados. «supere
la cuantía» es `>`, así que el valor exacto del límite sí da derecho a la deducción.

| Caso | General | Ahorro | Mínimo | Base − mínimo | Modalidad | Límite | Esperado |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: | ---: |
| individual u | 20.000,00 | 3.900,00 | 5.000,00 | 18.900,00 | Individual | 18.900 | `$150.00` |
| individual u + 0,01 | 20.000,00 | 3.900,01 | 5.000,00 | 18.900,01 | Individual | 18.900 | `$0.00` |
| conjunta u | 30.000,00 | 6.500,00 | 5.000,00 | 31.500,00 | Joint | 31.500 | `$150.00` |
| conjunta u + 0,01 | 30.000,00 | 6.500,01 | 5.000,00 | 31.500,01 | Joint | 31.500 | `$0.00` |
| 20.000 en individual | 25.000,00 | 0,00 | 5.000,00 | 20.000,00 | Individual | 18.900 | `$0.00` |
| 20.000 en conjunta | 25.000,00 | 0,00 | 5.000,00 | 20.000,00 | Joint | 31.500 | `$150.00` |
| el mínimo se resta | 20.000,00 | 0,00 | 1.100,00 | 18.900,00 | Individual | 18.900 | `$150.00` |

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Individual_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Individual_At:
  # Art. 10.1: base imponible total menos mínimo personal y familiar =
  # 20.000,00 + 3.900,00 − 5.000,00 = 18.900,00, exactamente el límite. «supere la cuantía»
  # es `>`, así que el valor exacto cumple → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $3,900.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Individual_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Individual_Over:
  # 20.000,00 + 3.900,01 − 5.000,00 = 18.900,01: supera el límite individual en un céntimo y
  # la deducción del art. 7.1 deja de aplicarse (el art. 10.1 exceptúa los apartados 2 y 3,
  # no el 1) → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $3,900.01
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Joint_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Joint_At:
  # Tributación conjunta: 30.000,00 + 6.500,00 − 5.000,00 = 31.500,00, el límite exacto de
  # la conjunta → cumple → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,500.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Joint_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Joint_Over:
  # 30.000,00 + 6.500,01 − 5.000,00 = 31.500,01 > 31.500,00 → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,500.01
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Filing_Mode_Changes_Limit:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Filing_Mode_Changes_Limit:
  # 25.000,00 − 5.000,00 = 20.000,00: por encima del límite individual de 18.900,00 → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Joint_Same_Figures:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Joint_Same_Figures:
  # Las mismas cifras en tributación conjunta: 20.000,00 ≤ 31.500,00 → cumple → 150,00. El par
  # con el caso anterior fija que el límite depende de `filing_mode`.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Minimum_Is_Subtracted:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Income_Minimum_Is_Subtracted:
  # El mínimo personal y familiar se resta: 20.000,00 − 0,00 = 20.000,00 supera el límite,
  # pero 20.000,00 − 1.100,00 = 18.900,00 lo cumple exactamente → 150,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $1,100.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $150.00
```

## 10. Art. 7.1.b) y d) — los requisitos booleanos

«Que se trate de su primera vivienda» (letra b, con el art. 10.2.g) y «vivienda de nueva
construcción o rehabilitación» (letra d, con el art. 10.2.f y el art. 7.6): en falso, la
deducción es `$0.00` aunque todo lo demás se cumpla. Las remisiones a los conceptos legales
—qué es vivienda habitual (art. 10.2.e), qué es nueva construcción (art. 10.2.f) y qué es
rehabilitación (art. 7.6)— son hechos acreditados del llamador en la `catala-metadata`
congelada, y por eso aquí solo se prueba su valor de verdad.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Not_First_Dwelling:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Not_First_Dwelling:
  # Art. 7.1.b): «Que se trate de su primera vivienda». En falso no hay deducción aunque todo
  # lo demás se cumpla → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals false
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Not_New_Or_Rehabilitated:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Not_New_Or_Rehabilitated:
  # Art. 7.1.d): vivienda de nueva construcción o rehabilitación del art. 7.6. En falso no hay
  # deducción → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals false
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

## 11. Art. 7.1 — evidencia `negative_money`

Una cantidad satisfecha negativa es un dato fuera del dominio del llamador, pero la deducción
es una minoración y su importe nunca es negativo (ADR 003 §4.1): la salida se acota en `$0`.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Negative:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Negative:
  # negative_money · cantidades satisfechas negativas, fuera del dominio del llamador.
  # 15 % × (−1.000,00) = −150,00, acotado en `$0` (ADR 003 §4.1): una deducción en cuota nunca
  # es negativa → 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals -$1,000.00
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_71_Negative_One_Cent:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralYouthHousingAcquisitionDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_71_Negative_One_Cent:
  # negative_money · el negativo más pequeño del tipo: 15 % × (−0,01) = −0,0015, acotado a 0.
  definition result.housing_acquisition_or_rehabilitation_amounts equals -$0.01
  definition result.taxpayer_birth_date equals |1995-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.first_dwelling equals true
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.new_construction_or_rehabilitation equals true
  definition result.acquisition_or_rehabilitation_date equals |2024-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,500.00
  definition result.filing_mode equals Individual
  assertion result.rural_youth_housing_acquisition_deduction = $0.00
```

## 12. Art. 7.2 — la base máxima de 20.000 euros y el 15 %

La base es «las cantidades realmente satisfechas … con el límite máximo de 20.000 euros», y el
tipo, el 15 % del encabezado. El tope va antes del tipo, como en el art. 7.1.

| Caso | Inversión | Base con tope | 15 % de la base | Sin tope | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: |
| u − 0,01 | `$19,999.99` | 19.999,99 | 2.999,9985 | 2.999,9985 | `$3,000.00` |
| u | `$20,000.00` | 20.000,00 | 3.000,00 | 3.000,00 | `$3,000.00` |
| u + 0,01 | `$20,000.01` | 20.000,00 | 3.000,00 | 3.000,0015 | `$3,000.00` |
| el tope corta 1,00 | `$20,001.00` | 20.000,00 | 3.000,00 | 3.000,15 | `$3,000.00` |
| el tope corta la mitad | `$40,000.00` | 20.000,00 | 3.000,00 | 6.000,00 | `$3,000.00` |
| cero | `$0.00` | 0 | 0 | 0 | `$0.00` |
| un céntimo | `$0.01` | 0,01 | 0,0015 | 0,0015 | `$0.00` |
| diez céntimos (empate) | `$0.10` | 0,10 | 0,015 | 0,015 | `$0.02` |
| un euro | `$1.00` | 1,00 | 0,15 | 0,15 | `$0.15` |
| 666,66 (un solo redondeo) | `$666.66` | 666,66 | 99,999 | 99,999 | `$100.00` |

Los cuatro requisitos del art. 7.2 —vivienda situada en Castilla y León, que sea o vaya a ser
su vivienda habitual, subvención en el marco de un plan estatal o autonómico de vivienda, y
percepción del pago de la subvención en el período— son `input` booleanos: cada uno en falso
deja la deducción en `$0.00`. El último es el párrafo final del apartado: la deducción se
practica en el ejercicio en que se percibe la subvención, no en el de la obra.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Cap_Under:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Cap_Under:
  # Art. 7.2, «con el límite máximo de 20.000 euros». u − 0,01 = 19.999,99 < 20.000,00, no hay
  # recorte: 15 % × 19.999,99 = 2.999,9985 → 3.000,00.
  definition result.rehabilitation_investment_amounts equals $19,999.99
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Cap_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Cap_At:
  # u = 20.000,00: el tope no recorta. 15 % × 20.000,00 = 3.000,00 exacto.
  definition result.rehabilitation_investment_amounts equals $20,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Cap_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Cap_Over:
  # u + 0,01: la base se queda en 20.000,00 → 3.000,00.
  definition result.rehabilitation_investment_amounts equals $20,000.01
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Cap_Cuts_One_Euro:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Cap_Cuts_One_Euro:
  # 20.001,00: con tope, 15 % × 20.000,00 = 3.000,00; sin tope, 15 % × 20.001,00 = 3.000,15.
  # El caso discrimina la existencia del tope.
  definition result.rehabilitation_investment_amounts equals $20,001.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Cap_Cuts_Half:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Cap_Cuts_Half:
  # El doble del tope: la base se queda en 20.000,00 → 3.000,00 (sin tope serían 6.000,00).
  definition result.rehabilitation_investment_amounts equals $40,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Zero:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Zero:
  # Punto 0: sin inversión satisfecha, 15 % × 0,00 = 0,00.
  definition result.rehabilitation_investment_amounts equals $0.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_One_Cent:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_One_Cent:
  # $0,01: 15 % × 0,01 = 0,0015 → 0,00.
  definition result.rehabilitation_investment_amounts equals $0.01
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Ten_Cents_Tie:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Ten_Cents_Tie:
  # $0,10: 15 % × 0,10 = 0,015 = 1,5 céntimos, empate resuelto alejándose de cero → 0,02.
  definition result.rehabilitation_investment_amounts equals $0.10
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_One_Euro:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_One_Euro:
  # $1,00: 15 % × 1,00 = 0,15 exacto.
  definition result.rehabilitation_investment_amounts equals $1.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.15
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Rate_Rounds_Up_To_Euro:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Rate_Rounds_Up_To_Euro:
  # $666,66: 15 % × 666,66 = 99,999 → 100,00. Fija el tipo del 15 % y el redondeo único.
  definition result.rehabilitation_investment_amounts equals $666.66
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Not_In_Castile_And_Leon:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Not_In_Castile_And_Leon:
  # Art. 7.2 exige «actuaciones de rehabilitación de viviendas situadas en la Comunidad de
  # Castilla y León»: en falso no hay deducción → 0,00.
  definition result.rehabilitation_investment_amounts equals $1,000.00
  definition result.dwelling_in_castile_and_leon equals false
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Not_Habitual_Residence:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Not_Habitual_Residence:
  # La vivienda debe constituir o ir a constituir la vivienda habitual: en falso → 0,00.
  definition result.rehabilitation_investment_amounts equals $1,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals false
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Not_Subsidised:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Not_Subsidised:
  # «que sean subvencionadas en el marco de programas regulados en planes estatales o
  # autonómicos de vivienda»: en falso → 0,00.
  definition result.rehabilitation_investment_amounts equals $1,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals false
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Subsidy_Not_Received:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Subsidy_Not_Received:
  # Párrafo final del art. 7.2: «La deducción se practicará en el ejercicio en el que se perciba
  # el pago de la subvención». Si el pago no se percibe en este período, no hay deducción
  # aunque la obra esté hecha → 0,00.
  definition result.rehabilitation_investment_amounts equals $1,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals false
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

## 13. Art. 7.2 — evidencia `negative_money`

Una inversión negativa no puede producir una deducción negativa: se acota en `$0` (ADR 003
§4.1).

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Negative:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Negative:
  # negative_money · inversión negativa: 15 % × (−1.000,00) = −150,00, acotado a 0.
  definition result.rehabilitation_investment_amounts equals -$1,000.00
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_72_Negative_One_Cent:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonSubsidisedRehabilitationDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_72_Negative_One_Cent:
  # negative_money · 15 % × (−0,01) = −0,0015, acotado a 0.
  definition result.rehabilitation_investment_amounts equals -$0.01
  definition result.dwelling_in_castile_and_leon equals true
  definition result.habitual_residence equals true
  definition result.subsidised_by_housing_plan equals true
  definition result.subsidy_payment_received_in_tax_period equals true
  assertion result.subsidised_rehabilitation_deduction = $0.00
```

## 14. Art. 7.3 — la base máxima de 20.000 euros y el 15 %

Misma estructura que el art. 7.2: «el 15 % de las cantidades invertidas … con el límite máximo
de 20.000 euros».

| Caso | Cantidades | Base con tope | 15 % de la base | Sin tope | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: |
| u − 0,01 | `$19,999.99` | 19.999,99 | 2.999,9985 | 2.999,9985 | `$3,000.00` |
| u | `$20,000.00` | 20.000,00 | 3.000,00 | 3.000,00 | `$3,000.00` |
| u + 0,01 | `$20,000.01` | 20.000,00 | 3.000,00 | 3.000,0015 | `$3,000.00` |
| el tope corta 1,00 | `$20,001.00` | 20.000,00 | 3.000,00 | 3.000,15 | `$3,000.00` |
| el tope corta la mitad | `$40,000.00` | 20.000,00 | 3.000,00 | 6.000,00 | `$3,000.00` |

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Cap_Under:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Cap_Under:
  # Art. 7.3, «con el límite máximo de 20.000 euros». u − 0,01 = 19.999,99:
  # 15 % × 19.999,99 = 2.999,9985 → 3.000,00.
  definition result.rehabilitation_amounts equals $19,999.99
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Cap_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Cap_At:
  # u = 20.000,00: 15 % × 20.000,00 = 3.000,00 exacto.
  definition result.rehabilitation_amounts equals $20,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Cap_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Cap_Over:
  # u + 0,01: base topada en 20.000,00 → 3.000,00.
  definition result.rehabilitation_amounts equals $20,000.01
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Cap_Cuts_One_Euro:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Cap_Cuts_One_Euro:
  # 20.001,00: con tope 3.000,00; sin tope 3.000,15. Discrimina el tope de base.
  definition result.rehabilitation_amounts equals $20,001.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Cap_Cuts_Half:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Cap_Cuts_Half:
  # 40.000,00: la base se queda en 20.000,00 → 3.000,00 (sin tope, 6.000,00).
  definition result.rehabilitation_amounts equals $40,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $3,000.00
```

## 15. Art. 7.3.c) — el alquiler mensual «no supere los 300 euros»

| Caso | Renta | ¿Cumple? | 15 % × 1.000,00 | Esperado |
| :--- | ---: | :--- | ---: | ---: |
| u − 0,01 | `$299.99` | sí | 150,00 | `$150.00` |
| u | `$300.00` | sí (`<=`) | 150,00 | `$150.00` |
| u + 0,01 | `$300.01` | no | no aplica | `$0.00` |
| cero | `$0.00` | sí | 150,00 | `$150.00` |

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Rent_Under:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Rent_Under:
  # Art. 7.3.c), «no supere los 300 euros»: renta u − 0,01 = 299,99 ≤ 300,00 → cumple.
  # 15 % × 1.000,00 = 150,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $299.99
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Rent_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Rent_At:
  # u = 300,00: «no supere» es `<=` (ADR 003 §1.1) y el valor exacto cumple → 150,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Rent_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Rent_Over:
  # u + 0,01 = 300,01 supera el límite → 0,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $300.01
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Rent_Zero:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Rent_Zero:
  # Renta 0,00, extremo bajo del umbral: cumple → 150,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $0.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $150.00
```

## 16. Art. 7.3 — la remisión a la letra c) del apartado 1

El art. 7.3 exige «los requisitos establecidos en la letra c) del apartado 1», que son la
población, la distancia a la capital de la provincia y el valor de la vivienda inferior a
150.000,00 euros. Los umbrales son los mismos de §6 y §5 y se prueban otra vez, porque una
lectura que dejara fuera el valor al aplicar la remisión pasaría los casos del §5 y fallaría
estos.

| Caso | Distancia | Población | Valor | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| general u | 45 km | 10.000 | 100.000,00 | `$150.00` |
| general u + 1 | 45 km | 10.001 | 100.000,00 | `$0.00` |
| cercano u | 29 km | 3.000 | 100.000,00 | `$150.00` |
| cercano u + 1 | 29 km | 3.001 | 100.000,00 | `$0.00` |
| distancia u | 30 km | 5.000 | 100.000,00 | `$150.00` |
| valor u − 0,01 | 45 km | 2.000 | 149.999,99 | `$150.00` |
| valor u | 45 km | 2.000 | 150.000,00 | `$0.00` |
| valor u + 0,01 | 45 km | 2.000 | 150.000,01 | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Population_General_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Population_General_At:
  # Art. 7.3 remite a la letra c) del apartado 1. A 45 km rige el umbral general: 10.000
  # habitantes cumplen exactamente → 150,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 10000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Population_General_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Population_General_Over:
  # 10.001 habitantes a 45 km → excede el general → 0,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 10001
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Population_Close_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Population_Close_At:
  # A 29 km rige el umbral reducido: 3.000 habitantes cumplen exactamente → 150,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 3000
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Population_Close_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Population_Close_Over:
  # 3.001 habitantes a 29 km → excede el umbral reducido → 0,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 3001
  definition result.distance_to_provincial_capital_km equals 29
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Distance_At_Thirty:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Distance_At_Thirty:
  # Distancia exactamente 30 km: no es «menos de 30», rige el general y 5.000 habitantes
  # cumplen → 150,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 5000
  definition result.distance_to_provincial_capital_km equals 30
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Value_Under:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Value_Under:
  # Valor u − 0,01 = 149.999,99 < 150.000,00 → cumple → 150,00. La remisión del art. 7.3
  # arrastra también el valor de la vivienda.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $149,999.99
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Value_At:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Value_At:
  # Valor u = 150.000,00: «menor de» es `<`, el valor exacto queda fuera → 0,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $150,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Value_Over:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Value_Over:
  # Valor u + 0,01 = 150.000,01 → 0,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $150,000.01
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

## 17. Art. 7.3.a), b) y d) — los requisitos booleanos

Alquiler durante los cinco años siguientes a personas distintas del cónyuge, ascendientes,
descendientes o familiares hasta el tercer grado (letra a), vivienda ofertada para el alquiler
en los períodos en que no esté efectivamente alquilada (letra b) y fianza legal arrendaticia
depositada (letra d). Cada uno en falso deja la deducción en `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Not_Leased_Five_Years:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Not_Leased_Five_Years:
  # Art. 7.3.a): alquiler durante los cinco años siguientes a personas distintas de cónyuge,
  # ascendientes, descendientes o familiares hasta el tercer grado. En falso → 0,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals false
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Not_Offered_When_Vacant:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Not_Offered_When_Vacant:
  # Art. 7.3.b): en los períodos sin alquiler efectivo la vivienda debe estar ofertada. En
  # falso → 0,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals false
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_No_Legal_Deposit:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_No_Legal_Deposit:
  # Art. 7.3.d): fianza legal arrendaticia depositada. Sin depósito → 0,00.
  definition result.rehabilitation_amounts equals $1,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals false
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

## 18. Art. 7.3 — punto cero, medio céntimo y `negative_money`

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Zero:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Zero:
  # Punto 0: 15 % × 0,00 = 0,00.
  definition result.rehabilitation_amounts equals $0.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_One_Cent:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_One_Cent:
  # $0,01: 15 % × 0,01 = 0,0015 → 0,00.
  definition result.rehabilitation_amounts equals $0.01
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Ten_Cents_Tie:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Ten_Cents_Tie:
  # $0,10: 15 % × 0,10 = 0,015 = 1,5 céntimos, empate alejándose de cero → 0,02.
  definition result.rehabilitation_amounts equals $0.10
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Rate_Rounds_Up_To_Euro:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Rate_Rounds_Up_To_Euro:
  # $666,66: 15 % × 666,66 = 99,999 → 100,00.
  definition result.rehabilitation_amounts equals $666.66
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Negative:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Negative:
  # negative_money · cantidades invertidas negativas: 15 % × (−1.000,00) = −150,00, acotado
  # a 0.
  definition result.rehabilitation_amounts equals -$1,000.00
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL09_73_Negative_One_Cent:
  output result scope CastileAndLeon_housing_deductions.CastileAndLeonRuralHousingRehabilitationForLeaseDeduction
scope Test_Oracle_CastileAndLeon_W2CL09_73_Negative_One_Cent:
  # negative_money · 15 % × (−0,01) = −0,0015, acotado a 0.
  definition result.rehabilitation_amounts equals -$0.01
  definition result.municipality_population equals 2000
  definition result.distance_to_provincial_capital_km equals 45
  definition result.housing_value_for_acquisition_tax equals $100,000.00
  definition result.monthly_rent equals $250.00
  definition result.leased_to_non_relatives_for_five_years equals true
  definition result.offered_for_rent_when_vacant equals true
  definition result.legal_deposit_lodged equals true
  assertion result.rural_housing_rehabilitation_for_lease_deduction = $0.00
```

## 19. Cierre: fronteras cubiertas

| Umbral del backlog | Dónde se prueba |
| :--- | :--- |
| `15 %` | §4 (art. 7.1), §12 (art. 7.2) y §18 (art. 7.3) |
| `$10,000.00` | §2 |
| `$20,000.00` | §12 (art. 7.2) y §14 (art. 7.3) |
| `$150,000.00` | §5 (art. 7.1) y §16 (art. 7.3) |
| `$300.00` | §15 |
| `3.000 habitantes` | §6 (art. 7.1) y §16 (art. 7.3) |
| `10.000 habitantes` | §6 (art. 7.1) y §16 (art. 7.3) |
| `30 kilómetros` | §6 y §16 |
| `36 años` | §7 |
| `1 de enero de 2023` | §8 |
| `$0.00` y `$0.01` | §3, §12 y §18 |

Clases de entrada del ticket: `boundary_dates` — §7 (fines de mes y 29 de febrero bisiesto) y
§8 (1 de enero de 2023 y 31 de diciembre de 2026) — y `negative_money` — §11, §13 y §18. Las
clases `zero_divisor` y `empty_and_singleton_list` no aplican: el ticket declara
`zero_divisor_fields: []` y ninguno de los tres contratos recibe listas.
