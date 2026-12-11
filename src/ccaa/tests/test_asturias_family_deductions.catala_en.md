> Using Asturias_family_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AS-09 Deducción para familias numerosas y deducción para familias
# monoparentales (arts. 11 y 12 del Decreto Legislativo 2/2014, de Asturias)

Umbrales de frontera del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`, escritos como literal
`$…` en los bloques `catala`:

- Los 35.000 euros del art. 11.1, párrafo segundo, en tributación individual. Solo obligan a la
  unidad que accede a la deducción por la equiparación del párrafo segundo
  (`two_children_household_without_title = true`), no a la que ostenta el título (ADR 007 §8).
- Los 45.000 euros del mismo párrafo en tributación conjunta.
- Los 45.000 euros del art. 12.5, que tiene **dos** umbrales: la base imponible y la suma de renta
  del período con las anualidades por alimentos exentas del art. 7.k LIRPF. Se prueban los dos por
  separado, porque el segundo mide las anualidades exentas que no entran en la base imponible.
- Los 183 días del art. 12.7, que no son dinero: se prueban en el contador de días de convivencia
  con 182, 183 y 184 días, sobre el período impositivo que va de `|2026-01-01|` a `|2026-12-31|`
  (365 días).

«No resulte superior» y «excedan de» son `<=` en su forma negativa (ADR 003 §1.1): el valor exacto
del umbral da derecho y el céntimo siguiente lo quita. Las cuantías de 1.000, 2.000 y 500 euros son
importes fijos, no umbrales: se prueban por su valor exacto y por el que resulta del prorrateo del
art. 11.3.

Clases de entrada del ticket: `negative_money` con bases imponibles y anualidades negativas —la suma
se conserva con su signo (ADR 003 §4.1) y el límite se cumple igual— y `boundary_dates` con las dos
fronteras del período impositivo de 2026 en el cómputo de los 183 días del art. 12.7. Se añade la
clase `zero_divisor` del divisor del prorrateo (`taxpayers_sharing_deduction` en 0, que el módulo
blinda con `Integer.max of (…, 1)`), aunque el ticket no la declare: el art. 11.3 divide por el
número de contribuyentes con derecho.

Los importes esperados están calculados a mano desde los arts. 11 y 12, sin ejecutar el módulo.

## Artículo 11 — familias numerosas: límite del párrafo segundo

### Los cuatro casos de control del ADR 007 §8

```catala
#[test]
declaration scope Test_W2AS09_Art11_Equivalent_Household_Over_Individual_Limit:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Equivalent_Household_Over_Individual_Limit:
  # Caso de control del ADR 007 §8: unidad de uno o dos ascendientes con dos hijos que accede por la
  # equiparación del párrafo segundo, con 40.000,00 de base imponible (38.000,00 + 2.000,00) en
  # tributación individual. Supera los 35.000 euros del párrafo segundo, así que no deduce nada
  # aunque la categoría sea la general.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $38,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art11_Equivalent_Household_Within_Individual_Limit:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Equivalent_Household_Within_Individual_Limit:
  # La misma unidad con 30.000,00 de base imponible cumple el límite y percibe los 1.000 euros de la
  # categoría general, que es a la que se equipara el párrafo segundo.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $28,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art11_Titled_General_Household_Without_Income_Limit:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Titled_General_Household_Without_Income_Limit:
  # El límite no alcanza a la unidad que ostenta el título (ADR 007 §8): con 40.000,00 de base
  # imponible y dos hijos, pero accediendo por el párrafo primero, la deducción general se cobra
  # entera. La lectura contraria daría 0,00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $38,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art11_Titled_Special_Household_Without_Income_Limit:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Titled_Special_Household_Without_Income_Limit:
  # Art. 11.1 b): la unidad con título de categoría especial percibe 2.000 euros, sin límite de base
  # imponible, también con 40.000,00 de base.
  definition result.large_family_category equals Special
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $38,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $2,000.00
```

### Frontera de los 35.000 euros en tributación individual

```catala
#[test]
declaration scope Test_W2AS09_Art11_Individual_Limit_Below:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Individual_Limit_Below:
  # Frontera inferior: 34.999,99 de base imponible en individual, un céntimo por debajo del umbral del
  # párrafo segundo. Da derecho a los 1.000 euros.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art11_Individual_Limit_At_Threshold:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Individual_Limit_At_Threshold:
  # «No resulte superior a 35 000 euros» es `<=` (ADR 003 §1.1): el valor exacto del umbral da derecho,
  # con la base repartida entre la general y el ahorro como llega del cierre de la Oleada 1.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $35,000.00 - $25,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art11_Individual_Limit_Above:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Individual_Limit_Above:
  # Un céntimo por encima de 35.000,00 quita la deducción de la unidad equiparada.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

### Frontera de los 45.000 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2AS09_Art11_Joint_Limit_Below:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Joint_Limit_Below:
  # Frontera inferior del umbral de conjunta: 44.999,99 de base imponible da derecho a los 1.000
  # euros de la unidad equiparada.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art11_Joint_Limit_At_Threshold:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Joint_Limit_At_Threshold:
  # Los 45.000,00 exactos de base imponible en conjunta dan derecho (`<=`, ADR 003 §1.1).
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $45,000.00 - $40,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art11_Joint_Limit_Above:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Joint_Limit_Above:
  # Un céntimo por encima de 45.000,00 en conjunta quita la deducción de la unidad equiparada.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art11_Individual_Limit_Does_Not_Bind_Joint:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Individual_Limit_Does_Not_Bind_Joint:
  # Los dos umbrales del párrafo segundo no se sustituyen: 35.000,01 pierde la deducción en
  # individual y la conserva en conjunta, donde el techo es de 45.000 euros.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### Prorrateo por partes iguales del art. 11.3

```catala
#[test]
declaration scope Test_W2AS09_Art11_Sharing_Between_Two_Taxpayers:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Sharing_Between_Two_Taxpayers:
  # Art. 11.3 y 11.1 b): 2.000 euros de la categoría especial, con título y sin límite de base
  # imponible, repartidos por partes iguales entre dos contribuyentes con derecho.
  definition result.large_family_category equals Special
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art11_Sharing_Between_Three_Taxpayers_Single_Rounding:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Sharing_Between_Three_Taxpayers_Single_Rounding:
  # Art. 11.1 a) y 11.3: 1.000 euros entre tres contribuyentes son 333,33, no 333,34: la parte se
  # compone en `decimal` y el único producto sobre `money` redondea una sola vez al céntimo (ADR 003
  # §3.c.1 y §3.d.1).
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $333.33
```

```catala
#[test]
declaration scope Test_W2AS09_Art11_Joint_Does_Not_Share:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Joint_Does_Not_Share:
  # Art. 11.3: el prorrateo solo opera si los contribuyentes con derecho «realicen declaración
  # individual del impuesto»; en conjunta la deducción entera va a la única declaración.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art11_Sharing_Divisor_Zero:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Sharing_Divisor_Zero:
  # Clase `zero_divisor` del ticket: `taxpayers_sharing_deduction` es una precondición (entero >= 1).
  # El módulo la acota con `Integer.max of (…, 1)` (ADR 003 §4.4), así que un 0 fuera de contrato no
  # divide por cero y la deducción no se multiplica: 1.000 euros completos de la categoría general.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art11_Equivalent_Household_Sharing_Keeps_Limit:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Equivalent_Household_Sharing_Keeps_Limit:
  # El límite del párrafo segundo se mide sobre la base imponible del contribuyente, no sobre el
  # importe prorrateado: con 30.000,00 de base y dos contribuyentes con derecho, la unidad equiparada
  # percibe 500,00 euros y no los 1.000 enteros.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $500.00
```

### Bases imponibles negativas

```catala
#[test]
declaration scope Test_W2AS09_Art11_Negative_Tax_Base_Meets_Individual_Limit:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_W2AS09_Art11_Negative_Tax_Base_Meets_Individual_Limit:
  # Clase `negative_money`: la suma de las dos bases se conserva con su signo (ADR 003 §4.1), de modo
  # que una base general negativa no se recorta para comparar y el límite de 35.000 euros se cumple.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

## Artículo 12 — familias monoparentales

### Cuantía, custodia compartida y derecho

```catala
#[test]
declaration scope Test_W2AS09_Art12_Base_Amount:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Base_Amount:
  # Art. 12.1: 500 euros para el contribuyente con descendientes a su cargo que convive con ellos todo
  # el período impositivo, sin custodia compartida y con la base imponible muy por debajo de los
  # 45.000 euros del art. 12.5.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art12_Shared_Custody:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Shared_Custody:
  # Art. 12.6: «La presente deducción no resultará aplicable a los supuestos de custodia compartida»,
  # aunque se cumplan la convivencia y los dos umbrales del apartado 5.
  definition result.shared_custody equals true
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

### Frontera de los 183 días del art. 12.7

```catala
#[test]
declaration scope Test_W2AS09_Art12_Cohabitation_182_Days:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Cohabitation_182_Days:
  # Art. 12.7: «se entenderá que ha existido convivencia cuando tal situación se haya producido
  # durante al menos 183 días al año». Con 182 días de los 365 que van de `|2026-01-01|` a
  # `|2026-12-31|` no hay convivencia a efectos de la deducción.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 182
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art12_Cohabitation_183_Days:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Cohabitation_183_Days:
  # «Al menos 183 días» es `>= 183` (ADR 003 §1.1): el día 183, justo la mitad del período de 2026
  # (`|2026-01-01|` a `|2026-12-31|`), ya da derecho a la deducción.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 183
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art12_Cohabitation_184_Days:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Cohabitation_184_Days:
  # Un día más que el umbral del art. 12.7 mantiene la deducción: no hay escalado por días, la
  # deducción del art. 12.1 es una cuantía fija de 500 euros.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 184
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

### Frontera de los 45.000 euros del art. 12.5: base imponible

```catala
#[test]
declaration scope Test_W2AS09_Art12_Tax_Base_Limit_Below:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Tax_Base_Limit_Below:
  # Primer umbral del art. 12.5, un céntimo por debajo: 44.999,99 de base imponible da derecho.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art12_Tax_Base_Limit_At_Threshold:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Tax_Base_Limit_At_Threshold:
  # «No resulte superior a 45.000 euros» es `<=` (ADR 003 §1.1): 45.000,00 exactos dan derecho, con
  # la base repartida entre la general y el ahorro.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art12_Tax_Base_Limit_Above:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Tax_Base_Limit_Above:
  # Un céntimo por encima de 45.000,00 de base imponible quita la deducción.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

### Frontera de los 45.000 euros del art. 12.5: anualidades por alimentos exentas

```catala
#[test]
declaration scope Test_W2AS09_Art12_Food_Annuities_Limit_Below:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Food_Annuities_Limit_Below:
  # Segundo umbral del art. 12.5: la base imponible está muy por debajo de 45.000, pero las
  # anualidades por alimentos exentas del art. 7.k LIRPF suman con la renta del período. Con
  # 44.999,99 de suma total —40.000,00 de base más 4.999,99 exentos— el contribuyente conserva la
  # deducción.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $4,999.99
  assertion result.single_parent_family_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art12_Food_Annuities_Limit_At_Threshold:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Food_Annuities_Limit_At_Threshold:
  # La suma exacta de 45.000,00 —40.000,00 de base imponible más 5.000,00 de anualidades exentas—
  # no «excede» la cifra, así que da derecho a la deducción.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $5,000.00
  assertion result.single_parent_family_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art12_Food_Annuities_Limit_Above:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Food_Annuities_Limit_Above:
  # Un céntimo por encima de la suma de 45.000,00 quita la deducción aunque la base imponible siga
  # siendo de 40.000,00: «No tendrán derecho a deducir cantidad alguna por esta vía».
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $5,000.01
  assertion result.single_parent_family_deduction = $0.00
```

### Bases y anualidades negativas

```catala
#[test]
declaration scope Test_W2AS09_Art12_Negative_Bases:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Negative_Bases:
  # Clase `negative_money`: las dos bases negativas se suman con su signo (ADR 003 §4.1) y los dos
  # umbrales del art. 12.5 se cumplen, así que la deducción se cobra entera.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS09_Art12_Negative_Food_Annuities:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_W2AS09_Art12_Negative_Food_Annuities:
  # Unas anualidades exentas negativas —un ajuste del llamador— no alejan del umbral: la suma del
  # art. 12.5 se conserva con su signo y la deducción se mantiene.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals -$1,000.00
  assertion result.single_parent_family_deduction = $500.00
```
