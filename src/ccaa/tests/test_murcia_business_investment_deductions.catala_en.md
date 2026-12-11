> Using Murcia_business_investment_deductions

# Tests de frontera — W2-MU-09. Deducciones por inversión en entidades nuevas, en el segmento de empresas en expansión y en entidades de economía social (arts. 1.Seis, 1.Siete y 1.Veinticuatro)

Los dos topes en dinero del ticket se prueban en `u-0.01`, `u` y `u+0.01`: los 4.000 euros del
art. 1.Seis.1 (y del art. 1.Veinticuatro.1, que repite la misma cuantía) y los 10.000 euros del
art. 1.Siete.1. Los dos cortan la deducción por arriba, de modo que su `u+0.01` no es alcanzable
como resultado: se prueba sobre la cantidad invertida que da un céntimo más sin tope y el límite
devuelve el importe legal. Las cantidades invertidas de cada `scope` se prueban en `$0` y en
`$0.01`.

El tercer umbral del ticket, el 20 por 100, es el coeficiente de los tres preceptos y no un importe:
no tiene `u±0.01` en euros, así que se prueba en los dos extremos del céntimo de la cadena —una
cantidad invertida que no llega al céntimo de deducción (`$0.02` → `$0.00`) y otra que sí (`$0.03` →
`$0.01`)— y con un producto exacto en cada `scope`.

La clase de entrada del ticket, `negative_money`, se cubre con las tres cantidades invertidas en
importe negativo: el suelo en `$0` del ADR 003 §4.1 no puede dejar una deducción negativa. Los
requisitos que la ley describe con hechos —participación máxima del 40, del 10 y del 40 por 100,
domicilio en Murcia, plantilla, escritura pública, permanencia de tres, dos y cinco años y
comunicación previa— no se comparan en el módulo: viajan dentro del hecho acreditado
`requirements_met` (ADR 003 §4.2 y §4.4) y por eso se prueban con las dos ramas del booleano.

Los importes esperados están calculados a mano desde los tres preceptos, sin ejecutar el módulo:
`min(20 % × cantidad invertida; tope)`, con el 20 % arrastrado en `decimal` y una única conversión
al céntimo (ADR 003 §3.d.1).

## Cantidad cero y cantidad de un céntimo

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Cero_Sin_Deduccion:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Cero_Sin_Deduccion:
  definition result.investment_amount equals $0
  definition result.requirements_met equals true
  # Sin cantidades invertidas el 20 por 100 del art. 1.Seis.1 es cero.
  assertion result.new_entity_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Un_Centimo_Sin_Deduccion:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Un_Centimo_Sin_Deduccion:
  definition result.investment_amount equals $0.01
  definition result.requirements_met equals true
  # El 20 % de un céntimo son 0,002 euros: no llega al céntimo y la deducción es cero.
  assertion result.new_entity_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU09_Mab_Cero_Sin_Deduccion:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_W2MU09_Mab_Cero_Sin_Deduccion:
  definition result.investment_amount equals $0
  definition result.requirements_met equals true
  # Sin cantidades invertidas el 20 por 100 del art. 1.Siete.1 es cero.
  assertion result.mab_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU09_Mab_Un_Centimo_Sin_Deduccion:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_W2MU09_Mab_Un_Centimo_Sin_Deduccion:
  definition result.investment_amount equals $0.01
  definition result.requirements_met equals true
  # El 20 % de un céntimo son 0,002 euros y no alcanza el céntimo de deducción.
  assertion result.mab_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU09_Economia_Social_Cero_Sin_Deduccion:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_W2MU09_Economia_Social_Cero_Sin_Deduccion:
  definition result.investment_amount equals $0
  definition result.requirements_met equals true
  # Sin aportaciones el 20 por 100 del art. 1.Veinticuatro.1 es cero.
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU09_Economia_Social_Un_Centimo_Sin_Deduccion:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_W2MU09_Economia_Social_Un_Centimo_Sin_Deduccion:
  definition result.investment_amount equals $0.01
  definition result.requirements_met equals true
  # El 20 % de un céntimo son 0,002 euros y no alcanza el céntimo de deducción.
  assertion result.social_economy_investment_deduction = $0.00
```

## El 20 por 100 de los tres preceptos, en el céntimo

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Veinte_Por_Ciento_Bajo_El_Centimo:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Veinte_Por_Ciento_Bajo_El_Centimo:
  definition result.investment_amount equals $0.02
  definition result.requirements_met equals true
  # 20 % de 0,02 son 0,004 euros: por debajo del medio céntimo y la deducción es cero.
  assertion result.new_entity_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Veinte_Por_Ciento_Alcanza_El_Centimo:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Veinte_Por_Ciento_Alcanza_El_Centimo:
  definition result.investment_amount equals $0.03
  definition result.requirements_met equals true
  # 20 % de 0,03 son 0,006 euros: el primer céntimo de deducción del art. 1.Seis.1.
  assertion result.new_entity_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Veinte_Por_Ciento_Producto_Exacto:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Veinte_Por_Ciento_Producto_Exacto:
  definition result.investment_amount equals $1,000.00
  definition result.requirements_met equals true
  # El 20 % de 1.000,00 son 200,00 euros, muy por debajo del tope del art. 1.Seis.1.
  assertion result.new_entity_investment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU09_Mab_Veinte_Por_Ciento_Producto_Exacto:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_W2MU09_Mab_Veinte_Por_Ciento_Producto_Exacto:
  definition result.investment_amount equals $5,000.00
  definition result.requirements_met equals true
  # El 20 % de 5.000,00 son 1.000,00 euros, muy por debajo del tope del art. 1.Siete.1.
  assertion result.mab_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2MU09_Economia_Social_Veinte_Por_Ciento_Producto_Exacto:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_W2MU09_Economia_Social_Veinte_Por_Ciento_Producto_Exacto:
  definition result.investment_amount equals $2,500.00
  definition result.requirements_met equals true
  # El 20 por 100 de 2.500,00 son 500,00 euros, por debajo del tope del art. 1.Veinticuatro.1.
  assertion result.social_economy_investment_deduction = $500.00
```

## Art. 1.Seis.1: tope de 4.000 euros

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Tope_Cuatro_Mil_U_Menos:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Tope_Cuatro_Mil_U_Menos:
  definition result.investment_amount equals $19,999.95
  definition result.requirements_met equals true
  # u-0.01: el 20 % de 19.999,95 son 3.999,99, un céntimo por debajo del límite del art. 1.Seis.1.
  assertion result.new_entity_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Tope_Cuatro_Mil_U:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Tope_Cuatro_Mil_U:
  definition result.investment_amount equals $20,000.00
  definition result.requirements_met equals true
  # u: el 20 % de 20.000,00 son exactamente los 4.000 euros del art. 1.Seis.1.
  assertion result.new_entity_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Tope_Cuatro_Mil_U_Mas:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Tope_Cuatro_Mil_U_Mas:
  definition result.investment_amount equals $20,000.05
  definition result.requirements_met equals true
  # u+0.01: el 20 % de 20.000,05 son 4.000,01 sin tope y el límite del art. 1.Seis.1 devuelve el
  # importe a 4.000,00. El punto u+0.01 de un tope no es alcanzable como resultado.
  assertion result.new_entity_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Frontera_Tope_Cuatro_Mil_U_Mas:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Frontera_Tope_Cuatro_Mil_U_Mas:
  definition result.investment_amount equals $30,000.00
  definition result.requirements_met equals true
  # El 20 por 100 de 30.000,00 son 6.000,00 y el límite de 4.000 euros del art. 1.Seis.1 los
  # deja en el importe legal: la deducción no alcanza nunca el céntimo siguiente al tope,
  # 4.000,01 euros.
  assertion result.new_entity_investment_deduction < $4,000.01
  assertion result.new_entity_investment_deduction = $4,000.00
```

## Art. 1.Siete.1: tope de 10.000 euros

```catala
#[test]
declaration scope Test_W2MU09_Mab_Tope_Diez_Mil_U_Menos:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_W2MU09_Mab_Tope_Diez_Mil_U_Menos:
  definition result.investment_amount equals $49,999.95
  definition result.requirements_met equals true
  # u-0.01: el 20 % de 49.999,95 son 9.999,99, un céntimo por debajo del límite del art. 1.Siete.1.
  assertion result.mab_investment_deduction = $9,999.99
```

```catala
#[test]
declaration scope Test_W2MU09_Mab_Tope_Diez_Mil_U:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_W2MU09_Mab_Tope_Diez_Mil_U:
  definition result.investment_amount equals $50,000.00
  definition result.requirements_met equals true
  # u: el 20 % de 50.000,00 son exactamente los 10.000 euros del art. 1.Siete.1.
  assertion result.mab_investment_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2MU09_Mab_Tope_Diez_Mil_U_Mas:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_W2MU09_Mab_Tope_Diez_Mil_U_Mas:
  definition result.investment_amount equals $50,000.05
  definition result.requirements_met equals true
  # u+0.01: el 20 % de 50.000,05 son 10.000,01 sin tope y el límite del art. 1.Siete.1 devuelve el
  # importe a 10.000,00.
  assertion result.mab_investment_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2MU09_Mab_Frontera_Tope_Diez_Mil_U_Mas:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_W2MU09_Mab_Frontera_Tope_Diez_Mil_U_Mas:
  definition result.investment_amount equals $60,000.00
  definition result.requirements_met equals true
  # El 20 por 100 de 60.000,00 son 12.000,00 y el límite de 10.000 euros del art. 1.Siete.1 los
  # deja en el importe legal: la deducción no alcanza nunca el céntimo siguiente al tope,
  # 10.000,01 euros.
  assertion result.mab_investment_deduction < $10,000.01
  assertion result.mab_investment_deduction = $10,000.00
```

## Art. 1.Veinticuatro.1: tope de 4.000 euros

```catala
#[test]
declaration scope Test_W2MU09_Economia_Social_Tope_Cuatro_Mil_U_Menos:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_W2MU09_Economia_Social_Tope_Cuatro_Mil_U_Menos:
  definition result.investment_amount equals $19,999.95
  definition result.requirements_met equals true
  # u-0.01: el 20 % de 19.999,95 son 3.999,99, un céntimo por debajo del importe máximo del
  # art. 1.Veinticuatro.1.
  assertion result.social_economy_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_W2MU09_Economia_Social_Tope_Cuatro_Mil_U:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_W2MU09_Economia_Social_Tope_Cuatro_Mil_U:
  definition result.investment_amount equals $20,000.00
  definition result.requirements_met equals true
  # u: el 20 por 100 de 20.000,00 son exactamente los 4.000 euros del art. 1.Veinticuatro.1.
  assertion result.social_economy_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2MU09_Economia_Social_Tope_Cuatro_Mil_U_Mas:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_W2MU09_Economia_Social_Tope_Cuatro_Mil_U_Mas:
  definition result.investment_amount equals $20,000.05
  definition result.requirements_met equals true
  # u+0.01: el 20 % de 20.000,05 son 4.000,01 sin tope y el importe máximo del art. 1.Veinticuatro.1
  # los devuelve a 4.000,00.
  assertion result.social_economy_investment_deduction = $4,000.00
```

## Redondeo único al céntimo

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Redondeo_Baja:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Redondeo_Baja:
  definition result.investment_amount equals $1,234.56
  definition result.requirements_met equals true
  # El 20 % de 1.234,56 son 246,912 euros: una sola conversión al céntimo da 246,91.
  assertion result.new_entity_investment_deduction = $246.91
```

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Redondeo_Alza:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Redondeo_Alza:
  definition result.investment_amount equals $1,234.58
  definition result.requirements_met equals true
  # El 20 % de 1.234,58 son 246,916 euros: la misma conversión única da 246,92 (ADR 003 §3.d.1).
  assertion result.new_entity_investment_deduction = $246.92
```

## Cantidades invertidas negativas y suelo en `$0`

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Negativa_Suelo_Cero:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Negativa_Suelo_Cero:
  definition result.investment_amount equals -$1,234.56
  definition result.requirements_met equals true
  # Una cantidad invertida negativa —dato fuera de dominio del llamador— no puede producir una
  # deducción negativa: el importe se acota en $0 (ADR 003 §4.1).
  assertion result.new_entity_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU09_Mab_Negativa_Suelo_Cero:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_W2MU09_Mab_Negativa_Suelo_Cero:
  definition result.investment_amount equals -$1,234.56
  definition result.requirements_met equals true
  # El suelo en $0 del art. 1.Siete.1 vale también para la base del segmento de empresas en
  # expansión (ADR 003 §4.1).
  assertion result.mab_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU09_Economia_Social_Negativa_Suelo_Cero:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_W2MU09_Economia_Social_Negativa_Suelo_Cero:
  definition result.investment_amount equals -$1,234.56
  definition result.requirements_met equals true
  # Una aportación negativa no puede producir una deducción negativa (ADR 003 §4.1).
  assertion result.social_economy_investment_deduction = $0.00
```

## Requisitos acreditados por el llamador

```catala
#[test]
declaration scope Test_W2MU09_Nuevas_Requisitos_No_Cumplidos:
  output result scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
scope Test_W2MU09_Nuevas_Requisitos_No_Cumplidos:
  definition result.investment_amount equals $20,000.00
  # «siempre que se cumplan los siguientes requisitos» (art. 1.Seis.1): sin el hecho acreditado de
  # las letras a) a f) no hay deducción aunque la inversión alcance el tope.
  definition result.requirements_met equals false
  assertion result.new_entity_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU09_Mab_Requisitos_No_Cumplidos:
  output result scope Murcia_business_investment_deductions.MurciaMabInvestmentDeduction
scope Test_W2MU09_Mab_Requisitos_No_Cumplidos:
  definition result.investment_amount equals $50,000.00
  # Sin el hecho acreditado del art. 1.Siete.2 —participación no superior al 10 por 100,
  # mantenimiento de dos años, domicilio en Murcia, escritura pública y comunicación previa— la
  # deducción es cero.
  definition result.requirements_met equals false
  assertion result.mab_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU09_Economia_Social_Requisitos_No_Cumplidos:
  output result scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_W2MU09_Economia_Social_Requisitos_No_Cumplidos:
  definition result.investment_amount equals $20,000.00
  # Sin el hecho acreditado de los apartados 2 a 5 del art. 1.Veinticuatro no hay deducción.
  definition result.requirements_met equals false
  assertion result.social_economy_investment_deduction = $0.00
```

## Art. 1.Seis.3, 1.Siete.4 y 1.Veinticuatro.6: incompatibilidad resuelta por el llamador

```catala
#[test]
declaration scope Test_W2MU09_Incompatibilidad_No_Aplicada_Aporta_Cero:
  output nuevas scope Murcia_business_investment_deductions.MurciaNewEntityInvestmentDeduction
  output economia_social scope Murcia_business_investment_deductions.MurciaSocialEconomyInvestmentDeduction
scope Test_W2MU09_Incompatibilidad_No_Aplicada_Aporta_Cero:
  # La misma inversión de 20.000,00 euros en una entidad de economía social: el contribuyente aplica
  # la deducción del art. 1.Veinticuatro y aporta $0 a la del art. 1.Seis, que es la inversión que
  # declaran incompatibles el art. 1.Seis.3 y el art. 1.Veinticuatro.6 (ADR 004 §2).
  definition nuevas.investment_amount equals $0
  definition nuevas.requirements_met equals true
  definition economia_social.investment_amount equals $20,000.00
  definition economia_social.requirements_met equals true
  assertion nuevas.new_entity_investment_deduction = $0.00
  assertion economia_social.social_economy_investment_deduction = $4,000.00
```
