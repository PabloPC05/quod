> Using Murcia_housing_deductions

# Tests (Coder) — W2-MU-02. Deducciones por adquisición de vivienda habitual: jóvenes de hasta 40 años y familias numerosas

Los umbrales del ticket se prueban en sus tres puntos de frontera (`u - 0,01`, `u`, `u + 0,01`) y las
dos bases en `$0` y en `$0.01`:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$40,000.00` | art. 1.Uno.1, «cuya base imponible sea inferior a 40.000 euros» | base imponible general del art. 1.Uno | deducción en 39.999,99 €; `$0` en 40.000,00 € y en 40.000,01 € («inferior a» es `<`, ADR 003 §1.1) |
| `$1,800.00` | art. 1.Uno.1, «siempre que la base imponible del ahorro no supere los 1.800 euros» | base imponible del ahorro | deducción en 1.799,99 € y en 1.800,00 €; `$0` en 1.800,01 € («no supere» es `<=`) |
| `$9,040.00` | art. 1.Uno.6, base máxima | base de la deducción del art. 1.Uno | 300,00 € en los tres puntos, porque el 5 % de la base acotada (452,00 €) queda absorbido por el tope de 300 €; el efecto de la base máxima se ve con la minoración estatal (8.940,00 € de base estatal dan una base máxima de 100,00 € y una deducción de 5,00 €) |
| `$300.00` | art. 1.Uno.6, párrafo segundo, tope del importe | importe de la deducción del art. 1.Uno | 299,99 € con 5.999,80 € de cantidades; 300,00 € con 6.000,00 €; y 300,00 € con 6.000,20 €, donde el producto sin tope es `$300.01` y el tope lo absorbe |
| `$5,000.00` | art. 1.Quince.2, base máxima | base de la deducción del art. 1.Quince | 500,00 € en los tres puntos con categoría general (el 10 % de 4.999,99 € es 499,999 y redondea a 500,00) y 750,00 € con categoría especial |
| `5 %` | art. 1.Uno.1 | coeficiente del art. 1.Uno | 61,73 € con 1.234,56 € de cantidades satisfechas |
| `10 %` | art. 1.Quince.1, categoría general | coeficiente del art. 1.Quince | 123,46 € con 1.234,56 € de cantidades |
| `15 %` | art. 1.Quince.1, categoría especial | coeficiente del art. 1.Quince | 185,18 € con 1.234,56 € de cantidades |

Las dos bases se prueban además en `$0` y en `$0.01`: el 5 % y el 10 % de un céntimo no llegan al
céntimo de deducción y las dos salidas quedan en `$0.00`.

El tope de 300 euros corta el resultado por arriba, así que el punto `u + 0,01` de ese umbral solo se
ve en el producto sin tope: 5.999,80 euros de cantidades dan `$299.99` de deducción, 6.000,00 euros
dan `$300.00` exactos y 6.000,20 euros dan un producto de `$300.01` que el tope devuelve a `$300.00`.
La base máxima de 9.040 euros no es un tope del importe sino una cota de la base, y por eso sus tres
puntos se ven directamente en las cantidades satisfechas.

La clase de entrada del ticket (`negative_money`) se cubre con una base imponible general negativa
—supuesto legal de los arts. 48.a) y 50.3 LIRPF, que se conserva con su signo y no altera el
cumplimiento del límite (ADR 003 §4.1)— y con cantidades satisfechas negativas, que son un dato fuera
de dominio del llamador y dejan la deducción en `$0.00` porque ninguna deducción en cuota puede ser
negativa.

Los importes esperados están calculados a mano desde los arts. 1.Uno y 1.Quince, con una sola
conversión a `money` por deducción (ADR 003 §3.c.1 y §3.d.1): art. 1.Uno,
`min(5 % × min(cantidades; max(0; 9.040 − base estatal)); 300)`; art. 1.Quince,
`10 % o 15 % × min(cantidades; 5.000)`.

## 1. Artículo 1.Uno — base imponible general de 40.000 euros

```catala
#[test]
declaration scope Test_W2MU02_Uno_Base_General_Frontera_Inferior:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_General_Frontera_Inferior:
  # Frontera `u - 0,01`: 39.999,99 euros de base imponible general están por debajo de 40.000 y el
  # 5 % de 1.000,00 euros son 50,00 euros.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $50.00

#[test]
declaration scope Test_W2MU02_Uno_Base_General_En_El_Umbral:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_General_En_El_Umbral:
  # Frontera `u`: «sea inferior a 40.000 euros» excluye el valor exacto (ADR 003 §1.1), así que
  # 40.000,00 euros de base imponible general no dan derecho a la deducción.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $0.00

#[test]
declaration scope Test_W2MU02_Uno_Base_General_Frontera_Superior:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_General_Frontera_Superior:
  # Frontera `u + 0,01`: 40.000,01 euros quedan fuera del supuesto legal.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $0.00
```

## 2. Artículo 1.Uno — base imponible del ahorro de 1.800 euros

```catala
#[test]
declaration scope Test_W2MU02_Uno_Base_Ahorro_Frontera_Inferior:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_Ahorro_Frontera_Inferior:
  # Frontera `u - 0,01`: 1.799,99 euros de base del ahorro no superan el límite.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,799.99
  assertion result.housing_investment_deduction = $50.00

#[test]
declaration scope Test_W2MU02_Uno_Base_Ahorro_En_El_Umbral:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_Ahorro_En_El_Umbral:
  # Frontera `u`: «no supere los 1.800 euros» incluye el valor exacto (ADR 003 §1.1).
  definition result.housing_investment_amounts equals $1,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,800.00
  assertion result.housing_investment_deduction = $50.00

#[test]
declaration scope Test_W2MU02_Uno_Base_Ahorro_Frontera_Superior:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_Ahorro_Frontera_Superior:
  # Frontera `u + 0,01`: 1.800,01 euros superan el límite y anulan la deducción.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,800.01
  assertion result.housing_investment_deduction = $0.00
```

## 3. Artículo 1.Uno — base máxima de 9.040 euros (art. 1.Uno.6)

```catala
#[test]
declaration scope Test_W2MU02_Uno_Base_Maxima_Frontera_Inferior:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_Maxima_Frontera_Inferior:
  # Frontera `u - 0,01`: 9.039,99 × 5 % son 451,9995 -> 452,00 euros, que el tope de 300 euros
  # reduce a 300,00. Sin el tope serían 452,00 y no 450,00, de modo que la base no se acota aquí.
  definition result.housing_investment_amounts equals $9,039.99
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $300.00

#[test]
declaration scope Test_W2MU02_Uno_Base_Maxima_En_El_Umbral:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_Maxima_En_El_Umbral:
  # Frontera `u`: 9.040,00 × 5 % son 452,00 euros, absorbidos por el tope de 300,00.
  definition result.housing_investment_amounts equals $9,040.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $300.00

#[test]
declaration scope Test_W2MU02_Uno_Base_Maxima_Frontera_Superior:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_Maxima_Frontera_Superior:
  # Frontera `u + 0,01`: 9.040,01 se acotan en 9.040,00 y el resultado vuelve a 300,00.
  definition result.housing_investment_amounts equals $9,040.01
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $300.00
```

## 4. Artículo 1.Uno — minoración de la base máxima por la base de la deducción estatal

```catala
#[test]
declaration scope Test_W2MU02_Uno_Minoracion_Estatal_Deja_Base_De_100:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Minoracion_Estatal_Deja_Base_De_100:
  # Art. 1.Uno.6: 9.040,00 − 8.940,00 = 100,00 euros de base máxima; el 5 % son 5,00 euros, muy por
  # debajo del tope, y así se ve que la cota de la base y no del producto.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.state_housing_deduction_base equals $8,940.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $5.00

#[test]
declaration scope Test_W2MU02_Uno_Base_Estatal_Igual_Al_Limite:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_Estatal_Igual_Al_Limite:
  # Art. 1.Uno.6: si la base estatal consume los 9.040,00 euros, la diferencia es 0,00 y no hay
  # deducción.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.state_housing_deduction_base equals $9,040.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $0.00

#[test]
declaration scope Test_W2MU02_Uno_Base_Estatal_Supera_El_Limite:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_Estatal_Supera_El_Limite:
  # Art. 1.Uno.6: «sin que en ningún caso la diferencia pueda ser negativa»: con 12.000,00 euros de
  # base estatal la base máxima es 0,00 y no −2.960,00 (ADR 003 §4.1).
  definition result.housing_investment_amounts equals $5,000.00
  definition result.state_housing_deduction_base equals $12,000.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $0.00
```

## 5. Artículo 1.Uno — tope de 300 euros del importe (art. 1.Uno.6, párrafo segundo)

```catala
#[test]
declaration scope Test_W2MU02_Uno_Tope_300_Frontera_Inferior:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Tope_300_Frontera_Inferior:
  # Frontera `u - 0,01`: 5.999,80 × 5 % son 299,99 euros, por debajo del tope.
  definition result.housing_investment_amounts equals $5,999.80
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $299.99

#[test]
declaration scope Test_W2MU02_Uno_Tope_300_En_El_Umbral:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Tope_300_En_El_Umbral:
  # Frontera `u`: 6.000,00 × 5 % son 300,00 euros exactos.
  definition result.housing_investment_amounts equals $6,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $300.00

#[test]
declaration scope Test_W2MU02_Uno_Tope_300_Frontera_Superior:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Tope_300_Frontera_Superior:
  # Frontera `u + 0,01`: el producto sin tope es `$300.01` (6.000,20 × 5 % = 300,010 arrastrados en
  # `decimal`, ADR 003 §3.d.1) y el tope lo devuelve a 300,00. Un tope corta por arriba, así que su
  # punto superior solo existe antes del tope: el importe deducible es 300,00 y no 300,01.
  definition result.housing_investment_amounts equals $6,000.20
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $300.00
```

## 6. Artículo 1.Uno — el 5 por 100 y la fecha de devengo

```catala
#[test]
declaration scope Test_W2MU02_Uno_Tipo_Del_Cinco_Por_Ciento:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Tipo_Del_Cinco_Por_Ciento:
  # Art. 1.Uno.1: 1.234,56 × 5 % = 61,728 -> 61,73 euros con un solo redondeo al céntimo.
  definition result.housing_investment_amounts equals $1,234.56
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $61.73

#[test]
declaration scope Test_W2MU02_Uno_Edad_40_Anos_Exactos:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Edad_40_Anos_Exactos:
  # Art. 1.Uno.1: «cuya edad sea igual o inferior a 40 años» es `<= 40` (ADR 003 §1.1). Quien nace
  # el 15 de junio de 1986 cumple 40 años el 15 de junio de 2026 y todavía puede deducir.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $50.00

#[test]
declaration scope Test_W2MU02_Uno_Edad_41_Anos:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Edad_41_Anos:
  # Art. 1.Uno.1: 41 años a la fecha de devengo quedan fuera del supuesto.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1985-06-15|
  definition result.accrual_date equals |2026-06-15|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $0.00
```

## 7. Artículo 1.Uno — base en cero, en un céntimo y en negativo

```catala
#[test]
declaration scope Test_W2MU02_Uno_Base_Cero:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_Cero:
  # Base en `$0`: el 5 % de 0,00 son 0,00.
  definition result.housing_investment_amounts equals $0.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $0.00

#[test]
declaration scope Test_W2MU02_Uno_Base_Un_Centimo:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_Un_Centimo:
  # Base en `$0.01`: el 5 % de un céntimo es 0,0005 y no llega al céntimo de deducción.
  definition result.housing_investment_amounts equals $0.01
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $0.00

#[test]
declaration scope Test_W2MU02_Uno_Cantidades_Negativas:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Cantidades_Negativas:
  # Clase `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio, y ninguna
  # deducción en cuota puede ser negativa (ADR 003 §4.1).
  definition result.housing_investment_amounts equals -$500.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $0.00

#[test]
declaration scope Test_W2MU02_Uno_Base_General_Negativa:
  output result scope Murcia_housing_deductions.MurciaHousingInvestmentDeduction

scope Test_W2MU02_Uno_Base_General_Negativa:
  # Clase `negative_money`: la base imponible general negativa es un supuesto legal (arts. 48.a y
  # 50.3 LIRPF) que se conserva con su signo; el límite de 40.000 euros se cumple y la deducción se
  # calcula sobre las cantidades satisfechas.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.state_housing_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$4,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.housing_investment_deduction = $50.00
```

## 8. Artículo 1.Quince — base máxima de 5.000 euros

```catala
#[test]
declaration scope Test_W2MU02_Quince_Base_Maxima_Frontera_Inferior:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction

scope Test_W2MU02_Quince_Base_Maxima_Frontera_Inferior:
  # Frontera `u - 0,01`: 4.999,99 × 10 % = 499,999 -> 500,00 euros con un solo redondeo.
  definition result.housing_acquisition_amounts equals $4,999.99
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $500.00

#[test]
declaration scope Test_W2MU02_Quince_Base_Maxima_En_El_Umbral:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction

scope Test_W2MU02_Quince_Base_Maxima_En_El_Umbral:
  # Frontera `u`: 5.000,00 × 10 % = 500,00 euros exactos, categoría general.
  definition result.housing_acquisition_amounts equals $5,000.00
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $500.00

#[test]
declaration scope Test_W2MU02_Quince_Base_Maxima_Frontera_Superior:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction

scope Test_W2MU02_Quince_Base_Maxima_Frontera_Superior:
  # Frontera `u + 0,01`: 5.000,01 se acotan en 5.000,00 y el 10 % vuelve a dar 500,00.
  definition result.housing_acquisition_amounts equals $5,000.01
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $500.00

#[test]
declaration scope Test_W2MU02_Quince_Base_Maxima_Categoria_Especial:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction

scope Test_W2MU02_Quince_Base_Maxima_Categoria_Especial:
  # Art. 1.Quince.1 y 2: la categoría especial aplica el 15 % sobre la misma base máxima de 5.000,00
  # euros, es decir 750,00 euros.
  definition result.housing_acquisition_amounts equals $5,000.00
  definition result.large_family_category equals Special
  assertion result.large_family_housing_deduction = $750.00

#[test]
declaration scope Test_W2MU02_Quince_Base_Maxima_Absorbe_El_Exceso:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction

scope Test_W2MU02_Quince_Base_Maxima_Absorbe_El_Exceso:
  # El tope de la base visto desde arriba: 8.000,00 euros de cantidades se acotan en 5.000,00 y la
  # deducción especial es 750,00 euros y no 1.200,00.
  definition result.housing_acquisition_amounts equals $8,000.00
  definition result.large_family_category equals Special
  assertion result.large_family_housing_deduction = $750.00
```

## 9. Artículo 1.Quince — porcentajes del 10 % y del 15 %

```catala
#[test]
declaration scope Test_W2MU02_Quince_Tipo_Del_Diez_Por_Ciento:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction

scope Test_W2MU02_Quince_Tipo_Del_Diez_Por_Ciento:
  # Art. 1.Quince.1, categoría general: 1.234,56 × 10 % = 123,456 -> 123,46 euros.
  definition result.housing_acquisition_amounts equals $1,234.56
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $123.46

#[test]
declaration scope Test_W2MU02_Quince_Tipo_Del_Quince_Por_Ciento:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction

scope Test_W2MU02_Quince_Tipo_Del_Quince_Por_Ciento:
  # Art. 1.Quince.1, categoría especial: 1.234,56 × 15 % = 185,184 -> 185,18 euros.
  definition result.housing_acquisition_amounts equals $1,234.56
  definition result.large_family_category equals Special
  assertion result.large_family_housing_deduction = $185.18
```

## 10. Artículo 1.Quince — base en cero, en un céntimo y en negativo

```catala
#[test]
declaration scope Test_W2MU02_Quince_Base_Cero:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction

scope Test_W2MU02_Quince_Base_Cero:
  # Base en `$0`: el 10 % y el 15 % de 0,00 son 0,00.
  definition result.housing_acquisition_amounts equals $0.00
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $0.00

#[test]
declaration scope Test_W2MU02_Quince_Base_Un_Centimo:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction

scope Test_W2MU02_Quince_Base_Un_Centimo:
  # Base en `$0.01`: el 15 % de un céntimo es 0,0015 y no llega al céntimo de deducción.
  definition result.housing_acquisition_amounts equals $0.01
  definition result.large_family_category equals Special
  assertion result.large_family_housing_deduction = $0.00

#[test]
declaration scope Test_W2MU02_Quince_Cantidades_Negativas:
  output result scope Murcia_housing_deductions.MurciaLargeFamilyHousingDeduction

scope Test_W2MU02_Quince_Cantidades_Negativas:
  # Clase `negative_money`: una cantidad satisfecha negativa deja la deducción en `$0` (ADR 003 §4.1).
  definition result.housing_acquisition_amounts equals -$1,000.00
  definition result.large_family_category equals General
  assertion result.large_family_housing_deduction = $0.00
```
