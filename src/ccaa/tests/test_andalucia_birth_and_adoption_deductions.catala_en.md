> Using Andalucia_birth_and_adoption_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AN-04 Deducciones por nacimiento, adopción, acogimiento familiar y adopción internacional

Umbrales con céntimos del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`: los 80.000 euros del art.
12.2 en tributación individual y los 100.000 euros del mismo apartado en tributación conjunta. Los dos
se miden sobre la suma de las bases imponibles general y del ahorro, de modo que las tres fronteras de
cada uno se prueban contra esa suma —con la base general sola y con las dos bases repartidas— y no
contra una base suelta. El importe `$0` se prueba en `$0` y en `$0.01`.

El umbral de los 3.000 habitantes del art. 8.1 es de habitantes enteros y se prueba en `u - 1`, `u` y
`u + 1` (2.999, 3.000 y 3.001): «menos de 3.000 habitantes» es `<` (ADR 003 §1.1), así que 3.000
exactos no dan los 400 euros del art. 11.2. La frontera de los 90 días del art. 11.6 no se modela: el
contador de hijos con derecho llega ya depurado por el llamador —junto con las ayudas de la
Administración y con el acogimiento preadoptivo seguido de adopción—, porque el contrato congelado no
recibe días de convivencia (ADR 003 §4.2 y §4.4). Se documenta aquí para que la ausencia sea explícita
y no un olvido.

Las cuantías de 200, 400 y 600 euros y el incremento de 200 euros del art. 11.3 son importes fijos, no
umbrales de comparación: se prueban por su valor exacto y por el que resulta de combinarlos (400 + 200
= 600 por hijo en un municipio en despoblación; 200 + 200 = 400 en el resto). La clase de entrada
`zero_divisor` del ticket se cubre con `taxpayers_sharing_deduction` a 0 —precondición entero ≥ 1 que
el módulo blinda con `Integer.max`— y con las dos bases imponibles a `$0`.

Los importes esperados están calculados a mano desde los arts. 11 y 12 de la Ley 5/2021, sin ejecutar
el módulo.

## Artículo 11 — cuantía por hijo, despoblación, partos múltiples y reparto

### Art. 11.1 — 200 euros por cada hijo nacido, adoptado o menor acogido

```catala
#[test]
declaration scope Test_W2AN04_Art11_One_Child:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_One_Child:
  # Art. 11.1: 200 euros por un hijo, sin despoblación, sin parto múltiple y con un solo
  # contribuyente con derecho.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 20000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art11_Zero_Children:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_Zero_Children:
  # Frontera inferior del contador: sin hijos nacidos, adoptados ni menores acogidos con derecho no
  # hay deducción. Se prueba en `$0` (importe exacto) y el siguiente caso en `$0.01`.
  definition result.qualifying_births_adoptions_or_foster_placements equals 0
  definition result.municipality_population equals 20000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art11_Non_Empty:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_Non_Empty:
  # El primer importe positivo es de `$200.00`, así que `$0.01` no es alcanzable por la cuantía legal:
  # el test fija que el escalón siguiente al cero no es un céntimo sino la cuantía del art. 11.1
  # dividida entre dos contribuyentes (200,00 / 2 = 100,00).
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 20000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_adoption_or_foster_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art11_Two_Children:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_Two_Children:
  # La cuantía es por hijo: 2 x 200,00 = 400,00 euros.
  definition result.qualifying_births_adoptions_or_foster_placements equals 2
  definition result.municipality_population equals 20000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $400.00
```

### Art. 8.1 y 11.2 — frontera de los 3.000 habitantes

```catala
#[test]
declaration scope Test_W2AN04_Art8_Population_2999:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art8_Population_2999:
  # u - 1 del umbral de habitantes: 2.999 habitantes son «menos de 3.000» y dan los 400 euros del
  # art. 11.2.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 2999
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art8_Population_3000:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art8_Population_3000:
  # u del umbral: «menos de 3.000 habitantes» es `<` (ADR 003 §1.1), de modo que 3.000 exactos NO son
  # municipio con problemas de despoblación y la cuantía vuelve a los 200 euros del art. 11.1.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 3000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art8_Population_3001:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art8_Population_3001:
  # u + 1 del umbral de habitantes: sigue fuera de la despoblación, 200 euros.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 3001
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art11_Population_Zero_And_Small:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_Population_Zero_And_Small:
  # Frontera inferior de la población: un municipio con 0 habitantes del padrón sigue siendo «menos de
  # 3.000» y da los 400 euros. No hay recorte en `$0` de la entrada: es una cifra del padrón, no un
  # importe.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 0
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $400.00
```

### Art. 11.3 — incremento de 200 euros por hijo en los supuestos múltiples

```catala
#[test]
declaration scope Test_W2AN04_Art11_Multiple_Two_Children:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_Multiple_Two_Children:
  # Art. 11.3: «la cuantía correspondiente de la deducción se incrementará en 200 euros por cada hijo».
  # Dos gemelos: (200,00 + 200,00) por hijo x 2 = 800,00 euros.
  definition result.qualifying_births_adoptions_or_foster_placements equals 2
  definition result.municipality_population equals 20000
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art11_Multiple_Two_Children_Depopulation:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_Multiple_Two_Children_Depopulation:
  # Art. 11.2 y 11.3 juntos: la cuantía que se incrementa es la de 400 euros del municipio en
  # despoblación, de modo que la cuantía por hijo es 600,00 y dos gemelos dan 1.200,00 euros.
  definition result.qualifying_births_adoptions_or_foster_placements equals 2
  definition result.municipality_population equals 1500
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art11_Multiple_Three_Children_Depopulation:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_Multiple_Three_Children_Depopulation:
  # El incremento es por hijo y no una sola vez por parto: tres trillizos en un municipio en
  # despoblación dan 3 x 600,00 = 1.800,00 euros.
  definition result.qualifying_births_adoptions_or_foster_placements equals 3
  definition result.municipality_population equals 2999
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $1,800.00
```

### Art. 11.4 — reparto por partes iguales y redondeo único

```catala
#[test]
declaration scope Test_W2AN04_Art11_Shared_Two_Taxpayers:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_Shared_Two_Taxpayers:
  # Art. 11.4: dos contribuyentes con derecho, partes iguales. 200,00 / 2 = 100,00 euros.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 20000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_adoption_or_foster_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art11_Shared_Three_Taxpayers_Single_Rounding:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_Shared_Three_Taxpayers_Single_Rounding:
  # Art. 11.2 y 11.4: 400,00 / 3 = 133,3333... euros. Un solo redondeo (ADR 003 §3.c.1 y §3.d.1):
  # 133,33 y no 133,34, que es lo que daría repartir un importe ya redondeado.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 1500
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.birth_adoption_or_foster_deduction = $133.33
```

```catala
#[test]
declaration scope Test_W2AN04_Art11_Multiple_Shared_Two_Taxpayers:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_Multiple_Shared_Two_Taxpayers:
  # Art. 11.3 y 11.4: 2 hijos x 600,00 / 2 contribuyentes = 600,00 euros por declaración.
  definition result.qualifying_births_adoptions_or_foster_placements equals 2
  definition result.municipality_population equals 1500
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_adoption_or_foster_deduction = $600.00
```

### Clase `zero_divisor` y contadores fuera de dominio

```catala
#[test]
declaration scope Test_W2AN04_Art11_Zero_Divisor:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_Zero_Divisor:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` es una precondición (entero >= 1) y el valor
  # fuera de contrato 0 se acota a 1 con `Integer.max of (..., 1)`, sin dividir por cero: el importe
  # queda entero (400,00) en lugar de desbordarse.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 1500
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_adoption_or_foster_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art11_Negative_Children_Count:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_W2AN04_Art11_Negative_Children_Count:
  # El contador de hijos es una precondición (entero >= 0) y se acota en 0: un importe de deducción en
  # cuota nunca es negativo (ADR 003 §4.1). 400,00 x (-1) se queda en 0,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals -1
  definition result.municipality_population equals 1500
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $0.00
```

## Artículo 12 — adopción internacional y límite de la suma de bases imponibles

### Art. 12.1 — 600 euros por cada hijo adoptado en el ámbito internacional

```catala
#[test]
declaration scope Test_W2AN04_Art12_One_Adopted_Child:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_One_Adopted_Child:
  # Art. 12.1: 600 euros por un hijo adoptado en el ámbito internacional, con la suma de bases más
  # baja posible ($0 + $0) dentro del límite del art. 12.2. Es también el caso de bases a cero.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_One_Adopted_Child_One_Cent_Bases:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_One_Adopted_Child_One_Cent_Bases:
  # Frontera inferior de la suma de bases por encima de cero: con 0,01 euros de base del ahorro la
  # suma sigue dentro del límite de 80.000 euros del art. 12.2 y la deducción es la del art. 12.1.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Zero_Adopted_Children:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Zero_Adopted_Children:
  # Sin hijos adoptados en el ámbito internacional no hay cuantía aunque el límite de renta se cumpla.
  definition result.internationally_adopted_children_count equals 0
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Two_Adopted_Children:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Two_Adopted_Children:
  # La cuantía es por hijo adoptado: 2 x 600,00 = 1.200,00 euros.
  definition result.internationally_adopted_children_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $1,200.00
```

### Art. 12.2 en tributación individual — frontera de los 80.000 euros

```catala
#[test]
declaration scope Test_W2AN04_Art12_Individual_80_000_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Individual_80_000_00:
  # u del umbral de 80.000 euros: «no sea superior a» es `<=` (ADR 003 §1.1), así que la suma exacta
  # de 80.000,00 euros sigue dando derecho a la deducción.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Individual_80_000_01:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Individual_80_000_01:
  # u + 0,01 del umbral en individual: 80.000,01 euros superan el límite y no hay deducción. Con la
  # modalidad conjunta el mismo importe sí daría derecho, así que el caso discrimina el par 80.000 /
  # 100.000 del art. 12.2.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Individual_80_000_01_Split_Bases:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Individual_80_000_01_Split_Bases:
  # El límite se mide sobre la SUMA de las dos bases: 79.999,99 de base general + 0,02 de base del
  # ahorro son 80.000,01 euros y quedan fuera, aunque cada base por separado esté muy por debajo del
  # umbral.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $79,999.99
  definition result.savings_tax_base equals $0.02
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Individual_79_999_99:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Individual_79_999_99:
  # u - 0,01 del umbral en individual: 79.999,99 euros están dentro y la deducción es la del
  # art. 12.1.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $79,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Individual_Split_Bases_At_Limit:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Individual_Split_Bases_At_Limit:
  # La suma de las dos bases en el límite exacto: 40.000,00 + 40.000,00 = 80.000,00 euros, dentro del
  # umbral individual del art. 12.2.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Individual_100_000_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Individual_100_000_00:
  # El umbral de 80.000 euros es el de la tributación individual: con 100.000,00 euros de suma de
  # bases y modalidad individual no hay deducción, aunque el mismo importe en conjunta sí la daría.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```

### Art. 12.2 en tributación conjunta — frontera de los 100.000 euros

```catala
#[test]
declaration scope Test_W2AN04_Art12_Joint_99_999_99:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Joint_99_999_99:
  # u - 0,01 del umbral en conjunta: 99.999,99 euros están dentro, así que la deducción es la del
  # art. 12.1.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $99,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Joint_100_000_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Joint_100_000_00:
  # u del umbral en conjunta: «no sea superior a 100.000 euros» es `<=`, de modo que los 100.000,00
  # exactos dan derecho a la deducción.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $99,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Joint_100_000_01:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Joint_100_000_01:
  # u + 0,01 del umbral en conjunta: 100.000,01 euros superan el límite del art. 12.2 y no hay
  # deducción.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $100,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Joint_80_000_01:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Joint_80_000_01:
  # El importe que queda fuera del umbral individual (80.000,01) está dentro del conjunto: el módulo
  # lee el límite de la modalidad que llega en `filing_mode` y no aplica un único tope de 80.000.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```

### Art. 12.4 — reparto por partes iguales y redondeo único

```catala
#[test]
declaration scope Test_W2AN04_Art12_Shared_Two_Taxpayers:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Shared_Two_Taxpayers:
  # Art. 12.4: dos contribuyentes con derecho, partes iguales. 600,00 / 2 = 300,00 euros.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Shared_Three_Taxpayers:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Shared_Three_Taxpayers:
  # Art. 12.1 y 12.4: 2 hijos x 600,00 / 3 contribuyentes = 400,00 euros, con un solo redondeo.
  definition result.internationally_adopted_children_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.international_adoption_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Shared_Single_Rounding:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Shared_Single_Rounding:
  # 600,00 / 7 = 85,7142... euros. Un solo redondeo (ADR 003 §3.c.1 y §3.d.1): 85,71.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.international_adoption_deduction = $85.71
```

### Clase `zero_divisor` y contadores fuera de dominio

```catala
#[test]
declaration scope Test_W2AN04_Art12_Zero_Divisor:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Zero_Divisor:
  # Clase `zero_divisor`: el valor fuera de contrato 0 de `taxpayers_sharing_deduction` se acota a 1
  # con `Integer.max of (..., 1)` y el importe queda entero (600,00) en lugar de dividir por cero.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.international_adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Negative_Children_Count:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Negative_Children_Count:
  # El número de hijos adoptados es una precondición (entero >= 0) y se acota en 0: la deducción en
  # cuota nunca es negativa (ADR 003 §4.1). 600,00 x (-1) se queda en 0,00.
  definition result.internationally_adopted_children_count equals -1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN04_Art12_Negative_General_Base:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_W2AN04_Art12_Negative_General_Base:
  # Una base imponible general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003
  # §4.1): la suma queda en -$9,999.99 y el límite del art. 12.2 se cumple igual, así que la
  # deducción del art. 12.1 se practica. La base no se recorta en el módulo.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```
