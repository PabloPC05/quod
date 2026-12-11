> Using Extremadura_birth_and_foster_deductions
> Using Fiscal_types

# Tests de frontera — W2-EX-03. Parto o adopción múltiple (art. 3 y 12 bis), nacimiento o adopción de descendientes (art. 3 bis) y acogimiento de menores (art. 4)

Los umbrales en dinero del ticket —30.000,00 euros en tributación individual y 55.000,00 en
conjunta— se prueban en `u - 0,01`, `u` y `u + 0,01` sobre la magnitud que comparan los arts. 3.1 y
3 bis.2: la suma de la base imponible general y la del ahorro. Como «no sea superior a» es `<=`
(ADR 003 §1.1), el importe exacto del umbral da derecho a la deducción y es el céntimo siguiente el
que la deja en cero. Las dos fronteras se prueban en los dos *scope* que las llevan —el del art. 3 y
el del art. 3 bis—, y además repartidas entre las dos bases, que es el caso que distingue comparar la
suma de comparar solo una.

| Umbral | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| Individual (arts. 3.1 y 3 bis.2) | $29,999.99 | $30,000.00 | $30,000.01 |
| Conjunta (arts. 3.1 y 3 bis.2) | $54,999.99 | $55,000.00 | $55,000.01 |

Los umbrales que no son importes se prueban con sus valores enteros contiguos, porque los tres
campos son `integer` y no existe el céntimo en ellos:

| Umbral del texto | Valor de dentro | Valor exacto | Valor de fuera |
| :--- | :--- | :--- | :--- |
| «parto o adopción múltiple» (art. 3.1), en hijos | 2 hijos | 2 hijos | 1 hijo |
| «el primero / el segundo / el tercero y siguientes» (art. 3 bis.1), en ordinal | 1, 2 y 3 | 2 y 3 | 4 (sigue en el tramo del tercero) |
| «183 días o más» (art. 4) | 184 días | 183 días | 182 días |
| «superior a 90 días» (art. 4) | 92 días | 91 días | 90 días |
| «población inferior a 3.000 habitantes» (art. 12 bis) | 2.999 habitantes | 3.000 habitantes | 3.001 habitantes |

El suelo en `$0` se fija en los dos extremos que pide el protocolo: deducciones en `$0,00` (art. 3
con un solo hijo, art. 3 bis con el límite superado y art. 4 con 90 días o menos) y deducciones en
`$0,01` (un reparto por partes iguales que deja un céntimo: 600,00 ÷ 60.000 = 0,01 en el art. 3 y
250,00 ÷ 25.000 = 0,01 en el art. 4).

Las cuatro clases de entrada del ticket se cubren al final: `negative_money` con bases imponibles
negativas en los dos *scope* que las reciben y con días de convivencia negativos,
`empty_and_singleton_list` con la lista vacía y la de un solo elemento en los dos *scope* con lista,
`zero_divisor` con `taxpayers_sharing_deduction` a cero y a negativo —el divisor que se blinda— y
`boundary_dates` con la ventana temporal del art. 3 bis.1, que este módulo no calcula porque no
recibe ninguna fecha: el llamador fija el año del nacimiento y los dos siguientes con las fechas de
devengo |2026-12-31|, |2027-12-31| y |2028-12-31|, y los dos tests del tercer hijo en los devengos
|2027-12-31| y |2028-12-31| fijan que la cuantía del ordinal no cambia dentro de la ventana.

Los importes esperados están calculados a mano desde el texto de los artículos, sin ejecutar el
módulo.

## 1. Art. 3.1. Límite de bases imponibles en tributación individual: 30.000,00 euros

```catala
#[test]
declaration scope Test_W2EX03_Coder_Parto_Individual_Umbral_Menos_Un_Centimo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Parto_Individual_Umbral_Menos_Un_Centimo:
  # 29.999,99 + 0,00 = 29.999,99 euros, dentro del límite individual del art. 3.1: un parto de dos
  # hijos da 300,00 × 2 = 600,00 euros.
  definition result.children_count equals 2
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Parto_Individual_En_El_Umbral:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Parto_Individual_En_El_Umbral:
  # 30.000,00 + 0,00 = 30.000,00 euros, que «no es superior a 30.000 euros»: el umbral exacto da
  # derecho a la deducción (ADR 003 §1.1) y un parto de dos hijos vale 600,00 euros.
  definition result.children_count equals 2
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Parto_Individual_Umbral_Mas_Un_Centimo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Parto_Individual_Umbral_Mas_Un_Centimo:
  # 30.000,01 + 0,00 = 30.000,01 euros: un céntimo por encima del límite individual deja la
  # deducción en 0,00 euros aunque el parto de dos hijos valga 600.
  definition result.children_count equals 2
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Parto_Individual_Umbral_Repartido_Entre_Las_Dos_Bases:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Parto_Individual_Umbral_Repartido_Entre_Las_Dos_Bases:
  # El art. 3.1 compara «la suma de la base imponible general y del ahorro»: 20.000,00 + 10.000,00
  # = 30.000,00 euros, exactamente el umbral, así que la deducción de tres hijos —900,00 euros— se
  # concede. Es el caso que distingue comparar la suma de comparar solo una de las dos bases.
  definition result.children_count equals 3
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $900.00
```

## 2. Art. 3.1. Límite de bases imponibles en tributación conjunta: 55.000,00 euros

```catala
#[test]
declaration scope Test_W2EX03_Coder_Parto_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Parto_Conjunta_Umbral_Menos_Un_Centimo:
  # 54.999,99 + 0,00 = 54.999,99 euros, dentro del límite de la tributación conjunta: tres hijos
  # en el parto dan 300,00 × 3 = 900,00 euros.
  definition result.children_count equals 3
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Parto_Conjunta_En_El_Umbral:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Parto_Conjunta_En_El_Umbral:
  # 55.000,00 + 0,00 = 55.000,00 euros, que «no es superior a 55.000 euros» en tributación
  # conjunta: el umbral exacto concede la deducción de 900,00 euros.
  definition result.children_count equals 3
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Parto_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Parto_Conjunta_Umbral_Mas_Un_Centimo:
  # 55.000,01 + 0,00 = 55.000,01 euros: un céntimo por encima del límite conjunto deja la
  # deducción en 0,00 euros.
  definition result.children_count equals 3
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

## 3. Art. 3.1. Parto o adopción múltiple: uno, dos y tres hijos

```catala
#[test]
declaration scope Test_W2EX03_Coder_Parto_Un_Solo_Hijo_No_Es_Multiple:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Parto_Un_Solo_Hijo_No_Es_Multiple:
  # Art. 3.1: la deducción se concede «en el caso de parto o adopción múltiple», así que un solo
  # hijo nacido en el período no da derecho a nada aunque la base imponible esté muy por debajo del
  # umbral (suelo en $0, ADR 003 §4.1).
  definition result.children_count equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Parto_Dos_Hijos:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Parto_Dos_Hijos:
  # Art. 3.1: 300,00 euros por hijo; dos hijos en el parto son 600,00 euros. Es la primera vez que
  # el supuesto del precepto se cumple.
  definition result.children_count equals 2
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Parto_Tres_Hijos:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Parto_Tres_Hijos:
  # Art. 3.1: 300,00 euros por hijo; tres hijos en el parto son 900,00 euros. La cuantía es lineal
  # en el número de hijos y no una escala.
  definition result.children_count equals 3
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $900.00
```

## 4. Art. 3.2. Reparto por partes iguales y extremos del divisor

```catala
#[test]
declaration scope Test_W2EX03_Coder_Parto_Repartido_Entre_Dos_Contribuyentes:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Parto_Repartido_Entre_Dos_Contribuyentes:
  # Art. 3.2: «Cuando los hijos que den derecho a la deducción convivan con más de un
  # contribuyente, el importe de la deducción se prorrateará por partes iguales»: 600,00 ÷ 2 =
  # 300,00 euros.
  definition result.children_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Parto_Reparto_Con_Centimo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Parto_Reparto_Con_Centimo:
  # Suelo en $0,01: 600,00 ÷ 60.000 = 0,01 euros exactos, el importe positivo más pequeño que
  # puede publicar la deducción después de un reparto por partes iguales.
  definition result.children_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 60000
  assertion result.multiple_birth_deduction = $0.01
```

## 5. Art. 12 bis. Población inferior a 3.000 habitantes y sus dos letras

```catala
#[test]
declaration scope Test_W2EX03_Coder_Poblacion_Menos_Uno_Familia_Numerosa:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Poblacion_Menos_Uno_Familia_Numerosa:
  # Art. 12 bis: 2.999 habitantes —«población inferior a 3.000 habitantes» (ADR 003 §1.1)— y
  # título de familia numerosa (letra a). Sin límite en las bases imponibles: los 40.000 euros de
  # base imponible, que superan los 30.000 del art. 3.1, no impiden la deducción de dos hijos:
  # 600,00 euros.
  definition result.children_count equals 2
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Poblacion_En_El_Umbral_No_Excluye:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Poblacion_En_El_Umbral_No_Excluye:
  # Art. 12 bis: 3.000 habitantes no es «población inferior a 3.000», así que la exclusión no
  # opera y vuelve a mandar el límite del art. 3.1: con 40.000 euros de base imponible la
  # deducción es 0,00 euros.
  definition result.children_count equals 2
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Poblacion_Mas_Uno_No_Excluye:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Poblacion_Mas_Uno_No_Excluye:
  # Art. 12 bis: 3.001 habitantes, un habitante por encima del umbral, con título de familia
  # numerosa: la exclusión no opera y el límite del art. 3.1 deja la deducción en 0,00 euros.
  definition result.children_count equals 2
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3001
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Poblacion_Menos_Uno_Ascendiente_Dos_Hijos:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Poblacion_Menos_Uno_Ascendiente_Dos_Hijos:
  # Art. 12 bis b): 2.999 habitantes y ascendiente separado legalmente o sin vínculo matrimonial
  # con dos hijos sin anualidades por alimentos y con la totalidad del mínimo por descendientes.
  # La segunda letra del precepto basta por sí sola para excluir el límite: 600,00 euros.
  definition result.children_count equals 2
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Poblacion_Menos_Uno_Sin_Letras:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Poblacion_Menos_Uno_Sin_Letras:
  # Art. 12 bis: municipio pequeño sin ninguna de las dos letras (ni familia numerosa ni
  # ascendiente con dos hijos). El precepto exige el municipio «y además» una de las dos, así que
  # sigue mandando el límite del art. 3.1 y la deducción es 0,00 euros.
  definition result.children_count equals 2
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

## 6. Art. 3 bis.1. Ordinal del hijo: primero, segundo, tercero y siguientes

```catala
#[test]
declaration scope Test_W2EX03_Coder_Ordinal_Primer_Hijo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Ordinal_Primer_Hijo:
  # Art. 3 bis.1 a): «500 euros por el primer hijo».
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Ordinal_Segundo_Hijo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Ordinal_Segundo_Hijo:
  # Art. 3 bis.1 b): «1.000 euros por el segundo hijo».
  definition result.birth_or_adoption_ordinals equals [2]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Ordinal_Tercer_Hijo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Ordinal_Tercer_Hijo:
  # Art. 3 bis.1 c): «1.200 euros por el tercero y siguientes». Es el caso de control del ADR 007
  # §3: tercer hijo nacido en 2026 en una unidad con dos hijos anteriores y base imponible de
  # 25.000 euros, por debajo de los 30.000 del art. 3 bis.2.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Ordinal_Tercer_Hijo_Devengo_2027:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Ordinal_Tercer_Hijo_Devengo_2027:
  # Art. 3 bis.1: la deducción del tercer hijo se practica «de dicho año y de los dos siguientes»,
  # y el año del ejercicio es el de devengo, |2027-12-31| para el segundo de los tres. El módulo
  # no recibe la fecha: la ventana la fija el llamador y la cuantía del ordinal es la misma,
  # 1.200,00 euros, que en |2026-12-31| (ADR 007 §3: «el mismo importe en 2026, 2027 y 2028»).
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Ordinal_Tercer_Hijo_Devengo_2028:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Ordinal_Tercer_Hijo_Devengo_2028:
  # Art. 3 bis.1: el tercer año de la ventana de tres años vence en el devengo |2028-12-31| y la
  # deducción del tercer hijo sigue siendo de 1.200,00 euros. En el devengo siguiente el hijo deja
  # de estar en la lista del llamador y el caso es el de la lista vacía de la sección 10.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Ordinal_Cuarto_Hijo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Ordinal_Cuarto_Hijo:
  # Art. 3 bis.1 c): el cuarto hijo sigue en los 1.200 euros del tramo «tercero y siguientes»; la
  # escala no crece a partir del tercero.
  definition result.birth_or_adoption_ordinals equals [4]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Mellizos_Ordinales_Primero_Y_Segundo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Mellizos_Ordinales_Primero_Y_Segundo:
  # ADR 007 §3: dos gemelos ocupan los ordinales primero y segundo, de modo que la deducción es
  # 500,00 + 1.000,00 = 1.500,00 euros y no 500,00 + 500,00.
  definition result.birth_or_adoption_ordinals equals [1; 2]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Ordinal_Fuera_De_Dominio:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Ordinal_Fuera_De_Dominio:
  # Un ordinal cero no es «el primero» ni ningún otro escalón del art. 3 bis.1: es un dato fuera de
  # contrato del llamador y no aporta sumando (suelo en $0, ADR 003 §4.1).
  definition result.birth_or_adoption_ordinals equals [0]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

## 7. Art. 3 bis.2. Límite de bases imponibles en tributación individual y conjunta

```catala
#[test]
declaration scope Test_W2EX03_Coder_Nacimiento_Individual_Umbral_Menos_Un_Centimo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Nacimiento_Individual_Umbral_Menos_Un_Centimo:
  # 29.999,99 + 0,00 = 29.999,99 euros, dentro del límite individual del art. 3 bis.2: el tercer
  # hijo vale 1.200,00 euros.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Nacimiento_Individual_En_El_Umbral:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Nacimiento_Individual_En_El_Umbral:
  # 30.000,00 + 0,00 = 30.000,00 euros: «no podrá ser superior a 30.000 euros» es `<=` (ADR 003
  # §1.1), así que el umbral exacto concede la deducción de 1.200,00 euros.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Nacimiento_Individual_Umbral_Mas_Un_Centimo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Nacimiento_Individual_Umbral_Mas_Un_Centimo:
  # 30.000,01 + 0,00 = 30.000,01 euros: un céntimo por encima del límite individual deja la
  # deducción en 0,00 euros.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Nacimiento_Individual_Umbral_Repartido_Entre_Las_Dos_Bases:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Nacimiento_Individual_Umbral_Repartido_Entre_Las_Dos_Bases:
  # El art. 3 bis.2 compara «la suma de las bases imponibles general y del ahorro»: 18.000,00 +
  # 12.000,00 = 30.000,00 euros, exactamente el umbral, así que la deducción de los dos primeros
  # hijos —1.500,00 euros— se concede.
  definition result.birth_or_adoption_ordinals equals [1; 2]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $12,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Nacimiento_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Nacimiento_Conjunta_Umbral_Menos_Un_Centimo:
  # 54.999,99 + 0,00 = 54.999,99 euros, dentro del límite de la tributación conjunta del
  # art. 3 bis.2: 1.200,00 euros.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Nacimiento_Conjunta_En_El_Umbral:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Nacimiento_Conjunta_En_El_Umbral:
  # 55.000,00 + 0,00 = 55.000,00 euros, que «no podrá ser superior a … 55.000 euros en tributación
  # conjunta»: el umbral exacto concede la deducción de 1.200,00 euros.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Nacimiento_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Nacimiento_Conjunta_Umbral_Mas_Un_Centimo:
  # 55.000,01 + 0,00 = 55.000,01 euros: un céntimo por encima del límite conjunto deja la
  # deducción en 0,00 euros.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Nacimiento_Art_12_Bis_No_Excluye:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Nacimiento_Art_12_Bis_No_Excluye:
  # El art. 12 bis enumera «los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater» y no el
  # art. 3 bis, así que el límite de renta del art. 3 bis.2 sigue mandando aunque el contribuyente
  # resida en un municipio de 2.999 habitantes con título de familia numerosa: 0,00 euros.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

## 8. Art. 3 bis.3. Reparto por partes iguales

```catala
#[test]
declaration scope Test_W2EX03_Coder_Nacimiento_Repartido_Entre_Dos_Contribuyentes:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Nacimiento_Repartido_Entre_Dos_Contribuyentes:
  # ADR 007 §3: dos gemelos como hijos primero y segundo con dos contribuyentes que conviven con
  # ellos: 1.500,00 ÷ 2 = 750,00 euros para este declarante.
  definition result.birth_or_adoption_ordinals equals [1; 2]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Nacimiento_Reparto_Con_Centimo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Nacimiento_Reparto_Con_Centimo:
  # Suelo en $0,01: 500,00 ÷ 50.000 = 0,01 euros exactos.
  definition result.birth_or_adoption_ordinals equals [1]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 50000
  assertion result.birth_or_adoption_deduction = $0.01
```

## 9. Art. 4. Días de convivencia: 183 y 90

```catala
#[test]
declaration scope Test_W2EX03_Coder_Acogimiento_182_Dias:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Acogimiento_182_Dias:
  # Art. 4: 182 días de convivencia —un día menos que los «183 días o más»— caen en el tramo
  # «inferior a 183 días y superior a 90 días»: 125,00 euros.
  definition result.foster_care_cohabitation_days equals [182]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Acogimiento_183_Dias:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Acogimiento_183_Dias:
  # Art. 4: «siempre que convivan con el menor 183 días o más durante el período impositivo»: el
  # día 183 es el primero del tramo de 250,00 euros.
  definition result.foster_care_cohabitation_days equals [183]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Acogimiento_184_Dias:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Acogimiento_184_Dias:
  # Art. 4: 184 días siguen en el tramo de 250,00 euros.
  definition result.foster_care_cohabitation_days equals [184]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Acogimiento_90_Dias:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Acogimiento_90_Dias:
  # Art. 4: el tramo reducido exige una convivencia «superior a 90 días», así que 90 días —el
  # valor exacto del segundo umbral— no dan derecho a nada (suelo en $0, ADR 003 §4.1).
  definition result.foster_care_cohabitation_days equals [90]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Acogimiento_91_Dias:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Acogimiento_91_Dias:
  # Art. 4: 91 días es el primer día que es «superior a 90 días»: 125,00 euros.
  definition result.foster_care_cohabitation_days equals [91]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Acogimiento_92_Dias:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Acogimiento_92_Dias:
  # Art. 4: 92 días siguen en el tramo de 125,00 euros.
  definition result.foster_care_cohabitation_days equals [92]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Acogimiento_Varios_Menores:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Acogimiento_Varios_Menores:
  # Art. 4: 250,00 euros «por cada menor», de modo que un menor con 183 días y otro con 91 suman
  # 250,00 + 125,00 = 375,00 euros.
  definition result.foster_care_cohabitation_days equals [183; 91]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $375.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Acogimiento_Matrimonio_Individual:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Acogimiento_Matrimonio_Individual:
  # Art. 4, párrafo segundo: matrimonio que tributa individualmente, con dos contribuyentes con
  # derecho: 250,00 ÷ 2 = 125,00 euros en la declaración de cada uno.
  definition result.foster_care_cohabitation_days equals [183]
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Acogimiento_Pareja_De_Hecho_Individual:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Acogimiento_Pareja_De_Hecho_Individual:
  # Art. 4, párrafo tercero: pareja de hecho que tributa individualmente, con dos menores acogidos
  # con 183 días cada uno y dos miembros con derecho: (250,00 + 250,00) ÷ 2 = 250,00 euros.
  definition result.foster_care_cohabitation_days equals [183; 183]
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Acogimiento_Reparto_Con_Centimo:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Acogimiento_Reparto_Con_Centimo:
  # Suelo en $0,01: 250,00 ÷ 25.000 = 0,01 euros exactos.
  definition result.foster_care_cohabitation_days equals [183]
  definition result.taxpayers_sharing_deduction equals 25000
  assertion result.foster_care_deduction = $0.01
```

## 10. Clases de entrada obligatorias

```catala
#[test]
declaration scope Test_W2EX03_Coder_Negative_Money_Parto:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Negative_Money_Parto:
  # negative_money: una base imponible general negativa (-1.234,56 euros, arts. 48.a y 50.3 LIRPF)
  # se conserva con su signo y cumple el límite del art. 3.1, que además lleva suelo en $0: la
  # deducción de dos hijos sigue siendo 600,00 euros.
  definition result.children_count equals 2
  definition result.general_tax_base equals -$1,234.56
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Negative_Money_Nacimiento:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Negative_Money_Nacimiento:
  # negative_money: la base imponible del ahorro negativa también entra en la suma del art. 3 bis.2
  # con su signo: -3.000,00 + 30.000,00 = 27.000,00 euros, dentro del límite, y el tercer hijo da
  # 1.200,00 euros.
  definition result.birth_or_adoption_ordinals equals [3]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals -$3,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Negative_Money_Acogimiento:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Negative_Money_Acogimiento:
  # negative_money: unos días de convivencia negativos son un dato fuera de contrato del llamador
  # y no alcanzan ninguno de los dos tramos del art. 4: la deducción queda en su suelo, 0,00 euros.
  definition result.foster_care_cohabitation_days equals [-5]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Empty_List_Nacimiento:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Empty_List_Nacimiento:
  # empty_and_singleton_list: sin ningún hijo cuya deducción corresponda al ejercicio la lista
  # está vacía y la suma del art. 3 bis.1 es cero (suelo en $0, ADR 003 §4.1).
  definition result.birth_or_adoption_ordinals equals []
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Singleton_List_Acogimiento:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Singleton_List_Acogimiento:
  # empty_and_singleton_list: un solo menor acogido con 183 días, el extremo de un solo elemento
  # del recorrido del art. 4: 250,00 euros.
  definition result.foster_care_cohabitation_days equals [183]
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Empty_List_Acogimiento:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Empty_List_Acogimiento:
  # empty_and_singleton_list: ningún menor acogido en el período, la lista está vacía y la
  # deducción queda en su suelo, 0,00 euros.
  definition result.foster_care_cohabitation_days equals []
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Zero_Divisor_Parto:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Zero_Divisor_Parto:
  # zero_divisor: el divisor del art. 3.2 a cero —un dato fuera de contrato del llamador— se
  # blinda con `Integer.max of (n, 1)`, de modo que la fracción vale 1 y la deducción de dos hijos
  # no se toca: 600,00 euros.
  definition result.children_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.multiple_birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Zero_Divisor_Nacimiento:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraBirthOrAdoptionDeduction

scope Test_W2EX03_Coder_Zero_Divisor_Nacimiento:
  # zero_divisor: el divisor del art. 3 bis.3 a cero se blinda igual y la suma de los dos primeros
  # hijos se conserva: 1.500,00 euros.
  definition result.birth_or_adoption_ordinals equals [1; 2]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_or_adoption_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Zero_Divisor_Acogimiento:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraFosterCareDeduction

scope Test_W2EX03_Coder_Zero_Divisor_Acogimiento:
  # zero_divisor: el divisor del art. 4, párrafos segundo y tercero, a cero se blinda igual y el
  # menor con 183 días conserva sus 250,00 euros.
  definition result.foster_care_cohabitation_days equals [183]
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.foster_care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2EX03_Coder_Divisor_Negativo_Parto:
  output result scope Extremadura_birth_and_foster_deductions.ExtremaduraMultipleBirthDeduction

scope Test_W2EX03_Coder_Divisor_Negativo_Parto:
  # Un número de contribuyentes negativo es un dato fuera de contrato del llamador: el blindaje
  # `Integer.max of (n, 1)` lo trata como 1 y la fracción queda dentro de [0, 1] (ADR 003 §3.e.2),
  # de modo que la deducción de dos hijos sigue siendo 600,00 euros y nunca cambia de signo.
  definition result.children_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.multiple_birth_deduction = $600.00
```
