> Using Cantabria_donations_deduction

# Tests de frontera — W2-CB-11. Deducción por donativos a fundaciones, al Fondo Cantabria Coopera y a asociaciones de apoyo a personas con discapacidad

El artículo fija dos tipos —el 15 por 100 de las donaciones a fundaciones y a asociaciones de apoyo a
personas con discapacidad y el 12 por cien de las donaciones al Fondo Cantabria Coopera— y un tope
común del 10 por 100 de la base liquidable. Son tres umbrales de frontera y cada uno se prueba en sus
tres puntos:

- **15 por 100.** Es un tipo, no un umbral con dos ramas: su frontera es el céntimo del producto, de
  modo que los tres puntos son las bases cuyo 15 por 100 cae un céntimo por debajo de 15,00 euros
  (99,96 → 14,99), exactamente en 15,00 (100,00) y un céntimo por encima (100,04 → 15,01).
- **12 por 100.** Idem sobre 12,00 euros: 99,92 → 11,99, 100,00 → 12,00 y 100,09 → 12,01.
- **10 por 100.** El tope recae sobre la *base* de la deducción, no sobre su importe, y el módulo lo
  recibe ya resuelto como el margen que ese 10 por 100 deja libre: los tres puntos son el margen que
  muerde (1.000,00 sobre una base de 10.000,00 → el 15 por 100 de 1.000,00 = 150,00), el margen igual
  a la base (10.000,00 → el 15 por 100 de la base entera = 1.500,00) y el margen que la supera
  (10.000,01 → 1.500,00, sin recorte). A un céntimo de distancia los tres importes no se distinguen
  porque el tope no cambia el tipo: mueve la base en un céntimo y el importe en 0,15 céntimos, que el
  redondeo absorbe.

Las tres entradas del contrato son:

- `foundation_and_association_donation_base`: art. 2.4, párrafos segundo y tercero, la cantidad
  donada a fundaciones domiciliadas en Cantabria con los requisitos de la Ley 50/2002 y a
  asociaciones con los de la Ley 49/2002 cuyo objeto sea el apoyo a personas con discapacidad, ya
  calificadas por el llamador.
- `fondo_cantabria_coopera_donation_base`: art. 2.4, párrafo segundo, «el 12 por cien de las
  cantidades que donen al Fondo Cantabria Coopera».
- `donations_base_limit`: art. 2.4, párrafo último, el margen que deja el 10 por 100 de la base
  liquidable después de las deducciones de los apartados 3 y 5 del art. 68 de la Ley 35/2006.

Clases de entrada del ticket: `negative_money` —las dos bases y el margen en negativo, que no pueden
convertirse en una minoración negativa ni restar de la otra base (ADR 003 §4.1)— y `zero_divisor`: el
módulo divide por `total_donation_base` para repartir el tope, así que se cubre la base total en
`$0` con margen y sin él, además de las dos bases en un céntimo.

Los importes esperados están calculados a mano desde el art. 2.4 del Decreto Legislativo 62/2008, sin
ejecutar el módulo: `(15 % × base de fundaciones y asociaciones + 12 % × base del Fondo) × factor`,
con `factor = min(base total; margen) ÷ base total`, toda la cadena en `decimal` y una sola
conversión al céntimo (ADR 003 §3.d.1).

## Base de la deducción en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2CB11_Sin_Donativos_Sin_Deduccion:
  # Art. 2.4: sin cantidades donadas no hay base de la deducción. Ejerce además la guarda del
  # divisor: `total_donation_base` vale $0 y el factor no puede dividir por cero.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Sin_Donativos_Sin_Deduccion:
  definition result.foundation_and_association_donation_base equals $0.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB11_Sin_Donativos_Sin_Limite_Sin_Deduccion:
  # El otro extremo de la guarda: base total $0 y margen $0. El factor vale 1.0 sin dividir y la
  # deducción es cero por sus dos sumandos nulos.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Sin_Donativos_Sin_Limite_Sin_Deduccion:
  definition result.foundation_and_association_donation_base equals $0
  definition result.fondo_cantabria_coopera_donation_base equals $0
  definition result.donations_base_limit equals $0.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB11_Fundaciones_Un_Centimo:
  # $0.01 × 15 % = $0.0015: no llega al céntimo y la deducción es cero.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Fundaciones_Un_Centimo:
  definition result.foundation_and_association_donation_base equals $0.01
  definition result.fondo_cantabria_coopera_donation_base equals $0
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB11_Fondo_Un_Centimo:
  # $0.01 × 12 % = $0.0012: tampoco alcanza el céntimo.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Fondo_Un_Centimo:
  definition result.foundation_and_association_donation_base equals $0
  definition result.fondo_cantabria_coopera_donation_base equals $0.01
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $0.00
```

## Art. 2.4: el 15 por 100 de fundaciones y asociaciones

```catala
#[test]
declaration scope Test_W2CB11_Quince_U_Menos:
  # u-0.01: 99,96 × 15 % = 14,994 → 14,99, un céntimo por debajo del 15 % exacto de 100 euros.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Quince_U_Menos:
  definition result.foundation_and_association_donation_base equals $99.96
  definition result.fondo_cantabria_coopera_donation_base equals $0
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $14.99
```

```catala
#[test]
declaration scope Test_W2CB11_Quince_U:
  # u: 100,00 × 15 % = 15,00 exactos; el margen de 10.000,00 no interviene.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Quince_U:
  definition result.foundation_and_association_donation_base equals $100.00
  definition result.fondo_cantabria_coopera_donation_base equals $0
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2CB11_Quince_U_Mas:
  # u+0.01: 100,04 × 15 % = 15,006 → 15,01.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Quince_U_Mas:
  definition result.foundation_and_association_donation_base equals $100.04
  definition result.fondo_cantabria_coopera_donation_base equals $0
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $15.01
```

## Art. 2.4: el 12 por cien del Fondo Cantabria Coopera

```catala
#[test]
declaration scope Test_W2CB11_Doce_U_Menos:
  # u-0.01: 99,92 × 12 % = 11,9904 → 11,99, un céntimo por debajo del 12 % exacto de 100 euros.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Doce_U_Menos:
  definition result.foundation_and_association_donation_base equals $0
  definition result.fondo_cantabria_coopera_donation_base equals $99.92
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $11.99
```

```catala
#[test]
declaration scope Test_W2CB11_Doce_U:
  # u: 100,00 × 12 % = 12,00 exactos.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Doce_U:
  definition result.foundation_and_association_donation_base equals $0
  definition result.fondo_cantabria_coopera_donation_base equals $100.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $12.00
```

```catala
#[test]
declaration scope Test_W2CB11_Doce_U_Mas:
  # u+0.01: 100,09 × 12 % = 12,0108 → 12,01.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Doce_U_Mas:
  definition result.foundation_and_association_donation_base equals $0
  definition result.fondo_cantabria_coopera_donation_base equals $100.09
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $12.01
```

```catala
#[test]
declaration scope Test_W2CB11_Dos_Tipos_Sin_Tope:
  # Las dos bases a la vez, con margen de sobra: 1.000,00 × 15 % + 1.000,00 × 12 % = 150,00 + 120,00.
  # Cada tipo se aplica a su propia base y la suma se redondea una sola vez.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Dos_Tipos_Sin_Tope:
  definition result.foundation_and_association_donation_base equals $1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $1,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $270.00
```

## Art. 2.4, párrafo último: el tope del 10 por 100 de la base liquidable

```catala
#[test]
declaration scope Test_W2CB11_Diez_U_Menos:
  # u-0.01 donde el tope muerde de verdad: con 10.000,00 donados y un margen de 1.000,00, la base
  # elegible es el margen y la deducción baja del 15 % de 1.500,00 a 1.000,00 × 15 % = 150,00.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Diez_U_Menos:
  definition result.foundation_and_association_donation_base equals $10,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CB11_Diez_U:
  # u: el margen iguala la base donada, de modo que la deducción es el 15 % de la base entera,
  # 10.000,00 × 15 % = 1.500,00, y el factor vale 1.0.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Diez_U:
  definition result.foundation_and_association_donation_base equals $10,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CB11_Diez_U_Mas:
  # u+0.01: un margen mayor que la base no aumenta la deducción —el factor se acota en 1.0
  # (ADR 003 §3.e.2)— y sigue siendo el 15 % de los 10.000,00 donados.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Diez_U_Mas:
  definition result.foundation_and_association_donation_base equals $10,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0
  definition result.donations_base_limit equals $10,000.01
  assertion result.donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CB11_Diez_Fondo_Capado:
  # El tope alcanza también al 12 por cien: 10.000,00 donados al Fondo con un margen de 1.000,00 dan
  # 1.000,00 × 12 % = 120,00 y no 1.200,00.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Diez_Fondo_Capado:
  definition result.foundation_and_association_donation_base equals $0
  definition result.fondo_cantabria_coopera_donation_base equals $10,000.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2CB11_Diez_Reparto_Proporcional:
  # El texto no dice qué donativo queda fuera: el tope se reparte a prorrata. 20.000,00 donados con
  # un margen de 1.350,00 dan un factor de 1.350,00 ÷ 20.000,00 = 0,0675, y la deducción es
  # (10.000,00 × 15 % + 10.000,00 × 12 %) × 0,0675 = 1.500,00 × 0,0675 + 1.200,00 × 0,0675 =
  # 101,25 + 81,00 = 182,25.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Diez_Reparto_Proporcional:
  definition result.foundation_and_association_donation_base equals $10,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $10,000.00
  definition result.donations_base_limit equals $1,350.00
  assertion result.donations_deduction = $182.25
```

```catala
#[test]
declaration scope Test_W2CB11_Diez_Limite_Cero:
  # Un margen agotado por las deducciones de los apartados 3 y 5 del art. 68 LIRPF deja la base
  # elegible en $0: la deducción es cero aunque haya donativos.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Diez_Limite_Cero:
  definition result.foundation_and_association_donation_base equals $1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0
  definition result.donations_base_limit equals $0
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB11_Diez_Limite_Un_Centimo:
  # $0.01 de margen: la base elegible es un céntimo y su 15 % son 0,0015, que no llega al céntimo.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Diez_Limite_Un_Centimo:
  definition result.foundation_and_association_donation_base equals $1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0
  definition result.donations_base_limit equals $0.01
  assertion result.donations_deduction = $0.00
```

## Clase `negative_money`: sin minoración negativa y sin compensar bases (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2CB11_Fundaciones_Negativa:
  # Una base de donativos negativa está fuera de dominio del llamador (ADR 003 §4.4) y no puede
  # restar de la cuota: la deducción queda en $0.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Fundaciones_Negativa:
  definition result.foundation_and_association_donation_base equals -$1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB11_Dos_Bases_Negativas:
  # Las dos bases en negativo: la base total se acota en $0 y la deducción también.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Dos_Bases_Negativas:
  definition result.foundation_and_association_donation_base equals -$1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals -$500.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB11_Base_Negativa_No_Compensa_La_Otra:
  # El suelo en $0 se aplica a cada sumando por separado (ADR 003 §4.1): la base negativa no reduce
  # la deducción de la positiva. El 12 % de 1.000,00 donados al Fondo son 120,00 y el factor vale
  # 1.0 porque la base total es 1.000,00.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Base_Negativa_No_Compensa_La_Otra:
  definition result.foundation_and_association_donation_base equals -$1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $1,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2CB11_Limite_Negativo:
  # Un margen negativo tampoco tiene encaje: se acota en $0 y la base elegible es cero aunque haya
  # 1.000,00 de donativos.
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction
scope Test_W2CB11_Limite_Negativo:
  definition result.foundation_and_association_donation_base equals $1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $500.00
  definition result.donations_base_limit equals -$500.00
  assertion result.donations_deduction = $0.00
```
