> Module CastileAndLeon_large_family_deduction
> Using Fiscal_types
> Using Minimo_personal

# W2-CL-03 — Deducción por familia numerosa, con el incremento por discapacidad y el prorrateo del art. 10

La deducción por familia numerosa de Castilla y León: el importe general del art. 3.1.a), las dos
cuantías por tamaño de la familia de las letras b) y c), el incremento por cada descendiente a
partir del sexto de la letra d), el incremento de 600 euros del art. 3.2 cuando el cónyuge o un
descendiente alcanza el grado de discapacidad del 65 % y el prorrateo entre los contribuyentes con
derecho del art. 10.3.a). El `scope` publica el importe que corresponde a la declaración de cada
contribuyente; la aplicación a la cuota líquida autonómica y la suma con el resto de deducciones de
la comunidad son del ticket de cierre.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(norma `CCAA_CASTILLA_Y_LEON` del `sources/MANIFEST.json`, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), líneas 200 a 216 para el art. 3, 474 para el límite de
renta del art. 10.1, 478 a 480 para el concepto de familia numerosa y el número de orden del art.
10.2 y 500 para el prorrateo del art. 10.3.a). Se omiten las dos notas `<small>` de consolidación
del art. 3 (historial de reformas), que no forman parte del texto articulado (`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El tamaño de la familia se cuenta sobre la lista de descendientes con derecho al mínimo por
   descendiente, no sobre los convivientes.** Las letras b), c) y d) del art. 3.1 hablan de
   «descendientes que den derecho a la aplicación del mínimo por descendiente», y el art. 10.2.b)
   añade, para el número de orden del art. 4, los restantes hijos de cualquiera de los progenitores
   que convivan a la fecha de devengo. Esa regla de cómputo es del art. 4 y no del art. 3: aquí el
   número sale de `Minimo_personal.AllowanceGeneratingDescendants`, que ya trae depurados los
   requisitos del art. 58 LIRPF (ADR 003 §4.2), y el art. 10.2.a) se resuelve en el llamador con el
   booleano de la condición de familia numerosa conforme a la Ley 40/2003.
2. **Las cuatro cuantías del art. 3.1 son escalones excluyentes y se encadenan con
   `label`/`exception`.** «Con carácter general» (letra a) es la regla general; «con cuatro
   descendientes» (letra b) y «con cinco descendientes» (letra c) son supuestos de número exacto, y
   la letra d) modifica expresamente la deducción de la letra anterior («La deducción del apartado
   anterior se incrementará en 1.000 euros adicionales»). Cada escalón es excepción del anterior en
   el orden del texto y ninguno puede cumplirse a la vez que otro, así que no hay `Conflict` que
   silenciar ni condición negativa que escribir (`AGENTS.md` §1.2 y ADR 003 §4.3).
3. **El incremento de la letra d) es por descendiente y se aplica a la cuantía de la letra c).** La
   «deducción del apartado anterior» es la de 2.500 euros de la letra c) y el Manual práctico de
   Renta 2025 precisa que el incremento es «aplicable por cada descendiente a partir del sexto. No
   se trata de un importe único», de modo que con seis descendientes la deducción es 3.500 euros y
   con siete, 4.500. La lectura alternativa —un solo incremento de 1.000 euros para cualquier
   familia de seis o más— daría 3.500 euros también a las de siete y no encaja con el plural «y
   sucesivos» ni con el Manual.
4. **El incremento del art. 3.2 es único, no por persona.** El precepto incrementa «las deducciones
   previstas en las letras a), b) y c)» en 600 euros cuando «alguno de los cónyuges o descendientes
   a los que sea de aplicación el mínimo por descendiente» alcanza el grado del 65 %: la condición
   es la existencia de al menos una persona con ese grado, y el Manual de Renta 2025 lo confirma al
   describirlo como un incremento de la deducción y no como una cuantía por familiar. El grado llega
   como `Fiscal_types.DisabilityLevel` —el del cónyuge por su propia entrada y el de los
   descendientes dentro de cada `Descendant`— y el umbral se resuelve con el constructor
   `AtLeast65`, que es «igual o superior al 65 %» (ADR 003 §1.1); un grado `Between33And65` no lo
   alcanza. El art. 10.2.c) remite el baremo a la Seguridad Social, que no está en `sources/`: el
   grado entra ya determinado por el llamador.
5. **El límite de renta del art. 10.1 no se modela porque su propio texto exceptúa esta deducción.**
   «Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7
   (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los
   contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere…»: el art. 3
   está en la lista de excepciones, así que la deducción por familia numerosa se aplica con
   independencia de la base imponible y el `scope` no recibe ninguna magnitud de renta.
6. **El prorrateo del art. 10.3.a) es por partes iguales.** «Cuando exista más de un contribuyente
   con derecho a practicar las deducciones establecidas en los artículos 3 a 5, ambos incluidos, el
   importe de las mismas se prorrateará en la declaración de cada uno de ellos»: el reparto es
   igualitario, de modo que la cuota de cada declarante es `1 / número de contribuyentes con
   derecho`. El número entra como dato del llamador (art. 10.3.a) y la fracción se acota en `[0, 1]`
   (ADR 003 §3.e.2): por abajo con `Decimal.max of 0.0, …` y por arriba con un `if` explícito, porque
   Catala 1.3.2 solo documenta `Decimal.max` (`docs/CATALA_1X_SPEC.md` §2). Un divisor de cero o
   negativo —dato fuera de dominio, ADR 003 §4.4— no divide: se acota a 1 con
   `Integer.max of (…, 1)` y la declaración se lleva el importe íntegro.
7. **Un solo redondeo (ADR 003 §3.d.1).** El importe base y el incremento por discapacidad son
   importes legales en `money` y su suma es exacta (ADR 003 §3.b); el prorrateo se aplica una sola
   vez sobre esa suma y es el único producto de la cadena, de modo que no hay dos redondeos que
   encadenar. Con tres contribuyentes y una familia de cinco descendientes con discapacidad,
   (2.500,00 + 600,00) / 3 = 1.033,333… se convierte a 1.033,33 una única vez.
8. **El suelo en `$0` es estructural y se declara en la salida (ADR 003 §4.1).** Los dos sumandos
   son por construcción no negativos —el importe base vale 600, 1.500, 2.500 o más, y el incremento
   0 o 600—, y la fracción de reparto está acotada en `[0, 1]`, así que la deducción nunca podría
   resultar negativa; `Money.max of $0, (…)` lo deja escrito como contrato del `scope`. Sin título
   de familia numerosa no hay derecho a la deducción y la salida es 0,00.

## Texto literal

### Artículo 3. Deducciones por familia numerosa.

1\. Los contribuyentes que sean miembros de una familia numerosa y convivan con los restantes miembros de la familia numerosa podrán deducirse:

a) Con carácter general, 600 euros.

b) En el caso de que se trate de una familia numerosa con cuatro descendientes que den derecho a la aplicación del mínimo por descendiente, la deducción por familia numerosa será de 1.500 euros.

c) En el caso de que se trate de una familia numerosa con cinco descendientes que den derecho a la aplicación del mínimo por descendiente, la deducción por familia numerosa será de 2.500 euros.

d) La deducción del apartado anterior se incrementará en 1.000 euros adicionales a partir del sexto y sucesivos descendientes que den derecho a la aplicación del mínimo por descendiente.

2\. Cuando alguno de los cónyuges o descendientes a los que sea de aplicación el mínimo por descendiente tenga un grado de discapacidad igual o superior al 65 %, las deducciones previstas en las letras a), b) y c) del apartado anterior se incrementarán en 600 euros.

### Artículo 10. Normas comunes en la aplicación de las deducciones. Apartado 1.

1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.

### Artículo 10. Apartado 2. Concepto de familia numerosa y número de orden del hijo nacido o adoptado.

a) El concepto de familia numerosa es el establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

b) A los efectos de determinar el número de orden del hijo nacido o adoptado se tendrá en cuenta al hijo nacido o adoptado y a los restantes hijos, de cualquiera de los progenitores, que convivan con el contribuyente en la fecha de devengo del impuesto, computándose a estos efectos tanto los que lo sean por naturaleza como por adopción.

### Artículo 10. Apartado 3. Reglas de aplicación de las deducciones.

a) Cuando exista más de un contribuyente con derecho a practicar las deducciones establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se prorrateará en la declaración de cada uno de ellos.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_y_leon.json`, ticket
`W2-CL-03`, huella `09de8f777f154067fda631db4154d3f57ea0126dcfea18f0045dfbadc84f792d`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileAndLeonLargeFamilyDeduction:
  # Art. 3.1 y art. 10.2.a): la condición de familia numerosa conforme a la Ley 40/2003 y su
  # documento acreditativo (art. 10.4.a) son hechos acreditados del llamador.
  input large_family_title content boolean
  # Art. 3.1.b), c) y d) y art. 10.2.b): descendientes que den derecho a la aplicación del
  # mínimo por descendiente.
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  # Art. 3.2: cónyuge o descendiente con grado de discapacidad igual o superior al 65 %.
  input spouse_disability_level content Fiscal_types.DisabilityLevel
  # Art. 10.3.a): cuando exista más de un contribuyente con derecho, el importe se
  # prorratea por partes iguales en la declaración de cada uno de ellos.
  input taxpayers_sharing_deduction content integer
  internal descendants_count content integer
  internal base_amount content money
  internal disability_increase content money
  internal sharing_share content decimal
  output large_family_deduction content money
```

## Implementación

```catala
scope CastileAndLeonLargeFamilyDeduction:
  # Art. 3.1.b), c) y d): el tamaño de la familia se cuenta sobre los descendientes «que den
  # derecho a la aplicación del mínimo por descendiente» (decisión 1). La lista llega del mínimo
  # por descendientes de la Oleada 1, que ya ha depurado los requisitos del art. 58 LIRPF, y su
  # longitud no puede ser negativa: el importe base nunca es negativo.
  definition descendants_count equals number of allowance_generating_descendants

  # Art. 3.1.a): «Con carácter general, 600 euros». Es la regla general de la cadena y corresponde
  # a la familia numerosa que no llega a cuatro descendientes con derecho al mínimo.
  label general_amount_art_3_1_a
  definition base_amount equals $600.00

  # Art. 3.1.b): «una familia numerosa con cuatro descendientes …, la deducción por familia numerosa
  # será de 1.500 euros». La letra fija un número exacto de descendientes, así que la condición es
  # de igualdad y no solapa con los escalones contiguos (decisión 2).
  label four_descendants_amount_art_3_1_b
  exception general_amount_art_3_1_a
  definition base_amount
  under condition descendants_count = 4
  consequence equals $1,500.00

  # Art. 3.1.c): «una familia numerosa con cinco descendientes …, la deducción … será de 2.500
  # euros».
  label five_descendants_amount_art_3_1_c
  exception four_descendants_amount_art_3_1_b
  definition base_amount
  under condition descendants_count = 5
  consequence equals $2,500.00

  # Art. 3.1.d): «La deducción del apartado anterior se incrementará en 1.000 euros adicionales a
  # partir del sexto y sucesivos descendientes». El incremento es por descendiente y se suma a los
  # 2.500 euros de la letra c), que es «el apartado anterior» (decisión 3): con seis descendientes
  # 3.500 euros y con siete 4.500. La multiplicación de la cuantía legal por un número entero de
  # descendientes es exacta en `money` y no introduce ningún redondeo (ADR 003 §3.b).
  label sixth_and_following_descendants_amount_art_3_1_d
  exception five_descendants_amount_art_3_1_c
  definition base_amount
  under condition descendants_count >= 6
  consequence equals
    $2,500.00 + ($1,000.00 * (decimal of (descendants_count - 5)))

  # Art. 3.2: «Cuando alguno de los cónyuges o descendientes a los que sea de aplicación el mínimo
  # por descendiente tenga un grado de discapacidad igual o superior al 65 %, las deducciones
  # previstas en las letras a), b) y c) del apartado anterior se incrementarán en 600 euros». El
  # incremento es único —una sola vez por declaración, no por persona (decisión 4)—, la condición
  # es positiva y el umbral se resuelve con el constructor `AtLeast65`, que es «igual o superior al
  # 65 %» (ADR 003 §1.1); `Between33And65` no lo alcanza. El grado viene ya determinado por el
  # llamador contra el baremo del art. 10.2.c), que no está en `sources/`.
  definition disability_increase equals
    if spouse_disability_level = AtLeast65
       or (exists d among allowance_generating_descendants such that d.disability_level = AtLeast65)
    then $600.00
    else $0.00

  # Art. 10.3.a): «el importe de las mismas se prorrateará en la declaración de cada uno de ellos».
  # El reparto es por partes iguales (decisión 6) y el divisor se acota a 1 con `Integer.max` para
  # que un número de contribuyentes fuera de dominio no divida por cero (ADR 003 §4.4). La fracción
  # se acota en `[0, 1]` por los dos extremos (ADR 003 §3.e.2): por abajo con `Decimal.max of 0.0,
  # …` y por arriba con un `if` explícito, porque Catala 1.3.2 solo documenta `Decimal.max`
  # (`docs/CATALA_1X_SPEC.md` §2); el `Decimal.max` es además el suelo del reparto.
  definition sharing_share equals
    let sharing_taxpayers equals Integer.max of (taxpayers_sharing_deduction, 1) in
    let equal_share equals 1.0 / (decimal of sharing_taxpayers) in
    if equal_share > 1.0 then 1.0 else Decimal.max of 0.0, equal_share

  # Arts. 3.1, 3.2 y 10.3.a): la deducción es el importe base más el incremento por discapacidad,
  # prorrateado entre los contribuyentes con derecho. La suma de los dos importes legales es exacta
  # en `money` y el prorrateo se aplica después, una sola vez, de modo que la cadena tiene un único
  # redondeo (ADR 003 §3.d.1; decisión 7). El suelo en `$0` deja escrito que una deducción en cuota
  # nunca es negativa (ADR 003 §4.1) y el art. 3.1 condiciona todo el derecho a ser miembro de una
  # familia numerosa que conviva con el resto de sus miembros: sin título acreditado, 0,00.
  definition large_family_deduction equals
    if large_family_title then
      Money.max of $0, ((base_amount + disability_increase) * sharing_share)
    else $0.00
```
