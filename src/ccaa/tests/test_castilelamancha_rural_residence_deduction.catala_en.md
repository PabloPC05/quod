> Using CastileLaMancha_rural_residence_deduction

# Tests de frontera — W2-CM-10. Deducción por residencia habitual en zonas rurales (art. 12 bis)

El art. 12 bis tiene seis porcentajes y dos umbrales de población: la tabla cruza la clase de zona
(intensa, extrema o en riesgo de despoblación) con los dos escalones del padrón municipal, 2.000 y
5.000 habitantes. Los umbrales de población se prueban en el habitante anterior, en el valor exacto
y en el siguiente: 1.999, 2.000 y 2.001, y 4.999, 5.000 y 5.001. Los porcentajes no son una entrada
del `scope` sino el resultado de la tabla, así que su frontera se ancla en el céntimo del importe:
se aplican sobre una cuota íntegra autonómica de 2.207,00 euros, la del caso de control del ticket,
donde los seis tipos dan importes exactos en céntimos (441,40 / 331,05 con el 20 % y el 15 %,
551,75 / 441,40 con el 25 % y el 20 %, y 331,05 / 220,70 con el 15 % y el 10 %), y se añaden los dos
casos de céntimo que separan un solo redondeo de dos.

Todos los importes esperados están calculados a mano desde el texto legal fijado, sin ejecutar el
módulo: el porcentaje de la letra que corresponda por la clase de zona y el escalón de población,
multiplicado por la cuota íntegra autonómica, más el importe que el llamador entrega del otro
cónyuge. La cadena se compone en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1),
de modo que el céntimo esperado es el del producto exacto redondeado una vez.

La clase de entrada `negative_money` del ticket se cubre con la cuota íntegra autonómica negativa y
con el importe negativo del otro cónyuge, que el suelo en `$0` de cada sumando lleva a cero
(ADR 003 §4.1). El cuarto supuesto del Manual de Renta 2025 —zonas rurales intermedias con
predominio de la actividad agrícola, al 15 %— no se modela (ADR 007 §9): el caso de un municipio de
1.500 habitantes con las tres clases en `false` fija que el modelo devuelve `$0.00` y no el 15 % que
el Manual publica para ese supuesto.

## Zona de intensa despoblación: 20 % y 15 % (art. 12 bis.1.a)

```catala
#[test]
declaration scope Test_W2CM10_Intensa_1999_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Intensa_1999_Habitantes:
  definition result.municipality_population equals 1999
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Un habitante por debajo de 2.000: el escalón alto de la letra a) da el 20 % de la cuota.
  # 2.207,00 × 0,20 = 441,40.
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_W2CM10_Intensa_2000_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Intensa_2000_Habitantes:
  definition result.municipality_population equals 2000
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Frontera exacta de los 2.000: «igual o superior a 2.000» es `>= 2000`, así que este habitante ya
  # cae en el escalón del 15 %. 2.207,00 × 0,15 = 331,05.
  assertion result.rural_residence_deduction = $331.05
```
```catala
#[test]
declaration scope Test_W2CM10_Intensa_2001_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Intensa_2001_Habitantes:
  definition result.municipality_population equals 2001
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Un habitante por encima de 2.000: sigue en el escalón del 15 %. 2.207,00 × 0,15 = 331,05.
  assertion result.rural_residence_deduction = $331.05
```
```catala
#[test]
declaration scope Test_W2CM10_Intensa_4999_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Intensa_4999_Habitantes:
  definition result.municipality_population equals 4999
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Último habitante del escalón alto de la letra a): «inferior a 5.000» admite 4.999.
  # 2.207,00 × 0,15 = 331,05.
  assertion result.rural_residence_deduction = $331.05
```
```catala
#[test]
declaration scope Test_W2CM10_Intensa_5000_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Intensa_5000_Habitantes:
  definition result.municipality_population equals 5000
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Frontera exacta de los 5.000: ninguna de las dos letras de la zona de intensa despoblación llega
  # a este padrón —la segunda exige «inferior a 5.000»— y el precepto no fija porcentaje, así que la
  # deducción es $0.00.
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM10_Intensa_5001_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Intensa_5001_Habitantes:
  definition result.municipality_population equals 5001
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Un habitante por encima de 5.000: fuera de los dos escalones del precepto, sin deducción.
  assertion result.rural_residence_deduction = $0.00
```

## Zona de extrema despoblación: 25 % y 20 % (art. 12 bis.1.b)

```catala
#[test]
declaration scope Test_W2CM10_Extrema_1999_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Extrema_1999_Habitantes:
  definition result.municipality_population equals 1999
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Escalón alto de la letra b): el 25 % de la cuota. 2.207,00 × 0,25 = 551,75.
  assertion result.rural_residence_deduction = $551.75
```
```catala
#[test]
declaration scope Test_W2CM10_Extrema_2000_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Extrema_2000_Habitantes:
  definition result.municipality_population equals 2000
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Frontera exacta de los 2.000 en la letra b): el 20 %. 2.207,00 × 0,20 = 441,40.
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_W2CM10_Extrema_2001_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Extrema_2001_Habitantes:
  definition result.municipality_population equals 2001
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Un habitante por encima de 2.000: el 20 % del escalón alto. 2.207,00 × 0,20 = 441,40.
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_W2CM10_Extrema_4999_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Extrema_4999_Habitantes:
  definition result.municipality_population equals 4999
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Último habitante del escalón alto de la letra b): el 20 %. 2.207,00 × 0,20 = 441,40.
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_W2CM10_Extrema_5000_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Extrema_5000_Habitantes:
  definition result.municipality_population equals 5000
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Frontera exacta de los 5.000: la letra b) tampoco llega a este padrón y no hay deducción.
  assertion result.rural_residence_deduction = $0.00
```

## Zona en riesgo de despoblación: 15 % y 10 % (art. 12 bis.1.c)

```catala
#[test]
declaration scope Test_W2CM10_Riesgo_1999_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Riesgo_1999_Habitantes:
  definition result.municipality_population equals 1999
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Escalón alto de la letra c): el 15 % de la cuota. 2.207,00 × 0,15 = 331,05.
  assertion result.rural_residence_deduction = $331.05
```
```catala
#[test]
declaration scope Test_W2CM10_Riesgo_2000_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Riesgo_2000_Habitantes:
  definition result.municipality_population equals 2000
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Frontera exacta de los 2.000 en la letra c): el 10 %. 2.207,00 × 0,10 = 220,70.
  assertion result.rural_residence_deduction = $220.70
```
```catala
#[test]
declaration scope Test_W2CM10_Riesgo_2001_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Riesgo_2001_Habitantes:
  definition result.municipality_population equals 2001
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Un habitante por encima de 2.000: el 10 % del escalón alto. 2.207,00 × 0,10 = 220,70.
  assertion result.rural_residence_deduction = $220.70
```
```catala
#[test]
declaration scope Test_W2CM10_Riesgo_4999_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Riesgo_4999_Habitantes:
  definition result.municipality_population equals 4999
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Último habitante del escalón alto de la letra c): el 10 %. 2.207,00 × 0,10 = 220,70.
  assertion result.rural_residence_deduction = $220.70
```
```catala
#[test]
declaration scope Test_W2CM10_Riesgo_5000_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Riesgo_5000_Habitantes:
  definition result.municipality_population equals 5000
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Frontera exacta de los 5.000: la letra c) tampoco llega a este padrón y no hay deducción.
  assertion result.rural_residence_deduction = $0.00
```

## El supuesto que no se modela (ADR 007 §9)

```catala
#[test]
declaration scope Test_W2CM10_Sin_Clase_De_Zona_1500_Habitantes:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Sin_Clase_De_Zona_1500_Habitantes:
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Municipio de 1.500 habitantes de una zona rural intermedia con predominio de la actividad
  # agrícola: el Manual de Renta 2025 publica para ese supuesto el 15 % (331,05 euros), pero el texto
  # fijado del art. 12 bis no lo recoge y el modelo no lo produce (ADR 007 §9). Sin clase de zona,
  # la deducción es $0.00.
  assertion result.rural_residence_deduction = $0.00
```

## El redondeo de la cadena, en el céntimo

```catala
#[test]
declaration scope Test_W2CM10_Diez_Por_Ciento_Fraccion_De_Centimo:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Diez_Por_Ciento_Fraccion_De_Centimo:
  definition result.municipality_population equals 3000
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals true
  definition result.regional_gross_tax equals $2,207.03
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # El producto exacto es 2.207,03 × 0,10 = 220,703: la conversión a `money` es la única de la
  # cadena (ADR 003 §3.d.1) y redondea al céntimo más próximo, 220,70.
  assertion result.rural_residence_deduction = $220.70
```
```catala
#[test]
declaration scope Test_W2CM10_Veinte_Por_Ciento_Un_Centimo_Exacto:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Veinte_Por_Ciento_Un_Centimo_Exacto:
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $0.05
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # 0,05 × 0,20 = 0,01 exacto: el céntimo mínimo que produce el porcentaje más bajo con la cuota
  # más pequeña que lo alcanza.
  assertion result.rural_residence_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2CM10_Veinticinco_Por_Ciento_Bajo_El_Centimo:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Veinticinco_Por_Ciento_Bajo_El_Centimo:
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals false
  definition result.extreme_depopulation_zone equals true
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $0.01
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # 0,01 × 0,25 = 0,0025: por debajo del medio céntimo, la deducción es $0.00.
  assertion result.rural_residence_deduction = $0.00
```

## Suelo en cero y cuota negativa (`negative_money`)

```catala
#[test]
declaration scope Test_W2CM10_Suelo_Cuota_Cero:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Suelo_Cuota_Cero:
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $0.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Suelo en $0: sin cuota íntegra autonómica no hay base sobre la que aplicar el 20 %.
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM10_Suelo_Cuota_Un_Centimo:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Suelo_Cuota_Un_Centimo:
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $0.01
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Un céntimo por encima del suelo con el 20 % da 0,002, que no llega al céntimo: la deducción se
  # queda en $0.00.
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM10_Cuota_Negativa:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Cuota_Negativa:
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals -$1,000.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Clase `negative_money`: una cuota íntegra autonómica negativa está fuera de dominio y el suelo en
  # `$0` (ADR 003 §4.1) deja la deducción en $0.00 en lugar de restar de la cuota.
  assertion result.rural_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM10_Conyuge_Negativo:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Conyuge_Negativo:
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals -$500.00
  # Clase `negative_money` en el segundo sumando: el importe del otro cónyuge baja hasta $0 y la
  # deducción es solo la propia, 441,40.
  assertion result.rural_residence_deduction = $441.40
```

## Tributación conjunta: la suma de los dos contribuyentes

```catala
#[test]
declaration scope Test_W2CM10_Conjunta_Zonas_Distintas:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Conjunta_Zonas_Distintas:
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $331.05
  # Los cónyuges residen en zonas rurales distintas: 441,40 de un cónyuge (20 %) más 331,05 del otro
  # (15 %) son 772,45.
  assertion result.rural_residence_deduction = $772.45
```
```catala
#[test]
declaration scope Test_W2CM10_Conjunta_Misma_Zona:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Conjunta_Misma_Zona:
  definition result.municipality_population equals 1500
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $0.00
  # Ambos cónyuges en la misma zona: la deducción se calcula una sola vez sobre la cuota de la
  # declaración y el llamador entrega $0 por el otro cónyuge, así que son 441,40.
  assertion result.rural_residence_deduction = $441.40
```
```catala
#[test]
declaration scope Test_W2CM10_Conjunta_Solo_El_Otro_Conyuge:
  output result scope CastileLaMancha_rural_residence_deduction.CastileLaManchaRuralResidenceDeduction
scope Test_W2CM10_Conjunta_Solo_El_Otro_Conyuge:
  definition result.municipality_population equals 6000
  definition result.intense_depopulation_zone equals true
  definition result.extreme_depopulation_zone equals false
  definition result.depopulation_risk_zone equals false
  definition result.regional_gross_tax equals $2,207.00
  definition result.joint_filing_other_spouse_deduction equals $331.05
  # Un cónyuge reside en un municipio de 6.000 habitantes (sin escalón: $0) y el otro en una zona que
  # sí da derecho: la deducción de la declaración es la del que tiene derecho, 331,05.
  assertion result.rural_residence_deduction = $331.05
```
