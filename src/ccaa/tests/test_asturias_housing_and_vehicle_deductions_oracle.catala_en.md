> Using Asturias_housing_and_vehicle_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AS-14 Deducción por vivienda habitual de determinados colectivos (art. 14 decies) y por vehículos eléctricos (art. 14 undecies)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita junto al caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el
módulo o la `catala-metadata` congelada no reproducen el BOE, y se escala con el cierre JSON del
ticket sin ajustar el caso.

Texto fijado: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), artículo 14 decies (líneas 663-693) y artículo 14
undecies (líneas 695-713), copiados literalmente en §0. La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/asturias.json`, con huella
`6e5cbc70d858334dad13afe93ad839651cd7586a3a970857fea3c17aad51d193`: la recongelación del ADR 007 §10
separa la edad (`taxpayer_up_to_35_years`) de la condición de familia numerosa o monoparental
(`large_or_single_parent_family_member`), y este fichero prueba los dos hechos por separado.

## 0. Texto literal de los dos artículos

###### Artículo 14 decies. Deducción por adquisición o rehabilitación de vivienda habitual para determinados colectivos.

1\. Los contribuyentes que adquieran o rehabiliten una vivienda que vaya a constituir su vivienda habitual y que se ubique en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias, podrán aplicar una deducción del 5 por ciento de las cantidades satisfechas durante el ejercicio en concepto de adquisición o rehabilitación de la citada vivienda. El porcentaje de deducción será del 10 por ciento cuando la adquisición o rehabilitación se lleve a cabo por contribuyentes de hasta 35 años, así como por los miembros de familias numerosas o monoparentales.

2\. Los contribuyentes de hasta 35 años de edad que adquieran o rehabiliten inmuebles que vaya a constituir su vivienda habitual y que no se ubique en un concejo en riesgo de despoblamiento o en crisis demográfica, podrán aplicar una deducción del 5 por ciento de las cantidades satisfechas durante el ejercicio en concepto de adquisición o rehabilitación de la citada vivienda siempre y cuando el valor de los mismos no exceda de 250.000 euros.

3\. En el supuesto previsto en el apartado 1 el domicilio fiscal deberá mantenerse en el concejo en riesgo de despoblamiento o en crisis demográfica durante al menos tres años.

4\. La base máxima de esta deducción será de 10.000 euros y vendrá constituida por las cantidades invertidas durante el ejercicio en la adquisición o rehabilitación de la vivienda, incluyéndose los importes destinados a la amortización de préstamos hipotecarios.

5\. Para la aplicación de la presente deducción la base imponible del contribuyente no excederá de 35.000 euros en tributación individual ni de 45.000 euros en tributación conjunta. En el supuesto de que más de un contribuyente tenga derecho a la aplicación de la deducción por los mismos bienes para un mismo período impositivo, la base máxima de la deducción se prorrateará entre ellos por partes iguales, aplicándose el beneficio fiscal únicamente en la declaración de aquellos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

6\. En su caso, la acreditación documental de los gastos que generen derecho a deducción deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

7\. A los efectos de la presente deducción, se consideran miembros de familias numerosas a los contribuyentes que formen parte de una unidad familiar que, a fecha de devengo del impuesto, ostente el título de familia numerosa expedido por la autoridad competente en materia de servicios sociales.

8\. A los efectos de la presente deducción, se consideran miembros de familias monoparentales a las unidades familiares que cumplan los requisitos previstos en el artículo 12.

9\. **(Suprimido)**

###### Artículo 14 undecies. Deducción por adquisición de vehículos eléctricos.

1\. Los contribuyentes que adquieran vehículos eléctricos nuevos o kilómetro cero “enchufables” y de pila de combustible durante los ejercicios 2022, 2023, 2024, 2025 y 2026 tendrán derecho a aplicar una deducción del 15 por ciento de las cantidades satisfechas en el periodo impositivo por la adquisición de los citados vehículos.

2\. Para la aplicación de la presente deducción el contribuyente deberá disponer del correspondiente contrato de compraventa. En el supuesto de compraventa de vehículos en régimen de gananciales, salvo que en el contrato se identifique claramente al comprador, la deducción podrá prorratearse a partes iguales por ambos cónyuges aun cuando la factura se emita únicamente a nombre de uno de ellos.

3\. La base máxima de la deducción será de 50 000,00 euros; no obstante, a los efectos de la aplicación de la deducción, la base de la deducción se reducirá, en su caso, por el importe de las ayudas públicas percibidas por el contribuyente para la adquisición del vehículo. El beneficio fiscal resultará de aplicación al ejercicio en el que se incurra en el gasto.

4\. Únicamente darán derecho a la aplicación de la presente deducción los vehículos nuevos o kilómetro cero pertenecientes a las categorías descritas en el anexo I, Programa de incentivos 1: Adquisición de vehículos eléctricos "enchufables" y de pila combustible, del Real Decreto 266/2021, de 13 de abril, por el que se aprueba la concesión directa de ayudas a las comunidades autónomas y a las ciudades de Ceuta y Melilla para la ejecución de programas de incentivos ligados a la movilidad eléctrica (MOVES III) en el marco del Plan de Recuperación, Transformación y Resiliencia de la Economía Española.

5\. La presente deducción no resultará aplicable a vehículos afectados al desarrollo de actividades económicas por parte del adquirente.

## 1. Contrato congelado: qué precepto sostiene cada entrada

`AsturiasCollectiveHousingDeduction`:

| Precepto | Magnitud del BOE | Entrada | Operador (ADR 003 §1.1) |
| :--- | :--- | :--- | :--- |
| 14 decies.1 | vivienda en concejo en riesgo de despoblamiento o crisis demográfica | `residence_in_depopulation_risk_council` | hecho del llamador (ADR 003 §4.2), incluido el trienio del apartado 3 |
| 14 decies.1, 2.ª frase | «contribuyentes de hasta 35 años, así como … familias numerosas o monoparentales» | `taxpayer_up_to_35_years` (apartados 1 y 2) y `large_or_single_parent_family_member` (solo apartado 1) | dos hechos del llamador (ADR 007 §10) |
| 14 decies.1 | «el 5 por ciento» / «el 10 por ciento» | — | tipo, por la salida |
| 14 decies.2 | «siempre y cuando el valor de los mismos no exceda de 250.000 euros» | `home_value` | «no exceda de U» → `<=` |
| 14 decies.4 | «la base máxima … será de 10.000 euros» y «cantidades invertidas durante el ejercicio» | `amounts_paid` | tope sobre la base |
| 14 decies.5, 1.ª frase | «la base imponible … no excederá de 35.000 euros en tributación individual ni de 45.000 euros en tributación conjunta» | `general_tax_base` + `savings_tax_base`, `filing_mode` | «no excederá de U» → `<=` |
| 14 decies.5, 2.ª frase | «la base máxima de la deducción se prorrateará entre ellos por partes iguales» | `taxpayers_sharing_deduction` | tope ÷ partes |

`AsturiasElectricVehicleDeduction`:

| Precepto | Magnitud del BOE | Entrada | Operador (ADR 003 §1.1) |
| :--- | :--- | :--- | :--- |
| 14 undecies.1 | «las cantidades satisfechas en el periodo impositivo» | `vehicle_purchase_amount` | base |
| 14 undecies.1 | «durante los ejercicios 2022, 2023, 2024, 2025 y 2026» | `acquisition_within_deduction_period` | hecho del llamador |
| 14 undecies.1 | «una deducción del 15 por ciento» | — | tipo, por la salida |
| 14 undecies.3 | «la base máxima … será de 50 000,00 euros» | — | tope sobre la base |
| 14 undecies.3 | «la base de la deducción se reducirá … por el importe de las ayudas públicas percibidas» | `public_aid_for_vehicle` | resta, con suelo en `$0` |

## 2. Reglas con las que se calculan los esperados

Para el art. 14 decies, con `P` = `amounts_paid`, `A` = 10.000,00 del apartado 4, `n` =
`taxpayers_sharing_deduction`, `V` = `home_value`, `X` = `residence_in_depopulation_risk_council`,
`J` = `taxpayer_up_to_35_years`, `F` = `large_or_single_parent_family_member` y `BI` =
`general_tax_base` + `savings_tax_base`:

hay derecho cuando `X`, o cuando `J` y `V <= 250.000,00` (el apartado 2 solo nombra a los
contribuyentes de hasta 35 años, así que `F` por sí solo no abre el supuesto de fuera de los
concejos); y el tipo es `t = 0,10` cuando `X` y (`J` o `F`), `t = 0,05` en cualquier otro caso con
derecho (ADR 007 §10). Con eso,

`base = min(max(0, P), A ÷ max(n, 1))`, `D = max(0, t × base)` si `BI <= 35.000` (individual) o
`BI <= 45.000` (conjunta), y si no `D = 0`.

El reparto del apartado 5 es **sobre la base máxima, antes del tipo** («la base máxima de la
deducción se prorrateará»). Como el tipo es lineal, `t × (A ÷ n)` y `(t × A) ÷ n` coinciden hasta el
céntimo en todos los casos de este fichero con `n = 2, 3, 4, 5` de §4.6: no hay aquí un caso que
discrimine las dos lecturas, a diferencia del art. 14 de la gestión forestal (ADR 007 §6).

Para el art. 14 undecies, con `C` = `vehicle_purchase_amount`, `H` = `public_aid_for_vehicle` y `M`
= 50.000,00 del apartado 3:

`base = min(max(0, C − H), M)`, `D = max(0, 0,15 × base)` si `acquisition_within_deduction_period` y
si no `D = 0`.

Convenciones que fijan cada céntimo:

- **Un solo redondeo, al céntimo más próximo y mitad al alza** (ADR 003 §3.d.1: el nativo de
  `money`). Toda la cadena —resta de ayudas, tope de la base, reparto entre contribuyentes y
  producto por el tipo— se arrastra en `decimal` y se convierte a `money` una sola vez. Por eso los
  casos con milésimas (`$50.0015`, `$999.999`, `$7,499.9985`) esperan el redondeo del producto
  exacto y no el producto de un importe ya redondeado.
- **«No exceda de» / «no excederá de» → `<=`** (ADR 003 §1.1): el valor exacto del umbral queda
  dentro. Es lo que fijan `Home_Value_Exact` (`$250,000.00` con deducción positiva),
  `Individual_Base_Exact` (`$35,000.00`), `Joint_Base_Exact` (`$45,000.00`) y `Base_Max_Exact` del
  vehículo (`$50,000.00` con la misma deducción que `$50,000.01`).
- **Suelo `$0` en la deducción y en la base** (ADR 003 §4.1 y convención del fragmento): el producto
  negativo no llega a la cuota. Se prueba con importes negativos literales en §4.7 y §5.5.
- **Divisores a salvo de cero** con `Integer.max of (n, 1)` (convención del fragmento y ADR 003
  §3.e): `taxpayers_sharing_deduction` a `0` y a `-1` se comportan como `1`. El art. 14 decies.5
  nunca prevé cero contribuyentes con derecho —si no hay ninguno, no hay deducción que repartir— y
  el cero es una entrada fuera de dominio del llamador; el *scope* no puede dividir por cero, así
  que se acota y el caso queda fijado en §4.7.
- **`$0` se prueba en `$0` y en `$0.01`** (AGENTS.md §3): `Zero_Paid` y `One_Cent_Paid` en el art. 14
  decies, `Purchase_Zero` y `Purchase_One_Cent` en el art. 14 undecies.
- **El umbral de 250.000 no es un tope permanente.** El art. 14 decies.2 es un supuesto distinto del
  art. 14 decies.1 y el valor de la vivienda solo aparece en el segundo; por eso
  `In_Council_Enhanced_Home_Value_Over` da deducción positiva con una vivienda de `$400,000.00`. El
  caso discrimina la cadena de excepciones: si el umbral se aplicara también dentro de los concejos,
  daría `$0.00`.
- **El límite de base imponible es un requisito, no una escala**: cuando `BI` supera el umbral por un
  céntimo el resultado pasa a `$0.00`, sin reducción proporcional (`Individual_Base_Plus_One_Cent`,
  `Joint_Base_Plus_One_Cent`), porque el apartado 5 dice «no excederá».
- **La edad y la familia numerosa o monoparental son dos hechos distintos** (ADR 007 §10): fuera de
  los concejos solo la edad da derecho, de modo que un miembro de familia numerosa que ya no es «de
  hasta 35 años» queda en `$0.00` (`Out_Of_Council_Large_Family_No_Age_Zero`); dentro del concejo
  basta la condición familiar para el 10 por ciento (`In_Council_Large_Family_No_Age_Ten_Pct` →
  `$1,000.00`).

## 3. Fronteras de cada umbral (importe o tipo exacto)

| Umbral | `u − 0,01` | `u` | `u + 0,01` | Casos |
| :--- | :--- | :--- | :--- | :--- |
| `$250,000.00` (art. 14 decies.2) | `$249,999.99` → 500,00 | `$250,000.00` → 500,00 | `$250,000.01` → 0,00 | `Home_Value_*` |
| `$10,000.00` (art. 14 decies.4, base máxima) | `$9,999.99` → 1.000,00 al 10 % | `$10,000.00` → 1.000,00 | `$10,000.01` → 1.000,00 (tope) | `Base_Max_*` |
| `$50,000.00` (art. 14 undecies.3, base máxima) | `$49,999.99` → 7.500,00 | `$50,000.00` → 7.500,00 | `$50,000.01` → 7.500,00 (tope) | `Base_Max_*` del vehículo |
| `$35,000.00` (art. 14 decies.5, individual) | `$34,999.99` → 500,00 | `$35,000.00` → 500,00 | `$35,000.01` → 0,00 | `Individual_Base_*` |
| `$45,000.00` (art. 14 decies.5, conjunta) | `$44,999.99` → 500,00 | `$45,000.00` → 500,00 | `$45,000.01` → 0,00 | `Joint_Base_*` |
| 5 % (art. 14 decies.1 y .2) | 5 % × `$10,000.00` = 500,00 frente a 10 % × `$10,000.00` = 1.000,00 | | | `In_Council_No_Enhancement_Five_Pct` |
| 10 % (art. 14 decies.1, 2.ª frase) | el mismo par: el céntimo de diferencia entre 500,00 y 1.000,00 solo lo produce el tipo, tanto con la edad como con la condición familiar | | | `In_Council_Enhanced_Ten_Pct`, `In_Council_Large_Family_No_Age_Ten_Pct` |
| 15 % (art. 14 undecies.1) | 15 % × `$10,000.00` = 1.500,00, frente a 1.000,00 del 10 % y 500,00 del 5 % | | | `Vehicle_Ten_Thousand` |

Los tres porcentajes se fijan además sobre una base de `$1,000.00`: 50,00 con el 5 %
(`Rounding_Down_Thousandths` y `Rounding_Up_Thousandths`), 100,00 con el 10 % y 150,00 con el 15 %
(`Vehicle_Fifteen_Percent_Thousand`).

## 4. Art. 14 decies — `AsturiasCollectiveHousingDeduction`

### 4.1 Cero, céntimos y redondeo

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Zero_Paid:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Zero_Paid:
  # Frontera inferior de la base (art. 14 decies.4): 5 % × $0.00 = 0,000 → $0.00.
  definition result.amounts_paid equals $0.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_One_Cent_Paid:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_One_Cent_Paid:
  # «$0 se prueba en $0 y en $0.01» (AGENTS.md §3): 5 % × $0.01 = 0,0005 → $0.00.
  definition result.amounts_paid equals $0.01
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Twenty_Cents_Paid:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Twenty_Cents_Paid:
  # 5 % × $0.20 = 0,010 exactos → primer céntimo positivo de la deducción.
  definition result.amounts_paid equals $0.20
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Ten_Cents_Paid_Ten_Pct:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Ten_Cents_Paid_Ten_Pct:
  # 10 % × $0.10 = 0,010 exactos → $0.01. Fija el tipo del 10 por ciento de la segunda frase del
  # art. 14 decies.1 con la base más pequeña posible.
  definition result.amounts_paid equals $0.10
  definition result.home_value equals $400,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Rounding_Down_Thousandths:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Rounding_Down_Thousandths:
  # 5 % × $1,000.03 = 50,0015 → un solo redondeo al céntimo → $50.00 (baja).
  definition result.amounts_paid equals $1,000.03
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Rounding_Up_Thousandths:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Rounding_Up_Thousandths:
  # 5 % × $1,000.23 = 50,0115 → $50.01 (sube). El par con el caso anterior fija que el redondeo es
  # al céntimo más próximo y no un truncamiento (ADR 003 §3.d.1).
  definition result.amounts_paid equals $1,000.23
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $50.01
```

### 4.2 Los tres porcentajes y la cadena de supuestos de los apartados 1 y 2

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_No_Enhancement_Five_Pct:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_No_Enhancement_Five_Pct:
  # Art. 14 decies.1, supuesto general en concejo: 5 % × $10,000.00 = $500.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_Enhanced_Ten_Pct:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_Enhanced_Ten_Pct:
  # Art. 14 decies.1, 2.ª frase: «El porcentaje de deducción será del 10 por ciento» →
  # 10 % × $10,000.00 = $1,000.00. Único cambio frente al caso anterior: el hecho potenciador.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_Enhanced_Base_Capped:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_Enhanced_Base_Capped:
  # Art. 14 decies.4: base = min($20,000.00; $10,000.00) = $10,000.00 → 10 % = $1,000.00. Sin tope
  # serían $2,000.00: el caso discrimina el tope de la base.
  definition result.amounts_paid equals $20,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_No_Enhancement_Base_Capped:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_No_Enhancement_Base_Capped:
  # 5 % × min($20,000.00; $10,000.00) = 5 % × $10,000.00 = $500.00. Sin tope serían $1,000.00.
  definition result.amounts_paid equals $20,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Out_Of_Council_Enhanced_Five_Pct:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Out_Of_Council_Enhanced_Five_Pct:
  # Art. 14 decies.2: fuera de los concejos y con valor de $200,000.00 (no excede de 250.000), 5 % ×
  # min($10,000.00; $10,000.00) = $500.00. La edad da el derecho pero NO eleva el tipo al 10 por
  # ciento: el 10 por ciento solo existe en el apartado 1 (ADR 007 §10).
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Out_Of_Council_No_Enhancement_Zero:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Out_Of_Council_No_Enhancement_Zero:
  # Fuera de los concejos el art. 14 decies.2 exige «contribuyentes de hasta 35 años de edad», hecho
  # que la metadata recongelada entrega en `taxpayer_up_to_35_years` (ADR 007 §10). Sin la edad y sin
  # concejo no hay supuesto aplicable: $0.00 aunque la base imponible cumpla y la vivienda valga
  # $200,000.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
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
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Out_Of_Council_Large_Family_No_Age_Zero:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Out_Of_Council_Large_Family_No_Age_Zero:
  # Caso de control del ADR 007 §10, que es el que la duda D1 no podía escribir contra la interfaz
  # anterior: un miembro de familia numerosa que ya no es «de hasta 35 años» y compra fuera de un
  # concejo. El apartado 2 solo nombra a los contribuyentes de hasta 35 años de edad («los
  # contribuyentes de hasta 35 años de edad que adquieran o rehabiliten inmuebles … que no se ubique en
  # un concejo en riesgo de despoblamiento») y el apartado 1 exige el concejo, así que el valor de
  # $200,000.00 y la base imponible de $20,000.00 no sirven de nada: $0.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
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
declaration scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_Large_Family_No_Age_Ten_Pct:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_Large_Family_No_Age_Ten_Pct:
  # La otra mitad del caso de control del ADR 007 §10: «El porcentaje de deducción será del 10 por
  # ciento cuando la adquisición o rehabilitación se lleve a cabo por contribuyentes de hasta 35 años,
  # así como por los miembros de familias numerosas o monoparentales» —dentro del concejo del apartado
  # 1 basta la condición familiar—. 10 % × min($10,000.00; $10,000.00) = $1,000.00, sin la edad.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $1,000.00
```

### 4.3 Base máxima de 10.000 (art. 14 decies.4)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Base_Max_Minus_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Base_Max_Minus_One_Cent:
  # u − 0,01 de la base máxima: 10 % × $9,999.99 = 999,999 → $1,000.00 (el céntimo que falta en la
  # base no llega a bajar la deducción, porque el producto aún redondea al alza).
  definition result.amounts_paid equals $9,999.99
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Base_Max_Exact:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Base_Max_Exact:
  # Base exactamente en el tope: 10 % × $10,000.00 = $1,000.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Base_Max_Plus_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Base_Max_Plus_One_Cent:
  # u + 0,01: base = min($10,000.01; $10,000.00) = $10,000.00 → 10 % = $1,000.00.
  definition result.amounts_paid equals $10,000.01
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Base_Max_Plus_Ten_Cents:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Base_Max_Plus_Ten_Cents:
  # El caso que discrimina el tope del redondeo solo: 10 % × $10,000.10 = $1,000.01 sin tope, y
  # $1,000.00 con el tope del apartado 4 aplicado sobre la base antes del tipo.
  definition result.amounts_paid equals $10,000.10
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Base_Max_Five_Pct_Capped:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Base_Max_Five_Pct_Capped:
  # Al 5 por ciento el tope también muerde: 5 % × $10,002.00 = $500.10 sin tope frente a
  # 5 % × $10,000.00 = $500.00 con el tope del apartado 4.
  definition result.amounts_paid equals $10,002.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Base_Max_Five_Pct_Minus:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Base_Max_Five_Pct_Minus:
  # u − 0,01 al 5 por ciento: 5 % × $9,999.99 = 499,9995 → $500.00 redondeado al céntimo.
  definition result.amounts_paid equals $9,999.99
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```

### 4.4 Valor de la vivienda de 250.000 (art. 14 decies.2) y precedencia del supuesto del apartado 1

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Home_Value_Minus_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Home_Value_Minus_One_Cent:
  # u − 0,01: valor $249,999.99 no excede de 250.000 → 5 % × $10,000.00 = $500.00.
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
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Home_Value_Exact:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Home_Value_Exact:
  # u: «siempre y cuando el valor de los mismos no exceda de 250.000 euros» → $250,000.00 cumple:
  # 5 % × $10,000.00 = $500.00.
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
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Home_Value_Plus_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Home_Value_Plus_One_Cent:
  # u + 0,01: $250,000.01 excede de 250.000 → el supuesto del apartado 2 no se aplica → $0.00.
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
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Home_Value_Way_Over:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Home_Value_Way_Over:
  # Vivienda de $400,000.00 fuera de concejo: el umbral no admite grados, $0.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $400,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_Enhanced_Home_Value_Over:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_Enhanced_Home_Value_Over:
  # Precedencia de la cadena de excepciones: el umbral de 250.000 euros solo existe en el apartado
  # 2. Dentro del concejo y con el hecho potenciador, 10 % × $10,000.00 = $1,000.00 aunque la
  # vivienda valga $400,000.00. Si el umbral se aplicara también aquí, el caso daría $0.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $400,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_No_Enhancement_Home_Value_Over:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_In_Council_No_Enhancement_Home_Value_Over:
  # Dentro del concejo sin hecho potenciador y con vivienda de $400,000.00: el apartado 1 no mira el
  # valor de la vivienda, 5 % × $10,000.00 = $500.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $400,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```

### 4.5 Base imponible de 35.000 (individual) y 45.000 (conjunta) — art. 14 decies.5

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Individual_Base_Minus_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Individual_Base_Minus_One_Cent:
  # u − 0,01 del umbral individual: $30,000.00 + $4,999.99 = $34,999.99 no excede de 35.000 →
  # 5 % × $10,000.00 = $500.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Individual_Base_Exact:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Individual_Base_Exact:
  # u: $30,000.00 + $5,000.00 = $35,000.00, «no excederá de 35.000 euros» → cumple: $500.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Individual_Base_Plus_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Individual_Base_Plus_One_Cent:
  # u + 0,01: $30,000.01 + $5,000.00 = $35,000.01 excede → la deducción no se aplica, $0.00 (no hay
  # reducción proporcional: el apartado 5 es un requisito, no una escala).
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Individual_Base_Over_Right:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Individual_Base_Over_Right:
  # $40,000.00 de base imponible en individual: supera los 35.000 y el umbral de 45.000 no existe en
  # individual → $0.00, aunque en conjunta la misma cifra cumpliría.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Joint_Base_Minus_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Joint_Base_Minus_One_Cent:
  # u − 0,01 del umbral conjunto: $40,000.00 + $4,999.99 = $44,999.99 → 5 % × $10,000.00 = $500.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Joint_Base_Exact:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Joint_Base_Exact:
  # u: $40,000.00 + $5,000.00 = $45,000.00 cumple en conjunta → $500.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Joint_Base_Plus_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Joint_Base_Plus_One_Cent:
  # u + 0,01: $40,000.01 + $5,000.00 = $45,000.01 excede → $0.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Joint_Base_Above_Individual_Limit:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Joint_Base_Above_Individual_Limit:
  # $36,000.00 en conjunta: supera los 35.000 de la individual y cumple los 45.000 de la conjunta →
  # $500.00. El caso fija que la modalidad elige el umbral.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```

### 4.6 Prorrateo de la base máxima (art. 14 decies.5, 2.ª frase)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Two_Taxpayers:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Two_Taxpayers:
  # Base máxima repartida: $10,000.00 ÷ 2 = $5,000.00; base = min($12,000.00; $5,000.00) =
  # $5,000.00; 5 % = $250.00. Sin prorrateo serían $500.00.
  definition result.amounts_paid equals $12,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.collective_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Two_Taxpayers_Ten_Pct:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Two_Taxpayers_Ten_Pct:
  # $10,000.00 ÷ 2 = $5,000.00; 10 % × $5,000.00 = $500.00.
  definition result.amounts_paid equals $12,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.collective_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Two_Below_Prorated_Cap:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Two_Below_Prorated_Cap:
  # La inversión queda por debajo de la base repartida: min($4,000.00; $5,000.00) = $4,000.00 →
  # 10 % = $400.00.
  definition result.amounts_paid equals $4,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.collective_housing_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Three_Thirds_Thousandths:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Three_Thirds_Thousandths:
  # $10,000.00 ÷ 3 = 3.333,3333…; 5 % × 3.333,3333… = 166,6666… → un solo redondeo → $166.67.
  # El caso fija que el reparto y el producto se arrastran en decimal (ADR 003 §3.d.1).
  definition result.amounts_paid equals $12,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.collective_housing_deduction = $166.67
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Three_Ten_Pct:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Three_Ten_Pct:
  # $10,000.00 ÷ 3 = 3.333,3333…; 10 % = 333,3333… → $333.33.
  definition result.amounts_paid equals $12,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.collective_housing_deduction = $333.33
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Three_Below_Cap:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Three_Below_Cap:
  # min($2,000.00; 3.333,3333…) = $2,000.00 → 10 % = $200.00: la base repartida no recorta.
  definition result.amounts_paid equals $2,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.collective_housing_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Four_Exact:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Four_Exact:
  # $10,000.00 ÷ 4 = $2,500.00; 10 % × $2,500.00 = $250.00.
  definition result.amounts_paid equals $12,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.collective_housing_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Five_Exact:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Sharing_Five_Exact:
  # $10,000.00 ÷ 5 = $2,000.00; 5 % × $2,000.00 = $100.00.
  definition result.amounts_paid equals $12,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 5
  assertion result.collective_housing_deduction = $100.00
```

### 4.7 Divisor a cero (`zero_divisor`) y entradas negativas (`negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Zero_Sharing_Divisor:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Zero_Sharing_Divisor:
  # `zero_divisor`: el divisor se protege con `Integer.max of (n, 1)` (convención del fragmento,
  # ADR 003 §3.e). Cero contribuyentes con derecho es una entrada fuera de dominio y el reparto no
  # puede dividir por cero: con la protección, base = min($10,000.00; $10,000.00) → 10 % → $1,000.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.collective_housing_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Zero_Sharing_Divisor_Five_Pct:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Zero_Sharing_Divisor_Five_Pct:
  # Mismo divisor a cero con el 5 por ciento y una inversión por encima del tope:
  # min($20,000.00; $10,000.00) = $10,000.00 → 5 % = $500.00.
  definition result.amounts_paid equals $20,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.collective_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Negative_Sharing_Divisor:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Negative_Sharing_Divisor:
  # Un número negativo de contribuyentes también queda fuera de dominio; `Integer.max of (n, 1)` lo
  # lleva a 1 → 10 % × $10,000.00 = $1,000.00. Un divisor negativo sin proteger daría una base
  # negativa y, con el suelo en $0, una deducción de $0.00: el caso separa las dos conductas.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals -1
  assertion result.collective_housing_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Negative_Amounts_Paid:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Negative_Amounts_Paid:
  # `negative_money`: 5 % × (−$5,000.00) sería negativo; el suelo en $0 (ADR 003 §4.1) lo deja en
  # $0.00.
  definition result.amounts_paid equals -$5,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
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
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Negative_Amounts_Paid_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Negative_Amounts_Paid_One_Cent:
  # El `u − 0,01` del importe cero por abajo: 10 % × (−$0.01) = −0,001 → $0.00 con el suelo.
  definition result.amounts_paid equals -$0.01
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Negative_Home_Value:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Negative_Home_Value:
  # Un valor de vivienda negativo (−$100.00) no «excede de 250.000 euros», así que el supuesto del
  # apartado 2 sigue cumpliéndose: 5 % × $10,000.00 = $500.00. El *scope* no convierte una entrada
  # fuera de dominio en pérdida de la deducción; solo el importe negativo de la base se acota.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals -$100.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.taxpayer_up_to_35_years equals true
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Negative_General_Tax_Base:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Negative_General_Tax_Base:
  # Base imponible negativa (−$0.01): no excede de 35.000 → el límite del apartado 5 se cumple y la
  # deducción es 5 % × $10,000.00 = $500.00.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals -$0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Housing_Negative_Savings_Tax_Base:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasCollectiveHousingDeduction
scope Test_Oracle_Asturias_W2AS14_Housing_Negative_Savings_Tax_Base:
  # Base del ahorro negativa: $10,000.00 + (−$1,000.00) = $9,000.00 → el límite se cumple y la
  # deducción es $500.00. Fija que el límite se mide sobre la suma de las dos bases.
  definition result.amounts_paid equals $10,000.00
  definition result.home_value equals $200,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.taxpayer_up_to_35_years equals false
  definition result.large_or_single_parent_family_member equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.collective_housing_deduction = $500.00
```

## 5. Art. 14 undecies — `AsturiasElectricVehicleDeduction`

### 5.1 Cero, céntimos, redondeo y el tipo del 15 por ciento

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Purchase_Zero:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Purchase_Zero:
  # Frontera inferior: 15 % × $0.00 = 0,000 → $0.00.
  definition result.vehicle_purchase_amount equals $0.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Purchase_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Purchase_One_Cent:
  # «$0 se prueba en $0 y en $0.01»: 15 % × $0.01 = 0,0015 → $0.00.
  definition result.vehicle_purchase_amount equals $0.01
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Purchase_Twenty_Cents:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Purchase_Twenty_Cents:
  # 15 % × $0.20 = 0,030 exactos → $0.03.
  definition result.vehicle_purchase_amount equals $0.20
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.03
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Fifteen_Percent_Thousand:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Fifteen_Percent_Thousand:
  # Art. 14 undecies.1: «una deducción del 15 por ciento» → 15 % × $1,000.00 = $150.00. La misma base
  # daría $50.00 al 5 por ciento y $100.00 al 10 por ciento: el caso fija el tipo exacto.
  definition result.vehicle_purchase_amount equals $1,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Rounding_Down_Thousandths:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Rounding_Down_Thousandths:
  # 15 % × $1,000.42 = 150,063 → $150.06 (baja).
  definition result.vehicle_purchase_amount equals $1,000.42
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $150.06
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Rounding_Up_Thousandths:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Rounding_Up_Thousandths:
  # 15 % × $1,000.46 = 150,069 → $150.07 (sube): el redondeo es al céntimo más próximo.
  definition result.vehicle_purchase_amount equals $1,000.46
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $150.07
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Ten_Thousand:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Ten_Thousand:
  # Caso medio de la deducción: 15 % × $10,000.00 = $1,500.00.
  definition result.vehicle_purchase_amount equals $10,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Twenty_Five_Thousand:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Twenty_Five_Thousand:
  # 15 % × $25,000.00 = $3,750.00, exactamente la mitad del tope de 50.000.
  definition result.vehicle_purchase_amount equals $25,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $3,750.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Purchase_Below_Cap_No_Aid:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Purchase_Below_Cap_No_Aid:
  # Por debajo del tope: 15 % × $45,000.00 = $6,750.00. En el tope serían $7,500.00, así que el caso
  # fija que el tope no se aplica antes de tiempo.
  definition result.vehicle_purchase_amount equals $45,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $6,750.00
```

### 5.2 Base máxima de 50.000 (art. 14 undecies.3)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Base_Max_Minus_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Base_Max_Minus_One_Cent:
  # u − 0,01: 15 % × $49,999.99 = 7.499,9985 → $7,500.00 redondeado al céntimo.
  definition result.vehicle_purchase_amount equals $49,999.99
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $7,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Base_Max_Exact:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Base_Max_Exact:
  # u: 15 % × $50,000.00 = $7,500.00.
  definition result.vehicle_purchase_amount equals $50,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $7,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Base_Max_Plus_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Base_Max_Plus_One_Cent:
  # u + 0,01: base = min($50,000.01; $50,000.00) = $50,000.00 → $7,500.00.
  definition result.vehicle_purchase_amount equals $50,000.01
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $7,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Base_Max_Plus_Sixty_Cents:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Base_Max_Plus_Sixty_Cents:
  # El caso que discrimina el tope del redondeo: 15 % × $50,000.60 = $7,500.09 sin tope y
  # $7,500.00 con el tope del apartado 3 aplicado sobre la base antes del tipo.
  definition result.vehicle_purchase_amount equals $50,000.60
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $7,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Purchase_One_Hundred_Thousand:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Purchase_One_Hundred_Thousand:
  # Muy por encima del tope: 15 % × $50,000.00 = $7,500.00 (sin tope serían $15,000.00).
  definition result.vehicle_purchase_amount equals $100,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $7,500.00
```

### 5.3 Reducción por ayudas públicas (art. 14 undecies.3)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_Reduces_Base:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_Reduces_Base:
  # «la base de la deducción se reducirá … por el importe de las ayudas públicas»:
  # $30,000.00 − $5,000.00 = $25,000.00 → 15 % = $3,750.00. Sin la reducción serían $4,500.00.
  definition result.vehicle_purchase_amount equals $30,000.00
  definition result.public_aid_for_vehicle equals $5,000.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $3,750.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_No_Aid_Full_Base:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_No_Aid_Full_Base:
  # Misma compra sin ayudas: 15 % × $30,000.00 = $4,500.00.
  definition result.vehicle_purchase_amount equals $30,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $4,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_Equals_Purchase:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_Equals_Purchase:
  # La ayuda deja la base en cero: $10,000.00 − $10,000.00 = $0.00 → $0.00.
  definition result.vehicle_purchase_amount equals $10,000.00
  definition result.public_aid_for_vehicle equals $10,000.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_One_Cent_Below_Purchase:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_One_Cent_Below_Purchase:
  # u − 0,01 de la ayuda que anula la base: $10,000.00 − $9,999.99 = $0.01 → 15 % × $0.01 = 0,0015
  # → $0.00.
  definition result.vehicle_purchase_amount equals $10,000.00
  definition result.public_aid_for_vehicle equals $9,999.99
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_One_Cent_Over_Purchase:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_One_Cent_Over_Purchase:
  # u + 0,01: $10,000.00 − $10,000.01 = −$0.01, que el suelo en $0 de la base (ADR 003 §4.1) deja
  # en $0.00 en lugar de en una deducción negativa.
  definition result.vehicle_purchase_amount equals $10,000.00
  definition result.public_aid_for_vehicle equals $10,000.01
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_Exceeds_Purchase:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_Exceeds_Purchase:
  # Ayuda muy superior a la compra: $5,000.00 − $20,000.00 es negativo → base $0.00 → $0.00.
  definition result.vehicle_purchase_amount equals $5,000.00
  definition result.public_aid_for_vehicle equals $20,000.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Zero_Purchase_With_Aid:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Zero_Purchase_With_Aid:
  # Compra de $0.00 con una ayuda de $500.00: la base queda en $0.00 por el suelo, no en −$500.00.
  definition result.vehicle_purchase_amount equals $0.00
  definition result.public_aid_for_vehicle equals $500.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_Below_Cap_Both_Orders:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_Below_Cap_Both_Orders:
  # $45,000.00 − $2,000.00 = $43,000.00, por debajo del tope → 15 % = $6,450.00. Caso de control
  # del orden «reducir y acotar»: el resultado no depende del orden.
  definition result.vehicle_purchase_amount equals $45,000.00
  definition result.public_aid_for_vehicle equals $2,000.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $6,450.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_Reaching_Cap_Reduce_Then_Cap:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_Reaching_Cap_Reduce_Then_Cap:
  # El caso que discrimina el orden del apartado 3 (ver §6, duda D2): reducir y después acotar da
  # $55,000.00 − $5,000.00 = $50,000.00, que es el tope → 15 % = $7,500.00; acotando antes saldría
  # $50,000.00 − $5,000.00 = $45,000.00 → $6,750.00. El texto reduce «la base de la deducción» y la
  # nota 3 del fragmento congelado fija ese orden, así que se espera $7,500.00.
  definition result.vehicle_purchase_amount equals $55,000.00
  definition result.public_aid_for_vehicle equals $5,000.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $7,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_On_Capped_Purchase_Coincident:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Aid_On_Capped_Purchase_Coincident:
  # Compra en el tope con ayuda: $50,000.00 − $5,000.00 = $45,000.00 por las dos lecturas →
  # 15 % = $6,750.00.
  definition result.vehicle_purchase_amount equals $50,000.00
  definition result.public_aid_for_vehicle equals $5,000.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $6,750.00
```

### 5.4 Ejercicio fuera del período 2022-2026 (art. 14 undecies.1)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Outside_Period:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Outside_Period:
  # Compra corriente de $30,000.00 en un ejercicio fuera de la lista de los ejercicios 2022 a 2026:
  # 15 % serían $4,500.00, pero el apartado 1 no alcanza al ejercicio → $0.00.
  definition result.vehicle_purchase_amount equals $30,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals false
  assertion result.electric_vehicle_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Outside_Period_At_Cap:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Outside_Period_At_Cap:
  # Compra de $100,000.00 fuera del período: $0.00 aunque la base quepa en el tope.
  definition result.vehicle_purchase_amount equals $100,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals false
  assertion result.electric_vehicle_deduction = $0.00
```

### 5.5 Entradas negativas (`negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Negative_Purchase:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Negative_Purchase:
  # `negative_money`: 15 % × (−$5,000.00) es negativo → suelo en $0 → $0.00.
  definition result.vehicle_purchase_amount equals -$5,000.00
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Negative_Purchase_One_Cent:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Negative_Purchase_One_Cent:
  # El `u − 0,01` del importe cero por abajo: 15 % × (−$0.01) = −0,0015 → $0.00.
  definition result.vehicle_purchase_amount equals -$0.01
  definition result.public_aid_for_vehicle equals $0.00
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS14_Vehicle_Negative_Purchase_And_Aid:
  output result scope Asturias_housing_and_vehicle_deductions.AsturiasElectricVehicleDeduction
scope Test_Oracle_Asturias_W2AS14_Vehicle_Negative_Purchase_And_Aid:
  # Compra −$100.00 con una ayuda de −$0.01: la base es negativa por las dos lecturas posibles del
  # apartado 3 (−$99.99 restando, −$100.00 acotando antes la ayuda) y el suelo la deja en $0.00.
  definition result.vehicle_purchase_amount equals -$100.00
  definition result.public_aid_for_vehicle equals -$0.01
  definition result.acquisition_within_deduction_period equals true
  assertion result.electric_vehicle_deduction = $0.00
```

## 6. Lo que este fichero no puede probar, y dudas abiertas

- **No hay escala autonómica en este ticket.** Los dos `scopes` son un tipo por una base topada: no
  hay tramos, ni columna «Cuota íntegra» que cerrar, ni límite de tramo inferior que probar. La
  escala del art. 2 es del ticket `W2-AS-01` (`test_asturias_scale…`) y el caso de control del ADR
  007 §5 (`general_taxable_base = $70,000.00` → `regional_general_gross_tax = $11,377.61`) no se
  reejecuta aquí.
- **La cadena de excepciones del art. 14 decies** tiene tres ramas con deducción —concejo con la edad
  o la condición familiar al 10 %, concejo sin ninguno de los dos al 5 %, fuera de concejo al 5 % con
  la edad y el umbral de 250.000— y una rama muda (`$0.00`), que es la del apartado 2 sin la edad
  aunque haya familia numerosa. Se prueban las cuatro en §4.2 y la precedencia del apartado 1 sobre el
  umbral del apartado 2 en §4.4.
- **Duda D1 (`alta`, necesita ADR): cerrada por el ADR 007 §10.** La interfaz anterior metía en
  `enhanced_percentage_condition_met` dos hechos que el BOE separa: ser «de hasta 35 años» (art. 14
  decies.2, supuesto de fuera de los concejos) y ser miembro de familia numerosa o monoparental (art.
  14 decies.1, solo para elevar el tipo dentro de los concejos). El Planner recongeló la metadata con
  dos entradas, `taxpayer_up_to_35_years` y `large_or_single_parent_family_member`, y con ellas el
  caso que antes no se podía escribir ya está en §4.2: un contribuyente que no es «de hasta 35 años»
  y sí es miembro de familia numerosa fuera de un concejo da `$0.00`
  (`Out_Of_Council_Large_Family_No_Age_Zero`) y dentro del concejo da `$1,000.00`
  (`In_Council_Large_Family_No_Age_Ten_Pct`), que son dos de los tres casos de control del ADR 007
  §10. El tercero —30 años, fuera de concejo, valor `$250,000.00` → `$500.00`— es `Home_Value_Exact`.
- **Duda D2 (`media`): cerrada por la nota 3 del fragmento congelado.** El art. 14 undecies.3 no dice
  si la base se reduce antes o después de acotarse en 50.000, pero la nota del backlog fija «reducir
  y después acotar» (`min(50.000; max(0; C − H))`), y con esa lectura `$60,000.00` de compra con
  `$10,000.00` de ayuda da base `$50,000.00` → `$7,500.00`, mientras que acotando antes saldría
  `$40,000.00` → `$6,000.00`. El caso discriminante está afirmado en §5.3
  (`Vehicle_Aid_Reaching_Cap_Reduce_Then_Cap`: `$55,000.00` de compra con `$5,000.00` de ayuda →
  `$7,500.00`, y no `$6,750.00`); los demás casos de §5.3 coinciden por los dos caminos.
- **Duda D3 (`baja`).** El art. 14 undecies.5 (vehículos afectos a actividades económicas) y el
  art. 14 undecies.2 (prorrateo entre cónyuges en gananciales) no tienen entrada en la spec
  congelada ni divisor en el `scope`, así que son hechos del llamador y aquí no se pueden probar. El
  art. 14 decies.3 (tres años de domicilio fiscal) y el art. 14 decies.6 (acreditación documental)
  tampoco: se suponen dentro de `residence_in_depopulation_risk_council` y de la propia factura.
- **Duda D4 (`baja`).** El Manual práctico de Renta 2025 solo alcanza a los ejercicios 2024 y 2025
  del art. 14 undecies.1, mientras que el texto fijado incluye 2026 por el art. 39.21 de la Ley
  5/2025. Manda el texto fijado y el booleano `acquisition_within_deduction_period` lo resuelve el
  llamador (duda D-AS-09 del Planner).
- **Duda D5 (`baja`).** El Manual añade para el vehículo «Cada contribuyente tendrá derecho a aplicar
  la deducción por un solo vehículo», requisito que el texto fijado no contiene: no se modela
  (AGENTS.md §1.1) y no se prueba (duda D-AS-10 del Planner).
- **Clases de entrada.** No hay `empty_and_singleton_list` ni `boundary_dates` en este ticket: las
  entradas son importes, dos booleanos, un `FilingMode` y un entero. Las dos clases declaradas se
  cubren con importes negativos literales (§4.7 y §5.5) y con el divisor a `0` y a `-1` (§4.7).
