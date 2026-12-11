> Using Valencia_business_investment_deduction

# Tests de frontera — W2-CV-20. Deducción por inversión en acciones o participaciones de entidades nuevas (art. 4.Uno.z)

Los umbrales en dinero del ticket —6.600 y 15.000 euros— se prueban en `u-0.01`, `u` y `u+0.01`, y
la base de la deducción en `$0` y `$0.01`. Los dos topes cortan el resultado por arriba con
`Decimal.min` y se aplican antes del único redondeo del total (ADR 004 §10 y ADR 003 §3.d.1 y
`rounding_notes` del backlog), de modo que su `u+0.01` no es alcanzable como importe final: se prueba
con una inversión cuyo producto sin tope sería el céntimo superior y el tope lo devuelve al importe
legal. El tope de 6.600 euros se prueba sin el incremento del 15 %; el de 15.000 euros, con
`additional_increment_conditions_met` en `true`, y se contrasta con el mismo importe en `false` para
fijar que el incremento es opcional.

Los porcentajes del precepto —el 30 % del número 1 y el 15 % adicional del número 2— se ejercitan con
bases redondas (10.000 y 1.000 euros) y se comprueba que cada uno se aplica a la misma base y que el
total es la suma de los dos importes ya acotados. El «10 %» que figura en los umbrales del backlog no
pertenece a la letra z) —es el tipo de la letra y) del mismo apartado— y no se prueba aquí.

El incremento del 15 % acotado vale $14,999.99 en `u-0.01` y $15,000.00 en `u`; cuando el producto sin
tope sería $15,000.01, el tope lo deja en $15,000.00. El tope del 30 % deja el importe en $6,599.99 en
`u-0.01`, en $6,600.00 en `u` y en $6,600.00 cuando el producto sin tope sería $6,600.01.

El `$0` se prueba con la base a cero, con la base a un céntimo (cuyo 30 % son 0,003 y redondea a
cero), con una subvención que iguala o supera la inversión y con una inversión negativa. La clase de
entrada `negative_money` se cubre con esa inversión negativa, que es un dato fuera de dominio del
llamador y no puede producir una deducción negativa (ADR 003 §4.1).

Los importes esperados están calculados a mano desde el texto del art. 4.Uno.z), sin ejecutar el
módulo.

El caso de control del ADR 004 §10 fija la diferencia entre los dos redondeos posibles: con 21.999,92
euros de inversión, sin subvención y con las condiciones del número 2, la cadena exacta es
6.599,976 + 3.299,988 = 9.899,964, que redondea a **9.899,96**; redondear cada sumando por separado
daría 6.599,98 + 3.299,99 = 9.899,97 y es lo que este caso impide.

## Artículo 4.Uno.z).1 y .2 — 30 % con tope de 6.600 y 15 % adicional con tope de 15.000

```catala
#[test]
declaration scope Test_W2CV20_Coder_Sin_Incremento:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Sin_Incremento:
  # Art. 4.Uno.z).1: el 30 % de 10.000 euros son 3.000 y no concurre ninguna condición del número 2,
  # así que no hay incremento del 15 %.
  definition result.investment_amount equals $10,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Con_Incremento:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Con_Incremento:
  # Art. 4.Uno.z).2: con las condiciones cumplidas, al 30 % de 10.000 (3.000) se suma el 15 %
  # adicional sobre la misma base (1.500), ambos sin llegar a sus topes.
  definition result.investment_amount equals $10,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $4,500.00
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Porcentajes_Sobre_Misma_Base:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Porcentajes_Sobre_Misma_Base:
  # El 30 % de 1.000 son 300 y el 15 % adicional sobre la misma base son 150: el total es 450, no
  # un 45 % de una base distinta.
  definition result.investment_amount equals $1,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Control_ADR_004_10:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Control_ADR_004_10:
  # Caso de control del ADR 004 §10: el 30 % de 21.999,92 son 6.599,976 y el 15 % adicional sobre la
  # misma base son 3.299,988; ninguna llega a su tope y la suma 9.899,964 se redondea una sola vez a
  # 9.899,96. Con un redondeo por sumando el resultado sería 9.899,97.
  definition result.investment_amount equals $21,999.92
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $9,899.96
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Subvencion_Reduce_Base:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Subvencion_Reduce_Base:
  # Contrato congelado: la inversión computable excluye la parte financiada con subvenciones. De
  # 10.000 euros subvencionados con 2.000 quedan 8.000 y el 30 % son 2.400.
  definition result.investment_amount equals $10,000.00
  definition result.public_subsidy_amount equals $2,000.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $2,400.00
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Subvencion_Supera_Inversion:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Subvencion_Supera_Inversion:
  # Una subvención mayor que la inversión deja la base en cero, nunca en negativo (ADR 003 §4.1).
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidy_amount equals $7,000.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Base_Cero:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Base_Cero:
  # Base cero: ninguna cantidad invertida no genera deducción, ni siquiera con el incremento.
  definition result.investment_amount equals $0.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Base_Un_Centimo:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Base_Un_Centimo:
  # Primer punto positivo de la base: el 30 % de un céntimo son 0,003 y el único redondeo del total
  # deja cero.
  definition result.investment_amount equals $0.01
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Inversion_Negativa:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Inversion_Negativa:
  # Clase `negative_money`: una inversión negativa es un dato fuera de dominio del llamador y no
  # puede producir una deducción negativa; la base se acota en cero (ADR 003 §4.1).
  definition result.investment_amount equals -$1,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Tope_6600_U_Menos:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Tope_6600_U_Menos:
  # u - 0.01 del tope de 6.600 euros: el 30 % de 21.999,97 son 6.599,991, todavía por debajo del tope.
  definition result.investment_amount equals $21,999.97
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $6,599.99
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Tope_6600_U:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Tope_6600_U:
  # u del tope de 6.600 euros: el 30 % de 22.000 son exactamente los 6.600 euros del límite.
  definition result.investment_amount equals $22,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $6,600.00
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Tope_6600_U_Mas:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Tope_6600_U_Mas:
  # u + 0.01 del tope de 6.600 euros: el producto sin tope sería 6.600,01 y el límite lo devuelve a
  # 6.600,00. El resultado no puede pasar el límite legal, así que se cota también por arriba.
  definition result.investment_amount equals $22,000.03
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $6,600.00
  assertion result.business_investment_deduction < $6,600.01
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Tope_15000_U_Menos:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Tope_15000_U_Menos:
  # u - 0.01 del tope de 15.000 euros del incremento: el 30 % de 99.999,96 queda en el tope de
  # 6.600 y el 15 % adicional son 14.999,994, por debajo de su límite; el total es 21.599,99.
  definition result.investment_amount equals $99,999.96
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $21,599.99
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Tope_15000_U:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Tope_15000_U:
  # u del tope de 15.000 euros: el 15 % de 100.000 son exactamente los 15.000 del incremento, que se
  # suman a los 6.600 del número 1.
  definition result.investment_amount equals $100,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $21,600.00
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Tope_15000_U_Mas:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Tope_15000_U_Mas:
  # u + 0.01 del tope de 15.000 euros: el 15 % de 100.000,03 sería 15.000,0045 y el límite lo deja
  # en 15.000,00; el total no supera 21.600,00.
  definition result.investment_amount equals $100,000.03
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $21,600.00
  assertion result.business_investment_deduction < $21,600.01
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Tope_15000_Sin_Condiciones:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Tope_15000_Sin_Condiciones:
  # Con la misma inversión de 100.000 euros pero sin las condiciones del número 2, el incremento no
  # se aplica y solo queda el 30 % acotado en 6.600.
  definition result.investment_amount equals $100,000.00
  definition result.public_subsidy_amount equals $0.00
  definition result.additional_increment_conditions_met equals false
  assertion result.business_investment_deduction = $6,600.00
```

```catala
#[test]
declaration scope Test_W2CV20_Coder_Tope_15000_U_Mas_Exceso:
  output result scope Valencia_business_investment_deduction.ValenciaBusinessInvestmentDeduction

scope Test_W2CV20_Coder_Tope_15000_U_Mas_Exceso:
  # u + 0.01 del tope de 15.000 euros del incremento, escrito como resta en la entrada porque el
  # céntimo que excede el límite no es alcanzable como producto: el 15 % de una base en céntimos
  # tendría que dar 15.000,01 y ninguna base de dos decimales lo produce. La base computable es la
  # inversión menos la subvención pública —115.000,07 − $15,000.01 = 100.000,07—, cuyo 15 % son
  # 15.000,0105 y el límite lo devuelve a 15.000,00; el 30 % son 30.000,021 y su límite los deja en
  # 6.600,00, de modo que el total es 21.600,00 y no 21.600,02.
  definition result.investment_amount equals $115,000.07
  definition result.public_subsidy_amount equals $15,000.01
  definition result.additional_increment_conditions_met equals true
  assertion result.business_investment_deduction = $21,600.00
  assertion result.business_investment_deduction < $21,600.01
```
