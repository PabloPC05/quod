> Module Murcia_birth_and_disability_deductions
> Using Fiscal_types

# W2-MU-11 — Deducciones por nacimiento o adopción y para contribuyentes con discapacidad

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md`
(`BOE-A-2011-10542`, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/1999, de 9 de diciembre, por el que se aprueba el
texto refundido de las disposiciones legales de la Comunidad Autónoma de la Región de Murcia en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y no se transcribe
ninguna nota `<small>` de consolidación del BOE, que no forma parte del texto articulado y que el
intérprete de Catala 1.3.2 no admite fuera de los bloques de código porque su línea empieza por `>`.

El módulo implementa la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/murcia.json`,
ticket `W2-MU-11`, artículos Murcia 1.Nueve y Murcia 1.Diez, huella
`c1120387b034bfe9b4de120a1b83e7b691288c2757cb8692dea7c6e9bda27f23`), que se reproduce aquí
completa y sin cambios:

```catala-metadata
declaration scope MurciaBirthOrAdoptionDeduction:
  # Art. 1.Nueve.1: «100 euros si se trata del primer hijo», «200 euros si se trata del
  # segundo hijo» y «300 euros si se trata del tercer hijo o sucesivos», por cada hijo
  # nacido o adoptado en el período impositivo. El orden es el del número de hijos
  # preexistentes (art. 1.Nueve.4 y Manual 2025).
  input child_birth_order content integer
  # Art. 1.Nueve.2: «la suma de la base imponible general y de la base imponible del ahorro
  # no supere la cantidad de 30.000 euros, en declaraciones individuales, y 50.000 euros en
  # declaraciones conjuntas».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Nueve.3: el importe «se practicará por mitad en la declaración de cada uno de los
  # progenitores o adoptantes, salvo que estos tributen presentando una única declaración
  # conjunta». El Manual 2025 precisa que si uno de ellos no cumple el límite de base
  # imponible, el importe íntegro lo aplica el otro (duda D-4): el número de declarantes con
  # derecho lo aporta el llamador.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal maximum_deduction content money
  output birth_or_adoption_deduction content money

declaration scope MurciaTaxpayerDisabilityDeduction:
  # Art. 1.Diez.1: «Los contribuyentes que tengan acreditado un grado de discapacidad igual
  # o superior al 33 % tendrán derecho a aplicar [...] una deducción de 150 euros».
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  # Art. 1.Diez.2: «cuando la suma de las bases imponibles general y del ahorro no sea
  # superior a 40.000 euros, ya sea tributación individual o conjunta».
  input general_tax_base content money
  input savings_tax_base content money
  internal income_limit_met content boolean
  internal maximum_deduction content money
  output taxpayer_disability_deduction content money
```

Contrato de las entradas que el llamador resuelve, con su cita:

- `child_birth_order`: número de orden del hijo nacido o adoptado, contando los hijos
  preexistentes del contribuyente (art. 1.Nueve.1 y 1.Nueve.4, «ambos se aplicarán la deducción
  que corresponda en función del número de hijos preexistente»). Precondición entero ≥ 1; un
  valor 0 o negativo es una entrada fuera de dominio y se trata como primer hijo.
- `general_tax_base` y `savings_tax_base`: base imponible general y base imponible del ahorro del
  contribuyente en el período (arts. 48 y 49 LIRPF), que es lo que el art. 1.Nueve.2 y el
  art. 1.Diez.2 suman.
- `filing_mode`: modalidad de tributación del art. 1.Nueve.2, con un umbral por modalidad.
- `taxpayers_sharing_deduction`: número de declarantes con derecho a la deducción por nacimiento
  o adopción del art. 1.Nueve.3 —dos cuando los hijos conviven con ambos progenitores y los dos
  son declarantes con derecho; uno cuando tributan conjuntamente, cuando solo uno de ellos cumple
  el límite de base imponible o cuando no hay concurrencia—. Precondición entero ≥ 1.
- `taxpayer_disability_level`: grado de discapacidad acreditado, de `Fiscal_types.DisabilityLevel`;
  el art. 1.Diez.1 exige «igual o superior al 33 %», esto es, un constructor distinto de `None`.

## Artículo 1.Nueve. Deducción por nacimiento o adopción.

Nueve. Deducción por nacimiento o adopción.

1\. Los contribuyentes podrán deducir, por cada hijo nacido o adoptado en el período impositivo en el que se produzca el nacimiento o la adopción, las siguientes cantidades:

a) 100 euros si se trata del primer hijo.

b) 200 euros si se trata del segundo hijo.

c) 300 euros si se trata del tercer hijo o sucesivos.

2\. Será requisito para la aplicación de la deducción que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere la cantidad de 30.000 euros, en declaraciones individuales, y 50.000 euros en declaraciones conjuntas.

3\. Cuando los hijos nacidos o adoptados en el periodo impositivo convivan con ambos progenitores o adoptantes y estos sean declarantes con derecho a la aplicación de la deducción, el importe de la misma se practicará por mitad en la declaración de cada uno de los progenitores o adoptantes, salvo que estos tributen presentando una única declaración conjunta, en cuyo caso se aplicará en la misma la totalidad del importe que corresponda por esta deducción.

4\. En el caso de que el número de hijos de cada progenitor dé lugar a la aplicación de un importe diferente, ambos se aplicarán la deducción que corresponda en función del número de hijos preexistente. Si dándose esta circunstancia la declaración fuere conjunta, la deducción será la suma de lo que a cada uno correspondería si la declaración fuera individual, según lo dispuesto en el párrafo anterior.

El apartado 1 fija una cuantía única por el hijo nacido o adoptado en el período —100 euros si es
el primero, 200 si es el segundo y 300 si es el tercero o sucesivo—, según el orden del art. 1.Nueve.4;
el apartado 2 impone el límite de base imponible con un umbral por modalidad de declaración; y el
apartado 3 reparte el importe por mitad entre los dos progenitores o adoptantes declarantes con
derecho, salvo que tributen conjuntamente, en cuyo caso se aplica la totalidad en la declaración
única. El apartado 4 confirma que el ordinal se cuenta por los hijos preexistentes de cada progenitor
y que la declaración conjunta suma lo que a cada uno correspondería por separado, que es una regla
de reparto que el llamador entrega resuelta en `taxpayers_sharing_deduction`.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **«No supere» es `<=` (ADR 003 §1.1).** La suma de las bases general y del ahorro se compara en
   `money` con 30.000,00 euros en declaración individual y 50.000,00 en conjunta: el importe exacto
   del umbral da derecho a la deducción y el céntimo siguiente no. Una base imponible negativa se
   conserva con su signo (arts. 48.a y 50.3 LIRPF; ADR 003 §4.1) y el límite se cumple igual.
2. **El reparto del apartado 3 se compone en `decimal` y se convierte a `money` una sola vez
   (ADR 003 §3.d.1).** El módulo no encadena dos operaciones sobre `money`: la cuantía legal
   —redondeada al céntimo por ser un literal de `money`— pasa a `decimal`, se divide por el número
   de declarantes con derecho y el único producto `$1.00 * …` la devuelve a `money`. La fracción de
   reparto vive en `[0, 1]` por construcción, porque el divisor es ≥ 1 (ADR 003 §3.e.2).
3. **Divisor acotado a 1.** `taxpayers_sharing_deduction` es una precondición del llamador
   (entero ≥ 1, según el contrato de las entradas de arriba) y el módulo la blinda con
   `Integer.max of (…, 1)` para que
   un valor fuera de contrato —la clase `zero_divisor` del ticket— no divida por cero y devuelva la
   cuantía íntegra (ADR 003 §4.4).
4. **El suelo `$0` cubre la deducción entera (ADR 003 §4.1).** Es una minoración en cuota y su
   importe nunca es negativo, aunque una entrada fuera de dominio pudiera producirlo.
5. **La regla base del importe cero va con `label` y la regla del derecho con `exception`.** El
   módulo no usa una condición negativa para silenciar el `Conflict` (AGENTS.md §1.2): la condición
   de la excepción es la positiva del art. 1.Nueve.2.
6. **No se modela la suma del apartado 4 para la declaración conjunta.** El apartado 4 describe el
   reparto cuando los dos progenitores tienen ordinales distintos, y en la declaración conjunta la
   deducción «será la suma de lo que a cada uno correspondería si la declaración fuera individual»;
   como esa suma depende del ordinal de cada progenitor y el *scope* recibe el ordinal del hijo de
   esta declaración y el divisor ya resuelto, el llamador entrega el divisor del apartado 3 y el
   ordinal que el art. 1.Nueve.4 determina.

```catala
scope MurciaBirthOrAdoptionDeduction:
  # Art. 1.Nueve.2: «Será requisito para la aplicación de la deducción que la cantidad resultante
  # de la suma de la base imponible general y de la base imponible del ahorro no supere la cantidad
  # de 30.000 euros, en declaraciones individuales, y 50.000 euros en declaraciones conjuntas».
  # «No supere» es `<=` (ADR 003 §1.1): los dos umbrales exactos dan derecho y el céntimo siguiente
  # no. La suma se hace en `money` y no recorta una base negativa (arts. 48.a y 50.3 LIRPF;
  # ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $30,000.00
    else (general_tax_base + savings_tax_base) <= $50,000.00

  # Art. 1.Nueve.1, letras a), b) y c): «100 euros si se trata del primer hijo», «200 euros si se
  # trata del segundo hijo» y «300 euros si se trata del tercer hijo o sucesivos». El ordinal es el
  # del art. 1.Nueve.4 —los hijos preexistentes— y su precondición es entero ≥ 1; un valor 0 o
  # negativo, fuera de dominio, se trata como primer hijo (ADR 003 §4.4).
  definition maximum_deduction equals
    if child_birth_order >= 3 then $300.00
    else if child_birth_order = 2 then $200.00
    else $100.00

  # Art. 1.Nueve.2: fuera del límite de base imponible no hay deducción. Es la regla base, un
  # importe cero, y no una condición negativa de la regla general (AGENTS.md §1.2).
  label no_birth_or_adoption_deduction_art_1_nueve_2
  definition birth_or_adoption_deduction equals $0

  # Art. 1.Nueve.3: «el importe de la misma se practicará por mitad en la declaración de cada uno de
  # los progenitores o adoptantes, salvo que estos tributen presentando una única declaración
  # conjunta, en cuyo caso se aplicará en la misma la totalidad del importe que corresponda por esta
  # deducción». El reparto se compone en `decimal` y se convierte a `money` una sola vez (ADR 003
  # §3.d.1); la fracción vive en `[0, 1]` porque el divisor es ≥ 1 (ADR 003 §3.e.2) y se blinda con
  # `Integer.max` para la clase `zero_divisor` del ticket; el suelo `$0` cubre la deducción entera
  # (ADR 003 §4.1).
  label birth_or_adoption_deduction_art_1_nueve_1
  exception no_birth_or_adoption_deduction_art_1_nueve_2
  definition birth_or_adoption_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      ($1.00 * (decimal of maximum_deduction
                / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))
```

## Artículo 1.Diez. Deducción autonómica para contribuyentes con discapacidad.

Diez. Deducción autonómica para contribuyentes con discapacidad.

1\. Los contribuyentes que tengan acreditado un grado de discapacidad igual o superior al 33 % tendrán derecho a aplicar en la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas una deducción de 150 euros.

2\. Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 40.000 euros, ya sea tributación individual o conjunta.

El apartado 1 fija la cuantía única de 150 euros para quien acredita un grado de discapacidad igual o
superior al 33 %; el apartado 2 añade el único límite de bases imponibles, 40.000 euros, que el texto
declara idéntico en tributación individual y conjunta, así que el *scope* no recibe la modalidad de
declaración y compara con un solo umbral.

Decisiones de modelado:

1. **«Igual o superior al 33 %» es un constructor distinto de `None` en `Fiscal_types.DisabilityLevel`**
   (ADR 003 §1.1 para la desigualdad): el grado se recibe como enumeración, no como porcentaje, y
   `Between33And65` y `AtLeast65` dan derecho a la deducción mientras que `None` no. La frontera del
   33 % es por tanto una frontera de enumeración y se prueba con los tres constructores.
2. **«No sea superior a» es `<=` (ADR 003 §1.1) y el umbral es el mismo en las dos modalidades.** La
   suma de las bases general y del ahorro se compara en `money` con 40.000,00 euros: el importe
   exacto da derecho y el céntimo siguiente no. Una base negativa se conserva con su signo
   (arts. 48.a y 50.3 LIRPF; ADR 003 §4.1).
3. **La cuantía es una cifra fija y no hay producto que redondear** (`docs/wave2_backlog/murcia.json`,
   `rounding_notes`): el módulo solo acota la salida en `$0` como toda deducción en cuota
   (ADR 003 §4.1).
4. **El reparto no existe en este artículo.** El art. 1.Diez no prorratea el importe entre
   contribuyentes ni distingue modalidades, así que el *scope* solo lleva el grado y las dos bases.

```catala
scope MurciaTaxpayerDisabilityDeduction:
  # Art. 1.Diez.2: «Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma
  # de las bases imponibles general y del ahorro no sea superior a 40.000 euros, ya sea tributación
  # individual o conjunta». «No sea superior a» es `<=` (ADR 003 §1.1): 40.000,00 euros exactos dan
  # derecho y 40.000,01 no; el umbral es único porque el texto no distingue modalidades. La suma se
  # hace en `money` y no recorta una base negativa (arts. 48.a y 50.3 LIRPF; ADR 003 §4.1).
  definition income_limit_met equals
    (general_tax_base + savings_tax_base) <= $40,000.00

  # Art. 1.Diez.1: «tendrán derecho a aplicar en la cuota íntegra autonómica del Impuesto sobre la
  # Renta de las Personas Físicas una deducción de 150 euros». Es una cifra fija: no hay producto
  # que redondear (`rounding_notes` del ticket).
  definition maximum_deduction equals $150.00

  # Art. 1.Diez.1 y 1.Diez.2: sin grado acreditado igual o superior al 33 % o con la suma de las
  # bases por encima del umbral no hay deducción. Regla base de importe cero, no una condición
  # negativa de la regla general (AGENTS.md §1.2).
  label no_taxpayer_disability_deduction_art_1_diez_2
  definition taxpayer_disability_deduction equals $0

  # Art. 1.Diez.1: «un grado de discapacidad igual o superior al 33 %» es `DisabilityLevel` distinto
  # de `None`; «igual o superior» incluye el 33 % exacto (ADR 003 §1.1). La deducción es una
  # minoración en cuota y se acota en `$0` (ADR 003 §4.1).
  label taxpayer_disability_deduction_art_1_diez_1
  exception no_taxpayer_disability_deduction_art_1_diez_2
  definition taxpayer_disability_deduction
  under condition taxpayer_disability_level != None and income_limit_met
  consequence equals Money.max of $0, maximum_deduction
```
