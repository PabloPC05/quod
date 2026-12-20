> Module LaRioja_transitional_home_deductions
> Using Fiscal_types

# W2-LR-14 — Deducciones transitorias por rehabilitación y por adquisición o construcción de vivienda habitual (DT 1.ª a y b, DT 2.ª)

Las dos deducciones del régimen transitorio de vivienda que La Rioja mantiene para quienes las
hubieran consolidado: el 5, el 7 o el 2 por 100 de las cantidades satisfechas en el ejercicio por la
rehabilitación de la vivienda habitual (letra a de la disposición transitoria primera) y el 3 o el 5
por 100 de las satisfechas por su adquisición o construcción (letra b). La letra a) tiene por base
máxima los 9.040 euros íntegros de la disposición transitoria segunda 3 —la minoración de la
disposición transitoria segunda 2 no la alcanza (ADR 009 §7)— y publica además la base que consume,
porque esa misma disposición transitoria segunda 3 la descuenta de la base conjunta de la deducción
por obras de adecuación para personas con discapacidad (`LaRiojaDisabilityHomeWorksDeduction`,
W2-LR-15). La letra b) sí minora los 9.040 euros en la base estatal de la deducción por inversión en
vivienda habitual de la disposición transitoria decimoctava de la Ley 35/2006 (disposición transitoria
segunda 2). El *scope* de rehabilitación recibe la
modalidad de tributación y el de adquisición no, y los dos reciben el límite de base liquidable ya
resuelto por la letra común de la comunidad (`LaRiojaDeductionsIncomeLimits`, W2-LR-03).

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (norma
`CCAA_LA_RIOJA` del `sources/MANIFEST.json`, BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`, SHA-256
`5ba12b8ff098152cd41dbe099c455b6928104765d29cba11400dfe34122bee16`): líneas 1823 a 1838 para la letra
a) de la disposición transitoria primera —el bloque fijado cierra con el encabezado de la letra b) y su
remisión a la normativa estatal de 2012, porque así lo fijaron los `source_lines`—, líneas 1839 a 1849
para la letra b) —arranca en su apartado 1.º y cierra con el encabezado y los dos primeros párrafos de
la letra c), la segunda vivienda en el medio rural, que se implementa en su propio ticket `W2-LR-16` y
no se modela aquí— y líneas 1873 a 1882 para la disposición transitoria segunda completa. Son las 37
líneas exactas de los `source_lines` del ticket. Ninguna de ellas empieza por `>`, de modo que no hay
que retirar el `>` inicial de ninguna nota de consolidación `<small>`: los tres bloques no traen
ninguna.

`docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §15 fija para esta comunidad que el «límite
máximo» de la normativa estatal de 2012 recae sobre la base y no sobre el resultado, y que el
porcentaje se aplica después; §14 fija que la residencia habitual en la comunidad la resuelve el
llamador antes de invocar el *scope* y no es una entrada. Las deducciones de las letras a) y b) son
exactamente las que el art. 32.11.3 declara incompatibles con la deducción por inversión en vivienda
habitual de los jóvenes que adquirieron o rehabilitaron antes del 1 de enero de 2013: esa
incompatibilidad se modela en `LaRiojaYoungHomeInvestmentDeduction` (W2-LR-10) como hecho del
llamador y este módulo no añade ninguna exclusión que el texto no declare.

## Decisiones de modelado

1. **Los tres porcentajes de la letra a) son incompatibles entre sí y se resuelven con
   `label`/`exception` encadenadas.** «Los jóvenes ... podrán deducir el 5 %» (apartado 1.º), «Los
   jóvenes ... cuya base liquidable general ... no exceda de 18.030 euros ... podrán aplicar un
   porcentaje de deducción del 7 %» (2.º) y «El resto de contribuyentes ... podrán deducirse el 2 %»
   (3.º) son tipos alternativos de la misma magnitud, como dice el Manual de Renta 2025 —«los
   diferentes porcentajes son incompatibles entre sí»—, y la spec congelada los encierra en el campo
   `internal applicable_rate`. Se modelan como una cadena de prelación: el 2 % es la regla general —el
   «resto de contribuyentes»—, el 5 % su única `exception` con condición positiva `young_taxpayer` y
   el 7 % la `exception` del 5 % con condición positiva `young_taxpayer and income_limit_met`. No hay
   ningún `not` que silencie un `Conflict` y las tres ramas nunca son hermanas (`AGENTS.md` §1.2 y
   ADR 003 §4.3).
2. **La letra b) no tiene tramo general y quien no es joven no deduce.** El precepto es una
   «Deducción **para los jóvenes**»: el 3 % (apartado 1.º) y el 5 % (2.º) agotan los supuestos, de modo
   que la regla general del *scope* es `applicable_rate = 0.00` y el derecho del apartado 1.º entra
   como su `exception` con condición positiva `young_taxpayer`, encadenando el 5 % sobre el 3 % con
   `young_taxpayer and income_limit_met`. Es el mismo patrón que el módulo de Canarias del art. 14 usa
   para su tramo sin derecho.
3. **«Joven» es `completed_age < 36` a la finalización del periodo impositivo (ADR 002 y ADR 003
   §1.3).** La disposición transitoria segunda 4 define el término: «tendrá la consideración de
   "joven" aquel contribuyente que no haya cumplido los 36 años de edad a la finalización del periodo
   impositivo». La edad se computa en años cumplidos con `Fiscal_types.CompletedAge` tomando
   `accrual_date` como fecha de referencia, que es la fecha de devengo del art. 12.2 LIRPF y coincide
   con el último día del periodo: quien cumple los 36 ese mismo día ya no es joven y quien los cumple
   al día siguiente sí.
4. **La base máxima es la de cada letra —9.040 euros íntegros en la a) y 9.040 euros menos la base
   estatal de la disposición transitoria decimoctava en la b)— y recae sobre la base, no sobre la
   deducción.** La disposición transitoria segunda 2 manda minorar «la cantidad de 9.040 euros en
   aquellas cantidades que constituyan para el contribuyente la base de la deducción por inversión en
   vivienda habitual contemplada en la disposición transitoria decimoctava de la Ley 35/2006», pero lo
   ciñe a las deducciones de «las letras b) y c) de la disposición transitoria primera»: la
   rehabilitación es la letra a) y su tope es el de la disposición transitoria segunda 3, sin
   minoración (ADR 009 §7). En la letra b) una diferencia negativa no genera base, así que el
   resultado se acota en `$0`. El tope se aplica antes del porcentaje —ADR 006 §15, con el precedente
   de Andalucía del ADR 004 §4 y las `rounding_notes` del ticket— y la base de la deducción es el
   mínimo entre la cantidad satisfecha y ese tope.
5. **En la letra b), la base estatal que se resta nunca puede ser negativa, para que el tope no crezca
   por encima de los 9.040 euros.** La base de la disposición transitoria decimoctava es una base de
   deducción y no admite signo; un dato negativo del llamador se acota en `$0` antes de la resta
   (ADR 003 §4.1). Sin
   esa acotación, una base negativa elevaría el máximo legal por encima de los 9.040 euros que el
   precepto fija.
6. **La letra a) publica la base que consume, para el tope conjunto de la disposición transitoria
   segunda 3.** «La base máxima anual conjunta de las deducciones por rehabilitación de vivienda
   habitual y por obras de adecuación de vivienda habitual para personas con discapacidad, reguladas
   en las letras a) y d) de la disposición transitoria primera, se establece en 9.040 euros»: la
   salida `transitional_rehabilitation_deduction_base` es la base de la deducción ya acotada, que
   `LaRiojaDisabilityHomeWorksDeduction` (W2-LR-15) resta de 9.040 euros antes de aplicar su 15 %. Es
   el único punto de la comunidad en que un *scope* consume la base de otro para repartir un tope, y
   por eso el orden de ejecución del ticket es `W2-LR-14` antes que `W2-LR-15`.
7. **Un solo redondeo por deducción (ADR 003 §3.d.1).** El tipo se lleva en `decimal`, el producto se
   compone sobre la base ya acotada `decimal of` y la conversión a `money` es única, en el producto
   final: no hay dos productos ni dos divisiones encadenados sobre `money` en ningún punto del módulo.
8. **Suelo en `$0` en la base máxima, en la base de la deducción y en la salida (ADR 003 §4.1).** Una
   cantidad satisfecha negativa es un dato fuera de contrato del llamador y no puede producir una
   deducción negativa —que aumentaría la cuota en lugar de minorarla— ni ampliar la base por encima
   del tope legal.
9. **El límite de base liquidable de la letra común entra como hecho del llamador.** Los umbrales de
   18.030 euros en tributación individual, 30.050 en conjunta y 1.800 de base liquidable del ahorro
   son la letra común de la comunidad (`LaRiojaDeductionsIncomeLimits`, W2-LR-03), que además elige el
   umbral según la modalidad de tributación: duplicarlos aquí daría dos lecturas del mismo precepto,
   así que los dos *scope* reciben `income_limit_met` y no re-limitan nada. El 7 % de la letra a) y el
   5 % de la letra b) son los únicos tramos que lo exigen; el 5 % de la letra a) y el 3 % de la letra
   b) no dependen de la renta.
10. **`filing_mode` se declara en el *scope* de rehabilitación pero no interviene en ninguna
    aritmética.** La modalidad de tributación es la que elige el umbral de 18.030 / 30.050 euros, y esa
    elección la hace `LaRiojaDeductionsIncomeLimits` (W2-LR-03) antes de entregar `income_limit_met`;
    en tributación conjunta las cantidades de cada contribuyente se atribuyen en la unidad familiar y
    el *scope* recibe ya las que corresponden al contribuyente con derecho. El *scope* de adquisición
    no la declara, y el de rehabilitación la recibe porque la spec congelada la incluye: el contrato de
    la entrada lo deja escrito y el módulo no la usa para decidir ningún tipo.
11. **Los requisitos de hecho del régimen transitorio son precondiciones del llamador (ADR 003 §4.2 y
    ADR 006 §14).** El llamador acredita antes de entregar las cantidades y la edad: la residencia
    habitual, a efectos fiscales, en La Rioja —que decide la capa autonómica del art. 72 LIRPF—, la
    localización de la vivienda en la comunidad, el carácter de vivienda habitual, haber satisfecho
    cantidades con anterioridad al 1 de enero de 2013 con las obras terminadas antes del 1 de enero de
    2017 (letra a, apartado 4.º) o haber adquirido la vivienda antes de esa fecha o satisfecho
    cantidades para su construcción con las obras terminadas en el plazo de cuatro años (letra b,
    apartado 3.º), haber practicado la deducción estatal por rehabilitación o por inversión en
    vivienda habitual en un periodo impositivo devengado antes del 1 de enero de 2013 —salvo la
    salvedad del art. 68.1.2.º de la Ley 35/2006 en su redacción vigente a 31 de diciembre de 2012—,
    el aumento del patrimonio comprobado al finalizar el periodo y la minoración de la base por las
    viviendas habituales anteriores y por la ganancia patrimonial exenta por reinversión.
12. **Sin excepciones por incompatibilidad entre las dos letras.** La letra a) y la letra b) recaen
    sobre conceptos distintos —rehabilitación y adquisición o construcción— y el texto no declara
    ninguna incompatibilidad entre ellas ni con la letra c); las incompatibilidades que el legislador
    riojano sí declara son las del art. 32.11.3 y la de la disposición adicional segunda, que
    pertenecen al llamador (ADR 006 §12). El módulo publica sus tres importes sin condicionarlos a los
    de ningún otro *scope*.

## Interfaz

La `catala-metadata` congelada por el Planner para `docs/wave2_backlog/la_rioja.json` (ticket
`W2-LR-14`, artículos La Rioja DT 1.ª a), La Rioja DT 1.ª b) y La Rioja DT 2.ª; huella
`0b3a744fd03f461d8e3b7983d40166cca232a0c1d0193e06d1c395fbf7917074`) se reproduce completa y sin
cambios. No lleva sub-scopes: los dos `scope` del ticket se implementan directamente en este módulo.

```catala-metadata
declaration scope LaRiojaTransitionalRehabilitationDeduction:
  # Disposición transitoria primera a) de la Ley 10/2017: «Los jóvenes ... podrán deducir el 5 %
  # de las cantidades satisfechas en el ejercicio en la rehabilitación de aquella vivienda que,
  # radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia
  # habitual»; «Los jóvenes ... cuya base liquidable general ... no exceda de 18.030 euros en
  # tributación individual o de 30.050 euros en tributación conjunta ... podrán aplicar un
  # porcentaje de deducción del 7 %»; «El resto de contribuyentes ... podrán deducirse el 2 %».
  # «los diferentes porcentajes son incompatibles entre sí» (Manual de Renta 2025): se resuelven
  # con `label`/`exception` en este scope.
  input amounts_satisfied content money
  input taxpayer_birth_date content date
  input accrual_date content date
  input filing_mode content Fiscal_types.FilingMode
  # Disposición transitoria segunda 3: «La base máxima anual conjunta de las deducciones por
  # rehabilitación de vivienda habitual y por obras de adecuación de vivienda habitual para
  # personas con discapacidad, reguladas en las letras a) y d) de la disposición transitoria
  # primera, se establece en 9.040 euros».
  # La minoración de la disposición transitoria segunda 2 no alcanza a esta letra a): el precepto
  # la ciñe a las deducciones de «las letras b) y c) de la disposición transitoria primera», de
  # modo que el scope no recibe la base estatal y su base máxima son los 9.040 euros íntegros
  # (ADR 009 §7).
  # El 7 % exige el límite de base liquidable de la letra común (W2-LR-03).
  input income_limit_met content boolean
  internal young_taxpayer content boolean
  internal maximum_base content money
  internal deduction_base content money
  internal applicable_rate content decimal
  output transitional_rehabilitation_deduction content money
  # Base consumida, que la disposición transitoria segunda 3 descuenta de la base conjunta de la
  # deducción por obras de adecuación para personas con discapacidad (W2-LR-15).
  output transitional_rehabilitation_deduction_base content money

declaration scope LaRiojaTransitionalAcquisitionDeduction:
  # Disposición transitoria primera b): «Los jóvenes ... podrán deducir el 3 % de las cantidades
  # satisfechas en el ejercicio en la adquisición de aquella vivienda que, radicando en la
  # Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual»;
  # «Los jóvenes ... cuya base liquidable general ... no exceda de 18.030 euros en tributación
  # individual o de 30.050 euros en tributación conjunta ... podrán aplicar un porcentaje de
  # deducción del 5 %».
  input amounts_satisfied content money
  input taxpayer_birth_date content date
  input accrual_date content date
  # Disposición transitoria segunda 2: la misma base máxima de 9.040 euros minorada en la base
  # estatal de la disposición transitoria decimoctava de la Ley 35/2006.
  input state_home_investment_deduction_base content money
  input income_limit_met content boolean
  internal young_taxpayer content boolean
  internal maximum_base content money
  internal deduction_base content money
  internal applicable_rate content decimal
  output transitional_acquisition_deduction content money
```

## Disposición transitoria primera, letra a). Deducción por rehabilitación de vivienda habitual

a) Deducción por las cantidades invertidas durante el ejercicio en obras de rehabilitación de vivienda habitual en La Rioja.

Siempre que se cumplan los requisitos para tener derecho a la deducción estatal por obras de rehabilitación en vivienda habitual establecidos en la disposición transitoria decimoctava.1 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

1.º Los jóvenes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja podrán deducir el 5% de las cantidades satisfechas en el ejercicio en la rehabilitación de aquella vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual.

2.º Los jóvenes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja, cuya base liquidable general, sometida a tributación según el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro, sometida a tributación según el artículo 50, no supere los 1.800 euros, podrán aplicar un porcentaje de deducción del 7 % de las cantidades satisfechas en el ejercicio en la rehabilitación de aquella vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual.

3.º El resto de contribuyentes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja podrán deducirse el 2 % de las cantidades satisfechas en el ejercicio en la rehabilitación de aquella vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual.

4.º Solo tendrán derecho a la presente deducción los contribuyentes mencionados en los puntos anteriores que hubieran satisfecho cantidades con anterioridad al 1 de enero de 2013 por obras de rehabilitación de la vivienda habitual, siempre que las mismas estén terminadas antes del 1 de enero de 2017. En todo caso, resultará necesario que el contribuyente hubiera practicado la deducción por rehabilitación en vivienda habitual en un periodo impositivo devengado antes del 1 de enero de 2013, salvo que hubiera resultado de aplicación lo dispuesto en el artículo 68.1.2.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, en su redacción vigente a 31 de diciembre de 2012, relativo a los límites de la aplicación de la deducción por adquisición o rehabilitación de otras viviendas habituales anteriores y por la generación de una ganancia patrimonial exenta por reinversión, que impiden la práctica de la deducción por rehabilitación de la nueva en tanto no se superen determinados importes detallados en dicho artículo.

b) Deducción para los jóvenes con residencia habitual en la Comunidad Autónoma de La Rioja por las cantidades invertidas en el ejercicio en la adquisición o construcción de vivienda habitual en La Rioja.

Siempre que se cumplan los requisitos para tener derecho a la deducción estatal por inversión en adquisición o construcción de vivienda habitual establecidos en la disposición transitoria decimoctava.1 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

La letra a) fija tres porcentajes alternativos —5, 7 y 2 por 100—, la remisión de sus apartados 1.º y
2.º a los requisitos de hecho del régimen transitorio y la exigencia común del apartado 4.º (decisión
11). El *scope* resuelve la elección del tipo con `label`/`exception` encadenadas (decisión 1); la
base máxima y la base de la deducción, con la disposición transitoria segunda 2 (decisiones 4, 5 y 8);
y la base consumida, con el tope conjunto de la disposición transitoria segunda 3 (decisión 6). El
bloque transcrito cierra con el encabezado de la letra b) y su remisión a la normativa estatal de 2012,
que se leen como apertura del bloque siguiente.

```catala
scope LaRiojaTransitionalRehabilitationDeduction:
  # Contrato de las entradas:
  # -- amounts_satisfied: money. Disposición transitoria primera a), apartados 1.º a 3.º: «las
  #    cantidades satisfechas en el ejercicio en la rehabilitación de aquella vivienda que, radicando
  #    en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual».
  #    El llamador entrega la cantidad satisfecha en el ejercicio por las obras de rehabilitación de
  #    la vivienda habitual situada en La Rioja, ya atribuida al declarante cuando la vivienda sea
  #    común y ya acreditados los requisitos del apartado 4.º —haber satisfecho cantidades antes del
  #    1 de enero de 2013 con las obras terminadas antes del 1 de enero de 2017 y haber practicado la
  #    deducción estatal en un periodo devengado antes de esa fecha, salvo el art. 68.1.2.º de la Ley
  #    35/2006 en su redacción a 31 de diciembre de 2012—, el carácter de vivienda habitual y la
  #    residencia habitual en La Rioja (decisión 11).
  # -- taxpayer_birth_date y accrual_date: date. Disposición transitoria segunda 4: «tendrá la
  #    consideración de "joven" aquel contribuyente que no haya cumplido los 36 años de edad a la
  #    finalización del periodo impositivo»; la edad se computa en años cumplidos a `accrual_date`,
  #    que es esa fecha (decisión 3).
  # -- filing_mode: Fiscal_types.FilingMode. Modalidad de tributación de la declaración, opción del
  #    contribuyente (arts. 83 y 84 LIRPF). El umbral de 18.030 euros en tributación individual y de
  #    30.050 en conjunta lo elige `LaRiojaDeductionsIncomeLimits` (W2-LR-03) antes de entregar
  #    `income_limit_met`, de modo que el *scope* no la usa para decidir ningún tipo (decisión 10).
  # -- La base estatal de la deducción por inversión en vivienda habitual **no** es entrada de este
  #    *scope*: la minoración de la disposición transitoria segunda 2 solo alcanza a las deducciones de
  #    «las letras b) y c) de la disposición transitoria primera» y la rehabilitación es la letra a)
  #    (ADR 009 §7 y decisión 4).
  # -- income_limit_met: boolean. Disposición transitoria primera a), apartado 2.º: «cuya base
  #    liquidable general ... no exceda de 18.030 euros en tributación individual o de 30.050 euros en
  #    tributación conjunta, siempre que la base liquidable del ahorro ... no supere los 1.800 euros».
  #    Es la letra común de la comunidad (`LaRiojaDeductionsIncomeLimits`, W2-LR-03), ya resuelta
  #    (decisión 9).

  # Disposición transitoria segunda 4: «tendrá la consideración de "joven" aquel contribuyente que no
  # haya cumplido los 36 años de edad a la finalización del periodo impositivo». `accrual_date` es esa
  # fecha —el art. 12.2 LIRPF devenga el impuesto el último día del periodo—, así que «no haya
  # cumplido los 36 años» es `completed_age < 36` con la edad cumplida a esa fecha (ADR 002 y ADR 003
  # §1.3): quien los cumple el día del devengo ya no es joven.
  definition young_taxpayer equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age < 36

  # Disposición transitoria segunda 3: «La base máxima anual conjunta de las deducciones por
  # rehabilitación de vivienda habitual y por obras de adecuación de vivienda habitual para personas
  # con discapacidad, reguladas en las letras a) y d) de la disposición transitoria primera, se
  # establece en 9.040 euros». La base máxima de esta letra es esa cantidad íntegra: la minoración de
  # la disposición transitoria segunda 2 alcanza solo a «las letras b) y c) de la disposición
  # transitoria primera» (ADR 009 §7 y decisión 4), así que el *scope* no recibe la base estatal y el
  # tope se aplica a la base y no al resultado (ADR 006 §15).
  definition maximum_base equals $9,040.00

  # Disposición transitoria primera a): la base de la deducción son «las cantidades satisfechas en el
  # ejercicio» sin superar la base máxima de la disposición transitoria segunda 3. `Money.min` es una
  # comparación exacta entre importes (ADR 003 §3.b) y el suelo en `$0` cubre una cantidad satisfecha
  # negativa (ADR 003 §4.1 y decisión 8).
  definition deduction_base equals
    Money.max of $0, (Money.min of (amounts_satisfied, maximum_base))

  # Disposición transitoria primera a), apartado 3.º: «El resto de contribuyentes con residencia
  # habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja podrán deducirse el 2 %». Es la
  # regla general del tipo, sin condición, y los dos tramos de jóvenes entran como sus excepciones
  # encadenadas (decisión 1).
  label resto_de_contribuyentes_dos_por_ciento_dt_primera_a_3
  definition applicable_rate equals 0.02

  # Disposición transitoria primera a), apartado 1.º: «Los jóvenes con residencia habitual, a efectos
  # fiscales, en la Comunidad Autónoma de La Rioja podrán deducir el 5 % de las cantidades satisfechas
  # en el ejercicio en la rehabilitación de aquella vivienda que ... constituya o vaya a constituir su
  # residencia habitual». Sustituye al 2 % del «resto de contribuyentes», no lo incrementa (decisión
  # 1), y no depende de la renta.
  label jovenes_cinco_por_ciento_dt_primera_a_1
  exception resto_de_contribuyentes_dos_por_ciento_dt_primera_a_3
  definition applicable_rate
  under condition young_taxpayer
  consequence equals 0.05

  # Disposición transitoria primera a), apartado 2.º: «Los jóvenes ... cuya base liquidable general
  # ... no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta,
  # siempre que la base liquidable del ahorro ... no supere los 1.800 euros, podrán aplicar un
  # porcentaje de deducción del 7 %». Es el 5 % del apartado 1.º más el límite de renta de la letra
  # común (W2-LR-03), así que excepciona al 5 % y nunca es hermano suyo (decisión 1).
  label jovenes_con_limite_de_renta_siete_por_ciento_dt_primera_a_2
  exception jovenes_cinco_por_ciento_dt_primera_a_1
  definition applicable_rate
  under condition (young_taxpayer and income_limit_met)
  consequence equals 0.07

  # Disposición transitoria segunda 3: «La base máxima anual conjunta de las deducciones por
  # rehabilitación de vivienda habitual y por obras de adecuación de vivienda habitual para personas
  # con discapacidad, reguladas en las letras a) y d) de la disposición transitoria primera, se
  # establece en 9.040 euros». La base que consume esta letra es la de la deducción ya acotada, y es
  # la magnitud que `LaRiojaDisabilityHomeWorksDeduction` (W2-LR-15) resta de los 9.040 euros antes de
  # aplicar su 15 % (decisión 6).
  definition transitional_rehabilitation_deduction_base equals deduction_base

  # Disposición transitoria primera a): el tipo ya elegido por la cadena de excepciones por la base ya
  # acotada. El producto se compone sobre `decimal` y la conversión a `money` es única, en este último
  # paso (ADR 003 §3.d.1 y decisión 7); el suelo en `$0` cierra la acotación del resultado, porque una
  # deducción en cuota nunca es negativa (ADR 003 §4.1 y decisión 8).
  definition transitional_rehabilitation_deduction equals
    Money.max of $0,
      ($1.00 * (applicable_rate * (decimal of deduction_base)))
```

## Disposición transitoria primera, letra b). Deducción por adquisición o construcción de vivienda habitual de los jóvenes

1.º Los jóvenes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja podrán deducir el 3 % de las cantidades satisfechas en el ejercicio en la adquisición de aquella vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual.

2.º Los jóvenes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja, cuya base liquidable general, sometida a tributación según el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro, sometida a tributación según el artículo 50, no supere los 1.800 euros, podrán aplicar un porcentaje de deducción del 5 % de las cantidades satisfechas en el ejercicio en la adquisición de aquella vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual.

3.º Solo tendrán derecho a la presente deducción los contribuyentes mencionados en los puntos anteriores que hubieran adquirido su vivienda habitual antes del 1 de enero de 2013 o satisfecho cantidades con anterioridad a dicha fecha para la construcción de la misma. En este último supuesto, salvo las ampliaciones excepcionales contempladas en la normativa del impuesto en vigor a 31 de diciembre de 2012, las obras deberán finalizar antes del plazo de cuatro años desde el inicio de la inversión, conforme al régimen de deducción aplicable en caso de construcción de vivienda habitual. En todo caso, resultará necesario que el contribuyente hubiera practicado la deducción por inversión en vivienda habitual en un periodo impositivo devengado antes del 1 de enero de 2013, salvo que hubiera resultado de aplicación lo dispuesto en el artículo 68.1.2.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, en su redacción vigente a 31 de diciembre de 2012, relativo a los límites de la aplicación de la deducción por adquisición o rehabilitación de otras viviendas habituales anteriores y por la generación de una ganancia patrimonial exenta por reinversión, que impiden la práctica de la deducción por adquisición de la nueva en tanto no se superen los importes detallados en dicho artículo.

c) Deducción por adquisición o rehabilitación de segunda vivienda en el medio rural, siempre que la adquisición sea anterior al 1 de enero de 2013 o se hayan satisfecho cantidades para la rehabilitación de la misma con anterioridad a dicha fecha.

Los contribuyentes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja que adquieran o rehabiliten una vivienda que constituya su segunda residencia en cualquiera de los municipios que se relacionan en el anexo II de la presente ley, y siempre que dicho municipio sea diferente al de su vivienda habitual, podrán deducir el 8% de las cantidades invertidas durante el ejercicio para tal fin, con el límite anual de 450,76 euros. De esta deducción solo podrá beneficiarse una única vivienda distinta de la habitual por contribuyente.

Solo tendrán derecho a la presente deducción los contribuyentes que hubieran adquirido segunda vivienda en el medio rural antes del 1 de enero de 2013 o satisfecho cantidades para las obras de rehabilitación de la misma con anterioridad a dicha fecha, siempre que las mismas estén terminadas antes del 1 de enero de 2017.

La letra b) fija los dos porcentajes de los jóvenes —3 y 5 por 100— y la remisión de su apartado 3.º a
los requisitos de hecho del régimen transitorio (decisión 11). No tiene tramo general: quien no es
joven no deduce (decisión 2). La base máxima es la de la disposición transitoria segunda 2, la misma de
la letra a) (decisiones 4, 5 y 8). El bloque transcrito empieza en el apartado 1.º y cierra con el
encabezado y los dos primeros párrafos de la letra c) —la segunda vivienda en el medio rural, del
ticket `W2-LR-16`—, que se copian porque están en el rango fijado y aquí no se modelan.

```catala
scope LaRiojaTransitionalAcquisitionDeduction:
  # Contrato de las entradas:
  # -- amounts_satisfied: money. Disposición transitoria primera b), apartados 1.º y 2.º: «las
  #    cantidades satisfechas en el ejercicio en la adquisición de aquella vivienda que, radicando en
  #    la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual». El
  #    llamador entrega las cantidades satisfechas por la adquisición o construcción de la vivienda
  #    habitual situada en La Rioja, ya atribuidas al declarante cuando la vivienda sea común y ya
  #    acreditados los requisitos del apartado 3.º —haber adquirido la vivienda antes del 1 de enero
  #    de 2013 o satisfecho cantidades para su construcción antes de esa fecha con las obras terminadas
  #    en el plazo de cuatro años y haber practicado la deducción estatal en un periodo devengado
  #    antes de esa fecha, salvo el art. 68.1.2.º de la Ley 35/2006 en su redacción a 31 de diciembre
  #    de 2012—, el carácter de vivienda habitual y la residencia habitual en La Rioja (decisión 11).
  # -- taxpayer_birth_date y accrual_date: date. Disposición transitoria segunda 4: la consideración
  #    de «joven» es no haber cumplido los 36 años a la finalización del periodo impositivo, que es
  #    `accrual_date` (decisión 3).
  # -- state_home_investment_deduction_base: money. Disposición transitoria segunda 2, que nombra
  #    expresamente la letra b): la base estatal de la disposición transitoria decimoctava que se resta
  #    de los 9.040 euros, ya calculada por `PrimaryResidenceTransitionalDeduction` (W1-16). No admite
  #    signo (decisión 5).
  # -- income_limit_met: boolean. Disposición transitoria primera b), apartado 2.º: «cuya base
  #    liquidable general ... no exceda de 18.030 euros en tributación individual o de 30.050 euros en
  #    tributación conjunta, siempre que la base liquidable del ahorro ... no supere los 1.800 euros».
  #    Letra común de la comunidad (`LaRiojaDeductionsIncomeLimits`, W2-LR-03), ya resuelta
  #    (decisión 9).

  # Disposición transitoria segunda 4: «no haya cumplido los 36 años de edad a la finalización del
  # periodo impositivo», con la misma regla que la letra a): `completed_age < 36` a la fecha de devengo
  # (ADR 002 y ADR 003 §1.3; decisión 3).
  definition young_taxpayer equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age < 36

  # Disposición transitoria segunda 2: «minorar la cantidad de 9.040 euros» en la base estatal de la
  # disposición transitoria decimoctava, con las mismas dos acotaciones que la letra a) —la base que se
  # resta no admite signo y la diferencia negativa no genera base—, porque el tope es el mismo y recae
  # sobre la base y no sobre el resultado (ADR 006 §15; decisiones 4, 5 y 8).
  definition maximum_base equals
    Money.max of $0,
      ($9,040.00 - (Money.max of $0, state_home_investment_deduction_base))

  # Disposición transitoria primera b): la base de la deducción son las cantidades satisfechas, sin
  # superar la base máxima, y una cantidad negativa no puede ampliarla (ADR 003 §4.1; decisión 8).
  definition deduction_base equals
    Money.max of $0, (Money.min of (amounts_satisfied, maximum_base))

  # Disposición transitoria primera b): la deducción es «para los jóvenes», de modo que sin menos de 36
  # años no hay derecho y el tipo es cero. Es la regla general del *scope*, sin condición, y el derecho
  # del apartado 1.º entra como su `exception` con condición positiva (`AGENTS.md` §1.2 y decisión 2).
  label sin_derecho_a_la_deduccion_transitoria_por_adquisicion_dt_primera_b
  definition applicable_rate equals 0.00

  # Disposición transitoria primera b), apartado 1.º: «Los jóvenes con residencia habitual, a efectos
  # fiscales, en la Comunidad Autónoma de La Rioja podrán deducir el 3 % de las cantidades satisfechas
  # en el ejercicio en la adquisición de aquella vivienda que ... constituya o vaya a constituir su
  # residencia habitual». No depende de la renta (decisión 2).
  label jovenes_tres_por_ciento_dt_primera_b_1
  exception sin_derecho_a_la_deduccion_transitoria_por_adquisicion_dt_primera_b
  definition applicable_rate
  under condition young_taxpayer
  consequence equals 0.03

  # Disposición transitoria primera b), apartado 2.º: «Los jóvenes ... cuya base liquidable general
  # ... no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta,
  # siempre que la base liquidable del ahorro ... no supere los 1.800 euros, podrán aplicar un
  # porcentaje de deducción del 5 %». Es el 3 % del apartado 1.º más el límite de renta, así que
  # excepciona al 3 % y nunca es hermano suyo (decisión 2).
  label jovenes_con_limite_de_renta_cinco_por_ciento_dt_primera_b_2
  exception jovenes_tres_por_ciento_dt_primera_b_1
  definition applicable_rate
  under condition (young_taxpayer and income_limit_met)
  consequence equals 0.05

  # Disposición transitoria primera b): el tipo ya elegido por la cadena de excepciones por la base ya
  # acotada, con una sola conversión a `money` en el último paso (ADR 003 §3.d.1 y decisión 7) y el
  # suelo en `$0` que cierra la acotación del resultado (ADR 003 §4.1 y decisión 8).
  definition transitional_acquisition_deduction equals
    Money.max of $0,
      ($1.00 * (applicable_rate * (decimal of deduction_base)))
```

## Disposición transitoria segunda. Requisitos de aplicación de las deducciones

###### Disposición transitoria segunda. Requisitos de aplicación de las deducciones autonómicas a aplicar sobre la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas, reguladas en la disposición transitoria primera.

1\. Para tener derecho a las deducciones autonómicas regulada en las letras a), b) y c) de la disposición transitoria primera, se exigirá el cumplimiento de todos los requisitos que establecía la normativa estatal reguladora del impuesto sobre la renta de las personas físicas en su redacción vigente a 31 de diciembre de 2012, para los conceptos de vivienda habitual, adquisición y rehabilitación de la misma; y elementos que integran la base de la deducción aplicable, así como sobre comprobación de la situación patrimonial del contribuyente al finalizar el periodo de la imposición. En todo caso, los criterios establecidos en la disposición transitoria decimoctava de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, sobre deducción por inversión en vivienda habitual serán de obligado cumplimiento.

2\. La base máxima anual de las deducciones autonómicas para adquisición de vivienda y de segunda vivienda en el medio rural, reguladas en las letras b) y c) de la disposición transitoria primera, vendrá constituida por el importe resultante de minorar la cantidad de 9.040 euros en aquellas cantidades que constituyan para el contribuyente la base de la deducción por inversión en vivienda habitual contemplada en la disposición transitoria decimoctava de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio. A estos efectos, en la consideración de la base de la deducción no se tendrá en cuenta lo que corresponda, en su caso, por las obras e instalaciones de adecuación efectuadas por las personas con discapacidad a que se refiere la normativa estatal reguladora del impuesto sobre la renta de las personas físicas.

3\. La base máxima anual conjunta de las deducciones por rehabilitación de vivienda habitual y por obras de adecuación de vivienda habitual para personas con discapacidad, reguladas en las letras a) y d) de la disposición transitoria primera, se establece en 9.040 euros.

4\. A los efectos de la aplicación de las deducciones previstas en la disposición transitoria primera, tendrá la consideración de «joven» aquel contribuyente que no haya cumplido los 36 años de edad a la finalización del periodo impositivo. Asimismo, para tener la condición de «persona con discapacidad» deberán cumplirse los requisitos establecidos en el artículo 72.1 del Real Decreto 439/2007, de 30 de marzo, por el que se aprueba el Reglamento del Impuesto sobre la Renta de las Personas Físicas y se modifica el Reglamento de Planes y Fondos de Pensiones, aprobado por Real Decreto 304/2004, de 20 de febrero.

De los cuatro apartados de la disposición transitoria segunda, el módulo implementa el 2 —la base
máxima de 9.040 euros minorada en la base estatal de la disposición transitoria decimoctava de la Ley
35/2006, que el primer párrafo extiende a las letras b) y c) y la spec congelada aplica a los dos
*scope* de este ticket—, el 3 —la base máxima conjunta de las letras a) y d), que la letra a) publica
como base consumida— y el 4 —la consideración de «joven»—. El apartado 1, que remite a los requisitos
de la normativa estatal de 2012 y a la comprobación de la situación patrimonial, y la exclusión de las
cantidades destinadas a obras de adecuación por razón de discapacidad del apartado 2 son requisitos de
hecho: el llamador los acredita antes de entregar la cantidad satisfecha y la base estatal (decisión
11).
