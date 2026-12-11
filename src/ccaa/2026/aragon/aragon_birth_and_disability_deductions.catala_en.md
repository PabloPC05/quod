> Module Aragon_birth_and_disability_deductions
> Using Fiscal_types

# Decreto Legislativo 1/2005 (Aragón) — Artículos 110-2 y 110-3: deducciones por nacimiento o adopción del tercer hijo y por discapacidad de los hijos

Deducción de la cuota íntegra autonómica aragonesa por cada hijo tercero o sucesivo nacido o
adoptado en el período impositivo, con la cuantía reforzada de la letra b) cuando la suma de las
bases imponibles menos los mínimos no supera el límite de renta, y deducción por cada hijo nacido o
adoptado con un grado de discapacidad igual o superior al 33 por 100. Las dos aumentan su importe un
20 por 100 cuando resulta aplicable el régimen de fiscalidad diferenciada del medio rural (arts.
160-2.1 y 160-2.2) y prorratean el importe de cada hijo entre los contribuyentes con quienes
convive.

Texto literal copiado sin modificar de `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (norma
`CCAA_ARAGON` de `sources/MANIFEST.json`, commit `b1bac943f0e5c237717b8bf1bf0cedca6b958352`) y de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (norma `LIRPF_35_2006`, commit
`688dc2066620c95c604b1d2673bcc8e1b8c5386b`) para los arts. 57 y 58 LIRPF, que la letra b) del art.
110-2 nombra como «el mínimo del contribuyente y el mínimo por descendientes». Se omiten las notas
`<small>` de consolidación del BOE —el historial de reformas de cada artículo—, que no forman parte
del texto articulado y que el intérprete de Catala 1.3.2 no admite fuera de los bloques de código
porque empiezan por `>`. Ninguno de los preceptos transcritos figura en la tabla de redacciones con
efectos 1 de enero de 2027 de `sources/README.md`, así que el texto copiado es el vigente en 2026.

`docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §1 y §2 también se refieren a Aragón, pero
resuelven el art. 110-5 (cuidado de personas dependientes) y el art. 110-9 (arrendamiento de
vivienda social), que no son los artículos de este ticket: aquí mandan el texto de los arts. 110-2,
110-3 y 160-2 y las convenciones generales del ADR 003.

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **La deducción del art. 110-2 es por hijo, no por declaración.** La letra a) dice «por cada
   nacimiento o adopción del tercer o sucesivos hijos» y la letra c), párrafo segundo, prorratea
   «el importe de la deducción» entre los contribuyentes con quienes convive *el hijo*; la lista
   `children_from_third_onward` trae un elemento por hijo tercero o sucesivo del período, ya
   depurado por el llamador —el ordinal y el período del nacimiento son hechos acreditados—, y cada
   elemento lleva su propio número de contribuyentes con derecho, como el art. 61.1.ª LIRPF exige
   para el mínimo por descendientes (ADR 004 §8).
2. **«No sea superior a» es `<=` (ADR 003 §1.1).** La suma de las bases imponibles general y del
   ahorro menos el mínimo del contribuyente y el mínimo por descendientes se compara en `money` con
   35.000,00 euros en declaración conjunta y 21.000,00 en individual: el importe exacto del umbral
   da derecho a la cuantía de 600 euros y el céntimo siguiente lo deja en 500. Una base imponible
   negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): el límite se cumple
   igual y el módulo no la recorta a cero antes de comparar.
3. **Las dos cuantías del art. 110-2 son incompatibles entre sí y las resuelve la ley, no el
   contribuyente.** Por eso el importe por hijo se modela con `label`/`exception` encadenadas —la
   cuantía general de la letra a), la reforzada de la letra b) cuando se cumple el límite de renta—
   y nunca con una condición negativa del llamador (AGENTS.md §1.2).
4. **El incremento del 20 por 100 se compone en `decimal` con un único redondeo (ADR 003 §3.d.1).**
   El art. 160-2.1 incrementa la deducción del art. 110-2 y el art. 160-2.2 la del art. 110-3, de
   modo que las cuantías del régimen diferenciado son 500 × 1,2 = 600, 600 × 1,2 = 720 y
   200 × 1,2 = 240 euros. Cada una es un importe legal en `money`, calculado con
   `$1.00 * (decimal of … * (1.0 + 20%))`, y no se acumula ningún segundo producto sobre `money`.
5. **El prorrateo es por hijo y por partes iguales.** El art. 110-2.c), párrafo segundo, y el art.
   110-3, párrafo tercero, dividen «el importe de la deducción» entre los contribuyentes con quie-
   nes convive el hijo; cada sumando se compone como `$1.00 * (decimal of importe_por_hijo ÷
   contribuyentes)` y se acota con `Money.max of $0, …` por separado, y la suma se hace en `money`
   sobre céntimos ya exactos (ADR 003 §3.d.1 y §4.1). Un hijo compartido por dos progenitores y
   otro por tres no llevan el mismo divisor.
6. **Divisor acotado a 1.** `taxpayers_sharing_deduction` es el número de contribuyentes con
   derecho a la deducción de ese hijo y su dominio es 1 o más; un 0 es un error del llamador
   (ADR 003 §4.4) que el módulo blinda con `Integer.max` para no dividir por cero.
7. **El 33 por 100 es una frontera de enumeración, no de importe.** El art. 110-3 exige un grado
   «igual o superior al 33 por 100» referido a la fecha de devengo: eso es ser persona con
   discapacidad en los términos del art. 60.3 LIRPF, es decir `Fiscal_types.DisabilityLevel`
   distinto de `None`. El *scope* de discapacidad filtra la lista por esa condición, de modo que un
   hijo sin grado reconocido no aporta sumando, y no reconstruye el grado ni su fecha de
   reconocimiento, que son del llamador.
8. **Las dos deducciones son compatibles entre sí.** El art. 110-3 lo dice expresamente («compatible
   con la prevista en el artículo anterior»), así que cada *scope* calcula la suya y el llamador las
   suma sin excluir ninguna.
9. **Suelo en `$0` en cada sumando y en el total (ADR 003 §4.1).** Una deducción en cuota no es una
   minoración negativa: sin hijos que den derecho a la deducción —o con la lista vacía, porque
   `Money.sum` de una lista vacía es cero— la salida es `$0.00`.
10. **Las cuantías fijas no son umbrales de comparación.** Los 500, 600, 720, 200 y 240 euros y el
    20 por 100 son importes y coeficientes que el texto fija, no fronteras que se puedan cruzar:
    se prueban por su valor exacto. Los únicos umbrales con céntimos de estos artículos son
    21.000,00 y 35.000,00 euros, y son los que llevan las tres pruebas de frontera.
11. **El régimen de fiscalidad diferenciada es un hecho acreditado del llamador.** Los arts. 160-1.2
    y 160-1.3 lo condicionan a residir en asentamientos rurales de los rangos VIII a X con un Índice
    Sintético de Desarrollo Territorial inferior a 100, datos que vienen de la Estrategia de
    Ordenación Territorial de Aragón y no están en `sources/` (ADR 003 §4.4).

###### Artículo 110-2. Deducciones de la cuota íntegra autonómica del impuesto por nacimiento o adopción del tercer hijo o sucesivos.

El nacimiento o adopción del tercer hijo o sucesivos otorgará el derecho a una deducción sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas, en los siguientes términos:

a) La deducción será de 500 euros por cada nacimiento o adopción del tercer o sucesivos hijos, aplicándose únicamente en el período impositivo en que dicho nacimiento o adopción se produzca.

b) No obstante, esta deducción será de 600 euros cuando la cantidad resultante de la suma de la base imponible general y la base imponible del ahorro, menos el mínimo del contribuyente y el mínimo por descendientes, no sea superior a 35.000 euros en declaración conjunta y 21.000 euros en declaración individual.

c) La deducción corresponderá al contribuyente con quien convivan los hijos que den derecho a la deducción.

Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.

La letra a) fija la cuantía general por cada hijo tercero o sucesivo —500 euros— y la reserva al
período impositivo del nacimiento o adopción; la letra b) la eleva a 600 euros cuando la suma de las
bases imponibles menos los mínimos no supera el límite de renta, con un umbral distinto por
modalidad de declaración; la letra c) atribuye la deducción al contribuyente con quien convive el
hijo y prorratea por partes iguales cuando son varios.

###### Artículo 110-3. Deducción de la cuota íntegra autonómica del impuesto en atención al grado de discapacidad de alguno de los hijos.

El nacimiento o adopción de un hijo con un grado de discapacidad igual o superior al 33 por 100 otorgará el derecho a una deducción de 200 euros, compatible con la prevista en el artículo anterior.

El grado de discapacidad deberá estar referido a la fecha de devengo del impuesto y reconocido mediante resolución expedida por el órgano competente en materia de servicios sociales.

Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.

El artículo concede 200 euros por cada hijo nacido o adoptado con un grado de discapacidad igual o
superior al 33 por 100 referido a la fecha de devengo, sin límite de renta y sin más condición que
el grado reconocido por el órgano competente en materia de servicios sociales.

## Artículos 57 y 58 LIRPF. Mínimo del contribuyente y mínimo por descendientes que la letra b) resta.

###### Artículo 57. Mínimo del contribuyente.

1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

2\. Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.150 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.400 euros anuales.

###### Artículo 58. Mínimo por descendientes.

1\. El mínimo por descendientes será, por cada uno de ellos menor de veinticinco años o con discapacidad cualquiera que sea su edad, siempre que conviva con el contribuyente y no tenga rentas anuales, excluidas las exentas, superiores a 8.000 euros, de:

2.400 euros anuales por el primero.

2.700 euros anuales por el segundo.

4.000 euros anuales por el tercero.

4.500 euros anuales por el cuarto y siguientes.

A estos efectos, se asimilarán a los descendientes aquellas personas vinculadas al contribuyente por razón de tutela y acogimiento, en los términos previstos en la legislación civil aplicable. Asimismo, se asimilará a la convivencia con el contribuyente, la dependencia respecto de este último salvo cuando resulte de aplicación lo dispuesto en los artículos 64 y 75 de esta Ley.

2\. Cuando el descendiente sea menor de tres años, el mínimo a que se refiere el apartado 1 anterior se aumentará en 2.800 euros anuales.

En los supuestos de adopción o acogimiento, tanto preadoptivo como permanente, dicho aumento se producirá, con independencia de la edad del menor, en el período impositivo en que se inscriba en el Registro Civil y en los dos siguientes. Cuando la inscripción no sea necesaria, el aumento se podrá practicar en el período impositivo en que se produzca la resolución judicial o administrativa correspondiente y en los dos siguientes.

La letra b) del art. 110-2 no define los mínimos que resta: los toma de los arts. 57 y 58 LIRPF.
Los dos llegan al *scope* como importes ya calculados —casillas [0511] y [0513] del Manual— porque
su cómputo depende de la edad, la discapacidad y las rentas de cada persona, que son del módulo
estatal del mínimo personal y familiar.

###### Artículo 160-1. Régimen especial de fiscalidad diferenciada.

1\. Se establece un régimen de fiscalidad diferenciada en los impuestos sobre la Renta de las Personas Físicas, sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados y sobre Sucesiones y Donaciones en consideración del sistema de asentamientos de Aragón y el índice sintético de desarrollo territorial, al objeto de contribuir a la dinamización de la economía rural y a la fijación de la población en el medio rural de la Comunidad Autónoma de Aragón.

2\. Con carácter general, los beneficios del régimen especial de fiscalidad diferenciada establecidos en los artículos siguientes se aplicarán a personas y bienes que residan o se hallen radicados en alguna de las dos categorías siguientes y siempre que les corresponda un valor inferior a 100 en el Índice Sintético de Desarrollo Territorial elaborado conforme a la Estrategia de Ordenación Territorial de Aragón:

– Asentamientos rurales con alto riesgo de despoblación, que incluyen a los asentamientos que pertenecen a los Rangos VIII y IX de la estructura del sistema de asentamientos de Aragón.

– Asentamientos rurales con riesgo extremo de despoblación, que incluyen a los asentamientos que pertenecen al Rango X de la estructura del sistema de asentamientos de Aragón.

No obstante, el beneficio establecido en el apartado 8 del artículo 160-2 se aplicará a quienes, durante el tiempo establecido en el apartado 3 de este artículo, residan en asentamientos rurales con riesgo extremo de despoblación, que incluyen a los asentamientos que pertenecen al Rango X de la estructura del sistema de asentamientos de Aragón.

3\. Podrá acogerse a este régimen especial quien tenga su residencia habitual, durante el año natural en que se devengue la correspondiente obligación tributaria y en los cuatro siguientes, en alguno de los asentamientos rurales contemplados en el apartado 2 de este artículo. En el supuesto de un matrimonio que opte por la tributación conjunta, este requisito se entenderá cumplido cuando esta circunstancia concurra en cualquiera de los cónyuges.

Además de lo previsto en el párrafo anterior, deberán cumplirse las condiciones que se establecen a continuación en los siguientes supuestos:

1.º Cuando el beneficio fiscal se reconozca en función de la adquisición o mantenimiento de un determinado bien, si se trata de un inmueble, el mismo deberá radicar asimismo en alguno de los citados asentamientos rurales. Si la adquisición o mantenimiento se refiriese a bienes afectos a una actividad empresarial o profesional, la mayor parte del inmovilizado material de la misma deberá radicar en dichos asentamientos.

2.º Cuando el beneficio fiscal se reconozca en función de su destino al inicio de una actividad empresarial o profesional, la mayor parte del inmovilizado material de dicha actividad deberá radicar en uno de los asentamientos rurales contemplados en este artículo.

4\. Con carácter exclusivo respecto de los beneficios que se reconozcan en función de la adquisición de inmuebles o que atiendan a que los bienes adquiridos se destinen al inicio de una actividad empresarial o profesional, podrán igualmente acogerse a este régimen especial quienes, además de las condiciones del apartado anterior referidas a la ubicación de los inmuebles o del inmovilizado material, trasladen su residencia habitual a alguno de los asentamientos rurales contemplados en el apartado 2 de este artículo y la mantengan durante un plazo de cuatro años, contados a partir del momento de la adquisición del inmueble o de aquel en que se destine lo obtenido a la adquisición de activos afectos a la actividad económica respectivamente.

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

Los apartados 1 y 2 incrementan un 20 por 100 las deducciones de los arts. 110-2 y 110-3 cuando
resulta aplicable el régimen especial de los arts. 160-1 y siguientes; el resto del artículo se
transcribe porque el precepto es una unidad y sus apartados se citan entre sí.

## El `scope` del ticket

La `catala-metadata` es la congelada por el Planner para `docs/wave2_backlog/aragon.json` (ticket
`W2-AR-02`, huella `4688210cb5ee9aea6d93a6c11ff0684f7bbce2ca824e4f55be909fac882f2314`) y se
reproduce completa y sin cambios.

```catala-metadata
declaration structure AragonBornOrAdoptedChild:
  # Arts. 110-2 y 110-3: hijo nacido o adoptado en el período impositivo; para el art. 110-2
  # solo llegan los hijos tercero y sucesivos.
  data disability_level content Fiscal_types.DisabilityLevel
  # Art. 110-2.c), párrafo segundo, y art. 110-3, párrafo tercero: contribuyentes con quienes
  # convive el hijo, que prorratean la deducción por partes iguales. Precondición: entero >= 1.
  data taxpayers_sharing_deduction content integer

declaration scope AragonThirdOrLaterChildDeduction:
  # Art. 110-2.a): 500 euros por cada nacimiento o adopción del tercer hijo o sucesivos. Un
  # elemento por hijo, porque el prorrateo del apartado c) es por hijo.
  input children_from_third_onward content list of AragonBornOrAdoptedChild
  # Art. 110-2.b): suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  # Arts. 57 y 58 LIRPF: mínimo del contribuyente y mínimo por descendientes que el apartado b)
  # resta de esa suma (casillas [0511] y [0513] del Manual).
  input taxpayer_personal_allowance content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Arts. 160-1 y 160-2.1: el importe se incrementa un 20 por 100 cuando resulta aplicable el
  # régimen de fiscalidad diferenciada del medio rural (hecho acreditado del llamador).
  input differentiated_taxation_regime content boolean
  internal income_limit_met content boolean
  internal deduction_per_child content money
  output third_or_later_child_deduction content money

declaration scope AragonDisabledChildBirthDeduction:
  # Art. 110-3: 200 euros por cada hijo nacido o adoptado con un grado de discapacidad igual o
  # superior al 33 por 100 a la fecha de devengo.
  input children_with_disability content list of AragonBornOrAdoptedChild
  # Art. 160-2.2: 240 euros cuando resulta aplicable el régimen de fiscalidad diferenciada.
  input differentiated_taxation_regime content boolean
  internal deduction_per_child content money
  output disabled_child_birth_deduction content money
```

## Artículo 110-2.b). Límite de renta y cuantía por hijo

La cuantía por hijo se encadena con `label`/`exception` en el orden de prelación del texto: la
cuantía general de la letra a) es la regla base, la letra b) la sustituye por la reforzada cuando se
cumple el límite de renta y el incremento del art. 160-2.1 se aplica después sobre la cuantía que
resulte, con una regla propia para cada una de las dos combinaciones posibles. Ninguna condición es
negativa y ninguna excepción es hermana de otra (AGENTS.md §1.2).

```catala
scope AragonThirdOrLaterChildDeduction:
  # Art. 110-2.b): «cuando la cantidad resultante de la suma de la base imponible general y la base
  # imponible del ahorro, menos el mínimo del contribuyente y el mínimo por descendientes, no sea
  # superior a 35.000 euros en declaración conjunta y 21.000 euros en declaración individual».
  # «No sea superior» es `<=` (ADR 003 §1.1) y la comparación es entre importes en `money`, sin
  # conversión y sin recortar una base negativa (arts. 48.a y 50.3 LIRPF; nota 2 de la cabecera).
  definition income_limit_met equals
    if filing_mode = Joint
    then (general_tax_base + savings_tax_base
          - taxpayer_personal_allowance - descendants_allowance) <= $35,000.00
    else (general_tax_base + savings_tax_base
          - taxpayer_personal_allowance - descendants_allowance) <= $21,000.00

  # Art. 110-2.a): «La deducción será de 500 euros por cada nacimiento o adopción del tercer o
  # sucesivos hijos». Es la regla general y la única cuantía sin condición de renta.
  label amount_per_child_art_110_2_a
  definition deduction_per_child equals $500.00

  # Art. 110-2.b): «No obstante, esta deducción será de 600 euros cuando … no sea superior a 35.000
  # euros en declaración conjunta y 21.000 euros en declaración individual». «No obstante» la
  # sustituye, no la suma; la incompatibilidad entre las dos cuantías la resuelve el texto y no el
  # contribuyente (nota 3 de la cabecera).
  label amount_per_child_income_limit_art_110_2_b
  exception amount_per_child_art_110_2_a
  definition deduction_per_child
  under condition income_limit_met
  consequence equals $600.00

  # Art. 160-2.1: «La deducción prevista en el artículo 110-2 de este texto refundido se
  # incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada». El
  # incremento se compone en `decimal` y se convierte a `money` una sola vez (nota 4): 500 × 1,2 =
  # 600 euros, la cuantía que el Manual de Renta 2025 publica para el régimen diferenciado sin
  # límite de renta.
  label amount_per_child_differentiated_art_160_2_1
  exception amount_per_child_income_limit_art_110_2_b
  definition deduction_per_child
  under condition differentiated_taxation_regime
  consequence equals $1.00 * (decimal of $500.00 * (1.0 + 20%))

  # Arts. 110-2.b) y 160-2.1 juntos: 600 × 1,2 = 720 euros, la cuantía del régimen diferenciado con
  # el límite de renta cumplido (Manual de Renta 2025). Es la última excepción de la cadena y su
  # condición es la conjunción positiva de las dos anteriores.
  label amount_per_child_differentiated_income_limit_art_160_2_1
  exception amount_per_child_differentiated_art_160_2_1
  definition deduction_per_child
  under condition income_limit_met and differentiated_taxation_regime
  consequence equals $1.00 * (decimal of $600.00 * (1.0 + 20%))

  # Art. 110-2.c), párrafo segundo: «Cuando los hijos que den derecho a la deducción convivan con
  # más de un contribuyente, el importe de la deducción se prorrateará por partes iguales». El
  # prorrateo es por hijo (nota 5): cada sumando divide la cuantía ya redondeada de ese hijo y se
  # acota en `$0` por separado, y la suma se hace con `Money.sum` sobre céntimos exactos (ADR 003
  # §3.d.1 y §4.1). El divisor se acota a 1 porque la precondición «>= 1» es del llamador (nota 6).
  label third_or_later_child_deduction_art_110_2
  definition third_or_later_child_deduction equals
    Money.max of $0,
      (Money.sum of (map each child among children_from_third_onward to
         let child_share equals
               $1.00 * (decimal of deduction_per_child
                        / (decimal of (Integer.max of (child.taxpayers_sharing_deduction, 1))))
         in Money.max of $0, child_share))
```

## Artículo 110-3. Cuantía por hijo con discapacidad y prorrateo

La cuantía de 200 euros es única y el art. 160-2.2 la eleva a 240 con el régimen de fiscalidad
diferenciada. El *scope* recibe la lista de hijos nacidos o adoptados en el período y solo aportan
sumando los que acreditan un grado igual o superior al 33 por 100, que es `DisabilityLevel` distinto
de `None` (nota 7).

```catala
scope AragonDisabledChildBirthDeduction:
  # Art. 110-3: «El nacimiento o adopción de un hijo con un grado de discapacidad igual o superior
  # al 33 por 100 otorgará el derecho a una deducción de 200 euros, compatible con la prevista en el
  # artículo anterior».
  label amount_per_child_art_110_3
  definition deduction_per_child equals $200.00

  # Art. 160-2.2: «La deducción prevista en el artículo 110-3 de este texto refundido se
  # incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada»:
  # 200 × 1,2 = 240 euros, compuestos en `decimal` y convertidos a `money` una sola vez.
  label amount_per_child_differentiated_art_160_2_2
  exception amount_per_child_art_110_3
  definition deduction_per_child
  under condition differentiated_taxation_regime
  consequence equals $1.00 * (decimal of $200.00 * (1.0 + 20%))

  # Art. 110-3, párrafo tercero: «Cuando los hijos que den derecho a la deducción convivan con más
  # de un contribuyente, el importe de la deducción se prorrateará por partes iguales». El grado
  # «igual o superior al 33 por 100» es `DisabilityLevel` distinto de `None` (nota 7), de modo que
  # un hijo sin grado reconocido no aporta sumando; cada uno de los que sí lo acreditan divide su
  # cuantía ya redondeada entre sus contribuyentes, con suelo en `$0` por sumando y en el total
  # (ADR 003 §3.d.1 y §4.1; notas 5 y 6).
  label disabled_child_birth_deduction_art_110_3
  definition disabled_child_birth_deduction equals
    Money.max of $0,
      (Money.sum of (map each child among
         (list of child among children_with_disability such that
           child.disability_level != None)
       to let child_share equals
            $1.00 * (decimal of deduction_per_child
                     / (decimal of (Integer.max of (child.taxpayers_sharing_deduction, 1))))
          in Money.max of $0, child_share))
```
