> Using BalearicIslands_rent_deductions
> Using Fiscal_types

# Tests de frontera — W2-IB-04. Deducción por arrendamiento de la vivienda habitual y por el alquiler derivado del traslado temporal de residencia por motivos laborales (arts. 3 bis y 4 quinquies)

Cada umbral en dinero de los dos artículos se prueba en `u-0.01`, `u` y `u+0.01`, y `$0` en `$0` y
`$0.01`: los dos topes del art. 3 bis (530 y 650 euros), el tope de 440 euros del art. 4 quinquies, los
seis límites de renta (33.000, 39.600, 42.900, 52.800, 63.360 y 68.640 euros) y las dos bases de la
deducción. El 15 % y el 20 % son el tipo aplicable y se prueban en su valor exacto, y las edades se
prueban en el valor del umbral y en los dos enteros que lo cruzan (35/36/37 y 64/65/66 años). Los
requisitos de las letras a) a f) y las circunstancias del apartado 3 —el año de contrato, los 70
quilómetros, los 183 días de alta en el RETA, la fianza y el traslado de tres años como máximo— llegan
depurados por el llamador en dos booleanos (`requirements_met` y `enhanced_tier_circumstances_met`), así
que se prueban en sus dos valores y no como umbrales del módulo.

Los importes esperados están calculados a mano desde el texto del art. 3 bis y del art. 4 quinquies, sin
ejecutar el módulo: `min(15 % × cantidades satisfechas; 530)` en el tramo general, `min(20 % ×
cantidades satisfechas; 650)` en el tramo del apartado 3 y `min(15 % × renta satisfecha; 440)` en el
art. 4 quinquies, cada uno con una sola conversión a `money` y el resultado acotado en `$0` (ADR 003
§3.d.1 y §4.1).

Las dos clases de entrada del ticket se cubren así: `negative_money`, con cantidades satisfechas
negativas que dejan la deducción en `$0` en los dos tramos del art. 3 bis y en el art. 4 quinquies
(ADR 003 §4.1 y §4.4); y `boundary_dates`, con nacimientos el 31 de diciembre —el aniversario cae en la
propia fecha de devengo— y el 29 de febrero de un año bisiesto, calculados con
`Fiscal_types.CompletedAge` a la fecha de devengo del 31 de diciembre de 2026 (ADR 001 y ADR 002), que
es la única implementación de esa frontera en el repo.

## Artículo 3 bis. Deducción por el arrendamiento de la vivienda habitual

```catala
#[test]
declaration scope Test_W2IB04_1_1_Base_Cero:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_1_Base_Cero:
  definition result.rent_paid equals $0
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Cantidades satisfechas en `$0`: el 15 % es 0 y la deducción no llega al céntimo.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_2_Base_Un_Centimo:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_2_Base_Un_Centimo:
  definition result.rent_paid equals $0.01
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El 15 % de 0,01 euros son 0,0015, que la conversión única a `money` redondea a 0,00 (ADR 003 §3.d.1).
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_3_Tipo_Quince_Por_Ciento:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_3_Tipo_Quince_Por_Ciento:
  definition result.rent_paid equals $2,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Art. 3 bis.1 con el tipo en su valor exacto: el 15 % de 2.000 euros son 300,00, por debajo del tope de 530.
  assertion result.primary_residence_rent_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_4_Tramo_Quince_Antes_Del_Tope:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_4_Tramo_Quince_Antes_Del_Tope:
  definition result.rent_paid equals $3,533.25
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El 15 % de 3.533,25 son 529,9875 euros, un céntimo por debajo del tope de 530 tras la conversión única a `money`.
  assertion result.primary_residence_rent_deduction = $529.99
```
```catala
#[test]
declaration scope Test_W2IB04_1_5_Tramo_Quince_En_El_Tope:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_5_Tramo_Quince_En_El_Tope:
  definition result.rent_paid equals $3,533.33
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El 15 % de 3.533,33 son 529,9995 euros: el tope de 530 euros del art. 3 bis.1 no muerde todavía.
  assertion result.primary_residence_rent_deduction = $530.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_6_Tramo_Quince_Sobre_El_Tope:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_6_Tramo_Quince_Sobre_El_Tope:
  definition result.rent_paid equals $3,533.40
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El 15 % de 3.533,40 son 530,01 euros y el tope de 530 euros los recorta: el punto `u + 0.01` del tope vale $530.01 y `Money.min` lo deja en el tope.
  assertion result.primary_residence_rent_deduction = $530.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_7_Tramo_Veinte_Tipo_Exacto:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_7_Tramo_Veinte_Tipo_Exacto:
  definition result.rent_paid equals $2,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Art. 3 bis.3: con las circunstancias del apartado 3 el tipo es el 20 %, así que 2.000 euros dan 400,00 y no 300,00.
  assertion result.primary_residence_rent_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_8_Tramo_Veinte_Antes_Del_Tope:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_8_Tramo_Veinte_Antes_Del_Tope:
  definition result.rent_paid equals $3,249.95
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El 20 % de 3.249,95 son 649,99 euros, un céntimo por debajo del tope de 650 del art. 3 bis.3.
  assertion result.primary_residence_rent_deduction = $649.99
```
```catala
#[test]
declaration scope Test_W2IB04_1_9_Tramo_Veinte_En_El_Tope:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_9_Tramo_Veinte_En_El_Tope:
  definition result.rent_paid equals $3,250
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El 20 % de 3.250 euros son 650,00: el tope del art. 3 bis.3 en su importe exacto.
  assertion result.primary_residence_rent_deduction = $650.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_10_Tramo_Veinte_Sobre_El_Tope:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_10_Tramo_Veinte_Sobre_El_Tope:
  definition result.rent_paid equals $3,250.05
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El 20 % de 3.250,05 son 650,01 euros y el tope de 650 los recorta: el punto `u + 0.01` del tope vale $650.01 y la deducción se queda en el tope.
  assertion result.primary_residence_rent_deduction = $650.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_11_Tramos_No_Acumulables:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_11_Tramos_No_Acumulables:
  definition result.rent_paid equals $2,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Quien cumple las circunstancias del apartado 3 —aquí también menor de 36 años— deduce el 20 % con el tope de 650, no el 15 % más el 20 %: los dos tramos son alternativos (D-IB-02).
  assertion result.primary_residence_rent_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_12_Limite_Individual_Antes:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_12_Limite_Individual_Antes:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Art. 3 bis.2 en individual: una base imponible total de 32.999,99 euros no supera el límite de 33.000.
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_13_Limite_Individual_Exacto:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_13_Limite_Individual_Exacto:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # «No supere» es `<=` (ADR 003 §1.1): el límite exacto de 33.000 euros sigue dando derecho.
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_14_Limite_Individual_Despues:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_14_Limite_Individual_Despues:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Un céntimo por encima de 33.000 euros y el art. 3 bis.2 cierra la deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_15_Limite_Individual_Suma_De_Bases_Antes:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_15_Limite_Individual_Suma_De_Bases_Antes:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $2,999.99
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # La base imponible total es la suma de la general y la del ahorro (arts. 48 y 49 LIRPF): 30.000 + 2.999,99 quedan por debajo de 33.000.
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_16_Limite_Individual_Suma_De_Bases_Despues:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_16_Limite_Individual_Suma_De_Bases_Despues:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $3,000.01
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Las mismas dos bases suman 33.000,01 euros y la deducción se pierde: el límite se mide sobre el total, no sobre cada base.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_17_Limite_Conjunta_Antes:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_17_Limite_Conjunta_Antes:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # Art. 3 bis.2 en tributación conjunta: 52.799,99 euros quedan por debajo del límite de 52.800.
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_18_Limite_Conjunta_Exacto:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_18_Limite_Conjunta_Exacto:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # El límite exacto de 52.800 euros en conjunta también da derecho.
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_19_Limite_Conjunta_Despues:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_19_Limite_Conjunta_Despues:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # Un céntimo por encima de 52.800 euros en conjunta y no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_20_Limite_Familia_Numerosa_Individual_Antes:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_20_Limite_Familia_Numerosa_Individual_Antes:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $39,599.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Art. 3 bis.3, párrafo segundo: el límite individual se incrementa un 20 %, hasta 39.600 euros; 39.599,99 quedan dentro.
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_21_Limite_Familia_Numerosa_Individual_Exacto:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_21_Limite_Familia_Numerosa_Individual_Exacto:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $39,600
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Los 39.600 euros del Manual en su importe exacto: sigue dentro del límite incrementado.
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_22_Limite_Familia_Numerosa_Individual_Despues:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_22_Limite_Familia_Numerosa_Individual_Despues:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $39,600.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Un céntimo por encima de 39.600 euros: fuera del límite incrementado en el 20 %.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_23_Limite_Familia_Numerosa_Conjunta_Antes:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_23_Limite_Familia_Numerosa_Conjunta_Antes:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $63,359.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # El incremento del 20 % alcanza también al límite de la conjunta: 52.800 × 1,2 = 63.360 euros.
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_24_Limite_Familia_Numerosa_Conjunta_Exacto:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_24_Limite_Familia_Numerosa_Conjunta_Exacto:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $63,360
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # Los 63.360 euros exactos de la conjunta en familias numerosas o monoparentales del art. 7.7.
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_25_Limite_Familia_Numerosa_Conjunta_Despues:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_25_Limite_Familia_Numerosa_Conjunta_Despues:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $63,360.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # Un céntimo por encima de 63.360 euros en conjunta y el límite incrementado queda atrás.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_26_Limite_Categoria_Especial_Individual_Antes:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_26_Limite_Categoria_Especial_Individual_Antes:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,899.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Art. 3 bis.3, párrafo segundo, para familias numerosas de categoría especial: el límite individual sube un 30 %, hasta 42.900 euros.
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_27_Limite_Categoria_Especial_Individual_Exacto:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_27_Limite_Categoria_Especial_Individual_Exacto:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,900
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Los 42.900 euros exactos de la categoría especial en individual.
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_28_Limite_Categoria_Especial_Individual_Despues:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_28_Limite_Categoria_Especial_Individual_Despues:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,900.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Un céntimo por encima de 42.900 euros: fuera del límite incrementado en el 30 %.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_29_Limite_Categoria_Especial_Conjunta_Antes:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_29_Limite_Categoria_Especial_Conjunta_Antes:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $68,639.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # El 30 % sobre el límite de la conjunta (52.800 × 1,3 = 68.640 euros) alcanza a 68.639,99 euros.
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_30_Limite_Categoria_Especial_Conjunta_Exacto:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_30_Limite_Categoria_Especial_Conjunta_Exacto:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $68,640
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # Los 68.640 euros exactos de la categoría especial en conjunta.
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_31_Limite_Categoria_Especial_Conjunta_Despues:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_31_Limite_Categoria_Especial_Conjunta_Despues:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $68,640.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # Un céntimo por encima de 68.640 euros y la deducción se cierra.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_32_Incrementos_No_Acumulables:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_32_Incrementos_No_Acumulables:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $70,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # El 30 % de la categoría especial sustituye al 20 % y no se le suma: 52.800 × 1,3 = 68.640, de modo que 70.000 euros quedan fuera (con un 50 % acumulado, 79.200, entrarían).
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_33_Incremento_Solo_Con_La_Categoria_Declarada:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_33_Incremento_Solo_Con_La_Categoria_Declarada:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $65,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # Con la categoría general y no la especial el límite de la conjunta son 63.360 euros, así que 65.000 quedan fuera aunque la categoría especial los admitiría.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_34_Edad_Menos_De_Treinta_Y_Seis:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_34_Edad_Menos_De_Treinta_Y_Seis:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 35
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # «Los contribuyentes menores de treinta y seis años» con 35 años cumplidos: dentro del tramo del 15 %.
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_35_Edad_Treinta_Y_Seis_Exactos:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_35_Edad_Treinta_Y_Seis_Exactos:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 36
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # 36 años exactos ya no son «menores de treinta y seis»: sin actividad laboral ni circunstancias del apartado 3 no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_36_Edad_Treinta_Y_Siete:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_36_Edad_Treinta_Y_Siete:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 37
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # 37 años tampoco: la frontera es `< 36` (ADR 003 §1.1).
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_37_Edad_Sesenta_Y_Cinco_Sin_Actividad:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_37_Edad_Sesenta_Y_Cinco_Sin_Actividad:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 65
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # «Los mayores de sesenta y cinco años» son los de 65 cumplidos a la fecha de devengo (ADR 002) y aquí no ejerce actividad laboral ni profesional.
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_38_Edad_Sesenta_Y_Cinco_Con_Actividad:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_38_Edad_Sesenta_Y_Cinco_Con_Actividad:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 65
  definition result.taxpayer_carries_out_labour_or_professional_activity equals true
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # A los 65 años el chapeau exige «que no ejerzan ninguna actividad laboral o profesional»: trabajando no hay derecho.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_39_Edad_Sesenta_Y_Cuatro_Con_Actividad:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_39_Edad_Sesenta_Y_Cuatro_Con_Actividad:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 64
  definition result.taxpayer_carries_out_labour_or_professional_activity equals true
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Con 64 años y actividad laboral no se cumple ninguna de las dos ramas del chapeau.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_40_Edad_Sesenta_Y_Cuatro_Sin_Actividad:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_40_Edad_Sesenta_Y_Cuatro_Sin_Actividad:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 64
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Con 64 años la falta de actividad no basta: el chapeau pide sesenta y cinco o más.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_41_Edad_Sesenta_Y_Seis_Sin_Actividad:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_41_Edad_Sesenta_Y_Seis_Sin_Actividad:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 66
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # 66 años sin actividad laboral: sigue dentro del chapeau del apartado 1.
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_42_Edad_Veintinueve_Tramo_Veinte:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_42_Edad_Veintinueve_Tramo_Veinte:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 29
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # La circunstancia «menor de treinta años» del art. 3 bis.3 llega depurada en `enhanced_tier_circumstances_met`: con 29 años y esa marca, el tramo es el del 20 %.
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_43_Edad_Treinta_Sin_Marca:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_43_Edad_Treinta_Sin_Marca:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # A los 30 años el módulo no reconstruye la circunstancia de edad del apartado 3: sin la marca del llamador sigue en el tramo del 15 %, que admite hasta 35 años.
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_44_Edad_Cuarenta_Sin_Requisito_De_Edad:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_44_Edad_Cuarenta_Sin_Requisito_De_Edad:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 40
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El tramo del 20 % no repite el requisito de edad del chapeau: con 40 años y una circunstancia del apartado 3 —discapacidad, familia numerosa, autónomo 183 días— la deducción del art. 3 bis.3 se aplica.
  assertion result.primary_residence_rent_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_45_Edad_Cuarenta_Sin_Circunstancias:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_45_Edad_Cuarenta_Sin_Circunstancias:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 40
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Con 40 años y ninguna circunstancia del apartado 3 no hay derecho a la deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_46_Requisitos_No_Cumplidos:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_46_Requisitos_No_Cumplidos:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals false
  # Sin los requisitos de las letras a) a c) —contrato de un año o más, ausencia de otra vivienda a menos de 70 quilómetros y ausencia de deducción por inversión en vivienda habitual— no hay deducción.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_47_Requisitos_No_Cumplidos_Tramo_Veinte:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_47_Requisitos_No_Cumplidos_Tramo_Veinte:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals false
  # El art. 3 bis.3 exige «que se cumplan los requisitos establecidos en el apartado 1»: sin ellos tampoco se aplica el tramo del 20 %.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_48_Renta_Negativa_Tramo_Quince:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_48_Renta_Negativa_Tramo_Quince:
  definition result.rent_paid equals -$1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Una cantidad satisfecha negativa es un dato fuera de dominio: el suelo en `$0` del ADR 003 §4.1 evita una deducción negativa.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_49_Renta_Negativa_Tramo_Veinte:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_49_Renta_Negativa_Tramo_Veinte:
  definition result.rent_paid equals -$1,000
  definition result.taxpayer_age equals 30
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El suelo en `$0` también protege el tramo del 20 %, cuyo producto con un importe negativo sería negativo.
  assertion result.primary_residence_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_50_Fecha_Devengo_Fin_De_Anio:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_50_Fecha_Devengo_Fin_De_Anio:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals (output of Fiscal_types.CompletedAge with {
      -- birth_date: |1998-12-31|
      -- reference_date: |2026-12-31|
    }).completed_age
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Frontera de fecha: quien nace el 31 de diciembre cumple años el mismo día de devengo (art. 61.3.ª LIRPF y ADR 001), así que el 31 de diciembre de 2026 tiene 28 años cumplidos y entra en el tramo del 15 %.
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_51_Fecha_Nacimiento_Veintinueve_De_Febrero:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_51_Fecha_Nacimiento_Veintinueve_De_Febrero:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals (output of Fiscal_types.CompletedAge with {
      -- birth_date: |2000-02-29|
      -- reference_date: |2026-12-31|
    }).completed_age
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Nacido el 29 de febrero: en 2026 el aniversario se recorta al 28 de febrero y la edad cumplida al 31 de diciembre es 26, dentro del tramo del 15 % (Fiscal_types.CompletedAge y ADR 001).
  assertion result.primary_residence_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_1_52_Fecha_Aniversario_En_El_Devengo_Umbral_Treinta_Y_Seis:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsPrimaryResidenceRentDeduction
scope Test_W2IB04_1_52_Fecha_Aniversario_En_El_Devengo_Umbral_Treinta_Y_Seis:
  definition result.rent_paid equals $1,000
  definition result.taxpayer_age equals (output of Fiscal_types.CompletedAge with {
      -- birth_date: |1990-12-31|
      -- reference_date: |2026-12-31|
    }).completed_age
  definition result.taxpayer_carries_out_labour_or_professional_activity equals false
  definition result.enhanced_tier_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El aniversario cae en la propia fecha de devengo: cumple 36 años ese día y el chapeau del art. 3 bis.1 pide «menores de treinta y seis», así que la frontera se cruza exactamente el 31 de diciembre de 2026.
  assertion result.primary_residence_rent_deduction = $0.00
```

## Artículo 4 quinquies. Deducción por el arrendamiento derivado del traslado temporal de residencia por motivos laborales

```catala
#[test]
declaration scope Test_W2IB04_2_1_Base_Cero:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_1_Base_Cero:
  definition result.rent_paid equals $0
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Renta de alquiler en `$0`: el 15 % es 0 y la deducción no llega al céntimo.
  assertion result.job_relocation_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_2_Base_Un_Centimo:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_2_Base_Un_Centimo:
  definition result.rent_paid equals $0.01
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El 15 % de 0,01 euros son 0,0015, que la conversión única a `money` redondea a 0,00.
  assertion result.job_relocation_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_3_Tipo_Quince_Por_Ciento:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_3_Tipo_Quince_Por_Ciento:
  definition result.rent_paid equals $1,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Art. 4 quinquies.1 con el tipo en su valor exacto: el 15 % de 1.000 euros son 150,00, por debajo del tope de 440.
  assertion result.job_relocation_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_4_Tope_Antes:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_4_Tope_Antes:
  definition result.rent_paid equals $2,933.25
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El 15 % de 2.933,25 son 439,9875 euros, un céntimo por debajo del tope de 440 tras la conversión única a `money`.
  assertion result.job_relocation_rent_deduction = $439.99
```
```catala
#[test]
declaration scope Test_W2IB04_2_5_Tope_En_El_Tope:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_5_Tope_En_El_Tope:
  definition result.rent_paid equals $2,933.33
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El 15 % de 2.933,33 son 439,9995 euros: el tope de 440 euros del art. 4 quinquies.1 no muerde todavía.
  assertion result.job_relocation_rent_deduction = $440.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_6_Tope_Sobre_El_Tope:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_6_Tope_Sobre_El_Tope:
  definition result.rent_paid equals $2,933.40
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # El 15 % de 2.933,40 son 440,01 euros y el tope de 440 los recorta: el punto `u + 0.01` del tope vale $440.01 y la deducción se queda en el tope.
  assertion result.job_relocation_rent_deduction = $440.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_7_Limite_Individual_Antes:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_7_Limite_Individual_Antes:
  definition result.rent_paid equals $1,000
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Art. 4 quinquies.1.c) en individual: 32.999,99 euros no superan el límite de 33.000.
  assertion result.job_relocation_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_8_Limite_Individual_Exacto:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_8_Limite_Individual_Exacto:
  definition result.rent_paid equals $1,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # «No supere» es `<=` (ADR 003 §1.1): el límite exacto de 33.000 euros sigue dando derecho.
  assertion result.job_relocation_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_9_Limite_Individual_Despues:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_9_Limite_Individual_Despues:
  definition result.rent_paid equals $1,000
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Un céntimo por encima de 33.000 euros y la letra c) cierra la deducción.
  assertion result.job_relocation_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_10_Limite_Conjunta_Antes:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_10_Limite_Conjunta_Antes:
  definition result.rent_paid equals $1,000
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # En tributación conjunta el límite es de 52.800 euros: 52.799,99 quedan dentro.
  assertion result.job_relocation_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_11_Limite_Conjunta_Exacto:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_11_Limite_Conjunta_Exacto:
  definition result.rent_paid equals $1,000
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # El límite exacto de 52.800 euros en conjunta también da derecho.
  assertion result.job_relocation_rent_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_12_Limite_Conjunta_Despues:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_12_Limite_Conjunta_Despues:
  definition result.rent_paid equals $1,000
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.requirements_met equals true
  # Un céntimo por encima de 52.800 euros en conjunta y no hay deducción.
  assertion result.job_relocation_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_13_Limite_Suma_De_Bases:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_13_Limite_Suma_De_Bases:
  definition result.rent_paid equals $1,000
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $3,000.01
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # La base imponible total es la suma de la general y la del ahorro: 30.000 + 3.000,01 superan los 33.000 euros de la letra c).
  assertion result.job_relocation_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_14_Requisitos_No_Cumplidos:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_14_Requisitos_No_Cumplidos:
  definition result.rent_paid equals $1,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals false
  # Sin los requisitos de las letras a) a f) —vivienda ocupada, fianza en el Institut Balear de l'Habitatge, arrendador identificado, justificación documental y traslado de tres años como máximo— no hay deducción.
  assertion result.job_relocation_rent_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB04_2_15_Renta_Negativa:
  output result scope BalearicIslands_rent_deductions.BalearicIslandsJobRelocationRentDeduction
scope Test_W2IB04_2_15_Renta_Negativa:
  definition result.rent_paid equals -$1,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.requirements_met equals true
  # Una renta satisfecha negativa deja la deducción en `$0` por el suelo del ADR 003 §4.1.
  assertion result.job_relocation_rent_deduction = $0.00
```
