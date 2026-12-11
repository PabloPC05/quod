> Using Catalonia_angel_investor_deduction

# Tests de frontera — W2-CT-10. Deducción en concepto de inversión por un ángel inversor (art. 612-9)

El único umbral en dinero del ticket es el importe máximo de 12.000 euros de los apartados 1 y 4, y se
prueba en `u-0.01`, `u` y `u+0.01` sobre las dos ramas del porcentaje: 30.000,00 euros invertidos llevan
el 40 por ciento de 612-9.1 justo al límite y 24.000,00 euros llevan el 50 por ciento de 612-9.4 justo al
límite. El tope corta el importe por arriba, de modo que su `u+0.01` no es alcanzable como resultado: se
prueba sobre el producto sin tope, que el límite devuelve al importe legal. Las cantidades invertidas se
prueban en `$0` y `$0.01`.

Los dos porcentajes del texto —el 40 por ciento del apartado 1 y el 50 por ciento del apartado 4— no son
umbrales que decidan entre dos ramas del cálculo, sino el tipo que se aplica a la base: se prueban en su
valor exacto con una base pequeña y en el céntimo del redondeo único (400,012 → 400,01 y 500,015 →
500,02), y su frontera como umbral es la del importe máximo que producen. Los otros tres umbrales del
ticket **no se pueden ejercitar con este contrato**: el 35 por ciento de participación de la letra a), el
«millón de euros» de facturación de la letra b) sexto y los «tres años» de las letras b) quinto, e) y f)
son hechos acreditados del llamador, porque la `catala-metadata` congelada no recibe el porcentaje
poseído, ni el volumen de facturación, ni fechas de constitución ni de mantenimiento (nota 4 del módulo
y ADR 003 §4.2 y §4.4). La cobertura de esos tres umbrales es la de la precondición documentada, que el
Backlog declara para los tests del Oracle.

La clase de entrada del ticket es `negative_money`: una cantidad invertida negativa —dato fuera de
dominio— no puede dejar una deducción negativa, y el suelo en `$0` del ADR 003 §4.1 se prueba con las dos
ramas del porcentaje.

Los importes esperados están calculados a mano desde el art. 612-9.1 y 612-9.4 del Decreto Legislativo
1/2024, sin ejecutar el módulo: `min(40 % —o 50 %— × cantidades invertidas; 12.000)`, el porcentaje
arrastrado en `decimal` y una sola conversión a `money` (ADR 003 §3.d.1).

## Cantidad invertida cero y de un céntimo

```catala
#[test]
declaration scope Test_W2CT10_Inversion_Cero:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Inversion_Cero:
  definition result.investment_amount equals $0
  definition result.university_or_research_created_or_participated_company equals false
  # Sin cantidades invertidas no hay deducción en ninguna de las dos ramas del porcentaje.
  assertion result.angel_investor_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT10_Inversion_Cero_Rama_Universitaria:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Inversion_Cero_Rama_Universitaria:
  definition result.investment_amount equals $0
  definition result.university_or_research_created_or_participated_company equals true
  # El 50 por ciento de cero es cero: el origen universitario de la sociedad no crea una deducción.
  assertion result.angel_investor_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT10_Inversion_Un_Centimo:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Inversion_Un_Centimo:
  definition result.investment_amount equals $0.01
  definition result.university_or_research_created_or_participated_company equals false
  # El 40 por ciento de un céntimo son 0,004 euros: no llega al céntimo y la deducción es cero.
  assertion result.angel_investor_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT10_Inversion_Un_Centimo_Rama_Universitaria:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Inversion_Un_Centimo_Rama_Universitaria:
  definition result.investment_amount equals $0.01
  definition result.university_or_research_created_or_participated_company equals true
  # El 50 por ciento de un céntimo son 0,005 euros y el redondeo al céntimo más próximo, mitad al alza,
  # los lleva a 0,01: es el punto `$0.01` del importe mínimo distinto de cero (ADR 003 §3.d.1).
  assertion result.angel_investor_deduction = $0.01
```

## Art. 612-9.1: el 40 por ciento

```catala
#[test]
declaration scope Test_W2CT10_Porcentaje_Cuarenta:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Porcentaje_Cuarenta:
  definition result.investment_amount equals $1,000.00
  definition result.university_or_research_created_or_participated_company equals false
  # Art. 612-9.1: «una deducción del 40 % de las cantidades invertidas»: 40 % de 1.000,00 = 400,00.
  assertion result.angel_investor_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CT10_Porcentaje_Cuarenta_Mas_Universitaria:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Porcentaje_Cuarenta_Mas_Universitaria:
  definition result.investment_amount equals $1,000.00
  definition result.university_or_research_created_or_participated_company equals true
  # La misma base con el supuesto del apartado 4: el 50 por ciento de 1.000,00 son 500,00. El
  # apartado 4 sustituye el porcentaje, no lo suma (nota 1 del módulo).
  assertion result.angel_investor_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CT10_Redondeo_Unico_Cuarenta:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Redondeo_Unico_Cuarenta:
  definition result.investment_amount equals $1,000.03
  definition result.university_or_research_created_or_participated_company equals false
  # El 40 por ciento de 1.000,03 son 400,012, que se redondea una sola vez a 400,01 (ADR 003
  # §3.c.1 y §3.d.1): redondear la base antes de aplicar el porcentaje daría 400,00.
  assertion result.angel_investor_deduction = $400.01
```

```catala
#[test]
declaration scope Test_W2CT10_Redondeo_Unico_Cincuenta:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Redondeo_Unico_Cincuenta:
  definition result.investment_amount equals $1,000.03
  definition result.university_or_research_created_or_participated_company equals true
  # El 50 por ciento de 1.000,03 son 500,015 y el céntimo más próximo, mitad al alza, es 500,02.
  assertion result.angel_investor_deduction = $500.02
```

## Art. 612-9.1: importe máximo de 12.000 euros con el 40 por ciento

```catala
#[test]
declaration scope Test_W2CT10_Maximo_Doce_Mil_U_Menos_Cuarenta:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Maximo_Doce_Mil_U_Menos_Cuarenta:
  definition result.investment_amount equals $29,999.97
  definition result.university_or_research_created_or_participated_company equals false
  # u-0.01: el 40 por ciento de 29.999,97 son 11.999,988, que es 11.999,99, un céntimo por debajo
  # del importe máximo del apartado 1.
  assertion result.angel_investor_deduction = $11,999.99
```

```catala
#[test]
declaration scope Test_W2CT10_Maximo_Doce_Mil_U_Cuarenta:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Maximo_Doce_Mil_U_Cuarenta:
  definition result.investment_amount equals $30,000.00
  definition result.university_or_research_created_or_participated_company equals false
  # u: el 40 por ciento de 30.000,00 son exactamente los 12.000 euros del apartado 1.
  assertion result.angel_investor_deduction = $12,000.00
```

```catala
#[test]
declaration scope Test_W2CT10_Maximo_Doce_Mil_U_Mas_Cuarenta:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Maximo_Doce_Mil_U_Mas_Cuarenta:
  definition result.investment_amount equals $30,000.03
  definition result.university_or_research_created_or_participated_company equals false
  # u+0.01: el 40 por ciento de 30.000,03 son 12.000,012, es decir $12,000.01 sin tope, y el importe
  # máximo del apartado 1 los devuelve a 12.000,00. El punto u+0.01 de un tope no es alcanzable como
  # resultado.
  assertion result.angel_investor_deduction = $12,000.00
```

## Art. 612-9.4: importe máximo de 12.000 euros con el 50 por ciento

```catala
#[test]
declaration scope Test_W2CT10_Maximo_Doce_Mil_U_Menos_Cincuenta:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Maximo_Doce_Mil_U_Menos_Cincuenta:
  definition result.investment_amount equals $23,999.98
  definition result.university_or_research_created_or_participated_company equals true
  # u-0.01: el 50 por ciento de 23.999,98 son 11.999,99, un céntimo por debajo del límite que el
  # apartado 4 repite.
  assertion result.angel_investor_deduction = $11,999.99
```

```catala
#[test]
declaration scope Test_W2CT10_Maximo_Doce_Mil_U_Cincuenta:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Maximo_Doce_Mil_U_Cincuenta:
  definition result.investment_amount equals $24,000.00
  definition result.university_or_research_created_or_participated_company equals true
  # u: el 50 por ciento de 24.000,00 son exactamente los 12.000 euros del apartado 4.
  assertion result.angel_investor_deduction = $12,000.00
```

```catala
#[test]
declaration scope Test_W2CT10_Maximo_Doce_Mil_U_Mas_Cincuenta:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Maximo_Doce_Mil_U_Mas_Cincuenta:
  definition result.investment_amount equals $24,000.02
  definition result.university_or_research_created_or_participated_company equals true
  # u+0.01: el 50 por ciento de 24.000,02 son $12,000.01 sin tope y el límite del apartado 4 los
  # devuelve a 12.000,00.
  assertion result.angel_investor_deduction = $12,000.00
```

## Caso de control del tope único (nota 1)

```catala
#[test]
declaration scope Test_W2CT10_Tope_Unico_Caso_De_Control:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Tope_Unico_Caso_De_Control:
  definition result.investment_amount equals $30,000.00
  definition result.university_or_research_created_or_participated_company equals true
  # Caso de control del tope único: el apartado 4 cambia el porcentaje y repite el mismo límite de
  # 12.000 euros, así que la deducción es min(50 % × 30.000,00; 12.000) = 12.000,00 y no los 20.000,00
  # que darían dos topes independientes —un 40 por ciento acotado más un 50 por ciento acotado—
  # (nota 1 del módulo; el ADR 005 §1 no aplica aquí porque el texto catalán no fija dos límites
  # distintos).
  assertion result.angel_investor_deduction = $12,000.00
```

## Cantidades invertidas negativas y suelo en `$0`

```catala
#[test]
declaration scope Test_W2CT10_Inversion_Negativa_Cuarenta:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Inversion_Negativa_Cuarenta:
  definition result.investment_amount equals -$1,234.56
  definition result.university_or_research_created_or_participated_company equals false
  # Una cantidad invertida negativa —dato fuera de dominio del llamador— no puede producir una
  # deducción negativa que sume a la cuota: la salida se acota en $0 (nota 6 y ADR 003 §4.1).
  assertion result.angel_investor_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT10_Inversion_Negativa_Cincuenta:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Inversion_Negativa_Cincuenta:
  definition result.investment_amount equals -$1,234.56
  definition result.university_or_research_created_or_participated_company equals true
  # El suelo en $0 cubre también la rama del 50 por ciento del apartado 4: 50 % de -1.234,56 son
  # -617,28 y la deducción es 0,00 (ADR 003 §4.1).
  assertion result.angel_investor_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT10_Inversion_Grande_Sin_Redondeo_Previo:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction
scope Test_W2CT10_Inversion_Grande_Sin_Redondeo_Previo:
  definition result.investment_amount equals $100,000.00
  definition result.university_or_research_created_or_participated_company equals true
  # Muy por encima del umbral, el tope sigue devolviendo el importe legal exacto y no su producto:
  # 50 % de 100.000,00 son 50.000,00 y la deducción es el máximo de 12.000,00.
  assertion result.angel_investor_deduction = $12,000.00
```
