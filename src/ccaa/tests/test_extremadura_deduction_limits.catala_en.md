> Using Extremadura_deduction_limits
> Using Fiscal_types

# Tests (Coder) — W2-EX-15 Límites de renta de las deducciones autonómicas y aplicación de las deducciones (arts. 12, 12 bis y 13)

Los umbrales en dinero del ticket —30.000,00 euros en tributación individual y 55.000,00 en
conjunta— se prueban en `u - 0,01`, `u` y `u + 0,01` sobre la magnitud que comparan los once
apartados que los fijan: la suma de la base imponible general y la del ahorro. Como «no podrá ser
superior a» es `<=` (ADR 003 §1.1), el importe exacto del umbral cumple el límite y es el céntimo
siguiente el que lo incumple. Cada frontera se prueba además repartida entre las dos bases, que es el
caso que distingue comparar la suma de comparar solo una de ellas, y con las dos modalidades de
tributación, que eligen el importe.

| Umbral | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| Individual (arts. 3.1 y concordantes) | $29,999.99 | $30,000.00 | $30,000.01 |
| Conjunta (arts. 3.1 y concordantes) | $54,999.99 | $55,000.00 | $55,000.01 |

El tercer umbral del ticket no es un importe: la población del art. 12 bis es un `integer` y sus
valores contiguos son los que fijan la frontera, porque «población inferior a 3.000 habitantes» es
`< 3000` (ADR 003 §1.1) y el valor exacto queda fuera de la exclusión.

| Umbral del texto | Valor de dentro | Valor exacto (fuera) | Valor de fuera |
| :--- | :--- | :--- | :--- |
| «población inferior a 3.000 habitantes» (art. 12 bis) | 2.999 habitantes | 3.000 habitantes | 3.001 habitantes |

El suelo `$0` se fija en los dos extremos que pide el protocolo: las dos bases en `$0.00` y las dos
bases en `$0.01`. La clase de entrada del ticket está cubierta al final:

- `negative_money`: los arts. 48.a y 50.3 LIRPF conservan el signo de las bases imponibles y el ADR
  003 §4.1 no extiende el suelo `$0` a una base, así que un importe negativo se suma con su signo y
  queda por debajo del límite. Se prueba con la base general negativa, con una base general por
  encima del umbral y la del ahorro negativa que devuelve la suma dentro del límite —el caso que
  distingue sumar de comparar una sola base—, con las dos bases negativas junto a la exclusión del
  art. 12 bis y, por último, con una población negativa, que es un dato fuera de contrato del
  llamador y que el módulo no corrige.

Los importes esperados están calculados a mano desde el texto de los artículos, sin ejecutar el
módulo: el *scope* solo suma y compara, de modo que los resultados son los de la aritmética del BOE.

## 1. Límite de bases imponibles en tributación individual: 30.000,00 euros

```catala
#[test]
declaration scope Test_W2EX15_Coder_Individual_Umbral_Menos_Un_Centimo:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Individual_Umbral_Menos_Un_Centimo:
  # Frontera `u - 0,01`: 29.999,99 + 0,00 = 29.999,99 euros, dentro del límite individual, y el
  # importe aplicable es el legal de la modalidad individual.
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Individual_En_El_Umbral:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Individual_En_El_Umbral:
  # Frontera `u`: 30.000,00 + 0,00 = 30.000,00 euros, que «no podrá ser superior a 30.000 euros»: el
  # umbral exacto cumple el límite (ADR 003 §1.1).
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Individual_Umbral_Mas_Un_Centimo:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Individual_Umbral_Mas_Un_Centimo:
  # Frontera `u + 0,01`: 30.000,01 + 0,00 = 30.000,01 euros y el céntimo que excede el límite
  # individual lo incumple.
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.income_limit_met = false

#[test]
declaration scope Test_W2EX15_Coder_Individual_Umbral_Repartido_Entre_Las_Dos_Bases:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Individual_Umbral_Repartido_Entre_Las_Dos_Bases:
  # «La suma de las bases imponibles general y del ahorro»: 18.000,00 + 12.000,00 = 30.000,00 euros,
  # exactamente el umbral, así que el límite se cumple. Es el caso que distingue comparar la suma de
  # comparar solo una de las dos bases.
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $12,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Individual_Repartido_Umbral_Mas_Un_Centimo:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Individual_Repartido_Umbral_Mas_Un_Centimo:
  # La misma suma con un céntimo de más en la base del ahorro —18.000,00 + 12.000,01 = 30.000,01—
  # incumple el límite individual.
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $12,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.income_limit_met = false
```

## 2. Límite de bases imponibles en tributación conjunta: 55.000,00 euros

```catala
#[test]
declaration scope Test_W2EX15_Coder_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Conjunta_Umbral_Menos_Un_Centimo:
  # Frontera `u - 0,01`: 54.999,99 + 0,00 = 54.999,99 euros, dentro del límite de la tributación
  # conjunta, cuyo importe aplicable es 55.000,00 euros.
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Conjunta_En_El_Umbral:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Conjunta_En_El_Umbral:
  # Frontera `u`: 55.000,00 + 0,00 = 55.000,00 euros, el umbral exacto de la tributación conjunta,
  # que «no podrá ser superior a» incluye (ADR 003 §1.1).
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Conjunta_Umbral_Mas_Un_Centimo:
  # Frontera `u + 0,01`: 55.000,01 + 0,00 = 55.000,01 euros y el céntimo que excede el límite
  # conjunto lo incumple.
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.income_limit_met = false

#[test]
declaration scope Test_W2EX15_Coder_Conjunta_Umbral_Repartido_Entre_Las_Dos_Bases:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Conjunta_Umbral_Repartido_Entre_Las_Dos_Bases:
  # 40.000,00 + 15.000,00 = 55.000,00 euros, el umbral exacto de la conjunta repartido entre las dos
  # bases: el límite se cumple.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Conjunta_Supera_El_Umbral_Individual:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Conjunta_Supera_El_Umbral_Individual:
  # El mismo importe de 40.000,00 euros supera el límite individual y cabe en el conjunto: el umbral
  # lo elige la modalidad que entrega el llamador, no la cuantía.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Individual_Con_El_Importe_De_La_Conjunta:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Individual_Con_El_Importe_De_La_Conjunta:
  # La cara opuesta: 40.000,00 euros en tributación individual superan los 30.000 y el límite no se
  # cumple, con el importe individual como límite aplicable.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.income_limit_met = false
```

## 3. Art. 12 bis — población inferior a 3.000 habitantes y una de las dos letras

```catala
#[test]
declaration scope Test_W2EX15_Coder_Doce_Bis_Poblacion_Menos_Uno:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Doce_Bis_Poblacion_Menos_Uno:
  # 2.999 habitantes, «población inferior a 3.000», con título de familia numerosa: la exclusión del
  # art. 12 bis concurre y deja el límite sin efecto aunque la suma de las bases —40.000,00 euros—
  # supere los 30.000 de la individual.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.article_12_bis_applies = true
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Doce_Bis_Poblacion_Exacta:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Doce_Bis_Poblacion_Exacta:
  # 3.000 habitantes exactos no son «población inferior a 3.000» (ADR 003 §1.1): la exclusión no
  # concurre y el límite vuelve a decidir, con las bases por encima de los 30.000 euros.
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = false

#[test]
declaration scope Test_W2EX15_Coder_Doce_Bis_Poblacion_Mas_Uno:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Doce_Bis_Poblacion_Mas_Uno:
  # 3.001 habitantes con la letra b) del art. 12 bis: fuera de la exclusión, el límite individual
  # queda incumplido por 40.000,01 euros frente a los 30.000.
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3001
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = false

#[test]
declaration scope Test_W2EX15_Coder_Doce_Bis_Ascendiente_Con_Dos_Hijos:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Doce_Bis_Ascendiente_Con_Dos_Hijos:
  # La letra b) del art. 12 bis basta por sí sola: 2.999 habitantes y ascendiente separado con dos
  # hijos, sin título de familia numerosa, y las bases muy por encima del límite conjunto.
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.article_12_bis_applies = true
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Doce_Bis_Sin_Ninguna_Letra:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Doce_Bis_Sin_Ninguna_Letra:
  # El municipio pequeño no basta: sin familia numerosa ni condición de ascendiente separado con dos
  # hijos, el art. 12 bis no concurre y el límite individual se incumple por un céntimo.
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = false

#[test]
declaration scope Test_W2EX15_Coder_Doce_Bis_Municipio_Grande_Con_Familia_Numerosa:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Doce_Bis_Municipio_Grande_Con_Familia_Numerosa:
  # Tampoco basta la familia numerosa: en un municipio de 20.000 habitantes la exclusión no concurre y
  # el límite individual se incumple por un céntimo.
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 20000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = false
```

## 4. Suelo: las dos bases en `$0.00` y en `$0.01`

```catala
#[test]
declaration scope Test_W2EX15_Coder_Bases_Cero:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Bases_Cero:
  # El suelo `$0`: sin base imponible general ni del ahorro la suma es 0,00 euros, dentro del límite
  # individual, y ninguna de las dos letras del art. 12 bis concurre.
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.article_12_bis_applies = false
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Bases_Un_Centimo:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Bases_Un_Centimo:
  # El punto siguiente al suelo: un céntimo en cada base —0,02 euros en total— sigue dentro del
  # límite individual.
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Bases_Cero_Conjunta:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Bases_Cero_Conjunta:
  # El suelo en tributación conjunta: las dos bases a cero cumplen el límite y el importe aplicable es
  # el de la conjunta.
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $55,000.00
  assertion result.income_limit_met = true
```

## 5. Clase `negative_money` — bases imponibles con signo (arts. 48.a y 50.3 LIRPF)

```catala
#[test]
declaration scope Test_W2EX15_Coder_Negative_Money_Base_General:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Negative_Money_Base_General:
  # negative_money: una base imponible general de −1.234,56 euros se conserva con su signo (ADR 003
  # §4.1 no pone suelo a una base) y, al quedar por debajo del límite individual, lo cumple.
  definition result.general_tax_base equals -$1,234.56
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.applicable_income_limit = $30,000.00
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Negative_Money_Base_Ahorro:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Negative_Money_Base_Ahorro:
  # negative_money: la base del ahorro negativa se suma con su signo. 30.000,01 − 3.000,00 =
  # 27.000,01 euros: la base general sola ya excedía el límite y la suma, no. Es el caso que
  # distingue sumar las dos bases de comparar solo una.
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals -$3,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Negative_Money_Con_Exclusion:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Negative_Money_Con_Exclusion:
  # negative_money: las dos bases negativas se conservan con su signo y la exclusión del art. 12 bis
  # concurre igualmente en un municipio de 2.999 habitantes con familia numerosa.
  definition result.general_tax_base equals -$1,200.00
  definition result.savings_tax_base equals -$400.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.article_12_bis_applies = true
  assertion result.income_limit_met = true

#[test]
declaration scope Test_W2EX15_Coder_Poblacion_Negativa_Fuera_De_Contrato:
  output result scope Extremadura_deduction_limits.ExtremaduraDeductionsIncomeLimit

scope Test_W2EX15_Coder_Poblacion_Negativa_Fuera_De_Contrato:
  # Una población negativa es un dato fuera de contrato del llamador —la población de derecho del
  # municipio no puede serlo— y el módulo no la corrige: «inferior a 3.000» sigue siendo cierto, de
  # modo que la exclusión depende solo de la letra que concurre (ADR 003 §4.4).
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals -1
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.article_12_bis_applies = true
  assertion result.income_limit_met = true
```
