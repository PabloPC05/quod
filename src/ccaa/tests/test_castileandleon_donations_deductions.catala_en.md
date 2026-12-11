> Using CastileAndLeon_donations_deductions
> Using Fiscal_types

# Tests de frontera — W2-CL-13. Deducciones por donaciones a espacios naturales, a fundaciones de Castilla y León y para el fomento de la investigación

El ticket tiene tres umbrales: los 18.900 euros del límite de renta en tributación individual y los
31.500 euros en tributación conjunta —ambos del art. 10.1, medidos sobre «la base imponible total,
menos el mínimo personal y familiar» del art. 10.2.h)— y el 15 % del párrafo primero del art. 9.

Los dos umbrales de renta se prueban en `u-0.01`, `u` y `u+0.01` con una donación de 1.000,00 euros,
cuyo 15 % son 150,00 euros: por debajo del umbral y en el umbral hay deducción y un céntimo por
encima la deducción es 0,00. Para que la frontera se mida sobre la magnitud legal completa, las
entradas llevan un mínimo personal y familiar de 5.550,00 euros y una base del ahorro de 2.000,00
euros, de modo que la base imponible general que sitúa la diferencia justo en el umbral es 22.450,00
euros en tributación individual (22.450,00 + 2.000,00 − 5.550,00 = 18.900,00) y 35.050,00 euros en
conjunta (35.050,00 + 2.000,00 − 5.550,00 = 31.500,00).

El 15 % se prueba como tipo —10,00 euros de donación dan 1,50— y en el céntimo en que el producto
cambia de valor: 33,33 × 15 % = 4,9995 se redondea a 5,00 con el único redondeo de la cadena
(ADR 003 §3.d.1). La base de la deducción se prueba en `$0` y en `$0.01` (0,0015 euros, que no llega
al céntimo) además de en negativo.

Las entradas del contrato son las de la `catala-metadata` congelada: `donated_amounts` (el importe
donado, ya calificado por el llamador contra las letras d), e) y f) del art. 9),
`donation_requirements_met` (la justificación documental del art. 10.4.b) y de la Ley 49/2002),
`general_tax_base` y `savings_tax_base` (art. 10.2.h), `state_personal_and_family_allowance`
(art. 10.1) y `filing_mode`. El `scope` de la letra f) no recibe bases: el art. 10.1 exceptúa
«artículo 9 [letras f) y g)]» del límite de renta, y el test 15 lo fija con una base imponible que,
en los otros dos `scope`, dejaría la deducción en 0,00.

Clase de entrada del ticket: `negative_money` —donación y bases en negativo—. El módulo no divide ni
prorratea entre cotitulares, así que `zero_divisor` no se declara y los ceros que se prueban son los
de la base de la deducción.

Los importes esperados están calculados a mano desde el art. 9 y el art. 10 del texto refundido
aprobado por el Decreto Legislativo 1/2013, de 12 de septiembre, de Castilla y León
(`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`), sin ejecutar el módulo.

## Art. 10.1 en tributación individual: 18.900 euros

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Individual_U_Menos:
  # Art. 10.1: base imponible total (18.899,99) menos el mínimo personal y familiar, un céntimo por
  # debajo del umbral, de modo que la deducción se aplica: 15 % × 1.000,00 = 150,00.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Individual_U_Menos:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $22,449.99
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Individual_U:
  # Art. 10.1: el precepto excluye a quien *supere* la cuantía, así que 18.900,00 exactos sí tienen
  # derecho (ADR 003 §1.2): 15 % × 1.000,00 = 150,00.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Individual_U:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $22,450.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Individual_U_Mas:
  # Art. 10.1: 18.900,01 ya supera la cuantía y la deducción es 0,00 aunque la donación sea de
  # 1.000,00 euros.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Individual_U_Mas:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $22,450.01
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

## Art. 10.1 en tributación conjunta: 31.500 euros

```catala
#[test]
declaration scope Test_W2CL13_Fundaciones_Conjunta_U_Menos:
  # Art. 10.1: 31.499,99 en tributación conjunta quedan por debajo del umbral de la letra e):
  # 15 % × 1.000,00 = 150,00.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction
scope Test_W2CL13_Fundaciones_Conjunta_U_Menos:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $35,049.99
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Joint
  assertion result.foundation_donation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL13_Fundaciones_Conjunta_U:
  # Art. 10.1: 31.500,00 exactos no superan la cuantía de la tributación conjunta y la deducción se
  # aplica.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction
scope Test_W2CL13_Fundaciones_Conjunta_U:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $35,050.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Joint
  assertion result.foundation_donation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL13_Fundaciones_Conjunta_U_Mas:
  # Art. 10.1: 31.500,01 superan la cuantía de la tributación conjunta y la deducción es 0,00.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction
scope Test_W2CL13_Fundaciones_Conjunta_U_Mas:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $35,050.01
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Joint
  assertion result.foundation_donation_deduction = $0.00
```

## La modalidad de tributación elige el umbral

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Individual_Base_Del_Umbral_Conjunto:
  # Art. 10.1: la misma base de 31.500,00 euros que en conjunta tiene derecho, en individual supera
  # los 18.900 y no da deducción: el umbral lo elige la modalidad de tributación, no la cuantía.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Individual_Base_Del_Umbral_Conjunto:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $35,050.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Conjunta_Base_Del_Umbral_Individual:
  # Art. 10.1: 18.900,00 euros en tributación conjunta quedan muy por debajo de los 31.500 y la
  # deducción se aplica.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Conjunta_Base_Del_Umbral_Individual:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $22,450.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Joint
  assertion result.natural_space_donation_deduction = $150.00
```

## El mínimo personal y familiar se resta de la base imponible total

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Minimo_Alto_Reduce_La_Base:
  # Art. 10.1 y art. 10.2.h): 30.000,00 + 0,00 − 20.000,00 = 10.000,00, por debajo del umbral
  # individual aunque la base general sola lo supere: el mínimo personal y familiar se resta.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Minimo_Alto_Reduce_La_Base:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

## El 15 % del párrafo primero del art. 9

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Quince_Por_Ciento_Base_Diez:
  # Art. 9: 15 % × 10,00 = 1,50 euros. Fija el tipo, no el 20 % ni el 25 % de otras comunidades.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Quince_Por_Ciento_Base_Diez:
  definition result.donated_amounts equals $10.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $1.50
```

```catala
#[test]
declaration scope Test_W2CL13_Fundaciones_Quince_Por_Ciento_Redondeo_Al_Centimo:
  # Art. 9: 15 % × 33,33 = 4,9995 euros. La cadena se arrastra en `decimal` y se convierte a `money`
  # una sola vez (ADR 003 §3.d.1), de modo que el resultado es 5,00 y no 4,99.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction
scope Test_W2CL13_Fundaciones_Quince_Por_Ciento_Redondeo_Al_Centimo:
  definition result.donated_amounts equals $33.33
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.foundation_donation_deduction = $5.00
```

## Base de la deducción en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Base_Cero:
  # Art. 9: sin cantidad donada no hay nada que deducir.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Base_Cero:
  definition result.donated_amounts equals $0
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Base_Un_Centimo:
  # Art. 9: el 15 % de un céntimo son 0,0015 euros, que no llega al céntimo; la deducción es 0,00.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Base_Un_Centimo:
  definition result.donated_amounts equals $0.01
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

## Clase `negative_money`

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Donacion_Negativa:
  # Art. 9 y ADR 003 §4.1: una donación negativa es un dato fuera de dominio del llamador y no puede
  # producir una minoración negativa; la deducción se acota en 0,00.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Donacion_Negativa:
  definition result.donated_amounts equals -$1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL13_Fundaciones_Donacion_Negativa:
  # Art. 9.e) y ADR 003 §4.1: mismo suelo en la letra e).
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction
scope Test_W2CL13_Fundaciones_Donacion_Negativa:
  definition result.donated_amounts equals -$1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.foundation_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL13_Investigacion_Donacion_Negativa:
  # Art. 9.f) y ADR 003 §4.1: mismo suelo en la letra f), que no tiene límite de renta.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonResearchDonationDeduction
scope Test_W2CL13_Investigacion_Donacion_Negativa:
  definition result.donated_amounts equals -$1,000.00
  definition result.donation_requirements_met equals true
  assertion result.research_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Base_Imponible_Negativa:
  # Art. 10.1 y ADR 003 §4.1: una base imponible general negativa (−20.000,00 + 1.000,00 − 5.550,00 =
  # −24.550,00) se conserva con su signo, de modo que el límite se cumple con holgura y la deducción
  # es el 15 % de la donación.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Base_Imponible_Negativa:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

## Sin justificación documental no hay deducción (art. 10.4.b)

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Sin_Justificacion_Documental:
  # Art. 10.4.b) y art. 9.d): con el límite de renta cumplido pero sin la justificación documental de
  # la Ley 49/2002 la deducción es 0,00. Es la regla general con `label` y el derecho la `exception`.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Sin_Justificacion_Documental:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL13_Fundaciones_Sin_Justificacion_Documental:
  # Art. 10.4.b), que nombra la letra e) expresamente: sin justificación documental, 0,00.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction
scope Test_W2CL13_Fundaciones_Sin_Justificacion_Documental:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals false
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.foundation_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL13_Investigacion_Sin_Justificacion_Documental:
  # Art. 9.f): sin los requisitos acreditados de la letra, 0,00.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonResearchDonationDeduction
scope Test_W2CL13_Investigacion_Sin_Justificacion_Documental:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals false
  assertion result.research_donation_deduction = $0.00
```

## La letra f) no está sujeta al límite de renta (art. 10.1)

```catala
#[test]
declaration scope Test_W2CL13_Investigacion_Sin_Limite_De_Renta:
  # Art. 10.1: «salvo […] artículo 9 [letras f) y g)]». El `scope` de la letra f) no recibe bases ni
  # mínimo personal y familiar, de modo que la deducción es el 15 % de la donación con cualquier
  # renta: 15 % × 1.000,00 = 150,00 donde las letras d) y e) darían 0,00 por encima del umbral.
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonResearchDonationDeduction
scope Test_W2CL13_Investigacion_Sin_Limite_De_Renta:
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  assertion result.research_donation_deduction = $150.00
```

## Art. 10.1 — las cuantías del umbral con la base en una sola casilla

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Individual_18899_99_Una_Casilla:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Individual_18899_99_Una_Casilla:
  # Art. 10.1: la base imponible total menos el mínimo, con el importe entero en la base general y
  # el mínimo a cero, son $18,899.99, un céntimo por debajo del umbral de la renta individual, de
  # modo que la deducción se aplica: 15 % × 1.000,00 = 150,00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Individual_18900_00_Una_Casilla:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Individual_18900_00_Una_Casilla:
  # Art. 10.1: $18,900.00 exactos no «superan» la cuantía de la renta individual (ADR 003 §1.2) y
  # la deducción es el 15 % de la donación, 150,00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL13_Espacios_Individual_18900_01_Una_Casilla:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonNaturalSpaceDonationDeduction
scope Test_W2CL13_Espacios_Individual_18900_01_Una_Casilla:
  # Art. 10.1: $18,900.01 ya supera la cuantía y la deducción es 0,00 aunque la donación sea de
  # 1.000,00 euros.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.natural_space_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL13_Fundaciones_Conjunta_31499_99_Una_Casilla:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction
scope Test_W2CL13_Fundaciones_Conjunta_31499_99_Una_Casilla:
  # Art. 10.1: $31,499.99 en tributación conjunta quedan por debajo del umbral de la letra e) y la
  # deducción es el 15 % de 1.000,00, es decir 150,00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $31,499.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.foundation_donation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL13_Fundaciones_Conjunta_31500_00_Una_Casilla:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction
scope Test_W2CL13_Fundaciones_Conjunta_31500_00_Una_Casilla:
  # Art. 10.1: $31,500.00 exactos no superan la cuantía de la tributación conjunta y la deducción
  # se aplica: 150,00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $31,500.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.foundation_donation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL13_Fundaciones_Conjunta_31500_01_Una_Casilla:
  output result scope CastileAndLeon_donations_deductions.CastileAndLeonFoundationDonationDeduction
scope Test_W2CL13_Fundaciones_Conjunta_31500_01_Una_Casilla:
  # Art. 10.1: $31,500.01 superan la cuantía de la tributación conjunta y la deducción es 0,00.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $31,500.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.foundation_donation_deduction = $0.00
```
