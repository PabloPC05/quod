> Using LaRioja_tax_liability

# Tests (Coder) — W2-LR-16. Cuota íntegra y cuota líquida autonómicas de La Rioja

El módulo es un cierre de sumas y restas sobre importes que ya llegan redondeados al céntimo: las dos
cuotas íntegras del art. 73 LIRPF las publica `LaRioja_scale.LaRiojaGrossTax` (W2-LR-01) y aquí entran
como entradas. Los casos se agrupan por lo que cada uno fija: la estructura del art. 77.1 con el
reparto del 50 por ciento y la suma del art. 73, el ajuste del mínimo del art. 56.3 con su signo, el
único redondeo de la cadena, el suelo del art. 77.2 en sus tres puntos de frontera y los sumandos
fuera de dominio.

Los importes esperados están calculados a mano desde el texto fijado, sin ejecutar el módulo:

- **Art. 73.** La cuota íntegra es la suma de las dos cuotas que llegan: con 2.028,35 de la base
  general y 990,00 de la del ahorro, 3.018,35.
- **Art. 77.1.a).** La mitad de 1.000,00 son 500,00; la de 1.200,00, 600,00. Con un agregado impar la
  mitad no es un importe exacto en céntimos (1.000,01 → 500,005) y por eso se arrastra en `decimal`.
- **Art. 77.1.b).** La lista se suma tal cual, ya acotada cada elemento en `$0`: 150,00 + 250,50 =
  400,50.
- **Art. 77.2.** El suelo se prueba en el `$0,00` exacto —la regla del apartado 1 ya da cero y la
  excepción no cambia el importe—, un céntimo por encima (`$0,01`) y un céntimo por debajo, que es el
  único punto en que la excepción del apartado 2 actúa.

**El único redondeo de la cadena.** La resta se hace en `decimal` y se convierte a `money` una sola vez
(ADR 003 §3.d.1). Con 2.028,35 de cuota íntegra y una mitad de 500,005 la cuota líquida queda en
1.528,345 → 1.528,35; con una mitad de 500,015, en 1.528,335 → 1.528,34. La diferencia de un céntimo
en el agregado del art. 68 mueve la cuota líquida, que es lo que un doble redondeo escondería.

**Clases de entrada del ticket.** `negative_money`: la cuota íntegra general, el agregado del art. 68,
la lista de deducciones y el subtotal de los apartados 14 y 15 se prueban negativos —ninguno puede
aumentar la cuota ni producir una minoración negativa (ADR 003 §4.1)—. `empty_and_singleton_list`: la
lista `regional_deductions` se prueba vacía y con un solo importe, que son los dos extremos de su
recorrido.

El ticket no declara umbrales de frontera: el módulo no aplica ninguna escala ni ningún tope propio, y
el único punto que la letra fija es el cero del suelo del art. 77.2, que se prueba en `$0,00`, `$0,01`
y un céntimo por debajo.

## 1. Art. 73 y art. 77.1 — la estructura del cierre

```catala
#[test]
declaration scope Test_W2LR16_Coder_Cuota_Liquida_Estructura_Art_77_1:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Cuota_Liquida_Estructura_Art_77_1:
  definition result.general_base_regional_gross_tax equals $2,028.35
  definition result.savings_base_regional_gross_tax equals $990.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00]
  definition result.patronage_and_heritage_deductions_total equals $0.00
  # Art. 73: cada cuota se publica por separado y su suma es la cuota íntegra autonómica.
  assertion result.regional_general_gross_tax = $2,028.35
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $3,018.35
  # 3.018,35 − 500,00 (la mitad de 1.000,00, no los 1.000,00) − 300,00 − 0,00.
  assertion result.regional_net_tax_liability = $2,218.35
```

```catala
#[test]
declaration scope Test_W2LR16_Coder_Cuota_Liquida_Dos_Deducciones_Y_Mecenazgo:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Cuota_Liquida_Dos_Deducciones_Y_Mecenazgo:
  definition result.general_base_regional_gross_tax equals $2,028.35
  definition result.savings_base_regional_gross_tax equals $990.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,200.00
  definition result.regional_deductions equals [$150.00; $250.50]
  definition result.patronage_and_heritage_deductions_total equals $400.00
  # 3.018,35 − 600,00 − (150,00 + 250,50) − 400,00.
  assertion result.regional_net_tax_liability = $1,617.85
```

## 2. Art. 56.3 — el ajuste del mínimo, con su signo

```catala
#[test]
declaration scope Test_W2LR16_Coder_Ajuste_Del_Minimo_Cero:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Ajuste_Del_Minimo_Cero:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  # El mínimo autonómico coincide con el estatal: el ajuste del art. 56.3 es cero.
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_net_tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W2LR16_Coder_Ajuste_Del_Minimo_Positivo:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Ajuste_Del_Minimo_Positivo:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,900.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  # Art. 56.3: «incrementados [...] en los importes que [...] hayan sido aprobados por la Comunidad
  # Autónoma». 5.900,00 − 5.550,00.
  assertion result.regional_allowance_adjustment = $350.00
```

```catala
#[test]
declaration scope Test_W2LR16_Coder_Ajuste_Del_Minimo_Negativo:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Ajuste_Del_Minimo_Negativo:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,450.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  # «disminuidos»: la diferencia se publica con su signo y sin recorte.
  assertion result.regional_allowance_adjustment = -$100.00
```

## 3. El único redondeo de la cadena — medio céntimo en la mitad del art. 68

```catala
#[test]
declaration scope Test_W2LR16_Coder_Medio_Centimo_Sube:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Medio_Centimo_Sube:
  definition result.general_base_regional_gross_tax equals $2,028.35
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  # La mitad de 1.000,01 es 500,005: se arrastra en `decimal` y no se redondea antes de restar.
  definition result.article_68_2_to_68_5_deductions equals $1,000.01
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  # 2.028,35 − 500,005 = 1.528,345 → 1.528,35, el único redondeo (medio céntimo hacia arriba).
  assertion result.regional_net_tax_liability = $1,528.35
```

```catala
#[test]
declaration scope Test_W2LR16_Coder_Medio_Centimo_Baja:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Medio_Centimo_Baja:
  definition result.general_base_regional_gross_tax equals $2,028.35
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.03
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  # 2.028,35 − 500,015 = 1.528,335 → 1.528,34: con dos redondeos la cuota no bajaría.
  assertion result.regional_net_tax_liability = $1,528.34
```

## 4. Art. 77.2 — el suelo de la cuota líquida en sus tres puntos

```catala
#[test]
declaration scope Test_W2LR16_Coder_Suelo_Cero_Exacto:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Suelo_Cero_Exacto:
  definition result.general_base_regional_gross_tax equals $800.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$500.00]
  definition result.patronage_and_heritage_deductions_total equals $300.00
  # 800,00 − 0,00 − 500,00 − 300,00 = 0,00: la cuota líquida queda en cero y el apartado 2 no actúa,
  # porque la excepción solo cubre el resultado estrictamente negativo.
  assertion result.regional_net_tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W2LR16_Coder_Suelo_Un_Centimo_Por_Encima:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Suelo_Un_Centimo_Por_Encima:
  definition result.general_base_regional_gross_tax equals $800.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$499.99]
  definition result.patronage_and_heritage_deductions_total equals $300.00
  # 800,00 − 499,99 − 300,00 = 0,01.
  assertion result.regional_net_tax_liability = $0.01
```

```catala
#[test]
declaration scope Test_W2LR16_Coder_Suelo_Un_Centimo_Por_Debajo:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Suelo_Un_Centimo_Por_Debajo:
  definition result.general_base_regional_gross_tax equals $800.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$500.00]
  definition result.patronage_and_heritage_deductions_total equals $300.01
  # 800,00 − 500,00 − 300,01 = −0,01: el apartado 2 recorta la cuota líquida a cero.
  assertion result.regional_net_tax_liability = $0.00
```

## 5. Clases de entrada — importes negativos y los dos extremos de la lista

```catala
#[test]
declaration scope Test_W2LR16_Coder_Cuota_Integra_General_Negativa:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Cuota_Integra_General_Negativa:
  definition result.general_base_regional_gross_tax equals -$1,234.56
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  # `negative_money`: una cuota íntegra negativa es un dato fuera de dominio; no resta deducciones a
  # favor del contribuyente y el suelo del art. 77.2 la deja en cero.
  assertion result.regional_gross_tax = -$1,234.56
  assertion result.regional_net_tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W2LR16_Coder_Deducciones_Negativas_No_Suman:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Deducciones_Negativas_No_Suman:
  definition result.general_base_regional_gross_tax equals $2,028.35
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  # `negative_money`: un agregado del art. 68 negativo, una deducción autonómica negativa y un
  # subtotal de mecenazgo negativo. Los tres se acotan en $0 y no aumentan la cuota líquida
  # (ADR 003 §4.1).
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals [-$300.00]
  definition result.patronage_and_heritage_deductions_total equals -$100.00
  assertion result.regional_net_tax_liability = $2,028.35
```

```catala
#[test]
declaration scope Test_W2LR16_Coder_Lista_Vacia:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Lista_Vacia:
  definition result.general_base_regional_gross_tax equals $2,028.35
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  # `empty_and_singleton_list`: sin deducciones autonómicas la lista está vacía y la suma vale cero.
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  # 2.028,35 − 500,00 − 0,00.
  assertion result.regional_net_tax_liability = $1,528.35
```

```catala
#[test]
declaration scope Test_W2LR16_Coder_Lista_De_Un_Elemento:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Lista_De_Un_Elemento:
  definition result.general_base_regional_gross_tax equals $2,028.35
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  # `empty_and_singleton_list`: el otro extremo del recorrido, una sola deducción autonómica.
  definition result.regional_deductions equals [$1,000.00]
  definition result.patronage_and_heritage_deductions_total equals $0.00
  # 2.028,35 − 0,00 − 1.000,00.
  assertion result.regional_net_tax_liability = $1,028.35
```

## 6. Los ceros de la cadena

```catala
#[test]
declaration scope Test_W2LR16_Coder_Todo_En_Cero:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Todo_En_Cero:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W2LR16_Coder_Cuota_Integra_Un_Centimo:
  output result scope LaRioja_tax_liability.LaRiojaTaxLiability

scope Test_W2LR16_Coder_Cuota_Integra_Un_Centimo:
  definition result.general_base_regional_gross_tax equals $0.01
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  definition result.patronage_and_heritage_deductions_total equals $0.00
  # El céntimo siguiente al cero de la cuota íntegra: nada que restar y nada que acotar.
  assertion result.regional_gross_tax = $0.01
  assertion result.regional_net_tax_liability = $0.01
```
