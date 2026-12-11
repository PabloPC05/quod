> Using Extremadura_small_municipality_deduction
> Using Fiscal_types

# Tests (Coder) — W2-EX-10. Deducción por residir habitualmente en municipios y entidades locales menores de menos de 3.000 habitantes (arts. 11 ter y 12 bis)

Los tres umbrales del ticket se prueban en sus tres puntos y las dos clases de entrada obligatorias
(`negative_money` y `zero_divisor`) tienen su caso. Todos los importes esperados están calculados a
mano desde el texto de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` líneas 511 a 524 y 705 a
721, sin ejecutar el módulo.

- **30.000,00 euros** (art. 11 ter.2, tributación individual): «no superen» es `<=` (ADR 003 §1.1),
  así que 29.999,99 y 30.000,00 dan derecho a la deducción y 30.000,01 no.
- **55.000,00 euros** (art. 11 ter.2, tributación conjunta): los mismos tres puntos con
  `filing_mode = Joint`.
- **3.000 habitantes** (art. 11 ter.1 y art. 12 bis, «población inferior a 3.000 habitantes»): es un
  umbral entero y «inferior a» es `<`, de modo que sus tres puntos son 2.999 (dentro), 3.000 (fuera)
  y 3.001 (fuera).

El **15 por 100** no es un importe con céntimos: se prueba por su producto sobre la cuota íntegra
autonómica con una cuota redonda de 4.000,00 euros —600,00 de deducción— y con una cuota con céntimos
de 4.738,55 euros, que da 710,7825 y fija el redondeo único en 710,78.

El **reparto del art. 11 ter en tributación conjunta** se prueba con la fracción exacta del Manual
práctico de Renta 2025: una cuota de 4.000,00 euros con una base liquidable total de 24.250,00 sobre
26.250,00 de la unidad familiar da 24.250 ÷ 26.250 = 0,9238095238…, y 600,00 × esa fracción =
554,2857142… → 554,29 con una sola conversión a `money` (ADR 003 §3.d.1 y §3.d.3).

Clase `negative_money`: una base imponible general negativa se conserva con su signo y cumple el
límite del apartado 2 (ADR 003 §4.1), y una cuota íntegra autonómica negativa deja la deducción en
`$0.00` porque el importe se acota en `$0` (ADR 003 §4.1).

Clase `zero_divisor`: el divisor del reparto es `family_unit_total_taxable_bases`; se prueba a
`$0.00`, por debajo de su precondición («valor positivo y no menor que la base del contribuyente»),
con `contributor_total_taxable_base = $10,000.00`. El módulo lo acota con `Decimal.max of …, 1.0`,
de modo que el cociente queda en 1 y la fracción se acota en `[0, 1]` sin dividir por cero
(ADR 003 §4.5).

## 1. Art. 11 ter.1 y 12 bis — umbral de población (3.000 habitantes)

```catala
#[test]
declaration scope Test_W2EX10_Coder_Poblacion_2999:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Poblacion_2999:
  # u - 1 del umbral de población: 2.999 habitantes están «por debajo de 3.000» y dan derecho a la
  # deducción del 15 % de la cuota íntegra autonómica con base imponible dentro del límite.
  definition result.municipality_population equals 2999
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $20,000.00
  definition result.family_unit_total_taxable_bases equals $20,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_Poblacion_3000:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Poblacion_3000:
  # u del umbral de población: «inferior a 3.000 habitantes» no admite el valor exacto (ADR 003
  # §1.1), así que 3.000 habitantes quedan fuera aunque la base imponible esté dentro del límite.
  definition result.municipality_population equals 3000
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $20,000.00
  definition result.family_unit_total_taxable_bases equals $20,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_Poblacion_3001:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Poblacion_3001:
  # u + 1 del umbral de población: 3.001 habitantes tampoco dan derecho.
  definition result.municipality_population equals 3001
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $20,000.00
  definition result.family_unit_total_taxable_bases equals $20,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

## 2. Art. 11 ter.2 — límite de 30.000 euros en tributación individual

```catala
#[test]
declaration scope Test_W2EX10_Coder_Limite_Individual_29999_99:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Limite_Individual_29999_99:
  # u - 0,01 del límite individual: la suma de las bases imponibles queda un céntimo por debajo de
  # 30.000,00 euros y la deducción se aplica.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $29,999.99
  definition result.family_unit_total_taxable_bases equals $29,999.99
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_Limite_Individual_30000:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Limite_Individual_30000:
  # u del límite individual: «no superen los 30.000 euros» es `<=` (ADR 003 §1.1), así que el valor
  # exacto conserva el derecho. La suma se compone de una base general y una del ahorro.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $30,000.00
  definition result.family_unit_total_taxable_bases equals $30,000.00
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_Limite_Individual_30000_01:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Limite_Individual_30000_01:
  # u + 0,01 del límite individual: 30.000,01 euros superan el límite y, sin el supuesto del art. 12
  # bis, no hay deducción.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $30,000.01
  definition result.family_unit_total_taxable_bases equals $30,000.01
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

## 3. Art. 11 ter.2 — límite de 55.000 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2EX10_Coder_Limite_Conjunta_54999_99:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Limite_Conjunta_54999_99:
  # u - 0,01 del límite conjunto: con la base liquidable total del contribuyente igual a la de su
  # unidad familiar la fracción de atribución vale 1 y la deducción es el 15 % de la cuota entera.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $54,999.99
  definition result.family_unit_total_taxable_bases equals $54,999.99
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_Limite_Conjunta_55000:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Limite_Conjunta_55000:
  # u del límite conjunto: 55.000,00 euros exactos se quedan dentro con `<=`.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $55,000.00
  definition result.family_unit_total_taxable_bases equals $55,000.00
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_Limite_Conjunta_55000_01:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Limite_Conjunta_55000_01:
  # u + 0,01 del límite conjunto: 55.000,01 euros lo superan y no hay deducción.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $55,000.01
  definition result.family_unit_total_taxable_bases equals $55,000.01
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

## 4. Art. 11 ter.2 — la suma de bases en `$0` y `$0.01`

```catala
#[test]
declaration scope Test_W2EX10_Coder_Base_Cero:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Base_Cero:
  # Suma de las bases imponibles en $0.00: el límite del apartado 2 se cumple y la deducción sigue
  # siendo el 15 % de la cuota íntegra autonómica (no hay base mínima que el texto exija).
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_Base_0_01:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Base_0_01:
  # Suma de las bases imponibles en $0.01: un céntimo por encima de cero, igual resultado.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $0.01
  definition result.family_unit_total_taxable_bases equals $0.01
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_Cuota_Cero:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Cuota_Cero:
  # Cuota íntegra autonómica de $0.00: el 15 % de cero es cero, sin regla aparte.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $0.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $10,000.00
  definition result.family_unit_total_taxable_bases equals $10,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

## 5. Clase `negative_money`

```catala
#[test]
declaration scope Test_W2EX10_Coder_Base_General_Negativa:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Base_General_Negativa:
  # Clase `negative_money`: una base imponible general negativa se conserva con su signo (ADR 003
  # §4.1) y la suma queda muy por debajo del límite del apartado 2, así que el derecho a la deducción
  # no se pierde.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals -$1,000.00
  definition result.family_unit_total_taxable_bases equals -$1,000.00
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_Cuota_Negativa:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Cuota_Negativa:
  # Clase `negative_money`: una cuota íntegra autonómica negativa no puede generar una deducción de
  # signo contrario; el importe se acota en $0 (ADR 003 §4.1).
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals -$100.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $10,000.00
  definition result.family_unit_total_taxable_bases equals $10,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

## 6. Art. 11 ter, tributación conjunta — fracción de atribución

```catala
#[test]
declaration scope Test_W2EX10_Coder_Reparto_Conjunta:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Reparto_Conjunta:
  # Fracción exacta del Manual: 24.250,00 ÷ 26.250,00 = 0,9238095238… y 600,00 × esa fracción =
  # 554,2857142…, que redondeado una sola vez es $554.29 (ADR 003 §3.d.1 y §3.d.3).
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $24,250.00
  definition result.family_unit_total_taxable_bases equals $26,250.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $554.29
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_Reparto_Conjunta_Mitad:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Reparto_Conjunta_Mitad:
  # Reparto por mitades: 10.000,00 ÷ 20.000,00 = 0,5 y 600,00 × 0,5 = $300.00.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $10,000.00
  definition result.family_unit_total_taxable_bases equals $20,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_Divisor_Cero:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Divisor_Cero:
  # Clase `zero_divisor`: `family_unit_total_taxable_bases` a $0.00 está fuera de su precondición
  # («valor positivo y no menor que la base del contribuyente»). El módulo blinda el divisor con
  # `Decimal.max of …, 1.0` y la fracción queda acotada en 1, sin dividir por cero (ADR 003 §4.5).
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $10,000.00
  definition result.family_unit_total_taxable_bases equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $600.00
```

## 7. Art. 12 bis — exclusión de los límites de renta

```catala
#[test]
declaration scope Test_W2EX10_Coder_12bis_Familia_Numerosa:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_12bis_Familia_Numerosa:
  # Art. 12 bis a): residencia en municipio de menos de 3.000 habitantes y título de familia numerosa
  # → «no existirá ningún límite en las bases imponibles». Con 100.000,00 euros de base la deducción
  # del art. 11 ter.1 sigue siendo el 15 % de la cuota íntegra.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $100,000.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_12bis_Monoparental:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_12bis_Monoparental:
  # Art. 12 bis b): ascendiente separado legalmente o sin vínculo matrimonial con dos hijos en las
  # condiciones del art. 58 LIRPF, también sin límite de bases.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $60,000.00
  definition result.family_unit_total_taxable_bases equals $60,000.00
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.small_municipality_residence_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_12bis_Requiere_Poblacion:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_12bis_Requiere_Poblacion:
  # El art. 12 bis exige la residencia en municipio de menos de 3.000 habitantes **y además** el
  # supuesto de la letra a) o de la letra b): con 3.000 habitantes y título de familia numerosa la
  # exclusión no opera y la base imponible queda sujeta al límite del art. 11 ter.2.
  definition result.municipality_population equals 3000
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $100,000.00
  definition result.family_unit_total_taxable_bases equals $100,000.00
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX10_Coder_12bis_Reparto_Conjunta:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_12bis_Reparto_Conjunta:
  # Art. 12 bis y art. 11 ter en tributación conjunta: la exclusión del límite no altera el reparto.
  # 600,00 × (10.000,00 ÷ 20.000,00) = $300.00.
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.contributor_total_taxable_base equals $10,000.00
  definition result.family_unit_total_taxable_bases equals $20,000.00
  definition result.general_tax_base equals $120,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $300.00
```

## 8. Redondeo único (ADR 003 §3.d.1)

```catala
#[test]
declaration scope Test_W2EX10_Coder_Redondeo_Unico:
  output result scope Extremadura_small_municipality_deduction.ExtremaduraSmallMunicipalityResidenceDeduction

scope Test_W2EX10_Coder_Redondeo_Unico:
  # 15 % de 4.738,55 = 710,7825, que redondeado una sola vez al céntimo es $710.78. Encadenar el
  # producto en `money` o redondear dos veces se apartaría de la cifra (ADR 003 §3.d.1).
  definition result.municipality_population equals 2500
  definition result.regional_gross_tax equals $4,738.55
  definition result.filing_mode equals Individual
  definition result.contributor_total_taxable_base equals $30,000.00
  definition result.family_unit_total_taxable_bases equals $30,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.small_municipality_residence_deduction = $710.78
```
