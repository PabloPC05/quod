> Using Extremadura_employment_and_widowhood_deductions
> Using Fiscal_types

# Tests de frontera — W2-EX-02. Deducciones por trabajo dependiente y para contribuyentes viudos (arts. 2, 7 y 12 bis de la Ley 6/2018)

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

Los cinco umbrales del ticket se prueban en sus tres puntos: 12.000,00 y 300,00 euros del art. 2,
30.000,00 y 55.000,00 euros del art. 7.1 y 2.999, 3.000 y 3.001 habitantes del art. 12 bis. Las
comparaciones son `<=` en los cuatro importes —«no supere», «no exceda», «no sea superior»— y `<`
en la población —«población inferior a 3.000 habitantes»— (ADR 003 §1.1), de modo que el valor
exacto del umbral da derecho en los cuatro importes y no lo da en la población. El `$0` se prueba
en `$0` y en `$0.01` en los dos hechos del art. 2 y en las bases del art. 7.

## 1. Artículo 2 — frontera de los 12.000 euros de renta del trabajo

```catala
#[test]
declaration scope Test_W2EX02_Coder_Trabajo_11999_99:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction

scope Test_W2EX02_Coder_Trabajo_11999_99:
  # Art. 2: «importe íntegro no supere la cantidad de 12.000 euros anuales». El céntimo inferior
  # del umbral sigue dentro del derecho.
  # -- gross_employment_income: $11,999.99 (un céntimo por debajo de los 12.000 del art. 2)
  # -- other_net_income_and_imputed_income: $0.00 (sin otras rentas, art. 2)
  definition result.gross_employment_income equals $11,999.99
  definition result.other_net_income_and_imputed_income equals $0.00
  assertion result.employment_income_deduction = $75.00
  assertion result.employment_income_deduction > $74.99
  assertion result.employment_income_deduction < $75.01
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Trabajo_12000_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction

scope Test_W2EX02_Coder_Trabajo_12000_00:
  # Art. 2: «no supere» es `<=` (ADR 003 §1.1): 12.000,00 euros exactos dan derecho a los 75.
  # -- gross_employment_income: $12,000.00 (el umbral exacto del art. 2)
  # -- other_net_income_and_imputed_income: $0.00 (sin otras rentas, art. 2)
  definition result.gross_employment_income equals $12,000.00
  definition result.other_net_income_and_imputed_income equals $0.00
  assertion result.employment_income_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Trabajo_12000_01:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction

scope Test_W2EX02_Coder_Trabajo_12000_01:
  # Art. 2: un céntimo por encima de los 12.000 euros ya «supera» el límite y no hay deducción.
  # -- gross_employment_income: $12,000.01 (un céntimo por encima del art. 2)
  # -- other_net_income_and_imputed_income: $0.00 (sin otras rentas, art. 2)
  definition result.gross_employment_income equals $12,000.01
  definition result.other_net_income_and_imputed_income equals $0.00
  assertion result.employment_income_deduction = $0
```

## 2. Artículo 2 — frontera de los 300 euros del resto de rentas

```catala
#[test]
declaration scope Test_W2EX02_Coder_Otras_Rentas_299_99:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction

scope Test_W2EX02_Coder_Otras_Rentas_299_99:
  # Art. 2: «la suma del resto de los rendimientos netos, ganancias y pérdidas patrimoniales e
  # imputaciones de renta no exceda de 300 euros». Un céntimo por debajo cabe.
  # -- gross_employment_income: $10,000.00 (dentro del límite de 12.000)
  # -- other_net_income_and_imputed_income: $299.99 (un céntimo por debajo de los 300)
  definition result.gross_employment_income equals $10,000.00
  definition result.other_net_income_and_imputed_income equals $299.99
  assertion result.employment_income_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Otras_Rentas_300_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction

scope Test_W2EX02_Coder_Otras_Rentas_300_00:
  # Art. 2: «no exceda» es `<=` (ADR 003 §1.1): 300,00 euros exactos no exceden el límite.
  # -- gross_employment_income: $10,000.00 (dentro del límite de 12.000)
  # -- other_net_income_and_imputed_income: $300.00 (el umbral exacto del art. 2)
  definition result.gross_employment_income equals $10,000.00
  definition result.other_net_income_and_imputed_income equals $300.00
  assertion result.employment_income_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Otras_Rentas_300_01:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction

scope Test_W2EX02_Coder_Otras_Rentas_300_01:
  # Art. 2: un céntimo por encima de los 300 euros excede el límite y no hay deducción.
  # -- gross_employment_income: $10,000.00 (dentro del límite de 12.000)
  # -- other_net_income_and_imputed_income: $300.01 (un céntimo por encima del art. 2)
  definition result.gross_employment_income equals $10,000.00
  definition result.other_net_income_and_imputed_income equals $300.01
  assertion result.employment_income_deduction = $0
```

## 3. Artículo 2 — cero y céntimo, renta negativa y cuantía fija

```catala
#[test]
declaration scope Test_W2EX02_Coder_Rentas_Cero:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction

scope Test_W2EX02_Coder_Rentas_Cero:
  # El `$0` de los dos hechos del art. 2: sin rentas del trabajo ni otras rentas se cumplen los
  # dos límites y la deducción es la cuantía fija de 75 euros.
  # -- gross_employment_income: $0.00 (límite inferior de la renta del trabajo)
  # -- other_net_income_and_imputed_income: $0.00 (límite inferior del resto de rentas)
  definition result.gross_employment_income equals $0
  definition result.other_net_income_and_imputed_income equals $0
  assertion result.employment_income_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Rentas_Cero_Y_Centimo:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction

scope Test_W2EX02_Coder_Rentas_Cero_Y_Centimo:
  # El `$0.01` de los dos hechos del art. 2: un céntimo de renta del trabajo y otro de resto de
  # rentas siguen dentro de los dos límites.
  # -- gross_employment_income: $0.01 (un céntimo de renta del trabajo)
  # -- other_net_income_and_imputed_income: $0.01 (un céntimo del resto de rentas)
  definition result.gross_employment_income equals $0.01
  definition result.other_net_income_and_imputed_income equals $0.01
  assertion result.employment_income_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Otras_Rentas_Negativas:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction

scope Test_W2EX02_Coder_Otras_Rentas_Negativas:
  # Clase `negative_money`: «ganancias y pérdidas patrimoniales» admite un saldo negativo, que no
  # «excede» los 300 euros; el derecho se mantiene. La salida nunca es negativa (ADR 003 §4.1).
  # -- gross_employment_income: $10,000.00 (dentro del límite de 12.000)
  # -- other_net_income_and_imputed_income: -$100.00 (pérdidas patrimoniales netas)
  definition result.gross_employment_income equals $10,000.00
  definition result.other_net_income_and_imputed_income equals -$100.00
  assertion result.employment_income_deduction = $75.00
  assertion result.employment_income_deduction > -$0.01
```

## 4. Artículo 7.1 — frontera de los 30.000 euros en tributación individual

```catala
#[test]
declaration scope Test_W2EX02_Coder_Individual_29999_99:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Individual_29999_99:
  # Art. 7.1: «la suma de las bases imponibles general y del ahorro no sea superior a 30.000 euros
  # en caso de tributación individual». El céntimo inferior da derecho a los 100 euros.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- general_tax_base: $20,000.00 (base imponible general)
  # -- savings_tax_base: $9,999.99 (base imponible del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
  assertion result.widowhood_deduction > $99.99
  assertion result.widowhood_deduction < $100.01
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Individual_30000_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Individual_30000_00:
  # Art. 7.1: «no sea superior» es `<=` (ADR 003 §1.1): 30.000,00 euros exactos en individual dan
  # derecho a los 100 euros.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- general_tax_base: $20,000.00 (base imponible general)
  # -- savings_tax_base: $10,000.00 (base imponible del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Individual_30000_01:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Individual_30000_01:
  # Art. 7.1: un céntimo por encima de los 30.000 euros en individual supera el límite y no hay
  # deducción.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- general_tax_base: $20,000.00 (base imponible general)
  # -- savings_tax_base: $10,000.01 (base imponible del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0
```

## 5. Artículo 7.1 — frontera de los 55.000 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2EX02_Coder_Conjunta_54999_99:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Conjunta_54999_99:
  # Art. 7.1: «a 55.000 euros en caso de tributación conjunta». El céntimo inferior da derecho.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- general_tax_base: $40,000.00 (base imponible general)
  # -- savings_tax_base: $14,999.99 (base imponible del ahorro)
  # -- filing_mode: Joint (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $14,999.99
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Conjunta_55000_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Conjunta_55000_00:
  # Art. 7.1: el límite exacto de 55.000,00 euros en conjunta da derecho a los 100 euros.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- general_tax_base: $40,000.00 (base imponible general)
  # -- savings_tax_base: $15,000.00 (base imponible del ahorro)
  # -- filing_mode: Joint (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Conjunta_55000_01:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Conjunta_55000_01:
  # Art. 7.1: un céntimo por encima de los 55.000 euros en conjunta supera el límite y no hay
  # deducción.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- general_tax_base: $40,000.00 (base imponible general)
  # -- savings_tax_base: $15,000.01 (base imponible del ahorro)
  # -- filing_mode: Joint (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0
```

## 6. Artículo 12 bis — frontera de los 3.000 habitantes y exclusión del límite

```catala
#[test]
declaration scope Test_W2EX02_Coder_Municipio_2999_Familia_Numerosa:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Municipio_2999_Familia_Numerosa:
  # Art. 12 bis y 7.1: con residencia en un municipio de menos de 3.000 habitantes y título de
  # familia numerosa, no existe límite en las bases imponibles: una suma de 60.000 euros sigue
  # dando derecho a los 100 euros del art. 7.1.
  # -- municipality_population: 2999 (un habitante por debajo de los 3.000 del art. 12 bis)
  # -- large_family_title: true (letra a del art. 12 bis)
  # -- general_tax_base: $40,000.00 (por encima del límite de 30.000 del art. 7.1)
  # -- savings_tax_base: $20,000.00 (base imponible del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Municipio_2999_Ascendiente_Dos_Hijos:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Municipio_2999_Ascendiente_Dos_Hijos:
  # Art. 12 bis, letra b: la otra vía de la exclusión —ascendiente separado, o sin vínculo
  # matrimonial, con dos hijos— también deja sin límite las bases imponibles.
  # -- municipality_population: 2999 (un habitante por debajo de los 3.000)
  # -- single_parent_with_two_children: true (letra b del art. 12 bis)
  # -- general_tax_base: $40,000.00 (por encima del límite de 30.000 del art. 7.1)
  # -- savings_tax_base: $20,000.00 (base imponible del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Municipio_2999_Sin_Supuesto:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Municipio_2999_Sin_Supuesto:
  # Art. 12 bis: la población pequeña, por sí sola, no excluye el límite; hace falta ser familia
  # numerosa o ascendiente con dos hijos. Sin ninguno de los dos, las bases de 60.000 euros
  # superan los 30.000 del art. 7.1 y no hay deducción.
  # -- municipality_population: 2999 (un habitante por debajo de los 3.000)
  # -- large_family_title: false (no es familia numerosa)
  # -- single_parent_with_two_children: false (no es ascendiente con dos hijos)
  # -- general_tax_base: $40,000.00 (por encima del límite de 30.000 del art. 7.1)
  # -- savings_tax_base: $20,000.00 (base imponible del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Municipio_3000_Familia_Numerosa:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Municipio_3000_Familia_Numerosa:
  # Art. 12 bis: «población inferior a 3.000 habitantes» es `<` (ADR 003 §1.1). Con 3.000
  # habitantes exactos la exclusión no se aplica, vuelve el límite del art. 7.1 y las bases de
  # 60.000 euros lo superan.
  # -- municipality_population: 3000 (el umbral exacto del art. 12 bis)
  # -- large_family_title: true (letra a del art. 12 bis)
  # -- general_tax_base: $40,000.00 (por encima del límite de 30.000 del art. 7.1)
  # -- savings_tax_base: $20,000.00 (base imponible del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Municipio_3001_Familia_Numerosa:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Municipio_3001_Familia_Numerosa:
  # Art. 12 bis: un habitante por encima del umbral tampoco excluye el límite; las bases de
  # 60.000 euros superan los 30.000 del art. 7.1 y no hay deducción.
  # -- municipality_population: 3001 (un habitante por encima de los 3.000)
  # -- large_family_title: true (letra a del art. 12 bis)
  # -- general_tax_base: $40,000.00 (por encima del límite de 30.000 del art. 7.1)
  # -- savings_tax_base: $20,000.00 (base imponible del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3001
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0
```

## 7. Artículo 7.2 — 200 euros con descendientes computables sin renta

```catala
#[test]
declaration scope Test_W2EX02_Coder_Viudo_Con_Descendientes_200:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Viudo_Con_Descendientes_200:
  # Art. 7.2: el importe «se eleva a 200 euros» si el viudo tiene a su cargo descendientes que
  # computan a efectos del mínimo por descendientes y no perciben renta. Dentro del límite del
  # art. 7.1, la deducción es de 200 euros.
  # -- dependent_descendants_computing_for_allowance: true (art. 7.2)
  # -- general_tax_base: $10,000.00 (dentro del límite de 30.000)
  # -- savings_tax_base: $0.00 (sin base del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals true
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $200.00
  assertion result.widowhood_deduction > $199.99
  assertion result.widowhood_deduction < $200.01
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Viudo_Sin_Descendientes_100:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Viudo_Sin_Descendientes_100:
  # Art. 7.1: sin descendientes computables la deducción es la cuantía general de 100 euros.
  # -- dependent_descendants_computing_for_allowance: false (art. 7.2 no aplicable)
  # -- general_tax_base: $10,000.00 (dentro del límite de 30.000)
  # -- savings_tax_base: $0.00 (sin base del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

## 8. Artículo 7 — sujeto, exclusión por condena, bases negativas y cero

```catala
#[test]
declaration scope Test_W2EX02_Coder_No_Viudo:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_No_Viudo:
  # Art. 7.1: la deducción es para «los contribuyentes viudos»; sin ese hecho no hay derecho,
  # aunque se cumplan los límites de bases.
  # -- widowed_taxpayer: false (no concurre el hecho del art. 7.1)
  # -- general_tax_base: $10,000.00 (dentro del límite de 30.000)
  # -- savings_tax_base: $0.00 (sin base del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals false
  definition result.dependent_descendants_computing_for_allowance equals true
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Condenado_Violencia_De_Genero:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Condenado_Violencia_De_Genero:
  # Art. 7.3: «No tendrán derecho a la aplicación de esta deducción los contribuyentes que
  # hubieren sido condenados, en virtud de sentencia firme, por delitos de violencia de género
  # contra el cónyuge fallecido». La exclusión prevalece sobre el derecho del art. 7.1.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- convicted_of_gender_violence_against_deceased_spouse: true (art. 7.3)
  # -- general_tax_base: $10,000.00 (dentro del límite de 30.000)
  # -- savings_tax_base: $0.00 (sin base del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals true
  definition result.convicted_of_gender_violence_against_deceased_spouse equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Bases_Negativas:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Bases_Negativas:
  # Clase `negative_money`: una base imponible general negativa, fuera de dominio de los arts. 48.a
  # y 50.3 LIRPF, se suma con su signo (ADR 003 §4.1); el límite se cumple y la deducción no se
  # convierte en negativa.
  # -- general_tax_base: -$100.00 (base general negativa, fuera de dominio)
  # -- savings_tax_base: $0.00 (sin base del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals -$100.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
  assertion result.widowhood_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Bases_Cero:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Bases_Cero:
  # El `$0` de las dos bases del art. 7.1: sin bases imponibles el límite se cumple y el viudo
  # percibe la deducción.
  # -- general_tax_base: $0.00 (límite inferior de la base general)
  # -- savings_tax_base: $0.00 (límite inferior de la base del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Bases_Cero_Y_Centimo:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Bases_Cero_Y_Centimo:
  # El `$0.01` de las dos bases del art. 7.1: un céntimo de base general y otro de base del ahorro
  # siguen muy por debajo de los 30.000 euros.
  # -- general_tax_base: $0.01 (un céntimo de base general)
  # -- savings_tax_base: $0.01 (un céntimo de base del ahorro)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Docebis_Conjunta_Excluye_El_Limite:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Docebis_Conjunta_Excluye_El_Limite:
  # Art. 12 bis y 7.1: la exclusión no distingue modalidad. En conjunta, con 3.000 habitantes o
  # más el límite sería 55.000, pero con 2.999 habitantes y familia numerosa tampoco hay límite y
  # una suma de 80.000 euros sigue dando derecho a los 200 euros del art. 7.2.
  # -- municipality_population: 2999 (un habitante por debajo de los 3.000)
  # -- large_family_title: true (letra a del art. 12 bis)
  # -- dependent_descendants_computing_for_allowance: true (art. 7.2)
  # -- general_tax_base: $60,000.00 (por encima del límite de 55.000 del art. 7.1)
  # -- savings_tax_base: $20,000.00 (base imponible del ahorro)
  # -- filing_mode: Joint (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals true
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $200.00
```

## 8. Artículo 7.1 — los umbrales con la base imponible en una sola casilla

```catala
#[test]
declaration scope Test_W2EX02_Coder_Individual_29999_99_Base_Unica:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Individual_29999_99_Base_Unica:
  # Art. 7.1: el límite se mide sobre la suma de las bases imponibles; con el importe entero en la
  # base general y la del ahorro a cero, $29,999.99 no es superior a los 30.000 euros y dan derecho
  # a los 100 euros.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Individual_30000_00_Base_Unica:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Individual_30000_00_Base_Unica:
  # Art. 7.1: $30,000.00 exactos en una sola base imponible siguen sin ser «superiores» al techo
  # individual (ADR 003 §1.1) y dan derecho a los 100 euros.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Individual_30000_01_Base_Unica:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Individual_30000_01_Base_Unica:
  # Art. 7.1: $30,000.01 en una sola base imponible superan el techo individual y no hay deducción.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- filing_mode: Individual (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Conjunta_54999_99_Base_Unica:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Conjunta_54999_99_Base_Unica:
  # Art. 7.1: $54,999.99 en una sola base imponible quedan por debajo del techo de la conjunta y
  # dan derecho a los 100 euros.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- filing_mode: Joint (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Conjunta_55000_00_Base_Unica:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Conjunta_55000_00_Base_Unica:
  # Art. 7.1: el límite exacto de $55,000.00 en conjunta, en una sola base imponible, da derecho a
  # los 100 euros.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- filing_mode: Joint (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX02_Coder_Conjunta_55000_01_Base_Unica:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction

scope Test_W2EX02_Coder_Conjunta_55000_01_Base_Unica:
  # Art. 7.1: $55,000.01 en una sola base imponible superan el techo de la conjunta y no hay
  # deducción.
  # -- widowed_taxpayer: true (hecho del art. 7.1)
  # -- filing_mode: Joint (art. 7.1)
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 10000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0
```
