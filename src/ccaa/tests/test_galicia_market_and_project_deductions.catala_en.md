> Using Galicia_market_and_project_deductions

# Tests de frontera — W2-GA-08. Deducción por inversión en el mercado alternativo bolsista
# (art. 5.Once) y en proyectos declarados de especial interés (art. 5.Veintiuno)

Los importes esperados están calculados a mano desde el Decreto Legislativo 1/2011, sin ejecutar
el módulo.

**Art. 5.Once (mercado alternativo bolsista).** La frontera de 4.000 euros del art. 5.Once.1 es el
tope de la deducción total, no de la base: el módulo acota a 4.000 euros el 15 % de la base y después
devuelve la cuarta parte, de modo que la frontera en la base está donde ese 15 % llega a 3.999,99
(26.666,60 euros), 4.000,00 (26.666,66 euros) y 4.000,01 euros (26.666,70 euros, que el tope devuelve
a 4.000,00). Los tres casos devuelven 1.000,00 euros porque un céntimo de diferencia en la deducción
total se diluye al dividir por cuatro; el caso que separa el tope de su ausencia es la base de
100.000 euros, que sin tope daría 3.750,00 euros. El importe `$0` se prueba en `$0` y en `$0.01`, y
la base de 4.000 euros —con sus dos céntimos vecinos— fija el producto del 15 % en los tres puntos
del umbral tal como lo declara el backlog.

**Art. 5.Veintiuno (proyectos de especial interés).** La base máxima de 10.000 euros por entidad se
prueba en 9.999,99, 10.000,00 y 10.000,01 euros, y el caso de 20.000 euros separa la base acotada
de la que no lo está (sin tope daría 4.000,00 euros). El importe `$0` se prueba en `$0` y en `$0.01`.

**Umbrales sin frontera de céntimos.** El 15 % y el 20 % son coeficientes que el texto fija y se
prueban por el importe que producen; el 10 % de participación y los tres años del art. 5.Once.2 son
requisitos que el llamador resume en `requirements_met`, de modo que el módulo no los compara; los
cuatro ejercicios del reparto se fijan con el divisor literal y se ven en que la cuarta parte es el
importe devuelto.

**Clase de entrada `zero_divisor`.** Las dos bases de deducción del ticket se llevan a `$0`: la base
cero no es un supuesto con resultado propio, sino un importe que el texto permite y que da una
deducción nula, y el divisor del reparto y el tope de 10.000 euros se comprueban con él sin que el
módulo tenga que dividir por cero.

## Art. 5.Once. Deducción por inversión en acciones del segmento de empresas en expansión del mercado alternativo bolsista

```catala
#[test]
declaration scope Test_W2GA08_Coder_Once_Base_Cero:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_W2GA08_Coder_Once_Base_Cero:
  # Importe `$0`: sin cantidades invertidas no hay deducción. Art. 5.Once.1.
  definition result.investment_deduction_base equals $0
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Once_Base_Un_Centimo:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_W2GA08_Coder_Once_Base_Un_Centimo:
  # El otro extremo del importe `$0`: un céntimo invertido da 0,0015 euros de deducción, que
  # se redondea a cero antes de repartir. Art. 5.Once.1.
  definition result.investment_deduction_base equals $0.01
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Once_Base_3_999_99:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_W2GA08_Coder_Once_Base_3_999_99:
  # u - 0,01 de la base de 4.000 euros del backlog: 15 % de 3.999,99 es 599,9985, que
  # redondea a 600,00 y se reparte en cuatro ejercicios de 150,00. Art. 5.Once.1.
  definition result.investment_deduction_base equals $3,999.99
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Once_Base_4_000_00:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_W2GA08_Coder_Once_Base_4_000_00:
  # u de la base de 4.000 euros: 15 % de 4.000,00 es 600,00, sin fracción de céntimo, y la
  # cuarta parte es 150,00. Art. 5.Once.1.
  definition result.investment_deduction_base equals $4,000.00
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Once_Base_4_000_01:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_W2GA08_Coder_Once_Base_4_000_01:
  # u + 0,01 de la base de 4.000 euros: 15 % de 4.000,01 es 600,0015, que redondea a 600,00
  # y da los mismos 150,00 por ejercicio. Art. 5.Once.1.
  definition result.investment_deduction_base equals $4,000.01
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Once_Total_3_999_99:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_W2GA08_Coder_Once_Total_3_999_99:
  # Límite de 4.000 euros, punto u - 0,01 de la deducción total: 15 % de 26.666,60 es
  # 3.999,99 exactos, el tope no actúa y la cuarta parte es 999,9975, que redondea a 1.000,00.
  # Art. 5.Once.1, primer párrafo, y párrafo segundo.
  definition result.investment_deduction_base equals $26,666.60
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Once_Total_4_000_00:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_W2GA08_Coder_Once_Total_4_000_00:
  # Límite de 4.000 euros, punto u de la deducción total: 15 % de 26.666,66 es 3.999,999,
  # que redondea a 4.000,00 y coincide con el tope. Art. 5.Once.1.
  definition result.investment_deduction_base equals $26,666.66
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Once_Total_4_000_01:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_W2GA08_Coder_Once_Total_4_000_01:
  # Límite de 4.000 euros, punto u + 0,01 de la deducción total: 15 % de 26.666,70 es
  # 4.000,005, que redondea a 4.000,01 y el tope devuelve a 4.000,00 (el redondeo del
  # producto precede a la aplicación del límite). Art. 5.Once.1.
  definition result.investment_deduction_base equals $26,666.70
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Once_Tope_Aplicado:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_W2GA08_Coder_Once_Tope_Aplicado:
  # Caso que separa el tope de su ausencia: el 15 % de 100.000 euros son 15.000,00 de
  # deducción total, pero el límite de 4.000 euros la deja en 4.000,00 y la cuarta parte en
  # 1.000,00. Sin tope la cuota del ejercicio sería 3.750,00. Art. 5.Once.1.
  definition result.investment_deduction_base equals $100,000.00
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Once_Fraccion_De_Centimo:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_W2GA08_Coder_Once_Fraccion_De_Centimo:
  # El reparto se hace una sola vez sobre el importe legal: 15 % de 16,67 es 2,5005, que
  # redondea a 2,50, y su cuarta parte es 0,625, que redondea a 0,63 (AGENTS.md §5.4 y
  # ADR 003 §3.d.1). Dividir el importe en `money` encadenaría dos redondeos.
  definition result.investment_deduction_base equals $16.67
  definition result.requirements_met equals true
  assertion result.expansion_market_investment_deduction = $0.63
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Once_Sin_Requisitos:
  output result scope Galicia_market_and_project_deductions.GaliciaExpansionMarketInvestmentDeduction
scope Test_W2GA08_Coder_Once_Sin_Requisitos:
  # Art. 5.Once.3: «El incumplimiento de los requisitos anteriores comporta la pérdida del
  # beneficio fiscal». Con una base que daría 150,00 euros por ejercicio, el incumplimiento
  # deja la deducción en cero.
  definition result.investment_deduction_base equals $4,000.00
  definition result.requirements_met equals false
  assertion result.expansion_market_investment_deduction = $0.00
```

## Art. 5.Veintiuno. Deducción por inversión en proyectos declarados de especial interés

```catala
#[test]
declaration scope Test_W2GA08_Coder_Veintiuno_Base_Cero:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_W2GA08_Coder_Veintiuno_Base_Cero:
  # Importe `$0`: sin cantidades invertidas no hay deducción, y el tope de 10.000 euros no
  # llega a aplicarse. Art. 5.Veintiuno.
  definition result.investment_deduction_base equals $0
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Veintiuno_Base_Un_Centimo:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_W2GA08_Coder_Veintiuno_Base_Un_Centimo:
  # El otro extremo del importe `$0`: el 20 % de 0,01 es 0,002, que redondea a cero.
  # Art. 5.Veintiuno.
  definition result.investment_deduction_base equals $0.01
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Veintiuno_Base_9_999_99:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_W2GA08_Coder_Veintiuno_Base_9_999_99:
  # u - 0,01 de la base máxima de 10.000 euros: el 20 % de 9.999,99 es 1.999,998, que
  # redondea a 2.000,00 sin que el tope intervenga. Art. 5.Veintiuno.
  definition result.investment_deduction_base equals $9,999.99
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Veintiuno_Base_10_000_00:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_W2GA08_Coder_Veintiuno_Base_10_000_00:
  # u de la base máxima de 10.000 euros: el 20 % de 10.000,00 son 2.000,00, que es la
  # deducción máxima por entidad y ejercicio. Art. 5.Veintiuno.
  definition result.investment_deduction_base equals $10,000.00
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Veintiuno_Base_10_000_01:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_W2GA08_Coder_Veintiuno_Base_10_000_01:
  # u + 0,01 de la base máxima: el céntimo que excede de 10.000 euros queda fuera de la base
  # y la deducción sigue en 2.000,00 (sin tope serían 2.000,002). Art. 5.Veintiuno.
  definition result.investment_deduction_base equals $10,000.01
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Veintiuno_Base_20_000_00:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_W2GA08_Coder_Veintiuno_Base_20_000_00:
  # Caso que separa la base acotada de la que no lo está: el 20 % de 20.000,00 serían
  # 4.000,00, pero la base máxima de 10.000 euros deja la deducción en 2.000,00.
  # Art. 5.Veintiuno.
  definition result.investment_deduction_base equals $20,000.00
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Veintiuno_Base_9_000_00:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_W2GA08_Coder_Veintiuno_Base_9_000_00:
  # Inversión holgada por debajo del tope: el 20 % de 9.000,00 son 1.800,00. Art. 5.Veintiuno.
  definition result.investment_deduction_base equals $9,000.00
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Veintiuno_Fraccion_De_Centimo:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_W2GA08_Coder_Veintiuno_Fraccion_De_Centimo:
  # Un solo producto sobre la base acotada y un solo redondeo: el 20 % de 9.500,03 es
  # 1.900,006, que redondea a 1.900,01 (ADR 003 §3.d.1). Art. 5.Veintiuno.
  definition result.investment_deduction_base equals $9,500.03
  definition result.requirements_met equals true
  assertion result.special_interest_project_investment_deduction = $1,900.01
```

```catala
#[test]
declaration scope Test_W2GA08_Coder_Veintiuno_Sin_Requisitos:
  output result scope Galicia_market_and_project_deductions.GaliciaSpecialInterestProjectInvestmentDeduction
scope Test_W2GA08_Coder_Veintiuno_Sin_Requisitos:
  # Sin proyecto declarado de especial interés ni objeto social exclusivo no hay deducción,
  # aunque la inversión llegue a la base máxima. Art. 5.Veintiuno.
  definition result.investment_deduction_base equals $10,000.00
  definition result.requirements_met equals false
  assertion result.special_interest_project_investment_deduction = $0.00
```
