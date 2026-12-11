> Using Extremadura_business_investment_deduction

# Tests de frontera — W2-EX-08. Deducción por inversión en la adquisición de acciones y participaciones sociales

El art. 11.1 fija un producto único del 20 % sobre las cantidades invertidas y un límite de 4.000
euros anuales. El tope corta el importe por arriba, de modo que se prueba en `u-0.01`, `u` y
`u+0.01` sobre la base invertida: 19.999,95 (20 % = 3.999,99), 20.000,00 (20 % = 4.000,00) y
20.000,05 (20 % = 4.000,01, que el límite devuelve a 4.000,00). La base se prueba además en `$0` y
`$0.01`.

La clase de entrada del ticket, `negative_money`, se cubre con una cantidad invertida negativa: el
suelo en `$0` del ADR 003 §4.1 no puede dejar una deducción negativa.

Los requisitos del art. 11.2 —el 40 % de participación, los tres años de mantenimiento, la ausencia
de funciones ejecutivas y de dirección, el domicilio y la actividad económica en Extremadura con la
plantilla exigida y la escritura pública— no se comparan en el módulo: viajan dentro del hecho
acreditado `requirements_met` (ADR 003 §4.2 y §4.4), y por eso se prueban con las dos ramas del
booleano y no con importes ni fechas.

Los importes esperados están calculados a mano desde el art. 11 de la Ley 6/2017 (texto consolidado
de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md`), sin ejecutar el módulo:
`min(20 % × cantidad invertida; 4.000)`, con la cadena en `decimal` y un solo redondeo al céntimo
(ADR 003 §3.d.1).

## Art. 11.1: base cero y base de un céntimo

```catala
#[test]
declaration scope Test_W2EX08_Base_Cero_Sin_Deduccion:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_W2EX08_Base_Cero_Sin_Deduccion:
  definition result.investment_amounts equals $0
  definition result.requirements_met equals true
  # Sin cantidades invertidas no hay deducción.
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX08_Base_De_Un_Centimo_Sin_Deduccion:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_W2EX08_Base_De_Un_Centimo_Sin_Deduccion:
  definition result.investment_amounts equals $0.01
  definition result.requirements_met equals true
  # El 20 % de un céntimo son 0,002 euros: el redondeo único a `money` deja la deducción en cero.
  assertion result.company_investment_deduction = $0.00
```

## Art. 11.1, párrafo segundo: tope de 4.000 euros anuales

```catala
#[test]
declaration scope Test_W2EX08_Tope_Cuatro_Mil_U_Menos:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_W2EX08_Tope_Cuatro_Mil_U_Menos:
  definition result.investment_amounts equals $19,999.95
  definition result.requirements_met equals true
  # u-0.01: el 20 % de 19.999,95 son 3.999,99, un céntimo por debajo del límite.
  assertion result.company_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_W2EX08_Tope_Cuatro_Mil_U:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_W2EX08_Tope_Cuatro_Mil_U:
  definition result.investment_amounts equals $20,000.00
  definition result.requirements_met equals true
  # u: el 20 % de 20.000 son exactamente los 4.000 euros del límite.
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2EX08_Tope_Cuatro_Mil_U_Mas:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_W2EX08_Tope_Cuatro_Mil_U_Mas:
  definition result.investment_amounts equals $20,000.05
  definition result.requirements_met equals true
  # u+0.01: el 20 % de 20.000,05 son 4.000,01 sin tope y el límite los devuelve a 4.000,00.
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2EX08_Tope_Cuatro_Mil_Base_Alta:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_W2EX08_Tope_Cuatro_Mil_Base_Alta:
  definition result.investment_amounts equals $30,000.00
  definition result.requirements_met equals true
  # El 20 % de 30.000 son 6.000: el límite anual deja la deducción en 4.000 euros.
  assertion result.company_investment_deduction = $4,000.00
```

## Redondeo único del producto

```catala
#[test]
declaration scope Test_W2EX08_Redondeo_Unico_Fraccion_De_Centimo:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_W2EX08_Redondeo_Unico_Fraccion_De_Centimo:
  definition result.investment_amounts equals $1,000.03
  definition result.requirements_met equals true
  # El 20 % de 1.000,03 son 200,006: la cadena se arrastra en `decimal` y se convierte a `money`
  # una sola vez, 200,01 (ADR 003 §3.d.1).
  assertion result.company_investment_deduction = $200.01
```

```catala
#[test]
declaration scope Test_W2EX08_Redondeo_Unico_Fraccion_De_Centimo_Alta:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_W2EX08_Redondeo_Unico_Fraccion_De_Centimo_Alta:
  definition result.investment_amounts equals $1,000.09
  definition result.requirements_met equals true
  # El 20 % de 1.000,09 son 200,018: la única conversión a `money` deja 200,02 y no 200,01, que es
  # lo que daría un truncamiento (ADR 003 §3.d.1).
  assertion result.company_investment_deduction = $200.02
```

## Cantidad invertida negativa: suelo en `$0`

```catala
#[test]
declaration scope Test_W2EX08_Base_Negativa_Suelo_Cero:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_W2EX08_Base_Negativa_Suelo_Cero:
  definition result.investment_amounts equals -$1,234.56
  definition result.requirements_met equals true
  # Una cantidad invertida negativa, fuera de dominio del llamador, no puede producir una deducción
  # negativa: el importe se acota en $0 (ADR 003 §4.1).
  assertion result.company_investment_deduction = $0.00
```

## Art. 11.2: requisitos acreditados

```catala
#[test]
declaration scope Test_W2EX08_Requisitos_No_Cumplidos:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_W2EX08_Requisitos_No_Cumplidos:
  definition result.investment_amounts equals $20,000.00
  # «Para la aplicación de la deducción deberán cumplirse los siguientes requisitos»: sin el hecho
  # acreditado del art. 11.2 —aquí, un porcentaje de participación superior al 40 % o una
  # participación que no se mantiene tres años— no hay deducción.
  definition result.requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX08_Requisitos_Cumplidos:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_W2EX08_Requisitos_Cumplidos:
  definition result.investment_amounts equals $10,000.00
  definition result.requirements_met equals true
  # Con los requisitos acreditados y una base muy por debajo del tope, la deducción es el 20 %:
  # 2.000,00 euros.
  assertion result.company_investment_deduction = $2,000.00
```
