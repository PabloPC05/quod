> Using Galicia_birth_deduction
> Using Fiscal_types

# Tests de frontera — W2-GA-03. Deducción por nacimiento o adopción de hijos (art. 5.Dos)

Los umbrales con céntimos del artículo llevan sus tres puntos de frontera, `u - 0,01`, `u` y
`u + 0,01`: 22.000 euros y 22.000,01 euros (art. 5.Dos.1.a) y b) y 2.a) y b), que son los dos lados
del mismo corte) y 31.000 euros (techo del art. 5.Dos.2.a)); el importe `$0` se prueba en `$0` y en
`$0.01`.

Las cuantías fijas no son umbrales de comparación y por eso no llevan `u ± 0,01`: los 300, 360,
1.200 y 2.400 euros, el 20 % del último párrafo del apartado 1 y la duplicación del apartado 4 son
importes y coeficientes que el texto fija, de modo que ningún valor de la base imponible ni del
número de declarantes los cambia de lado. Se prueban por su valor exacto —300, 360, 1.200, 2.400— y
por el del coeficiente que los modifica: 360 × 1,2 = 432 con el incremento del 20 %, 360 × 2 = 720
con la duplicación y 360 × 1,2 × 2 = 864 con los dos. El umbral de los 5.000 habitantes del último
párrafo es de habitantes enteros y se prueba en `u - 1`, `u` y `u + 1` (4.999, 5.000 y 5.001); el
33 % del apartado 4 se prueba con los tres constructores de `Fiscal_types.DisabilityLevel`, que es
como la ley identifica la discapacidad (art. 60.3 LIRPF).

La clase de entrada `zero_divisor` del ticket se cubre con `taxpayers_sharing_deduction` a 0, la
precondición del apartado 3 que el módulo blinda con `Integer.max` (ADR 003 §4.4). El caso de siete
declarantes separa la cadena de un solo redondeo de la de un redondeo por operación: 360 euros con
el incremento del 20 % entre siete son 61,71 y no 61,72.

Los importes esperados están calculados a mano desde el art. 5.Dos del Decreto Legislativo 1/2011,
sin ejecutar el módulo.

```catala
#[test]
declaration scope Test_W2GA03_Coder_Base_22_000_00:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Base_22_000_00:
  # u del umbral de 22.000 euros: «menor o igual a 22.000 euros» es `<=` (ADR 003 §1.1), así
  # que la base exacta del límite se queda en el tramo inferior. Art. 5.Dos.1.b).
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Base_21_999_99:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Base_21_999_99:
  # u - 0,01 del umbral de 22.000 euros: un céntimo por debajo, tramo inferior.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $21,999.99
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Base_22_000_01:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Base_22_000_01:
  # u del umbral de 22.000,01 euros y u + 0,01 del de 22.000: «mayor o igual de 22.000,01
  # euros» es `>=`, así que el importe exacto ya está en el tramo superior. Art. 5.Dos.1.a).
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Base_22_000_02:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Base_22_000_02:
  # u + 0,01 del umbral de 22.000,01 euros: dos céntimos por encima del corte, tramo
  # superior. La base imponible total menos los mínimos no puede caer entre 22.000 y
  # 22.000,01 porque `money` tiene dos decimales.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000.02
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Base_Cero:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Base_Cero:
  # Base imponible total menos los mínimos igual a cero: «menor o igual a 22.000 euros»
  # la incluye. Art. 5.Dos.1.b).
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $0
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Base_Cero_Cero_Uno:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Base_Cero_Cero_Uno:
  # Un céntimo de base: sigue en el tramo inferior del art. 5.Dos.1.b).
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $0.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Techo_30_999_99_Periodo_Uno:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Techo_30_999_99_Periodo_Uno:
  # u - 0,01 del techo de 31.000 euros del art. 5.Dos.2.a), en el primer período
  # siguiente al nacimiento: «comprendida entre 22.000,01 y 31.000 euros» admite 300.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $30,999.99
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Techo_31_000_00_Periodo_Dos:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Techo_31_000_00_Periodo_Dos:
  # u del techo: «comprendida entre 22.000,01 y 31.000 euros» es un rango cerrado por los
  # dos extremos (ADR 003 §1.2), así que la base exacta de 31.000 euros aún deduce 300.
  # Art. 5.Dos.2.a).
  definition result.periods_since_birth_or_adoption equals 2
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.00
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Techo_31_000_01_Periodo_Uno:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Techo_31_000_01_Periodo_Uno:
  # u + 0,01 del techo: por encima de 31.000 euros el art. 5.Dos.2 no fija cuantía, así que
  # en los dos períodos siguientes no hay deducción.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Techo_31_000_01_Periodo_Cero:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Techo_31_000_01_Periodo_Cero:
  # El techo de 31.000 euros es solo del apartado 2: el art. 5.Dos.1.a) no limita la base
  # del período del nacimiento o adopción, que deduce 300 euros sin techo.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $31,000.01
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Segundo_Hijo:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Segundo_Hijo:
  # Art. 5.Dos.1.b), segundo inciso: «Esta cuantía será de 1.200 euros si se trata del
  # segundo hijo», que sustituye a los 360 euros del tramo inferior.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $1,200
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Tercer_Hijo:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Tercer_Hijo:
  # Art. 5.Dos.1.b), segundo inciso: «y de 2.400 si se trata del tercer hijo o siguientes».
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $2,400
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Cuarto_Hijo:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Cuarto_Hijo:
  # «o siguientes»: el cuarto hijo y los posteriores comparten la cuantía del tercero.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 4
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $2,400
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Segundo_Hijo_Periodo_Uno:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Segundo_Hijo_Periodo_Uno:
  # El art. 5.Dos.2.b) reproduce literalmente la escalera del 2.b) de 1.200 euros para el
  # segundo hijo: base exacta de 22.000 euros, primer período siguiente.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $22,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $1,200
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Parto_Multiple_Periodo_Cero:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Parto_Multiple_Periodo_Cero:
  # Art. 5.Dos.1.a), segundo inciso: «En caso de parto múltiple, esta deducción ascenderá a
  # 360 euros por cada hijo». El `scope` se invoca por cada hijo, así que devuelve 360.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $25,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Parto_Multiple_Periodo_Uno:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Parto_Multiple_Periodo_Uno:
  # La frase del parto múltiple solo está en la letra a) del apartado 1: el art. 5.Dos.2.a)
  # la redacta de nuevo sin ella (nota 4 del módulo), de modo que en el período siguiente
  # el tramo superior deduce 300 euros.
  definition result.periods_since_birth_or_adoption equals 1
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $25,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Parto_Multiple_Tramo_Inferior:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Parto_Multiple_Tramo_Inferior:
  # El parto múltiple no toca la letra b): en el tramo inferior el ordinal del hijo manda y
  # el segundo hijo deduce 1.200 euros aunque el parto haya sido múltiple.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $1,200
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Municipio_4_999:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Municipio_4_999:
  # u - 1 del umbral de 5.000 habitantes: «municipios de menos de 5.000 habitantes» es
  # `population < 5000` (ADR 003 §1.1), así que 4.999 lo cumple y el 20 % del último
  # párrafo del apartado 1 lleva los 360 euros a 432.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $432
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Municipio_5_000:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Municipio_5_000:
  # u del umbral: 5.000 habitantes no son «menos de 5.000», así que no hay incremento.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 5000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Municipio_5_001:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Municipio_5_001:
  # u + 1 del umbral de habitantes.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 5001
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Municipio_Fusionado:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Municipio_Fusionado:
  # El último párrafo del apartado 1 es una alternativa: «o en los resultantes de
  # procedimientos de la fusión o incorporación» no lleva límite de población, así que un
  # municipio fusionado de 50.000 habitantes también incrementa la cuantía (300 → 360).
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $25,000
  definition result.municipality_population equals 50000
  definition result.municipality_from_merger_or_incorporation equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Municipio_Grande_Sin_Fusion:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Municipio_Grande_Sin_Fusion:
  # Sin ninguno de los dos supuestos del párrafo no hay incremento: 50.000 habitantes y
  # ninguna fusión dejan la cuantía del tramo superior en 300 euros.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $25,000
  definition result.municipality_population equals 50000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $300
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Discapacidad_Ninguna:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Discapacidad_Ninguna:
  # Frontera inferior del umbral del 33 % del apartado 4: sin grado acreditado no hay
  # persona con discapacidad (art. 60.3 LIRPF) y las cuantías no se duplican.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Discapacidad_33:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Discapacidad_33:
  # u del umbral del 33 %: «Las cuantías fijadas por esta deducción se duplicarán» lleva
  # los 360 euros a 720.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals Between33And65
  assertion result.birth_or_adoption_deduction = $720
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Discapacidad_65:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Discapacidad_65:
  # u + 1 del umbral del 33 %: el grado superior también es «igual o superior al 33 %» y
  # duplica igual, sin cuantía propia en el apartado 4.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $720
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Reparto_Dos_Declarantes:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Reparto_Dos_Declarantes:
  # Art. 5.Dos.3: los hijos que conviven con ambos progenitores se reparten «por partes
  # iguales»: 360 / 2 = 180.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $180
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Reparto_Tres_Segundo_Hijo:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Reparto_Tres_Segundo_Hijo:
  # El reparto se aplica sobre la cuantía del ordinal del hijo: 1.200 / 3 = 400.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 3
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $400
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Reparto_Divisor_Cero:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Reparto_Divisor_Cero:
  # Clase de entrada `zero_divisor`: el número de declarantes es una precondición del
  # llamador (ADR 003 §4.4) y el módulo lo acota a 1 con `Integer.max` antes de dividir, de
  # modo que una entrada a 0 no rompe el cálculo ni inventa un supuesto legal.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 20000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 0
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $360
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Reparto_Siete_Un_Solo_Redondeo:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Reparto_Siete_Un_Solo_Redondeo:
  # Sonda de la cadena de un solo redondeo (ADR 003 §3.d.1): 360 euros con el incremento
  # del 20 % entre siete declarantes son 432 / 7 = 61,714285…, es decir 61,71. Repartir
  # primero en `money` (360 / 7 = 51,43) e incrementar después daría 61,72.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 7
  definition result.child_disability_level equals None
  assertion result.birth_or_adoption_deduction = $61.71
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Incremento_Y_Duplicacion_Repartidos:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Incremento_Y_Duplicacion_Repartidos:
  # Los tres factores del último párrafo del apartado 1, del apartado 4 y del apartado 3 a
  # la vez: 360 × 1,2 × 2 / 2 = 432.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.child_disability_level equals Between33And65
  assertion result.birth_or_adoption_deduction = $432
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Tercer_Hijo_Municipio_Discapacidad:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Tercer_Hijo_Municipio_Discapacidad:
  # 2.400 euros del tercer hijo con el incremento del 20 % y la duplicación, repartidos
  # entre dos: 2.400 × 1,2 × 2 / 2 = 2.880.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $20,000
  definition result.municipality_population equals 4000
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $2,880
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Sin_Deduccion_Con_Incrementos:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Sin_Deduccion_Con_Incrementos:
  # Por encima de 31.000 euros en los períodos siguientes no hay cuantía que incrementar ni
  # duplicar: el coeficiente vale, pero la deducción se queda en cero.
  definition result.periods_since_birth_or_adoption equals 2
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 3
  definition result.tax_base_minus_personal_and_family_allowance equals $40,000
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $0
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Tramo_Superior_Municipio_Duplicado:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Tramo_Superior_Municipio_Duplicado:
  # El mismo coeficiente sobre el tramo superior: 300 × 1,2 × 2 = 720 en un solo declarante.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals false
  definition result.child_position_among_qualifying_children equals 1
  definition result.tax_base_minus_personal_and_family_allowance equals $22,500
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals AtLeast65
  assertion result.birth_or_adoption_deduction = $720
```

```catala
#[test]
declaration scope Test_W2GA03_Coder_Parto_Multiple_Municipio_Duplicado:
  output result scope Galicia_birth_deduction.GaliciaBirthOrAdoptionDeduction
scope Test_W2GA03_Coder_Parto_Multiple_Municipio_Duplicado:
  # Parto múltiple del período del nacimiento con los dos incrementos: 360 × 1,2 × 2 = 864.
  definition result.periods_since_birth_or_adoption equals 0
  definition result.multiple_birth equals true
  definition result.child_position_among_qualifying_children equals 2
  definition result.tax_base_minus_personal_and_family_allowance equals $25,000
  definition result.municipality_population equals 4999
  definition result.municipality_from_merger_or_incorporation equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.child_disability_level equals Between33And65
  assertion result.birth_or_adoption_deduction = $864
```
