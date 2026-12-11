> Module CastileAndLeon_birth_and_adoption_deductions
> Using Fiscal_types

# Decreto Legislativo 1/2013 (Castilla y León) — Artículo 4, apartados 1 a 3. Deducción por nacimiento o adopción de hijos

Una deducción de cuantía fija que se cobra una vez por cada hijo nacido o adoptado en el período
impositivo que genere derecho al mínimo por descendientes, con tres importes según el ordinal del
recién llegado, tres importes más altos si el contribuyente reside en un municipio pequeño, y el
doble de cualquiera de ellos cuando el hijo tiene reconocido un grado de discapacidad del 33 % o
superior. El artículo 10 completa el presupuesto con el cómputo del ordinal, el reparto entre los
progenitores con derecho y la incompatibilidad con las ayudas de la Junta.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(`BOCL-h-2013-90254`, commit `fc8b325b6bc25f43f1be19f97fd7af0dec512274`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2013, de 12 de septiembre, por el que se aprueba el
texto refundido de las disposiciones legales de la Comunidad de Castilla y León en materia de
tributos propios y cedidos. Se copian los apartados 1 a 3 del artículo 4 (líneas 220 a 242) y del
artículo 10 la letra a) de su apartado 3 (línea 500), la letra b) de su apartado 2 (línea 480) y la
letra c) de su apartado 3 (línea 504). El fichero está consolidado con última actualización de
2024-05-15 y ninguno de esos apartados tiene redacción con efectos 1 de enero de 2027; las notas
`<small>` del artículo 3 no alcanzan al artículo 4, que se arrastra sin enmiendas.

## Artículo 4. Deducciones por nacimiento o adopción.

### Apartado 1. Nacimiento o adopción.

1\. Nacimiento o adopción:

Los contribuyentes podrán deducirse por cada hijo nacido o adoptado durante el periodo impositivo que genere el derecho a la aplicación del mínimo por descendiente las siguientes cantidades, con carácter general:

– 1.010 euros si se trata del primer hijo.

– 1.475 euros si se trata del segundo hijo.

– 2.351 euros si se trata del tercer hijo o sucesivos.

El ordinal del hijo es lo único que decide el tramo: 1.010 euros el primero, 1.475 el segundo y 2.351
del tercero en adelante, sin techo para los siguientes. El ordinal no lo cuenta este módulo, porque
para contarlo hay que depurar antes qué hijos generan el mínimo por descendientes; llega resuelto en
`birth_order` (art. 10.2.b)). Un ordinal menor que uno está fuera de la precondición del contrato y no
devenga cuantía.

### Apartado 2. Nacimiento o adopción en el medio rural.

2\. Nacimiento o adopción en el medio rural:

Los contribuyentes residentes en municipios o entidades locales menores cuya población no exceda de 5.000 habitantes podrán deducirse por cada hijo nacido o adoptado durante el periodo impositivo que genere el derecho a la aplicación del mínimo por descendiente las siguientes cantidades:

– 1.420 euros si se trata del primer hijo.

– 2.070 euros si se trata del segundo hijo.

– 3.300 euros si se trata del tercer hijo o sucesivos.

Idéntica estructura, con dos diferencias: exige residencia en un municipio o entidad local menor de
hasta 5.000 habitantes y sube los tres importes a 1.420, 2.070 y 3.300 euros. «No exceda de 5.000
habitantes» se traduce a `municipality_population <= 5000` —los 5.000 exactos son medio rural— (ADR
003 §1.1), y la cifra de población entra como dato del llamador, que la toma del padrón. Una población
negativa es imposible y no tiene escala propia: la cuantía del hijo se queda en el suelo de cero en
lugar de caer en la escala general como si el municipio excediera del umbral.

### Apartado 3. Nacimiento o adopción con discapacidad.

3\. Nacimiento o adopción con discapacidad:

Las cantidades que resulten de los apartados anteriores se duplicarán en caso de que el nacido o adoptado tenga reconocido un grado de discapacidad igual o superior al 33 %. Si el reconocimiento de la discapacidad fuera realizado con posterioridad al período impositivo correspondiente al nacimiento o adopción y antes de que el menor cumpla cinco años, la deducción se practicará por los mismos importes establecidos en los apartados anteriores en el período impositivo en que se realice dicho reconocimiento.

El primer párrafo dobla la cuantía del apartado que corresponda —general o rural— cuando el hijo
tiene reconocido un grado del 33 % o superior. En la enumeración `Fiscal_types.DisabilityLevel` eso
son los constructores `Between33And65` y `AtLeast65`; el grado inferior al umbral llega como `None` y
no dobla nada.

El segundo párrafo traslada la deducción al período en que se produce el reconocimiento cuando este es
posterior al del nacimiento o adopción y el menor aún no ha cumplido cinco años. Ni la estructura ni
el contrato congelados llevan fecha de nacimiento ni fecha de reconocimiento, así que esa ventana la
resuelve el llamador: incluye al hijo en `born_or_adopted_children` con su `disability_level` ya
reconocido y su `birth_order`, y aquí se aplica el doble sobre la cuantía que el ordinal determine.

## Artículo 10. Normas comunes en la aplicación de las deducciones.

### Apartado 2, letra b). Cómputo del número de orden.

b) A los efectos de determinar el número de orden del hijo nacido o adoptado se tendrá en cuenta al hijo nacido o adoptado y a los restantes hijos, de cualquiera de los progenitores, que convivan con el contribuyente en la fecha de devengo del impuesto, computándose a estos efectos tanto los que lo sean por naturaleza como por adopción.

El ordinal que llega en `birth_order` ya incorpora a los restantes hijos de cualquiera de los
progenitores que convivan con el contribuyente a la fecha de devengo, sean por naturaleza o por
adopción. El módulo no reconstruye ese cómputo: recibe la posición y la aplica.

### Apartado 3, letra a). Prorrateo entre los contribuyentes con derecho.

a) Cuando exista más de un contribuyente con derecho a practicar las deducciones establecidas en los artículos 3 a 5, ambos incluidos, el importe de las mismas se prorrateará en la declaración de cada uno de ellos.

El importe se reparte entre los contribuyentes con derecho en la declaración de cada uno. El reparto
es por partes iguales, de modo que la cuota de cada declarante es uno entre el número de ellos; el
número es una precondición del llamador (al menos uno) y el divisor se acota a uno para que un cero
fuera de contrato no llegue al denominador (ADR 003 §4.4).

### Apartado 3, letra c). Incompatibilidad con las ayudas de la Junta.

c) Las deducciones autonómicas reguladas en los artículos 4 y 5 son incompatibles con la percepción de ayudas y prestaciones públicas otorgadas por la Junta de Castilla y León de análoga naturaleza por causa de nacimiento o adopción, por cuidado de hijos menores o por conciliación. En el supuesto de que se hubiera optado por solicitar las mencionadas ayudas y prestaciones públicas otorgadas por la Junta de Castilla y León y se hubieran concedido, no se tendrá derecho a la aplicación de estas deducciones.

La incompatibilidad se determina por cada hijo: si por ese nacimiento o adopción se pidió el Bono
Nacimiento de la Junta de Castilla y León y se concedió, ese hijo no devenga cuantía, y los demás
hijos del mismo contribuyente no se ven afectados. El hecho entra resuelto en
`public_birth_aid_received`.

## Decisiones de modelado

1. **Una sola entrada por hijo, con su ordinal y su grado.** La estructura congelada
   `CastileAndLeonNewChild` reúne los cuatro hechos que el artículo 4 necesita por cada nacido o
   adoptado: el ordinal (art. 10.2.b)), el grado de discapacidad (art. 4.3), el fallecimiento antes del
   devengo y la ayuda pública percibida por ese hijo (art. 10.3.c)).
2. **La escala rural la decide la población, no el llamador.** `rural_municipality` se calcula con el
   umbral de 5.000 habitantes del apartado 2 en lugar de recibir un booleano, para que el único dato
   que entra sea la cifra de población y no una calificación previa. Una cifra negativa, imposible en
   el padrón, no devenga cuantía: no se le inventa la escala general ni la rural.
3. **El hijo fallecido antes del devengo no ocupa ordinal pero devenga 1.010 euros.** Es el contrato
   documentado por el Planner con el Manual de Renta 2025: la cuantía es la del primer hijo con
   carácter general, con independencia del ordinal que el hijo tendría si hubiera vivido, y no se
   duplica por discapacidad porque el importe que la regla fija es ese y no «las cantidades del
   apartado anterior».
4. **La incompatibilidad del art. 10.3.c) anula la cuantía de ese hijo, no la deducción entera.** Se
   resuelve dentro del cálculo por hijo, sin `Conflict`: no hay dos reglas que se contradigan, sino un
   presupuesto de hecho que el artículo excluye para ese nacimiento.
5. **El prorrateo se compone en `decimal` y se redondea una sola vez (ADR 003 §3.d.1).** La suma de
   las cuantías por hijo es exacta en `money` —son importes legales con dos decimales— y el reparto
   entre declarantes se aplica en `decimal` con una única conversión a `money` al final, de modo que la
   cadena nunca redondea dos veces la misma magnitud.
6. **Suelo en cero por hijo (ADR 003 §4.1).** Cada sumando se acota en cero por separado antes de
   sumarse, y la salida del `scope` también.
7. **La salida por hijo es la que consume el ticket de los partos múltiples.** El art. 4.4.a) y b) de
   W2-CL-05 se calculan sobre «la cantidad que corresponda por aplicación de alguno de los apartados
   anteriores», así que `birth_or_adoption_deduction_per_child` publica el importe de cada hijo antes
   del prorrateo del art. 10.3.a) y en el mismo orden en que llega la lista.
8. **La ventana de cinco años del art. 4.3, párrafo segundo, es del llamador.** La estructura congelada
   no lleva fechas de nacimiento ni de reconocimiento, y el módulo no puede deducir la edad del menor;
   el contrato documenta que el hijo de un período anterior cuyo grado se reconoce en este entra en la
   lista con el grado ya reconocido.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner para `docs/wave2_backlog/castilla_y_leon.json` (ticket
`W2-CL-04`, huella `7c27a027a778b5699dcbd7e92211eaab74d7e1069fb94f7942df0a011f996410`) se reproduce
aquí completa y sin cambios:

```catala-metadata
declaration structure CastileAndLeonNewChild:
  # Art. 10.2.b): número de orden del hijo nacido o adoptado, computando los restantes hijos
  # de cualquiera de los progenitores que convivan con el contribuyente a la fecha de
  # devengo. Un hijo fallecido antes del devengo no se computa (Manual de Renta 2025, «Por
  # nacimiento o adopción de hijos»).
  data birth_order content integer
  # Art. 4.3: grado de discapacidad igual o superior al 33 % del nacido o adoptado. La lista
  # incluye también al hijo de un período anterior cuyo grado de discapacidad se reconozca en
  # este período antes de que cumpla cinco años (art. 4.3, párrafo segundo).
  data disability_level content Fiscal_types.DisabilityLevel
  # Manual de Renta 2025: si el hijo nacido en el período fallece antes de la fecha de
  # devengo, no se computa a efectos de número de orden pero da derecho a 1.010 euros.
  data died_before_accrual_date content boolean
  # Art. 10.3.c): si se optó por el Bono Nacimiento de la Junta de Castilla y León y se
  # concedió, no hay derecho a la deducción por ese hijo (Manual de Renta 2025: la
  # incompatibilidad se determina «por cada hijo por quien se perciba»).
  data public_birth_aid_received content boolean

declaration scope CastileAndLeonBirthOrAdoptionDeduction:
  # Art. 4.1: 1.010 euros por el primer hijo, 1.475 por el segundo y 2.351 por el tercero y
  # sucesivos, por cada hijo nacido o adoptado en el período impositivo que genere el derecho
  # a la aplicación del mínimo por descendiente.
  input born_or_adopted_children content list of CastileAndLeonNewChild
  # Art. 4.2: en municipios o entidades locales menores cuya población no exceda de 5.000
  # habitantes, 1.420, 2.070 y 3.300 euros según el orden del hijo.
  input municipality_population content integer
  # Art. 10.3.a): cuando ambos progenitores o adoptantes tengan derecho, el importe se
  # prorratea por partes iguales en la declaración de cada uno.
  input taxpayers_sharing_deduction content integer
  internal rural_municipality content boolean
  internal child_amounts content list of money
  internal total_amount content money
  # Art. 4.1 a 4.3, por hijo y antes del prorrateo del art. 10.3.a): el art. 4.4.a) y b) se
  # calculan sobre «la cantidad que corresponda por aplicación de alguno de los apartados
  # anteriores», y esta salida es la que consume el ticket de los partos múltiples.
  output birth_or_adoption_deduction_per_child content list of money
  internal sharing_share content decimal
  output birth_or_adoption_deduction content money
```

```catala
scope CastileAndLeonBirthOrAdoptionDeduction:
  # Art. 4.2: «cuya población no exceda de 5.000 habitantes». «No exceda» es `<=` (ADR 003 §1.1):
  # 5.000 habitantes exactos son medio rural, y una cifra negativa —imposible en el padrón— queda
  # fuera de la condición y no alcanza la escala rural.
  definition rural_municipality equals
    municipality_population >= 0 and municipality_population <= 5000

  # Art. 4.1 a 4.3 y ADR 003 §3.d.1: la cuantía de cada hijo se compone en `decimal` —escala del
  # ordinal, duplicación del art. 4.3 y suelo en cero— y se convierte a `money` una sola vez, así que
  # no hay dos productos ni dos divisiones encadenados sobre `money`.
  #   - Art. 10.3.c): «En el supuesto de que se hubiera optado por solicitar las mencionadas ayudas y
  #     prestaciones públicas otorgadas por la Junta de Castilla y León y se hubieran concedido, no se
  #     tendrá derecho a la aplicación de estas deducciones». La incompatibilidad se resuelve por cada
  #     hijo por quien se percibe, tal como documenta el contrato de `public_birth_aid_received`.
  #   - Manual de Renta 2025: el hijo nacido en el período que fallece antes de la fecha de devengo no
  #     se computa a efectos de número de orden pero da derecho a 1.010 euros, que es la cuantía del
  #     primer hijo con carácter general (art. 4.1).
  #   - Art. 4.3: «Las cantidades que resulten de los apartados anteriores se duplicarán en caso de que
  #     el nacido o adoptado tenga reconocido un grado de discapacidad igual o superior al 33 %». En
  #     `Fiscal_types.DisabilityLevel` el umbral son `Between33And65` y `AtLeast65`.
  #   - Una población negativa es imposible en el padrón y el precepto no regula ese supuesto: no se
  #     inventa una escala para ese dato y la cuantía se queda en el suelo `$0` (ADR 003 §4.1), sin
  #     caer en la escala general como si el municipio excediera de 5.000 habitantes.
  definition child_amounts equals
    map each child among born_or_adopted_children to
      let amount_in_euros equals
        (if child.public_birth_aid_received then 0.0
         else if child.died_before_accrual_date then 1010.0
         else if municipality_population < 0 then 0.0
         else
           ((if rural_municipality then
               (if child.birth_order >= 3 then 3300.0
                else if child.birth_order = 2 then 2070.0
                else if child.birth_order = 1 then 1420.0
                else 0.0)
             else
               (if child.birth_order >= 3 then 2351.0
                else if child.birth_order = 2 then 1475.0
                else if child.birth_order = 1 then 1010.0
                else 0.0))
            * (if child.disability_level = Between33And65 or child.disability_level = AtLeast65
               then 2.0 else 1.0))) in
      $1.00 * (Decimal.max of 0.0, amount_in_euros)

  # Art. 4.1 a 4.3: la suma de las cuantías por hijo. `Money.sum` sobre una lista vacía es cero, que
  # es el resultado cuando no hay ningún nacimiento o adopción en el período.
  definition total_amount equals
    Money.sum of child_amounts

  # Art. 4.1 a 4.3, por hijo y antes del prorrateo del art. 10.3.a): es la cuantía que consume el
  # art. 4.4.a) y b) (salida de W2-CL-05), y se publica en el orden en que llega la lista.
  definition birth_or_adoption_deduction_per_child equals
    child_amounts

  # Art. 10.3.a) y ADR 003 §3.e.2: el reparto es por partes iguales y la fracción se acota en [0, 1];
  # el divisor se acota en uno para que un cero fuera de contrato no llegue al denominador
  # (ADR 003 §4.4).
  definition sharing_share equals
    Decimal.min of 1.0, (Decimal.max of 0.0,
      (1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))

  # Art. 10.3.a) y ADR 003 §3.d.1: la suma de las cuantías por hijo se multiplica por la fracción de
  # cada declarante en `decimal` y se convierte a `money` una sola vez. El suelo en cero cubre una
  # entrada fuera de dominio y la naturaleza de minoración de la deducción (ADR 003 §4.1).
  definition birth_or_adoption_deduction equals
    $1.00 * (Decimal.max of 0.0, ((decimal of total_amount) * sharing_share))
```
