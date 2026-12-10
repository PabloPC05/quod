> Using Galicia_family_deductions

# Tests de frontera — W2-GA-04. Deducción para familias con hijos e hijas y deducción por acogimiento (arts. 5.Tres y 5.Cuatro del Decreto Legislativo 1/2011)

Los umbrales del ticket se prueban en sus tres puntos. Los dos que son recuentos de personas —«dos
descendientes» del art. 5.Tres.1 y «hasta dos hijos/as» del art. 5.Tres.2.a)— son rangos de números
enteros (ADR 003 §1.2.4), así que se prueban en `u-1`, `u` y `u+1`: uno, dos y tres descendientes, y
uno, dos y tres hijos. El umbral del 65 % —párrafos segundos del art. 5.Tres.1 y 2— no es un importe
con céntimos y el dato congelado lo entrega como hecho acreditado del llamador (art. 5.Uno y art.
3.Tres): se prueban las dos ramas, sin discapacidad del 65 % y con ella, y es la segunda la que
duplica. Las cuantías de 250, 400 y 300 euros no son umbrales de comparación, sino importes legales
que se contrastan al céntimo en cada caso; el `$0` aparece en los supuestos que el texto deja sin
deducción (menos de dos descendientes, menos de un título de familia numerosa, ningún menor acogido
y acogimiento preadoptivo adoptado en el período).

La clase de entrada `zero_divisor` se cubre en los dos `scope`, que prorratean por el número de
contribuyentes con derecho (art. 5.Tres.3 y art. 5.Cuatro, párrafo tercero): con
`taxpayers_sharing_deduction` a 0 la deducción no se divide, porque es la precondición que el ADR 003
§4.4 deja al llamador y el módulo acota el divisor con `Integer.max`.

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo:
250 euros de la regla del número 1; 250 o 400 euros de la letra a) del número 2; la misma cuantía más
250 euros por cada hijo que exceda de dos en la letra b), que es la lectura del ADR 004 §1 (tres
hijos, 500 euros; tres con categoría especial, 650); la duplicación de los párrafos segundos; y el
prorrateo por partes iguales con un solo redondeo final (ADR 003 §3.d.1). Se incluyen los casos en
que la deducción es a la vez múltiplo de 2 y divisible entre 3 y los que dejan fracción de céntimo
(250 entre 3 y 500 entre 3), que es donde se ve el redondeo único.

## 1. Art. 5.Tres.1 — deducción por dos descendientes

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Uno_Cero_Descendientes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Uno_Cero_Descendientes:
  # Sin descendientes con derecho al mínimo no hay deducción (art. 5.Tres.1).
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
declaration scope Test_W2GA04_Coder_Tres_Uno_Un_Descendiente:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Uno_Un_Descendiente:
  # `u - 0.01` del umbral «dos descendientes»: uno solo no da derecho.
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
declaration scope Test_W2GA04_Coder_Tres_Uno_Dos_Descendientes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Uno_Dos_Descendientes:
  # `u` del umbral: dos descendientes con derecho al mínimo, 250 euros.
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
declaration scope Test_W2GA04_Coder_Tres_Uno_Tres_Descendientes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Uno_Tres_Descendientes:
  # `u + 0.01` del umbral: quien tiene tres descendientes tiene dos, así que la
  # deducción del número 1 sigue siendo de 250 euros (decisión 1 de la cabecera del
  # módulo, ADR 003 §1.2.4).
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0.00
  assertion result.large_family_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Uno_Discapacidad_65:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Uno_Discapacidad_65:
  # Párrafo segundo del art. 5.Tres.1: con un grado de discapacidad igual o superior al
  # 65 % la deducción se duplica. 250 × 2 = 500.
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
declaration scope Test_W2GA04_Coder_Tres_Uno_Prorrateo_Dos_Contribuyentes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Uno_Prorrateo_Dos_Contribuyentes:
  # Art. 5.Tres.3: prorrateo por partes iguales entre los dos contribuyentes con
  # derecho. 250 entre 2 = 125.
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
declaration scope Test_W2GA04_Coder_Tres_Uno_Prorrateo_Tres_Contribuyentes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Uno_Prorrateo_Tres_Contribuyentes:
  # 250 entre 3 = 83,333… euros: el redondeo único al céntimo da 83,33 (ADR 003
  # §3.d.1), no 83,34 de una cadena de dos redondeos.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.two_descendants_family_deduction = $83.33
  assertion result.large_family_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Uno_Discapacidad_Y_Prorrateo:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Uno_Discapacidad_Y_Prorrateo:
  # Duplicación y prorrateo juntos: 250 × 2 entre 2 = 250.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals true
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.two_descendants_family_deduction = $250
  assertion result.large_family_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Uno_Cero_Cotitulares:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Uno_Cero_Cotitulares:
  # Clase `zero_divisor`: un número de contribuyentes fuera de contrato (0) no divide,
  # porque el módulo acota el divisor a 1 (ADR 003 §4.4) y la deducción queda entera.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.two_descendants_family_deduction = $250
  assertion result.large_family_deduction = $0
```

## 2. Art. 5.Tres.2 — deducción por familia numerosa

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Un_Hijo:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Un_Hijo:
  # `u - 0.01` del umbral «hasta dos hijos/as»: con un hijo y título, 250 euros.
  definition result.descendants_generating_allowance equals 1
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 1
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0
  assertion result.large_family_deduction = $250
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Dos_Hijos:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Dos_Hijos:
  # `u` del umbral: letra a) del art. 5.Tres.2, 250 euros sin categoría especial.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $250
  assertion result.large_family_deduction = $250
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Dos_Hijos_Categoria_Especial:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Dos_Hijos_Categoria_Especial:
  # Letra a) del art. 5.Tres.2, «salvo que disfruten del título de categoría especial,
  # en cuyo caso será de 400 euros».
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $250
  assertion result.large_family_deduction = $400
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Tres_Hijos:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Tres_Hijos:
  # `u + 0.01` del umbral «hasta dos hijos/as»: letra b) del art. 5.Tres.2 en la lectura
  # del ADR 004 §1, 250 euros de la letra a) más 250 por el hijo que excede de dos = 500.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0.00
  assertion result.large_family_deduction = $500
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Tres_Hijos_Categoria_Especial:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Tres_Hijos_Categoria_Especial:
  # Caso expreso del ADR 004 §1: tres hijos con categoría especial son 400 + 250 = 650.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0.00
  assertion result.large_family_deduction = $650
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Cuatro_Hijos:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Cuatro_Hijos:
  # Letra b) con cuatro hijos: 250 + 250 × 2 = 750.
  definition result.descendants_generating_allowance equals 4
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 4
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0.00
  assertion result.large_family_deduction = $750
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Cuatro_Hijos_Categoria_Especial:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Cuatro_Hijos_Categoria_Especial:
  # Letra b) con categoría especial y cuatro hijos: 400 + 250 × 2 = 900.
  definition result.descendants_generating_allowance equals 4
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 4
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0.00
  assertion result.large_family_deduction = $900
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Sin_Titulo:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Sin_Titulo:
  # El número 2 exige «posea el título de familia numerosa»: sin título, $0 aunque haya
  # tres hijos.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0.00
  assertion result.large_family_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Tres_Hijos_Discapacidad_65:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Tres_Hijos_Discapacidad_65:
  # Párrafo segundo del número 2: la deducción de la letra b) también se duplica.
  # 500 × 2 = 1.000.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0.00
  assertion result.large_family_deduction = $1,000
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Tres_Hijos_Especial_Discapacidad_65:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Tres_Hijos_Especial_Discapacidad_65:
  # Categoría especial, tres hijos y discapacidad del 65 %: (400 + 250) × 2 = 1.300.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $0.00
  assertion result.large_family_deduction = $1,300
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Prorrateo_Dos_Contribuyentes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Prorrateo_Dos_Contribuyentes:
  # Art. 5.Tres.3 sobre la letra b): 500 entre 2 = 250.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.two_descendants_family_deduction = $0.00
  assertion result.large_family_deduction = $250
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Prorrateo_Tres_Contribuyentes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Prorrateo_Tres_Contribuyentes:
  # 500 entre 3 = 166,666… euros: un solo redondeo al céntimo, 166,67.
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.two_descendants_family_deduction = $0.00
  assertion result.large_family_deduction = $166.67
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Dos_Hijos_Prorrateo_Tres_Contribuyentes:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Dos_Hijos_Prorrateo_Tres_Contribuyentes:
  # 250 entre 3 = 83,333… euros: la letra a) prorrateada da 83,33.
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.two_descendants_family_deduction = $83.33
  assertion result.large_family_deduction = $83.33
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Cero_Cotitulares:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Dos_Cero_Cotitulares:
  # Clase `zero_divisor` en el número 2: con 0 contribuyentes el divisor se acota a 1 y
  # la deducción de tres hijos queda entera en 500 (ADR 003 §4.4).
  definition result.descendants_generating_allowance equals 3
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 3
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.two_descendants_family_deduction = $0.00
  assertion result.large_family_deduction = $500
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Cuatro_Incompatibilidad:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction

scope Test_W2GA04_Coder_Tres_Cuatro_Incompatibilidad:
  # Art. 5.Tres.4: las deducciones del apartado son incompatibles entre sí, y el módulo
  # publica las dos sin elegir (ADR 004 §2). Con dos descendientes y título de familia
  # numerosa de dos hijos, ambas valen 250 y el llamador entrega $0 en la que no aplique
  # al llevarlas al cierre del art. 77.1.b).
  definition result.descendants_generating_allowance equals 2
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 2
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.two_descendants_family_deduction = $250
  assertion result.large_family_deduction = $250
```

## 3. Art. 5.Cuatro — deducción por acogimiento

```catala
#[test]
declaration scope Test_W2GA04_Coder_Cuatro_Cero_Menores:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction

scope Test_W2GA04_Coder_Cuatro_Cero_Menores:
  # Sin menores en acogimiento no hay deducción.
  definition result.fostered_minors_count equals 0
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Cuatro_Un_Menor:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction

scope Test_W2GA04_Coder_Cuatro_Un_Menor:
  # 300 euros por cada menor en acogimiento.
  definition result.fostered_minors_count equals 1
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Cuatro_Dos_Menores:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction

scope Test_W2GA04_Coder_Cuatro_Dos_Menores:
  # Dos menores: 300 × 2 = 600.
  definition result.fostered_minors_count equals 2
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $600
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Cuatro_Tres_Menores_Prorrateo_Dos:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction

scope Test_W2GA04_Coder_Cuatro_Tres_Menores_Prorrateo_Dos:
  # Párrafo tercero: prorrateo por partes iguales en la declaración individual de cada
  # miembro del matrimonio o pareja de hecho. 300 × 3 entre 2 = 450.
  definition result.fostered_minors_count equals 3
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $450
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Cuatro_Un_Menor_Prorrateo_Dos:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction

scope Test_W2GA04_Coder_Cuatro_Un_Menor_Prorrateo_Dos:
  # 300 entre 2 = 150.
  definition result.fostered_minors_count equals 1
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $150
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Cuatro_Dos_Menores_Adopcion_En_El_Periodo:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction

scope Test_W2GA04_Coder_Cuatro_Dos_Menores_Adopcion_En_El_Periodo:
  # Párrafo segundo: el acogimiento preadoptivo no da lugar a la deducción cuando se
  # produce la adopción durante el período impositivo.
  definition result.fostered_minors_count equals 2
  definition result.preadoptive_fostered_minors_adopted_in_period equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Cuatro_Un_Menor_Adopcion_Prorrateo_Dos:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction

scope Test_W2GA04_Coder_Cuatro_Un_Menor_Adopcion_Prorrateo_Dos:
  # La exclusión del párrafo segundo se impone al prorrateo del párrafo tercero.
  definition result.fostered_minors_count equals 1
  definition result.preadoptive_fostered_minors_adopted_in_period equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA04_Coder_Cuatro_Cero_Cotitulares:
  output result scope Galicia_family_deductions.GaliciaFosterCareDeduction

scope Test_W2GA04_Coder_Cuatro_Cero_Cotitulares:
  # Clase `zero_divisor` en el acogimiento: con 0 contribuyentes el divisor se acota a 1
  # y los dos menores valen 600 (ADR 003 §4.4).
  definition result.fostered_minors_count equals 2
  definition result.preadoptive_fostered_minors_adopted_in_period equals 0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.foster_care_deduction = $600
```

## Saneamiento de la tanda 2B — «hasta dos hijos/as» exige al menos uno

El art. 5.Tres.2.a) dice «en caso de que se trate de familias **de hasta dos hijos/as**» y el título de
familia numerosa no se expide sin hijos: el tramo se cierra por abajo (`>= 1`) y por arriba (`<= 2`),
de modo que la letra a) y la b) —que empieza en tres hijos— son supuestos excluyentes y no hay
`Conflict` entre ellas. Con el título y cero hijos no hay deducción: la regla general del
art. 5.Tres.2, que exige el título, no aporta importe por sí sola.

```catala
#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Cero_Hijos:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_W2GA04_Coder_Tres_Dos_Cero_Hijos:
  definition result.descendants_generating_allowance equals 0
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 0
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Un título de familia numerosa con cero hijos no existe: la letra a) no aplica y el importe es
  # 0,00 y no los 250,00 que se cobraban con el tramo abierto por abajo.
  assertion result.large_family_deduction = $0
  assertion result.two_descendants_family_deduction = $0

#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Cero_Hijos_Categoria_Especial:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_W2GA04_Coder_Tres_Dos_Cero_Hijos_Categoria_Especial:
  definition result.descendants_generating_allowance equals 0
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.qualifying_children_count equals 0
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  # La categoría especial no abre la letra a) sin hijos: 0,00 y no los 400,00 anteriores.
  assertion result.large_family_deduction = $0
  assertion result.two_descendants_family_deduction = $0

#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Un_Hijo_Sin_Categoria:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_W2GA04_Coder_Tres_Dos_Un_Hijo_Sin_Categoria:
  definition result.descendants_generating_allowance equals 1
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals 1
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  # u del extremo inferior del tramo: un hijo con título cobra los 250,00 de la letra a).
  assertion result.large_family_deduction = $250
  assertion result.two_descendants_family_deduction = $0

#[test]
declaration scope Test_W2GA04_Coder_Tres_Dos_Contador_Negativo_Con_Titulo:
  output result scope Galicia_family_deductions.GaliciaChildrenFamilyDeduction
scope Test_W2GA04_Coder_Tres_Dos_Contador_Negativo_Con_Titulo:
  definition result.descendants_generating_allowance equals -1
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.qualifying_children_count equals -1
  definition result.taxpayer_or_descendant_disability_at_least_65 equals false
  definition result.taxpayers_sharing_deduction equals 1
  # Un contador negativo fuera de dominio no entra en el tramo de «hasta dos hijos/as»: 0,00.
  assertion result.large_family_deduction = $0
  assertion result.two_descendants_family_deduction = $0
```
