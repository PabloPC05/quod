> Module Extremadura_vacant_housing_and_rehabilitation_deductions
> Using Fiscal_types

# W2-EX-06 — Deducciones para arrendadores de viviendas vacías y por rehabilitación de viviendas rurales para alquiler (arts. 9 bis, 9 ter y 9 quater)

Las dos deducciones de la cuota íntegra autonómica extremeña que premian poner en arrendamiento
viviendas que estaban desocupadas: la del art. 9 bis, que devuelve el 100 % del rendimiento neto
reducido del arrendamiento de una vivienda que llevaba al menos un año vacía, con un máximo de 1.200
euros por contribuyente, y la del art. 9 ter, que devuelve el 15 % de las cantidades invertidas en
rehabilitar una vivienda en zona rural para destinarla a alquiler, con una base máxima total de
180.000 euros por contribuyente y vivienda y una base máxima de 9.040 euros por declaración y
ejercicio, prorrateada por los días del período en que se cumplen los requisitos. El art. 9 quater
crea el censo de núcleos de población diferenciados al que remite el art. 9 ter.1.b): no genera
cuota y se transcribe por completitud del bloque.

Texto literal copiado sin modificar de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (norma
`CCAA_EXTREMADURA` del `sources/MANIFEST.json`, `BOE-A-2018-8159`, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`): líneas 337 a 376 para el art. 9 bis, 377 a 418 para el
art. 9 ter y 419 a 438 para el art. 9 quater. Se omiten las notas `<small>` de consolidación del BOE
—aquí se copian sin el `>` inicial, porque en un `.catala_en.md` cualquier línea que empiece por `>`
fuera de las directivas de módulo rompe el `typecheck`— y la redacción transcrita es la vigente en
2026.

El ADR que nombra esta comunidad y estos artículos es
`docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §1, que resuelve el art. 11 septies (subvención
a enfermos de ELA), no ninguno de los preceptos de este ticket: aquí mandan el texto de los arts. 9
bis, 9 ter y 9 quater y las convenciones generales del ADR 003, que se citan en cada decisión.

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **El 100 % del art. 9 bis.1 no necesita producto que redondear.** El porcentaje es exactamente
   100 %, de modo que la deducción es el rendimiento neto reducido acotado en su máximo de 1.200
   euros por contribuyente y en `$0`. El producto por `coefficient` se conserva para que el tope y
   el porcentaje queden explícitos, pero al ser la unidad no altera el céntimo.
2. **Los requisitos del art. 9 bis son derecho a la deducción, no datos del cálculo.** Las letras a)
   a e) y los apartados 2 y 4 —vivienda en Extremadura, vacía y en desuso un año antes del contrato,
   destino a vivienda habitual, duración mínima de tres años, no más de tres viviendas, rendimiento
   declarado como capital inmobiliario y ausencia de regularización tras un procedimiento de
   verificación— deciden si hay deducción y no un tramo de su importe: entran agregados en
   `requirements_met` como hecho acreditado del llamador (ADR 003 §4.2). Se modelan con una regla
   general de importe `$0` y una `exception` con el hecho acreditado, sin condiciones negativas
   (AGENTS.md §1.2).
3. **Los dos topes del art. 9 ter.2 se aplican juntos y en la base, antes del porcentaje.** El texto
   fija «la base máxima total ... 180.000 euros ... o el importe de la rehabilitación ... si este
   fuera menor» y «la base máxima aplicable en cada ejercicio, por declaración ... 9.040 euros». La
   base es la menor de las tres magnitudes, porque los dos topes son techos del mismo importe en dos
   horizontes (total por vivienda y anual por declaración): en un período solo puede morder el de
   9.040 euros, y el de 180.000 acota el importe cuando el llamador entrega la inversión acumulada
   del período por encima de él. El exceso no deducido de un ejercicio es arrastre del llamador
   (ADR 003 §4.2).
4. **La inversión del art. 9 ter llega ya atribuida y neta de subvenciones.** El apartado 4 prorratea
   el coste «según el porcentaje de titularidad, salvo acreditación de un reparto distinto» y el
   apartado 2 excluye de la base «el importe de la ayuda» pública: las dos operaciones las hace el
   llamador, que entrega la cantidad ya repartida y neta (ADR 003 §4.2), del mismo modo que el ADR
   005 §3 fija para el art. 9 ter de otra comunidad. El módulo solo acota y aplica el porcentaje.
5. **Un solo redondeo (ADR 003 §3.d.1).** El porcentaje del 15 % y la fracción de días se componen en
   `decimal` —`coefficient * day_share`— y la base en `money` se multiplica por ese coeficiente una
   sola vez; la conversión a `money` es única, en el último producto. La fracción de días se calcula
   con `decimal of qualifying_days / decimal of period_days`, sin redondeo intermedio.
6. **La fracción de días se acota en `[0, 1]` y el divisor se protege (ADR 003 §3.e.2).** El art. 9
   ter.1.e) prorratea la deducción por los días del período en que se cumplen los requisitos: la
   fracción se acota arriba en 1 con un `if` explícito y abajo con `Decimal.max of (0.0, ...)`, que
   es el mínimo documentado en `docs/CATALA_1X_SPEC.md` §2, y el divisor se acredita con
   `Integer.max of (period_days, 1)` para que un `period_days` cero —dato fuera de contrato del
   llamador— no divida por cero.
7. **Suelo en `$0` en las dos deducciones (ADR 003 §4.1).** Una deducción en cuota no es una
   minoración negativa: las dos salidas se acotan por abajo en cero con `Money.max of $0, ...`, de
   modo que un rendimiento o una inversión negativos del llamador no devuelven un importe que la
   cuota líquida tuviera que sumar.
8. **El art. 9 quater no genera cuota.** Crea el censo de núcleos de población diferenciados al que
   remite la letra b) del art. 9 ter.1 y fija sus criterios; la pertenencia al censo —como la
   población del municipio y la condición de entidad local menor— es un hecho acreditado que el
   módulo recibe agregado en las entradas, no comprueba (ADR 003 §4.2).

## Los dos `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/extremadura.json`, ticket
`W2-EX-06`, huella `b398b3ebe4d6816720f108558fbe3134dfc9cd38e0f51b0abfa0fd3ae2549f45`). No se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope ExtremaduraVacantHousingLeaseDeduction:
  # Art. 9 bis.1: 100 % del rendimiento neto reducido obtenido por el arrendamiento de viviendas
  # que hayan estado en desuso, con un máximo de 1.200 euros por contribuyente.
  input net_reduced_rental_income content money
  # Art. 9 bis.1 a) a e) y 9 bis.2: vivienda situada en Extremadura, vacía y en desuso al menos
  # un año antes del contrato, destino a vivienda habitual del arrendatario, duración igual o
  # superior a tres años, no más de tres viviendas y rendimiento declarado como rendimientos del
  # capital inmobiliario.
  input requirements_met content boolean
  internal coefficient content decimal
  internal maximum_deduction content money
  output vacant_housing_lease_deduction content money

declaration scope ExtremaduraRuralRehabilitationForLeaseDeduction:
  # Art. 9 ter.1: 15 % de las cantidades invertidas en el período impositivo en actuaciones de
  # rehabilitación de viviendas en zonas rurales para destinarlas a su alquiler.
  input rehabilitation_investment_amounts content money
  # Art. 9 ter.1.e): la deducción se calcula de forma proporcional al número de días del período
  # impositivo en el que se cumplen los requisitos.
  input qualifying_days content integer
  input period_days content integer
  internal maximum_deduction_base content money
  internal coefficient content decimal
  internal day_share content decimal
  output rural_rehabilitation_for_lease_deduction content money
```

###### Artículo 9 bis. Deducción autonómica para arrendadores de viviendas vacías.

1\. Los propietarios o usufructuarios que arrienden viviendas que hayan estado en desuso, podrán aplicar una deducción en la cuota íntegra autonómica del 100 % del rendimiento neto reducido obtenido por dichos arrendamientos, con un máximo de 1200 euros por contribuyente, siempre que concurran los siguientes requisitos:

a) Que la vivienda arrendada esté situada en Extremadura.

b) Que haya estado vacía y en desuso durante al menos un año antes de la formalización del contrato y se destine a ser la vivienda habitual del arrendatario.

A estos efectos se entenderá que la vivienda ha estado vacía y en desuso cuando haya generado imputaciones de renta inmobiliaria en los términos establecidos en el artículo 85 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

El concepto de vivienda habitual se ajustará a lo previsto en la disposición adicional vigesimotercera de la citada Ley 35/2006, de 28 de noviembre.

c) Que la duración del contrato de arrendamiento sea igual o superior a tres años.

d) Que no se tenga la propiedad o el usufructo sobre más de tres viviendas, excluidas plazas de garaje y trasteros, cualquiera que sea el porcentaje de titularidad.

e) Que declaren en el impuesto sobre la renta de las personas físicas el rendimiento derivado del arrendamiento como rendimientos del capital inmobiliario.

2\. Los requisitos señalados deberán cumplirse en el momento de celebrar el contrato de arrendamiento siendo la deducción aplicable mientras éstos se sigan cumpliendo.

No obstante, si el contrato de arrendamiento se formalizó por una duración de tres o más años y posteriormente se produce el fallecimiento del arrendatario antes de que transcurra dicho plazo o concurre alguno de los supuestos previstos en la normativa del Impuesto sobre la Renta de las Personas Físicas que no determinen la pérdida de la condición de vivienda habitual, no se entenderá incumplido el requisito de la letra c) del apartado anterior.

3\. En caso de incumplimiento de los requisitos establecidos, el contribuyente deberá proceder a la regularización de las deducciones previamente practicadas en los términos establecidos en la normativa vigente del Impuesto sobre la Renta de las Personas Físicas.

4\. El importe de la deducción se calculará sobre los rendimientos netos reducidos obtenidos por el arrendamiento y declarados por el contribuyente en su autoliquidación no siendo aplicable si se iniciara un procedimiento de verificación de datos, de comprobación limitada o de inspección que tuviera por objeto la comprobación de los rendimientos de capital inmobiliario o de la deducción que terminara con su regularización.

<small>Se añade por el art. único.1 de la Ley 1/2025, de 3 de abril. [Ref. BOE-A-2025-7444](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7444)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 3 de la citada Ley.</small>

<small>Téngase en cuenta que este artículo ya fue añadido por el Decreto-ley 1/2025, de 23 de enero.</small>

<small>Se añade por el art. único.1 del Decreto-ley 1/2025, de 23 de enero. [Ref. BOE-A-2025-5113](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-5113)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 2 del citado Decreto-ley.</small>

<small>Se deja sin efecto este artículo por Resolución de 22 de noviembre de 2024, que publica la no convalidación del Decreto-ley 2/2024, de 22 de octubre. [Ref. DOE-e-2024-90210](https://www.boe.es/buscar/doc.php?id=DOE-e-2024-90210)</small>

<small>Se añade, con efectos desde el 1 de enero de 2024, por el art. 1.1 del Decreto-ley 2/2024, de 22 de octubre. [Ref. BOE-A-2024-25456](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-25456)</small>

El apartado 1 da una sola regla de importe —el 100 % del rendimiento neto reducido, con el máximo de
1.200 euros por contribuyente— y el resto de apartados decide si hay derecho a ella. La regla general
es de importe cero y la concesión es su `exception` con `requirements_met` (nota 2); el máximo se
acota antes del porcentaje y el producto por la unidad no altera el céntimo (nota 1); la salida se
mantiene no negativa (nota 7).

```catala
scope ExtremaduraVacantHousingLeaseDeduction:
  # Art. 9 bis.1: «una deducción en la cuota íntegra autonómica del 100 % del rendimiento neto
  # reducido obtenido por dichos arrendamientos».
  definition coefficient equals 100%

  # Art. 9 bis.1: «con un máximo de 1200 euros por contribuyente».
  definition maximum_deduction equals $1,200.00

  # Art. 9 bis, requisitos de las letras a) a e) y de los apartados 2 y 4: sin ellos no hay
  # deducción. La condición no se niega en ninguna otra rama (AGENTS.md §1.2).
  label no_right_to_vacant_housing_lease_deduction_art_9_bis
  definition vacant_housing_lease_deduction equals $0.00

  # Art. 9 bis.1: con los requisitos acreditados, la deducción es el 100 % del rendimiento neto
  # reducido acotado en su máximo. El tope se aplica antes del porcentaje y `Money.max` deja la
  # salida no negativa (ADR 003 §4.1).
  label vacant_housing_lease_deduction_art_9_bis
  exception no_right_to_vacant_housing_lease_deduction_art_9_bis
  definition vacant_housing_lease_deduction
  under condition requirements_met
  consequence equals
    Money.max of $0.00,
      ((Money.min of net_reduced_rental_income, maximum_deduction) * coefficient)
```

###### Artículo 9 ter. Deducción autonómica por inversiones en la rehabilitación de viviendas en zonas rurales para ser destinadas a su alquiler.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica el 15 % de las cantidades que durante el periodo impositivo hayan sido invertidas en actuaciones de rehabilitación de viviendas para ser destinadas a su alquiler, siempre y cuando se cumplan los siguientes requisitos:

a) Que no se dediquen a la promoción inmobiliaria ni al arrendamiento de viviendas en los términos del artículo 27 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, siendo la rehabilitación o el alquiler objeto de su actividad.

b) Que la vivienda esté situada en alguno de los municipios y entidades locales menores en los que la población de derecho a 31 de diciembre del ejercicio del devengo sea inferior a 3.000 habitantes, así como en núcleos de población diferenciados que formen parte del censo que se apruebe por la Comunidad Autónoma de Extremadura a efectos de beneficios fiscales.

c) Que el inmueble sea destinado a ser la vivienda habitual del arrendatario.

d) Que durante los cinco años siguientes a la realización de las actuaciones de rehabilitación la vivienda se encuentre arrendada a personas distintas del cónyuge, ascendientes, descendientes o familiares hasta el tercer grado de parentesco del propietario de la vivienda, sin perjuicio de lo previsto en la letra siguiente.

Tendrán la consideración de obras de rehabilitación las que se ajusten a lo establecido en el artículo 20.Uno.22.º de la Ley 37/1992, de 28 de diciembre, del Impuesto sobre el Valor Añadido.

e) Si durante los cinco años previstos en la letra anterior se produjeran periodos en los que la vivienda no estuviera efectivamente arrendada por causas no imputables al arrendador, pero se encuentre ofertada para el alquiler, la deducción prevista en este artículo se calculará de forma proporcional al número de días del periodo impositivo en el que se cumplan los requisitos señalados anteriormente.

A estos efectos se entenderá que la vivienda ha estado ofertada para el alquiler siempre que, durante dicho periodo, haya estado desocupada y disponible para su arrendamiento, se haya anunciado para su alquiler como vivienda habitual en uno o varios portales inmobiliarios de internet o en una o varias agencias inmobiliarias, pudiendo acreditar tanto el anuncio como las condiciones en que se ofertó, a requerimiento de la Administración tributaria, y sin que el precio o la renta anual ofertada pueda exceder del 30 % de la renta media de los hogares del municipio en el que radique según los últimos datos publicados por el INe a la fecha del devengo.

2\. La base de esta deducción estará constituida por las cantidades satisfechas para la rehabilitación de la vivienda y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de Medidas de Reforma Económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

La base máxima total de la deducción, por contribuyente y vivienda rehabilitada, será de 180.000 euros, o el importe de la rehabilitación de la vivienda que da origen a la deducción si este fuera menor. La base máxima aplicable en cada ejercicio, por declaración, será de 9.040 euros.

En el caso de que se hubiera reconocido el derecho a percibir alguna subvención o ayuda pública relacionada con la rehabilitación, el importe de la ayuda no formará parte de la base de deducción.

3\. En caso de incumplimiento de los requisitos establecidos, el contribuyente deberá proceder a la regularización de las deducciones previamente practicadas en los términos establecidos en la normativa vigente del Impuesto sobre la Renta de las Personas Físicas.

4\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto a una misma vivienda y para un mismo periodo impositivo, el coste de la rehabilitación se prorrateará entre ellos según el porcentaje de titularidad, salvo acreditación de un reparto distinto de dicho coste.

<small>Se añade por el art. único.1 de la Ley 1/2025, de 3 de abril. [Ref. BOE-A-2025-7444](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7444)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 3 de la citada Ley.</small>

<small>Téngase en cuenta que este artículo ya fue añadido por el Decreto-ley 1/2025, de 23 de enero.</small>

<small>Se añade por el art. único.1 del Decreto-ley 1/2025, de 23 de enero. [Ref. BOE-A-2025-5113](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-5113)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 2 del citado Decreto-ley.</small>

<small>Se deja sin efecto este artículo por Resolución de 22 de noviembre de 2024, que publica la no convalidación del Decreto-ley 2/2024, de 22 de octubre. [Ref. DOE-e-2024-90210](https://www.boe.es/buscar/doc.php?id=DOE-e-2024-90210)</small>

<small>Se añade, con efectos desde el 1 de enero de 2024, por el art. 1.1 del Decreto-ley 2/2024, de 22 de octubre. [Ref. BOE-A-2024-25456](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-25456)</small>

El apartado 1 da la regla de importe —el 15 % de las cantidades invertidas— y su letra e) la prorratea
por días; el apartado 2 fija la base y sus dos topes; el apartado 4 reparte el coste entre
cotitulares. Los requisitos de las letras a) a d) y la pertenencia del municipio al censo del art. 9
quater son hechos acreditados que el llamador entrega ya resueltos en las entradas (notas 2, 4 y 8).

```catala
scope ExtremaduraRuralRehabilitationForLeaseDeduction:
  # Art. 9 ter.1: «el 15 % de las cantidades que durante el periodo impositivo hayan sido
  # invertidas en actuaciones de rehabilitación de viviendas para ser destinadas a su alquiler».
  definition coefficient equals 15%

  # Art. 9 ter.2: «La base máxima total de la deducción, por contribuyente y vivienda rehabilitada,
  # será de 180.000 euros, o el importe de la rehabilitación ... si este fuera menor» y «La base
  # máxima aplicable en cada ejercicio, por declaración, será de 9.040 euros». La base es la menor
  # de las tres magnitudes: los dos topes son techos del mismo importe en dos horizontes (nota 3).
  # La cantidad llega ya atribuida por el porcentaje de titularidad del apartado 4 y neta de
  # subvenciones del apartado 2 (nota 4).
  definition maximum_deduction_base equals
    Money.min of $9,040.00, (Money.min of $180,000.00, rehabilitation_investment_amounts)

  # Art. 9 ter.1.e): «la deducción ... se calculará de forma proporcional al número de días del
  # periodo impositivo en el que se cumplan los requisitos». El divisor se acota a 1 para que un
  # `period_days` cero no divida por cero y la fracción se acota en `[0, 1]` (ADR 003 §3.e.2).
  definition day_share equals
    let raw_share equals
          (decimal of qualifying_days) / (decimal of (Integer.max of (period_days, 1)))
    in
    if raw_share > 1.0 then 1.0 else Decimal.max of (0.0, raw_share)

  # Art. 9 ter.1 y 1.e): el 15 % de la base acotada, prorrateado por la fracción de días. El
  # porcentaje y la fracción se componen en `decimal` y la base en `money` se multiplica por ese
  # coeficiente una sola vez: la conversión a `money` es única (ADR 003 §3.d.1). `Money.max` deja
  # la salida no negativa (ADR 003 §4.1).
  definition rural_rehabilitation_for_lease_deduction equals
    Money.max of $0.00, (maximum_deduction_base * (coefficient * day_share))
```

###### Artículo 9 quater. Censo de núcleos de población diferenciados.

1\. A efectos del reconocimiento del beneficio fiscal establecido en el artículo 9.ter, se crea el censo de núcleos de población que no son municipios ni entidades locales menores y que pertenecen a un municipio de más de 3.000 habitantes y sus diseminados, que se incluye como anexo de la norma.

2\. El censo podrá ser objeto de modificación y actualización por resolución de la Consejería competente en materia de reto demográfico teniendo en cuenta los criterios indicados en el siguiente apartado.

3\. A los efectos de este censo, se considera núcleo de población a un conjunto de, al menos, diez edificaciones que están formando calles, plazas y otras vías urbanas. Por excepción, el número de edificaciones puede ser inferior a 10, siempre que la población que habite las mismas supere los 50 habitantes. Para la formación del censo no se tienen en cuenta los núcleos identificados con categorías de suelos y tipologías netamente urbanísticas, como parcelaciones y segundas residencias. También se descarta el poblamiento diseminado.

4\. La equiparación a estos efectos entre municipios, entidades locales menores y núcleos de población diferenciados incluidos en el censo implica que para la aplicación de este incentivo sean exigidas las mismas condiciones legalmente previstas.

<small>Se añade por el art. único.1 de la Ley 1/2025, de 3 de abril. [Ref. BOE-A-2025-7444](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7444)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 3 de la citada Ley.</small>

<small>Téngase en cuenta que este artículo ya fue añadido por el Decreto-ley 1/2025, de 23 de enero.</small>

<small>Se añade por el art. único.1 del Decreto-ley 1/2025, de 23 de enero. [Ref. BOE-A-2025-5113](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-5113)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 2 del citado Decreto-ley.</small>

El art. 9 quater solo crea el censo al que remite el art. 9 ter.1.b), sin regla de cuota: la
pertenencia al censo es un hecho acreditado del llamador y queda fuera del cálculo (nota 8).
