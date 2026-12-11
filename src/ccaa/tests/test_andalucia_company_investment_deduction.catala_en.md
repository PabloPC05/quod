> Using Andalucia_company_investment_deduction

# Tests de frontera — W2-AN-09. Deducción por inversión en la adquisición de acciones y participaciones sociales de constitución o ampliación de capital

Los dos topes del art. 20 —4.000 euros del apartado 2 sobre el 20 % de la base general y 12.000
euros del apartado 4 sobre el 50 % de la base universitaria— se prueban en `u-0.01`, `u` y `u+0.01`.
Los dos cortan el importe por arriba, de modo que su `u+0.01` no es alcanzable como resultado del
sumando: se prueba sobre el producto sin tope, que el límite devuelve al importe legal, y además con
una segunda base cuyo sumando sí deja ver el céntimo (nota 3 del módulo). Las dos bases se prueban en
`$0` y `$0.01`.

La clase de entrada del ticket, `negative_money`, se cubre con las dos bases en importe negativo: el
suelo en `$0` del ADR 003 §4.1 no puede dejar una deducción negativa. Los umbrales que no son
importes —el 40 por ciento del capital o de los derechos de voto del art. 20.3.a) y el mantenimiento
«un mínimo de tres años» del art. 20.3.b)— no se comparan en el módulo: viajan dentro del hecho
acreditado `requirements_met` (ADR 003 §4.2 y §4.4), y por eso se prueban con las dos ramas del
booleano y no con importes ni fechas.

Los importes esperados están calculados a mano desde el art. 20 de la Ley 5/2021, sin ejecutar el
módulo: `min(20 % × base general; 4.000) + min(50 % × base universitaria; 12.000)`, cada sumando
arrastrado en `decimal` y redondeado una sola vez al céntimo (ADR 003 §3.d.1 y ADR 005 §1).

## Base cero y base de un céntimo

```catala
#[test]
declaration scope Test_W2AN09_Bases_Cero_Sin_Deduccion:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Bases_Cero_Sin_Deduccion:
  definition result.general_investment_base equals $0
  definition result.university_or_research_center_investment_base equals $0
  definition result.requirements_met equals true
  # Sin cantidades invertidas no hay deducción: los dos sumandos valen cero.
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN09_Base_De_Un_Centimo_Sin_Deduccion:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Base_De_Un_Centimo_Sin_Deduccion:
  definition result.general_investment_base equals $0.01
  definition result.university_or_research_center_investment_base equals $0
  definition result.requirements_met equals true
  # El 20 % de un céntimo son 0,002 euros: no llega al céntimo y la deducción es cero.
  assertion result.company_investment_deduction = $0.00
```

## Art. 20.2 por el 20 % del apartado 1: tope de 4.000 euros

```catala
#[test]
declaration scope Test_W2AN09_Tope_Cuatro_Mil_U_Menos:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Tope_Cuatro_Mil_U_Menos:
  definition result.general_investment_base equals $19,999.95
  definition result.university_or_research_center_investment_base equals $0
  definition result.requirements_met equals true
  # u-0.01: el 20 % de 19.999,95 son 3.999,99, un céntimo por debajo del límite del apartado 2.
  assertion result.company_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_W2AN09_Tope_Cuatro_Mil_U:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Tope_Cuatro_Mil_U:
  definition result.general_investment_base equals $20,000.00
  definition result.university_or_research_center_investment_base equals $0
  definition result.requirements_met equals true
  # u: el 20 % de 20.000 son exactamente los 4.000 euros del apartado 2.
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2AN09_Tope_Cuatro_Mil_U_Mas:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Tope_Cuatro_Mil_U_Mas:
  definition result.general_investment_base equals $20,000.05
  definition result.university_or_research_center_investment_base equals $0
  definition result.requirements_met equals true
  # u+0.01: el 20 % de 20.000,05 son $4,000.01 sin tope y el límite del apartado 2 los devuelve a
  # 4.000,00. El punto u+0.01 de un tope no es alcanzable como resultado.
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2AN09_Tope_Cuatro_Mil_No_Capa_El_Total:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Tope_Cuatro_Mil_No_Capa_El_Total:
  definition result.general_investment_base equals $25,000.00
  definition result.university_or_research_center_investment_base equals $0.02
  # La base general agota su tope —el 20 % de 25.000 son 5.000, acotados en 4.000— y el sumando
  # universitario añade un céntimo: el total es $4,000.01 porque el tope de 4.000 euros es del
  # sumando general y no del total de la deducción (ADR 005 §1).
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.01
```

## Art. 20.4 por el 50 % de las sociedades universitarias: tope de 12.000 euros

```catala
#[test]
declaration scope Test_W2AN09_Tope_Doce_Mil_U_Menos:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Tope_Doce_Mil_U_Menos:
  definition result.general_investment_base equals $0
  definition result.university_or_research_center_investment_base equals $23,999.98
  definition result.requirements_met equals true
  # u-0.01: el 50 % de 23.999,98 son 11.999,99, un céntimo por debajo del límite del apartado 4.
  assertion result.company_investment_deduction = $11,999.99
```

```catala
#[test]
declaration scope Test_W2AN09_Tope_Doce_Mil_U:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Tope_Doce_Mil_U:
  definition result.general_investment_base equals $0
  definition result.university_or_research_center_investment_base equals $24,000.00
  definition result.requirements_met equals true
  # u: el 50 % de 24.000 son exactamente los 12.000 euros del apartado 4.
  assertion result.company_investment_deduction = $12,000.00
```

```catala
#[test]
declaration scope Test_W2AN09_Tope_Doce_Mil_U_Mas:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Tope_Doce_Mil_U_Mas:
  definition result.general_investment_base equals $0
  definition result.university_or_research_center_investment_base equals $24,000.02
  definition result.requirements_met equals true
  # u+0.01: el 50 % de 24.000,02 son $12,000.01 sin tope y el límite del apartado 4 los devuelve a
  # 12.000,00. El punto u+0.01 de un tope no es alcanzable como resultado.
  assertion result.company_investment_deduction = $12,000.00
```

## Caso de control del ADR 005 §1 y redondeo único

```catala
#[test]
declaration scope Test_W2AN09_Caso_De_Control_Dos_Topes_Independientes:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Caso_De_Control_Dos_Topes_Independientes:
  definition result.general_investment_base equals $30,000.00
  definition result.university_or_research_center_investment_base equals $30,000.00
  definition result.requirements_met equals true
  # Caso de control del ADR 005 §1: min(20 % × 30.000; 4.000) + min(50 % × 30.000; 12.000) =
  # 4.000,00 + 12.000,00 = 16.000,00 euros, no los 12.000,00 de la lectura con tope único.
  assertion result.company_investment_deduction = $16,000.00
```

```catala
#[test]
declaration scope Test_W2AN09_Redondeo_Unico_De_La_Suma:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Redondeo_Unico_De_La_Suma:
  definition result.general_investment_base equals $1,000.03
  definition result.university_or_research_center_investment_base equals $30.01
  definition result.requirements_met equals true
  # Los dos sumandos tienen fracción de céntimo: 20 % de 1.000,03 son 200,006 y 50 % de 30,01 son
  # 15,005. La suma exacta es 215,011 y se redondea una sola vez a 215,01; redondear cada sumando
  # antes de sumar daría 200,01 + 15,01 = 215,02 (ADR 003 §3.d.1 y ADR 005 §1).
  assertion result.company_investment_deduction = $215.01
```

## Bases negativas y suelo en `$0`

```catala
#[test]
declaration scope Test_W2AN09_Bases_Negativas_Suelo_Cero:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Bases_Negativas_Suelo_Cero:
  definition result.general_investment_base equals -$1,234.56
  definition result.university_or_research_center_investment_base equals -$1,234.56
  definition result.requirements_met equals true
  # Una cantidad invertida negativa —dato fuera de dominio del llamador— no puede producir una
  # deducción negativa: el importe se acota en $0 (ADR 003 §4.1).
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN09_Suelo_Despues_De_La_Suma:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Suelo_Despues_De_La_Suma:
  definition result.general_investment_base equals -$1,000.00
  definition result.university_or_research_center_investment_base equals $10,000.00
  definition result.requirements_met equals true
  # El suelo en $0 se aplica después de la suma, que es donde cierra la cadena el ADR 005 §1: el
  # sumando general es -200,00 y el universitario 5.000,00, de modo que la deducción es 4.800,00 y
  # no 5.000,00 (ADR 003 §4.1).
  assertion result.company_investment_deduction = $4,800.00
```

## Art. 20.3 y 20.4: requisitos acreditados

```catala
#[test]
declaration scope Test_W2AN09_Requisitos_No_Cumplidos_Base_General:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Requisitos_No_Cumplidos_Base_General:
  definition result.general_investment_base equals $20,000.00
  definition result.university_or_research_center_investment_base equals $0
  # «Para la aplicación de la deducción deberán cumplirse los siguientes requisitos»: sin el hecho
  # acreditado del apartado 3 —aquí, un porcentaje de participación superior al 40 por ciento o una
  # participación que no se mantiene tres años— no hay deducción.
  definition result.requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN09_Requisitos_No_Cumplidos_Base_Universitaria:
  output result scope Andalucia_company_investment_deduction.AndaluciaCompanyInvestmentDeduction
scope Test_W2AN09_Requisitos_No_Cumplidos_Base_Universitaria:
  definition result.general_investment_base equals $0
  definition result.university_or_research_center_investment_base equals $24,000.00
  # El apartado 4 exige «los mismos requisitos de los apartados anteriores», así que el hecho
  # acreditado cubre también la base del 50 por ciento: sin requisitos, la deducción es cero.
  definition result.requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```
