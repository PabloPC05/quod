> Using Aragon_adoption_and_first_child_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AR-03 Deducción por adopción internacional y deducción por el primer y segundo hijo en municipios de menos de 10.000 habitantes

Umbrales en dinero del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`, escritos como literal `$…`
en los bloques `catala`: los 23.000 euros del art. 110-16.1.a), párrafo segundo, en declaración
individual y los 35.000 euros del mismo párrafo en declaración conjunta. Los dos se miden sobre la
suma de la base imponible general y la del ahorro, de modo que cada frontera se prueba con la base
general sola y, además, con las dos bases repartidas, que es como llegan del cierre de la Oleada 1
(W1-13). «No sea superior» es `<=` (ADR 003 §1.1): el valor exacto del umbral da las cuantías
dobladas (200 y 300 euros) y el céntimo siguiente deja las simples (100 y 150). El `$0` se prueba en
`$0.00` y en `$0.01`.

Las cuantías de 600 y 720 euros del art. 110-4.1 y del art. 160-2.3 y las de 100, 150, 200 y 300
euros del art. 110-16.1.a) son importes fijos, no umbrales de comparación: se prueban por su valor
exacto y por los que resultan de prorratearlos. El prorrateo por partes iguales se prueba además con
cocientes que no acaban en céntimos exactos, porque es donde el orden del redondeo cambia el
resultado: la regla del ADR 003 §3.d.1 es que los repartos se arrastran en `decimal` y la conversión
a `money` es única al final, de modo que dos hijos de 600 euros compartidos por siete suman 171,43
y no 171,42. Las tres clases de entrada del ticket se cubren así:
`empty_and_singleton_list` con la lista vacía y con listas de un solo hijo en los dos *scope*;
`zero_divisor` con `taxpayers_sharing_deduction` a 0, que es la precondición entero ≥ 1 que el módulo
blinda con `Integer.max`; y `negative_money` con una base imponible general negativa, que se conserva
con su signo al compararla con el umbral (ADR 003 §4.1).

Los importes esperados están calculados a mano desde el art. 110-4, el art. 110-16 y el apartado 3
del art. 160-2, sin ejecutar el módulo.

## Artículo 110-4 — adopción internacional

```catala
#[test]
declaration scope Test_W2AR03_Art110_4_No_Adopted_Children:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_W2AR03_Art110_4_No_Adopted_Children:
  # Lista vacía: sin hijo adoptado no hay cuantía que sumar y la deducción es $0.00, con y sin el
  # régimen de fiscalidad diferenciada.
  definition result.adopted_children equals
      []
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_4_No_Adopted_Children_Differentiated:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_W2AR03_Art110_4_No_Adopted_Children_Differentiated:
  # La lista vacía tampoco aporta nada con el régimen de fiscalidad diferenciada: el incremento del
  # art. 160-2.3 actúa sobre la cuantía de cada hijo, y sin hijos no hay cuantía.
  definition result.adopted_children equals
      []
  definition result.differentiated_taxation_regime equals true
  assertion result.international_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_4_Single_Child:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_W2AR03_Art110_4_Single_Child:
  # Art. 110-4.1: «podrán deducir 600 euros por cada hijo adoptado en el período impositivo», con un
  # solo contribuyente con derecho y sin régimen de fiscalidad diferenciada.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_4_Single_Child_Differentiated:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_W2AR03_Art110_4_Single_Child_Differentiated:
  # Art. 160-2.3: 600 × 1,20 = 720,00 euros con el régimen de fiscalidad diferenciada.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.international_adoption_deduction = $720.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_4_Two_Children_Differentiated:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_W2AR03_Art110_4_Two_Children_Differentiated:
  # Dos hijos adoptados con el régimen de fiscalidad diferenciada: 720,00 + 720,00 = 1.440,00. La
  # cuantía es por hijo y no se agota en la declaración.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }; Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.international_adoption_deduction = $1,440.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_4_Shared_By_Two:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_W2AR03_Art110_4_Shared_By_Two:
  # Art. 110-4.3: el importe de la deducción por ese hijo se prorratea por partes iguales entre los
  # dos contribuyentes con quienes convive: 600,00 ÷ 2 = 300,00.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 2 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_4_Shared_By_Three_Differentiated:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_W2AR03_Art110_4_Shared_By_Three_Differentiated:
  # 720,00 ÷ 3 = 240,00 con el régimen de fiscalidad diferenciada.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 3 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.international_adoption_deduction = $240.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_4_Zero_Sharing_Divisor:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_W2AR03_Art110_4_Zero_Sharing_Divisor:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` es una precondición (entero >= 1) y el
  # módulo la acota en 1 antes de dividir, de modo que un 0 fuera de contrato no divide por cero y
  # no inventa un reparto: 600,00 ÷ 1 = 600,00.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 0 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_4_Single_Rounding_Of_The_Prorate:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_W2AR03_Art110_4_Single_Rounding_Of_The_Prorate:
  # Dos hijos compartidos por siete contribuyentes cada uno: 600,00 ÷ 7 = 85,714285…, y los dos
  # repartos se arrastran en `decimal` hasta una conversión única (ADR 003 §3.d.1): 600 / 7 +
  # 600 / 7 = 171,4285… → 171,43. Redondear cada parte por separado daría 85,71 + 85,71 = 171,42.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 7 }; Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 7 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $171.43
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_4_Three_Children_Mixed_Sharing:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_W2AR03_Art110_4_Three_Children_Mixed_Sharing:
  # Tres hijos con reparto distinto: 600,00 ÷ 1 + 600,00 ÷ 2 + 600,00 ÷ 3 = 600,00 + 300,00 +
  # 200,00 = 1.100,00. El prorrateo es por hijo y no sobre un importe agregado.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }; Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 2 }; Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 3 -- taxpayers_sharing_deduction: 3 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $1,100.00
```

## Artículo 110-16 — primer y segundo hijo en municipios de menos de 10.000 habitantes

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_No_Children:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_No_Children:
  # Lista vacía con residencia cumplida y renta por debajo del umbral: no hay hijo que dé derecho y
  # la deducción es $0.00, sin que el límite de renta invente un importe.
  definition result.born_or_adopted_children equals
      []
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_No_Residence:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_No_Residence:
  # Art. 110-16.2: sin residencia en el año del nacimiento y en el anterior en un municipio aragonés
  # de población de derecho inferior a 10.000 habitantes no hay deducción, aunque el hijo sea el
  # primero y la renta esté por debajo del umbral.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_First_Child_Zero_Base:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_First_Child_Zero_Base:
  # Punto `$0` de la suma de bases: 0,00 ≤ 23.000,00, luego el límite de renta se cumple y el primer
  # hijo aporta 200,00 euros.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_First_Child_One_Cent_Base:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_First_Child_One_Cent_Base:
  # Punto `$0.01` de la suma de bases: sigue por debajo del umbral y la cuantía doblada se mantiene.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Individual_Below_Threshold:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Individual_Below_Threshold:
  # u - 0,01 del umbral individual: 22.999,99 ≤ 23.000,00, luego el primer hijo aporta 200,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $22,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Individual_At_Threshold:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Individual_At_Threshold:
  # u del umbral individual: 23.000,00 «no sea superior» es `<=` (ADR 003 §1.1), así que el primer
  # hijo aporta los 200,00 euros del párrafo segundo del art. 110-16.1.a).
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $23,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Individual_Above_Threshold:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Individual_Above_Threshold:
  # u + 0,01 del umbral individual: 23.000,01 > 23.000,00, luego el primer hijo se queda en los
  # 100,00 euros del párrafo primero. El límite no quita el derecho, solo reduce la cuantía.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $23,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Individual_Split_Bases_At_Threshold:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Individual_Split_Bases_At_Threshold:
  # La frontera se mide sobre la suma de las dos bases repartidas: 12.000,00 + 11.000,00 = 23.000,00
  # exactos, luego el límite se cumple y el primer hijo aporta 200,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $11,000.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Individual_Split_Bases_Above_Threshold:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Individual_Split_Bases_Above_Threshold:
  # Mismo reparto con un céntimo más en la base del ahorro: 12.000,00 + 11.000,01 = 23.000,01 > u,
  # luego el primer hijo aporta 100,00 euros.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $11,000.01
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Joint_Below_Threshold:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Joint_Below_Threshold:
  # u - 0,01 del umbral en tributación conjunta: 34.999,99 ≤ 35.000,00, luego 200,00 euros.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_and_second_child_rural_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Joint_At_Threshold:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Joint_At_Threshold:
  # u del umbral en conjunta: 35.000,00 exactos dan las cuantías dobladas.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_and_second_child_rural_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Joint_Split_Bases_At_Threshold:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Joint_Split_Bases_At_Threshold:
  # El mismo umbral con las dos bases repartidas: 17.500,00 + 17.500,00 = 35.000,00 exactos, luego
  # el primer hijo aporta 200,00 euros.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $17,500.00
  definition result.savings_tax_base equals $17,500.00
  definition result.filing_mode equals Joint
  assertion result.first_and_second_child_rural_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Joint_Above_Threshold:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Joint_Above_Threshold:
  # u + 0,01 del umbral en conjunta: 35.000,01 > 35.000,00, luego el primer hijo aporta 100,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_and_second_child_rural_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Joint_Split_Bases_Above_Threshold:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Joint_Split_Bases_Above_Threshold:
  # Mismo reparto en conjunta con un céntimo más en la base del ahorro: 17.500,00 + 17.500,01 =
  # 35.000,01 > 35.000,00, luego el primer hijo aporta 100,00 euros.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $17,500.00
  definition result.savings_tax_base equals $17,500.01
  definition result.filing_mode equals Joint
  assertion result.first_and_second_child_rural_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Second_Child_At_Threshold:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Second_Child_At_Threshold:
  # El segundo hijo con la suma de bases en el umbral individual: 300,00 euros.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $23,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Second_Child_Above_Threshold:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Second_Child_Above_Threshold:
  # El segundo hijo un céntimo por encima del umbral individual: 150,00 euros.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $23,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_First_And_Second_Doubled:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_First_And_Second_Doubled:
  # Dos hijos, primero y segundo, con la renta por debajo del umbral: 200,00 + 300,00 = 500,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }; Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_First_And_Second_Simple:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_First_And_Second_Simple:
  # Los mismos dos hijos con la renta por encima del umbral: 100,00 + 150,00 = 250,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }; Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Second_Child_Shared_By_Three:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Second_Child_Shared_By_Three:
  # Art. 110-16.1.b), párrafo segundo: 300,00 ÷ 3 = 100,00 entre los tres contribuyentes con quienes
  # convive el segundo hijo.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 3 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_First_Child_Shared_By_Two:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_First_Child_Shared_By_Two:
  # 200,00 ÷ 2 = 100,00 para el primer hijo compartido por dos contribuyentes.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 2 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_First_Child_Shared_By_Three_Rounding:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_First_Child_Shared_By_Three_Rounding:
  # 200,00 ÷ 3 = 66,666666…, que se convierte a céntimos una sola vez y redondeando, no truncando
  # (ADR 003 §3.d.1): 66,67 y no 66,66.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 3 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $66.67
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Single_Rounding_Of_The_Prorate:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Single_Rounding_Of_The_Prorate:
  # Dos hijos con repartos distintos y sin cociente exacto: el primero 200,00 ÷ 3 = 66,666666… y el
  # segundo 300,00 ÷ 7 = 42,857142…. Los dos repartos se arrastran en `decimal` hasta una conversión
  # única (ADR 003 §3.d.1) y la deducción es 109,523809… → 109,52; redondear cada parte por separado
  # daría 66,67 + 42,86 = 109,53.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 3 }; Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 7 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $109.52
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Third_Child_Only:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Third_Child_Only:
  # Art. 110-16: el precepto solo alcanza al «primer y/o segundo hijo»; el tercero y sucesivos van
  # por el art. 110-2 y no aportan nada a esta deducción, aunque la renta esté por debajo del
  # umbral y la residencia se cumpla.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 3 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Third_Child_Does_Not_Drag:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Third_Child_Does_Not_Drag:
  # Un hijo de ordinal 0 y otro de ordinal 3 junto al primer hijo: solo este último aporta 200,00
  # euros, de modo que los ordinales fuera de la letra a) no arrastran al resto de la lista.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 0 -- taxpayers_sharing_deduction: 1 }; Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }; Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 3 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Zero_Sharing_Divisor:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Zero_Sharing_Divisor:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` es una precondición (entero >= 1) y el
  # módulo la acota en 1 antes de dividir, de modo que un 0 fuera de contrato no divide por cero:
  # 200,00 ÷ 1 = 200,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 0 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AR03_Art110_16_Negative_Tax_Base:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_W2AR03_Art110_16_Negative_Tax_Base:
  # Clase `negative_money`: la base imponible general negativa se conserva con su signo al compararla
  # con el umbral (ADR 003 §4.1), de modo que −1.000,00 ≤ 23.000,00 y los dos hijos aportan
  # 200,00 + 300,00 = 500,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }; Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $500.00
```
