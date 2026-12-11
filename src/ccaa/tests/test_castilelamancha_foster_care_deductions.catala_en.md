> Using CastileLaMancha_foster_care_deductions
> Using Fiscal_types

# Tests de frontera — W2-CM-05. Deducciones por acogimiento familiar no remunerado de menores y por acogimiento no remunerado de mayores de 65 años o discapacitados

Los umbrales en dinero del ticket —12.500 y 25.000 euros del límite de renta del art. 7.5.a) y del
art. 8.4.a), y las cuantías de 500 y 600 euros de los arts. 7.1 y 8.1— se prueban en `u-0.01`, `u` y
`u+0.01`. Las cuantías de 500 y 600 euros no cortan el resultado por arriba sino que son su importe
legal, de modo que su frontera se ejercita sobre el resultado ya prorrateado, con
`taxpayers_sharing_deduction` a 1, 2 y 3. La suma de las bases imponibles se prueba desde `$0` y
`$0.01` (ADR 003 §4.1), y también con base negativa: una base imponible negativa es un importe con
signo y el límite de renta se cumple igual.

Los umbrales que no son importes se prueban como los trata el módulo (ADR 003 §4.2 y nota 2 del
módulo): los 183 días de convivencia, los 65 años y el 33 % de discapacidad llegan al `scope` ya
depurados por el llamador, así que se ejercitan con el contador de personas acogidas en 0 y en 1.
El contador de menores se prueba en 0, 1, 2 y 3 y el de personas mayores o con discapacidad en 0,
1 y 2.

Las dos clases de entrada del ticket se cubren así: `zero_divisor`, con `taxpayers_sharing_deduction`
a 0 en los dos `scope` —la precondición que el ADR 003 §4.4 deja al llamador y que el módulo acota
con `Integer.max`—; y `negative_money`, con la base imponible general negativa en los dos `scope`,
que no rompe el requisito de renta ni devuelve una deducción negativa.

Los importes esperados están calculados a mano desde los arts. 7 y 8 de la Ley 8/2013, sin ejecutar
el módulo: 500 euros el primer menor, 600 el segundo y sucesivos, y 600 euros por persona del
art. 8, prorrateados por partes iguales y redondeados una sola vez al céntimo.

## Artículo 7. Deducción por acogimiento familiar no remunerado de menores

```catala
#[test]
declaration scope Test_W2CM05_Siete_Sin_Menores:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Sin_Menores:
  definition result.fostered_minors equals 0
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Contador de menores en 0: sin ningún menor acogido que compute no hay deducción, aunque el
  # requisito de renta se cumpla.
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Primer_Menor:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Primer_Menor:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 7.1.a): 500 euros por el primer menor, sin prorrateo.
  assertion result.foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Segundo_Menor:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Segundo_Menor:
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 7.1.b): 600 euros por el segundo menor, que se suman a los 500 del primero: 1.100,00.
  assertion result.foster_care_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Tercer_Menor_Sucesivo:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Tercer_Menor_Sucesivo:
  definition result.fostered_minors equals 3
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 7.1.b): el tercero es «sucesivo» y devenga otros 600: 500 + 600 + 600 = 1.700,00.
  assertion result.foster_care_deduction = $1,700.00
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Prorrateo_Dos_Contribuyentes:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Prorrateo_Dos_Contribuyentes:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  # Art. 7.4: los 500 euros se reparten por partes iguales entre dos: 250,00 a cada uno.
  assertion result.foster_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Prorrateo_Tres_Contribuyentes_Redondeo:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Prorrateo_Tres_Contribuyentes_Redondeo:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  # Art. 7.4 con redondeo único: 500 ÷ 3 = 166,666… → 166,67 y no 166,66 ni un reparto en dos
  # pasos.
  assertion result.foster_care_deduction = $166.67
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Prorrateo_Sobre_Dos_Menores:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Prorrateo_Sobre_Dos_Menores:
  definition result.fostered_minors equals 2
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  # Arts. 7.1 y 7.4: 1.100 ÷ 3 = 366,666… → 366,67 en una sola cadena.
  assertion result.foster_care_deduction = $366.67
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Base_Cero:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Base_Cero:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Suma de bases en `$0`: el límite del art. 7.5.a) se cumple y la deducción es la del art. 7.1.a).
  assertion result.foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Base_Un_Centimo:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Base_Un_Centimo:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Suma de bases en `$0.01`: sigue dentro del límite del art. 7.5.a).
  assertion result.foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Limite_Doce_Mil_Quinientos_U_Menos:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Limite_Doce_Mil_Quinientos_U_Menos:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del límite individual: 12.499,99 no es superior a 12.500 y la deducción procede.
  assertion result.foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Limite_Doce_Mil_Quinientos_U:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Limite_Doce_Mil_Quinientos_U:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $6,250.00
  definition result.savings_tax_base equals $6,250.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u del límite individual en tributación individual: «no sea superior» es `<=`, así que 12.500,00
  # exactos entre las dos bases dan derecho (ADR 003 §1.1).
  assertion result.foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Limite_Doce_Mil_Quinientos_U_Mas:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Limite_Doce_Mil_Quinientos_U_Mas:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del límite individual: 12.500,01 es superior y la deducción no procede.
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Limite_Veinticinco_Mil_U_Menos:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Limite_Veinticinco_Mil_U_Menos:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del límite conjunto: 24.999,99 no es superior a 25.000 y la deducción procede.
  assertion result.foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Limite_Veinticinco_Mil_U:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Limite_Veinticinco_Mil_U:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # u del límite conjunto: 25.000,00 exactos entre las dos bases dan derecho en tributación
  # conjunta, aunque superen el límite individual.
  assertion result.foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Limite_Veinticinco_Mil_U_Mas:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Limite_Veinticinco_Mil_U_Mas:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del límite conjunto: 25.000,01 es superior y la deducción no procede.
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Divisor_Cero:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Divisor_Cero:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  # `zero_divisor` (ADR 003 §4.4): el número de contribuyentes fuera de dominio no divide por cero;
  # el divisor se acota a 1 y la deducción es la del art. 7.1.a) entera.
  assertion result.foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM05_Siete_Base_Negativa:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Siete_Base_Negativa:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # `negative_money` (ADR 003 §4.1): la base imponible general negativa conserva su signo, no supera
  # el límite de renta y no convierte la deducción en un importe negativo.
  assertion result.foster_care_deduction = $500.00
```

## Artículo 8. Deducción por acogimiento no remunerado de mayores de 65 años o discapacitados

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Sin_Personas_Acogidas:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Sin_Personas_Acogidas:
  definition result.fostered_persons_over_65_or_disabled equals 0
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Contador de personas en 0: los 183 días, los 65 años y el 33 % llegan ya depurados por el
  # llamador, y sin ninguna persona que compute no hay deducción.
  assertion result.elderly_foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Una_Persona:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Una_Persona:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 8.1: 600 euros por la persona acogida, sin prorrateo.
  assertion result.elderly_foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Dos_Personas:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Dos_Personas:
  definition result.fostered_persons_over_65_or_disabled equals 2
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Art. 8.1: «600 euros por cada persona», dos personas: 1.200,00.
  assertion result.elderly_foster_care_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Prorrateo_Dos_Contribuyentes:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Prorrateo_Dos_Contribuyentes:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  # Art. 8.3: los 600 euros se reparten por partes iguales entre dos: 300,00 a cada uno.
  assertion result.elderly_foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Prorrateo_Tres_Contribuyentes:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Prorrateo_Tres_Contribuyentes:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  # Art. 8.3 con redondeo único: 600 ÷ 3 = 200,00 exactos.
  assertion result.elderly_foster_care_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Prorrateo_Sobre_Dos_Personas:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Prorrateo_Sobre_Dos_Personas:
  definition result.fostered_persons_over_65_or_disabled equals 2
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  # Arts. 8.1 y 8.3: 1.200 ÷ 3 = 400,00 en una sola cadena `decimal`.
  assertion result.elderly_foster_care_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Base_Cero:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Base_Cero:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Suma de bases en `$0`: el límite del art. 8.4.a) se cumple y la deducción es la del art. 8.1.
  assertion result.elderly_foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Base_Un_Centimo:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Base_Un_Centimo:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # Suma de bases en `$0.01`: sigue dentro del límite del art. 8.4.a).
  assertion result.elderly_foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Limite_Doce_Mil_Quinientos_U_Menos:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Limite_Doce_Mil_Quinientos_U_Menos:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del límite individual: 12.499,99 no es superior a 12.500 y la deducción procede.
  assertion result.elderly_foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Limite_Doce_Mil_Quinientos_U:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Limite_Doce_Mil_Quinientos_U:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $2,500.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u del límite individual: 12.500,00 exactos entre las dos bases dan derecho (ADR 003 §1.1).
  assertion result.elderly_foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Limite_Doce_Mil_Quinientos_U_Mas:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Limite_Doce_Mil_Quinientos_U_Mas:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del límite individual: 12.500,01 es superior y la deducción no procede.
  assertion result.elderly_foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Limite_Veinticinco_Mil_U_Menos:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Limite_Veinticinco_Mil_U_Menos:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # u-0.01 del límite conjunto: 24.999,99 no es superior a 25.000 y la deducción procede.
  assertion result.elderly_foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Limite_Veinticinco_Mil_U:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Limite_Veinticinco_Mil_U:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # u del límite conjunto: 25.000,00 exactos entre las dos bases dan derecho en tributación conjunta.
  assertion result.elderly_foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Limite_Veinticinco_Mil_U_Mas:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Limite_Veinticinco_Mil_U_Mas:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # u+0.01 del límite conjunto: 25.000,01 es superior y la deducción no procede.
  assertion result.elderly_foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Divisor_Cero:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Divisor_Cero:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  # `zero_divisor` (ADR 003 §4.4): el divisor se acota a 1 y la deducción es la del art. 8.1 entera.
  assertion result.elderly_foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CM05_Ocho_Base_Negativa:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaElderlyFosterCareDeduction
scope Test_W2CM05_Ocho_Base_Negativa:
  definition result.fostered_persons_over_65_or_disabled equals 1
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # `negative_money` (ADR 003 §4.1): la base imponible general negativa conserva su signo, no supera
  # el límite de renta y no convierte la deducción en un importe negativo.
  assertion result.elderly_foster_care_deduction = $600.00
```

## Art. 7.5.a) — el umbral de renta como base imponible única

```catala
#[test]
declaration scope Test_W2CM05_Nueve_Limite_Doce_Mil_Quinientos_Base_Unica:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Nueve_Limite_Doce_Mil_Quinientos_Base_Unica:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  # u del límite individual del art. 7.5.a) con el techo en una sola base imponible: «no sea
  # superior a 12.500 euros» es `<=` (ADR 003 §1.1), así que $12,500.00 exactos dan derecho a los
  # 500 euros por menor acogido.
  assertion result.foster_care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM05_Diez_Limite_Veinticinco_Mil_Base_Unica:
  output result scope CastileLaMancha_foster_care_deductions.CastileLaManchaFosterCareDeduction
scope Test_W2CM05_Diez_Limite_Veinticinco_Mil_Base_Unica:
  definition result.fostered_minors equals 1
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  # u del límite de la declaración conjunta del art. 7.5.a) con el techo en una sola base
  # imponible: $25,000.00 exactos no superan el umbral y la deducción es la cuantía legal de 500.
  assertion result.foster_care_deduction = $500.00
```
