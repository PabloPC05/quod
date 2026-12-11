> Using Andalucia_education_deduction
> Using Fiscal_types

# Tests (Coder) — W2-AN-06 Deducción autonómica por gastos educativos (art. 15 de la Ley 5/2021)

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`, cada punto con su
importe literal en los bloques `catala` de abajo:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$150.00` | art. 15.1, «con un máximo de 150 euros anuales por cada descendiente» | `$149.99`, `$150.00`, `$150.01` |
| `$80,000.00` | art. 15.4, tributación individual | `$79,999.99`, `$80,000.00`, `$80,000.01` |
| `$100,000.00` | art. 15.4, tributación conjunta | `$99,999.99`, `$100,000.00`, `$100,000.01` |

El tope de 150 euros es **por descendiente**, así que su frontera se mide sobre la deducción de un solo
descendiente salvo en `$150.01`, que con un único descendiente es inalcanzable por construcción —el
tope lo impide— y se alcanza sumando dos descendientes que no agotan el suyo (90,00 + 60,01). Los dos
límites de renta se miden sobre la **suma** de las bases imponibles general y del ahorro, así que sus
tres fronteras se prueban con la base general sola y con las dos bases repartidas, y se comprueba
además que el umbral de 80.000 no se aplica en conjunta ni el de 100.000 en individual. El importe
`$0` se prueba en `$0` y en `$0.01`.

Las clases de entrada del ticket se cubren así: `empty_and_singleton_list` con la lista vacía
(`$0.00` de deducción) y con listas de un solo descendiente; `negative_money` con un gasto negativo,
que el `Money.max` deja en `$0` en lugar de restar de los demás descendientes, y con una base
imponible general negativa, que se conserva con su signo y no retira el derecho (arts. 48.a y 50.3
LIRPF, ADR 003 §4.1).

Los importes esperados están calculados a mano desde el art. 15, sin ejecutar el módulo. Todas las
cuotas se calculan en `decimal` y se convierten a `money` una sola vez por descendiente (ADR 003
§3.c.1 y §3.d.1), de modo que el 15 % de un gasto con fracción de céntimo se redondea al céntimo más
próximo, medio céntimo al alza.

## Art. 15.1 — el tope de 150 euros por descendiente

```catala
#[test]
declaration scope Test_W2AN06_Art15_1_Tope_149_99:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_1_Tope_149_99:
  # Frontera inferior del tope: 15 % de 999,93 euros = 149,9895, que redondeado al céntimo es
  # 149,99. El tope de 150,00 todavía no muerde.
  definition result.descendant_education_expenses equals [$999.93]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2AN06_Art15_1_Tope_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_1_Tope_150_00:
  # El tope exacto: 15 % de 1.000,00 euros son 150,00, que es el máximo del apartado 1 y no se
  # recorta.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN06_Art15_1_Tope_Muerde_Por_Encima:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_1_Tope_Muerde_Por_Encima:
  # Un céntimo de gasto por encima del punto en que el 15 % alcanza el tope ya no cambia la
  # deducción: 15 % de 1.000,04 euros = 150,006, que redondeado es 150,01, y el máximo del apartado 1
  # lo deja en 150,00. La deducción de un descendiente nunca pasa de 150,00.
  definition result.descendant_education_expenses equals [$1,000.04]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN06_Art15_1_Tope_150_01_Por_Descendiente:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_1_Tope_150_01_Por_Descendiente:
  # Frontera superior del tope: 150,01 euros de deducción no los puede dar un solo descendiente
  # —el tope los impide—, pero sí la suma de dos que se quedan por debajo del suyo: 15 % de 600,00
  # son 90,00 y 15 % de 400,07 son 60,0105, que redondeado es 60,01; 90,00 + 60,01 = 150,01. El
  # tope es por descendiente y no por deducción (ADR 004 §8).
  definition result.descendant_education_expenses equals [$600.00; $400.07]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.01
```

```catala
#[test]
declaration scope Test_W2AN06_Art15_1_Dos_Descendientes_En_El_Tope:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_1_Dos_Descendientes_En_El_Tope:
  # Cada descendiente agota su propio tope: 150,00 + 150,00 = 300,00 y no 150,00. Si el tope fuera
  # de la deducción entera, el segundo descendiente no deduciría nada.
  definition result.descendant_education_expenses equals [$1,000.00; $1,000.00]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AN06_Art15_1_Tope_Por_Descendiente_No_Por_Declaracion:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_1_Tope_Por_Descendiente_No_Por_Declaracion:
  # Un descendiente con 1.500,00 euros de gasto agota su tope (225,00 de 15 %, acotados en 150,00) y
  # el otro aporta 15,00 sin llegar al suyo: 165,00. La lectura «un único tope de 150 para toda la
  # declaración» daría 150,00 y la de un importe agregado también: los dos casos discriminan.
  definition result.descendant_education_expenses equals [$1,500.00; $100.00]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $165.00
```

## Art. 15.4 — el límite de 80.000 euros en tributación individual

```catala
#[test]
declaration scope Test_W2AN06_Art15_4_Individual_79_999_99:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_4_Individual_79_999_99:
  # Frontera inferior del límite: la suma de las dos bases es 79.999,99, un céntimo por debajo de los
  # 80.000 del art. 15.4, y la deducción se practica entera.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $79,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN06_Art15_4_Individual_80_000_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_4_Individual_80_000_00:
  # El límite exacto: «no sea superior a 80.000 euros» es `<=` (ADR 003 §1.1), así que 80.000,00
  # euros de suma dan derecho. Las dos bases se reparten para probar que lo que se compara es la
  # suma: 40.000,00 + 40.000,00.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN06_Art15_4_Individual_80_000_01:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_4_Individual_80_000_01:
  # Frontera superior del límite: con 80.000,01 euros de suma se pierde el derecho y la deducción es
  # cero, aunque el gasto satisfecho sea el mismo que en el caso anterior.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN06_Art15_4_Individual_No_Aplica_El_Limite_Conjunto:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_4_Individual_No_Aplica_El_Limite_Conjunto:
  # El precepto fija dos umbrales, uno por modalidad: en individual, una suma de 100.000,00 euros
  # supera los 80.000 y no da derecho, aunque esté justo en el umbral de la conjunta.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

## Art. 15.4 — el límite de 100.000 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2AN06_Art15_4_Conjunta_99_999_99:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_4_Conjunta_99_999_99:
  # Frontera inferior del límite conjunto: la suma es 99.999,99 y la deducción se practica entera.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $49,999.99
  definition result.savings_tax_base equals $50,000.00
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN06_Art15_4_Conjunta_100_000_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_4_Conjunta_100_000_00:
  # El límite exacto en conjunta: 100.000,00 euros de suma dan derecho, con las dos bases repartidas.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $50,000.00
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN06_Art15_4_Conjunta_100_000_01:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_4_Conjunta_100_000_01:
  # Frontera superior del límite conjunto: con 100.000,01 euros de suma no hay deducción.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $50,000.01
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN06_Art15_4_Conjunta_No_Aplica_El_Limite_Individual:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Art15_4_Conjunta_No_Aplica_El_Limite_Individual:
  # El mismo caso que en individual se pierde el derecho, en conjunta lo conserva: 80.000,01 euros de
  # suma están por debajo de los 100.000 del umbral conjunto. Prueba que el umbral depende de
  # `filing_mode` y que no se aplica un único tope por declaración.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $150.00
```

## Clases de entrada del ticket y frontera inferior del importe

```catala
#[test]
declaration scope Test_W2AN06_Lista_Vacia:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Lista_Vacia:
  # Lista vacía: sin descendientes con derecho al mínimo estatal (art. 15.3) no hay gasto que
  # deducir y la suma es 0,00. Extremo inferior del recorrido de la lista.
  definition result.descendant_education_expenses equals []
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN06_Lista_De_Un_Elemento:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Lista_De_Un_Elemento:
  # Lista de un solo elemento: 15 % de 500,00 son 75,00, sin llegar al tope. Extremo superior del
  # recorrido con un único descendiente.
  definition result.descendant_education_expenses equals [$500.00]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AN06_Gasto_Cero:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Gasto_Cero:
  # Un descendiente con derecho y ningún gasto satisfecho: la deducción es 0,00, el extremo inferior
  # del importe. El siguiente escalón se prueba en 0,01.
  definition result.descendant_education_expenses equals [$0.00]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN06_Primer_Centimo:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Primer_Centimo:
  # El primer céntimo de deducción: 15 % de 0,08 euros son 0,012, que redondeado al céntimo es
  # 0,01. Fija el escalón inmediatamente superior al cero.
  definition result.descendant_education_expenses equals [$0.08]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AN06_Gasto_Negativo_Acotado_En_Cero:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Gasto_Negativo_Acotado_En_Cero:
  # Clase `negative_money`: un gasto negativo es una entrada fuera de dominio y aporta 0,00 en lugar
  # de restar de los demás descendientes (ADR 003 §4.1). 15 % de -100,00 son -15,00, acotados en
  # 0,00, y el otro descendiente aporta sus 150,00.
  definition result.descendant_education_expenses equals [-$100.00; $1,000.00]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AN06_Base_Imponible_Negativa:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction
scope Test_W2AN06_Base_Imponible_Negativa:
  # Clase `negative_money` en las bases: una base imponible general negativa se conserva con su
  # signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1) y la suma se cumple de sobra, así que el derecho a
  # la deducción se mantiene y el importe no se recorta por la base.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```
