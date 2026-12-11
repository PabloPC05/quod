> Module Canarias_personal_circumstances_deductions
> Using Fiscal_types

# W2-CA-12 — Deducciones por discapacidad y edad del contribuyente y por familias monoparentales (arts. 11 y 11 ter)

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md`
(`BOC-j-2009-90008`, commit `7951aeec6dd13c96af46133e271ba20e790e01e2`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2009, de 21 de abril, por el que se aprueba el Texto
Refundido de las disposiciones legales vigentes dictadas por la Comunidad Autónoma de Canarias en
materia de tributos cedidos. Se copian las líneas 381 a 397 (art. 11) y 411 a 435 (art. 11 ter), que
son el cuerpo vigente en 2026: la última modificación de los dos artículos es la de la disposición
final 11.6 y 11.7 de la Ley 9/2025, de 23 de diciembre, con efectos 1 de enero de 2025. Las siete
notas `<small>` de consolidación se transcriben como viñetas —`>` al principio de línea es una
directiva de Catala y no se puede reproducir tal cual—, conforme a `sources/README.md`: son historial
de reformas y no forman parte del texto articulado. El fichero fijado no contiene redacción con
efectos 1 de enero de 2027 (`AGENTS.md` §5.10).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-12`, huella
`6182c5f77347e107bc1e4f72bd65df325661a26e525d4e7d7cfaf4c030567244`) y se reproducen aquí sin
cambios, con el texto de los dos artículos debajo de sus dos *scope*.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El grado de discapacidad llega como la enumeración de la Oleada 0, no como un porcentaje.** El
   art. 11.1.a) exige un grado «igual o superior al 33%», que es exactamente el corte de
   `Fiscal_types.DisabilityLevel` entre `None` y `Between33And65`; el módulo no convierte porcentajes
   ni recalcula el baremo estatal al que remite el art. 2.1 del propio texto refundido. El
   reconocimiento del grado lo aporta el llamador ya resuelto (ADR 003 §4.2) y basta con que el nivel
   no sea `None`, porque el art. 11.1.a) no distingue entre el tramo del 33 % y el del 65 %.
2. **«mayor de 65 años» es `completed_age >= 65` (ADR 002).** Es la fila «mayor de / edad superior a N
   años» de `docs/ADR/003-convenciones-de-modelado.md` §1.3, que integra el ADR 002: la Administración
   aplica el incremento con 65 años cumplidos. La edad la aporta el llamador ya calculada a la fecha
   de devengo del período impositivo (art. 2.2 del texto y art. 61.3.ª LIRPF, ADR 003 §2.4); el módulo
   no recalcula edades ni recibe fechas.
3. **Las dos cuantías del art. 11.1 son compatibles entre sí y se acumulan por contribuyente.** El
   precepto lo dice expresamente («las siguientes cantidades, compatibles entre sí») y el Manual de
   Renta 2025 lo destaca: un contribuyente mayor de 65 años con un grado igual o superior al 33 %
   acumula 400 + 160 = 560 euros. Por eso `circumstance_amounts` lleva un importe por contribuyente
   —la suma de las dos letras que le correspondan— y la salida es la suma de la lista, sin tope
   conjunto: el art. 11 no fija ninguno.
4. **«no hayan obtenido rentas […] por importe superior a 46.455 euros» es `<=` (ADR 003 §1.1).** La
   norma excluye a quien supere el umbral, de modo que 46.455,00 euros exactos dan derecho a la
   deducción y 46.455,01 no; en tributación conjunta el umbral es 61.770,00 y se mide sobre las rentas
   de la unidad familiar. La renta es la suma de la base imponible general y de la base imponible del
   ahorro que el llamador entrega (arts. 48 y 49 LIRPF, ADR 003 §4.1): las dos bases se suman con su
   signo, sin recortarlas, porque el suelo `$0` recae sobre la deducción y no sobre la magnitud que
   mide el límite. Son dos umbrales por modalidad y no un único tope, así que se leen de `filing_mode`.
5. **El límite del art. 11.2 y el del art. 11 ter.3 son el mismo par de cifras, pero se deciden por
   separado.** Cada *scope* declara su propia `income_limit_met` porque el texto los enuncia en
   artículos distintos y con verbos distintos («no hayan obtenido» frente a «no se aplicará cuando […]
   haya obtenido»); la lectura de los dos es la misma y no se comparte la interna, que es la forma que
   fija la spec congelada.
6. **El requisito de renta de los descendientes del art. 11 ter.1 y 2 es del llamador (ADR 003 §4.2).**
   Las letras a) y b) exigen que el descendiente no tenga rentas anuales, excluidas las exentas,
   superiores a 8.000 euros, y el apartado 2 salva el derecho cuando convive con descendientes que no
   generan la deducción pero no superan esa cifra. La spec congelada no tiene ninguna entrada de renta
   del descendiente: el módulo recibe `dependent_descendants_count`, el número de descendientes que ya
   han pasado ese filtro, y el umbral de 8.000 euros se documenta en el contrato del llamador y en el
   fichero de tests, no en una comparación que este *scope* no puede hacer.
7. **«siempre que no conviva con cualquier otra persona distinta a los citados descendientes» es una
   cara del requisito de convivencia del art. 11 ter.1.** Llega en `cohabits_with_other_people` con la
   salvedad del propio precepto ya resuelta por el llamador —no cuentan los ascendientes que generen el
   derecho al mínimo por ascendientes— y se reúne en `cohabitation_condition_met` junto con la regla de
   los 183 días del apartado 4. El apartado 4 dice «al menos 183 días», que es `>= 183`: 183 días
   exactos dan la convivencia por producida y 182 no. El llamador entrega los días del período en los
   que se dio la situación familiar que da derecho a la deducción; sin alteración a lo largo del
   período, la situación se ha producido durante todo el año y el llamador entrega 365, de modo que el
   requisito se cumple igual.
8. **La cuantía del art. 11 ter es única por contribuyente, no por descendiente.** El precepto dice
   «la cantidad única de 133 euros», así que el número de descendientes solo decide si la deducción
   nace (al menos uno a cargo) y no multiplica el importe. Un recuento negativo o nulo es el caso en
   que no hay descendientes a cargo y deja la deducción en `$0` (clase de entrada `zero_divisor` del
   ticket, que aquí no hay división que blindar).
9. **Suelo `$0` en las dos deducciones y en cada sumando.** Toda deducción en cuota es una minoración y
   su importe nunca es negativo (ADR 003 §4.1): cada cuantía del art. 11.1 se acota en `$0` antes de
   sumarse y la salida de los dos *scope* se acota en `$0` después, de modo que una entrada fuera de
   dominio no publica una deducción negativa que ninguna de las dos normas permite.
10. **No hay porcentajes ni prorrateos que modelar.** Las tres cuantías —400, 160 y 133 euros— son
    importes fijos en euros y las dos deducciones se aplican en la cuota íntegra autonómica sin
    limitación de cuota propia: el único tope del capítulo es el del art. 18.1, que es una cota sobre
    el conjunto de las deducciones y vive en `Canarias_deduction_limits`. Por eso la cadena `decimal`
    del ADR 003 §3.d no interviene aquí y los dos *scope* publican `money` directamente.
11. **La incompatibilidad entre las dos deducciones no existe.** El art. 11.1 las declara compatibles
    entre sí y el art. 11 ter no dice nada del art. 11, de modo que un contribuyente puede acumular las
    cuantías de los dos *scope*; el módulo publica cada una y el llamador las suma.

## Estructura del contribuyente y alcance de los dos *scope*

```catala-metadata
declaration structure CanariasTaxpayerCircumstance:
  # Art. 11.1.a): discapacidad igual o superior al 33 %.
  data disability_level content Fiscal_types.DisabilityLevel
  # Art. 11.1.b): mayor de 65 años a la fecha de devengo (art. 2.2).
  data completed_age content integer

declaration scope CanariasTaxpayerCircumstancesDeduction:
  # Art. 11.1: 400 euros por cada contribuyente con discapacidad igual o superior al 33 % y
  # 160 euros por cada contribuyente mayor de 65 años, cuantías compatibles entre sí.
  input taxpayers content list of CanariasTaxpayerCircumstance
  # Art. 11.2: renta no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal circumstance_amounts content list of money
  output taxpayer_circumstances_deduction content money

declaration scope CanariasSingleParentFamilyDeduction:
  # Art. 11 ter.1: cantidad única de 133 euros para el contribuyente que tenga a su cargo
  # descendientes y no conviva con otra persona distinta de ellos.
  input dependent_descendants_count content integer
  input cohabits_with_other_people content boolean
  # Art. 11 ter.3: renta no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 11 ter.4: «se entenderá que ha existido convivencia cuando tal situación se haya
  # producido durante al menos 183 días al año».
  input cohabitation_days_in_period content integer
  internal income_limit_met content boolean
  internal cohabitation_condition_met content boolean
  output single_parent_family_deduction content money
```

Contrato del llamador para las entradas que no son importes:

- `taxpayers` es la lista de contribuyentes de la declaración —uno en individual, los miembros de la
  unidad familiar en conjunta— con el grado de discapacidad reconocido y la edad cumplida a la fecha
  de devengo (decisión 2). Una lista vacía es una declaración sin contribuyentes y devuelve `$0`.
- `dependent_descendants_count` cuenta solo los descendientes que cumplen las letras a), b) o c) del
  art. 11 ter.1, con el filtro de renta de 8.000 euros ya aplicado y con las personas vinculadas por
  tutela y acogimiento asimiladas a descendientes (decisión 6).
- `cohabits_with_other_people` es verdadero cuando convive con alguna persona distinta de los
  descendientes, ya descontados los ascendientes que generan el derecho al mínimo por ascendientes
  (decisión 7).
- `cohabitation_days_in_period` son los días del período impositivo en los que se dio la situación
  familiar, entre 0 y la duración del período; sin alteración, la duración del año (decisión 7).

## Artículo 11. Deducción por contribuyentes con discapacidad y mayores de 65 años.

###### Artículo 11. Deducción por contribuyentes con discapacidad y mayores de 65 años.

1\. Los contribuyentes podrán deducirse las siguientes cantidades, compatibles entre sí, por circunstancias personales:

a) 400 euros por cada contribuyente con discapacidad igual o superior al 33%.

b) 160 euros por cada contribuyente mayor de 65 años.

2\. Solo tendrán derecho a la aplicación de esta deducción los contribuyentes que no hayan obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción por importe superior a 46.455 euros; y, en el supuesto de tributación conjunta, cuando la unidad familiar no haya obtenido rentas por importe superior a 61.770 euros.

- <small>Se modifica, con efectos de 1 de enero de 2025, por la disposición final 11.6 de la Ley 9/2025, de 23 de diciembre. [Ref. BOE-A-2026-7560](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-7560)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.6 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

- <small>Se modifica por el art. 45.6 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

- <small>Esta modificación tiene efectos desde el 1 de enero de 2012, según establece la disposición final 9.2.</small>

El apartado 1 fija las dos cuantías de las letras a) y b), compatibles entre sí y por cada
contribuyente (decisiones 1 a 3); el apartado 2 fija el límite de renta con un umbral por modalidad de
tributación (decisión 4).

```catala
scope CanariasTaxpayerCircumstancesDeduction:
  # Art. 11.2: «Solo tendrán derecho […] los contribuyentes que no hayan obtenido rentas […] por
  # importe superior a 46.455 euros; y, en el supuesto de tributación conjunta, cuando la unidad
  # familiar no haya obtenido rentas por importe superior a 61.770 euros». El precepto excluye a
  # quien supera el umbral, de modo que el límite se cumple con `<=` (ADR 003 §1.1): 46.455,00 y
  # 61.770,00 euros exactos dan derecho. La renta es la suma de las dos bases imponibles con su
  # signo (arts. 48 y 49 LIRPF, ADR 003 §4.1): una base negativa se conserva y solo acerca la suma
  # al umbral.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $46,455.00
    else (general_tax_base + savings_tax_base) <= $61,770.00

  # Art. 11.1: «400 euros por cada contribuyente con discapacidad igual o superior al 33%» y
  # «160 euros por cada contribuyente mayor de 65 años», cuantías «compatibles entre sí». Cada
  # contribuyente aporta la suma de las dos letras que le correspondan: el grado reconocido es
  # `DisabilityLevel` distinto de `None` (decisión 1) y «mayor de 65 años» es `completed_age >= 65`
  # (ADR 002 y ADR 003 §1.3, decisión 2). Cada sumando se acota en `$0` (ADR 003 §4.1).
  definition circumstance_amounts equals
    map each taxpayer among taxpayers to
      (Money.max of $0, (if taxpayer.disability_level = None then $0 else $400.00))
      + (Money.max of $0, (if taxpayer.completed_age >= 65 then $160.00 else $0))

  # Art. 11: fuera del supuesto de hecho —ningún contribuyente con discapacidad igual o superior al
  # 33 % ni mayor de 65 años, o rentas por encima del umbral del apartado 2— no se practica deducción
  # alguna en la cuota íntegra autonómica.
  label no_right_to_taxpayer_circumstances_deduction_art_11
  definition taxpayer_circumstances_deduction equals $0

  # Art. 11.1: las cantidades de las letras a) y b) son compatibles entre sí, de modo que la deducción
  # es la suma de las que corresponden a cada contribuyente de la lista, sin tope conjunto. La
  # condición es positiva y encadena la regla de importe cero como excepción suya, sin ningún `not`
  # (`AGENTS.md` §1.2).
  label taxpayer_circumstances_deduction_art_11_1
  exception no_right_to_taxpayer_circumstances_deduction_art_11
  definition taxpayer_circumstances_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0, (Money.sum of circumstance_amounts)
```

## Artículo 11 ter. Deducción por familias monoparentales.

###### Artículo 11 ter. Deducción por familias monoparentales.

1\. Los contribuyentes que tengan a su cargo descendientes podrán deducir la cantidad única de 133 euros, siempre que no conviva con cualquier otra persona distinta a los citados descendientes, salvo que se trate de ascendientes que generen el derecho a la aplicación del mínimo por ascendientes.

Se considerarán descendientes a los efectos de la presente deducción:

a) Los hijos menores de edad, tanto por relación de paternidad como de adopción, siempre que convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

b) Los hijos mayores de edad con discapacidad, tanto por relación de paternidad como de adopción, siempre que convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

c) Los descendientes a los que se refieren las letras a) y b) anteriores que, sin convivir con el contribuyente, dependan económicamente de ella y estén internados en centros especializados.

Se asimilarán a descendientes aquellas personas vinculadas al contribuyente por razón de tutela y acogimiento, en los términos previstos en la legislación vigente.

2\. En caso de convivencia con descendientes que no den derecho a deducción, no se perderá el derecho a la misma siempre y cuando las rentas anuales del descendiente, excluidas las exentas, no sean superiores a 8.000 euros.

3\. Esta deducción no se aplicará cuando el contribuyente haya obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción, por importe superior a 46.455 euros; en el supuesto de tributación conjunta, cuando la unidad familiar haya obtenido rentas por importe superior a 61.770 euros.

4\. Cuando a lo largo del periodo impositivo se lleve a cabo una alteración de la situación familiar por cualquier causa, a efectos de aplicación de la deducción, se entenderá que ha existido convivencia cuando tal situación se haya producido durante al menos 183 días al año.

- <small>Se modifica, con efectos de 1 de enero de 2025, por la disposición final 11.7 de la Ley 9/2025, de 23 de diciembre. [Ref. BOE-A-2026-7560](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-7560)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.8 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

- <small>Se añade, con efectos desde el 1 de enero de 2017, por la disposición final 8.8 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>

El apartado 1 fija la cuantía única y los dos requisitos de hecho —descendientes a cargo y ausencia de
convivencia con otras personas—, con las letras a) a c) para identificar a los descendientes y con el
filtro de renta de 8.000 euros del que se ocupa el llamador (decisión 6); el apartado 2 salva el
derecho con los descendientes que no lo generan; el apartado 3 repite el límite de renta del art.
11.2; y el apartado 4 fija en 183 días la convivencia del período con alteración de la situación
familiar.

```catala
scope CanariasSingleParentFamilyDeduction:
  # Art. 11 ter.3: «Esta deducción no se aplicará cuando el contribuyente haya obtenido rentas […]
  # por importe superior a 46.455 euros; en el supuesto de tributación conjunta, cuando la unidad
  # familiar haya obtenido rentas por importe superior a 61.770 euros». Misma lectura que el art.
  # 11.2: el precepto excluye a quien supera el umbral y el límite se cumple con `<=` (ADR 003
  # §1.1). Las dos bases imponibles se suman con su signo (ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $46,455.00
    else (general_tax_base + savings_tax_base) <= $61,770.00

  # Art. 11 ter.1: «siempre que no conviva con cualquier otra persona distinta a los citados
  # descendientes» —la salvedad de los ascendientes con derecho al mínimo por ascendientes la resuelve
  # el llamador— y art. 11 ter.4: «se entenderá que ha existido convivencia cuando tal situación se
  # haya producido durante al menos 183 días al año», que es `>= 183` (183 días exactos sí). La
  # negación de la convivencia con terceros se queda en esta definición del hecho, fuera de la
  # condición de la excepción que concede la deducción (`AGENTS.md` §1.2).
  definition cohabitation_condition_met equals
    cohabitation_days_in_period >= 183
    and not (cohabits_with_other_people)

  # Art. 11 ter: sin descendientes a cargo, con convivencia con otras personas, con menos de 183 días
  # de convivencia o con rentas por encima del umbral del apartado 3, no se practica deducción alguna
  # en la cuota íntegra autonómica.
  label no_right_to_single_parent_family_deduction_art_11_ter
  definition single_parent_family_deduction equals $0

  # Art. 11 ter.1: «podrán deducir la cantidad única de 133 euros» quienes tengan descendientes a su
  # cargo (al menos uno: un recuento nulo o negativo deja la deducción en `$0`, decisión 8), no
  # convivan con otras personas y hayan convivido los días del apartado 4, todo ello dentro del límite
  # de renta del apartado 3. La condición es positiva y encadena la regla de importe cero como
  # excepción suya, sin ningún `not` (`AGENTS.md` §1.2).
  label single_parent_family_deduction_art_11_ter_1
  exception no_right_to_single_parent_family_deduction_art_11_ter
  definition single_parent_family_deduction
  under condition income_limit_met and cohabitation_condition_met
    and (dependent_descendants_count > 0)
  consequence equals
    Money.max of $0, $133.00
```
