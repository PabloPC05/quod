> Using Asturias_housing_and_vehicle_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AS-14. Vivienda habitual de determinados colectivos (art. 14 decies) y vehículos eléctricos (art. 14 undecies)

Los ocho umbrales del ticket se prueban en sus tres puntos de frontera (`u - 0,01`, `u`, `u + 0,01`):

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$250,000.00` | art. 14 decies.2, valor del inmueble | supuesto de fuera de los concejos | deducción en 249.999,99 y en 250.000,00; `$0` en 250.000,01 |
| `$10,000.00` | art. 14 decies.4, base máxima | base de la deducción del art. 14 decies | 499,9995 y 500,00 euros en los tres puntos; el tope se ve con 60.000,00 euros de cantidades (1.000,00 y no 6.000,00) |
| `$50,000.00` | art. 14 undecies.3, base máxima | base de la deducción del art. 14 undecies | 7.499,9985 y 7.500,00 euros en los tres puntos; el tope se ve con 60.000,00 euros de cantidades (7.500,00 y no 9.000,00) |
| `$35,000.00` | art. 14 decies.5, base imponible individual | suma de las bases imponibles, contribuyente individual | deducción en 34.999,99 y en 35.000,00; `$0` en 35.000,01 |
| `$45,000.00` | art. 14 decies.5, base imponible conjunta | suma de las bases imponibles, tributación conjunta | deducción en 44.999,99 y en 45.000,00; `$0` en 45.000,01 |
| `5 %` | art. 14 decies.1 y .2 | tipo del supuesto base y del supuesto de fuera de los concejos | 500,00 euros sobre 10.000,00 de cantidades |
| `10 %` | art. 14 decies.1, porcentaje reforzado (edad o familia numerosa o monoparental) | tipo en concejo con cualquiera de los dos hechos | 1.000,00 euros sobre 10.000,00 de cantidades |
| `15 %` | art. 14 undecies.1 | tipo del vehículo eléctrico | 3.000,00 euros sobre 20.000,00 de cantidades |

Las dos bases se prueban además en `$0` y en `$0.01`: el 5, el 10 y el 15 por ciento de un céntimo no
llegan al céntimo de deducción y las dos salidas quedan en `$0.00`.

Las dos clases de entrada del ticket se cubren así:

- `negative_money`: una base imponible general negativa —supuesto legal de los arts. 48.a y 50.3
  LIRPF— se conserva con su signo, el límite de base imponible se cumple igual y la deducción se
  calcula sobre las cantidades satisfechas (ADR 003 §4.1). Una cantidad satisfecha o un valor de
  inmueble negativos son datos fuera de dominio del llamador y la salida se acota en `$0` porque
  ninguna deducción en cuota puede ser negativa (ADR 003 §4.1, regla de las deducciones).
- `zero_divisor`: el número de contribuyentes que comparten la deducción del art. 14 decies.5 es una
  precondición entero >= 1 y el módulo lo blinda con `Integer.max of (…, 1)` (ADR 003 §4.4), de modo
  que un cero no divide por cero y la base máxima es la entera.

Los importes esperados están calculados a mano desde los arts. 14 decies y 14 undecies de la Ley
5/2021, con una sola conversión a `money` por deducción (ADR 003 §3.c.1 y §3.d.1): art. 14 decies,
`porcentaje × min(cantidades; 10.000 ÷ contribuyentes)`; art. 14 undecies,
`15 % × min(50.000; max(0; cantidades − ayudas))`.

El art. 14 decies.1 separa dos hechos que la `catala-metadata` recongelada entrega en dos entradas
(ADR 007 §10): `taxpayer_up_to_35_years` y `large_or_single_parent_family_member`. Dentro de los
concejos del apartado 1 cualquiera de los dos eleva el tipo al 10 por ciento; fuera de ellos el
apartado 2 solo ampara a la edad, al 5 por ciento. Los dos casos de control del ADR 007 §10 se prueban
en §2 (`Fuera_De_Concejo_Familia_Numerosa_Cuarenta_Anos` → `$0.00` y
`En_El_Concejo_Familia_Numerosa_Cuarenta_Anos` → `$1.000.00`), y el tercero —30 años fuera de concejo
con el valor exactamente en `$250,000.00` → `$500.00`— es el caso `Valor_En_El_Umbral`.

El reparto del art. 14 undecies.2 en gananciales se prueba en dos casos. En
`Gananciales_Acota_Antes_De_Repartir` las cantidades que recibe el *scope* son las del vehículo
completo y el tope del apartado 3 se aplica antes de repartir, de modo que un vehículo de 60.000,00
euros da `$7,500.00` (3.750,00 por cónyuge) y no `$9,000.00` (ADR 007 §6). En
`Gananciales_Cuota_Por_Conyuge` el llamador ejecuta el *scope* una sola vez sobre la adquisición
completa y divide la salida, y el caso fija las dos mitades: `$3,750.00` por cónyuge y `$7,500.00`
por pareja, no los `$4,500.00` que daría repartir las cantidades antes de acotar la base.

## 1. Artículo 14 decies — porcentajes del 5 y del 10 por ciento (art. 14 decies.1 y .2)

```catala
#[test]
declaration scope Test_W2AS14_Decies_Porcentaje_5_En_El_Concejo:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Porcentaje_5_En_El_Concejo:
  # Art. 14 decies.1, tipo base: vivienda en concejo en riesgo de despoblamiento sin el colectivo del
  # porcentaje reforzado. 10.000,00 × 5 % = 500,00 euros.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00

#[test]
declaration scope Test_W2AS14_Decies_Porcentaje_10_En_El_Concejo:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Porcentaje_10_En_El_Concejo:
  # Art. 14 decies.1, porcentaje reforzado: «El porcentaje de deducción será del 10 por ciento cuando
  # la adquisición o rehabilitación se lleve a cabo por contribuyentes de hasta 35 años, así como por
  # los miembros de familias numerosas o monoparentales». 10.000,00 × 10 % = 1.000,00 euros.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $1,000.00

#[test]
declaration scope Test_W2AS14_Decies_El_Apartado_1_No_Mira_El_Valor:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_El_Apartado_1_No_Mira_El_Valor:
  # El tope de 250.000 euros es del apartado 2 y el apartado 1 no lo menciona (nota 2): con una
  # vivienda de 500.000,00 euros en concejo y el colectivo del porcentaje reforzado la deducción sigue
  # siendo 10.000,00 × 10 % = 1.000,00 euros.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $500,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $1,000.00

#[test]
declaration scope Test_W2AS14_Decies_Concejo_Sin_Colectivo_Con_Valor_Alto:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Concejo_Sin_Colectivo_Con_Valor_Alto:
  # Mismo valor de 500.000,00 euros sin el colectivo del porcentaje reforzado: sigue dando derecho por
  # el apartado 1, al 5 por ciento. 10.000,00 × 5 % = 500,00 euros.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $500,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```

## 2. Artículo 14 decies.2 — valor del inmueble de 250.000 euros

```catala
#[test]
declaration scope Test_W2AS14_Decies_Valor_Frontera_Inferior:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Valor_Frontera_Inferior:
  # Frontera `u - 0,01` del apartado 2: 249.999,99 euros de valor dan derecho, al 5 por ciento.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $249,999.99
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00

#[test]
declaration scope Test_W2AS14_Decies_Valor_En_El_Umbral:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Valor_En_El_Umbral:
  # Frontera `u` del apartado 2: «siempre y cuando el valor de los mismos no exceda de 250.000 euros»
  # es `<=` (ADR 003 §1.1), así que 250.000,00 euros exactos dan derecho. 10.000,00 × 5 % = 500,00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $250,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00

#[test]
declaration scope Test_W2AS14_Decies_Valor_Frontera_Superior:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Valor_Frontera_Superior:
  # Frontera `u + 0,01` del apartado 2: 250.000,01 euros de valor dejan el supuesto sin derecho y la
  # deducción en cero.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $250,000.01
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00

#[test]
declaration scope Test_W2AS14_Decies_Fuera_De_Concejo_Sin_Colectivo:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Fuera_De_Concejo_Sin_Colectivo:
  # Art. 14 decies.2: fuera de los concejos el derecho exige el colectivo de los contribuyentes de
  # hasta 35 años (aquí `false`), aunque el valor del inmueble esté muy por debajo de 250.000 euros.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $100,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS14_Decies_Fuera_De_Concejo_Familia_Numerosa_Cuarenta_Anos:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Fuera_De_Concejo_Familia_Numerosa_Cuarenta_Anos:
  # Caso de control del ADR 007 §10: el apartado 2 solo ampara a «los contribuyentes de hasta 35 años
  # de edad», así que un miembro de familia numerosa que ya no tiene esa edad y compra fuera de un
  # concejo no deduce nada —ni el 5 por ciento del apartado 1, que exige el concejo, ni el del
  # apartado 2, que exige la edad—: $0.00 aunque el valor de la vivienda quede por debajo de 250.000
  # euros y la base imponible cumpla el límite.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AS14_Decies_En_El_Concejo_Familia_Numerosa_Cuarenta_Anos:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_En_El_Concejo_Familia_Numerosa_Cuarenta_Anos:
  # El otro lado del caso de control del ADR 007 §10: dentro del concejo del apartado 1 basta ser
  # «miembro de familia numerosa o monoparental», sin la edad, para elevar el tipo al 10 por ciento.
  # 10 % × 10.000,00 = 1.000,00 euros, el mismo importe que con la edad y sin la condición familiar.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $1,000.00
```

## 3. Artículo 14 decies.4 — base máxima de 10.000 euros

```catala
#[test]
declaration scope Test_W2AS14_Decies_Base_Maxima_Frontera_Inferior:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Base_Maxima_Frontera_Inferior:
  # Frontera `u - 0,01` de la base máxima: 9.999,99 × 5 % = 499,9995 -> 500,00 euros con un solo
  # redondeo.
  definition result.amounts_paid equals $9,999.99
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00

#[test]
declaration scope Test_W2AS14_Decies_Base_Maxima_En_El_Umbral:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Base_Maxima_En_El_Umbral:
  # Frontera `u` de la base máxima: 10.000,00 × 5 % = 500,00 euros exactos.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00

#[test]
declaration scope Test_W2AS14_Decies_Base_Maxima_Frontera_Superior:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Base_Maxima_Frontera_Superior:
  # Frontera `u + 0,01` de la base máxima: 10.000,01 se acota en 10.000,00 y el 5 % vuelve a dar
  # 500,00 euros; el tope se ve con cantidades mayores en el caso siguiente.
  definition result.amounts_paid equals $10,000.01
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00

#[test]
declaration scope Test_W2AS14_Decies_Base_Maxima_Absorbe_El_Producto:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Base_Maxima_Absorbe_El_Producto:
  # Art. 14 decies.4 visto desde arriba: 60.000,00 × 10 % serían 6.000,00 euros, pero la base se acota
  # en 10.000,00 y la deducción es de 1.000,00 euros.
  definition result.amounts_paid equals $60,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $1,000.00
```

## 4. Artículo 14 decies.5 — base imponible de 35.000 euros en tributación individual

```catala
#[test]
declaration scope Test_W2AS14_Decies_Limite_Individual_Frontera_Inferior:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Limite_Individual_Frontera_Inferior:
  # Frontera `u - 0,01` del límite individual: 34.999,99 euros de base imponible dan derecho.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00

#[test]
declaration scope Test_W2AS14_Decies_Limite_Individual_En_El_Umbral:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Limite_Individual_En_El_Umbral:
  # Frontera `u` del límite individual: «no excederá de 35.000 euros» es `<=` (ADR 003 §1.1).
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00

#[test]
declaration scope Test_W2AS14_Decies_Limite_Individual_Frontera_Superior:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Limite_Individual_Frontera_Superior:
  # Frontera `u + 0,01` del límite individual: 35.000,01 euros dejan la deducción en cero.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00

#[test]
declaration scope Test_W2AS14_Decies_Limite_Individual_Suma_De_Bases:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Limite_Individual_Suma_De_Bases:
  # El límite es de «la base imponible», es decir de la suma de la general y la del ahorro (arts. 48 y
  # 49 LIRPF): 34.000,00 + 1.000,01 = 35.000,01 euros superan el umbral y no hay deducción.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $34,000.00
  definition result.savings_tax_base equals $1,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00
```

## 5. Artículo 14 decies.5 — base imponible de 45.000 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2AS14_Decies_Limite_Conjunto_Frontera_Inferior:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Limite_Conjunto_Frontera_Inferior:
  # Frontera `u - 0,01` del límite conjunto: 44.999,99 euros de base imponible total dan derecho, con
  # la base del ahorro a cero.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00

#[test]
declaration scope Test_W2AS14_Decies_Limite_Conjunto_En_El_Umbral:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Limite_Conjunto_En_El_Umbral:
  # Frontera `u` del límite conjunto: 45.000,00 euros exactos dan derecho, porque el apartado 5 dice
  # «no excederá» (ADR 003 §1.1).
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00

#[test]
declaration scope Test_W2AS14_Decies_Limite_Conjunto_Suma_De_Bases:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Limite_Conjunto_Suma_De_Bases:
  # El límite se mide sobre la suma de las bases imponibles general (art. 48 LIRPF) y del ahorro (art.
  # 49 LIRPF): 40.000,00 + 5.000,01 = 45.000,01 euros superan el umbral conjunto y no hay deducción.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00

#[test]
declaration scope Test_W2AS14_Decies_Limite_Conjunto_Frontera_Superior:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Limite_Conjunto_Frontera_Superior:
  # Frontera `u + 0,01` del límite conjunto: 45.000,01 euros de base imponible total dejan la
  # deducción en cero.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00
```

## 6. Prorrateo de la base máxima (art. 14 decies.5)

```catala
#[test]
declaration scope Test_W2AS14_Decies_Prorrateo_Dos_Contribuyentes:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Prorrateo_Dos_Contribuyentes:
  # Dos contribuyentes con derecho por los mismos bienes: «la base máxima de la deducción se
  # prorrateará entre ellos por partes iguales», es decir 10.000,00 ÷ 2 = 5.000,00 euros de base
  # máxima, y 5.000,00 × 10 % = 500,00 euros de deducción.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.collective_housing_deduction = $500.00

#[test]
declaration scope Test_W2AS14_Decies_Prorrateo_Tres_Contribuyentes:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Prorrateo_Tres_Contribuyentes:
  # Tres contribuyentes: 10.000,00 ÷ 3 = 3.333,3333... de base máxima y el 10 por ciento en una sola
  # conversión a `money` (ADR 003 §3.d.1): 333,3333... -> 333,33 euros.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.collective_housing_deduction = $333.33

#[test]
declaration scope Test_W2AS14_Decies_Prorrateo_Con_Cantidades_Menores:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Prorrateo_Con_Cantidades_Menores:
  # Con 2.000,00 euros de cantidades la base es el mínimo entre esas cantidades y la parte de la base
  # máxima (5.000,00): 2.000,00 × 10 % = 200,00 euros.
  definition result.amounts_paid equals $2,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.collective_housing_deduction = $200.00

#[test]
declaration scope Test_W2AS14_Decies_Prorrateo_Divisor_Cero:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Prorrateo_Divisor_Cero:
  # Clase `zero_divisor`: el número de contribuyentes es una precondición entero >= 1 y el módulo lo
  # blinda con `Integer.max of (…, 1)` (ADR 003 §4.4). Un cero no divide por cero y la base máxima es
  # la entera: 10.000,00 × 10 % = 1.000,00 euros.
  definition result.amounts_paid equals $20,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.collective_housing_deduction = $1,000.00
```

## 7. Base cero y clase `negative_money` (art. 14 decies)

```catala
#[test]
declaration scope Test_W2AS14_Decies_Cantidades_Cero:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Cantidades_Cero:
  # Base cero: sin cantidades satisfechas no hay deducción.
  definition result.amounts_paid equals $0.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00

#[test]
declaration scope Test_W2AS14_Decies_Cantidades_Un_Centimo:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Cantidades_Un_Centimo:
  # Un céntimo de base: el 10 por ciento es 0,001 y no llega al céntimo de deducción.
  definition result.amounts_paid equals $0.01
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00

#[test]
declaration scope Test_W2AS14_Decies_Cantidades_Negativas:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Cantidades_Negativas:
  # Clase `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del llamador
  # y la base se acota en cero, porque ninguna deducción en cuota puede ser negativa (ADR 003 §4.1).
  definition result.amounts_paid equals -$1,234.56
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00

#[test]
declaration scope Test_W2AS14_Decies_Base_Imponible_Negativa:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction

scope Test_W2AS14_Decies_Base_Imponible_Negativa:
  # Clase `negative_money`: una base imponible general negativa es un supuesto legal (arts. 48.a y
  # 50.3 LIRPF, ADR 003 §4.1) que se conserva con su signo; el límite se cumple igual y la deducción
  # se calcula sobre las cantidades satisfechas: 10.000,00 × 5 % = 500,00 euros.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $120,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```

## 8. Artículo 14 undecies — 15 por ciento y base máxima de 50.000 euros

```catala
#[test]
declaration scope Test_W2AS14_Undecies_Porcentaje_15:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Porcentaje_15:
  # Art. 14 undecies.1: «una deducción del 15 por ciento de las cantidades satisfechas en el periodo
  # impositivo por la adquisición de los citados vehículos». 20.000,00 × 15 % = 3.000,00 euros.
  definition result.vehicle_purchase_amount equals $20,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $3,000.00

#[test]
declaration scope Test_W2AS14_Undecies_Base_Maxima_Frontera_Inferior:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Base_Maxima_Frontera_Inferior:
  # Frontera `u - 0,01` de la base máxima: 49.999,99 × 15 % = 7.499,9985 -> 7.500,00 euros con un
  # solo redondeo.
  definition result.vehicle_purchase_amount equals $49,999.99
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $7,500.00

#[test]
declaration scope Test_W2AS14_Undecies_Base_Maxima_En_El_Umbral:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Base_Maxima_En_El_Umbral:
  # Frontera `u` de la base máxima: 50.000,00 × 15 % = 7.500,00 euros exactos.
  definition result.vehicle_purchase_amount equals $50,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $7,500.00

#[test]
declaration scope Test_W2AS14_Undecies_Base_Maxima_Frontera_Superior:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Base_Maxima_Frontera_Superior:
  # Frontera `u + 0,01` de la base máxima: 50.000,01 se acota en 50.000,00 y el 15 % vuelve a dar
  # 7.500,00 euros; el tope se ve con cantidades mayores en el caso siguiente.
  definition result.vehicle_purchase_amount equals $50,000.01
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $7,500.00

#[test]
declaration scope Test_W2AS14_Undecies_Base_Maxima_Absorbe_El_Producto:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Base_Maxima_Absorbe_El_Producto:
  # Art. 14 undecies.3 visto desde arriba: 60.000,00 × 15 % serían 9.000,00 euros, pero la base se
  # acota en 50.000,00 y la deducción es de 7.500,00 euros.
  definition result.vehicle_purchase_amount equals $60,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $7,500.00

#[test]
declaration scope Test_W2AS14_Undecies_Gananciales_Acota_Antes_De_Repartir:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Gananciales_Acota_Antes_De_Repartir:
  # Art. 14 undecies.2 y .3: en gananciales sin comprador identificado se reparte *la deducción*, no
  # las cantidades, de modo que el tope de 50.000,00 euros se aplica una sola vez sobre la base entera
  # (ADR 007 §6). Un vehículo de 60.000,00 euros da 15 % × min(50.000,00; 60.000,00) = 7.500,00 euros,
  # 3.750,00 por cónyuge, y no 15 % × 30.000,00 = 4.500,00 a cada uno (9.000,00 por pareja).
  definition result.vehicle_purchase_amount equals $60,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $7,500.00

#[test]
declaration scope Test_W2AS14_Undecies_Gananciales_Cuota_Por_Conyuge:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
  internal deduction_per_spouse content money
  internal couple_total content money

scope Test_W2AS14_Undecies_Gananciales_Cuota_Por_Conyuge:
  # Art. 14 undecies.2 y .3: el reparto potestativo por mitades del apartado 2 se aplica sobre la
  # deducción ya acotada —el llamador ejecuta el *scope* una sola vez, con las cantidades del vehículo
  # completo, y divide la salida—, de modo que un vehículo de 60.000,00 euros en gananciales sin
  # comprador identificado da 7.500,00 euros de deducción y 3.750,00 por cónyuge, y no 4.500,00 a cada
  # uno (9.000,00 por pareja), que es lo que saldría de repartir las cantidades antes de acotar
  # (ADR 007 §6; regla 2 de la red de seguridad de la 2C).
  definition result.vehicle_purchase_amount equals $60,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  definition deduction_per_spouse equals
    $1.00 * (decimal of result.electric_vehicle_deduction / 2.0)
  definition couple_total equals deduction_per_spouse + deduction_per_spouse
  assertion deduction_per_spouse = $3,750.00
  assertion couple_total = $7,500.00

#[test]
declaration scope Test_W2AS14_Undecies_Reduccion_Por_Ayudas:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Reduccion_Por_Ayudas:
  # Art. 14 undecies.3: la base se reduce por las ayudas (60.000,00 − 10.000,00 = 50.000,00) y luego
  # se acota: 50.000,00 × 15 % = 7.500,00 euros.
  definition result.vehicle_purchase_amount equals $60,000.00
  definition result.public_aid_for_vehicle equals $10,000.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $7,500.00

#[test]
declaration scope Test_W2AS14_Undecies_Ayuda_Parcial_Sin_Tope:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Ayuda_Parcial_Sin_Tope:
  # Ayuda parcial con la base lejos del tope: (20.000,00 − 2.000,00) × 15 % = 2.700,00 euros.
  definition result.vehicle_purchase_amount equals $20,000.00
  definition result.public_aid_for_vehicle equals $2,000.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $2,700.00

#[test]
declaration scope Test_W2AS14_Undecies_Ayuda_Igual_A_Las_Cantidades:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Ayuda_Igual_A_Las_Cantidades:
  # Una ayuda igual a las cantidades deja la base en cero y la deducción en cero.
  definition result.vehicle_purchase_amount equals $5,000.00
  definition result.public_aid_for_vehicle equals $5,000.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00

#[test]
declaration scope Test_W2AS14_Undecies_Ayuda_Mayor_Que_Las_Cantidades:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Ayuda_Mayor_Que_Las_Cantidades:
  # Una ayuda superior a las cantidades deja la base negativa, que se acota en cero: la deducción no
  # puede convertirse en un importe negativo (ADR 003 §4.1).
  definition result.vehicle_purchase_amount equals $5,000.00
  definition result.public_aid_for_vehicle equals $8,000.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00

#[test]
declaration scope Test_W2AS14_Undecies_Base_Cero:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Base_Cero:
  # Base cero: sin cantidades satisfechas no hay deducción.
  definition result.vehicle_purchase_amount equals $0.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00

#[test]
declaration scope Test_W2AS14_Undecies_Base_Un_Centimo:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Base_Un_Centimo:
  # Un céntimo de base: el 15 por ciento es 0,0015 y no llega al céntimo de deducción.
  definition result.vehicle_purchase_amount equals $0.01
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00

#[test]
declaration scope Test_W2AS14_Undecies_Fuera_Del_Periodo:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Fuera_Del_Periodo:
  # Art. 14 undecies.1 y .5: una adquisición fuera de los ejercicios 2022 a 2026 —o un vehículo
  # afecto a una actividad económica, que el llamador acredita— no da derecho a la deducción.
  definition result.vehicle_purchase_amount equals $20,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals false
  assertion result.electric_vehicle_deduction = $0.00

#[test]
declaration scope Test_W2AS14_Undecies_Cantidades_Negativas:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction

scope Test_W2AS14_Undecies_Cantidades_Negativas:
  # Clase `negative_money`: unas cantidades satisfechas negativas son un dato fuera de dominio del
  # llamador y la base se acota en cero (ADR 003 §4.1).
  definition result.vehicle_purchase_amount equals -$1,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00
```
