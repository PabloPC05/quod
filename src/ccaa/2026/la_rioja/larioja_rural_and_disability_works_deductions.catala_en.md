> Module LaRioja_rural_and_disability_works_deductions
> Using Fiscal_types

# W2-LR-15 — Deducciones transitorias por segunda vivienda en el medio rural y por obras de adecuación de la vivienda habitual para personas con discapacidad (DT 1.ª c y d, DT 2.ª)

Las dos deducciones que el régimen transitorio riojano mantiene para quien consolidó el derecho antes
de 2013 y no versa sobre su vivienda habitual: el 8 por 100 de las cantidades invertidas en el
ejercicio en la segunda vivienda del medio rural, con el límite anual de 450,76 euros (letra c de la
disposición transitoria primera), y el 15 por 100 de las cantidades satisfechas en obras de adecuación
de la vivienda habitual para personas con discapacidad (letra d). La letra c) se acota con la base
máxima de la disposición transitoria segunda 2 —9.040 euros minorados en la base estatal de la
deducción por inversión en vivienda habitual de la disposición transitoria decimoctava de la
Ley 35/2006—; la letra d), con la base máxima conjunta de la disposición transitoria segunda 3, que
son esos mismos 9.040 euros compartidos con la deducción por rehabilitación de la letra a), cuya base
consumida publica `LaRiojaTransitionalRehabilitationDeduction` (W2-LR-14). Los dos *scope* son
independientes y no se llaman entre sí: cada uno recibe su base ya resuelta por el llamador.

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (norma
`CCAA_LA_RIOJA` del `sources/MANIFEST.json`, BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`, SHA-256
`5ba12b8ff098152cd41dbe099c455b6928104765d29cba11400dfe34122bee16`): líneas 1845 a 1849 para la
letra c) de la disposición transitoria primera —fuera del bloque que fijan los `source_lines` del
ticket, que arranca en 1850; se transcribe aquí porque es el artículo del primer *scope* y se abre con
la ruta y las líneas de su bloque—, líneas 1850 a 1870 para la letra d) —los apartados 1.º a 3.º y las
cuatro notas de consolidación `<small>`— y líneas 1873 a 1882 para la disposición transitoria segunda.
Son las 31 líneas exactas de los `source_lines`, más las cinco de la letra c). Cuatro de esas líneas
empiezan por `>` en `sources/`: son notas del BOE y se transcriben sin el `>` inicial, porque Catala
lee cualquier `>` a principio de línea como directiva de módulo. La quinta nota —la que añade el
apartado 3.º a la letra d)— cae en la línea 1871, fuera del rango fijado, y no se copia.

`docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §15 fija para esta comunidad que el «límite
máximo» de la normativa estatal de 2012 recae sobre la base y no sobre el resultado, y que el
porcentaje se aplica después; §14 fija que la residencia habitual en la comunidad la resuelve el
llamador antes de invocar el *scope* y no es una entrada. El Manual de Renta 2025 confirma las dos
magnitudes del precepto —«El límite máximo de deducción aplicable es de 450,76 euros anuales» y «La
base máxima de esta deducción conjuntamente con la de rehabilitación de vivienda habitual se establece
en 9.040 euros»—, que es la lectura que implementa el módulo.

## Decisiones de modelado

1. **El límite anual de 450,76 euros acota el resultado, no la base.** El precepto lo pone detrás del
   porcentaje y el Manual de Renta 2025 lo publica como límite de la deducción, así que se aplica con
   `Money.min` sobre el producto ya redondeado, igual que el tope de 452 euros del art. 32.2 en
   `LaRioja_small_municipality_home_deduction` (W2-LR-05). La base máxima de 9.040 euros de la
   disposición transitoria segunda 2 es, en cambio, un tope de base y se aplica antes del porcentaje
   (ADR 006 §15).
2. **El tope de la disposición transitoria segunda 3 es conjunto y se resta, no se prorratea.** Los
   9.040 euros de la letra d) son los mismos que los de la letra a) de la disposición transitoria
   primera: la base de la deducción por obras de adecuación es lo que queda de ellos después de la
   base que la rehabilitación ya consume, que `LaRiojaTransitionalRehabilitationDeduction` (W2-LR-14)
   publica como base consumida. No hay reparto entre las dos ni elección del llamador, y el orden
   —primero la letra a), después la letra d)— es el que impone que la letra d) reciba la base ya
   consumida como entrada.
3. **Suelo en `$0` en las dos bases y en los dos resultados (ADR 003 §4.1).** La magnitud que se resta
   de los 9.040 euros se acota en `$0` para que un dato negativo del llamador no eleve el tope legal
   por encima de los 9.040 euros; la diferencia se acota en `$0` porque una base máxima negativa no
   existe; la base de la deducción se acota en `$0` frente a una cantidad negativa, y el resultado se
   acota otra vez porque una deducción en cuota nunca es negativa.
4. **Un solo redondeo, sobre `decimal` (ADR 003 §3.d.1).** El 8 por 100 y el 15 por 100 se componen
   sobre `decimal` a partir de la base ya acotada y la conversión a `money` es única, en el producto
   final; no hay dos productos ni dos divisiones encadenados sobre `money`.
5. **Todo lo que el precepto exige como hecho entra como dato del llamador (ADR 006 §14).** La
   residencia habitual en La Rioja a efectos fiscales, la localización de la segunda vivienda en un
   municipio del anexo II distinto del de la vivienda habitual, su carácter de segunda residencia, la
   fecha de adquisición anterior al 1 de enero de 2013 o las cantidades satisfechas antes de esa fecha
   con las obras terminadas antes del 1 de enero de 2017, la regla de que solo una vivienda distinta
   de la habitual por contribuyente puede beneficiarse de la deducción, la condición de persona con
   discapacidad con los requisitos del art. 72.1 del Real Decreto 439/2007, el informe técnico del
   órgano competente del apartado 3.º, el concepto de obras de adecuación del art. 68.1.4.º de la
   Ley 35/2006 en su redacción a 31 de diciembre de 2012 y los requisitos de la normativa estatal de
   2012 de la disposición transitoria segunda 1 no son magnitudes que el *scope* calcule.
6. **Sin excepciones ni etiquetas.** Ninguna de las dos letras retira la deducción una vez acreditados
   los hechos, ninguna fija límite de renta —el de la letra común de la comunidad
   (`LaRiojaDeductionsIncomeLimits`, W2-LR-03) cubre los arts. 32.3, 32.6, 32.9, 32.10, 32.11.4 y
   32.12.5 y no se extiende al régimen transitorio— y ninguna prorratea entre declarantes, así que no
   hay cadena de `label` / `exception` que modelar (`AGENTS.md` §1.2).
7. **La base estatal que se resta llega ya sin las obras de adecuación.** La disposición transitoria
   segunda 2 excluye del cálculo de esa base lo que corresponda por las obras e instalaciones de
   adecuación efectuadas por las personas con discapacidad. Es una exclusión del cálculo de la base
   que entrega el llamador, no una magnitud del *scope* (decisión 5).

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/la_rioja.json`, ticket
`W2-LR-15`, huella `5b97abd21b77ff8dfc1448ddb767fb92b6d8000e21645ca6e6657c2b18a4071b`), sin
sub-scopes y sin cambios:

```catala-metadata
declaration scope LaRiojaRuralSecondHomeDeduction:
  # Disposición transitoria primera c) de la Ley 10/2017: «podrán deducir el 8 % de las cantidades
  # invertidas durante el ejercicio para tal fin, con el límite anual de 450,76 euros. De esta
  # deducción solo podrá beneficiarse una única vivienda distinta de la habitual por
  # contribuyente».
  input amounts_invested content money
  # Disposición transitoria segunda 2: «La base máxima anual de las deducciones autonómicas para
  # adquisición de vivienda y de segunda vivienda en el medio rural, reguladas en las letras b) y
  # c) de la disposición transitoria primera, vendrá constituida por el importe resultante de
  # minorar la cantidad de 9.040 euros en aquellas cantidades que constituyan para el
  # contribuyente la base de la deducción por inversión en vivienda habitual contemplada en la
  # disposición transitoria decimoctava de la Ley 35/2006».
  input state_home_investment_deduction_base content money
  internal maximum_base content money
  internal deduction_base content money
  output rural_second_home_deduction content money

declaration scope LaRiojaDisabilityHomeWorksDeduction:
  # Disposición transitoria primera d): «Las personas con discapacidad con residencia habitual ...
  # podrán deducir el 15 % de las cantidades satisfechas en obras de adecuación de aquella
  # vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir
  # su residencia habitual».
  input amounts_satisfied content money
  # Disposición transitoria segunda 3: «La base máxima anual conjunta de las deducciones por
  # rehabilitación de vivienda habitual y por obras de adecuación de vivienda habitual para
  # personas con discapacidad, reguladas en las letras a) y d) de la disposición transitoria
  # primera, se establece en 9.040 euros»: base ya consumida por la letra a) (W2-LR-14).
  input transitional_rehabilitation_deduction_base content money
  internal maximum_base content money
  internal deduction_base content money
  output disability_home_works_deduction content money
```

## Disposición transitoria primera, letra c). Deducción por adquisición o rehabilitación de segunda vivienda en el medio rural

Texto literal de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:1845-1849`:

c) Deducción por adquisición o rehabilitación de segunda vivienda en el medio rural, siempre que la adquisición sea anterior al 1 de enero de 2013 o se hayan satisfecho cantidades para la rehabilitación de la misma con anterioridad a dicha fecha.

Los contribuyentes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja que adquieran o rehabiliten una vivienda que constituya su segunda residencia en cualquiera de los municipios que se relacionan en el anexo II de la presente ley, y siempre que dicho municipio sea diferente al de su vivienda habitual, podrán deducir el 8% de las cantidades invertidas durante el ejercicio para tal fin, con el límite anual de 450,76 euros. De esta deducción solo podrá beneficiarse una única vivienda distinta de la habitual por contribuyente.

Solo tendrán derecho a la presente deducción los contribuyentes que hubieran adquirido segunda vivienda en el medio rural antes del 1 de enero de 2013 o satisfecho cantidades para las obras de rehabilitación de la misma con anterioridad a dicha fecha, siempre que las mismas estén terminadas antes del 1 de enero de 2017.

La letra c) remite su base máxima a la disposición transitoria segunda 2, que el primer párrafo de
ese apartado extiende expresamente a las letras b) y c); el límite anual de 450,76 euros se aplica al
resultado (decisión 1) y la base estatal que se resta llega ya sin las obras de adecuación por razón de
discapacidad (decisión 7).

```catala
scope LaRiojaRuralSecondHomeDeduction:
  # Contrato de las entradas:
  # -- amounts_invested: money. Disposición transitoria primera c), párrafo segundo: «podrán deducir
  #    el 8% de las cantidades invertidas durante el ejercicio para tal fin». El llamador entrega la
  #    cantidad invertida en el ejercicio en la adquisición o rehabilitación de la segunda vivienda,
  #    ya atribuida al declarante, y ya acreditados los requisitos de hecho: segunda vivienda en un
  #    municipio del anexo II distinto del de la vivienda habitual, adquirida antes del 1 de enero
  #    de 2013 o con cantidades satisfechas para su rehabilitación antes de esa fecha y las obras
  #    terminadas antes del 1 de enero de 2017, una única vivienda distinta de la habitual por
  #    contribuyente y los requisitos de la normativa estatal de 2012 (disposición transitoria
  #    segunda 1; decisión 5).
  # -- state_home_investment_deduction_base: money. Disposición transitoria segunda 2: la cantidad de
  #    9.040 euros se minora «en aquellas cantidades que constituyan para el contribuyente la base de
  #    la deducción por inversión en vivienda habitual contemplada en la disposición transitoria
  #    decimoctava de la Ley 35/2006», ya sin lo que corresponda por las obras e instalaciones de
  #    adecuación por razón de discapacidad (decisión 7). La publica ya calculada
  #    `PrimaryResidenceTransitionalDeduction` (W1-16); no admite signo (decisión 3).

  # Disposición transitoria segunda 2: «minorar la cantidad de 9.040 euros» en la base estatal de la
  # deducción por inversión en vivienda habitual de la disposición transitoria decimoctava. El tope
  # recae sobre la base y no sobre el resultado (ADR 006 §15). La base que se resta se acota en `$0`
  # para que un dato negativo del llamador no eleve el máximo legal por encima de los 9.040 euros, y
  # la diferencia se acota en `$0` porque una base máxima negativa no existe (ADR 003 §4.1 y
  # decisión 3).
  definition maximum_base equals
    Money.max of $0,
      ($9,040.00 - (Money.max of $0, state_home_investment_deduction_base))

  # Disposición transitoria primera c): la base de la deducción son «las cantidades invertidas
  # durante el ejercicio», sin superar la base máxima de la disposición transitoria segunda 2.
  # `Money.min` es una comparación exacta entre importes (ADR 003 §3.b) y el suelo en `$0` cubre una
  # cantidad invertida negativa del llamador (ADR 003 §4.1 y decisión 3).
  definition deduction_base equals
    Money.max of $0, (Money.min of (amounts_invested, maximum_base))

  # Disposición transitoria primera c), párrafo segundo: «podrán deducir el 8% de las cantidades
  # invertidas durante el ejercicio para tal fin, con el límite anual de 450,76 euros». El 8 % se
  # compone sobre `decimal` y la conversión a `money` es única, en el producto (ADR 003 §3.d.1 y
  # decisión 4); el límite anual acota la deducción y no la base, así que se aplica después con
  # `Money.min` (decisión 1), y el suelo en `$0` cierra la acotación del resultado (ADR 003 §4.1).
  definition rural_second_home_deduction equals
    Money.min of
      ((Money.max of $0,
          ($1.00 * (8% * (decimal of deduction_base)))),
       $450.76)
```

## Disposición transitoria primera, letra d). Deducción por obras de adecuación de la vivienda habitual para personas con discapacidad

Texto literal de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:1850-1870`:

d) Deducción por las cantidades invertidas durante el ejercicio en obras de adecuación de vivienda habitual en La Rioja para personas con discapacidad.

Siempre que se cumplan los requisitos para tener derecho a la deducción estatal de la disposición transitoria decimoctava, apartados 1.c) y 2, de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

1.º Las personas con discapacidad con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja podrán deducir el 15% de las cantidades satisfechas en obras de adecuación de aquella vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual. Se consideran obras de adecuación las definidas en el artículo 68.1.4.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, en su redacción vigente a 31 de diciembre de 2012.

2.º Solo tendrán derecho a la presente deducción los contribuyentes mencionados en los puntos anteriores que hubieran adquirido su vivienda habitual antes del 1 de enero de 2013 o satisfecho cantidades con anterioridad a dicha fecha para la construcción de la misma. En este último supuesto, salvo las ampliaciones excepcionales contempladas en la normativa del impuesto en vigor a 31 de diciembre de 2012, las obras deberán finalizar antes del plazo de cuatro años desde el inicio de la inversión, conforme al régimen de deducción aplicable en caso de construcción de vivienda habitual.

En todo caso, resultará necesario que el contribuyente hubiera practicado la deducción por inversión en vivienda habitual en un periodo impositivo devengado antes del 1 de enero de 2013, salvo que hubiera resultado de aplicación lo dispuesto en el artículo 68.1.2.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, en su redacción vigente a 31 de diciembre de 2012, relativo a los límites de la aplicación de la deducción por adquisición o rehabilitación de otras viviendas habituales anteriores y por la generación de una ganancia patrimonial exenta por reinversión, que impiden la práctica de la deducción por adquisición de la nueva en tanto no se superen los importes detallados en dicho artículo.

3.º Las obras e instalaciones de adecuación deberán ser certificadas mediante el correspondiente informe técnico emitido por órgano competente en la materia como necesarias para la accesibilidad y comunicación sensorial que faciliten el desenvolvimiento digno y adecuado de las personas con discapacidad.

<small>Se modifican los apartados a) y b) por el art. 1.8 de la Ley 2/2021, de 29 de enero. [Ref. BOE-A-2021-2766](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-2766)</small>

<small>Téngase en cuenta que esta modificación entra en vigor el 1 de enero de 2021, según establece la disposición final única de la citada Ley.</small>

<small>Se modifica el primer párrafo de los apartados a) y b) por el art. 1.3 y 4 de la Ley 2/2020, de 30 de enero. [Ref. BOE-A-2020-1939](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-1939)</small>

<small>Téngase en cuenta que estas modificaciones entran en vigor desde el 1 de enero de 2020, según establece la disposición final única de la citada Ley.</small>

Los apartados 1.º y 2.º fijan el porcentaje y la remisión al régimen estatal de 2012, el apartado
3.º el informe técnico del órgano competente y la disposición transitoria segunda 3 la base máxima
conjunta con la letra a) (decisión 2). Cuatro notas de consolidación del BOE cierran el bloque: se
transcriben sin el `>` inicial, como pide el contrato del ticket.

```catala
scope LaRiojaDisabilityHomeWorksDeduction:
  # Contrato de las entradas:
  # -- amounts_satisfied: money. Disposición transitoria primera d), apartado 1.º: «podrán deducir el
  #    15% de las cantidades satisfechas en obras de adecuación de aquella vivienda que, radicando en
  #    la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual». El
  #    llamador entrega la cantidad satisfecha en el ejercicio en esas obras, ya atribuida al
  #    declarante, y ya acreditados los requisitos de hecho: condición de persona con discapacidad
  #    con los requisitos del art. 72.1 del Real Decreto 439/2007 (disposición transitoria segunda
  #    4), residencia habitual en La Rioja, obras de adecuación de las definidas en el art. 68.1.4.º
  #    de la Ley 35/2006 en su redacción a 31 de diciembre de 2012, informe técnico del órgano
  #    competente en la materia (apartado 3.º), requisitos de los apartados 2.º y siguientes y los de
  #    la normativa estatal de 2012 (disposición transitoria segunda 1; decisión 5).
  # -- transitional_rehabilitation_deduction_base: money. Disposición transitoria segunda 3: la base
  #    máxima anual conjunta de las deducciones por rehabilitación de vivienda habitual y por obras
  #    de adecuación para personas con discapacidad «se establece en 9.040 euros». Es la base ya
  #    consumida por la letra a), que publica `LaRiojaTransitionalRehabilitationDeduction`
  #    (W2-LR-14) como `transitional_rehabilitation_deduction_base`; no admite signo (decisión 3).

  # Disposición transitoria segunda 3: los 9.040 euros son conjuntos para las letras a) y d), de modo
  # que la base máxima de esta deducción es lo que queda de ellos después de la base que la letra a)
  # ya consume (decisión 2). La base consumida se acota en `$0` y la diferencia también (ADR 003
  # §4.1): ninguna de las dos puede hacer que el conjunto supere los 9.040 euros ni que quede
  # negativa.
  definition maximum_base equals
    Money.max of $0,
      ($9,040.00 - (Money.max of $0, transitional_rehabilitation_deduction_base))

  # Disposición transitoria primera d), apartado 1.º: la base de la deducción son «las cantidades
  # satisfechas en obras de adecuación», sin superar la base máxima conjunta de la disposición
  # transitoria segunda 3. `Money.min` es una comparación exacta entre importes (ADR 003 §3.b) y el
  # suelo en `$0` cubre una cantidad satisfecha negativa (ADR 003 §4.1 y decisión 3).
  definition deduction_base equals
    Money.max of $0, (Money.min of (amounts_satisfied, maximum_base))

  # Disposición transitoria primera d), apartado 1.º: «podrán deducir el 15% de las cantidades
  # satisfechas en obras de adecuación». El 15 % se compone sobre `decimal` y la conversión a `money`
  # es única, en el producto final (ADR 003 §3.d.1 y decisión 4); el suelo en `$0` cierra la
  # acotación del resultado (ADR 003 §4.1 y decisión 3), porque una deducción en cuota nunca es
  # negativa.
  definition disability_home_works_deduction equals
    Money.max of $0,
      ($1.00 * (15% * (decimal of deduction_base)))
```

## Disposición transitoria segunda. Requisitos de aplicación de las deducciones

Texto literal de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:1873-1882`:

###### Disposición transitoria segunda. Requisitos de aplicación de las deducciones autonómicas a aplicar sobre la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas, reguladas en la disposición transitoria primera.

1\. Para tener derecho a las deducciones autonómicas regulada en las letras a), b) y c) de la disposición transitoria primera, se exigirá el cumplimiento de todos los requisitos que establecía la normativa estatal reguladora del impuesto sobre la renta de las personas físicas en su redacción vigente a 31 de diciembre de 2012, para los conceptos de vivienda habitual, adquisición y rehabilitación de la misma; y elementos que integran la base de la deducción aplicable, así como sobre comprobación de la situación patrimonial del contribuyente al finalizar el periodo de la imposición. En todo caso, los criterios establecidos en la disposición transitoria decimoctava de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, sobre deducción por inversión en vivienda habitual serán de obligado cumplimiento.

2\. La base máxima anual de las deducciones autonómicas para adquisición de vivienda y de segunda vivienda en el medio rural, reguladas en las letras b) y c) de la disposición transitoria primera, vendrá constituida por el importe resultante de minorar la cantidad de 9.040 euros en aquellas cantidades que constituyan para el contribuyente la base de la deducción por inversión en vivienda habitual contemplada en la disposición transitoria decimoctava de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio. A estos efectos, en la consideración de la base de la deducción no se tendrá en cuenta lo que corresponda, en su caso, por las obras e instalaciones de adecuación efectuadas por las personas con discapacidad a que se refiere la normativa estatal reguladora del impuesto sobre la renta de las personas físicas.

3\. La base máxima anual conjunta de las deducciones por rehabilitación de vivienda habitual y por obras de adecuación de vivienda habitual para personas con discapacidad, reguladas en las letras a) y d) de la disposición transitoria primera, se establece en 9.040 euros.

4\. A los efectos de la aplicación de las deducciones previstas en la disposición transitoria primera, tendrá la consideración de «joven» aquel contribuyente que no haya cumplido los 36 años de edad a la finalización del periodo impositivo. Asimismo, para tener la condición de «persona con discapacidad» deberán cumplirse los requisitos establecidos en el artículo 72.1 del Real Decreto 439/2007, de 30 de marzo, por el que se aprueba el Reglamento del Impuesto sobre la Renta de las Personas Físicas y se modifica el Reglamento de Planes y Fondos de Pensiones, aprobado por Real Decreto 304/2004, de 20 de febrero.

De los cuatro apartados de la disposición transitoria segunda, el 2 fija la base máxima de la letra
c) —el primer párrafo la extiende expresamente a las letras b) y c)—, el 3 la base máxima conjunta de
las letras a) y d) y el 4 la consideración de «persona con discapacidad», que remite al art. 72.1 del
Real Decreto 439/2007. El apartado 1 —los requisitos de la normativa estatal de 2012 y la comprobación
de la situación patrimonial— y la exclusión de las obras de adecuación del apartado 2 son requisitos de
hecho que el llamador acredita antes de entregar las cantidades (decisiones 5 y 7).
