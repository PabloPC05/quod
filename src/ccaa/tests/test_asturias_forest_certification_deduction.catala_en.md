> Using Asturias_forest_certification_deduction

# Tests de frontera — W2-AS-17. Deducción por certificación de la gestión forestal sostenible

El art. 14 del Decreto Legislativo 2/2014 no tiene umbrales en dinero que comparen una base: la
deducción es una cadena de tres operaciones —restar las subvenciones de la inversión, aplicar el 30
por ciento y acotar en 1.000 euros— seguida de un reparto por partes iguales entre los
contribuyentes con derecho. Los dos umbrales del backlog se prueban por tanto sobre el resultado: el
30 % del apartado 1 y el máximo de 1.000,00 euros del apartado 3, este último en la base de
inversión a la que corresponde —1.000,00 ÷ 30 %, es decir 3.333,33…— porque el tope se mide en el
importe y no en la base.

La clase de entrada `negative_money` se prueba con una inversión negativa y con subvenciones que
superan la inversión; la clase `zero_divisor`, con un número de contribuyentes de 0 y otro negativo,
que el módulo acota con `Integer.max of (…, 1)` (ADR 003 §4.4). El importe `$0` se prueba en `$0` y
en `$0.01`.

Todos los importes esperados están calculados a mano desde el BOE y el ADR 007 §6, sin ejecutar el
módulo: la cadena se arrastra en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1), y
el tope se aplica antes del prorrateo.

## Artículo 14. La cadena del 30 por ciento y el tope de 1.000 euros

```catala
#[test]
declaration scope Test_W2AS17_Inversion_Cero:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Inversion_Cero:
  # $0.00 de inversión: el 30 % de cero es cero y no hay nada que repartir.
  definition result.investment_amount equals $0.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.00

#[test]
declaration scope Test_W2AS17_Inversion_Un_Centimo:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Inversion_Un_Centimo:
  # $0.01 × 30 % = 0,003 → $0.00 en la única conversión al céntimo.
  definition result.investment_amount equals $0.01
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.00

#[test]
declaration scope Test_W2AS17_Treinta_Por_Ciento:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Treinta_Por_Ciento:
  # Art. 14.1: el 30 por ciento de una inversión de 1.000,00 euros sin subvenciones son 300,00.
  definition result.investment_amount equals $1,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $300.00

#[test]
declaration scope Test_W2AS17_Inversion_2000_Dos_Contribuyentes:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Inversion_2000_Dos_Contribuyentes:
  # Caso de control del ADR 007 §6: 30 % × 2.000,00 = 600,00, que no llega al tope, repartido entre
  # dos contribuyentes → 300,00 cada uno.
  definition result.investment_amount equals $2,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.forest_certification_deduction = $300.00

#[test]
declaration scope Test_W2AS17_Tope_Antes_Del_Prorrateo:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Tope_Antes_Del_Prorrateo:
  # Caso de control del ADR 007 §6: 30 % × 5.000,00 = 1.500,00, acotado en 1.000,00 y repartido
  # entre tres → 1.000,00 ÷ 3 = 333,3333… → 333,33. La lectura «cada uno sobre su parte de
  # inversión» daría 500,00 (30 % × 1.666,66 = 499,998), de modo que el caso discrimina.
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.forest_certification_deduction = $333.33

#[test]
declaration scope Test_W2AS17_Tope_Un_Contribuyente:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Tope_Un_Contribuyente:
  # Art. 14.3: «el importe máximo será de 1.000 euros por contribuyente». Sin reparto, el 30 % de
  # 5.000,00 (1.500,00) se acota en 1.000,00 exactos.
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $1,000.00

#[test]
declaration scope Test_W2AS17_Base_Del_Tope_Menos_Un_Centimo:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Base_Del_Tope_Menos_Un_Centimo:
  # u - 0.01 de la base del tope: 1.000,00 ÷ 30 % = 3.333,33…, así que 3.333,30 están por debajo y la
  # deducción no se acota: 30 % × 3.333,30 = 999,99.
  definition result.investment_amount equals $3,333.30
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $999.99

#[test]
declaration scope Test_W2AS17_Base_Del_Tope:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Base_Del_Tope:
  # u de la base del tope: 3.333,33 euros de inversión dan 30 % × 3.333,33 = 999,999, que la única
  # conversión al céntimo redondea a 1.000,00. El tope del art. 14.3 no llega a recortar un céntimo.
  definition result.investment_amount equals $3,333.33
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $1,000.00

#[test]
declaration scope Test_W2AS17_Base_Del_Tope_Mas_Un_Centimo:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Base_Del_Tope_Mas_Un_Centimo:
  # u + 0.01: 30 % × 3.333,34 = 1.000,002 y el tope del art. 14.3 lo recorta en 1.000,00.
  definition result.investment_amount equals $3,333.34
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $1,000.00

#[test]
declaration scope Test_W2AS17_Tope_Mas_Un_Centimo:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Tope_Mas_Un_Centimo:
  # u + 0.01 del tope: sin el límite del art. 14.3, 30 % × 3.333,37 = 1.000,011 redondearía a
  # 1.000,01; el tope lo deja en 1.000,00.
  definition result.investment_amount equals $3,333.37
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction < $1,000.01
  assertion result.forest_certification_deduction = $1,000.00

#[test]
declaration scope Test_W2AS17_Mitad_De_Centimo_Al_Alza:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Mitad_De_Centimo_Al_Alza:
  # 30 % × 3.333,30 = 999,99; entre dos contribuyentes son 499,995 exactos, y la mitad de un céntimo
  # se redondea alejándose de cero en la única conversión a `money` (ADR 003 §3.d.1): 500,00.
  definition result.investment_amount equals $3,333.30
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.forest_certification_deduction = $500.00
```

## Artículo 14.2. La exclusión de las subvenciones

```catala
#[test]
declaration scope Test_W2AS17_Subvenciones_Excluidas:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Subvenciones_Excluidas:
  # Art. 14.2: la base excluye las subvenciones recibidas para la certificación. 5.000,00 de
  # inversión menos 2.000,00 de subvención dejan una base de 3.000,00 → 30 % = 900,00.
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidies_for_certification equals $2,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $900.00

#[test]
declaration scope Test_W2AS17_Subvencion_Igual_A_Inversion:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Subvencion_Igual_A_Inversion:
  # Con la subvención igual a la inversión la base del art. 14.2 es cero: no hay deducción.
  definition result.investment_amount equals $1,000.00
  definition result.public_subsidies_for_certification equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.00

#[test]
declaration scope Test_W2AS17_Subvencion_Mayor_Que_La_Inversion:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Subvencion_Mayor_Que_La_Inversion:
  # Una subvención superior a la inversión es un dato fuera de dominio y no puede convertir la
  # deducción en negativa (ADR 003 §4.1): la base se acota en cero → $0.00.
  definition result.investment_amount equals $1,000.00
  definition result.public_subsidies_for_certification equals $1,500.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.00

#[test]
declaration scope Test_W2AS17_Inversion_Negativa:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Inversion_Negativa:
  # Clase `negative_money`: una inversión negativa tampoco deduce (−1.000,00 se acota en 0, ADR 003
  # §4.1).
  definition result.investment_amount equals -$1,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.00
```

## Artículo 14.4. El prorrateo por partes iguales

```catala
#[test]
declaration scope Test_W2AS17_Reparto_Entero:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Reparto_Entero:
  # 30 % × 2.000,00 = 600,00 entre cuatro contribuyentes con derecho → 150,00 cada uno.
  definition result.investment_amount equals $2,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.forest_certification_deduction = $150.00

#[test]
declaration scope Test_W2AS17_Contribuyentes_Cero:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Contribuyentes_Cero:
  # Clase `zero_divisor`: cero contribuyentes es un valor fuera de contrato (el art. 14.4 cuenta
  # contribuyentes con derecho) y el módulo lo acota con `Integer.max of (…, 1)`: el reparto es 1 y
  # la deducción es la del contribuyente único → 1.000,00.
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.forest_certification_deduction = $1,000.00

#[test]
declaration scope Test_W2AS17_Contribuyentes_Negativos:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Contribuyentes_Negativos:
  # Un número negativo de contribuyentes tampoco divide: `Integer.max of (…, 1)` lo lleva a 1 y la
  # deducción es la del contribuyente único → 1.000,00.
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.forest_certification_deduction = $1,000.00

#[test]
declaration scope Test_W2AS17_Prorrateo_Bajo_El_Tope:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction

scope Test_W2AS17_Prorrateo_Bajo_El_Tope:
  # Con la base del art. 14.2 muy por debajo del tope, el reparto es lo único que reduce el importe:
  # 30 % × 300,00 = 90,00 entre tres → 30,00 cada uno.
  definition result.investment_amount equals $300.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.forest_certification_deduction = $30.00
```
