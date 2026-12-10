> Using Galicia_donations_and_agrarian_deductions

# Tests de frontera — W2-GA-09. Deducción por donaciones para investigación e innovación y por inversión en empresas agrarias

El único umbral en dinero del ticket —el límite conjunto de 20.000 euros del art. 5.Quince.1— se
prueba en `u-0.01`, `u` y `u+0.01`. Como el tope corta el resultado por arriba con `Money.min`, su
`u+0.01` no es alcanzable como importe final: se prueba sobre bases de 20 % de 99.999,95,
100.000,00 y 100.000,05 euros, de modo que el producto llega a 19.999,99, 20.000,00 y 20.000,01 y el
límite devuelve la tercera al importe legal.

Los otros tres umbrales del backlog —el 25 % y el 20 % son los coeficientes de las dos deducciones y
el 10 % es el tope del art. 5.Doce.1— no son importes, no se pueden prestar como `input` y por eso se
ejercitan en el céntimo que los hace cambiar de resultado: bases de 99,96 / 100,00 / 100,04 euros al
25 % dan 24,99 / 25,00 / 25,01 euros, bases de 99,95 / 100,00 / 100,05 euros al 20 % dan 19,99 /
20,00 / 20,01 euros, y el 10 % se prueba donde empieza a morder el tope con una cuota íntegra
autonómica de 100.000 euros —cuyo 10 % son 10.000,00—, es decir con 39.999,96, 40.000,00 y
40.000,04 euros de donativos, cuyos 25 % son 9.999,99, 10.000,00 y 10.000,01. Un caso más fija el
redondeo del propio límite: 100.000,05 × 10 % = 10.000,005 se convierte en 10.000,01, la mitad al
alza y una sola vez (ADR 003 §3.d.1).

`$0` se prueba en `$0` y en `$0.01` sobre las dos bases y sobre la cuota íntegra autonómica.

La clase de entrada del ticket es `zero_divisor`. El contrato congelado no tiene ningún divisor —no
hay prorrateo entre cotitulares, ni meses, ni listas—, así que la cobertura es la de los ceros que
pueden llegar a un producto: las dos bases a `$0`, la cuota a `$0` y sus tres puntos de un céntimo.
Las dos bases se prueban además en negativo, que es el dato fuera de dominio que la deducción no
puede convertir en una minoración negativa (ADR 003 §4.1): la salida queda en `$0`.

Los importes esperados están calculados a mano desde los arts. 5.Doce y 5.Quince del Decreto
Legislativo 1/2011, sin ejecutar el módulo. Cada porcentaje es un producto único sobre su base y su
tope se aplica después con `Money.min`, de modo que la conversión a céntimos es única por importe
legal (ADR 003 §3.d.1).

## Artículo 5.Doce. Deducción por donaciones para investigación e innovación tecnológica

El 25 % de los donativos monetarios, acotado por el 10 % de la cuota íntegra autonómica.

```catala
#[test]
declaration scope Test_W2GA09_Doce_Base_Cero:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_W2GA09_Doce_Base_Cero:
  # $0 × 25 % = $0.00 frente a un límite de 10.000,00: sin donativos no hay deducción.
  definition result.donation_deduction_base equals $0.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA09_Doce_Base_Un_Centimo:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_W2GA09_Doce_Base_Un_Centimo:
  # $0.01 × 25 % = $0.0025 → $0.00 con un solo redondeo al céntimo.
  definition result.donation_deduction_base equals $0.01
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA09_Doce_Cuota_Cero:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_W2GA09_Doce_Cuota_Cero:
  # Sin cuota íntegra autonómica el límite del art. 5.Doce.1 es $0 y no hay importe que deducir,
  # por mucha base que haya.
  definition result.donation_deduction_base equals $10,000.00
  definition result.regional_gross_tax equals $0.00
  assertion result.research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA09_Doce_Veinticinco_U_Menos:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_W2GA09_Doce_Veinticinco_U_Menos:
  # 99,96 × 25 % = 24,99: un céntimo por debajo del 25 % exacto de 100 euros.
  definition result.donation_deduction_base equals $99.96
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $24.99
```

```catala
#[test]
declaration scope Test_W2GA09_Doce_Veinticinco_U:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_W2GA09_Doce_Veinticinco_U:
  # 100,00 × 25 % = 25,00 y el límite de la cuota (10.000,00) no interviene.
  definition result.donation_deduction_base equals $100.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2GA09_Doce_Veinticinco_U_Mas:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_W2GA09_Doce_Veinticinco_U_Mas:
  # 100,04 × 25 % = 25,01.
  definition result.donation_deduction_base equals $100.04
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $25.01
```

```catala
#[test]
declaration scope Test_W2GA09_Doce_Diez_U_Menos:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_W2GA09_Doce_Diez_U_Menos:
  # El 10 % de 100.000,00 son 10.000,00; 39.999,96 × 25 % = 9.999,99 queda un céntimo por debajo
  # del tope y es el importe que se deduce.
  definition result.donation_deduction_base equals $39,999.96
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $9,999.99
```

```catala
#[test]
declaration scope Test_W2GA09_Doce_Diez_U:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_W2GA09_Doce_Diez_U:
  # 40.000,00 × 25 % = 10.000,00, exactamente el tope del 10 %: el límite incluye su propio valor
  # (ADR 003 §1.1, «hasta el límite»).
  definition result.donation_deduction_base equals $40,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2GA09_Doce_Diez_U_Mas:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_W2GA09_Doce_Diez_U_Mas:
  # 40.000,04 × 25 % = 10.000,01 supera el 10 % de la cuota y el tope lo devuelve a 10.000,00.
  definition result.donation_deduction_base equals $40,000.04
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2GA09_Doce_Limite_Redondeado_Al_Centimo:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_W2GA09_Doce_Limite_Redondeado_Al_Centimo:
  # El límite tiene su propio redondeo: 100.000,05 × 10 % = 10.000,005 → 10.000,01, que es el
  # importe que se deduce cuando el 25 % de los donativos (40.000,04 × 25 % = 10.000,01) lo iguala.
  definition result.donation_deduction_base equals $40,000.04
  definition result.regional_gross_tax equals $100,000.05
  assertion result.research_donations_deduction = $10,000.01
```

```catala
#[test]
declaration scope Test_W2GA09_Doce_Base_Negativa:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaResearchDonationsDeduction
scope Test_W2GA09_Doce_Base_Negativa:
  # Una base negativa es un dato fuera de dominio del llamador y la deducción es una minoración que
  # nunca puede ser negativa (ADR 003 §4.1): el resultado se acota en $0.
  definition result.donation_deduction_base equals -$1,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.research_donations_deduction = $0.00
```

## Artículo 5.Quince. Deducción por inversión en empresas que desarrollen actividades agrarias

El 20 % de la base, con el límite conjunto de 20.000 euros y solo con los requisitos del número 2.

```catala
#[test]
declaration scope Test_W2GA09_Quince_Sin_Requisitos:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_W2GA09_Quince_Sin_Requisitos:
  # Sin la escritura pública, el mantenimiento de cinco años y la ausencia de funciones ejecutivas
  # del art. 5.Quince.2 no hay deducción, aunque la base llegue al tope.
  definition result.investment_deduction_base equals $100,000.00
  definition result.requirements_met equals false
  assertion result.agrarian_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA09_Quince_Base_Cero:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_W2GA09_Quince_Base_Cero:
  # $0 × 20 % = $0.00 con los requisitos acreditados: ninguna cantidad invertida no deduce.
  definition result.investment_deduction_base equals $0.00
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA09_Quince_Base_Un_Centimo:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_W2GA09_Quince_Base_Un_Centimo:
  # $0.01 × 20 % = $0.002 → $0.00 con un solo redondeo al céntimo.
  definition result.investment_deduction_base equals $0.01
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA09_Quince_Veinte_U_Menos:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_W2GA09_Quince_Veinte_U_Menos:
  # 99,95 × 20 % = 19,99: un céntimo por debajo del 20 % exacto de 100 euros.
  definition result.investment_deduction_base equals $99.95
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $19.99
```

```catala
#[test]
declaration scope Test_W2GA09_Quince_Veinte_U:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_W2GA09_Quince_Veinte_U:
  # 100,00 × 20 % = 20,00 y el tope de 20.000 euros no interviene.
  definition result.investment_deduction_base equals $100.00
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $20.00
```

```catala
#[test]
declaration scope Test_W2GA09_Quince_Veinte_U_Mas:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_W2GA09_Quince_Veinte_U_Mas:
  # 100,05 × 20 % = 20,01.
  definition result.investment_deduction_base equals $100.05
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $20.01
```

```catala
#[test]
declaration scope Test_W2GA09_Quince_Tope_20000_U_Menos:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_W2GA09_Quince_Tope_20000_U_Menos:
  # 99.999,95 × 20 % = 19.999,99: un céntimo por debajo del límite conjunto.
  definition result.investment_deduction_base equals $99,999.95
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $19,999.99
```

```catala
#[test]
declaration scope Test_W2GA09_Quince_Tope_20000_U:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_W2GA09_Quince_Tope_20000_U:
  # 100.000,00 × 20 % = 20.000,00, exactamente el límite; el tope incluye su propio valor.
  definition result.investment_deduction_base equals $100,000.00
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $20,000.00
```

```catala
#[test]
declaration scope Test_W2GA09_Quince_Tope_20000_U_Mas:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_W2GA09_Quince_Tope_20000_U_Mas:
  # 100.000,05 × 20 % = 20.000,01 supera el límite conjunto y se deduce 20.000,00.
  definition result.investment_deduction_base equals $100,000.05
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $20,000.00
```

```catala
#[test]
declaration scope Test_W2GA09_Quince_Tope_20000_U_Mas_Un_Centimo:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_W2GA09_Quince_Tope_20000_U_Mas_Un_Centimo:
  # Frontera por el lado de la entrada: 20.000,01 × 20 % = 4.000,002, que redondea una sola vez a
  # 4.000,00. El literal del umbral más un céntimo queda cubierto sin que el tope de 20.000,00 lo
  # absorba (el tope muerde desde 100.000,00 de base).
  definition result.investment_deduction_base equals $20,000.01
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2GA09_Quince_Base_Negativa:
  output result scope Galicia_donations_and_agrarian_deductions.GaliciaAgrarianCompanyInvestmentDeduction
scope Test_W2GA09_Quince_Base_Negativa:
  # Una base negativa es un dato fuera de dominio del llamador y la deducción nunca es negativa
  # (ADR 003 §4.1): el resultado se acota en $0.
  definition result.investment_deduction_base equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.agrarian_company_investment_deduction = $0.00
```
