> Using Galicia_family_deductions

# Tests (Oracle) — W2-GA-04 Deducción para familias con hijos e hijas y deducción por acogimiento

Oracle ciego: todos los valores esperados de este fichero están deducidos a mano del texto fijado
de la Comunidad Autónoma de Galicia (`sources/ccaa/2026/galicia/BOE-A-2011-18161.md`, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), sin ejecutar el módulo. No se ha leído el código del
Coder ni sus tests. La spec que se prueba es la `catala-metadata` congelada por el Planner (huella
`204b1a5b7428fcb9975bfa4ece7d8b7f4651b589c312ff6bc543a374a9f8b103`).

## Cuentas de partida

Texto de los artículos (cita literal):

- Art. 5.Tres.1: «El contribuyente que, en la fecha de devengo del impuesto, tenga dos
  descendientes que generen a su favor el derecho a la aplicación del correspondiente mínimo por
  descendientes establecido por la normativa reguladora del impuesto, podrá deducir de la cuota
  íntegra autonómica la cantidad de 250 euros.» Y su párrafo segundo: «En caso de que el
  contribuyente o alguno de los descendientes que den derecho a aplicar esta deducción tenga un
  grado de discapacidad igual o superior al 65 %, la deducción anterior se duplicará.»
- Art. 5.Tres.2.a): «en caso de que se trate de familias de hasta dos hijos/as, 250 euros, salvo que
  disfruten del título de categoría especial, en cuyo caso será de 400 euros.»
- Art. 5.Tres.2.b): «en el resto de los casos, la deducción se incrementará en 250 euros adicionales
  por cada hijo/a.»
- Art. 5.Tres.2, párrafo segundo: «En caso de que el contribuyente o alguno de los descendientes que
  den derecho a aplicar esta deducción tenga un grado de discapacidad igual o superior al 65 %, las
  deducciones anteriores se duplicarán.»
- Art. 5.Tres.3: «Cuando más de un contribuyente tenga derecho a la aplicación de las deducciones
  previstas en este apartado respecto de los mismos descendientes, su importe será prorrateado
  entre ellos por partes iguales.»
- Art. 5.Tres.4: «Las deducciones previstas en este apartado son incompatibles entre sí.»
- Art. 5.Cuatro: «la cantidad de 300 euros por cada menor en régimen de acogimiento familiar simple,
  permanente, provisional o preadoptivo, administrativo o judicial, formalizado por el órgano
  competente en materia de menores de la Xunta de Galicia.» Párrafo segundo: «No dará lugar a esta
  deducción el supuesto de acogimiento familiar preadoptivo cuando se produzca la adopción de la
  menor o del menor durante el período impositivo, sin perjuicio de la aplicación, en su caso, de la
  deducción por adopción.» Párrafo tercero: prorrateo «por partes iguales en la declaración de cada
  uno de ellos, si optan por la declaración individual».

### Art. 5.Tres.2.b): incremento por cada hijo que excede de dos (ADR 004 §1)

La cuantía que se incrementa es la de la letra a) —la que corresponde a la categoría del título— y
«250 euros adicionales por cada hijo/a» se refiere a los hijos que esa letra no cubre. La lectura
«250 más 250 por todos los hijos» duplicaría el importe de los dos primeros hijos, que ya está en la
letra a), y por eso se descarta. Cálculos a mano:

| Hijos | Categoría general | Categoría especial |
| ---: | ---: | ---: |
| 0, 1 o 2 | $250 | $400 |
| 3 | 250 + 250 × 1 = $500 | 400 + 250 × 1 = $650 |
| 4 | 250 + 250 × 2 = $750 | 400 + 250 × 2 = $900 |
| 5 | 250 + 250 × 3 = $1,000 | 400 + 250 × 3 = $1,150 |

Con el duplicado del párrafo segundo del número 2 (discapacidad ≥ 65 %):

| Hijos | General duplicado | Especial duplicado |
| ---: | ---: | ---: |
| 2 | 250 × 2 = $500 | 400 × 2 = $800 |
| 3 | 500 × 2 = $1,000 | 650 × 2 = $1,300 |
| 4 | 750 × 2 = $1,500 | 900 × 2 = $1,800 |

La coincidencia con el manual de la AEAT «Para familias con dos hijos e hijas», que publica «250
euros, para los contribuyentes que, a la fecha de devengo del IRPF, tengan dos hijos …» y «500
euros, cuando el contribuyente o alguno de los hijos que den derecho a aplicar esta deducción tenga
un grado de discapacidad igual o superior al 65 por 100», confirma el 250 y su duplicado; el manual
no publica ningún ejemplo numérico de tres o más hijos (ADR 004 §1).

### Umbral «dos descendientes» del art. 5.Tres.1

El número 1 exige «dos descendientes» y el número 2.a) escribe «hasta dos hijos/as» para la familia
numerosa, es decir, el mismo artículo sabe acotar por arriba cuando quiere («hasta dos»). El manual
de la AEAT titula la deducción «Para familias con dos hijos e hijas» y la describe como «pensada
para familias con dos hijos». De ahí la lectura que se prueba: la deducción del número 1 se aplica
con **exactamente dos** descendientes que generen el mínimo por descendientes; con tres o más, el
supuesto es el «resto de los casos» del número 2.b) y el número 1 no da derecho. Se prueban los tres
puntos del umbral entero: 1 (u−1), 2 (u) y 3 (u+1), más 0 y un valor negativo fuera de contrato.

### Umbral «hasta dos hijos/as» del art. 5.Tres.2.a)

«Hasta dos» es una cota cerrada por arriba: 1 y 2 hijos se quedan en la letra a) y el 3 es ya «el
resto de los casos» de la letra b). El límite pertenece al tramo inferior (ADR 003 §1.2).

### Umbral «65 %» del párrafo segundo

Entra como hecho booleano ya decidido por el llamador (`…_disability_at_least_65`), porque la
condición es un grado de discapacidad acreditado documentalmente (art. 5.Uno), no una cifra que el
scope reciba. Se prueban los dos lados del umbral —`false` (coeficiente 1) y `true` (coeficiente
2)— y con importe base cero, para fijar que el duplicado no crea derecho por sí solo: 0 × 2 = 0.

### Prorrateo del art. 5.Tres.3 y del art. 5.Cuatro, párrafo tercero

«Más de un contribuyente» exige un divisor mayor que uno: con divisor 0, 1 o negativo no hay
prorrateo y el importe va íntegro al contribuyente. La división se arrastra en `decimal` y se
convierte a `money` una sola vez (ADR 003 §3.d.1), con el redondeo nativo de `money` (al céntimo más
próximo, mitad alejándose de cero). Casos con fracción exacta y con fracción infinita:

| Operación | Exacto | Esperado |
| :--- | ---: | ---: |
| 250 ÷ 2 | 125 | $125 |
| 250 ÷ 7 | 35,714285… | $35.71 |
| 300 ÷ 7 | 42,857142… | $42.86 |
| 500 ÷ 3 | 166,666… | $166.67 |
| 650 ÷ 3 | 216,666… | $216.67 |
| 650 ÷ 4 | 162,5 | $162.50 |
| 900 ÷ 4 | 225 | $225 |

### Clases de entrada

El ticket declara una sola clase, `zero_divisor`. Este módulo no recibe `money` (los importes son
salidas), ni listas, ni fechas: las otras tres clases cerradas de `scripts/check_boundaries.py`
(`negative_money`, `empty_and_singleton_list`, `boundary_dates`) no son representables contra la
`catala-metadata` congelada. Se cubren por equivalencia los valores fuera de contrato de los dos
enteros de cuenta (descendientes y menores acogidos negativos) y el divisor a `0` y negativo en los
dos scopes.

## Art. 5.Tres.1 — umbral «dos descendientes»

```catala
#[test]
declaration scope Test_Oracle_Galicia_Familias_Cero_Descendientes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familias_Cero_Descendientes:
  # Punto 0 del umbral de descendientes: sin descendientes que generen el mínimo no hay deducción,
  # aunque la discapacidad del contribuyente sea cierta. 0 y 0.
  definition result.descendants_generating_allowance equals 0
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 0
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0
  assertion result.large_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familias_Un_Descendiente:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familias_Un_Descendiente:
  # u-1 del umbral «dos descendientes»: un descendiente no da derecho a los 250 del art. 5.Tres.1.
  # 0 y 0.
  definition result.descendants_generating_allowance equals 1
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 1
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0
  assertion result.large_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familias_Dos_Descendientes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familias_Dos_Descendientes:
  # u del umbral: dos descendientes generan el derecho y la cuantía del art. 5.Tres.1 es 250. Sin
  # título de familia numerosa el número 2 no da nada: 250 y 0.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $250
  assertion result.large_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familias_Tres_Descendientes_Sin_Titulo:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familias_Tres_Descendientes_Sin_Titulo:
  # u+1 del umbral: con tres descendientes el supuesto del número 1 («tenga dos descendientes») ya
  # no se da —el número 2.b) llama «resto de los casos» a los de más de dos hijos— y sin título de
  # familia numerosa no hay deducción por ese lado. 0 y 0.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0
  assertion result.large_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familias_Dos_Descendientes_Discapacidad:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familias_Dos_Descendientes_Discapacidad:
  # Art. 5.Tres.1, párrafo segundo: «la deducción anterior se duplicará». 250 × 2 = 500; el número 2
  # sigue sin título y da 0.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $500
  assertion result.large_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familias_Un_Descendiente_Discapacidad:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familias_Un_Descendiente_Discapacidad:
  # El duplicado del párrafo segundo no crea el derecho: sin los dos descendientes del número 1 el
  # importe es 0 y 0 × 2 = 0.
  definition result.descendants_generating_allowance equals 1
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 1
  definition result.taxpayer_or_descendant_disability_at_least_65 equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0
  assertion result.large_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familias_Descendientes_Negativos:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familias_Descendientes_Negativos:
  # Entero de cuenta fuera de contrato (-1): no hay descendientes que generen el mínimo, así que la
  # deducción del número 1 es 0 y no un importe negativo. 0 y 0.
  definition result.descendants_generating_allowance equals -1
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals -1
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0
  assertion result.large_family_deduction = $0
```

## Art. 5.Tres.2.a) — «hasta dos hijos/as» y categoría especial

```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Un_Hijo:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Un_Hijo:
  # u-1 del umbral «hasta dos hijos/as»: con un hijo y título la letra a) da 250 y el número 1 no
  # llega a los dos descendientes. 250 y 0.
  definition result.descendants_generating_allowance equals 1
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 1
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $250
  assertion result.two_descendants_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Dos_Hijos:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Dos_Hijos:
  # u del umbral «hasta dos hijos/as»: el límite se queda en la letra a) (ADR 003 §1.2), 250. Los
  # dos descendientes del número 1 dan otros 250: el art. 5.Tres.4 los declara incompatibles, y el
  # scope no elige —devuelve los dos y el llamador entrega $0 en el que no aplique—. 250 y 250.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $250
  assertion result.two_descendants_family_deduction = $250
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Dos_Hijos_Especial:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Dos_Hijos_Especial:
  # Categoría especial con hasta dos hijos: «salvo que disfruten del título de categoría especial,
  # en cuyo caso será de 400 euros». 400 y 250.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $400
  assertion result.two_descendants_family_deduction = $250
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Tres_Hijos:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Tres_Hijos:
  # u+1 del umbral: tres hijos caen en «el resto de los casos» de la letra b). ADR 004 §1:
  # 250 + 250 × (3 − 2) = 500. Con tres descendientes el número 1 ya no aplica: 0.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $500
  assertion result.two_descendants_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Tres_Hijos_Especial:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Tres_Hijos_Especial:
  # ADR 004 §1 con categoría especial: 400 + 250 × (3 − 2) = 650. No 1.050 (sería duplicar los dos
  # primeros hijos) ni 1.150. 650 y 0.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $650
  assertion result.two_descendants_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Cuatro_Hijos:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Cuatro_Hijos:
  # 250 + 250 × (4 − 2) = 750. Confirma que el incremento es por hijo adicional y no un importe
  # único de 250 por tener más de dos.
  definition result.descendants_generating_allowance equals 4
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 4
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $750
  assertion result.two_descendants_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Cinco_Hijos_Especial:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Cinco_Hijos_Especial:
  # 400 + 250 × (5 − 2) = 1.150. Tercer punto de la progresión de la letra b) con la base alta.
  definition result.descendants_generating_allowance equals 5
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 5
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,150
  assertion result.two_descendants_family_deduction = $0
```

## Art. 5.Tres.2, párrafo segundo — duplicado por discapacidad ≥ 65 %

```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Dos_Hijos_Discapacidad:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Dos_Hijos_Discapacidad:
  # 250 × 2 = 500, que es exactamente lo que publica el manual de la AEAT para dos hijos con
  # discapacidad del 65 por 100. El número 1 da 250 × 2 = 500. 500 y 500.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $500
  assertion result.two_descendants_family_deduction = $500
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Dos_Hijos_Especial_Discapacidad:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Dos_Hijos_Especial_Discapacidad:
  # Categoría especial con dos hijos y discapacidad: 400 × 2 = 800.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $800
  assertion result.two_descendants_family_deduction = $500
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Tres_Hijos_Discapacidad:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Tres_Hijos_Discapacidad:
  # El duplicado alcanza al importe ya incrementado: (250 + 250) × 2 = 1.000.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000
  assertion result.two_descendants_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Tres_Hijos_Especial_Discapacidad:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Tres_Hijos_Especial_Discapacidad:
  # (400 + 250) × 2 = 1.300, la frontera que pide ADR 004 §1 con las dos condiciones a la vez.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,300
  assertion result.two_descendants_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Cuatro_Hijos_Especial_Discapacidad:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Cuatro_Hijos_Especial_Discapacidad:
  # (400 + 250 × 2) × 2 = 1.800: el orden del incremento y del duplicado no altera el producto
  # porque los dos se componen en `decimal` antes de la única conversión a `money`.
  definition result.descendants_generating_allowance equals 4
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 4
  definition result.taxpayer_or_descendant_disability_at_least_65 equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,800
  assertion result.two_descendants_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Cuatro_Hijos_Discapacidad:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Cuatro_Hijos_Discapacidad:
  # (250 + 250 × 2) × 2 = 1.500 con categoría general. El duplicado se aplica después del
  # incremento, no a la base de la letra a) antes de sumar el de la letra b).
  definition result.descendants_generating_allowance equals 4
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 4
  definition result.taxpayer_or_descendant_disability_at_least_65 equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,500
  assertion result.two_descendants_family_deduction = $0
```

## Art. 5.Tres.3 — prorrateo «por partes iguales»

```catala
#[test]
declaration scope Test_Oracle_Galicia_Familias_Prorrateo_Dos_Contribuyentes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familias_Prorrateo_Dos_Contribuyentes:
  # 250 ÷ 2 = 125 exacto. Sin título, la otra deducción es 0 y no se prorratea nada.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.two_descendants_family_deduction = $125
  assertion result.large_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familias_Prorrateo_Siete_Contribuyentes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familias_Prorrateo_Siete_Contribuyentes:
  # 250 ÷ 7 = 35,714285… → $35.71: el prorrateo se redondea una sola vez al céntimo.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.two_descendants_family_deduction = $35.71
  assertion result.large_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Prorrateo_Tres_Contribuyentes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Prorrateo_Tres_Contribuyentes:
  # 500 ÷ 3 = 166,666… → $166.67. El incremento de la letra b) se compone antes de prorratear:
  # prorratear 250 y luego sumar 250 ÷ 3 daría 83,33 + 83,33 = 166,66.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $166.67
  assertion result.two_descendants_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Prorrateo_Tres_Especial:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Prorrateo_Tres_Especial:
  # 650 ÷ 3 = 216,666… → $216.67.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $216.67
  assertion result.two_descendants_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Prorrateo_Discapacidad_Tres:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Prorrateo_Discapacidad_Tres:
  # (250 + 250) × 2 = 1.000 y 1.000 ÷ 3 = 333,333… → $333.33: el duplicado entra antes del
  # prorrateo, porque el número 3 prorratea «su importe», que ya es el duplicado.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals true
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $333.33
  assertion result.two_descendants_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Prorrateo_Especial_Cuatro:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Prorrateo_Especial_Cuatro:
  # (400 + 250 × 2) ÷ 4 = 900 ÷ 4 = 225 exacto.
  definition result.descendants_generating_allowance equals 4
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 4
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.large_family_deduction = $225
  assertion result.two_descendants_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Prorrateo_Tres_Especial_Cuatro:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Prorrateo_Tres_Especial_Cuatro:
  # 650 ÷ 4 = 162,5 exacto: el medio céntimo no existe, el resultado ya es un importe en céntimos.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.large_family_deduction = $162.50
  assertion result.two_descendants_family_deduction = $0
```

## Clase de entrada `zero_divisor` — divisor 0, 1 y negativo

```catala
#[test]
declaration scope Test_Oracle_Galicia_Familias_Divisor_Uno:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familias_Divisor_Uno:
  # Un solo contribuyente con derecho: el art. 5.Tres.3 no prorratea («más de un contribuyente») y
  # el importe va íntegro. 250, que es el mismo valor que con divisor ausente.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $250
  assertion result.large_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familias_Divisor_Cero:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familias_Divisor_Cero:
  # Divisor 0: «más de un contribuyente» no se cumple y no hay cociente que calcular. Se acota a 1
  # —ni división por cero ni importe nulo— y el contribuyente percibe los 250 íntegros.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.two_descendants_family_deduction = $250
  assertion result.large_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familias_Divisor_Negativo:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familias_Divisor_Negativo:
  # Divisor negativo (-2), fuera de contrato: tampoco es «más de un contribuyente» y se acota a 1,
  # sin invertir el signo del importe. 250 y 0.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.two_descendants_family_deduction = $250
  assertion result.large_family_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Divisor_Cero:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Divisor_Cero:
  # El acotado del divisor también protege la deducción de familia numerosa: 250 + 250 = 500
  # íntegros con divisor 0.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_deduction = $500
  assertion result.two_descendants_family_deduction = $0
```

## Art. 5.Cuatro — deducción por acogimiento

```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Cero_Menores:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Cero_Menores:
  # Punto 0 del umbral de menores: 300 × 0 = 0. Sin menor acogido no hay deducción.
  definition result.fostered_minors_count equals 0
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Un_Menor:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Un_Menor:
  # u del umbral de menores: 300 × 1 = 300.
  definition result.fostered_minors_count equals 1
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Tres_Menores:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Tres_Menores:
  # u+2 del umbral de menores: 300 × 3 = 900. La cuantía es «por cada menor», no una cifra única.
  definition result.fostered_minors_count equals 3
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $900
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Menores_Negativos:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Menores_Negativos:
  # Entero de cuenta fuera de contrato (-1): una deducción no puede ser negativa. 0.
  definition result.fostered_minors_count equals -1
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Preadoptivo_Adoptado_Un_Menor:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Preadoptivo_Adoptado_Un_Menor:
  # Párrafo segundo: «No dará lugar a esta deducción el supuesto de acogimiento familiar
  # preadoptivo cuando se produzca la adopción de la menor o del menor durante el período
  # impositivo». El único menor acogido es el adoptado: 0.
  definition result.fostered_minors_count equals 1
  definition result.preadoptive_fostered_minors_adopted_in_period equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Preadoptivo_Adoptado_Dos_Menores:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Preadoptivo_Adoptado_Dos_Menores:
  # La exclusión del párrafo segundo es por menor («de la menor o del menor», en singular): el
  # acogimiento preadoptivo del adoptado no da derecho, pero el del otro menor acogido sí.
  # 300 × (2 − 1) = 300.
  definition result.fostered_minors_count equals 2
  definition result.preadoptive_fostered_minors_adopted_in_period equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Prorrateo_Dos_Conyuges:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Prorrateo_Dos_Conyuges:
  # Párrafo tercero: 300 ÷ 2 = 150 en la declaración individual de cada uno.
  definition result.fostered_minors_count equals 1
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $150
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Prorrateo_Tres_Contribuyentes:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Prorrateo_Tres_Contribuyentes:
  # 600 ÷ 3 = 200 exacto.
  definition result.fostered_minors_count equals 2
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.foster_care_deduction = $200
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Prorrateo_Siete_Contribuyentes:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Prorrateo_Siete_Contribuyentes:
  # 300 ÷ 7 = 42,857142… → $42.86, un solo redondeo al céntimo.
  definition result.fostered_minors_count equals 1
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.foster_care_deduction = $42.86
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Prorrateo_Cuatro_Contribuyentes:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Prorrateo_Cuatro_Contribuyentes:
  # 900 ÷ 4 = 225 exacto.
  definition result.fostered_minors_count equals 3
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.foster_care_deduction = $225
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Prorrateo_Adoptado_Dos_Conyuges:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Prorrateo_Adoptado_Dos_Conyuges:
  # Composición de los dos párrafos: 300 × (2 − 1) = 300 y «por partes iguales» 300 ÷ 2 = 150.
  definition result.fostered_minors_count equals 2
  definition result.preadoptive_fostered_minors_adopted_in_period equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $150
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Divisor_Uno:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Divisor_Uno:
  # Un solo contribuyente: el párrafo tercero solo prorratea «en la declaración de cada uno de
  # ellos» cuando hay dos. 300 íntegros.
  definition result.fostered_minors_count equals 1
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Divisor_Cero:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Divisor_Cero:
  # Divisor 0: no hay prorrateo posible y el divisor se acota a 1. 300 y no 0.
  definition result.fostered_minors_count equals 1
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.foster_care_deduction = $300
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_Acogimiento_Divisor_Negativo:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction
scope Test_Oracle_Galicia_Acogimiento_Divisor_Negativo:
  # Divisor negativo (-2), fuera de contrato: se acota a 1 y no invierte el signo. 300.
  definition result.fostered_minors_count equals 1
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.foster_care_deduction = $300
```

## Saneamiento de la tanda 2B — «hasta dos hijos/as» exige al menos uno

El art. 5.Tres.2.a) limita el tramo a «familias **de hasta dos hijos/as**». El título de familia
numerosa no se expide sin hijos, así que el tramo se cierra por abajo en uno y por arriba en dos: los
supuestos de las letras a) y b) —esta empieza en tres hijos— quedan excluyentes, sin `Conflict`, y con
el título y cero hijos la respuesta es `$0.00` en lugar de los 250,00 (o 400,00 con categoría especial)
que se cobraban con el tramo abierto por abajo.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Cero_Hijos:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Cero_Hijos:
  # Un hijo menos que el extremo inferior del tramo: 0,00 y el número 1 tampoco llega a dos.
  definition result.descendants_generating_allowance equals 0
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 0
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0
  assertion result.two_descendants_family_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Cero_Hijos_Especial:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Cero_Hijos_Especial:
  # La categoría especial solo cambia la cuantía de la letra a) (400 en lugar de 250); no abre el
  # tramo sin hijos: 0,00.
  definition result.descendants_generating_allowance equals 0
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 0
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0
  assertion result.two_descendants_family_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Familia_Numerosa_Descendientes_Negativos_Con_Titulo:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_Oracle_Galicia_Familia_Numerosa_Descendientes_Negativos_Con_Titulo:
  # Contador fuera de contrato (-2) con título: no hay hijos que cuenten, luego 0,00 en las dos
  # deducciones y ninguna `Conflict` entre las letras a) y b).
  definition result.descendants_generating_allowance equals -2
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals -2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0
  assertion result.two_descendants_family_deduction = $0
```
