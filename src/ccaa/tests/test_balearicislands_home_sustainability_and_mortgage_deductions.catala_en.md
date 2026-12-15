> Using BalearicIslands_home_sustainability_and_mortgage_deductions
> Using Fiscal_types

# Tests de frontera — W2-IB-03. Deducción por inversiones de mejora de la sostenibilidad de la
# vivienda habitual y deducción temporal por el incremento del coste de préstamos hipotecarios a
# tipo variable (arts. 3 y 3 quater)

Los cuatro umbrales en dinero del texto legal se prueban en `u-0.01`, `u` y `u+0.01`: el tope de
10.000 euros de la base del art. 3.2, los límites de base imponible total de 33.000 euros
(tributación individual) y 52.800 euros (tributación conjunta) que repiten el art. 3.4 y el
art. 3 quater.4, y el tope de 400 euros por contribuyente del art. 3 quater.1, condición 2.ª. El
umbral `$0` se prueba en `$0` y en `$0.01`, que es el suelo de la diferencia de intereses del art. 3
quater y el suelo de la deducción del art. 3. El 50 % del art. 3.1 no es un umbral sino el tipo
aplicable: se fija en su valor exacto (2.000 euros de inversión dan 1.000) y en el céntimo que hace
ver que el porcentaje se aplica sobre la base ya acotada.

Los importes esperados están calculados a mano desde el texto del art. 3 y del art. 3 quater, sin
ejecutar el módulo. Las dos cadenas son `50 % × min(importe satisfecho; 10.000)` en el art. 3 y
`min(intereses 2026 − intereses 2025; 400)` en el art. 3 quater, cada una con una sola conversión a
`money` y el resultado acotado en `$0` (ADR 003 §3.c.1, §3.d.1 y §4.1).

La clase de entrada del ticket se cubre así: `negative_money`, con una inversión satisfecha negativa
y con intereses abonados negativos, que dejan las dos deducciones en `$0` sin devolver un importe
negativo (ADR 003 §4.1), y con el caso del art. 3 quater en que los intereses de 2025 superan a los
de 2026, donde el suelo y el propio texto coinciden. El ticket no declara `boundary_dates`,
`zero_divisor` ni listas: ninguno de los dos artículos usa fechas, divisores ni colecciones.

## Artículo 3. Deducción por inversiones de mejora de la sostenibilidad de la vivienda habitual

```catala
#[test]
declaration scope Test_W2IB03_1_Base_Cero:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Base_Cero:
  definition result.investment_amount equals $0
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Base de la deducción en `$0`: el 50 % es 0 y la deducción no llega al céntimo.
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Base_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Base_Un_Centimo:
  definition result.investment_amount equals $0.01
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # `$0.01` de inversión: el 50 % son 0,005 euros y la conversión única a `money` redondea a céntimos alejándose de cero (ADR 003 §3.d.1), es decir 0,01.
  assertion result.sustainability_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2IB03_1_Porcentaje_La_Mitad:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Porcentaje_La_Mitad:
  definition result.investment_amount equals $2,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # El art. 3.1 es «una deducción del 50% del importe de las inversiones»: la mitad exacta de 2.000.
  assertion result.sustainability_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Tope_Base_Menos_Dos_Centimos:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Tope_Base_Menos_Dos_Centimos:
  definition result.investment_amount equals $9,999.98
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Por debajo del tope del art. 3.2 la base es el importe satisfecho: la mitad de 9.999,98.
  assertion result.sustainability_investment_deduction = $4,999.99
```

```catala
#[test]
declaration scope Test_W2IB03_1_Tope_Base_Menos_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Tope_Base_Menos_Un_Centimo:
  definition result.investment_amount equals $9,999.99
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # La mitad de 9.999,99 son 4.999,995 euros: el tope no actúa y el redondeo único de la conversión a `money` lo lleva a 5.000,00 (ADR 003 §3.d.1).
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Tope_Base_Exacto:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Tope_Base_Exacto:
  definition result.investment_amount equals $10,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Art. 3.2: la base es «el importe realmente satisfecho», «con un límite máximo de 10.000 euros por periodo impositivo». En el límite exacto la base es 10.000 y la deducción 5.000.
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Tope_Base_Mas_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Tope_Base_Mas_Un_Centimo:
  definition result.investment_amount equals $10,000.01
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un céntimo por encima del tope: la base se queda en 10.000 y el céntimo no se deduce.
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Tope_Base_Muy_Por_Encima:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Tope_Base_Muy_Por_Encima:
  definition result.investment_amount equals $30,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # El 50 % de 30.000 serían 15.000, pero la base máxima de 10.000 del art. 3.2 corta en 5.000.
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Inversion_Negativa:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Inversion_Negativa:
  definition result.investment_amount equals -$1,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Una inversión satisfecha negativa no puede producir una deducción negativa: el suelo del ADR 003 §4.1 la deja en 0,00.
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Sin_Mejora_Energetica:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Sin_Mejora_Energetica:
  definition result.investment_amount equals $10,000
  definition result.energy_rating_improved equals false
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Art. 3.3: «se mejorará como mínimo en un nivel la calificación de la eficiencia energética de la vivienda habitual». Sin esa mejora no hay deducción.
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Arrendador_Sin_Requisitos:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Arrendador_Sin_Requisitos:
  definition result.investment_amount equals $10,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Art. 3.4, párrafos segundo y siguientes: si el contribuyente es el arrendador, los cuatro requisitos son condición de la deducción.
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Limite_Individual_Menos_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Limite_Individual_Menos_Un_Centimo:
  definition result.investment_amount equals $10,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un céntimo por debajo del límite de 33.000 euros del art. 3.4: la base imponible total no lo supera y la deducción se aplica entera.
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Limite_Individual_Exacto:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Limite_Individual_Exacto:
  definition result.investment_amount equals $10,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # «No podrá superar el importe de 33.000 euros» es `<=` (ADR 003 §1.1): la base imponible total igual al límite sí da derecho.
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Limite_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Limite_Individual_Mas_Un_Centimo:
  definition result.investment_amount equals $10,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un céntimo por encima del límite individual: la deducción se queda en 0,00.
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Limite_Suma_De_Bases:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Limite_Suma_De_Bases:
  definition result.investment_amount equals $10,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $3,000
  definition result.filing_mode equals Individual
  # La «base imponible total» del art. 3.4 es la suma de la base imponible general y la del ahorro (arts. 47 y 48 LIRPF): 30.000 + 3.000 son exactamente el límite individual.
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Limite_Conjunta_Menos_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Limite_Conjunta_Menos_Un_Centimo:
  definition result.investment_amount equals $10,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # En tributación conjunta el límite del art. 3.4 es de 52.800 euros: un céntimo por debajo da derecho a la deducción.
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Limite_Conjunta_Exacto:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Limite_Conjunta_Exacto:
  definition result.investment_amount equals $10,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # El límite de la declaración conjunta es 52.800 euros y el importe exacto no lo supera.
  assertion result.sustainability_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Limite_Conjunta_Mas_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Limite_Conjunta_Mas_Un_Centimo:
  definition result.investment_amount equals $10,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # Un céntimo por encima del límite conjunto: la deducción se queda en 0,00.
  assertion result.sustainability_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB03_1_Conjunta_Supera_El_Limite_Individual:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsSustainabilityInvestmentDeduction
scope Test_W2IB03_1_Conjunta_Supera_El_Limite_Individual:
  definition result.investment_amount equals $10,000
  definition result.energy_rating_improved equals true
  definition result.landlord_requirements_met equals true
  definition result.general_tax_base equals $40,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # Con 40.000 euros de base imponible total la declaración conjunta sigue por debajo de su límite de 52.800: el de 33.000 euros no se aplica.
  assertion result.sustainability_investment_deduction = $5,000.00
```

## Artículo 3 quater. Deducción por el incremento del coste de préstamos hipotecarios a tipo variable

```catala
#[test]
declaration scope Test_W2IB03_2_Sin_Incremento:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Sin_Incremento:
  definition result.interest_paid_in_tax_year equals $3,000
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # El suelo del art. 3 quater.1, condición 2.ª, en `$0`: sin diferencia entre 2026 y 2025 no hay deducción.
  assertion result.variable_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Incremento_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Incremento_Un_Centimo:
  definition result.interest_paid_in_tax_year equals $3,000.01
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # Un céntimo de incremento es un céntimo de deducción: la diferencia del art. 3 quater.1 no tiene mínimo exento.
  assertion result.variable_mortgage_interest_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2IB03_2_Incremento_Por_Encima_Del_Suelo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Incremento_Por_Encima_Del_Suelo:
  definition result.interest_paid_in_tax_year equals $3,200
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # «La diferencia entre los intereses abonados el año 2026 y los intereses abonados el 2025»: 200 euros, por debajo del tope de 400.
  assertion result.variable_mortgage_interest_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Tope_Menos_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Tope_Menos_Un_Centimo:
  definition result.interest_paid_in_tax_year equals $3,399.99
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # Incremento de 399,99 euros: un céntimo por debajo del tope del art. 3 quater.1, condición 2.ª.
  assertion result.variable_mortgage_interest_deduction = $399.99
```

```catala
#[test]
declaration scope Test_W2IB03_2_Tope_Exacto:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Tope_Exacto:
  definition result.interest_paid_in_tax_year equals $3,400
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # «Con el límite máximo de 400 euros por contribuyente»: el incremento igual al tope se deduce entero.
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Tope_Mas_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Tope_Mas_Un_Centimo:
  definition result.interest_paid_in_tax_year equals $3,400.01
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # Incremento de 400,01 euros: el tope corta el céntimo de exceso.
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Tope_Muy_Por_Encima:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Tope_Muy_Por_Encima:
  definition result.interest_paid_in_tax_year equals $5,000
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # Un incremento de 2.000 euros se queda en los 400 del tope, que es «por contribuyente» y no se prorratea.
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Intereses_Que_Bajan:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Intereses_Que_Bajan:
  definition result.interest_paid_in_tax_year equals $3,000
  definition result.interest_paid_in_previous_year equals $3,500
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # Si los intereses de 2025 superan a los de 2026 no hay «incremento del coste» que compensar: la resta negativa se acota en 0,00 (ADR 003 §4.1).
  assertion result.variable_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Intereses_Abonados_Negativos:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Intereses_Abonados_Negativos:
  definition result.interest_paid_in_tax_year equals -$1,000
  definition result.interest_paid_in_previous_year equals $0
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # Unos intereses abonados negativos dejan la deducción en 0,00 por el suelo del ADR 003 §4.1, sin devolver un importe negativo.
  assertion result.variable_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Sin_Certificado_Bancario:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Sin_Certificado_Bancario:
  definition result.interest_paid_in_tax_year equals $3,400
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals false
  # Art. 3 quater.3: «El incremento del coste ... debe justificarse mediante un certificado bancario». Sin certificado no hay deducción.
  assertion result.variable_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Limite_Individual_Menos_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Limite_Individual_Menos_Un_Centimo:
  definition result.interest_paid_in_tax_year equals $3,400
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # Un céntimo por debajo del límite de 33.000 euros del art. 3 quater.4: la deducción se aplica.
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Limite_Individual_Exacto:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Limite_Individual_Exacto:
  definition result.interest_paid_in_tax_year equals $3,400
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # «No supere el importe de ... 33.000 euros en el caso de tributación individual» es `<=` (ADR 003 §1.1): el importe exacto da derecho.
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Limite_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Limite_Individual_Mas_Un_Centimo:
  definition result.interest_paid_in_tax_year equals $3,400
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # Un céntimo por encima del límite individual: la deducción se queda en 0,00.
  assertion result.variable_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Limite_Suma_De_Bases:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Limite_Suma_De_Bases:
  definition result.interest_paid_in_tax_year equals $3,400
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $52,000
  definition result.savings_tax_base equals $800
  definition result.filing_mode equals Joint
  definition result.bank_certificate_available equals true
  # La «base imponible total» del art. 3 quater.4 suma la base general y la del ahorro: 52.000 + 800 son exactamente el límite conjunto de 52.800.
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Limite_Conjunta_Mas_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Limite_Conjunta_Mas_Un_Centimo:
  definition result.interest_paid_in_tax_year equals $3,400
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.bank_certificate_available equals true
  # Un céntimo por encima del límite de 52.800 euros de la declaración conjunta: la deducción se queda en 0,00.
  assertion result.variable_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Conjunta_Supera_El_Limite_Individual:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Conjunta_Supera_El_Limite_Individual:
  definition result.interest_paid_in_tax_year equals $3,400
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $40,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.bank_certificate_available equals true
  # Con 40.000 euros de base imponible total la declaración conjunta sigue por debajo de 52.800 y deduce, aunque supere los 33.000 del límite individual.
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Conjunta_Exacto:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Conjunta_Exacto:
  definition result.interest_paid_in_tax_year equals $3,400
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.bank_certificate_available equals true
  # El límite conjunto de 52.800 euros en su importe exacto: la deducción se aplica entera.
  assertion result.variable_mortgage_interest_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2IB03_2_Conjunta_Menos_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Conjunta_Menos_Un_Centimo:
  definition result.interest_paid_in_tax_year equals $3,400
  definition result.interest_paid_in_previous_year equals $3,000
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.bank_certificate_available equals true
  # Un céntimo por debajo del límite conjunto: la deducción se aplica entera.
  assertion result.variable_mortgage_interest_deduction = $400.00
```

## Fronteras completadas en la revisión de la tanda (art. 3 quater.1, condición 2.ª)

El tope de 400 euros por contribuyente del art. 3 quater.1, condición 2.ª, quedaba probado en
`u - 0.01` y en `u`, pero no en `u + 0.01`. El punto que falta no se puede aseverar como resultado
—el tope devuelve el importe legal—, así que el caso fija la diferencia de intereses en 400,01
euros, que es el `u + 0.01` del tope, y comprueba que la deducción queda en 400,00.

```catala
#[test]
declaration scope Test_W2IB03_2_Tope_Cuatrocientos_Mas_Un_Centimo:
  output result scope BalearicIslands_home_sustainability_and_mortgage_deductions.BalearicIslandsVariableMortgageInterestDeduction
scope Test_W2IB03_2_Tope_Cuatrocientos_Mas_Un_Centimo:
  definition result.interest_paid_in_tax_year equals $1,400.01
  definition result.interest_paid_in_previous_year equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.bank_certificate_available equals true
  # Art. 3 quater.1, condición 2.ª: la diferencia es 1.400,01 − 1.000,00 = 400,01 euros, el punto
  # `u + 0.01` del tope de 400 euros por contribuyente. Sin tope la deducción sería $400.01 y el
  # límite la deja en $400.00: el caso discrimina el céntimo que el tope recorta.
  assertion result.variable_mortgage_interest_deduction = $400.00
```
