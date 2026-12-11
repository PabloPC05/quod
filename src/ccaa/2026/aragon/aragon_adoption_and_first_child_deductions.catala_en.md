> Module Aragon_adoption_and_first_child_deductions
> Using Fiscal_types

# Decreto Legislativo 1/2005, de 26 de septiembre (Aragón) — Artículos 110-4 y 110-16: deducción por adopción internacional y deducción por el primer y segundo hijo en municipios de menos de 10.000 habitantes

Texto literal copiado sin modificar de `sources/ccaa/2026/aragon/BOA-d-2005-90006.md`
(`BOA-d-2005-90006`, commit `b1bac943f0e5c237717b8bf1bf0cedca6b958352`, SHA-256
`9b58257aa8c16997d73fd3d9b6c0e0c52389879af2233727945a702e3e80e5a0`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2005, de 26 de septiembre, del Gobierno de Aragón,
por el que se aprueba el texto refundido de las disposiciones dictadas por la Comunidad Autónoma de
Aragón en materia de tributos cedidos. Se copian el art. 110-4 (líneas 214-237), el art. 110-16
(líneas 460-479) y el art. 160-2 (líneas 1833-1876); el art. 160-2 entra porque su apartado 3 es el
que eleva la cuantía del art. 110-4 al 20 por 100 con el régimen de fiscalidad diferenciada.
`sources/README.md` confirma que el fichero está consolidado a 2026-01-01 y que esta norma no
contiene redacción con efectos 1 de enero de 2027.

Se omiten las notas `<small>` de consolidación que acompañan a los tres artículos en la fuente: son
comentarios del editor y no texto articulado, y su forma de cita Markdown (`> <small>…`) choca con la
directiva `>` con que Catala marca el módulo y sus dependencias, igual que en
`Andalucia_family_deductions`. El cuerpo de los artículos se copia byte a byte.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-03`, huella
`5852d42801090bfe1e1d1e834087de9a007c788815a05b9fa30dcd91a7f4c452`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration structure AragonBirthOrAdoptionChild:
  # Art. 110-16.1.a): 100 euros por el primer hijo y 150 por el segundo (200 y 300 con el
  # límite de renta). Art. 110-4.1: 600 euros por cada hijo adoptado (720 con el régimen de
  # fiscalidad diferenciada).
  data birth_ordinal content integer
  # Arts. 110-4.3 y 110-16.1.b): contribuyentes con quienes convive el hijo, que prorratean la
  # deducción por partes iguales. Precondición: entero >= 1.
  data taxpayers_sharing_deduction content integer

declaration scope AragonInternationalAdoptionDeduction:
  # Art. 110-4.1: 600 euros por cada hijo adoptado en el período impositivo en una adopción
  # internacional (resolución judicial constitutiva).
  input adopted_children content list of AragonBirthOrAdoptionChild
  # Art. 160-2.3: 720 euros cuando resulta aplicable el régimen de fiscalidad diferenciada.
  input differentiated_taxation_regime content boolean
  internal deduction_per_child content money
  output international_adoption_deduction content money

declaration scope AragonFirstAndSecondChildRuralDeduction:
  # Art. 110-16.1.a): hijos primeros y segundos nacidos o adoptados en el período impositivo.
  input born_or_adopted_children content list of AragonBirthOrAdoptionChild
  # Art. 110-16.2: residencia en el año del nacimiento y en el anterior en municipios aragoneses
  # de población de derecho inferior a 10.000 habitantes (hecho del llamador).
  input resided_in_small_municipality content boolean
  # Art. 110-16.1.a), párrafo segundo: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deduction_per_child content money
  output first_and_second_child_rural_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **La cuantía del art. 110-4 es por hijo adoptado y son 600 euros** (apartado 1), con la única
   variante del art. 160-2.3: «se incrementará un 20 por 100 cuando resulte aplicable el régimen de
   fiscalidad diferenciada», es decir 720,00 euros. Se modela como regla base de 600,00 y excepción
   de 720,00 bajo la condición positiva `differentiated_taxation_regime`, sin ningún `not`
   (`AGENTS.md` §1.2). El 20 por 100 no se aplica como producto: el texto ya da el resultado en
   euros y `600 × 1,20 = 720` es exacto en céntimos, así que escribirlo como importe legal evita un
   redondeo innecesario (ADR 003 §3.c.2).

2. **El art. 110-4.2 no introduce ninguna incompatibilidad que declarar.** El precepto dice que la
   deducción «es compatible con la deducción por nacimiento o adopción de hijos a que se refieren
   los artículos 110-2, 110-3 y 110-16», de modo que este *scope* calcula su importe y el llamador
   lo suma con los demás (ADR 004 §2). La única incompatibilidad del ticket es la del art. 110-16.3,
   que se declara fuera del módulo.

3. **El prorrateo del art. 110-4.3 es por hijo.** «Cuando los hijos que den derecho a la deducción
   convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes
   iguales» reparte el importe de cada hijo, no un importe agregado, y por eso el número de
   contribuyentes vive en la estructura `AragonBirthOrAdoptionChild` y no en el *scope*. Cada hijo
   con `taxpayers_sharing_deduction = 1` aporta la cuantía entera, y dos hijos compartidos por dos
   contribuyentes aportan 600,00 cada uno antes de repartir, no 300,00.

4. **Redondeo único al final, con los repartos arrastrados en `decimal`** (`rounding_notes` del
   ticket; ADR 003 §3.c.1, §3.d.1 y §4.1). Cada reparto por partes iguales se hace en `decimal`, la
   suma de los repartos también se lleva en `decimal` y la deducción total se convierte a `money`
   una sola vez, en el último paso: dos hijos de 600,00 compartidos por siete dan 171,43 euros
   (600 / 7 + 600 / 7 = 171,4285…) y no los 171,42 de redondear cada parte por separado, que es la
   misma regla que `Minimo_personal` aplica a los prorrateos del art. 61.1.ª La cuantía por hijo no
   se convierte antes de repartir. El importe total se acota otra vez en `$0`, de modo que la
   deducción en cuota nunca es negativa.

5. **El divisor se blinda con `Integer.max of (…, 1)`.** `taxpayers_sharing_deduction` es una
   precondición de la spec (entero >= 1) y la clase `zero_divisor` del ticket exige que un valor
   fuera de contrato no divida por cero; el módulo no inventa un reparto para el cero, lo trata como
   un único contribuyente con derecho.

6. **Los dos umbrales del art. 110-16.1.a), párrafo segundo, son `<=` y dependen de la modalidad.**
   «No sea superior» es `<=` en la tabla del ADR 003 §1.1: 23.000,00 euros exactos en declaración
   individual y 35.000,00 en conjunta dan derecho a las cuantías dobladas (200 y 300 euros), y un
   céntimo más lo deja en las cuantías simples (100 y 150). La suma se mide sobre la base imponible
   general más la del ahorro con el signo que traigan (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): una
   base negativa no se recorta para comparar.

7. **El límite de renta no quita el derecho, solo reduce la cuantía.** El párrafo primero del art.
   110-16.1.a) concede la deducción sin condiciones de renta; el párrafo segundo la eleva a 200 y
   300 euros cuando la suma de las bases no supera el umbral. Por eso `income_limit_met` no entra en
   la condición de la excepción que concede la deducción, sino en la elección del importe por hijo:
   con o sin límite, el primer hijo da derecho a deducción.

8. **Solo los hijos de ordinal primero y segundo del art. 110-16.** El título del precepto y su letra
   a) hablan del «primer y/o segundo hijo»; un elemento de la lista con `birth_ordinal` distinto de
   1 y 2 —el tercero y sucesivos, que van por el art. 110-2— aporta `$0` y no arrastra a los demás.
   El ordinal es el número de orden del hijo entre los del contribuyente y lo resuelve el llamador.

9. **La residencia en municipios de menos de 10.000 habitantes es un hecho acreditado del
   llamador.** El art. 110-16.2 exige haber residido «en el año del nacimiento y en el anterior en
   municipios aragoneses cuya población de derecho sea inferior a 10.000 habitantes»; la relación de
   municipios la publica la AEAT y no está en `sources/` (ADR 003 §4.2), de modo que el *scope*
   recibe `resided_in_small_municipality` ya calificado y lo aplica como condición positiva de la
   excepción que concede la deducción, con regla base de importe cero.

10. **El `deduction_per_child` de este *scope* es la cuantía del primer hijo** (100,00 euros, o
    200,00 con el límite de renta cumplido), que es la que el párrafo segundo del art. 110-16.1.a)
    duplica. El segundo hijo usa las cuantías de 150,00 y 300,00 euros que el mismo párrafo nombra
    literalmente, y ambas se eligen en el mismo punto que el ordinal, de modo que el importe por hijo
    sale de la letra del precepto y no de un coeficiente derivado.

## Artículo 110-4. Deducción de la cuota íntegra autonómica del impuesto por adopción internacional de niños.

###### Artículo 110-4. Deducción de la cuota íntegra autonómica del impuesto por adopción internacional de niños.

1\. En el supuesto de adopción internacional, formalizada en los términos regulados en la legislación vigente y de acuerdo con los Tratados y Convenios internacionales suscritos por España, los contribuyentes podrán deducir 600 euros por cada hijo adoptado en el período impositivo.

Se entenderá que la adopción tiene lugar en el período impositivo correspondiente al momento en que se dicte resolución judicial constituyendo la adopción.

2\. Esta deducción es compatible con la deducción por nacimiento o adopción de hijos a que se refieren los artículos 110-2, 110-3 y 110-16.

3\. Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.








El apartado 1 concede 600 euros por cada hijo adoptado en el período impositivo y sitúa la adopción
en el momento de la resolución judicial constitutiva; el apartado 2 la declara compatible con las
deducciones de los arts. 110-2, 110-3 y 110-16; el apartado 3 reparte por partes iguales el importe
de cada hijo que conviva con más de un contribuyente. La lista `adopted_children` llega con un
elemento por hijo adoptado en el período impositivo —la fecha de la resolución judicial la resuelve
el llamador— y el `birth_ordinal` de la estructura no interviene en esta deducción.

```catala
scope AragonInternationalAdoptionDeduction:
  # Art. 110-4.1: «podrán deducir 600 euros por cada hijo adoptado en el período impositivo». Es
  # una cuantía legal en `money`, no un umbral de comparación.
  label adoption_amount_art_110_4_1
  definition deduction_per_child equals $600.00

  # Art. 160-2.3: «La deducción prevista en el artículo 110-4 de este texto refundido se
  # incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada», es
  # decir 720,00 euros. Es una excepción de la regla anterior bajo una condición positiva, no una
  # condición negativa (AGENTS.md §1.2), y el importe ya viene dado en euros por el texto.
  label differentiated_regime_adoption_amount_art_160_2_3
  exception adoption_amount_art_110_4_1
  definition deduction_per_child
  under condition differentiated_taxation_regime
  consequence equals $720.00

  # Art. 110-4.1 y 110-4.3: la cuantía de cada hijo, repartida por partes iguales entre los
  # contribuyentes con quienes convive ese hijo. El reparto de cada hijo y la suma de los repartos
  # se llevan en `decimal`, y la conversión a `money` es única, en el último paso (ADR 003 §3.d.1):
  # dos hijos de 600,00 compartidos por siete suman 171,43 euros (600 / 7 + 600 / 7 = 171,4285…) y
  # no los 171,42 de redondear cada parte por separado. El número de contribuyentes es una
  # precondición (entero >= 1) y se acota a 1 para que un valor fuera de contrato no divida por cero
  # (clase `zero_divisor` del ticket). El suelo en `$0` es del importe total (ADR 003 §4.1) y una
  # lista vacía de hijos adoptados da `$0.00`.
  definition international_adoption_deduction equals
    Money.max of $0,
      ($1.00 * (Decimal.sum of
        (map each child among adopted_children to
          (decimal of deduction_per_child)
          / (decimal of (Integer.max of (child.taxpayers_sharing_deduction, 1))))))
```

## Artículo 110-16. Deducción de la cuota íntegra autonómica por nacimiento o adopción del primer y/o segundo hijo.

###### Artículo 110-16. Deducción de la cuota íntegra autonómica por nacimiento o adopción del primer y/o segundo hijo.

1\. El nacimiento o adopción del primer y/o segundo hijo de los contribuyentes residentes en los municipios de la Comunidad Autónoma de Aragón señalados en el apartado 2 otorgará el derecho a una deducción sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas, en los siguientes términos:

a) La deducción será de 100 euros por el nacimiento o adopción del primer hijo y de 150 euros por el segundo, aplicándose únicamente en el período impositivo en que dicho nacimiento o adopción se produzca.

No obstante, esta deducción será de 200 y 300 euros, respectivamente, cuando la cantidad resultante de la suma de la base imponible general y la base imponible del ahorro no sea superior a 35.000 euros en declaración conjunta y 23.000 euros en declaración individual.

b) La deducción corresponderá al contribuyente con quien convivan los hijos que den derecho a la deducción.

Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.

2\. La deducción solo podrá aplicarse por aquellos contribuyentes que hayan residido en el año del nacimiento y en el anterior en municipios aragoneses cuya población de derecho sea inferior a 10.000 habitantes.

3\. Esta deducción será incompatible con la deducción del artículo 110-3, cuando se trate del mismo hijo.



La letra a) fija 100 euros por el primer hijo y 150 por el segundo, y los eleva a 200 y 300 cuando
la suma de las dos bases imponibles no supera 23.000 euros en declaración individual ni 35.000 en
conjunta; la letra b) atribuye la deducción al contribuyente con quien conviven los hijos y reparte
su importe por partes iguales cuando conviven con más de uno; el apartado 2 exige residencia en
municipios aragoneses de población de derecho inferior a 10.000 habitantes en el año del nacimiento y
en el anterior; y el apartado 3 declara la incompatibilidad con el art. 110-3 para el mismo hijo, que
se resuelve fuera del módulo (ADR 004 §2). El art. 110-16 no figura en el art. 160-2, así que su
cuantía no se incrementa con el régimen de fiscalidad diferenciada.

```catala
scope AragonFirstAndSecondChildRuralDeduction:
  # Art. 110-16.1.a), párrafo segundo: «cuando la cantidad resultante de la suma de la base
  # imponible general y la base imponible del ahorro no sea superior a 35.000 euros en declaración
  # conjunta y 23.000 euros en declaración individual». «No sea superior» es `<=` (ADR 003 §1.1):
  # 23.000,00 euros exactos en individual y 35.000,00 en conjunta dan las cuantías dobladas y el
  # céntimo siguiente las deja simples. Cada base conserva su signo (ADR 003 §4.1), de modo que una
  # base general negativa no se recorta para comparar.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $23,000.00
    else (general_tax_base + savings_tax_base) <= $35,000.00

  # Art. 110-16.1.a), párrafo primero: «La deducción será de 100 euros por el nacimiento o adopción
  # del primer hijo». Es la cuantía del primer hijo, que es la que el párrafo segundo dobla.
  label first_child_amount_art_110_16_1_a
  definition deduction_per_child equals $100.00

  # Art. 110-16.1.a), párrafo segundo: «No obstante, esta deducción será de 200 y 300 euros,
  # respectivamente, cuando [la suma de las bases] no sea superior a 35.000 euros en declaración
  # conjunta y 23.000 euros en declaración individual». El límite de renta no quita el derecho:
  # solo eleva la cuantía del primer hijo a 200,00 euros, y la del segundo a los 300,00 euros que el
  # mismo párrafo nombra.
  label doubled_first_child_amount_art_110_16_1_a
  exception first_child_amount_art_110_16_1_a
  definition deduction_per_child
  under condition income_limit_met
  consequence equals $200.00

  # Art. 110-16.2: la deducción «solo podrá aplicarse por aquellos contribuyentes que hayan
  # residido en el año del nacimiento y en el anterior en municipios aragoneses cuya población de
  # derecho sea inferior a 10.000 habitantes». Sin ese hecho acreditado por el llamador no hay
  # deducción. La regla base es de importe cero y la concesión es su excepción, de modo que la
  # negación del precepto no se modela como condición negativa (AGENTS.md §1.2 y
  # `docs/CATALA_1X_SPEC.md` §3.3).
  label no_right_to_first_and_second_child_rural_deduction_art_110_16_2
  definition first_and_second_child_rural_deduction equals $0

  # Art. 110-16.1.a) y 110-16.1.b): el importe de cada hijo del ordinal primero o segundo,
  # prorrateado por partes iguales entre los contribuyentes con quienes convive. Como en el art.
  # 110-4.3, los repartos y su suma se llevan en `decimal` y la conversión a `money` es única, en el
  # último paso (ADR 003 §3.d.1). La deducción en cuota nunca es negativa (ADR 003 §4.1).
  label first_and_second_child_rural_deduction_art_110_16_1
  exception no_right_to_first_and_second_child_rural_deduction_art_110_16_2
  definition first_and_second_child_rural_deduction
  under condition resided_in_small_municipality
  consequence equals
    Money.max of $0,
      ($1.00 * (Decimal.sum of
        (map each child among born_or_adopted_children to
          (decimal of
             (if child.birth_ordinal = 1 then deduction_per_child
              else if child.birth_ordinal = 2 then
                (if income_limit_met then $300.00 else $150.00)
              else $0))
          / (decimal of (Integer.max of (child.taxpayers_sharing_deduction, 1))))))
```

## Artículo 160-2. Beneficios fiscales en el Impuesto sobre la Renta de las Personas Físicas.

###### Artículo 160-2. Beneficios fiscales en el Impuesto sobre la Renta de las Personas Físicas.

1\. Deducción de la cuota íntegra autonómica del impuesto por nacimiento o adopción del tercer hijo o sucesivos.

La deducción prevista en el artículo 110-2 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

2\. Deducción de la cuota íntegra autonómica del impuesto en atención al grado de discapacidad de alguno de los hijos.

La deducción prevista en el artículo 110-3 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

3\. Deducción de la cuota íntegra autonómica para las adopciones internacionales.

La deducción prevista en el artículo 110-4 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

4\. Deducción de la cuota íntegra autonómica del impuesto por el cuidado de personas dependientes.

La deducción prevista en el artículo 110-5 de este texto refundido será de 300 euros cuando resulte aplicable el régimen de fiscalidad diferenciada.

5\. Deducción de la cuota íntegra autonómica del impuesto por adquisición o rehabilitación de vivienda habitual en núcleos rurales o análogos.

La deducción prevista en el artículo 110-10 de este texto refundido será del 7,5 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

6\. Deducción de la cuota íntegra autonómica del impuesto por adquisición de libros de texto y material escolar.

6.1 La deducción prevista en el punto 2.1 del artículo 110-11 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

6.2 La deducción prevista en el punto 2.2 del artículo 110-11 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

7\. Deducción de la cuota íntegra autonómica del impuesto por gastos de guardería de hijos menores de 3 años.

Los límites establecidos en el artículo 110-17 de este texto refundido se incrementarán un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

8\. Deducción de la cuota íntegra autonómica del impuesto por residencia en determinados municipios.

Los contribuyentes a los que se refiere el último párrafo del apartado 2 del artículo 160-1 de este texto refundido podrán deducir 600 euros de la cuota íntegra autonómica del impuesto si la suma de su base liquidable general y de la base liquidable del ahorro es inferior a 35.000 euros en declaraciones individuales, e inferior a 50.000 euros en declaraciones conjuntas, siempre que la base imponible del ahorro, sea cual sea la modalidad de declaración, no supere los 4.000 euros. En el supuesto de tributación conjunta, la cuantía de la deducción será aplicable por cada uno de los contribuyentes que cumpla los requisitos establecidos.

9\. Las medidas contenidas en este artículo serán de aplicación desde el 1 de enero de 2023.




Del artículo se usa solo el apartado 3, que es el que concierne a la deducción de este módulo; los
demás apartados incrementan o fijan las cuantías de otras deducciones de la comunidad y se
transcriben porque el precepto entra completo en el texto fijado del ticket. El apartado 9 fecha las
medidas el 1 de enero de 2023, anterior al período impositivo de 2026.
