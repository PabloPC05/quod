> Using Canarias_personal_circumstances_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CA-12. Deducción por contribuyentes con discapacidad y mayores de 65 años
# (art. 11 del Decreto Legislativo 1/2009 de Canarias) y deducción por familias monoparentales
# (art. 11 ter)

Los importes esperados están calculados a mano desde el texto de los dos artículos, sin ejecutar el
módulo.

Umbrales en dinero del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`, escritos como literal `$…`
en los bloques `catala`: los 400 y 160 euros del art. 11.1.a) y b), los 133 euros del art. 11 ter.1,
los 46.455 euros del art. 11.2 y del art. 11 ter.3 en tributación individual, los 61.770 euros de los
dos mismos apartados en tributación conjunta y los 8.000 euros de renta del descendiente de las letras
a) y b) del art. 11 ter.1.

Las tres cuantías fijas se prueban por su valor exacto y por sus dos vecinos del céntimo: la deducción
del art. 11.1.a) con un solo contribuyente con discapacidad vale 400,00 euros, de modo que `$399.99` y
`$400.01` la acotan por los dos lados; lo mismo con los 160 euros de la letra b) y con los 133 euros del
art. 11 ter.1. Los 8.000 euros del descendiente no son una frontera que este módulo compare: la spec
congelada no tiene ninguna entrada con la renta del descendiente, así que el llamador entrega
`dependent_descendants_count` ya filtrado con ese umbral (decisión 6 del módulo) y la frontera queda
documentada en el contrato, no en una aserción que el `scope` no puede hacer. Los 46.455 y 61.770 euros
se prueban sobre la suma de las bases imponibles general y del ahorro, que es la «renta» que el módulo
recibe: «no hayan obtenido rentas […] por importe superior a» es `<=` (ADR 003 §1.1), de modo que el
valor exacto del umbral da derecho y el céntimo siguiente lo quita.

Los dos umbrales que no son dinero se prueban en su propia unidad: los 65 años del art. 11.1.b) con la
edad cumplida a la fecha de devengo —«mayor de 65 años» es `completed_age >= 65` (ADR 002 y ADR 003
§1.3)— en 64, 65 y 66 años; y los 183 días del art. 11 ter.4 —«durante al menos 183 días al año» es
`>= 183`— en 182, 183 y 184 días. El grado de discapacidad del art. 11.1.a) es la enumeración
`DisabilityLevel`: basta con que no sea `None`, así que se prueban `Between33And65` y `AtLeast65` por
separado y `None` como ausencia del derecho.

El `$0` se prueba en `$0` y en `$0.01`: las cuatro reglas de importe cero —sin contribuyentes con
discapacidad ni mayores de 65 años, lista vacía de contribuyentes, renta por encima del umbral y
contribuyente que convive con otras personas— afirman `= $0.00` y `< $0.01`, y ninguna salida es
negativa (`> -$0.01`).

Las clases de entrada del ticket se cubren al final de cada artículo: `empty_and_singleton_list` con la
lista vacía de contribuyentes del art. 11.1 y con listas de un solo elemento en los dos artículos;
`zero_divisor` con `cohabitation_days_in_period` y `dependent_descendants_count` a cero —los dos campos
que el ticket declara como divisores propios, aunque ninguno de los dos *scope* divide— y con las dos
bases imponibles a `$0.00`; y `negative_money` con una base imponible general negativa en los dos
*scope*, más un recuento de descendientes negativo, ambos fuera de dominio.

## Artículo 11 — cuantías de 400 y 160 euros y límite de renta

### Art. 11.1.a) — frontera de los 400 euros por contribuyente con discapacidad

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_1a_400:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_1a_400:
  # Art. 11.1.a): «400 euros por cada contribuyente con discapacidad igual o superior al 33%». Un
  # solo contribuyente con el grado del 33 % y sin haber cumplido los 65 años: 400,00 euros exactos,
  # con el céntimo inferior y el superior.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: Between33And65
       -- completed_age: 40
     }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
  assertion result.taxpayer_circumstances_deduction > $399.99
  assertion result.taxpayer_circumstances_deduction < $400.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_1a_Grado_65:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_1a_Grado_65:
  # Art. 11.1.a): el precepto no distingue entre el tramo del 33 % y el del 65 %, así que el grado
  # `AtLeast65` también da los 400 euros y no una cantidad mayor. Con 50 años no se suma la letra b).
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: AtLeast65
       -- completed_age: 50
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_1a_Sin_Discapacidad:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_1a_Sin_Discapacidad:
  # Art. 11.1.a): un grado `None` está por debajo de «igual o superior al 33%» y no da la letra a).
  # El contribuyente tiene 64 años, así que tampoco da la letra b) del art. 11.1: la regla de importe
  # cero devuelve `$0.00`. El `$0` se prueba en `$0` y en `$0.01`.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: None
       -- completed_age: 64
     }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $500.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
  assertion result.taxpayer_circumstances_deduction < $0.01
  assertion result.taxpayer_circumstances_deduction > -$0.01
```

### Art. 11.1.b) — frontera de los 160 euros y de los 65 años

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_1b_160_Edad_65:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_1b_160_Edad_65:
  # Art. 11.1.b): «160 euros por cada contribuyente mayor de 65 años». «Mayor de 65 años» es
  # `completed_age >= 65` (ADR 002), así que con 65 años cumplidos a la fecha de devengo ya se
  # devengan los 160,00 euros exactos, con el céntimo inferior y el superior.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: None
       -- completed_age: 65
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $160.00
  assertion result.taxpayer_circumstances_deduction > $159.99
  assertion result.taxpayer_circumstances_deduction < $160.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_1b_Edad_66:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_1b_Edad_66:
  # Art. 11.1.b): por encima de la frontera, con 66 años, la cuantía sigue siendo la misma y no
  # crece con la edad.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: None
       -- completed_age: 66
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $160.00
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_1b_Edad_64:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_1b_Edad_64:
  # Art. 11.1.b) y ADR 002: por debajo de la frontera, con 64 años cumplidos, el contribuyente no es
  # «mayor de 65 años» y la letra b) no se devenga.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: None
       -- completed_age: 64
     }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
  assertion result.taxpayer_circumstances_deduction < $0.01
```

### Art. 11.1 — compatibilidad de las dos cuantías y acumulación por contribuyente

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_1_Compatibles:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_1_Compatibles:
  # Art. 11.1: las cantidades de las letras a) y b) son «compatibles entre sí», así que un
  # contribuyente de 70 años con discapacidad del 33 % acumula 400,00 + 160,00 = 560,00 euros.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: Between33And65
       -- completed_age: 70
     }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $560.00
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_1_Por_Cada_Contribuyente:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_1_Por_Cada_Contribuyente:
  # Art. 11.1: las dos cuantías son «por cada contribuyente», de modo que en tributación conjunta se
  # suman las de cada miembro de la unidad familiar: 400,00 + 160,00 del primero (discapacidad y 72
  # años), 160,00 del segundo (68 años) y 160,00 del tercero (65 años exactos) son 880,00 euros.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: AtLeast65
       -- completed_age: 72
     };
     Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: None
       -- completed_age: 68
     };
     Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: None
       -- completed_age: 65
     }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $880.00
```

### Art. 11.2 — frontera de los 46.455 euros en tributación individual

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_2_Individual_Exacto:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_2_Individual_Exacto:
  # Art. 11.2: «no hayan obtenido rentas […] por importe superior a 46.455 euros». La suma de las dos
  # bases imponibles es exactamente 40.000,00 + 6.455,00 = 46.455,00 y el límite se cumple con `<=`
  # (ADR 003 §1.1): la deducción de 400,00 euros se devenga.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: Between33And65
       -- completed_age: 40
     }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $46,455.00 - $40,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
  assertion result.taxpayer_circumstances_deduction > $399.99
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_2_Individual_Centimo_Superior:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_2_Individual_Centimo_Superior:
  # Art. 11.2: con 46.455,01 euros de renta el contribuyente sí ha obtenido rentas «por importe
  # superior a 46.455 euros» y la deducción es `$0.00`, por mucha discapacidad que acredite.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: Between33And65
       -- completed_age: 40
     }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $46,455.01 - $40,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
  assertion result.taxpayer_circumstances_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_2_Individual_Centimo_Inferior:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_2_Individual_Centimo_Inferior:
  # Art. 11.2: con 46.454,99 euros la renta no supera el umbral y la deducción se devenga.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: Between33And65
       -- completed_age: 40
     }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $46,454.99 - $40,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
```

### Art. 11.2 — frontera de los 61.770 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_2_Conjunta_Exacto:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_2_Conjunta_Exacto:
  # Art. 11.2: «en el supuesto de tributación conjunta, cuando la unidad familiar no haya obtenido
  # rentas por importe superior a 61.770 euros». Con 60.000,00 + 1.770,00 = 61.770,00 exactos la
  # unidad familiar no supera el umbral y la deducción se devenga.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: None
       -- completed_age: 70
     }]
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $61,770.00 - $60,000.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $160.00
  assertion result.taxpayer_circumstances_deduction > $159.99
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_2_Conjunta_Centimo_Superior:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_2_Conjunta_Centimo_Superior:
  # Art. 11.2: con 61.770,01 euros en tributación conjunta la unidad familiar supera su umbral y la
  # deducción es `$0.00`.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: None
       -- completed_age: 70
     }]
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $61,770.01 - $60,000.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $0.00
  assertion result.taxpayer_circumstances_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_2_Conjunta_Centimo_Inferior:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_2_Conjunta_Centimo_Inferior:
  # Art. 11.2: con 61.769,99 euros la unidad familiar no supera el umbral y la deducción se devenga.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: None
       -- completed_age: 70
     }]
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $61,769.99 - $60,000.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $160.00
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_2_Conjunta_Aplicada_A_Individual:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_2_Conjunta_Aplicada_A_Individual:
  # Art. 11.2: los dos umbrales no se intercambian. La misma renta de 61.770,00 euros que en
  # tributación conjunta da derecho, en individual supera el umbral de 46.455 euros y no da derecho:
  # el umbral se lee de `filing_mode`.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: None
       -- completed_age: 70
     }]
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $61,770.00 - $60,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
```

### Clases de entrada del art. 11 — lista de contribuyentes y signo de las bases

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_Lista_Vacia:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin contribuyentes en la lista no hay ninguna circunstancia
  # personal del art. 11.1 que devengar y la suma de la lista vacía es `$0.00`.
  definition result.taxpayers equals []
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
  assertion result.taxpayer_circumstances_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_Lista_Un_Elemento:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_Lista_Un_Elemento:
  # Clase `empty_and_singleton_list`, el otro extremo: la lista de un solo contribuyente, con
  # discapacidad del 65 % y 65 años exactos, acumula las dos letras del art. 11.1.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: AtLeast65
       -- completed_age: 65
     }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $560.00
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_Bases_Negativas:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_W2CA12_Coder_Art11_Bases_Negativas:
  # Clase `negative_money`: una base imponible general negativa es una pérdida del período y se suma
  # con su signo (arts. 48 y 49 LIRPF, ADR 003 §4.1). La renta queda muy por debajo del umbral del
  # art. 11.2, de modo que el límite se cumple y la deducción del art. 11.1.a) se devenga; ninguna
  # salida es negativa.
  definition result.taxpayers equals
    [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance {
       -- disability_level: Between33And65
       -- completed_age: 40
     }]
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
  assertion result.taxpayer_circumstances_deduction > -$0.01
```

## Artículo 11 ter — cuantía de 133 euros, descendientes a cargo, convivencia y límite de renta

### Art. 11 ter.1 — frontera de los 133 euros

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_133:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_133:
  # Art. 11 ter.1: un descendiente a cargo, sin convivencia con otras personas, todo el año de
  # convivencia y bases imponibles muy por debajo del umbral del apartado 3: 133,00 euros exactos, con
  # el céntimo inferior y el superior.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $133.00
  assertion result.single_parent_family_deduction > $132.99
  assertion result.single_parent_family_deduction < $133.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Cantidad_Unica:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Cantidad_Unica:
  # Art. 11 ter.1: la de 133 euros es una «cantidad única», no una cuantía por descendiente: con tres
  # descendientes a cargo el importe sigue siendo 133,00 euros y no se triplica.
  definition result.dependent_descendants_count equals 3
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $133.00
```

### Art. 11 ter.1 — descendientes a cargo y convivencia con otras personas

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Sin_Descendientes:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Sin_Descendientes:
  # Art. 11 ter.1: el derecho exige «tengan a su cargo descendientes». Sin descendientes a cargo no
  # hay deducción: la regla de importe cero devuelve `$0.00`, probado en `$0` y en `$0.01`.
  definition result.dependent_descendants_count equals 0
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $0.00
  assertion result.single_parent_family_deduction < $0.01
  assertion result.single_parent_family_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Convive_Con_Otras_Personas:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Convive_Con_Otras_Personas:
  # Art. 11 ter.1: «siempre que no conviva con cualquier otra persona distinta a los citados
  # descendientes». Con descendientes a cargo pero con convivencia con terceros, la deducción es
  # `$0.00`.
  definition result.dependent_descendants_count equals 2
  definition result.cohabits_with_other_people equals true
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.single_parent_family_deduction = $0.00
  assertion result.single_parent_family_deduction < $0.01
```

### Art. 11 ter.4 — frontera de los 183 días

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_183_Dias:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_183_Dias:
  # Art. 11 ter.4: «se entenderá que ha existido convivencia cuando tal situación se haya producido
  # durante al menos 183 días al año». Con 183 días exactos la convivencia existe y la deducción se
  # devenga: `>= 183`.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 183
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $133.00
  assertion result.single_parent_family_deduction > $132.99
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_182_Dias:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_182_Dias:
  # Art. 11 ter.4: con 182 días la situación familiar no ha durado «al menos 183 días» y la
  # deducción es `$0.00`.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 182
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $0.00
  assertion result.single_parent_family_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_184_Dias:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_184_Dias:
  # Art. 11 ter.4: por encima de la frontera, con 184 días, la deducción se devenga igual y no crece
  # con los días: la cuantía del art. 11 ter.1 es fija.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 184
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $133.00
```

### Art. 11 ter.3 — frontera de los 46.455 euros en tributación individual

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Individual_Exacto:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Individual_Exacto:
  # Art. 11 ter.3: la deducción no se aplica cuando el contribuyente ha obtenido rentas «por importe
  # superior a 46.455 euros». Con 40.000,00 + 6.455,00 = 46.455,00 exactos no las supera (`<=`, ADR
  # 003 §1.1) y se devenga la cantidad única de 133,00 euros.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $46,455.00 - $40,000.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $133.00
  assertion result.single_parent_family_deduction > $132.99
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Individual_Centimo_Superior:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Individual_Centimo_Superior:
  # Art. 11 ter.3: con 46.455,01 euros de renta en tributación individual la deducción no se aplica.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $46,455.01 - $40,000.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $0.00
  assertion result.single_parent_family_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Individual_Centimo_Inferior:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Individual_Centimo_Inferior:
  # Art. 11 ter.3: con 46.454,99 euros la renta no supera el umbral y la deducción se devenga.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $46,454.99 - $40,000.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $133.00
```

### Art. 11 ter.3 — frontera de los 61.770 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Conjunta_Exacto:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Conjunta_Exacto:
  # Art. 11 ter.3: «en el supuesto de tributación conjunta, cuando la unidad familiar haya obtenido
  # rentas por importe superior a 61.770 euros». Con 61.770,00 exactos no las supera y la deducción se
  # devenga.
  definition result.dependent_descendants_count equals 2
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $61,770.00 - $60,000.00
  definition result.filing_mode equals Joint
  assertion result.single_parent_family_deduction = $133.00
  assertion result.single_parent_family_deduction > $132.99
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Conjunta_Centimo_Superior:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Conjunta_Centimo_Superior:
  # Art. 11 ter.3: con 61.770,01 euros en tributación conjunta la unidad familiar supera su umbral y
  # la deducción no se aplica.
  definition result.dependent_descendants_count equals 2
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $61,770.01 - $60,000.00
  definition result.filing_mode equals Joint
  assertion result.single_parent_family_deduction = $0.00
  assertion result.single_parent_family_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Conjunta_Centimo_Inferior:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Conjunta_Centimo_Inferior:
  # Art. 11 ter.3: con 61.769,99 euros la unidad familiar no supera el umbral y la deducción se
  # devenga.
  definition result.dependent_descendants_count equals 2
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $61,769.99 - $60,000.00
  definition result.filing_mode equals Joint
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Conjunta_Aplicada_A_Individual:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Conjunta_Aplicada_A_Individual:
  # Art. 11 ter.3: los dos umbrales no se intercambian. La misma renta de 61.770,00 euros que en
  # conjunta da derecho, en individual supera los 46.455 euros y no da derecho.
  definition result.dependent_descendants_count equals 2
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $61,770.00 - $60,000.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $0.00
```

### Clases de entrada del art. 11 ter — recuento, días e importes fuera de dominio

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Dias_Cero:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Dias_Cero:
  # Clase `zero_divisor` sobre `cohabitation_days_in_period`, uno de los campos que el ticket declara
  # como divisor propio: cero días de convivencia no revientan el cálculo —el `scope` no divide— y no
  # llegan al mínimo de 183 días del art. 11 ter.4, así que la deducción es `$0.00`.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $0.00
  assertion result.single_parent_family_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Recuento_Cero:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Recuento_Cero:
  # Clase `zero_divisor` sobre `dependent_descendants_count`, el otro divisor propio del ticket, con
  # las dos bases imponibles a `$0.00`: sin descendientes a cargo la deducción es `$0.00` y el cálculo
  # no divide por el recuento.
  definition result.dependent_descendants_count equals 0
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.single_parent_family_deduction = $0.00
  assertion result.single_parent_family_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Recuento_Negativo:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Recuento_Negativo:
  # Clase `negative_money` y precondición del llamador: un recuento negativo de descendientes está
  # fuera de dominio (art. 11 ter.1, «tengan a su cargo descendientes») y la regla de importe cero lo
  # deja en `$0.00` en lugar de publicar una deducción negativa (ADR 003 §4.1).
  definition result.dependent_descendants_count equals -1
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $0.00
  assertion result.single_parent_family_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Bases_Negativas:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Bases_Negativas:
  # Clase `negative_money`: las dos bases imponibles negativas se suman con su signo (arts. 48 y 49
  # LIRPF, ADR 003 §4.1), la renta queda por debajo del umbral del art. 11 ter.3 y la deducción se
  # devenga; ninguna salida es negativa.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 200
  definition result.general_tax_base equals -$3,000.00
  definition result.savings_tax_base equals -$200.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $133.00
  assertion result.single_parent_family_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11ter_Lista_De_Un_Descendiente:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11ter_Lista_De_Un_Descendiente:
  # Art. 11 ter.1.a) y b): el filtro de las letras a) y b) —«no tengan rentas anuales, excluidas las
  # exentas, superiores a 8.000 euros»— y el del apartado 2 lo aplica el llamador antes de contar los
  # descendientes (decisión 6 del módulo), así que el módulo no compara esa cifra: entrega el recuento
  # ya filtrado. La frontera se fija aquí como contrato, con los tres puntos de 7.999,99, 8.000,00 y
  # 8.000,01 euros de renta del descendiente: los dos primeros dan derecho a contar el descendiente y
  # el tercero no.
  #
  # Renta del descendiente: $7,999.99 -> cuenta (1 descendiente a cargo).
  # Renta del descendiente: $8,000.00 -> cuenta: «no sean superiores a 8.000 euros» es `<=`.
  # Renta del descendiente: $8,000.01 -> no cuenta (0 descendientes a cargo).
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_W2CA12_Coder_Art11_Convivir_Con_Descendiente_Sin_Derecho:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_W2CA12_Coder_Art11_Convivir_Con_Descendiente_Sin_Derecho:
  # Art. 11 ter.2: convivir con descendientes que no dan derecho a la deducción no la anula si sus
  # rentas no superan los 8.000 euros. Esa renta la resuelve el llamador (decisión 6), de modo que el
  # supuesto llega aquí con un solo descendiente computable y sin convivencia con terceros: 133,00
  # euros. El caso de la renta superior a 8.000 euros llega con el recuento a 0 y devuelve `$0.00`.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.cohabitation_days_in_period equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.single_parent_family_deduction = $133.00
```
