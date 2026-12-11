> Using Canarias_ecological_and_heritage_donations

# Tests de frontera — W2-CA-04. Donaciones con finalidad ecológica y para el patrimonio histórico de Canarias

Los tres umbrales del ticket son el 10 por 100 del art. 3.1, el 20 por 100 del art. 4.1 y los 150
euros de los arts. 3.2 y 4.2. La deducción de cada `scope` es el menor de tres importes legales
—porcentaje × donación, 10 por 100 de la cuota íntegra autonómica y 150 euros—, así que cada umbral se
prueba donde empieza a morder, con los otros dos topes apartados lo suficiente para que no intervengan:

- **150 euros.** Con una cuota íntegra autonómica de 100.000,00 (cuyo 10 por 100 son 10.000,00), el
  tope en euros es el único que actúa: donaciones de 1.499,90, 1.500,00 y 1.500,10 euros en la
  ecológica (cuyo 10 por 100 son 149,99, 150,00 y 150,01) y de 749,95, 750,00 y 750,05 en la
  patrimonial (cuyo 20 por 100 son 149,99, 150,00 y 150,01). El `u+0.01` de un tope no es alcanzable
  como resultado —`Money.min` devuelve 150,00—, de modo que lo que se comprueba es que el tope
  devuelve el importe legal.
- **10 por 100 de la cuota.** Con una donación de 2.000,00 euros (200,00 en la ecológica y 400,00 en
  la patrimonial) y una cuota de 999,90, 1.000,00 y 1.000,10 euros, cuyo 10 por 100 son 99,99, 100,00
  y 100,01: los tres quedan por debajo de los 150 euros y del porcentaje de la donación, así que el
  límite de la cuota muerde solo y con su propio céntimo.
- **20 por 100.** Con una cuota de 100.000,00 y una donación de 499,95, 500,00 y 500,05 euros, el
  porcentaje del art. 4.1 da 99,99, 100,00 y 100,01 sin que ninguno de los dos topes intervenga.

Las dos entradas del contrato de cada `scope` son:

- `donation_amount`: art. 3.1, la donación dineraria pura y simple a una institución de las letras a)
  o b); art. 4.1, la cantidad donada para la rehabilitación o conservación de un bien del patrimonio
  histórico canario y, si es un edificio catalogado, a una entidad de las letras a) a c). Llega ya
  calificada: el destino, la naturaleza del bien y la condición de la entidad donataria las acredita
  el llamador, con los requisitos del art. 5.
- `regional_gross_tax`: arts. 3.1 y 4.1, «el 10 por 100 de la cuota íntegra autonómica», es decir la
  cuota íntegra autonómica completa del art. 73 LIRPF, no una base liquidable ni una cuota líquida.

Clase de entrada del ticket: `negative_money` —donación y cuota en negativo, que una deducción en
cuota no puede convertir en una minoración negativa (ADR 003 §4.1)—. El módulo no divide ni prorratea
entre cotitulares (`zero_divisor_fields` vacío), así que la cobertura de los ceros son los que
colapsan los dos productos: la donación y la cuota de la que sale el límite, en `$0` y en `$0.01`.

Los importes esperados están calculados a mano desde los arts. 3, 4 y 5 del Decreto Legislativo 1/2009
de Canarias, sin ejecutar el módulo: `min(porcentaje × donación; 10 % × cuota íntegra autonómica;
150 euros)`, con la cadena en `decimal` y un solo redondeo al céntimo al final (ADR 003 §3.d.1).

## Art. 3.1 — el 10 por 100 de la donación en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Donacion_Cero_Sin_Deduccion:
  # Art. 3.1: sin donación no hay cantidad que deducir, por mucha cuota íntegra que haya.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Donacion_Cero_Sin_Deduccion:
  definition result.donation_amount equals $0
  definition result.regional_gross_tax equals $100,000.00
  # 10 % × 0,00 = 0,00 frente a un límite de 10.000,00 y un tope de 150,00.
  assertion result.ecological_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Donacion_Un_Centimo_Sin_Deduccion:
  # El 10 % de un céntimo son 0,001 euros: no llega al céntimo y la deducción es cero.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Donacion_Un_Centimo_Sin_Deduccion:
  definition result.donation_amount equals $0.01
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_donations_deduction = $0.00
```

## Art. 3.1 — el 10 por 100 de la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Cuota_Cero_Sin_Deduccion:
  # Sin cuota íntegra autonómica el límite de la cuota es cero y no hay nada que deducir.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Cuota_Cero_Sin_Deduccion:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $0
  assertion result.ecological_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Cuota_Un_Centimo_Sin_Deduccion:
  # El 10 % de un céntimo de cuota también es 0,001 euros y no alcanza el céntimo.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Cuota_Un_Centimo_Sin_Deduccion:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $0.01
  assertion result.ecological_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Limite_Cuota_U_Menos:
  # Cuota 999,90 → límite 99,99 frente a los 200,00 del 10 % de la donación.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Limite_Cuota_U_Menos:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $999.90
  assertion result.ecological_donations_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Limite_Cuota_U:
  # Cuota 1.000,00 → límite 100,00 exactos: el tope muerde e iguala el importe legal.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Limite_Cuota_U:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $1,000.00
  assertion result.ecological_donations_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Limite_Cuota_U_Mas:
  # Cuota 1.000,10 → límite 100,01, todavía por debajo de los 150,00 del tope en euros.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Limite_Cuota_U_Mas:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $1,000.10
  assertion result.ecological_donations_deduction = $100.01
```

## Art. 3.2 — el tope de 150 euros

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Tope_150_U_Menos:
  # Donación 1.499,90 → 10 % = 149,99, por debajo del tope en euros.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Tope_150_U_Menos:
  definition result.donation_amount equals $1,499.90
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_donations_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Tope_150_U:
  # Donación 1.500,00 → 10 % = 150,00 exactos: el tope en euros y el porcentaje se igualan.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Tope_150_U:
  definition result.donation_amount equals $1,500.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Tope_150_U_Mas:
  # Donación 1.500,10 → 10 % = 150,01, que el tope devuelve a los 150,00 legales.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Tope_150_U_Mas:
  definition result.donation_amount equals $1,500.10
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_donations_deduction < $150.01
  assertion result.ecological_donations_deduction = $150.00
```

## Redondeo único del art. 3 y clase `negative_money`

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Redondeo_A_La_Baja:
  # 1.000,01 × 10 % = 100,001: un solo redondeo al céntimo y la deducción es 100,00.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Redondeo_A_La_Baja:
  definition result.donation_amount equals $1,000.01
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_donations_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Redondeo_Al_Alza:
  # 1.000,09 × 10 % = 100,009: la fracción supera el medio céntimo y se redondea a 100,01.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Redondeo_Al_Alza:
  definition result.donation_amount equals $1,000.09
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_donations_deduction = $100.01
```

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Redondeo_Del_Limite:
  # El límite de la cuota es otro importe legal con su único redondeo: 1.000,09 × 10 % = 100,009
  # se convierte en 100,01 y es lo que se deduce frente a los 200,00 del 10 % de la donación.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Redondeo_Del_Limite:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $1,000.09
  assertion result.ecological_donations_deduction = $100.01
```

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Donacion_Negativa_Sin_Deduccion:
  # Una donación negativa está fuera de dominio del llamador (ADR 003 §4.4): la deducción es una
  # minoración y no puede restar de la cuota, de modo que se acota en $0 (ADR 003 §4.1).
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Donacion_Negativa_Sin_Deduccion:
  definition result.donation_amount equals -$1,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA04_Ecologica_Cuota_Negativa_Sin_Deduccion:
  # Una cuota íntegra autonómica negativa tampoco tiene encaje: el límite se acota en $0.
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction
scope Test_W2CA04_Ecologica_Cuota_Negativa_Sin_Deduccion:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals -$50,000.00
  assertion result.ecological_donations_deduction = $0.00
```

## Art. 4.1 — el 20 por 100 de la donación, en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Donacion_Cero_Sin_Deduccion:
  # Art. 4.1: sin cantidad donada no hay base para el 20 por 100.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Donacion_Cero_Sin_Deduccion:
  definition result.donation_amount equals $0
  definition result.regional_gross_tax equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Donacion_Un_Centimo_Sin_Deduccion:
  # El 20 % de un céntimo son 0,002 euros: tampoco alcanza el céntimo.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Donacion_Un_Centimo_Sin_Deduccion:
  definition result.donation_amount equals $0.01
  definition result.regional_gross_tax equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Cuota_Cero_Sin_Deduccion:
  # Sin cuota íntegra autonómica el límite del 10 por 100 es cero.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Cuota_Cero_Sin_Deduccion:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $0
  assertion result.heritage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Cuota_Un_Centimo_Sin_Deduccion:
  # El 10 % de un céntimo de cuota es 0,001 euros y no llega al céntimo.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Cuota_Un_Centimo_Sin_Deduccion:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $0.01
  assertion result.heritage_donations_deduction = $0.00
```

## Art. 4.1 — el 20 por 100 como producto

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Porcentaje_U_Menos:
  # 499,95 × 20 % = 99,99, con los dos topes muy por encima.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Porcentaje_U_Menos:
  definition result.donation_amount equals $499.95
  definition result.regional_gross_tax equals $100,000.00
  assertion result.heritage_donations_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Porcentaje_U:
  # 500,00 × 20 % = 100,00 exactos.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Porcentaje_U:
  definition result.donation_amount equals $500.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.heritage_donations_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Porcentaje_U_Mas:
  # 500,05 × 20 % = 100,01, todavía por debajo de los 150,00 del tope en euros.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Porcentaje_U_Mas:
  definition result.donation_amount equals $500.05
  definition result.regional_gross_tax equals $100,000.00
  assertion result.heritage_donations_deduction = $100.01
```

## Art. 4.1 — el 10 por 100 de la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Limite_Cuota_U_Menos:
  # Cuota 999,90 → límite 99,99 frente a los 400,00 del 20 % de la donación.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Limite_Cuota_U_Menos:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $999.90
  assertion result.heritage_donations_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Limite_Cuota_U:
  # Cuota 1.000,00 → límite 100,00, por debajo de los 150,00 del tope en euros.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Limite_Cuota_U:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $1,000.00
  assertion result.heritage_donations_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Limite_Cuota_U_Mas:
  # Cuota 1.000,10 → límite 100,01.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Limite_Cuota_U_Mas:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $1,000.10
  assertion result.heritage_donations_deduction = $100.01
```

## Art. 4.2 — el tope de 150 euros

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Tope_150_U_Menos:
  # Donación 749,95 → 20 % = 149,99, justo por debajo del tope.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Tope_150_U_Menos:
  definition result.donation_amount equals $749.95
  definition result.regional_gross_tax equals $100,000.00
  assertion result.heritage_donations_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Tope_150_U:
  # Donación 750,00 → 20 % = 150,00 exactos.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Tope_150_U:
  definition result.donation_amount equals $750.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.heritage_donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Tope_150_U_Mas:
  # Donación 750,05 → 20 % = 150,01, devuelto a los 150,00 legales por el apartado 2.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Tope_150_U_Mas:
  definition result.donation_amount equals $750.05
  definition result.regional_gross_tax equals $100,000.00
  assertion result.heritage_donations_deduction = $150.00
```

## Redondeo único del art. 4 y clase `negative_money`

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Redondeo_A_La_Baja:
  # 500,01 × 20 % = 100,002: un solo redondeo y la deducción es 100,00.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Redondeo_A_La_Baja:
  definition result.donation_amount equals $500.01
  definition result.regional_gross_tax equals $100,000.00
  assertion result.heritage_donations_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Redondeo_Al_Alza:
  # 500,03 × 20 % = 100,006: la fracción supera el medio céntimo y se redondea a 100,01.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Redondeo_Al_Alza:
  definition result.donation_amount equals $500.03
  definition result.regional_gross_tax equals $100,000.00
  assertion result.heritage_donations_deduction = $100.01
```

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Donacion_Negativa_Sin_Deduccion:
  # Donación negativa fuera de dominio (ADR 003 §4.4): la deducción no resta de la cuota (§4.1).
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Donacion_Negativa_Sin_Deduccion:
  definition result.donation_amount equals -$1,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA04_Patrimonio_Cuota_Negativa_Sin_Deduccion:
  # Cuota íntegra autonómica negativa: el límite se acota en $0 y la deducción es cero.
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction
scope Test_W2CA04_Patrimonio_Cuota_Negativa_Sin_Deduccion:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals -$50,000.00
  assertion result.heritage_donations_deduction = $0.00
```
