> Module Canarias_birth_and_large_family_deductions
> Using Fiscal_types

# W2-CA-11 — Deducciones por nacimiento o adopción de hijos y por familia numerosa

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md`
(`BOC-j-2009-90008`, commit `7951aeec6dd13c96af46133e271ba20e790e01e2`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2009, de 8 de septiembre, por el que se aprueba el
Texto Refundido de las disposiciones legales vigentes dictadas por la Comunidad Autónoma de Canarias
en materia de tributos cedidos. Se copia la redacción vigente en 2026 (art. 10 en las líneas 345-379
y art. 13 en las 465-485 del fichero de `sources/`). Se omiten las notas de consolidación del BOE
(`<small>`), que no forman parte del texto articulado.

La `catala-metadata` es la congelada por el Planner (`docs/wave2_backlog/canarias.json`, ticket
`W2-CA-11`, huella `086a0ae1a3fa26cd920e29f470fdc5b6d5501c7e095a7bf29e057a63c5f729a3`) y se
reproduce completa y sin cambios:

```catala-metadata
declaration structure CanariasNewbornChild:
  # Art. 10.1.d): el número de orden se determina por los hijos que convivan con el
  # contribuyente a la fecha de devengo.
  data birth_order content integer
  # Art. 10.1.b): minusvalía física, psíquica o sensorial igual o superior al 65 %.
  data disability_level content Fiscal_types.DisabilityLevel
  # Art. 10.1.b): convivencia ininterrumpida desde el nacimiento o adopción hasta el final
  # del período impositivo.
  data continuous_coexistence_since_birth content boolean

declaration enumeration CanariasLargeFamilyCategory:
  -- General
  -- Special

declaration scope CanariasBirthOrAdoptionDeduction:
  # Art. 10.1.a): 265 euros por el primero o segundo hijo, 530 por el tercero, 796 por el
  # cuarto y 928 por el quinto o sucesivos; art. 10.1.b): 600 euros más por el primero o
  # segundo hijo con discapacidad igual o superior al 65 % y 1.100 por el tercero o
  # posterior.
  input newborn_children content list of CanariasNewbornChild
  # Art. 10.1.c): prorrateo por partes iguales entre los progenitores o adoptantes.
  input taxpayers_sharing_deduction content integer
  # Art. 10.2: renta no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal child_deductions content list of decimal
  output birth_or_adoption_deduction content money

declaration scope CanariasLargeFamilyDeduction:
  # Art. 13.1: 597 euros en la categoría general y 796 en la especial; 1.326 y 1.459 euros
  # cuando un cónyuge o descendiente con derecho al mínimo personal y familiar tiene un
  # grado de minusvalía igual o superior al 65 %.
  input large_family_category content CanariasLargeFamilyCategory
  input member_with_disability_at_least_65_percent content boolean
  # Art. 13.2: «Cuando estos convivan con más de un contribuyente, el importe de la
  # deducción se prorrateará por partes iguales en la declaración de cada uno».
  input taxpayers_sharing_deduction content integer
  output large_family_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El complemento del art. 10.1.b) se cuenta entre los hijos con discapacidad, no entre todos los
   hijos.** La letra b) dice «600 euros, cuando se trate del primer o segundo hijo que padezca dicha
   discapacidad» y «1.100 euros, cuando se trate del tercer o posterior hijo que padezca dicha
   discapacidad, siempre que sobrevivan los anteriores discapacitados»: el ordinal es el de los hijos
   con minusvalía igual o superior al 65 %, así que el número de orden de la letra d)
   (`birth_order`, que cuenta a todos los hijos convivientes) no sirve y el módulo calcula el ordinal
   dentro de la lista. La nota del backlog lo fija: «por eso el módulo no reutiliza el número de
   orden de la letra a)». El ordinal de un hijo es el número de hijos de la lista con minusvalía
   igual o superior al 65 % cuyo `birth_order` no supera el suyo, de modo que la lista de hijos es la
   única fuente y el llamador no aporta un segundo ordinal.

2. **El número de orden se acota a 1.** `birth_order` es un entero con la precondición «>= 1» del
   art. 10.1.d) (el ordinal se cuenta desde el primer hijo); un valor 0 o negativo es una entrada
   fuera de contrato y se trata como primer hijo con `Integer.max of (…, 1)`, que además cubre las
   comparaciones del apartado 1.b) sin resultados negativos.

3. **El prorrateo del art. 10.1.c) solo procede en tributación individual.** «Cuando ambos
   progenitores o adoptantes tengan derecho a la deducción y **no opten por la tributación
   conjunta**, su importe se prorrateará entre ellos por partes iguales»: en conjunta hay una sola
   declaración y la ley no reparte nada, así que el divisor es 1 y `taxpayers_sharing_deduction` no
   se usa. Con la entrada coherente del llamador —1 en conjunta— el resultado es el mismo; el módulo
   no inventa un reparto que el precepto excluye. El divisor se acota a 1 con `Integer.max` para que
   ningún reparto divida por cero (precondición entero >= 1 del llamador).

4. **Redondeo único (ADR 003 §3.d).** La cuantía del art. 10.1.a), el complemento del 10.1.b) y el
   divisor se componen en `decimal`, y `child_deductions` arrastra una lista de `decimal` que se suma
   con `Decimal.sum`; la conversión a `money` se hace **una sola vez** al final con `$1.00 * (…)`.
   El prorrateo del art. 13.2 se compone igual: el importe legal en `money` se pasa a `decimal`, se
   divide y se multiplica por `$1.00` una única vez.

5. **Suelo `$0` en la deducción y sin derecho a cero (ADR 003 §4.1).** Las dos deducciones son
   minoraciones de la cuota íntegra autonómica: la salida se acota con `Money.max of $0, (…)` y, en el
   art. 10, el supuesto en que no se cumple el límite de renta es una regla base de importe cero con
   la concesión como excepción positiva de la anterior, sin ningún `not` (`AGENTS.md` §1.2).

6. **El límite de renta del art. 10.2 es `<=` y se mide sobre la suma de las dos bases imponibles.**
   «No hayan obtenido rentas […] por importe superior a 46.455 euros» es «no superior a», es decir
   `<=` (ADR 003 §1.1): 46.455,00 euros exactos dan derecho y 46.455,01 no. «Rentas» comprende la
   base imponible general y la del ahorro, que es lo que el art. 17 del mismo texto refundido ordena
   entender por «renta» en las normas reguladoras de estas deducciones (ADR 006 §5). La suma se hace
   en `money` y no se recorta una base negativa.

7. **El art. 13 no tiene límite de renta.** La única condición económica del módulo es la del art. 10;
   el art. 13 solo exige poseer el título de familia numerosa a la fecha de devengo y, para la
   cuantía reforzada, que algún cónyuge o descendiente con derecho al mínimo personal y familiar
   tenga un grado de minusvalía igual o superior al 65 % —hecho que el llamador aporta resuelto en
   `member_with_disability_at_least_65_percent`, con la precisión del art. 41 y del Manual de Renta
   2025 sobre la pareja de hecho incluida en el título—.

8. **Las dos deducciones son compatibles.** El art. 13.2 lo declara expresamente («Esta deducción es
   compatible con las relativas al nacimiento o adopción de un hijo»), de modo que no hay
   incompatibilidad que modelar entre los dos *scope* ni elección del contribuyente que representar.

## Artículo 10. Deducciones por nacimiento o adopción de hijos.

1\. Los contribuyentes podrán deducirse la cantidad que en cada caso corresponda de las siguientes:

a) Por cada hijo nacido o adoptado en el periodo impositivo que conviva con el contribuyente:

– 265 euros, cuando se trate del primer o segundo hijo.

– 530 euros, cuando se trate del tercero.

– 796 euros, cuando se trate del cuarto.

– 928 euros, cuando se trate del quinto o sucesivos.

b) En caso de que el hijo o hija nacido o adoptado tenga una minusvalía física, psíquica o sensorial igual o superior al 65 %, siempre que dicho hijo o hija haya convivido con el contribuyente ininterrumpidamente desde su nacimiento o adopción hasta el final del periodo impositivo, la cantidad a deducir será la que proceda de entre las siguientes, además de la que proceda por la aplicación del apartado a) anterior:

– 600 euros, cuando se trate del primer o segundo hijo que padezca dicha discapacidad.

– 1.100 euros, cuando se trate del tercer o posterior hijo que padezca dicha discapacidad, siempre que sobrevivan los anteriores discapacitados.

c) Cuando ambos progenitores o adoptantes tengan derecho a la deducción y no opten por la tributación conjunta, su importe se prorrateará entre ellos por partes iguales.

d) Para determinar el número de orden del hijo nacido o adoptado se atenderá a los hijos que convivan con el contribuyente a la fecha de devengo del impuesto, computándose a dichos efectos tanto los hijos naturales como los adoptivos.

e) A los efectos previstos en el presente artículo, se considerará que conviven con el contribuyente, entre otros, los hijos nacidos o adoptados que, dependiendo de este, estén internados en centros especializados.

2\. Solo tendrán derecho a la aplicación de esta deducción los contribuyentes que no hayan obtenido rentas en el periodo impositivo en que se origina el derecho a la deducción por importe superior a 46.455 euros; y, en el supuesto de tributación conjunta, cuando la unidad familiar no haya obtenido rentas por importe superior a 61.770 euros.

El apartado 1 fija las cuantías por hijo —265 euros por el primero o segundo, 530 por el tercero, 796
por el cuarto y 928 por el quinto o sucesivos— y el complemento por minusvalía del hijo con
convivencia ininterrumpida desde el nacimiento o adopción —600 euros si es el primero o segundo hijo
con esa discapacidad, 1.100 si es el tercero o posterior con supervivencia de los anteriores
discapacitados—; el apartado 1.c) reparte el importe por partes iguales entre los progenitores que no
tributen conjuntamente; el 1.d) fija el ordinal por los hijos que convivan a la fecha de devengo; el
1.e) aclara que la convivencia alcanza a los hijos internados en centros especializados; y el
apartado 2 fija el límite de rentas, con un umbral por modalidad de declaración.

```catala
scope CanariasBirthOrAdoptionDeduction:
  # Art. 10.2: «Solo tendrán derecho a la aplicación de esta deducción los contribuyentes que no
  # hayan obtenido rentas en el periodo impositivo en que se origina el derecho a la deducción por
  # importe superior a 46.455 euros; y, en el supuesto de tributación conjunta, cuando la unidad
  # familiar no haya obtenido rentas por importe superior a 61.770 euros». «No […] superior a» es
  # `<=` (ADR 003 §1.1): los dos umbrales exactos dan derecho y el céntimo siguiente no. Las rentas
  # son la base imponible general y la del ahorro (art. 17 del texto refundido y ADR 006 §5) y la
  # suma se hace en `money`, sin recortar una base negativa (arts. 48.a y 50.3 LIRPF).
  definition income_limit_met equals
    if filing_mode = Joint
    then (general_tax_base + savings_tax_base) <= $61,770.00
    else (general_tax_base + savings_tax_base) <= $46,455.00

  # Art. 10.1.a), 10.1.b) y 10.1.c): una entrada por hijo con la cuantía del tramo de la letra a),
  # más el complemento del tramo de la letra b) si el hijo tiene minusvalía igual o superior al 65 %
  # y ha convivido ininterrumpidamente desde el nacimiento o adopción, todo repartido por partes
  # iguales. La cuantía por hijo y su parte se componen en `decimal` y la lista se suma con
  # `Decimal.sum`, de modo que la conversión a `money` ocurre una sola vez (ADR 003 §3.d).
  definition child_deductions equals
    map each child among newborn_children to
      # Art. 10.1.d): el ordinal se cuenta desde el primer hijo; 0 o negativo es una entrada fuera de
      # contrato y se trata como primer hijo (nota 2).
      let order equals Integer.max of (child.birth_order, 1) in
      # Art. 10.1.a): 265 euros por el primero o segundo hijo, 530 por el tercero, 796 por el cuarto y
      # 928 por el quinto o sucesivos.
      let birth_amount equals
        if order <= 2 then $265.00
        else if order = 3 then $530.00
        else if order = 4 then $796.00
        else $928.00
      in
      # Art. 10.1.b): el ordinal es el de los hijos que padecen la discapacidad, no el de la letra d)
      # (nota 1): se cuentan los hijos con minusvalía igual o superior al 65 % cuyo ordinal no supera
      # el de este hijo.
      let disabled_children_up_to_order equals
        number of (list of other among newborn_children such that
                     other.disability_level = AtLeast65
                     and other.birth_order <= order)
      in
      # Art. 10.1.b): 600 euros por el primero o segundo hijo con discapacidad y 1.100 por el tercero
      # o posterior; la letra exige además la convivencia ininterrumpida desde el nacimiento o
      # adopción hasta el final del período. Sin los dos requisitos no hay complemento.
      let disability_amount equals
        if child.disability_level = AtLeast65 and child.continuous_coexistence_since_birth
        then (if disabled_children_up_to_order <= 2 then $600.00 else $1,100.00)
        else $0.00
      in
      # Art. 10.1.c): el prorrateo por partes iguales solo procede cuando los progenitores «no opten
      # por la tributación conjunta» (nota 3); el divisor se acota a 1 para no dividir por cero.
      let sharing_divisor equals
        if filing_mode = Joint
        then 1
        else Integer.max of (taxpayers_sharing_deduction, 1)
      in
      (decimal of (birth_amount + disability_amount)) / (decimal of sharing_divisor)

  # Art. 10.2: sin rentas dentro del límite no hay derecho a la deducción (nota 5).
  label no_right_to_birth_or_adoption_deduction_art_10_2
  definition birth_or_adoption_deduction equals $0

  # Arts. 10.1.a), 10.1.b), 10.1.c) y 10.2: suma de los importes por hijo dentro del límite de
  # rentas. La conversión a `money` es única (ADR 003 §3.d) y la deducción no puede ser negativa
  # (ADR 003 §4.1). `Decimal.sum` de una lista vacía es cero, así que la lista vacía de hijos —clase
  # `empty_and_singleton_list`— da $0.00 sin regla aparte.
  label birth_or_adoption_deduction_art_10_1
  exception no_right_to_birth_or_adoption_deduction_art_10_2
  definition birth_or_adoption_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0, ($1.00 * (Decimal.sum of child_deductions))
```

## Artículo 13. Deducción por familia numerosa.

1\. El contribuyente que posea, a la fecha de devengo del impuesto, el título de familia numerosa, expedido por el órgano competente en materia de servicios sociales del Gobierno de Canarias o por los órganos correspondientes de otras comunidades autónomas, podrá deducirse las siguientes cantidades según corresponda:

– 597 euros, cuando se trate de familia numerosa de categoría general.

– 796 euros, cuando se trate de familia numerosa de categoría especial.

Cuando alguno de los cónyuges o descendientes a quienes sea de aplicación el mínimo personal y familiar del impuesto tenga un grado de minusvalía física, psíquica o sensorial igual o superior al 65%, la deducción anterior será de 1.326 y 1.459 euros, respectivamente.

2\. Las condiciones necesarias para la consideración de familia numerosa y su clasificación por categorías se determinarán con arreglo a lo establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas. Esta deducción se practicará por el contribuyente con quien conviva el resto de miembros de la familia numerosa. Cuando estos convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno. Esta deducción es compatible con las relativas al nacimiento o adopción de un hijo.

El apartado 1 fija cuatro cuantías —597 euros en la categoría general y 796 en la especial, elevadas a
1.326 y 1.459 euros cuando alguno de los cónyuges o descendientes con derecho al mínimo personal y
familiar tiene una minusvalía igual o superior al 65 %—; el apartado 2 remite la consideración de
familia numerosa y su clasificación a la Ley 40/2003, sitúa la deducción en el contribuyente con quien
conviva el resto de miembros, ordena el reparto por partes iguales cuando convivan con más de un
contribuyente y declara la compatibilidad con la deducción por nacimiento o adopción.

```catala
scope CanariasLargeFamilyDeduction:
  # Art. 13.1: «597 euros, cuando se trate de familia numerosa de categoría general» y «796 euros,
  # cuando se trate de familia numerosa de categoría especial». Art. 13.2: el importe «se prorrateará
  # por partes iguales en la declaración de cada uno» de los contribuyentes con quienes convivan los
  # miembros. El importe legal se pasa a `decimal`, se divide una sola vez y se convierte a `money` al
  # final (ADR 003 §3.d); el divisor se acota a 1 para no dividir por cero y la deducción no puede ser
  # negativa (ADR 003 §4.1).
  label amount_by_category_art_13_1
  definition large_family_deduction equals
    let amount_per_taxpayer equals
      match large_family_category with pattern
      -- General: $597.00
      -- Special: $796.00
    in
    Money.max of $0,
      ($1.00 * (decimal of amount_per_taxpayer
                / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))

  # Art. 13.1, párrafo segundo: «Cuando alguno de los cónyuges o descendientes a quienes sea de
  # aplicación el mínimo personal y familiar del impuesto tenga un grado de minusvalía física,
  # psíquica o sensorial igual o superior al 65%, la deducción anterior será de 1.326 y 1.459 euros,
  # respectivamente». «La deducción anterior» sustituye a las cuantías del párrafo primero en el mismo
  # orden —general y especial—, de modo que es una excepción de su regla y no una cuantía que se suma
  # (nota 8, y `AGENTS.md` §1.2).
  label disability_amount_art_13_1
  exception amount_by_category_art_13_1
  definition large_family_deduction
  under condition member_with_disability_at_least_65_percent
  consequence equals
    let amount_per_taxpayer equals
      match large_family_category with pattern
      -- General: $1,326.00
      -- Special: $1,459.00
    in
    Money.max of $0,
      ($1.00 * (decimal of amount_per_taxpayer
                / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))
```
