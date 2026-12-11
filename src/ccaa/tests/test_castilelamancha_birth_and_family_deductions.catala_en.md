> Using CastileLaMancha_birth_and_family_deductions
> Using Fiscal_types

# Tests de frontera — W2-CM-02. Deducciones por nacimiento o adopción (art. 1), familia numerosa (art. 2) y familia monoparental (art. 2 bis)

Los dos umbrales en dinero del ticket —27.000,00 euros en tributación individual y 36.000,00 en
conjunta— se prueban en `u - 0,01`, `u` y `u + 0,01` sobre la magnitud que compara el art. 13.2: la
suma de la base imponible general y la del ahorro. Como «no sea superior a» es `<=` (ADR 003 §1.1), el
importe exacto del umbral da derecho a la deducción y es el céntimo siguiente —`u + 0,01`— el que la
deja en cero; el punto `u - 0,01` se incluye para fijar que el lado de dentro también concede la
deducción. Los tres *scope* del módulo llevan el mismo límite, así que las tres fronteras se prueban
en los tres.

| Umbral del art. 13.2 | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| Tributación individual | $26,999.99 | $27,000.00 | $27,000.01 |
| Tributación conjunta | $35,999.99 | $36,000.00 | $36,000.01 |

El tercer umbral del ticket, «65 %», es un hecho acreditado del llamador y no un importe
(`family_member_with_disability_at_least_65`), así que se prueba con sus dos valores booleanos y con
las cuatro combinaciones de categoría general y especial del art. 2.

Las cuantías fijas se contrastan al céntimo: 100, 500 y 900 euros por parto o adopción según el
número de hijos (art. 1), 200 y 400 euros de familia numerosa y 300 y 900 con el grado del 65 %
(art. 2), y 200 euros de familia monoparental (art. 2 bis). El escalón del art. 1 se prueba además
con dos partos de un hijo —200,00 euros y no los 500 de un solo parto de dos—, que es la lectura que
el propio precepto impone al escalonar por parto.

El suelo en `$0` se fija en los dos extremos que pide el protocolo: la deducción en `$0` (lista
vacía del art. 1 y prorrateo cero) y en `$0,01` (un parto de un hijo prorrateado a una diezmilésima,
que es 100,00 × 0,0001 = 0,01 euros exactos).

Las tres clases de entrada del ticket se cubren al final: `negative_money` con bases imponibles
negativas en los tres *scope*, `zero_divisor` con las fracciones de prorrateo a cero, y
`empty_and_singleton_list` con la lista vacía y con listas de un solo elemento.

Los importes esperados están calculados a mano desde el texto de los artículos, sin ejecutar el
módulo.

## 1. Art. 13.2. Límite en tributación individual: 27.000,00 euros (art. 1)

```catala
#[test]
declaration scope Test_W2CM02_Coder_Individual_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Individual_Umbral_Menos_Un_Centimo:
  # 26.999,99 + 0,00 = 26.999,99 euros, dentro del límite individual del art. 13.2: un parto de un
  # hijo da los 100,00 euros de la letra a) del art. 1.
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Individual_En_El_Umbral:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Individual_En_El_Umbral:
  # 27.000,00 + 0,00 = 27.000,00 euros, que «no es superior a 27.000 euros»: el umbral exacto da
  # derecho a la deducción (ADR 003 §1.1) y un parto de dos hijos vale 500,00 euros (letra b).
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Individual_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Individual_Umbral_Mas_Un_Centimo:
  # 27.000,01 + 0,00 = 27.000,01 euros: un céntimo por encima del límite individual, de modo que el
  # art. 13.2 deja la deducción en 0,00 euros aunque el parto de dos hijos valga 500.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Individual_Umbral_Repartido_Entre_Las_Dos_Bases:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Individual_Umbral_Repartido_Entre_Las_Dos_Bases:
  # El art. 13.2 compara «la suma de la base imponible general y la del ahorro»: 20.000,00 + 7.000,00
  # = 27.000,00 euros, exactamente el umbral, así que la deducción de un parto de un hijo se concede.
  # Es el caso que distingue comparar la suma de las dos bases de comparar solo una.
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $100.00
```

## 2. Art. 13.2. Límite en tributación conjunta: 36.000,00 euros (art. 1)

```catala
#[test]
declaration scope Test_W2CM02_Coder_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Conjunta_Umbral_Menos_Un_Centimo:
  # 35.999,99 + 0,00 = 35.999,99 euros, dentro del límite de la tributación conjunta: un parto de dos
  # hijos da 500,00 euros.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $35,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Conjunta_En_El_Umbral:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Conjunta_En_El_Umbral:
  # 36.000,00 + 0,00 = 36.000,00 euros: el umbral exacto de la tributación conjunta concede la
  # deducción de un parto de tres hijos, 900,00 euros (letra c).
  definition result.children_per_birth equals [3]
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Conjunta_Umbral_Mas_Un_Centimo:
  # 36.000,01 + 0,00 = 36.000,01 euros: fuera del límite de la tributación conjunta, deducción cero.
  definition result.children_per_birth equals [3]
  definition result.general_tax_base equals $36,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Individual_Entre_Los_Dos_Umbrales:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Individual_Entre_Los_Dos_Umbrales:
  # 30.000,00 euros: por debajo de los 36.000 de la declaración conjunta y por encima de los 27.000 de
  # la individual, así que en tributación individual no hay deducción. Es el caso que distingue los
  # dos umbrales del art. 13.2.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Conjunta_Bajo_El_Umbral_Individual:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Conjunta_Bajo_El_Umbral_Individual:
  # 15.000,00 euros en tributación conjunta: muy por debajo de los dos umbrales, un parto de un hijo
  # da 100,00 euros. La modalidad no cambia la cuantía, solo el límite.
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $100.00
```

## 3. Art. 1. Cuantía por parto o adopción según el número de hijos

```catala
#[test]
declaration scope Test_W2CM02_Coder_Parto_De_Un_Hijo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Parto_De_Un_Hijo:
  # Art. 1.a): «100 euros en el caso de partos o adopciones de un hijo».
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Parto_De_Dos_Hijos:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Parto_De_Dos_Hijos:
  # Art. 1.b): «500 euros en el caso de partos o adopciones de dos hijos».
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Parto_De_Tres_Hijos:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Parto_De_Tres_Hijos:
  # Art. 1.c): «900 euros en el caso de partos o adopciones de tres o más hijos». Tres es el escalón
  # inferior del tramo, que es donde el texto pone el límite.
  definition result.children_per_birth equals [3]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Parto_De_Cuatro_Hijos:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Parto_De_Cuatro_Hijos:
  # Art. 1.c): «tres o más hijos» es un tramo abierto, así que un parto de cuatro hijos sigue valiendo
  # 900,00 euros y no 900 por cada hijo.
  definition result.children_per_birth equals [4]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Dos_Partos_De_Un_Hijo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Dos_Partos_De_Un_Hijo:
  # Art. 1: el escalón es el número de hijos de cada parto y no el total de nacimientos del ejercicio,
  # así que dos partos de un hijo dan 100,00 + 100,00 = 200,00 euros y no los 500 de un parto de dos.
  # Es el caso que fija la decisión de modelado de la entrada.
  definition result.children_per_birth equals [1; 1]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Partos_De_Uno_Dos_Y_Tres_Hijos:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Partos_De_Uno_Dos_Y_Tres_Hijos:
  # Art. 1.a), b) y c) acumulados en el mismo período impositivo: 100,00 + 500,00 + 900,00 = 1.500,00
  # euros. Cada elemento de la lista aporta el escalón de su propio parto.
  definition result.children_per_birth equals [1; 2; 3]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Sin_Partos_En_El_Periodo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Sin_Partos_En_El_Periodo:
  # Lista vacía: no hay hijos nacidos o adoptados en el período, así que no hay deducción del art. 1 y
  # la salida es 0,00 euros (suelo del ADR 003 §4.1 y `Money.sum` de una lista vacía).
  definition result.children_per_birth equals []
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $0.00
```

## 4. Art. 13.4, párrafo segundo. Prorrateo del importe entre los contribuyentes con derecho

```catala
#[test]
declaration scope Test_W2CM02_Coder_Prorrateo_Por_Mitad:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Prorrateo_Por_Mitad:
  # Art. 13.4, párrafo segundo: con dos contribuyentes con derecho sobre los mismos descendientes la
  # fracción es 1/2 (art. 61.1.ª LIRPF, partes iguales) y un parto de dos hijos deja 500,00 × 0,5 =
  # 250,00 euros en esta declaración.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.5
  assertion result.birth_or_adoption_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Prorrateo_De_Un_Tercio:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Prorrateo_De_Un_Tercio:
  # Tres contribuyentes con derecho: la fracción de reparto es 1/3 y un parto de un hijo deja
  # 100,00 × 0,33 = 33,00 euros. La fracción se arrastra en `decimal` y el único redondeo es el del
  # producto final (ADR 003 §3.d.1).
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 33%
  assertion result.birth_or_adoption_deduction = $33.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Prorrateo_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Prorrateo_Un_Centimo:
  # Suelo en `$0,01`: una fracción de reparto muy pequeña deja la deducción en un céntimo, que es el
  # extremo inferior no nulo del importe (100,00 × 0,0001 = 0,01 euros).
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.0001
  assertion result.birth_or_adoption_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Prorrateo_Por_Encima_De_Uno_Se_Acota:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Prorrateo_Por_Encima_De_Uno_Se_Acota:
  # La fracción de prorrateo es una proporción y su dominio es `[0, 1]` (ADR 003 §3.e.2): un 1,5 del
  # llamador es un dato fuera de contrato y se acota en 1, de modo que la deducción no se incrementa
  # por encima de su importe legal (100,00 euros y no 150,00).
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.5
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Prorrateo_Negativo_Se_Acota:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Prorrateo_Negativo_Se_Acota:
  # El extremo inferior de la acotación: una fracción negativa es un dato fuera de contrato (ADR 003
  # §4.4) y la deducción no puede resultar negativa, así que se queda en 0,00 euros (ADR 003 §4.1).
  definition result.children_per_birth equals [3]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals -0.5
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Prorrateo_Cero:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Prorrateo_Cero:
  # Fracción cero: la proporción del art. 13.4 no deja importe en esta declaración y la deducción es
  # 0,00 euros, sin ninguna división que pueda romperse con un denominador nulo.
  definition result.children_per_birth equals [9]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.0
  assertion result.birth_or_adoption_deduction = $0.00
```

## 5. Art. 2. Familia numerosa: categorías y grado de discapacidad del 65 %

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Categoria_General:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Categoria_General:
  # Art. 2.1.a): «Familias numerosas de categoría general: 200 euros», sin miembro con el grado de
  # discapacidad del apartado 2 y con la base imponible dentro del límite del art. 13.2.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Categoria_Especial:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Categoria_Especial:
  # Art. 2.1.b): «Familias numerosas de categoría especial: 400 euros».
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_General_Con_Discapacidad:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_General_Con_Discapacidad:
  # Art. 2.2: categoría general con un cónyuge o descendiente con grado igual o superior al 65 por
  # 100: 300 euros.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Especial_Con_Discapacidad:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Especial_Con_Discapacidad:
  # Art. 2.2: categoría especial con el grado del 65 por 100: 900 euros. Es la cuarta cuantía de la
  # cadena y la que solapa con las dos anteriores, que la ley resuelve a su favor.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Sin_Titulo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Sin_Titulo:
  # Art. 2.1 exige tener «reconocida la condición de familia numerosa» a la fecha de devengo: sin
  # título acreditado no hay deducción aunque la base imponible esté dentro del límite.
  definition result.large_family_title equals false
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $0.00
```

## 6. Art. 13.2. Límite en la familia numerosa: 27.000,00 y 36.000,00 euros

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Individual_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Individual_Umbral_Menos_Un_Centimo:
  # 26.999,99 euros, dentro del límite individual: 200,00 euros de categoría general.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Individual_En_El_Umbral:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Individual_En_El_Umbral:
  # 27.000,00 euros exactos: el umbral «no sea superior a» incluye el importe exacto (ADR 003 §1.1).
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Individual_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Individual_Umbral_Mas_Un_Centimo:
  # 27.000,01 euros: fuera del límite individual del art. 13.2, deducción cero.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Conjunta_Umbral_Menos_Un_Centimo:
  # 35.999,99 euros en tributación conjunta, dentro del límite del art. 13.2.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $35,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Conjunta_En_El_Umbral:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Conjunta_En_El_Umbral:
  # 36.000,00 euros exactos en tributación conjunta: el umbral está incluido y la familia numerosa de
  # categoría especial con el grado del 65 % cobra los 900,00 euros del art. 2.2.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Conjunta_Umbral_Mas_Un_Centimo:
  # 36.000,01 euros: fuera del límite de la tributación conjunta, deducción cero.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $36,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Individual_Entre_Los_Dos_Umbrales:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Individual_Entre_Los_Dos_Umbrales:
  # 30.000,00 euros en tributación individual: por encima de 27.000 y por debajo de 36.000, así que la
  # modalidad individual no da derecho a la deducción de familia numerosa.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $0.00
```

## 7. Arts. 2 y 13.4. Prorrateo de la deducción de familia numerosa

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Prorrateo_Por_Mitad:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Prorrateo_Por_Mitad:
  # Art. 13.4, párrafo segundo: dos contribuyentes con derecho sobre los mismos descendientes, de modo
  # que los 400,00 euros de la categoría especial quedan en 400,00 × 0,5 = 200,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.5
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Prorrateo_Cero:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Prorrateo_Cero:
  # Fracción de reparto cero: no queda importe en esta declaración y la deducción es 0,00 euros.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.0
  assertion result.large_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Numerosa_Prorrateo_Por_Encima_De_Uno_Se_Acota:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Numerosa_Prorrateo_Por_Encima_De_Uno_Se_Acota:
  # Una fracción de 1,5 se acota en 1 (ADR 003 §3.e.2): la deducción se queda en los 900,00 euros del
  # art. 2.2 y no crece por encima de su importe legal.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.family_member_with_disability_at_least_65 equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.5
  assertion result.large_family_deduction = $900.00
```

## 8. Art. 2 bis. Familia monoparental

```catala
#[test]
declaration scope Test_W2CM02_Coder_Monoparental_Concedida:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction

scope Test_W2CM02_Coder_Monoparental_Concedida:
  # Art. 2 bis.1: la familia monoparental acreditada a la fecha de devengo da 200 euros con la base
  # imponible dentro del límite del art. 13.2.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Monoparental_No_Reconocida:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction

scope Test_W2CM02_Coder_Monoparental_No_Reconocida:
  # Art. 2 bis.2 y 3: el llamador entrega `false` cuando los hijos no dependen económicamente de forma
  # exclusiva —porque hay anualidades por alimentos o no se tiene la totalidad del mínimo por
  # descendientes— o cuando concurre la exclusión de la persona viuda condenada por sentencia firme.
  # El módulo no juzga la sentencia y no concede nada.
  definition result.single_parent_family equals false
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Monoparental_Individual_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction

scope Test_W2CM02_Coder_Monoparental_Individual_Umbral_Menos_Un_Centimo:
  # 26.999,99 euros, dentro del límite individual: 200,00 euros.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Monoparental_Individual_En_El_Umbral:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction

scope Test_W2CM02_Coder_Monoparental_Individual_En_El_Umbral:
  # 27.000,00 euros exactos: el umbral está incluido en el límite del art. 13.2.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Monoparental_Individual_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction

scope Test_W2CM02_Coder_Monoparental_Individual_Umbral_Mas_Un_Centimo:
  # 27.000,01 euros: fuera del límite individual, deducción cero.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Monoparental_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction

scope Test_W2CM02_Coder_Monoparental_Conjunta_Umbral_Menos_Un_Centimo:
  # 35.999,99 euros en tributación conjunta, dentro del límite del art. 13.2.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $35,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Monoparental_Conjunta_En_El_Umbral:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction

scope Test_W2CM02_Coder_Monoparental_Conjunta_En_El_Umbral:
  # 36.000,00 euros exactos en tributación conjunta: el umbral está incluido y la deducción es 200,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Monoparental_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction

scope Test_W2CM02_Coder_Monoparental_Conjunta_Umbral_Mas_Un_Centimo:
  # 36.000,01 euros: fuera del límite de la tributación conjunta, deducción cero.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $36,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Monoparental_Prorrateo_Por_Mitad:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction

scope Test_W2CM02_Coder_Monoparental_Prorrateo_Por_Mitad:
  # Art. 13.4, párrafo segundo: con la fracción de reparto a la mitad, los 200,00 euros de la deducción
  # quedan en 100,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.5
  assertion result.single_parent_family_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Monoparental_Prorrateo_Cero:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction

scope Test_W2CM02_Coder_Monoparental_Prorrateo_Cero:
  # Fracción de reparto cero: la deducción es 0,00 euros.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 0.0
  assertion result.single_parent_family_deduction = $0.00
```

## 9. Clases de entrada del ticket: bases imponibles negativas

El art. 13.2 compara la suma de las dos bases imponibles con un tope y ninguna de las dos tiene un
suelo en cero: los arts. 48.a y 50.3 LIRPF admiten base imponible negativa, y el ADR 003 §4.1 manda
conservar el signo. Una base negativa cumple el límite con más holgura, así que la deducción se
concede con su importe íntegro.

```catala
#[test]
declaration scope Test_W2CM02_Coder_Bases_Negativas_Nacimiento:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Bases_Negativas_Nacimiento:
  # Las dos bases imponibles negativas: −5.000,00 + −3.000,00 = −8.000,00 euros, muy por debajo del
  # límite de 27.000, de modo que un parto de un hijo da 100,00 euros. El módulo no recorta las bases
  # a cero antes de comparar.
  definition result.children_per_birth equals [1]
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals -$3,000.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Base_Del_Ahorro_Negativa_Nacimiento:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaBirthOrAdoptionDeduction

scope Test_W2CM02_Coder_Base_Del_Ahorro_Negativa_Nacimiento:
  # 25.000,00 − 1.000,00 = 24.000,00 euros: una base del ahorro negativa reduce la suma del art. 13.2
  # y la deja dentro del límite individual, así que el parto de dos hijos da 500,00 euros.
  definition result.children_per_birth equals [2]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.birth_or_adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Bases_Negativas_Numerosa:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaLargeFamilyDeduction

scope Test_W2CM02_Coder_Bases_Negativas_Numerosa:
  # Las dos bases negativas con el título de familia numerosa acreditado: el límite del art. 13.2 se
  # cumple y la deducción es la de la categoría general, 200,00 euros.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.family_member_with_disability_at_least_65 equals false
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$2,500.00
  definition result.filing_mode equals Individual
  definition result.proration_share equals 1.0
  assertion result.large_family_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CM02_Coder_Bases_Negativas_Monoparental:
  output result scope CastileLaMancha_birth_and_family_deductions.CastileLaManchaSingleParentFamilyDeduction

scope Test_W2CM02_Coder_Bases_Negativas_Monoparental:
  # Bases negativas con la familia monoparental acreditada: el límite del art. 13.2 se cumple y la
  # deducción son los 200,00 euros del art. 2 bis.1.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Joint
  definition result.proration_share equals 1.0
  assertion result.single_parent_family_deduction = $200.00
```
