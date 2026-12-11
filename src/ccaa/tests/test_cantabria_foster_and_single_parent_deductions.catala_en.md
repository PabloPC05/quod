> Using Cantabria_foster_and_single_parent_deductions

# Tests (Coder) — W2-CB-05 Deducción por acogimiento familiar de menores y deducción para familias monoparentales (arts. 2.5 y 2.9)

Umbral de frontera del ticket, en `u - 0,01`, `u` y `u + 0,01`: los 31.485 euros del art. 2.9,
leídos como «sea inferior a 31.485 euros», es decir `<` (ADR 003 §1.1), de modo que la frontera se
prueba en 31.484,99, 31.485,00 y 31.485,01 sobre la base liquidable menos el mínimo personal y
familiar. El `$0` se prueba en `$0.00` y en `$0.01`. Las cuantías fijas del texto —240,00 euros por
menor simultáneo, el tope de 1.200,00 y los 200 euros del art. 2.9— no son umbrales de comparación:
se prueban por su valor exacto y por sus fronteras de tope (cinco menores lo alcanzan, seis no lo
superan).

El prorrateo se prueba con cocientes que no acaban en céntimos exactos, porque es donde el orden
del redondeo cambia el resultado: con la fracción 0,142857 y dos menores, el producto en `decimal`
es 480,00 × 0,142857 = 68,57136 y la deducción es 68,57 euros, no los 68,58 de convertir a `money`
cada menor por separado (ADR 003 §3.d.1). La clase de entrada del ticket, `negative_money`, se
cubre por los dos lados: una renta negativa después del mínimo cumple el límite del art. 2.9 sin
recortarse (ADR 003 §4.1) y una fracción de reparto negativa queda acotada en 0 sin producir una
deducción negativa.

Los importes esperados están calculados a mano desde las letras a) y b) del art. 2.5, su tope, su
párrafo de prorrateo y el art. 2.9, sin ejecutar el módulo.

## Artículo 2.5 — acogimiento familiar de menores

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_No_Minors:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_No_Minors:
  # Sin menor acogido de forma simultánea no hay cuantía que multiplicar: 240,00 × 0 = 0,00, con la
  # fracción de reparto intacta.
  definition result.maximum_simultaneous_fostered_minors equals 0
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_No_Minors_Prorated:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_No_Minors_Prorated:
  # El prorrateo de una cuantía que ya es cero sigue siendo cero: 0,00 × 0,5 = 0,00.
  definition result.maximum_simultaneous_fostered_minors equals 0
  definition result.prorated_share equals 0.5
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_One_Minor:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_One_Minor:
  # Art. 2.5, letras a) y b): con un solo menor, «240 euros con carácter general» y «el resultado de
  # multiplicar 240 euros por el número máximo de menores» coinciden, así que la deducción íntegra
  # es 240,00 euros.
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $240.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Two_Minors:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Two_Minors:
  # Art. 2.5 b): 240,00 × 2 = 480,00, por debajo del tope de 1.200,00.
  definition result.maximum_simultaneous_fostered_minors equals 2
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $480.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Four_Minors:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Four_Minors:
  # El último valor por debajo del tope: 240,00 × 4 = 960,00, sin tocar los 1.200,00.
  definition result.maximum_simultaneous_fostered_minors equals 4
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $960.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Five_Minors_At_Cap:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Five_Minors_At_Cap:
  # Art. 2.5: «la cuantía de la deducción no podrá superar 1.200 euros». Con cinco menores
  # simultáneos el producto toca el tope exacto: 240,00 × 5 = 1.200,00.
  definition result.maximum_simultaneous_fostered_minors equals 5
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Six_Minors_Above_Cap:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Six_Minors_Above_Cap:
  # Un sexto menor no supera el tope: 240,00 × 6 = 1.440,00 queda acotado en 1.200,00.
  definition result.maximum_simultaneous_fostered_minors equals 6
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Cap_Then_Prorate:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Cap_Then_Prorate:
  # El tope se aplica sobre la cuantía de la deducción y el prorrateo sobre el importe ya acotado:
  # 1.200,00 (no 1.440,00) × 0,5 = 600,00 euros. Si el prorrateo fuera antes del tope el resultado
  # también sería 600,00, pero el orden importa en el módulo y este caso lo fija.
  definition result.maximum_simultaneous_fostered_minors equals 6
  definition result.prorated_share equals 0.5
  assertion result.foster_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Individual_Half_Share:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Individual_Half_Share:
  # Art. 2.5: «el importe de la deducción se prorrateará por partes iguales en la declaración de cada
  # uno de ellos si optaran por tributación individual»: 240,00 × 0,5 = 120,00 euros.
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 0.5
  assertion result.foster_care_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Single_Rounding_Two_Minors:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Single_Rounding_Two_Minors:
  # Un solo redondeo al final (ADR 003 §3.d.1): 480,00 × 0,142857 = 68,57136 → 68,57 euros. Redondear
  # cada menor por separado daría 34,29 + 34,29 = 68,58, que es justo lo que este caso descarta.
  definition result.maximum_simultaneous_fostered_minors equals 2
  definition result.prorated_share equals 0.142857
  assertion result.foster_care_deduction = $68.57
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Single_Rounding_At_Cap:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Single_Rounding_At_Cap:
  # La misma regla sobre el tope: 1.200,00 × 0,142857 = 171,42840 → 171,43 euros, y no los 171,42
  # de un redondeo intermedio del producto 240,00 × 0,142857.
  definition result.maximum_simultaneous_fostered_minors equals 5
  definition result.prorated_share equals 0.142857
  assertion result.foster_care_deduction = $171.43
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Zero_Share:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Zero_Share:
  # Fracción de reparto nula: la cuantía íntegra de 1.200,00 euros queda en 0,00 y la deducción no
  # es negativa (ADR 003 §4.1).
  definition result.maximum_simultaneous_fostered_minors equals 5
  definition result.prorated_share equals 0.0
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Tiny_Share_Stays_Zero:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Tiny_Share_Stays_Zero:
  # Frontera del suelo en `$0.00` por abajo: 240,00 × 0,00001 = 0,0024 se redondea a 0,00 euros y no
  # a un céntimo inventado.
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 0.00001
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Tiny_Share_Reaches_One_Cent:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Tiny_Share_Reaches_One_Cent:
  # El otro lado del suelo: 240,00 × 0,0001 = 0,024 se redondea a 0,02 euros, de modo que el primer
  # céntimo del suelo se alcanza y el importe no se trunca a cero.
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 0.0001
  assertion result.foster_care_deduction = $0.02
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Negative_Minors:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Negative_Minors:
  # Dato fuera de la precondición (entero >= 0): el módulo lo acota en 0 con `Integer.max` y no
  # resta la deducción, que quedaría en 240,00 × (−2) = −480,00 euros.
  definition result.maximum_simultaneous_fostered_minors equals -2
  definition result.prorated_share equals 1.0
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Negative_Share:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Negative_Share:
  # Clase `negative_money` sobre el prorrateo: una fracción negativa fuera de dominio se acota en 0
  # (ADR 003 §3.e.2) y la deducción nunca es negativa (ADR 003 §4.1).
  definition result.maximum_simultaneous_fostered_minors equals 2
  definition result.prorated_share equals -0.5
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_5_Share_Above_One:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaFosterCareDeduction
scope Test_W2CB05_Art2_5_Share_Above_One:
  # Una fracción por encima de 1 se acota en 1 (ADR 003 §3.e.2): 240,00 × 1 = 240,00 euros, no
  # 240,00 × 1,5 = 360,00.
  definition result.maximum_simultaneous_fostered_minors equals 1
  definition result.prorated_share equals 1.5
  assertion result.foster_care_deduction = $240.00
```

## Artículo 2.9 — familias monoparentales

```catala
#[test]
declaration scope Test_W2CB05_Art2_9_Below_Limit:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_W2CB05_Art2_9_Below_Limit:
  # Art. 2.9: un céntimo por debajo del umbral —31.484,99 euros— cumple «sea inferior a 31.485
  # euros» y la deducción es de 200,00 euros.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_9_At_Limit:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_W2CB05_Art2_9_At_Limit:
  # «Inferior a» es `<` (ADR 003 §1.1): los 31.485,00 euros exactos quedan fuera y no hay deducción.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_9_Above_Limit:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_W2CB05_Art2_9_Above_Limit:
  # Un céntimo por encima del umbral, con el titular acreditado, tampoco da derecho.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_9_Zero_Income:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_W2CB05_Art2_9_Zero_Income:
  # Frontera del `$0` por abajo: una base liquidable menos el mínimo de 0,00 euros es inferior a
  # 31.485,00 y la deducción íntegra es de 200,00 euros.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_9_One_Cent_Income:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_W2CB05_Art2_9_One_Cent_Income:
  # El otro lado del `$0`: 0,01 euros sigue siendo inferior al umbral y la deducción no cambia.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals $0.01
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_9_Negative_Income:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_W2CB05_Art2_9_Negative_Income:
  # Clase `negative_money`: la renta tras el mínimo conserva su signo para comparar (ADR 003 §4.1),
  # de modo que −1.000,00 es inferior a 31.485,00 y la deducción no se recorta.
  definition result.single_parent_family_holder equals true
  definition result.taxpayer_income_minus_allowance equals -$1,000.00
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_9_Not_Holder_Below_Limit:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_W2CB05_Art2_9_Not_Holder_Below_Limit:
  # Sin titular de familia monoparental no hay deducción aunque la renta esté por debajo del
  # umbral: el requisito de renta no sustituye al del párrafo primero.
  definition result.single_parent_family_holder equals false
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_9_Not_Holder_Zero_Income:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_W2CB05_Art2_9_Not_Holder_Zero_Income:
  # Las dos condiciones fallan por el lado del titular con la renta en 0,00 euros: sigue sin haber
  # deducción.
  definition result.single_parent_family_holder equals false
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB05_Art2_9_Not_Holder_Above_Limit:
  output result scope Cantabria_foster_and_single_parent_deductions.CantabriaSingleParentFamilyDeduction
scope Test_W2CB05_Art2_9_Not_Holder_Above_Limit:
  # Las dos condiciones fallan a la vez sin que la una tape a la otra: el booleano del titular es
  # falso y la renta supera el límite, y el resultado es 0,00 euros (regla general con `exception`
  # de condición positiva, AGENTS.md §1.2).
  definition result.single_parent_family_holder equals false
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  assertion result.single_parent_family_deduction = $0.00
```
