> Module LaRioja_childcare_deductions
> Using Fiscal_types

# W2-LR-06 — Deducciones por hijos de 0 a 3 años: escuelas infantiles en pequeños municipios, 100 euros mensuales y escuelas infantiles de cualquier municipio (art. 32.3, 32.5 y 32.6)

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md`
(`BOE-A-2017-13750`, commit `6342b51e829deabc0e0147bf848b84ec08e7c152`, fijado en
`sources/MANIFEST.json`): Ley 10/2017, de 27 de octubre, por la que se consolidan las disposiciones
legales de la Comunidad Autónoma de La Rioja en materia de impuestos propios y tributos cedidos. Se
copian los tres bloques fijados por el Planner para este ticket y no se transcribe ninguna nota
`<small>` de consolidación de estos apartados.

Los tres *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-06`, artículos La Rioja 32.3, 32.5 y 32.6; huella
`ddabfa9945cebd26e63e29bd9bee6c27fcc58295827d5d3893f65471a569636e`) y se reproducen aquí completos
y sin cambios:

```catala-metadata
declaration structure LaRiojaChildcareExpense:
  # Art. 32.3 y 32.6: «La base de esta deducción tendrá como límite para cada hijo el importe
  # total del gasto efectivo no subvencionado satisfecho en el ejercicio a la escuela o centro de
  # educación infantil»: cantidad ya acotada, no subvencionada y sin rendimientos en especie
  # exentos del art. 42.3.b) o d) LIRPF.
  data deductible_childcare_expenses content money

declaration structure LaRiojaUnderThreeChildMonths:
  # Art. 32.5: «el último día de cada mes deberán concurrir estas dos circunstancias: residir en
  # uno de los municipios mencionados y tener un hijo de 0 a 3 años con derecho a mínimo por
  # descendientes». Meses del período en que se cumplen ambas. Precondición: de 0 a 12.
  data qualifying_months content integer

declaration scope LaRiojaSmallMunicipalityChildcareDeduction:
  # Art. 32.3: «podrán deducir un 30 % de las cantidades abonadas en escuelas infantiles, centros
  # de educación infantil o personal contratado para el cuidado de hijos de 0 a 3 años, con el
  # límite máximo de 600 euros por menor».
  input children content list of LaRiojaChildcareExpense
  # «En caso de declaraciones individuales, el importe de las cantidades abonadas y el límite
  # máximo a deducir se prorratearán por partes iguales entre los progenitores con derecho a su
  # aplicación». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  # Art. 32.3, último párrafo: «Solo podrán aplicarse esta deducción los contribuyentes cuya base
  # liquidable general ... no exceda de 18.030 euros en tributación individual o de 30.050 euros
  # en tributación conjunta, siempre que la base liquidable del ahorro ... no supere los 1.800
  # euros» (W2-LR-03).
  input income_limit_met content boolean
  # Un importe por menor en `decimal`, con el suelo en $0 y un único redondeo por sumando.
  internal child_amounts content list of decimal
  output small_municipality_childcare_deduction content money

declaration scope LaRiojaUnderThreeMonthlyDeduction:
  # Art. 32.5: «podrán deducir 100 euros mensuales por cada hijo de 0 a 3 años».
  input children content list of LaRiojaUnderThreeChildMonths
  # «En el caso de presentación de declaraciones individuales, el importe de 100 euros mensuales
  # se prorrateará por partes iguales entre los progenitores que cumplan los requisitos para
  # tener derecho a ello». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal child_amounts content list of decimal
  output under_three_monthly_deduction content money

declaration scope LaRiojaChildcareDeduction:
  # Art. 32.6: «podrán deducir un 20 % de los gastos de escolarización no subvencionados por cada
  # hijo de 0 a 3 años matriculado en una escuela o centro de educación infantil de cualquier
  # municipio de La Rioja, con el límite máximo de 600 euros por hijo».
  input children content list of LaRiojaChildcareExpense
  # «En el caso de progenitores con derecho a deducción por el mismo descendiente y que presenten
  # declaraciones individuales, el importe se prorrateará por partes iguales entre ambos».
  # Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  # Art. 32.6, párrafo quinto: el mismo límite de base liquidable de la letra común (W2-LR-03).
  input income_limit_met content boolean
  internal child_amounts content list of decimal
  output childcare_deduction content money
```

## Decisiones de modelado

1. **El tope de 600 euros es por menor y se aplica antes de sumar** (art. 32.3 y 32.6). La lista de
   hijos entra con un elemento por menor y cada uno agota su propio tope: dos menores con gastos de
   3.000,00 euros deducen 600,00 cada uno y no 600,00 entre los dos.
2. **El prorrateo «por partes iguales» divide a la vez el importe y el límite** (art. 32.3, párrafo
   segundo, y art. 32.6, párrafo sexto). No hace falta una regla aparte: para un divisor positivo,
   `min(600,00; porcentaje × gasto) ÷ n` es idéntico a `min(600,00 ÷ n; porcentaje × gasto ÷ n)`, así
   que la fracción multiplica al mínimo ya formado y el orden de las dos operaciones no cambia el
   resultado. El número de progenitores con derecho lo aporta el llamador, que es quien sabe si el
   otro progenitor puede aplicar el mínimo por descendientes.
3. **Un solo redondeo por declaración y por sumando** (ADR 003 §3.d.1). Cada cuantía por menor se
   arrastra en `decimal` y la suma se convierte a `money` una sola vez: no hay dos productos ni dos
   divisiones encadenados sobre `money`.
4. **Suelo en `$0` en cada sumando y en la salida** (ADR 003 §4.1). Un gasto o un número de meses
   negativo es un dato fuera de dominio del llamador y no puede restar de la deducción de otro hijo
   ni convertir la deducción en un aumento de la cuota diferencial.
5. **Divisores a salvo de cero** (ADR 003 §3.e.2 y §4.4). `taxpayers_sharing_deduction` es una
   precondición «>= 1» de la spec congelada; el `Integer.max of (…, 1)` la blinda por si el llamador
   la incumple, y deja el importe entero en el contribuyente en lugar de llevar el cero al
   denominador.
6. **La deducción mensual del art. 32.5 no se anualiza ni lleva límite de renta.** Son 100 euros al
   mes por hijo y el importe se multiplica por los meses computables, sin dividir por 12; el
   apartado 5 no incluye el límite de base liquidable que sí llevan los apartados 3 y 6, así que su
   *scope* no consume `income_limit_met`.
7. **La frontera de los tres años la resuelve el llamador y el módulo la documenta.** El art. 32.5
   exige que el último día de cada mes concurran la residencia en el municipio y un hijo «de 0 a 3
   años» con derecho a mínimo por descendientes: `qualifying_months` llega ya depurado (de 0 a 12) y
   un hijo que cumple los tres años justo en la fecha de devengo deja fuera ese último mes —el
   Manual de Renta 2025 precisa que «en caso de fallecimiento del hijo o del progenitor, la deducción
   no resulta aplicable por el mes en el que haya tenido lugar el fallecimiento», y el mismo criterio
   de último día de mes rige para la edad—. El art. 32.6 recibe además el gasto depurado conforme a
   la regla del Manual para el hijo que cumple tres años durante el ejercicio. Consecuencia de esta
   decisión: **la frontera de los tres años no es ejercitable dentro del módulo** y ningún `#[test]`
   de este ticket la prueba; los casos `Test_W2LR06_325_Tres_Anos_*` fijan la consecuencia sobre
   `qualifying_months` (12, 11 y 5 meses) y las fechas de nacimiento que los acompañan son
   documentales, porque `qualifying_months` llega ya contado. `scripts/check_boundaries.py` da la
   clase `boundary_dates` por cubierta con cualquier fecha literal del fichero, de modo que su verde
   no acredita nada sobre esta frontera. Hacerla efectiva exige una entrada de fecha en la
   `catala-metadata` —fecha de nacimiento del hijo y fecha de devengo, con
   `Fiscal_types.CompletedAge`—, que es cambio de espec del Planner y no del Coder; el ticket queda
   `pendiente` por esta razón.
8. **El art. 32.3 y el art. 32.6 son compatibles** (ADR 006 §13). Recaen sobre los mismos gastos y
   ninguno declara la incompatibilidad, así que cada uno conserva su porcentaje y su tope y el
   llamador entrega las mismas cantidades a los dos *scope*; no hay reparto ni elección entre ellos.

## Artículo 32.3. Deducción del 30 % de los gastos en escuelas infantiles, centros de educación infantil o personal contratado para el cuidado de hijos de 0 a 3 años en pequeños municipios.

3\. Deducción del 30% de los gastos en escuelas infantiles, centros de educación infantil o personal contratado para el cuidado de hijos de 0 a 3 años, aplicable a contribuyentes que fijen su residencia habitual en pequeños municipios de La Rioja dentro del periodo impositivo, con el límite máximo de 600 euros por menor.

Los contribuyentes que dentro del periodo impositivo fijen su residencia habitual en uno de los pequeños municipios de La Rioja detallados en el anexo I a esta ley, y mantengan su residencia en el mismo a fecha de devengo del impuesto, podrán deducir un 30% de las cantidades abonadas en escuelas infantiles, centros de educación infantil o personal contratado para el cuidado de hijos de 0 a 3 años, con el límite máximo de 600 euros por menor. En caso de declaraciones individuales, el importe de las cantidades abonadas y el límite máximo a deducir se prorratearán por partes iguales entre los progenitores con derecho a su aplicación.

Para tener derecho a esta deducción, el o los progenitores deberán ejercer una actividad laboral, por cuenta propia o ajena, fuera del domicilio familiar, al menos durante el periodo en el que el menor se encuentre escolarizado o contratado el personal destinado a su cuidado. Además de ello, a fecha de devengo del impuesto deberán convivir con el menor y tener derecho al mínimo por descendientes regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas.

El menor deberá estar matriculado en una escuela o centro infantil de La Rioja, al menos la mitad de la jornada establecida, o bien deberá acreditarse la existencia de una persona con contrato laboral y alta en Seguridad Social en el epígrafe correspondiente a 'Empleados del hogar-Cuidador de familias' o similar para el cuidado de los menores.

Solo podrán aplicarse esta deducción los contribuyentes cuya base liquidable general sometida a tributación, definida en el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro sometida a tributación, definida en el artículo 50 antes mencionado, no supere los 1.800 euros.

A estos efectos se entenderán por gastos las cantidades satisfechas a escuelas o centros de educación infantil por la preinscripción y matrícula de dichos menores, la asistencia, en horario general y ampliado, y la alimentación, siempre que no tuvieran la consideración de rendimientos del trabajo en especie exentos por aplicación de lo dispuesto en las letras b) o d) del apartado 3 del artículo 42 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas.

La base de esta deducción tendrá como límite para cada hijo el importe total del gasto efectivo no subvencionado satisfecho en el ejercicio a la escuela o centro de educación infantil.

El apartado fija el 30 por 100 de las cantidades abonadas con el tope de 600,00 euros por menor y el
prorrateo por partes iguales entre los progenitores con derecho; el último párrafo remite al límite
de base liquidable que resuelve W2-LR-03 y el penúltimo y el último acotan la base al gasto efectivo
no subvencionado, que llega ya cuantificado en `deductible_childcare_expenses`.

```catala
scope LaRiojaSmallMunicipalityChildcareDeduction:
  # Art. 32.3: «podrán deducir un 30% de las cantidades abonadas en escuelas infantiles, centros de
  # educación infantil o personal contratado para el cuidado de hijos de 0 a 3 años, con el límite
  # máximo de 600 euros por menor». La cadena se lleva en `decimal` y la declaración se convierte a
  # `money` una sola vez sobre la suma, con un único redondeo (ADR 003 §3.d.1). El tope es por menor
  # y el prorrateo del párrafo segundo divide el mínimo ya formado —la fracción alcanza a la vez a las
  # cantidades abonadas y al límite máximo, que son el mismo cociente— (decisión 2). El divisor se
  # acota a 1 porque es una precondición «>= 1» del llamador (ADR 003 §3.e.2 y §4.4) y un gasto
  # negativo está fuera de contrato, así que el sumando se acota en cero (ADR 003 §4.1).
  definition child_amounts equals
    map each child among children to
      (Decimal.max of 0.00,
        ((Decimal.min of 600.00, (30% * (decimal of child.deductible_childcare_expenses)))
         / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))

  # Art. 32.3, párrafo quinto: «Solo podrán aplicarse esta deducción los contribuyentes cuya base
  # liquidable general sometida a tributación ... no exceda de 18.030 euros en tributación individual
  # o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro ... no
  # supere los 1.800 euros», que resuelve W2-LR-03. Es la regla general del `scope` y el derecho
  # entra como su única `exception`, con condición positiva (AGENTS.md §1.2).
  label no_right_to_small_municipality_childcare_deduction_art_32_3
  definition small_municipality_childcare_deduction equals $0

  # Art. 32.3: la suma de las cuantías por menor, ya en `decimal`, se convierte a `money` una sola vez
  # y se acota en `$0` porque una deducción en cuota no es negativa (ADR 003 §3.d.1 y §4.1). Una
  # lista vacía de menores da cero sin una regla aparte.
  label small_municipality_childcare_deduction_art_32_3
  exception no_right_to_small_municipality_childcare_deduction_art_32_3
  definition small_municipality_childcare_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0, ($1.00 * (Decimal.sum of child_amounts))
```

## Artículo 32.5. Deducción de 100 euros mensuales por cada hijo de 0 a 3 años en pequeños municipios.

5\. Deducción de 100 euros mensuales por cada hijo de 0 a 3 años para aquellos contribuyentes que tengan su residencia habitual o trasladen la misma a pequeños municipios en el periodo impositivo, siempre que dicha residencia se mantenga durante un plazo de al menos 3 años consecutivos.

Los contribuyentes que dentro del periodo impositivo tengan su residencia habitual o la trasladen a uno de los pequeños municipios de La Rioja detallados en el anexo I a esta ley, y mantengan su residencia en el mismo durante al menos 3 años consecutivos, podrán deducir 100 euros mensuales por cada hijo de 0 a 3 años.

Para tener derecho a esta deducción, el o los progenitores deberán residir o trasladar su residencia dentro del periodo impositivo a estos municipios y mantener la misma durante un plazo continuado de al menos 3 años, contados desde el mes en que se inicie el derecho a la deducción. No se perderá el derecho a la deducción cuando, a pesar de no haber transcurrido dicho plazo, se produzca el fallecimiento del contribuyente o concurran circunstancias que necesariamente exijan el cambio de residencia, tales como separación matrimonial, traslado laboral, obtención de primer empleo o de empleo más ventajoso u otras análogas.

La deducción será de 100 euros al mes por cada hijo de 0 a 3 años, siempre que el contribuyente tuviera derecho al mínimo por descendientes regulado en la normativa del impuesto sobre la renta de las personas físicas. Para aplicar la presente deducción, el último día de cada mes deberán concurrir estas dos circunstancias: residir en uno de los municipios mencionados y tener un hijo de 0 a 3 años con derecho a mínimo por descendientes. En el caso de presentación de declaraciones individuales, el importe de 100 euros mensuales se prorrateará por partes iguales entre los progenitores que cumplan los requisitos para tener derecho a ello.

El incumplimiento de los requisitos mencionados y la no permanencia en el municipio de residencia durante el plazo establecido, excepto en los supuestos fijados en el segundo párrafo de este apartado 5, obligarán al contribuyente a devolver las deducciones indebidamente practicadas más los correspondientes intereses de demora, mediante regularización en la declaración del impuesto sobre la renta de las personas físicas del año en que se produzca el incumplimiento.

El apartado fija 100 euros al mes por cada hijo de 0 a 3 años, cuenta los meses por el último día de
cada uno —residencia en el municipio y derecho al mínimo por descendientes—, prorratea el importe
entre los progenitores que cumplen los requisitos y reserva el cuarto párrafo para la devolución de
lo indebidamente practicado, que no altera el cálculo del ejercicio. No lleva límite de base
liquidable (decisión 6).

```catala
scope LaRiojaUnderThreeMonthlyDeduction:
  # Art. 32.5: «La deducción será de 100 euros al mes por cada hijo de 0 a 3 años». La cuantía es
  # mensual y no se anualiza: se multiplica por los meses computables que entrega el llamador en
  # `qualifying_months` (de 0 a 12, uno por cada último día de mes en que concurren las dos
  # circunstancias del párrafo cuarto) y se prorratea «por partes iguales» entre los progenitores que
  # cumplen los requisitos, en `decimal` hasta la conversión única a `money` (ADR 003 §3.d.1). El
  # divisor se acota a 1 (ADR 003 §3.e.2 y §4.4) y un número de meses negativo queda fuera de la
  # precondición de la spec, así que el sumando se acota en cero (ADR 003 §4.1).
  definition child_amounts equals
    map each child among children to
      (Decimal.max of 0.00,
        ((100.00 * (decimal of child.qualifying_months))
         / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))

  # Art. 32.5: la deducción mensual no depende de la renta —el apartado no incluye el límite de base
  # liquidable de los apartados 3 y 6—, así que el `scope` no tiene condición y la salida es la suma
  # de las cuantías por hijo, convertida a `money` una sola vez y acotada en `$0` (ADR 003 §3.d.1 y
  # §4.1). Una lista vacía de hijos da cero sin una regla aparte.
  definition under_three_monthly_deduction equals
    Money.max of $0, ($1.00 * (Decimal.sum of child_amounts))
```

## Artículo 32.6. Deducción por cada hijo de 0 a 3 años del 20 % de los gastos en escuelas infantiles o centros de educación infantil de cualquier municipio de La Rioja.

6\. Deducción por cada hijo de 0 a 3 años del 20% de los gastos en escuelas infantiles o centros de educación infantil de cualquier municipio de La Rioja, con el límite máximo de 600 euros por menor.

Los contribuyentes con residencia habitual en La Rioja podrán deducir un 20% de los gastos de escolarización no subvencionados por cada hijo de 0 a 3 años matriculado en una escuela o centro de educación infantil de cualquier municipio de La Rioja, con el límite máximo de 600 euros por hijo. Para ello, a fecha de devengo del impuesto, deberán convivir con el menor y tener derecho al mínimo por descendientes regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas.

A estos efectos se entenderán por gastos de escolarización las cantidades satisfechas a escuelas o centros de educación infantil por la preinscripción y matrícula de dichos menores, la asistencia, en horario general y ampliado, y la alimentación, siempre que no estuvieran subvencionados y no tuvieran la consideración de rendimientos del trabajo en especie exentos por aplicación de lo dispuesto en las letras b) o d) del apartado 3 del artículo 42 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas.

La base de esta deducción tendrá como límite para cada hijo el importe total del gasto efectivo no subvencionado satisfecho en el ejercicio a la escuela o centro de educación infantil.

Solo podrán aplicarse esta deducción los contribuyentes cuya base liquidable general sometida a tributación, definida en el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro sometida a tributación, definida en el artículo 50 antes mencionado, no supere los 1.800 euros.

En el caso de progenitores con derecho a deducción por el mismo descendiente y que presenten declaraciones individuales, el importe se prorrateará por partes iguales entre ambos.

El apartado fija el 20 por 100 de los gastos de escolarización no subvencionados, con el tope de
600,00 euros por hijo, el límite de base liquidable de los apartados 3 y 6 y el prorrateo por partes
iguales entre los progenitores con derecho a la deducción por el mismo descendiente que presenten
declaraciones individuales.

```catala
scope LaRiojaChildcareDeduction:
  # Art. 32.6: «podrán deducir un 20% de los gastos de escolarización no subvencionados por cada hijo
  # de 0 a 3 años matriculado en una escuela o centro de educación infantil de cualquier municipio de
  # La Rioja, con el límite máximo de 600 euros por hijo». Mismo esquema que el art. 32.3 con el
  # porcentaje y el municipio cambiados, y con el prorrateo del último párrafo sobre el mínimo ya
  # formado (decisión 2): la cadena va en `decimal` y se convierte a `money` una sola vez sobre la
  # suma (ADR 003 §3.d.1); el divisor se acota a 1 (ADR 003 §3.e.2 y §4.4) y el sumando en cero
  # (ADR 003 §4.1). El gasto llega depurado —no subvencionado y sin rendimientos en especie exentos
  # del art. 42.3.b) y d) LIRPF— y limitado al gasto efectivo del ejercicio.
  definition child_amounts equals
    map each child among children to
      (Decimal.max of 0.00,
        ((Decimal.min of 600.00, (20% * (decimal of child.deductible_childcare_expenses)))
         / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))

  # Art. 32.6, párrafo quinto: el mismo límite de base liquidable que el art. 32.3 —18.030 euros en
  # individual, 30.050 en conjunta y 1.800 de base del ahorro—, que resuelve W2-LR-03. Es la regla
  # general del `scope` y el derecho entra como su única `exception`, con condición positiva
  # (AGENTS.md §1.2).
  label no_right_to_childcare_deduction_art_32_6
  definition childcare_deduction equals $0

  # Art. 32.6: la suma de las cuantías por hijo, ya en `decimal`, se convierte a `money` una sola vez
  # y se acota en `$0` porque una deducción en cuota no es negativa (ADR 003 §3.d.1 y §4.1). Una
  # lista vacía de hijos da cero sin una regla aparte.
  label childcare_deduction_art_32_6
  exception no_right_to_childcare_deduction_art_32_6
  definition childcare_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0, ($1.00 * (Decimal.sum of child_amounts))
```
