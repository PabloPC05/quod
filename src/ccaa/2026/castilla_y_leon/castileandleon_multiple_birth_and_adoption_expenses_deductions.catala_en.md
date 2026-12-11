> Module CastileAndLeon_multiple_birth_and_adoption_expenses_deductions
> Using Fiscal_types

# W2-CL-05 — Deducciones por partos o adopciones múltiples y por gastos de adopción

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(`BOCL-h-2013-90254`, commit `fc8b325b6bc25f43f1be19f97fd7af0dec512274`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2013, de 28 de noviembre, por el que se aprueba el
Texto Refundido de las Disposiciones Legales de la Comunidad de Castilla y León en materia de
tributos propios y cedidos por el Estado. Se copian los apartados 4 y 5 del art. 4 y la letra a) del
art. 10.3: el apartado 4.4 ocupa las líneas 244 a 252 del fichero, el 4.5 las líneas 254 a 260 y el
art. 10.3.a) la línea 500.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-05`, huella
`f6023176b596e93e4fb8c4a73d078d02fa615a26e60e7c81e16261909a18a569`). Es la versión recongelada por el
ADR 007 §18, que añade el prorrateo del art. 10.3.a), y se reproducen aquí sin cambios:

```catala-metadata
declaration scope CastileAndLeonMultipleBirthDeduction:
  # Art. 4.4: partos múltiples o adopciones, simultáneos o independientes producidos en un
  # período de doce meses, de dos o más hijos que generen el derecho al mínimo por
  # descendiente. Entra la lista de las cantidades que el art. 4.1 a 4.3 concede por cada uno
  # de esos hijos (salida de `CastileAndLeonBirthOrAdoptionDeduction`, W2-CL-04), para no
  # duplicar las cuantías legales. El porcentaje del art. 4.4 se aplica a la suma de esos
  # importes, no a uno solo de ellos (ADR 006 §9).
  input birth_or_adoption_deduction_amounts content list of money
  # Art. 4.4.a) y b): 50 % si el parto o la adopción es de dos hijos y 100 % si es de tres o
  # más.
  internal children_count content integer
  internal multiple_birth_percentage content decimal
  # Art. 4.4.c): 901 euros durante los dos años siguientes al nacimiento o adopción, sin
  # incluir el año en que se produce (Manual de Renta 2025: la deducción adicional del
  # ejercicio corresponde a los partos de los dos años anteriores).
  input tax_year content integer
  input last_multiple_birth_or_adoption_year content integer
  internal years_since_last_multiple_birth content integer
  internal additional_deduction_applies content boolean
  internal multiple_birth_amount content decimal
  internal additional_multiple_birth_amount content decimal
  # Art. 10.3.a): el prorrateo alcanza a las deducciones de los arts. 3 a 5, y por tanto a
  # las del art. 4.4. Cuando exista más de un contribuyente con derecho, el importe se
  # prorratea por partes iguales en la declaración de cada uno de ellos (ADR 007 §18).
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output multiple_birth_deduction content money

declaration scope CastileAndLeonAdoptionExpensesDeduction:
  # Art. 4.5: 784 euros por cada adopción, y 3.625 euros si es internacional, en el período
  # impositivo en que se produzca la inscripción en el Registro Civil.
  input adoption_registered_in_tax_period content boolean
  input international_adoption content boolean
  # Art. 10.3.a): cuando exista más de un contribuyente con derecho, el importe se prorratea
  # por partes iguales en la declaración de cada uno de ellos.
  input taxpayers_sharing_deduction content integer
  internal base_amount content money
  internal sharing_share content decimal
  output adoption_expenses_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El porcentaje del art. 4.4 se aplica a la suma de las cuantías de todos los hijos del parto o
   de la adopción múltiple (ADR 006 §9).** El precepto dice «un 50 % de la cantidad que corresponda
   por aplicación de alguno de los apartados anteriores» y el art. 4.1 cuantifica «por cada hijo»:
   la cantidad que corresponde por los apartados anteriores es, para un parto de dos hijos, la de
   los dos, y cualquier lectura que tomara la de uno solo tendría que decir cuál, cosa que el
   precepto no hace. La lista `birth_or_adoption_deduction_amounts` lleva **un importe por hijo**
   del parto o de la adopción múltiple —la salida `birth_or_adoption_deduction_per_child` de
   `CastileAndLeonBirthOrAdoptionDeduction` (W2-CL-04)—, no el total, y el módulo suma y aplica el
   porcentaje. Con el caso de control del ADR: gemelos en régimen general, 1.010,00 + 1.475,00 =
   2.485,00, el 50 % del art. 4.4.a) da 1.242,50 euros.
2. **La ventana de doce meses es un hecho del llamador, no un cómputo del módulo.** El art. 4.4
   alcanza a los partos o adopciones «simultáneos o independientes producidos en un periodo de doce
   meses» y a «dos o más hijos». El módulo no recibe fechas de nacimiento ni de inscripción: el
   llamador decide qué hijos del período entran en la lista —los del parto o la adopción múltiple o
   los de los nacimientos o adopciones independientes dentro de esa ventana— y el módulo opera sobre
   ellos. El umbral de «doce meses» se contrasta en los tests con una lista de importes de dos
   nacimientos independientes, que da el mismo resultado que la de un parto de dos hijos.
3. **El porcentaje se modela como cadena de excepciones, no como condición negativa.** La regla
   general del `scope` deja el porcentaje en `0.0`, que es el caso sin parto ni adopción múltiple
   —menos de dos hijos—; el 50 % del art. 4.4.a) es su primera `exception` y el 100 % del art. 4.4.b)
   la segunda, encadenada sobre la primera, en el orden de las letras del texto (AGENTS.md §1.2, ADR
   003 §4.3). Las condiciones son excluyentes —exactamente dos hijos frente a tres o más—, de modo
   que la cadena no produce `Conflict` y ninguna regla necesita una condición negativa.
4. **El 901 euros del art. 4.4.c) es un sumando autónomo y no se aplica en el año del parto.** La
   letra c) dice «901 euros durante los dos años siguientes al nacimiento o adopción»: el módulo
   calcula `years_since_last_multiple_birth` como la diferencia entre el ejercicio y el año del
   último parto o adopción múltiple y aplica la cantidad cuando esa diferencia está en `[1, 2]`. El
   año del parto queda fuera porque la letra c) habla de los «dos años siguientes» y el Manual
   práctico de Renta 2025 acota la deducción adicional del ejercicio a los partos de los dos años
   anteriores al de la declaración (duda D-5 del backlog, cerrada así en la `catala-metadata`
   congelada). Los 901 euros son una deducción del art. 4 y se prorratean como el resto: el art.
   10.3.a) alcanza a todo el art. 4.4 («los artículos 3 a 5, ambos incluidos»), de modo que el
   sumando de la letra c) entra en el importe que se reparte entre los contribuyentes con derecho
   (ADR 007 §18). El reparto lo hace este `scope`: `CastileAndLeonTaxLiability` (W2-CL-15) recibe
   `regional_deductions` como lista de importes «ya con sus topes» y solo los suma, y la lista de
   entrada `birth_or_adoption_deduction_amounts` llega «por hijo y antes del prorrateo».
5. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** El 50 % o el 100 % del art. 4.4 se aplica sobre
   la suma de los importes del art. 4.1 a 4.3 con la cadena en `decimal` —la suma se convierte con
   `decimal of` y el porcentaje multiplica en `decimal`—, los 901 euros de la letra c) son otro
   `decimal`, y el prorrateo del art. 10.3.a) multiplica también en `decimal`: la conversión a
   `money` es única, con `$1.00 * (…)` al final de la cadena (ADR 007 §18). La suma de `money` de
   las cuantías del art. 4.1 a 4.3 no redondea nada: son importes legales ya expresados en céntimos.
   Prohibido, por tanto, multiplicar el porcentaje o el reparto sobre un `money` intermedio.
6. **Suelo en cero en cada sumando y en el total (ADR 003 §4.1).** Una deducción en cuota es una
   minoración y su importe nunca es negativo: un importe de entrada negativo —fuera de dominio, pero
   posible— daría un resultado negativo que la ley no contempla, así que `multiple_birth_amount` y
   `additional_multiple_birth_amount` se acotan con `Decimal.max of 0.0, (…)` por separado, en
   `decimal` como el resto de la cadena, y la salida se acota con `Money.max of $0, (…)`.
7. **El art. 4.5 encadena sus dos cuantías como excepción de la anterior.** La regla general del
   `scope` es el `$0` de la adopción cuya inscripción en el Registro Civil no cae en el período
   impositivo; los 784 euros de la letra a) son su `exception` y los 3.625 euros de la letra b) —«la
   deducción de la letra anterior será de 3.625 euros en el supuesto de adopción internacional»— la
   `exception` de esa misma regla, no una hermana: la letra b) no sustituye a la letra a) por una
   condición negativa, sino que la modifica para un supuesto que la presupone (AGENTS.md §1.2).
8. **El prorrateo del art. 10.3.a) va en `decimal` y acotado en `[0, 1]`.** La «parte igual» de cada
   contribuyente se calcula como `1.0 / contribuyentes` en `decimal`, con el divisor blindado por
   `Integer.max of (…, 1)` —un cero es un dato fuera de la precondición «entero ≥ 1» y no puede
   llegar al denominador (ADR 003 §4.4)— y acotada en `[0, 1]` (ADR 003 §3.e.2). El reparto y la
   conversión a `money` se hacen una sola vez, al final.
9. **La adopción internacional no se recalifica aquí.** «Se entenderá que la adopción tiene carácter
   internacional cuando así resulte de las normas y convenios aplicables» (art. 4.5, párrafo
   segundo); ni las normas ni los convenios están en `sources/`, así que la calificación entra como
   hecho acreditado del llamador (`international_adoption`), igual que la exigencia de que el hijo
   adoptado genere el derecho al mínimo por descendiente y la fecha de la inscripción registral
   (ADR 003 §4.2).
10. **Los dos *scope* son compatibles y se suman fuera de este módulo.** El art. 4.6 declara
    compatibles entre sí todas las deducciones del art. 4, así que no hay `exception` ni exclusión
    entre los dos *scope*: un mismo parto múltiple genera la deducción del art. 4.4 y, si además hay
    adopción, la del art. 4.5. La suma la hace el integrador autonómico.
11. **La incompatibilidad del art. 10.3.c) es una precondición del llamador.** El precepto declara
    las deducciones de los arts. 4 y 5 incompatibles con la percepción de ayudas y prestaciones
    públicas de análoga naturaleza otorgadas por la Junta de Castilla y León —el Bono Nacimiento—,
    pero la `catala-metadata` congelada de este ticket no recibe ningún campo para ese hecho y el
    módulo no inventa la elección: el llamador solo entrega los hijos por los que no se percibió la
    ayuda. La duda la cierra el ADR 004 §2: la elección entre deducciones incompatibles la hace el
    contribuyente y entra como dato del llamador, sin añadir ningún campo a la spec congelada.

## Reglas de los `scope`

Las dos salidas son cuantías de la cuota íntegra autonómica y nunca son negativas. La regla general
de cada `scope` deja la deducción en `$0` —sin parto ni adopción múltiple, o sin inscripción
registral en el período— y el derecho es su `exception` encadenada, siempre con condición positiva:
no hay aquí una regla que niegue a otra ni un `Conflict` que silenciar (`AGENTS.md` §1.2).

```catala
scope CastileAndLeonMultipleBirthDeduction:
  # Art. 4.4: «partos múltiples o adopciones … de dos o más hijos». El número de hijos es el de la
  # lista de cuantías que entrega el llamador —una por hijo del parto o de la adopción múltiple
  # (ADR 006 §9)—, no un dato aparte que pudiera contradecirla.
  definition children_count equals number of birth_or_adoption_deduction_amounts

  # Art. 4.4, regla general: con menos de dos hijos no hay parto ni adopción múltiple y el
  # porcentaje es cero. Es la regla base del `scope`; el 50 % y el 100 % de las letras a) y b) son
  # sus excepciones encadenadas, en el orden del texto (AGENTS.md §1.2, ADR 003 §4.3).
  label no_multiple_birth_percentage_art_4_4
  definition multiple_birth_percentage equals 0.0

  # Art. 4.4.a): «Un 50% de la cantidad que corresponda por aplicación de alguno de los apartados
  # anteriores, si los partos o adopciones son de dos hijos».
  label two_children_percentage_art_4_4_a
  exception no_multiple_birth_percentage_art_4_4
  definition multiple_birth_percentage
  under condition children_count = 2
  consequence equals 50%

  # Art. 4.4.b): «Un 100% de la cantidad que corresponda por aplicación de alguno de los apartados
  # anteriores, si los partos o adopciones son de tres o más hijos». Se encadena sobre la letra a)
  # porque la sustituye para un supuesto que la presupone (tres hijos son más de dos) y las dos
  # condiciones son excluyentes.
  label three_or_more_children_percentage_art_4_4_b
  exception two_children_percentage_art_4_4_a
  definition multiple_birth_percentage
  under condition children_count >= 3
  consequence equals 100%

  # Art. 4.4.c): «901 euros durante los dos años siguientes al nacimiento o adopción». El número de
  # años transcurridos se cuenta como diferencia de ejercicios; el año del parto queda fuera porque
  # la letra dice «los dos años siguientes» (Manual de Renta 2025, duda D-5 del backlog).
  definition years_since_last_multiple_birth equals
    tax_year - last_multiple_birth_or_adoption_year

  # Art. 4.4.c): la cantidad adicional se devenga en los dos ejercicios siguientes al del parto o la
  # adopción múltiple, es decir, cuando la diferencia de años es 1 o 2. En el propio año del parto
  # es 0 y a partir del tercero también.
  definition additional_deduction_applies equals
    years_since_last_multiple_birth >= 1
    and years_since_last_multiple_birth <= 2

  # Art. 4.4.a) y b): el porcentaje sobre «la cantidad que corresponda por aplicación de alguno de
  # los apartados anteriores», que es la suma de las cuantías del art. 4.1 a 4.3 de todos los hijos
  # del parto o de la adopción múltiple (ADR 006 §9). Todo el producto se arrastra en `decimal` —la
  # suma con `decimal of` y el porcentaje en `decimal`— y el suelo en cero se aplica en la misma
  # unidad; el único redondeo es el de la conversión a `money` al final de la cadena (ADR 003
  # §3.c.1 y §3.d.1), y el suelo en cero cubre un importe de entrada negativo (ADR 003 §4.1).
  label multiple_birth_amount_art_4_4
  definition multiple_birth_amount equals
    Decimal.max of 0.0,
      (multiple_birth_percentage
        * (Decimal.sum of
           (map each amount among birth_or_adoption_deduction_amounts
            to (decimal of amount))))

  # Art. 4.4.c): 901 euros en cada uno de los dos ejercicios siguientes al parto o la adopción
  # múltiple. Es un importe legal que solo se suma cuando la letra se devenga; se lleva en `decimal`
  # para no redondear antes de tiempo y tiene su propio suelo en cero (ADR 003 §4.1 y ADR 007 §18).
  label additional_multiple_birth_amount_art_4_4_c
  definition additional_multiple_birth_amount equals
    Decimal.max of 0.0, (if additional_deduction_applies then 901.0 else 0.0)

  # Art. 10.3.a): «el importe de las mismas se prorrateará en la declaración de cada uno de ellos».
  # El precepto alcanza a las deducciones de los arts. 3 a 5 y el art. 4.4 está dentro del art. 4
  # (ADR 007 §18), así que este `scope` reparte también su importe. El reparto va en `decimal` para
  # arrastrarlo hasta el único redondeo de la cadena; el divisor se blinda con `Integer.max of
  # (…, 1)` porque un cero es un dato fuera de la precondición «entero ≥ 1» del contrato (ADR 003
  # §4.4) y la fracción se acota en `[0, 1]` (ADR 003 §3.e.2).
  definition sharing_share equals
    Decimal.min of 1.0,
      (Decimal.max of 0.0,
       (1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))

  # Art. 4.4 y art. 10.3.a): la deducción del ejercicio —el porcentaje de las letras a) y b) sobre
  # la suma de las cuantías del art. 4.1 a 4.3 más los 901 euros de la letra c)— repartida por
  # partes iguales entre los contribuyentes con derecho. Los tres factores son `decimal` y la
  # conversión a `money` es única, al final (ADR 003 §3.c.1 y §3.d.1, ADR 007 §18); el art. 4.6
  # declara compatibles las tres letras, de modo que aquí no hay incompatibilidad que modelar y la
  # suma de los dos sumandos no añade ningún redondeo. La salida se acota en cero (ADR 003 §4.1).
  definition multiple_birth_deduction equals
    Money.max of $0,
      ($1.00 * ((multiple_birth_amount + additional_multiple_birth_amount) * sharing_share))
```

```catala
scope CastileAndLeonAdoptionExpensesDeduction:
  # Art. 4.5, regla general: la deducción se practica «en el período impositivo en que se produzca
  # la inscripción en el Registro Civil» de la adopción, así que fuera de ese período no hay
  # deducción. Es la regla base del `scope`; las dos cuantías de las letras a) y b) son sus
  # excepciones encadenadas (AGENTS.md §1.2, ADR 003 §4.3).
  label no_adoption_expenses_deduction_art_4_5
  definition base_amount equals $0

  # Art. 4.5.a): «784 euros con carácter general», en el período de la inscripción registral.
  label general_amount_art_4_5_a
  exception no_adoption_expenses_deduction_art_4_5
  definition base_amount
  under condition adoption_registered_in_tax_period
  consequence equals $784.00

  # Art. 4.5.b): «La deducción de la letra anterior será de 3.625 euros en el supuesto de adopción
  # internacional», realizada según la legislación vigente y los tratados y convenios suscritos por
  # España. La letra b) modifica la a) para un supuesto que la presupone, de modo que es su
  # `exception` y no una hermana: las dos condiciones pueden cumplirse a la vez y el encadenamiento
  # evita el `Conflict` sin una condición negativa (AGENTS.md §1.2, ADR 003 §4.3). La calificación
  # de la adopción como internacional llega resuelta del llamador (art. 4.5, párrafo segundo).
  label international_amount_art_4_5_b
  exception general_amount_art_4_5_a
  definition base_amount
  under condition adoption_registered_in_tax_period and international_adoption
  consequence equals $3,625.00

  # Art. 10.3.a): «el importe de las mismas se prorrateará en la declaración de cada uno de ellos».
  # El reparto va en `decimal` para arrastrarlo hasta el único redondeo de la cadena; el divisor se
  # blinda con `Integer.max of (…, 1)` porque un cero es un dato fuera de la precondición «entero
  # ≥ 1» del contrato (ADR 003 §4.4) y la fracción se acota en `[0, 1]` (ADR 003 §3.e.2).
  definition sharing_share equals
    Decimal.min of 1.0,
      (Decimal.max of 0.0,
       (1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))

  # Art. 4.5 y art. 10.3.a): la cuantía del art. 4.5 repartida por partes iguales entre los
  # contribuyentes con derecho. El reparto y la conversión a `money` se hacen una sola vez
  # (ADR 003 §3.c.1 y §3.d.1) y la deducción se acota en cero (ADR 003 §4.1).
  definition adoption_expenses_deduction equals
    Money.max of $0, ($1.00 * ((decimal of base_amount) * sharing_share))
```

## Artículo 4. Deducciones.

4\. Partos o adopciones múltiples:

Los contribuyentes podrán deducirse, en el caso de partos múltiples o adopciones, simultáneos o independientes producidos en un periodo de doce meses, de dos o más hijos que generen el derecho a la aplicación del mínimo por descendiente, las siguientes cantidades:

a) Un 50% de la cantidad que corresponda por aplicación de alguno de los apartados anteriores, si los partos o adopciones son de dos hijos.

b) Un 100% de la cantidad que corresponda por aplicación de alguno de los apartados anteriores, si los partos o adopciones son de tres o más hijos.

c) 901 euros durante los dos años siguientes al nacimiento o adopción.

5\. Gastos de adopción:

Los contribuyentes podrán deducirse, en el período impositivo en que se produzca la inscripción en el Registro Civil de una adopción de hijos que generen el derecho a la aplicación del mínimo por descendiente, las siguientes cantidades:

a) 784 euros con carácter general.

b) La deducción de la letra anterior será de 3.625 euros en el supuesto de adopción internacional, realizada según la legislación vigente y de acuerdo con los tratados y convenios suscritos por España.

## Artículo 10. Normas comunes a las deducciones.

3\. La aplicación de las deducciones reguladas en este capítulo está sujeta a las siguientes reglas:

a) Cuando exista más de un contribuyente con derecho a practicar las deducciones establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se prorrateará en la declaración de cada uno de ellos.
