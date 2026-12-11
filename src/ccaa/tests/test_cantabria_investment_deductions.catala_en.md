> Using Cantabria_investment_deductions

# Tests de frontera — W2-CB-12. Deducción por inversión en acciones de nuevas entidades y deducciones
# por inversiones o donaciones a entidades de la Economía Social (arts. 2.6 y 2.12)

Los cuatro umbrales del ticket —el 15 % del art. 2.6.1 y el 20 %, el 50 % y el 25 % de las letras a),
b) y c) del art. 2.12— son porcentajes que el texto legal fija y que el contribuyente no elige: no
son entradas del `scope` y no tienen un lado de la frontera que probar. Lo que sí tiene frontera
ejecutable es el importe en el que cada porcentaje se topa con el límite legal, porque ahí el
resultado deja de crecer: el tope de 1.000 euros anuales del art. 2.6.2 y el tope conjunto de 3.000
euros del art. 2.12.2. Cada tope se prueba en los tres puntos de su frontera monetaria —el céntimo
anterior, el tope exacto y el céntimo que lo excede—, y cada porcentaje se prueba además en su base
nula y en un céntimo de base, que es donde el producto se queda en cero. Los dos importes cero
—`$0.00` y `$0.01`— se prueban en cada modalidad del art. 2.12, cuyas tres bases son independientes.

Los importes esperados están calculados a mano desde el texto de los dos artículos, sin ejecutar el
módulo. En el art. 2.6 el 15 % se compone sobre la cantidad invertida y el resultado se acota en el
tope; en el art. 2.12 los tres sumandos se acumulan y el tope se aplica una sola vez al total, no a
cada modalidad (ADR 003 §3.c.1 y §3.d.1).

La clase de entrada del ticket se cubre así: `negative_money`, con importes negativos en las cuatro
bases, que se acotan en `$0` por sumando y en el total (ADR 003 §4.1 y §4.4), de modo que una base
fuera de dominio no minora la deducción de las otras dos modalidades ni deja la cuota en negativo. El
ticket no declara `zero_divisor`, listas ni fechas, así que no hay más clases que cubrir.

## Artículo 2.6. Deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación

```catala
#[test]
declaration scope Test_W2CB12_1_Inversion_Nula:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_W2CB12_1_Inversion_Nula:
  definition result.company_share_investment_amount equals $0.00
  # Base nula: el 15 % de 0,00 son 0,00 y no hay nada que topar.
  assertion result.new_company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB12_1_Inversion_De_Un_Centimo:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_W2CB12_1_Inversion_De_Un_Centimo:
  definition result.company_share_investment_amount equals $0.01
  # El porcentaje sobre un céntimo da 0,0015 euros y la conversión a `money` deja la deducción en
  # 0,00: el 15 % no llega al primer céntimo de deducción.
  assertion result.new_company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB12_1_Inversion_Mil_Euros:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_W2CB12_1_Inversion_Mil_Euros:
  definition result.company_share_investment_amount equals $1,000.00
  # Un importe redondo por debajo del tope: el 15 % de 1.000,00 son 150,00 y el tope de 1.000 euros
  # del art. 2.6.2 no se alcanza (queda a 850,00 euros de la inversión que lo tocaría).
  assertion result.new_company_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CB12_1_Tope_Menos_Un_Centimo:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_W2CB12_1_Tope_Menos_Un_Centimo:
  definition result.company_share_investment_amount equals $6,666.60
  # Frontera del tope del art. 2.6.2 por abajo, en el céntimo anterior: el 15 % de 6.666,60 son
  # exactamente 999,99, un céntimo por debajo del límite, así que la deducción es 999,99 y no 1.000.
  assertion result.new_company_investment_deduction = $999.99
```
```catala
#[test]
declaration scope Test_W2CB12_1_Tope_Menos_Dos_Centimos:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_W2CB12_1_Tope_Menos_Dos_Centimos:
  definition result.company_share_investment_amount equals $6,666.63
  # El lado de la frontera que todavía no redondea al tope: 6.666,63 × 15 % son 999,9945, que se
  # redondean a 999,99; el céntimo siguiente ya da 1.000,00.
  assertion result.new_company_investment_deduction = $999.99
```
```catala
#[test]
declaration scope Test_W2CB12_1_Tope_Exacto:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_W2CB12_1_Tope_Exacto:
  definition result.company_share_investment_amount equals $6,666.66
  # El tope del art. 2.6.2 en su valor exacto: 6.666,66 × 15 % son 999,999, que la conversión única a
  # `money` redondea a 1.000,00, justo el límite legal, y el tope no recorta nada.
  assertion result.new_company_investment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CB12_1_Tope_Mas_Un_Centimo:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_W2CB12_1_Tope_Mas_Un_Centimo:
  definition result.company_share_investment_amount equals $6,666.74
  # Frontera del tope por arriba: el 15 % de 6.666,74 son 1.000,011, un céntimo más de deducción que
  # el límite, y `Money.min` la deja en los 1.000,00 euros del art. 2.6.2.
  assertion result.new_company_investment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CB12_1_Inversion_Muy_Por_Encima_Del_Tope:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_W2CB12_1_Inversion_Muy_Por_Encima_Del_Tope:
  definition result.company_share_investment_amount equals $100,000.00
  # Una inversión de 100.000,00 euros generaría 15.000,00 de deducción, pero el tope es del importe
  # deducible y no de la inversión: la deducción son los 1.000,00 euros anuales del art. 2.6.2.
  assertion result.new_company_investment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CB12_1_Inversion_Negativa:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_W2CB12_1_Inversion_Negativa:
  definition result.company_share_investment_amount equals -$500.00
  # `negative_money`: una cantidad invertida negativa es un dato fuera de dominio del llamador
  # (ADR 003 §4.4) y la deducción en cuota nunca es negativa (ADR 003 §4.1): la salida es 0,00.
  assertion result.new_company_investment_deduction = $0.00
```

## Artículo 2.12. Deducciones por inversiones o donaciones a entidades de la Economía Social

```catala
#[test]
declaration scope Test_W2CB12_2_Las_Tres_Modalidades_Nulas:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Las_Tres_Modalidades_Nulas:
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  # Sin aportaciones ni donaciones no hay deducción por ninguna de las tres letras del art. 2.12.
  assertion result.social_economy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB12_2_Aportaciones_De_Un_Centimo:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Aportaciones_De_Un_Centimo:
  definition result.partnership_contributions equals $0.01
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  # El 20 por 100 de la letra a) sobre un céntimo son 0,002 euros: no llega al primer céntimo de
  # deducción y el resultado es 0,00.
  assertion result.social_economy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB12_2_Aportaciones_Veinte_Por_Ciento:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Aportaciones_Veinte_Por_Ciento:
  definition result.partnership_contributions equals $1,000.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  # Art. 2.12.a): «El 20 por 100 de las cantidades invertidas [...] en las aportaciones realizadas con
  # la finalidad de ser socio»: el 20 % de 1.000,00 son 200,00.
  assertion result.social_economy_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2CB12_2_Donacion_Actividad_Economica_Cincuenta_Por_Ciento:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Donacion_Actividad_Economica_Cincuenta_Por_Ciento:
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $1,000.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  # Art. 2.12.b): «El 50 % de las cantidades donadas [...] para el desarrollo de actividades
  # económicas»: el 50 % de 1.000,00 son 500,00.
  assertion result.social_economy_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2CB12_2_Donacion_Actividad_Economica_Cinco_Milesimas:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Donacion_Actividad_Economica_Cinco_Milesimas:
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $0.01
  definition result.donations_for_promotion_and_dissemination equals $0.00
  # El 50 % de un céntimo son 0,005 euros y el redondeo de la conversión única a `money` aleja de
  # cero (ADR 003 §3.d): la deducción es 0,01 y no 0,00 ni un importe partido.
  assertion result.social_economy_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2CB12_2_Donacion_Fomento_Veinticinco_Por_Ciento:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Donacion_Fomento_Veinticinco_Por_Ciento:
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $1,000.00
  # Art. 2.12.c): «El 25 % de las cantidades donadas [...] para la realización de actividades de
  # fomento y difusión de la Economía social»: el 25 % de 1.000,00 son 250,00.
  assertion result.social_economy_deduction = $250.00
```
```catala
#[test]
declaration scope Test_W2CB12_2_Donacion_Fomento_De_Un_Centimo:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Donacion_Fomento_De_Un_Centimo:
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $0.01
  # El 25 % de un céntimo son 0,0025 euros y la deducción se queda en 0,00.
  assertion result.social_economy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB12_2_Tope_Conjunto_Menos_Un_Centimo:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Tope_Conjunto_Menos_Un_Centimo:
  definition result.partnership_contributions equals $10,000.00
  definition result.donations_for_economic_activity equals $1,000.00
  definition result.donations_for_promotion_and_dissemination equals $1,999.96
  # Frontera del tope conjunto por abajo: 2.000,00 (20 % de 10.000,00) más 500,00 (50 % de 1.000,00)
  # más 499,99 (25 % de 1.999,96) son 2.999,99, un céntimo por debajo de los 3.000,00 del art. 2.12.2,
  # así que el tope no actúa y la deducción es la suma de las tres modalidades.
  assertion result.social_economy_deduction = $2,999.99
```
```catala
#[test]
declaration scope Test_W2CB12_2_Tope_Conjunto_Exacto:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Tope_Conjunto_Exacto:
  definition result.partnership_contributions equals $10,000.00
  definition result.donations_for_economic_activity equals $1,000.00
  definition result.donations_for_promotion_and_dissemination equals $2,000.00
  # El tope del art. 2.12.2 en su valor exacto: 2.000,00 + 500,00 + 500,00 son 3.000,00 y el conjunto
  # de las tres modalidades toca el límite sin excederlo.
  assertion result.social_economy_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_W2CB12_2_Tope_Conjunto_Mas_Un_Centimo:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Tope_Conjunto_Mas_Un_Centimo:
  definition result.partnership_contributions equals $15,000.05
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  # Frontera del tope por arriba: el 20 % de 15.000,05 son 3.000,01, un céntimo más que el límite
  # conjunto, y `Money.min` deja la deducción en los 3.000,00 euros del art. 2.12.2.
  assertion result.social_economy_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_W2CB12_2_Las_Tres_Modalidades_Por_Encima_Del_Tope:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Las_Tres_Modalidades_Por_Encima_Del_Tope:
  definition result.partnership_contributions equals $10,000.00
  definition result.donations_for_economic_activity equals $4,000.00
  definition result.donations_for_promotion_and_dissemination equals $4,000.00
  # 2.000,00 + 2.000,00 + 1.000,00 son 5.000,00 de deducción antes del tope, y el límite del
  # art. 2.12.2 es conjunto y no por modalidad: la deducción son 3.000,00 y no tres topes.
  assertion result.social_economy_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_W2CB12_2_Aportaciones_Negativas:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Aportaciones_Negativas:
  definition result.partnership_contributions equals -$1,000.00
  definition result.donations_for_economic_activity equals $1,000.00
  definition result.donations_for_promotion_and_dissemination equals $1,000.00
  # `negative_money`: una aportación negativa es un dato fuera de dominio del llamador (ADR 003
  # §4.4) y se acota en `$0` en su propio sumando, sin restar los 200,00 euros que restaría un
  # producto sin acotar: quedan 500,00 de la letra b) y 250,00 de la letra c), es decir 750,00.
  assertion result.social_economy_deduction = $750.00
```
```catala
#[test]
declaration scope Test_W2CB12_2_Redondeo_Unico_De_La_Suma:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Redondeo_Unico_De_La_Suma:
  definition result.partnership_contributions equals $1.11
  definition result.donations_for_economic_activity equals $1.11
  definition result.donations_for_promotion_and_dissemination equals $1.11
  # Un solo redondeo (ADR 003 §3.d.1): 0,222 + 0,555 + 0,2775 son 1,0545 y la conversión única a
  # `money` lleva la deducción a 1,05; redondear modalidad a modalidad daría 0,22 + 0,56 + 0,28 =
  # 1,06, un céntimo de más.
  assertion result.social_economy_deduction = $1.05
```
```catala
#[test]
declaration scope Test_W2CB12_2_Todas_Las_Bases_Negativas:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_W2CB12_2_Todas_Las_Bases_Negativas:
  definition result.partnership_contributions equals -$1,000.00
  definition result.donations_for_economic_activity equals -$1,000.00
  definition result.donations_for_promotion_and_dissemination equals -$1,000.00
  # Las tres bases fuera de dominio se acotan en `$0` y ninguna resta: la deducción en cuota nunca es
  # negativa (ADR 003 §4.1) y la salida es 0,00.
  assertion result.social_economy_deduction = $0.00
```
