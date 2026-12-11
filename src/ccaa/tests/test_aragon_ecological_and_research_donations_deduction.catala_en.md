> Using Aragon_ecological_and_research_donations_deduction

# Tests de frontera — W2-AR-05. Deducción por donaciones con finalidad ecológica y en investigación y desarrollo científico y técnico

El único umbral del ticket es el 10 por 100 de la cuota íntegra autonómica: la deducción es el 20 por
100 de la donación «hasta el límite del 10 por 100 de dicha cuota». Los tres puntos de frontera se
prueban donde el tope empieza a morder, con una cuota de 100.000,00 euros cuyo 10 por 100 son
10.000,00: donaciones de 49.999,95, 50.000,00 y 50.000,05 euros, cuyos 20 por 100 son 9.999,99,
10.000,00 y 10.000,01. El `u+0.01` de un tope no es alcanzable como resultado —`Money.min` devuelve
10.000,00—, de modo que se comprueba que el límite lo devuelve al importe legal.

Las dos entradas del contrato son:

- `donations_to_eligible_entities`: art. 110-6, párrafo primero y letras a) y b): la donación
  dineraria pura y simple, ya calificada, a la Comunidad Autónoma de Aragón o a sus organismos con
  finalidad de defensa del medio ambiente o de I+D, o a una entidad de la Ley 49/2002 inscrita en los
  registros aragoneses con ese fin exclusivo o principal.
- `regional_gross_tax`: art. 110-6, «dicha cuota», es decir la cuota íntegra autonómica completa del
  art. 73 LIRPF.

Clases de entrada del ticket: `negative_money` —donación y cuota en negativo, que la deducción no
puede convertir en una minoración negativa (ADR 003 §4.1)— y `zero_divisor`: el módulo no divide ni
prorratea entre cotitulares, así que la cobertura son los ceros que colapsan los dos productos, la
base de la deducción (la donación) a `$0` y `$0.01` y la cuota de la que sale el límite a `$0` y
`$0.01`.

Los importes esperados están calculados a mano desde el art. 110-6 de la Ley 1/2005 de Aragón, sin
ejecutar el módulo: `min(20 % × donación; 10 % × cuota íntegra autonómica)`, cada producto compuesto
una sola vez y redondeado al céntimo una sola vez (ADR 003 §3.d.1).

## Base de la deducción en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2AR05_Base_Cero_Sin_Deduccion:
  # Art. 110-6: la base de la deducción es el importe de las donaciones; sin donaciones no hay
  # ninguna cantidad que deducir, por mucha cuota íntegra que haya.
  output donations_base content money
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Base_Cero_Sin_Deduccion:
  definition donations_base equals $0
  definition result.donations_to_eligible_entities equals donations_base
  definition result.regional_gross_tax equals $100,000.00
  # $0.00 × 20 % = $0.00 frente a un límite de 10.000,00.
  assertion result.ecological_and_research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR05_Base_Un_Centimo_Sin_Deduccion:
  # El 20 % de un céntimo son 0,002 euros: no llega al céntimo y la deducción es cero.
  output donations_base content money
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Base_Un_Centimo_Sin_Deduccion:
  definition donations_base equals $0.01
  definition result.donations_to_eligible_entities equals donations_base
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_and_research_donations_deduction = $0.00
```

## Cuota íntegra autonómica en cero y en un céntimo: límite nulo

```catala
#[test]
declaration scope Test_W2AR05_Cuota_Cero_Limite_Nulo:
  # Sin cuota íntegra autonómica el 10 por 100 del art. 110-6 es $0, de modo que el tope devuelve a
  # cero una deducción que sin él valdría 20.000,00 euros.
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Cuota_Cero_Limite_Nulo:
  definition result.donations_to_eligible_entities equals $100,000.00
  definition result.regional_gross_tax equals $0
  assertion result.ecological_and_research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR05_Cuota_Un_Centimo_Limite_Nulo:
  # El 10 % de un céntimo son 0,001 euros: se redondea a cero y el tope sigue anulando la deducción.
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Cuota_Un_Centimo_Limite_Nulo:
  definition result.donations_to_eligible_entities equals $1,000.00
  definition result.regional_gross_tax equals $0.01
  assertion result.ecological_and_research_donations_deduction = $0.00
```

## Art. 110-6: el tope del 10 por 100 de la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_W2AR05_Limite_Diez_U_Menos:
  # u-0.01: 49.999,95 × 20 % = 9.999,99, un céntimo por debajo del límite de 10.000,00 (el 10 % de
  # 100.000,00). El tope no muerde y se deduce el producto.
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Limite_Diez_U_Menos:
  definition result.donations_to_eligible_entities equals $49,999.95
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_and_research_donations_deduction = $9,999.99
```

```catala
#[test]
declaration scope Test_W2AR05_Limite_Diez_U:
  # u: 50.000,00 × 20 % = 10.000,00, exactamente el límite del art. 110-6.
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Limite_Diez_U:
  definition result.donations_to_eligible_entities equals $50,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_and_research_donations_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2AR05_Limite_Diez_U_Mas:
  # u+0.01: 50.000,05 × 20 % = 10.000,01 y el límite del 10 por 100 de la cuota lo devuelve a
  # 10.000,00. El punto u+0.01 de un tope no es alcanzable como resultado, y el tope acota la
  # deducción —no la base de la deducción— porque el 20 % se calcula sobre la donación entera.
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Limite_Diez_U_Mas:
  definition result.donations_to_eligible_entities equals $50,000.05
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_and_research_donations_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2AR05_Limite_No_Muerde_En_Donacion_Pequena:
  # El límite solo interviene cuando el 20 % de la donación lo supera: 1.000,00 × 20 % = 200,00
  # frente a un límite de 10.000,00.
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Limite_No_Muerde_En_Donacion_Pequena:
  definition result.donations_to_eligible_entities equals $1,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_and_research_donations_deduction = $200.00
```

## Redondeo único de cada importe legal

```catala
#[test]
declaration scope Test_W2AR05_Redondeo_Del_Producto_A_La_Baja:
  # 1.000,01 × 20 % = 200,002: se redondea al céntimo una sola vez y la deducción es 200,00.
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Redondeo_Del_Producto_A_La_Baja:
  definition result.donations_to_eligible_entities equals $1,000.01
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_and_research_donations_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR05_Redondeo_Del_Producto_Al_Alza:
  # 1.000,03 × 20 % = 200,006: la fracción de céntimo supera la mitad y se redondea a 200,01.
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Redondeo_Del_Producto_Al_Alza:
  definition result.donations_to_eligible_entities equals $1,000.03
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_and_research_donations_deduction = $200.01
```

```catala
#[test]
declaration scope Test_W2AR05_Redondeo_Del_Limite:
  # El límite también es un importe legal con un solo redondeo: 100.000,05 × 10 % = 10.000,005 se
  # convierte en 10.000,01 (la mitad al alza) y es lo que se deduce frente a los 12.000,00 del 20 %.
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Redondeo_Del_Limite:
  definition result.donations_to_eligible_entities equals $60,000.00
  definition result.regional_gross_tax equals $100,000.05
  assertion result.ecological_and_research_donations_deduction = $10,000.01
```

## Clase `negative_money`: ninguna minoración negativa (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2AR05_Donacion_Negativa_Sin_Deduccion:
  # Una donación negativa está fuera de dominio del llamador (ADR 003 §4.4) y no puede restar de la
  # cuota: la deducción queda en $0.
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Donacion_Negativa_Sin_Deduccion:
  definition result.donations_to_eligible_entities equals -$1,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_and_research_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR05_Cuota_Negativa_Sin_Deduccion:
  # Una cuota íntegra autonómica negativa tampoco tiene encaje: el límite se acota en $0 y la
  # deducción es cero aunque la donación sea positiva.
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction
scope Test_W2AR05_Cuota_Negativa_Sin_Deduccion:
  definition result.donations_to_eligible_entities equals $1,000.00
  definition result.regional_gross_tax equals -$50,000.00
  assertion result.ecological_and_research_donations_deduction = $0.00
```
