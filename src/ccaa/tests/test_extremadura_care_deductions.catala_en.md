> Using Extremadura_care_deductions
> Using Fiscal_types

# Tests de frontera — W2-EX-04. Deducción por cuidado de familiares con discapacidad y por cuidado de hijos menores de hasta 14 años (arts. 5 y 6, con el art. 12 bis)

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

Umbrales del ticket y cómo se prueban:

- **$30,000.00** (arts. 5.1.b y 6.1.f, «no sea superior a 30.000 euros en tributación individual»):
  la suma de bases imponibles en `$29,999.99`, `$30,000.00` y `$30,000.01`.
- **$55,000.00** (arts. 5.1.b y 6.1.f, «o a 55.000 euros en caso de tributación conjunta»): la suma
  de bases imponibles en `$54,999.99`, `$55,000.00` y `$55,000.01` con `filing_mode = Joint`.
- **65 %** (art. 5.1, «grado de discapacidad igual o superior al 65 %»): los tres constructores de
  `Fiscal_types.DisabilityLevel` —`None` (por debajo), `Between33And65` (el 33 %, que no llega al 65
  %) y `AtLeast65` (el 65 % y más)—, y la vía alternativa de la incapacitación judicial o la curatela
  representativa con `None`.
- **3.000 habitantes** (art. 12 bis, «población inferior a 3.000 habitantes»): `2999`, `3000` y
  `3001`, con y sin alguna de las dos letras del artículo.

Los umbrales en dinero se prueban con literales de los bloques `catala` y no con sumas de entradas
(`scripts/check_boundaries.py`).

Casos propios de los artículos: el doble del IPREM en `$16,799.99`, `$16,800.00` y `$16,800.01`
(art. 5.1.c), la obligación de declarar por el Impuesto sobre el Patrimonio, la convivencia de al
menos la mitad del período y el derecho a los 220 euros del art. 5.2 cuando la ayuda a la dependencia
está reconocida pero no se percibe a 31 de diciembre.

Las tres clases de entrada del ticket se cubren en la última sección: `negative_money` con una renta
del familiar y un gasto de cuidado negativos y la cota `> -$0.01` sobre las dos salidas —el céntimo
negativo más próximo a cero que admite `money` con dos decimales, de modo que «> -$0.01» es
exactamente «no es negativo»—; `zero_divisor` con `family_unit_child_care_expenses` en `$0` y con
`taxpayers_sharing_deduction` a cero, que son las precondiciones del contrato; y
`empty_and_singleton_list` con la lista vacía y con listas de un solo familiar.

## 1. Art. 5 — cuantías de 150 y 220 euros

```catala
#[test]
declaration scope Test_W2EX04_Art5_Cuantia_150:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Cuantia_150:
  # Art. 5.1: «podrá deducir de la cuota íntegra autonómica 150 euros por cada ascendiente o
  # descendiente con un grado de discapacidad igual o superior al 65 %».
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
  assertion result.disabled_relative_care_deduction > $149.99
  assertion result.disabled_relative_care_deduction < $150.01
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Cuantia_220_Ayuda_Pendiente:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Cuantia_220_Ayuda_Pendiente:
  # Art. 5.2: «será de 220 euros para aquel contribuyente, que reuniendo todos y cada uno de los
  # requisitos del apartado anterior, tenga a su cargo a un ascendiente o descendiente con
  # discapacidad ... reconocido el derecho a una ayuda a la dependencia, pero que a 31 de diciembre
  # aún no la percibe efectivamente».
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $220.00
  assertion result.disabled_relative_care_deduction > $219.99
  assertion result.disabled_relative_care_deduction < $220.01
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Dos_Familiares_150_y_220:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Dos_Familiares_150_y_220:
  # Art. 5.1 y 5.2: la deducción es «por cada ascendiente o descendiente»; un familiar sin ayuda
  # pendiente devenga 150 euros y el otro 220, y la suma es 370.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     };
     Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: Between33And65
       -- judicial_incapacitation_or_representative_curatorship: true
       -- cohabitation_at_least_half_period: true
       -- relative_income: $100.00
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: true
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $370.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Prorrateo_Dos_Contribuyentes:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Prorrateo_Dos_Contribuyentes:
  # Art. 5.1.a): «su importe se prorrateará entre ellos por partes iguales»; 150 ÷ 2 = 75.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 2
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Prorrateo_Tres_Contribuyentes_220:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Prorrateo_Tres_Contribuyentes_220:
  # Art. 5.1.a) y 5.2: 220 ÷ 3 = 73,3333...; la cadena va en `decimal` y se redondea una sola vez
  # al convertir a `money`, de modo que el importe es 73,33 (ADR 003 §3.d.1).
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: true
       -- taxpayers_sharing_deduction: 3
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $73.33
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Dos_Familiares_Prorrateados_Tercero:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Dos_Familiares_Prorrateados_Tercero:
  # Dos familiares de 220 euros repartidos entre tres contribuyentes cada uno: la suma en
  # `decimal` es 440 ÷ 3 = 146,6666... y la conversión única a `money` da 146,67 (ADR 003 §3.d.1).
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: true
       -- taxpayers_sharing_deduction: 3
     };
     Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: true
       -- taxpayers_sharing_deduction: 3
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $146.67
```

## 2. Art. 5 — grado del 65 % e incapacitación judicial

```catala
#[test]
declaration scope Test_W2EX04_Art5_Grado_33_No_Devenga:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Grado_33_No_Devenga:
  # Frontera inferior del 65 %: el grado del 33 % al 65 % no alcanza el «igual o superior al 65 %»
  # (ADR 003 §1.1) y sin incapacitación ni curatela no hay deducción.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: Between33And65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Grado_None_Sin_Incapacitacion_No_Devenga:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Grado_None_Sin_Incapacitacion_No_Devenga:
  # Sin grado acreditado y sin incapacitación judicial ni curatela representativa, el familiar no
  # cumple ninguna de las dos vías alternativas del art. 5.1.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: None
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Grado_None_Con_Incapacitacion:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Grado_None_Con_Incapacitacion:
  # Art. 5.1: «o que esté judicialmente incapacitado o se haya establecido la curatela
  # representativa del contribuyente» es una vía alternativa al grado, así que con `None` y el
  # booleano a `true` el familiar devenga los 150 euros.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: None
       -- judicial_incapacitation_or_representative_curatorship: true
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

## 3. Art. 5 — requisitos de convivencia, renta y Patrimonio

```catala
#[test]
declaration scope Test_W2EX04_Art5_Sin_Convivencia_Mitad_Periodo:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Sin_Convivencia_Mitad_Periodo:
  # Art. 5.1.a): sin la convivencia ininterrumpida de al menos la mitad del período impositivo no
  # hay deducción, aunque el grado sea del 65 % y la renta del familiar sea nula.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: false
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Renta_Familiar_Bajo_Doble_IPREM:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Renta_Familiar_Bajo_Doble_IPREM:
  # Art. 5.1.c), frontera inferior del doble del IPREM: $16,799.99 no son «superiores» y el
  # familiar devenga.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $16,799.99
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Renta_Familiar_Igual_Doble_IPREM:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Renta_Familiar_Igual_Doble_IPREM:
  # Art. 5.1.c), el umbral exacto: «no sean superiores al doble» es `<=` (ADR 003 §1.1), de modo
  # que $16,800.00 exactos devengan los 150 euros.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $16,800.00
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Renta_Familiar_Sobre_Doble_IPREM:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Renta_Familiar_Sobre_Doble_IPREM:
  # Art. 5.1.c), frontera superior: $16,800.01 sí es «superior» al doble del IPREM y el familiar no
  # da derecho a la deducción.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $16,800.01
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Obligacion_Patrimonio_No_Devenga:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Obligacion_Patrimonio_No_Devenga:
  # Art. 5.1.c): la ausencia de «obligación legal de presentar declaración por el Impuesto sobre el
  # Patrimonio» es un requisito más; con obligación de declarar no hay deducción.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: true
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0
```

## 4. Art. 5 — límite de bases imponibles de 30.000 y 55.000 euros

```catala
#[test]
declaration scope Test_W2EX04_Art5_Base_Individual_29999_99:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Base_Individual_29999_99:
  # Art. 5.1.b), frontera inferior en tributación individual.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Base_Individual_30000:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Base_Individual_30000:
  # Art. 5.1.b), el umbral exacto: «no sea superior a 30.000 euros» es `<=` (ADR 003 §1.1), así que
  # 30.000,00 euros exactos siguen dando derecho a la deducción.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Base_Individual_30000_01:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Base_Individual_30000_01:
  # Art. 5.1.b), frontera superior en tributación individual: un céntimo por encima del límite
  # excluye la deducción.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Base_Conjunta_54999_99:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Base_Conjunta_54999_99:
  # Art. 5.1.b), frontera inferior en tributación conjunta; las dos bases se suman antes de
  # comparar con el límite.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Base_Conjunta_55000:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Base_Conjunta_55000:
  # Art. 5.1.b), el umbral exacto en conjunta: 55.000,00 euros no son «superiores» al límite.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art5_Base_Conjunta_55000_01:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art5_Base_Conjunta_55000_01:
  # Art. 5.1.b), frontera superior en tributación conjunta: 55.000,01 euros excluyen la deducción.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0
```

## 5. Art. 12 bis — población inferior a 3.000 habitantes

```catala
#[test]
declaration scope Test_W2EX04_Art12bis_2999_Habitantes_Familia_Numerosa:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art12bis_2999_Habitantes_Familia_Numerosa:
  # Art. 12 bis: con 2.999 habitantes («inferior a 3.000») y título de familia numerosa «no
  # existirá ningún límite en las bases imponibles», de modo que una base muy superior a 30.000
  # euros sigue dando derecho a la deducción.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $500,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art12bis_3000_Habitantes_No_Excluye:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art12bis_3000_Habitantes_No_Excluye:
  # Frontera del art. 12 bis: 3.000 habitantes no son «inferior a 3.000» (ADR 003 §1.1) y con una
  # base por encima de 30.000 euros la deducción no procede.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art12bis_2999_Sin_Letras_No_Excluye:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art12bis_2999_Sin_Letras_No_Excluye:
  # Art. 12 bis: la población inferior a 3.000 habitantes no basta por sí sola; hacen falta además
  # la familia numerosa o el ascendiente con dos hijos, y sin ninguna de las dos el límite de
  # 30.000 euros vuelve a aplicarse.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art12bis_3001_Habitantes_No_Excluye:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art12bis_3001_Habitantes_No_Excluye:
  # Art. 12 bis, frontera superior del municipio: con 3.001 habitantes el artículo no se aplica.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3001
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals true
  assertion result.disabled_relative_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art12bis_2999_Ascendiente_Dos_Hijos:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Art12bis_2999_Ascendiente_Dos_Hijos:
  # Art. 12 bis.b): el ascendiente separado legalmente con dos hijos es la otra vía alternativa y
  # también suprime el límite de bases imponibles.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.disabled_relative_care_deduction = $150.00
```

## 6. Art. 6 — 10 % del gasto con el tope de 400 euros

```catala
#[test]
declaration scope Test_W2EX04_Art6_Diez_Por_Ciento:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Diez_Por_Ciento:
  # Art. 6.1: «el 10% de las cantidades satisfechas en el período»; 1.000,00 euros de gasto dan
  # 100,00 euros, por debajo del tope de 400.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Tope_400_Exacto:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Tope_400_Exacto:
  # Art. 6.1: el 10 % de 4.000,00 euros es exactamente el «límite máximo de 400 euros por unidad
  # familiar», que se aplica en su valor exacto.
  definition result.child_care_expenses equals $4,000.00
  definition result.family_unit_child_care_expenses equals $4,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Tope_400_Superado:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Tope_400_Superado:
  # Art. 6.1: el 10 % de 5.000,00 euros son 500,00 euros y el tope los reduce a 400,00.
  definition result.child_care_expenses equals $5,000.00
  definition result.family_unit_child_care_expenses equals $5,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Tope_399_99:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Tope_399_99:
  # Frontera inferior del tope: el 10 % de 3.999,90 euros son 399,99 euros, que quedan por debajo
  # de los 400 y no se recortan.
  definition result.child_care_expenses equals $3,999.90
  definition result.family_unit_child_care_expenses equals $3,999.90
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $399.99
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Tope_400_01:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Tope_400_01:
  # Frontera superior del tope: el 10 % de 4.000,10 euros son 400,01 euros y el límite los deja en
  # 400,00.
  definition result.child_care_expenses equals $4,000.10
  definition result.family_unit_child_care_expenses equals $4,000.10
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $400.00
```

## 7. Art. 6 — prorrateo del tope por unidad familiar

```catala
#[test]
declaration scope Test_W2EX04_Art6_Tope_Prorrateado_Cuarto:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Tope_Prorrateado_Cuarto:
  # Art. 6.1 y Manual práctico de Renta 2025: el tope de 400 euros se prorratea «en función de las
  # cantidades satisfechas»; con 1.000 euros propios sobre 8.000 de la unidad, el tope es
  # 400 × 1.000 ÷ 8.000 = 50,00 y topa el 10 % del gasto, que serían 100,00.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $8,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Tope_Prorrateado_Mitad:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Tope_Prorrateado_Mitad:
  # El mismo prorrateo con la mitad del gasto de la unidad: 400 × 1.000 ÷ 2.000 = 200,00, y el
  # 10 % de 1.000 es 100,00, que es menor y no se recorta.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $2,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $100.00
```

## 8. Art. 6 — límite de renta y requisitos personales

```catala
#[test]
declaration scope Test_W2EX04_Art6_Requisitos_No_Cumplidos:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Requisitos_No_Cumplidos:
  # Art. 6.1.a a e): sin los requisitos personales acreditados no hay deducción aunque el gasto y
  # la renta cumplan.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Base_Individual_29999_99:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Base_Individual_29999_99:
  # Art. 6.1.f), frontera inferior en tributación individual.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Base_Individual_30000:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Base_Individual_30000:
  # Art. 6.1.f), el umbral exacto: «no exceda de 30.000 euros» es `<=` (ADR 003 §1.1).
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Base_Individual_30000_01:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Base_Individual_30000_01:
  # Art. 6.1.f), frontera superior en tributación individual.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Base_Conjunta_54999_99:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Base_Conjunta_54999_99:
  # Art. 6.1.f), frontera inferior en tributación conjunta; las dos bases se suman antes de
  # comparar con el límite.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Base_Conjunta_55000:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Base_Conjunta_55000:
  # Art. 6.1.f), el umbral exacto en conjunta: 55.000,00 euros no exceden del límite.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Base_Conjunta_55000_01:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Base_Conjunta_55000_01:
  # Art. 6.1.f), frontera superior en tributación conjunta.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Art12bis_2999:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Art12bis_2999:
  # Art. 12 bis aplicado al art. 6: con 2.999 habitantes y familia numerosa el límite de renta no
  # existe y la deducción procede con una base muy superior.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Art12bis_3000_No_Excluye:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Art12bis_3000_No_Excluye:
  # Frontera del art. 12 bis en el art. 6: 3.000 habitantes no suprimen el límite y la base de
  # 30.000,01 euros deja la deducción en cero.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0
```

## 9. Clases de entrada del ticket

### `empty_and_singleton_list`

```catala
#[test]
declaration scope Test_W2EX04_Lista_Vacia:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Lista_Vacia:
  # Sin familiares con derecho no hay importe que sumar: la suma de la lista vacía es $0.
  definition result.disabled_relatives equals []
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Lista_Un_Solo_Familiar:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Lista_Un_Solo_Familiar:
  # El extremo opuesto de la lista: un solo familiar con derecho devenga los 150 euros completos.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

### `zero_divisor`

```catala
#[test]
declaration scope Test_W2EX04_Divisor_Cero_Gasto_Unidad:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Divisor_Cero_Gasto_Unidad:
  # `family_unit_child_care_expenses` es una precondición positiva del contrato: un cero fuera de
  # dominio se blinda con `Money.max of (…, $0.01)` (ADR 003 §4.4) y el tope prorrateado queda por
  # encima del 10 % del gasto, que es el que topa.
  definition result.child_care_expenses equals $1,000.00
  definition result.family_unit_child_care_expenses equals $0
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX04_Divisor_Cero_Cotitulares:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Divisor_Cero_Cotitulares:
  # `taxpayers_sharing_deduction` es una precondición del contrato (>= 1): un cero fuera de dominio
  # se acota a 1 con `Integer.max of (…, 1)` (ADR 003 §4.4) y el reparto no se aplica.
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: $0
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 0
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
```

### `negative_money`

```catala
#[test]
declaration scope Test_W2EX04_Renta_Familiar_Negativa:
  output result scope Extremadura_care_deductions.ExtremaduraDisabledRelativeCareDeduction

scope Test_W2EX04_Renta_Familiar_Negativa:
  # Una renta del familiar negativa no es «superior al doble del IPREM» y el familiar devenga; la
  # salida es una minoración en cuota y nunca negativa (ADR 003 §4.1), de modo que se cumple
  # «> -$0.01».
  definition result.disabled_relatives equals
    [Extremadura_care_deductions.ExtremaduraDisabledRelative {
       -- disability_level: AtLeast65
       -- judicial_incapacitation_or_representative_curatorship: false
       -- cohabitation_at_least_half_period: true
       -- relative_income: -$1,000.00
       -- patrimony_return_filing_obligation: false
       -- dependency_assistance_pending_payment: false
       -- taxpayers_sharing_deduction: 1
     }]
  definition result.double_iprem equals $16,800.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.disabled_relative_care_deduction = $150.00
  assertion result.disabled_relative_care_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2EX04_Gasto_Cuidado_Negativo:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Gasto_Cuidado_Negativo:
  # Un gasto negativo está fuera de dominio y la deducción no puede ser negativa: el suelo en `$0`
  # deja la salida en cero, de modo que se cumple «> -$0.01» (ADR 003 §4.1).
  definition result.child_care_expenses equals -$100.00
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0
  assertion result.child_care_deduction > -$0.01
```

### `$0` y `$0.01`

```catala
#[test]
declaration scope Test_W2EX04_Art6_Gasto_Cero:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Gasto_Cero:
  # Extremo inferior del umbral: sin cantidades satisfechas no hay deducción.
  definition result.child_care_expenses equals $0
  definition result.family_unit_child_care_expenses equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Gasto_Un_Centimo:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Gasto_Un_Centimo:
  # Un céntimo de gasto: el 10 % es 0,001 euros y el redondeo único al céntimo lo lleva a $0,00.
  definition result.child_care_expenses equals $0.01
  definition result.family_unit_child_care_expenses equals $0.01
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2EX04_Art6_Gasto_Cinco_Centimos:
  output result scope Extremadura_care_deductions.ExtremaduraChildCareDeduction

scope Test_W2EX04_Art6_Gasto_Cinco_Centimos:
  # El 10 % de 0,05 euros es 0,005 y el redondeo de `money` al céntimo más próximo lo lleva a
  # $0,01; el paso de cero a un céntimo es así el primer escalón de la deducción.
  definition result.child_care_expenses equals $0.05
  definition result.family_unit_child_care_expenses equals $0.05
  definition result.requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.child_care_deduction = $0.01
```
