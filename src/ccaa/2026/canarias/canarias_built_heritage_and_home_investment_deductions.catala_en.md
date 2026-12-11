> Module Canarias_built_heritage_and_home_investment_deductions
> Using Fiscal_types

# W2-CA-06 — Deducciones del inmueble: restauración de bienes de interés cultural e inversión en vivienda habitual (arts. 6 y 14)

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md`
(`BOC-j-2009-90008`, commit `7951aeec6dd13c96af46133e271ba20e790e01e2`, fijado en
`sources/MANIFEST.json`): Decreto-Legislativo 1/2009, de 21 de abril, por el que se aprueba el Texto
Refundido de las disposiciones legales vigentes dictadas por la Comunidad Autónoma de Canarias en
materia de tributos cedidos. Se transcribe la redacción consolidada a 2026 (la última modificación de
los dos artículos es la de la Ley 9/2025, de 23 de diciembre, con efectos 1 de enero de 2025) y se
omiten las notas `<small>` de consolidación, que no forman parte del texto articulado.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-06`, huella
`d683696a94b72ce592a5f029218a6cee0d1f91380bed71a38894e2ffce34fe9a`) y se reproducen aquí sin
cambios, cada uno bajo el artículo que lo regula.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El título de derecho del art. 6 no se reconstruye en este módulo.** Las letras a) y b) exigen
   que el inmueble esté inscrito en el Registro Canario de Bienes de Interés Cultural —o afectado por
   la declaración, reuniendo las condiciones que reglamentariamente se determinen— y que las obras
   hayan sido autorizadas por el órgano competente de la Comunidad Autónoma, el cabildo insular o el
   ayuntamiento. Ninguno de los dos extremos está en `sources/` (el registro y la autorización son
   actos administrativos) y el texto fijado no fija criterio de prueba, así que son precondiciones del
   llamador y el *scope* recibe la cantidad que ya los cumple (ADR 003 §4.4).
2. **El límite del 10 por 100 de la cuota íntegra autonómica del art. 6 es propio de la deducción.** El
   precepto lo escribe en la misma oración que el porcentaje («con el límite del 10 por 100 de la cuota
   íntegra autonómica»), de modo que el *scope* lo recibe y lo aplica, sin esperar al tope conjunto del
   art. 14 quater, que es otra cota y de otro artículo (decisión 10).
3. **El importe del art. 6 se compone en `decimal` y se convierte a `money` una sola vez.** El porcentaje
   se aplica sobre la cantidad destinada y el resultado se redondea al céntimo en el único paso a
   `money`; el tope del 10 por 100 de la cuota se calcula también en `decimal` y se convierte una sola
   vez, de modo que el mínimo se toma entre dos importes ya redondeados y no hay dos redondeos en
   cadena (ADR 003 §3.a y §3.d).
4. **La «renta» de la tabla del art. 14 es la base imponible general más la base imponible del ahorro
   del contribuyente en régimen de tributación individual.** Lo fija la spec congelada —el Manual de
   Renta 2025 identifica las casillas [0435] y [0460] «de su declaración en régimen de tributación
   individual», también cuando la declaración sea conjunta (art. 2.3 del texto)— y coincide con el
   criterio con el que el Planner cierra la misma expresión en el art. 7 (ADR 006 §6). Las dos bases
   se suman con su signo, como manda el ADR 003 §4.1 para las magnitudes de los arts. 48 y 49 LIRPF: no
   se recortan aquí, porque el suelo `$0` solo tiene que operar donde la deducción podría nacer negativa
   (decisión 9). Una renta negativa es, por tanto, renta del tramo inferior del art. 14, que es lo que
   dice la tabla: el suelo `$0` recae sobre el importe deducible, no sobre la base que mide el tramo.
5. **Los cuatro porcentajes del art. 14 son una cadena de excepciones, nunca hermanas, con las
   condiciones disjuntas.** La regla general es que por encima de 46.455 euros de renta el texto fijado
   no fija porcentaje, de modo que no hay deducción autonómica; las cuatro ramas de la tabla son
   excepciones encadenadas (ADR 003 §4.3) cuya condición exige el extremo inferior con `>=` y el
   superior con `<`, que es lo que dicen «igual o superior a 26.035 euros e inferior a 46.455 euros» y
   «inferior a 26.035 euros» (ADR 003 §1.1). Ninguna condición usa `not`, de modo que no hay ninguna
   negación que silencie un `Conflict` (`AGENTS.md` §1.2).
6. **«menor de 40 años» se mide con la edad cumplida.** Es `taxpayer_completed_age < 40` (ADR 002 y
   ADR 003 §1.1): quien ha cumplido los 40 años no tiene el porcentaje incrementado, aunque sea por un
   día. La edad llega ya calculada por el llamador a la fecha de devengo del período, que es el
   contrato del ADR 003 §1.3, y el módulo no la recalcula.
7. **La base máxima de 6.000 euros del art. 14 recae sobre la cantidad satisfecha, antes del
   porcentaje.** El párrafo final («La base máxima de esta deducción será de 6.000 euros anuales») es una
   cota de la base, no del importe deducible: la deducción es `min(cantidad, 6.000) × tipo` (nota 2 del
   Planner), con un solo redondeo. La cota es «por contribuyente» (spec congelada y Manual), de modo que
   en tributación conjunta el llamador invoca el *scope* con las cantidades satisfechas por cada
   contribuyente —las deducciones del art. 2.3 son las de cada uno— y no con la suma de la unidad
   familiar.
8. **El importe del art. 14 se compone en `decimal` y se convierte a `money` una sola vez.** El tipo en
   `decimal` (ADR 003 §3.a) por la base limitada, con la única conversión en la salida (ADR 003 §3.d).
9. **Suelo `$0` en las dos deducciones y en cada magnitud que podría nacer negativa.** Toda deducción en
   cuota es una minoración y su importe nunca es negativo (ADR 003 §4.1): una cantidad satisfecha o un
   gasto negativo deja el importe en `$0` en lugar de publicar una deducción negativa que ni el art. 6
   ni el art. 14 permiten.
10. **El art. 14 quater se transcribe y no se modela aquí.** El tope conjunto del 15 por 100 sobre las
    deducciones de los arts. 6, 14, 14 bis y 14 ter es una cota sobre la *suma* de cuatro deducciones y
    su reparto a prorrata (ADR 006 §4), no una magnitud de ninguno de los dos *scope* de este módulo; lo
    declara y lo aplica el ticket del bloque, `W2-CA-07`
    (`Canarias_home_works_deductions`), que es el que regula los arts. 14 bis y 14 ter y el que el
    Planner señala en las notas del backlog.
11. **El período impositivo no se modela y ninguna de las dos deducciones depende de fechas.** El art.
    14 remite a las cantidades «satisfechas en el periodo impositivo» y a los requisitos del art. 68.1
    LIRPF «según redacción vigente el 1 de enero de 2012», y el art. 6 no menciona fechas en absoluto:
    los dos son precondiciones del llamador, que solo invoca el *scope* en el ejercicio que corresponde.
    El *scope* no recibe fechas ni las comprueba. La fecha de devengo del ejercicio (el último día del
    período, `|2026-12-31|` para 2026, art. 61.3.ª LIRPF y ADR 003 §2.4) queda solo documentada en los
    tests: la clase de entrada `boundary_dates` del ticket no tiene en este contrato una frontera de
    fechas que probar y así se registra en el cierre.
12. **La incompatibilidad del art. 14 bis.6 no se modela aquí.** Que las deducciones de los arts. 6 y 14
    sean incompatibles, sobre las mismas cantidades, con la del art. 14 bis es una regla del artículo
    vecino que el Planner declara en `incompatibilities` del backlog y resuelve el ticket que la
    contiene; este módulo calcula cada deducción con sus propios datos.

## Artículo 6. Deducción por cantidades destinadas a restauración, rehabilitación o reparación.

```catala-metadata
declaration scope CanariasBuiltHeritageRestorationDeduction:
  # Art. 6: el 10 por 100 de las cantidades destinadas por los titulares de bienes inmuebles
  # ubicados en Canarias a su restauración, rehabilitación o reparación, con el límite del
  # 10 por 100 de la cuota íntegra autonómica.
  input restoration_expenses content money
  input regional_gross_tax content money
  internal deduction_before_limit content decimal
  internal quota_limit content money
  output built_heritage_restoration_deduction content money
```

###### Artículo 6. Deducción por cantidades destinadas a restauración, rehabilitación o reparación.

Los contribuyentes podrán deducirse el 10 por 100 de las cantidades destinadas por los titulares de bienes inmuebles ubicados en el territorio de la Comunidad Autónoma de Canarias a la restauración, rehabilitación o reparación de los mismos, con el límite del 10 por 100 de la cuota íntegra autonómica, y siempre que concurran las siguientes condiciones:

a) Que los citados bienes estén inscritos en el Registro Canario de Bienes de Interés Cultural o afectados por la declaración de Bien de Interés Cultural, siendo necesario, en este caso, que los inmuebles reúnan las condiciones que reglamentariamente se determinen.

b) Que las obras de restauración, rehabilitación o reparación hayan sido autorizadas por el órgano competente de la Comunidad Autónoma o, en su caso, por el cabildo insular o ayuntamiento correspondiente.

El primer párrafo fija el porcentaje del 10 por 100 sobre las cantidades destinadas y el tope del 10
por 100 de la cuota íntegra autonómica (decisiones 2 y 3); las letras a) y b) son los requisitos del
inmueble y de las obras, que llegan ya cumplidos (decisión 1).

```catala
scope CanariasBuiltHeritageRestorationDeduction:
  # Art. 6: «Los contribuyentes podrán deducirse el 10 por 100 de las cantidades destinadas … a la
  # restauración, rehabilitación o reparación de los mismos». La cadena se lleva en `decimal` y no
  # se redondea aquí (ADR 003 §3.a y §3.d): la única conversión a `money` del importe está en la
  # salida. Una cantidad fuera de dominio —negativa— no tiene encaje legal y deja la deducción en
  # `$0` (ADR 003 §4.1).
  label deduction_before_limit_art_6
  definition deduction_before_limit equals
    0.10 * (decimal of (Money.max of $0, (restoration_expenses)))

  # Art. 6: «con el límite del 10 por 100 de la cuota íntegra autonómica». El porcentaje se aplica
  # en `decimal` sobre la cuota y se convierte a `money` una sola vez (ADR 003 §3.a y §3.d); el tope
  # no puede ser negativo (ADR 003 §4.1).
  label quota_limit_art_6
  definition quota_limit equals
    $1.00 * (0.10 * (decimal of (Money.max of $0, (regional_gross_tax))))

  # Art. 6: el importe es el 10 por 100 de las cantidades con el tope del 10 por 100 de la cuota
  # íntegra autonómica. El mínimo se toma entre dos importes ya redondeados al céntimo, de modo que
  # no hay dos redondeos en cadena (ADR 003 §3.d), y el suelo `$0` cierra el extremo negativo en las
  # dos ramas (ADR 003 §4.1).
  definition built_heritage_restoration_deduction equals
    Money.max of $0,
      (Money.min of ($1.00 * deduction_before_limit), (quota_limit))
```

## Artículo 14. Deducción por inversión en vivienda habitual.

```catala-metadata
declaration scope CanariasPrimaryResidenceInvestmentDeduction:
  # Art. 14: el 5 % si la renta es inferior a 26.035 euros y el 3,5 % si es igual o superior
  # a 26.035 e inferior a 46.455; el 5,5 % y el 4 % si el contribuyente es menor de 40 años.
  # La base máxima es de 6.000 euros anuales por contribuyente.
  input investment_amount content money
  # La renta de la tabla es la base imponible general y del ahorro del contribuyente en
  # régimen de tributación individual (Manual de Renta 2025, «Por inversión en vivienda
  # habitual»: casillas [0435] y [0460] «de su declaración en régimen de tributación
  # individual»), también cuando la declaración sea conjunta (art. 2.3).
  input general_tax_base content money
  input savings_tax_base content money
  input taxpayer_completed_age content integer
  internal contributor_tax_base content money
  internal applicable_rate content decimal
  internal limited_base content money
  output primary_residence_investment_deduction content money
```

###### Artículo 14. Deducción por inversión en vivienda habitual.

Sin perjuicio de la aplicación en el tramo autonómico de la deducción por inversión en vivienda habitual contemplada en la normativa estatal del impuesto sobre la renta de las personas físicas, se establece una deducción por las cantidades satisfechas en el periodo impositivo por la adquisición de la vivienda que constituya o vaya a constituir la residencia habitual del contribuyente, en los mismos términos y siempre que concurran los mismos requisitos exigidos en el artículo 68.1 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, según redacción vigente el 1 de enero de 2012.

El porcentaje de deducción aplicable será el que corresponda de los siguientes:

– Si la renta es inferior a 26.035 euros: el 5%.

– Si la renta es igual o superior a 26.035 euros e inferior a 46.455 euros: el 3,5%.

Los citados porcentajes serán del 5,5% y del 4%, respectivamente, si el contribuyente es menor de 40 años.

La base máxima de esta deducción será de 6.000 euros anuales.

El primer párrafo remite al art. 68.1 LIRPF «según redacción vigente el 1 de enero de 2012», cuyos
requisitos son precondiciones del llamador (decisiones 1 y 11); el segundo fija los cuatro porcentajes
(decisiones 4 a 6); el párrafo final, la base máxima de 6.000 euros (decisión 7).

```catala
scope CanariasPrimaryResidenceInvestmentDeduction:
  # Art. 14, con el art. 2.3 del texto y el Manual de Renta 2025 («casillas [0435] y [0460] de su
  # declaración en régimen de tributación individual»): la «renta» de la tabla es la base imponible
  # general más la del ahorro del contribuyente. Las dos bases se suman con su signo, como manda el
  # ADR 003 §4.1 para las magnitudes de los arts. 48 y 49 LIRPF; el suelo `$0` opera donde la
  # deducción podría nacer negativa, en `limited_base` y en la salida (decisión 4).
  label contributor_tax_base_art_14
  definition contributor_tax_base equals general_tax_base + savings_tax_base

  # Art. 14, párrafo segundo: la tabla fija porcentaje solo hasta 46.455 euros de renta, de modo que
  # por encima de ese umbral no hay deducción autonómica. Es la regla general y las cuatro ramas de
  # la tabla son excepciones encadenadas, nunca hermanas (ADR 003 §4.3), con condiciones disjuntas.
  label no_rate_above_income_threshold_art_14
  definition applicable_rate equals 0.00

  # «– Si la renta es igual o superior a 26.035 euros e inferior a 46.455 euros: el 3,5%», con 40
  # años cumplidos o más: el extremo inferior entra con `>=` y el superior queda fuera con `<`
  # (ADR 003 §1.1).
  label rate_second_bracket_from_40_art_14
  exception no_rate_above_income_threshold_art_14
  definition applicable_rate
  under condition
    contributor_tax_base >= $26,035.00
    and contributor_tax_base < $46,455.00
    and taxpayer_completed_age >= 40
  consequence equals 0.035

  # «Los citados porcentajes serán del 5,5% y del 4%, respectivamente, si el contribuyente es menor
  # de 40 años»: el 4 % sustituye al 3,5 % del mismo tramo.
  label rate_second_bracket_under_40_art_14
  exception rate_second_bracket_from_40_art_14
  definition applicable_rate
  under condition
    contributor_tax_base >= $26,035.00
    and contributor_tax_base < $46,455.00
    and taxpayer_completed_age < 40
  consequence equals 0.04

  # «– Si la renta es inferior a 26.035 euros: el 5%», con 40 años cumplidos o más.
  label rate_first_bracket_from_40_art_14
  exception rate_second_bracket_under_40_art_14
  definition applicable_rate
  under condition
    contributor_tax_base < $26,035.00
    and taxpayer_completed_age >= 40
  consequence equals 0.05

  # «Los citados porcentajes serán del 5,5% … si el contribuyente es menor de 40 años»: «menor de 40
  # años» es `taxpayer_completed_age < 40` con la edad cumplida (ADR 002 y ADR 003 §1.1): quien los
  # ha cumplido queda en el 5 % o en el 3,5 %.
  label rate_first_bracket_under_40_art_14
  exception rate_first_bracket_from_40_art_14
  definition applicable_rate
  under condition
    contributor_tax_base < $26,035.00
    and taxpayer_completed_age < 40
  consequence equals 0.055

  # Art. 14, párrafo final: «La base máxima de esta deducción será de 6.000 euros anuales». La cota
  # recae sobre la cantidad satisfecha antes del porcentaje (decisión 7) y una cantidad negativa deja
  # la base en `$0` (ADR 003 §4.1).
  label limited_base_art_14
  definition limited_base equals
    Money.max of $0, (Money.min of investment_amount, ($6,000.00))

  # Único paso a `money` de toda la cadena del art. 14 (ADR 003 §3.d): el tipo en `decimal`
  # (ADR 003 §3.a) por la base limitada, con un solo redondeo al céntimo, y el suelo `$0` de toda
  # deducción en cuota (ADR 003 §4.1).
  definition primary_residence_investment_deduction equals
    Money.max of $0,
      ($1.00 * (applicable_rate * (decimal of limited_base)))
```

## Artículo 14 quater. Límite en las deducciones de los artículos 6, 14, 14-bis y 14-ter.

###### Artículo 14 quater. Límite en las deducciones de los artículos 6, 14, 14-bis y 14-ter.

El importe de las deducciones previstas en los artículos 6, 14, 14-bis y 14-ter del presente texto refundido no podrá superar el 15 por 100 de la cuota íntegra autonómica.

El tope conjunto del 15 por 100 recae sobre la suma de las deducciones de los arts. 6, 14, 14 bis y 14
ter y se reparte a prorrata cuando la supera (ADR 006 §4). No es una magnitud de ninguno de los dos
*scope* de este módulo: lo declara y lo aplica el ticket `W2-CA-07`
(`Canarias_home_works_deductions`), que regula los arts. 14 bis y 14 ter (decisión 10).
