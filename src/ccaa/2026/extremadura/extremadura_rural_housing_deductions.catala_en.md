> Module Extremadura_rural_housing_deductions
> Using Fiscal_types

# W2-EX-09 — Deducciones por adquisición o rehabilitación de vivienda habitual en zonas rurales y por intereses de financiación ajena para jóvenes

El módulo implementa dos deducciones de la cuota íntegra autonómica extremeña: la del art. 11 bis
(10 % de las cantidades satisfechas por la adquisición o rehabilitación de la vivienda habitual en
municipios y entidades locales menores de menos de 3.000 habitantes) y la del art. 11 quater (25 %
de los intereses de un préstamo hipotecario para la primera vivienda de los menores de 36 años). El
art. 12.1 declara incompatibles la deducción del art. 11 bis con las de los arts. 8 y 11 quater, y
el art. 12 bis excluye el límite de renta del art. 11 quater para quien reside en un municipio de
menos de 3.000 habitantes y forma parte de una familia numerosa o es ascendiente con dos hijos.

Texto literal copiado sin modificar de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (norma
`CCAA_EXTREMADURA` del `sources/MANIFEST.json`, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), líneas 479 a 510 (art. 11 bis), 525 a 550 (art. 11
quater), 693 a 703 (art. 12) y 705 a 710 (art. 12 bis). Las notas `<small>` de consolidación del BOE
se omiten porque no forman parte del texto articulado (`sources/README.md`); no hay ninguna nota con
efectos 1 de enero de 2027 que alcance a los preceptos de este módulo: la nota de la letra d) del
art. 11 quater ya está incorporada al cuerpo fijado, con efectos 2026.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **La base del art. 11 bis es una sola cadena con dos topes.** El art. 11 bis.2 fija una base
   máxima total —180.000 euros o el importe de adquisición o rehabilitación si fuera menor, minorado
   en las subvenciones de la Junta— y una base máxima anual de 9.040 euros. La base de cada
   ejercicio es la menor de las cantidades satisfechas, del tope anual y del tope total ya minorado.
   Así, una subvención que deja el importe de la vivienda por debajo de 9.040 euros reduce la base
   del año, que es el único efecto observable del tope total en una declaración anual: el tope de
   180.000 euros nunca puede ser el que recorte una base anual de 9.040 (ADR 003 §3.b).
2. **Las tres condiciones del art. 11 bis se encadenan como derecho, no como modulación.** Población
   inferior a 3.000 habitantes (art. 11 bis.1.a), adquisición o rehabilitación a partir del 1 de
   enero de 2022 (art. 11 bis.1.b) y aumento patrimonial comprobado (art. 11 bis.5) son requisitos
   simultáneos: sin uno de ellos la deducción es `$0`. Se declara un `label` de importe nulo y se
   encadena la excepción al `label` del cálculo; no se niega ninguna condición dentro de `under
   condition` (`AGENTS.md` §1.2).
3. **Redondeo único en las dos deducciones.** El 10 % y el 25 % se aplican sobre una base ya
   expresada en `money` (los topes legales lo son), y el producto se compone en `decimal` para
   convertirlo a `money` una sola vez (`$1.00 * …`), sin dos productos ni dos divisiones encadenados
   sobre `money` (ADR 003 §3.d.1). La base de la deducción nunca es negativa: se acota en `$0` antes
   del producto (ADR 003 §4.1).
4. **La edad del art. 11 quater se calcula dentro del módulo.** «Menos de 36 años» es
   `taxpayer_age < 36` en años cumplidos a la fecha de devengo (art. 61.3.ª LIRPF), y la edad se
   obtiene con `Fiscal_types.CompletedAge`, que recorta el aniversario al último día del mes cuando
   el 29 de febrero no existe en el año de referencia (ADR 002 y ADR 003 §1.3 y §2.2). Treinta y
   seis años exactos en el día del devengo ya no dan derecho.
5. **El art. 12 bis sustituye al límite de renta, no lo modula.** Para las deducciones que enumera
   —el art. 11 quater entre ellas— «no existirá ningún límite en las bases imponibles general y del
   ahorro» cuando el contribuyente reside en un municipio de menos de 3.000 habitantes y, además,
   forma parte de una familia numerosa o es ascendiente separado legalmente o sin vínculo matrimonial
   con dos hijos. El módulo resuelve ese presupuesto en `article_12_bis_applies` y lo suma como
   alternativa al límite del art. 11 quater.1.d) en `income_limit_met`: los dos caminos conceden el
   mismo derecho y el art. 12 bis no crea una deducción distinta. Los hechos (título de familia
   numerosa y condición de ascendiente con dos hijos) llegan ya acreditados por el llamador
   (ADR 003 §4.2).
6. **El límite de renta es una comparación en `money`.** La suma de las bases imponibles general y
   del ahorro se hace una sola vez y se compara con 30.000 euros en tributación individual y 55.000
   en conjunta (art. 11 quater.1.d), con `<=` porque el texto dice «no supere» (ADR 003 §1.1). Son
   bases imponibles de los arts. 50 y 51 LIRPF, que pueden ser negativas y el módulo no acota: una
   suma negativa queda por debajo de los dos umbrales y cumple el límite (ADR 003 §4.1).
7. **La incompatibilidad del art. 12.1 la resuelve el contribuyente.** El precepto prohíbe
   simultanear la deducción del art. 11 bis con las de los arts. 8 y 11 quater para un mismo
   contribuyente, pero no suprime ni minora ninguna de ellas; el `scope` calcula cada deducción por
   separado y publica su importe, y es el llamador quien elige cuál aplica. No se modela aquí un
   descuento ni un `Conflict` (`AGENTS.md` §1.2 y ADR 004 §2).
8. **El art. 11 bis.3 y 11 bis.4 no se modelan.** Las minoraciones por viviendas anteriores y por
   ganancia exenta por reinversión, y el supuesto de nulidad matrimonial, divorcio o separación
   judicial, dependen de un historial de deducciones y de la titularidad que la spec congelada no
   recibe; el llamador entrega directamente el importe de adquisición o rehabilitación que da origen
   a la deducción y no se reconstruye aquí ninguna base histórica (ADR 003 §4.2).

## Texto literal

### Artículo 11 bis. Deducción por adquisición o rehabilitación de la vivienda habitual en zonas rurales.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica el 10 por ciento de las cantidades que durante el período impositivo satisfagan por la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir su residencia habitual, siempre que se cumplan, simultáneamente, los siguientes requisitos:

a) Que la vivienda esté situada en alguno de los municipios y entidades locales menores de Extremadura en los que la población de derecho a 31 de diciembre sea inferior a 3.000 habitantes.

b) Que la adquisición o rehabilitación de la vivienda se haya producido a partir de la fecha de entrada en vigor de la ley de Medidas ante el reto demográfico y territorial de Extremadura.

2\. La base de esta deducción estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de Medidas de Reforma Económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

La base máxima total de la deducción será de 180.000 euros, o el importe de adquisición o rehabilitación de la vivienda que da origen a la deducción si este fuera menor, minorado por los importes recibidos de la Junta de Extremadura en concepto de subvenciones por la adquisición o rehabilitación de la vivienda. A su vez, la base máxima a aplicar en cada ejercicio será de 9.040 euros.

3\. Cuando se adquiera una vivienda habitual habiendo disfrutado ya de la deducción prevista en este artículo, la base máxima de la deducción se minorará en las cantidades invertidas en la adquisición de las viviendas anteriores, en tanto hubieran sido objeto de desgravación. Cuando con ocasión de la enajenación de una vivienda habitual por la que se hubiera practicado la deducción prevista en este artículo se genere una ganancia patrimonial exenta por reinversión, la base de deducción por la adquisición o rehabilitación de la nueva vivienda se minorará en el importe de la ganancia patrimonial a la que se aplique la exención por reinversión. En este caso, no se podrá practicar deducción por la adquisición de la nueva mientras las cantidades invertidas en la misma no superen tanto el precio de la anterior, en la medida en que haya sido objeto de deducción, como la ganancia patrimonial exenta por reinversión.

4\. En los supuestos de nulidad matrimonial, divorcio o separación judicial, el contribuyente podrá seguir practicando esta deducción, en los términos previstos en la normativa estatal del Impuesto sobre la Renta de las Personas Físicas, por las cantidades satisfechas en el período impositivo para la adquisición de la que fue durante la vigencia del matrimonio su vivienda habitual, siempre que continúe teniendo esta condición para los hijos comunes y el progenitor en cuya compañía queden.

5\. La aplicación de esta deducción requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el período de la imposición exceda del valor que arrojase su comprobación al comienzo del mismo al menos en la cuantía de las inversiones realizadas, sin computar los intereses y demás gastos de financiación. A estos efectos, no se computarán los incrementos o disminuciones de valor experimentados durante el período impositivo por los elementos patrimoniales que al final del mismo sigan formando parte del patrimonio del contribuyente.

6\. Para la aplicación de la deducción prevista en este artículo se tendrán en cuenta los siguientes conceptos:

a) Con carácter general se considera vivienda habitual del contribuyente la edificación que constituya su residencia durante un plazo continuado de, al menos, tres años. No obstante, se entenderá que la vivienda tuvo el carácter de habitual cuando, a pesar de no haber transcurrido dicho plazo, se produzca el fallecimiento del contribuyente o concurran otras circunstancias que necesariamente exijan el cambio de domicilio, tales como celebración de matrimonio, separación matrimonial, traslado laboral, obtención del primer empleo, o cambio de empleo, u otras análogas justificadas. Para que la vivienda constituya la residencia habitual del contribuyente deberá ser habitada de manera efectiva y con carácter permanente por éste, en un plazo de doce meses, contados a partir de la fecha de adquisición o terminación de las obras. No obstante, se entenderá que la vivienda no pierde el carácter de habitual cuando se produzca el fallecimiento del contribuyente o concurran otras circunstancias que necesariamente impidan la ocupación de la vivienda, en los términos previstos en el párrafo anterior. Cuando sean de aplicación las excepciones previstas en los dos párrafos anteriores, la deducción por adquisición de vivienda se practicará hasta el momento en que se den las circunstancias que necesariamente exijan el cambio de vivienda o impidan la ocupación de la misma.

b) Se entenderá por adquisición de vivienda habitual, la adquisición en sentido jurídico del derecho de propiedad o pleno dominio de la misma, aunque éste sea compartido, siendo indiferente el negocio jurídico que la origine.

Se asimilan a la adquisición de vivienda la construcción o ampliación de la misma, en los siguientes términos: Ampliación de vivienda: cuando se produzca el aumento de su superficie habitable, mediante cerramiento de parte descubierta o por cualquier otro medio, de forma permanente y durante todas las épocas del año. Construcción: cuando el contribuyente satisfaga directamente los gastos derivados de la ejecución de las obras, o entregue cantidades a cuenta al promotor de aquéllas, siempre que finalicen en un plazo no superior a cuatro años desde el inicio de la inversión.

c) Se considerarán obras de rehabilitación de la vivienda habitual aquellas que tengan por objeto principal la reconstrucción de la vivienda mediante la consolidación y el tratamiento de las estructuras, fachadas o cubiertas y otras análogas siempre que el coste global de las operaciones de rehabilitación exceda del 25 por ciento del precio de adquisición si se hubiese efectuado ésta durante los dos años inmediatamente anteriores al inicio de las obras de rehabilitación o, en otro caso, del valor de mercado que tuviera la vivienda en el momento de dicho inicio. A estos efectos, se descontará del precio de adquisición o del valor de mercado de la vivienda la parte proporcional correspondiente al suelo.

### Artículo 11 quater. Deducción autonómica por intereses de financiación ajena para la inversión en vivienda habitual para jóvenes.

1\. Los contribuyentes podrán deducirse el 25 % de los intereses satisfechos durante el período impositivo por préstamos hipotecarios obtenidos para financiar la adquisición de su vivienda habitual, con una base de deducción máxima de 1.000,00 euros anuales, siempre que se cumplan los siguientes requisitos:

a) Que el contribuyente tenga su residencia habitual en la Comunidad Autónoma de Extremadura.

b) Que a la fecha de devengo del impuesto el contribuyente tenga menos de 36 años.

c) Que se trate de su primera vivienda.

d) Que la suma de las bases imponibles general y del ahorro no supere los 30.000 euros en tributación individual y 55.000 euros en tributación conjunta.

2\. El concepto de adquisición será el fijado por la normativa estatal vigente a 31 de diciembre de 2012 para la deducción por inversión en vivienda habitual.

3\. Será también aplicable conforme a la normativa estatal vigente a 31 de diciembre de 2012 el requisito de la comprobación de la situación patrimonial del contribuyente.

4\. Mediante Ley de Presupuestos Generales de la Comunidad Autónoma de Extremadura esta deducción podrá modificarse o suprimirse.

### Artículo 12. Incompatibilidades e importe máximo de las deducciones.

1\. La aplicación de las deducciones previstas en los artículos 8 y 11 quater anteriores no podrá simultanearse con la regulada en el artículo 11 bis de esta Ley.

2\. Una vez aplicadas las deducciones recogidas en los artículos anteriores y las establecidas por la normativa del Estado que procedan, la parte autonómica de la cuota líquida no podrá ser negativa.

Si la suma de las deducciones arrojara una cantidad superior a la parte autonómica de la cuota líquida, ésa última será igual a cero.

### Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/extremadura.json`, ticket
`W2-EX-09`, huella `36215a4bc4e4b60630f546dd315ef707109422ca93672c927cac0a8f3bd32ee0`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope ExtremaduraRuralPrimaryResidenceDeduction:
  # Art. 11 bis.1: 10 % de las cantidades satisfechas en el período impositivo por la adquisición
  # o rehabilitación de la vivienda que constituya o vaya a constituir la residencia habitual,
  # en municipios y entidades locales menores de menos de 3.000 habitantes.
  input housing_acquisition_or_rehabilitation_amounts content money
  # Art. 11 bis.2 y 11 bis.1: la base se minora en las subvenciones recibidas de la Junta de
  # Extremadura por la adquisición o rehabilitación de la vivienda.
  input public_subsidies_received content money
  # Art. 11 bis.1.b): la adquisición o rehabilitación debe haberse producido a partir de la
  # entrada en vigor de la ley de medidas ante el reto demográfico y territorial de Extremadura
  # (1 de enero de 2022, Manual práctico de Renta 2025).
  input acquisition_or_rehabilitation_date content date
  input accrual_date content date
  # Art. 11 bis.1.a): municipios y entidades locales menores con población de derecho inferior a
  # 3.000 habitantes a 31 de diciembre.
  input municipality_population content integer
  # Art. 11 bis.5: comprobación de la situación patrimonial del contribuyente.
  input patrimony_increase_verified content boolean
  internal maximum_total_deduction_base content money
  internal maximum_annual_deduction_base content money
  internal deduction_base content money
  internal coefficient content decimal
  output rural_primary_residence_deduction content money

declaration scope ExtremaduraYoungMortgageInterestDeduction:
  # Art. 11 quater.1: 25 % de los intereses satisfechos en el período impositivo por préstamos
  # hipotecarios obtenidos para financiar la adquisición de la vivienda habitual, con una base de
  # deducción máxima de 1.000 euros anuales.
  input mortgage_interest_paid content money
  # Art. 11 quater.1.b) y art. 61.3.ª LIRPF: menos de 36 años a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 11 quater.1.a) y c): residencia habitual en Extremadura y primera vivienda.
  input residence_in_extremadura content boolean
  input first_housing content boolean
  # Art. 11 quater.1.d) y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  internal article_12_bis_applies content boolean
  internal taxpayer_age content integer
  internal age_requirement_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  internal income_limit_met content boolean
  output young_mortgage_interest_deduction content money
```

## Implementación

```catala
scope ExtremaduraRuralPrimaryResidenceDeduction:
  # Art. 11 bis.2: «La base máxima total de la deducción será de 180.000 euros, o el importe de
  # adquisición o rehabilitación de la vivienda que da origen a la deducción si este fuera menor,
  # minorado por los importes recibidos de la Junta de Extremadura en concepto de subvenciones».
  # Se toma el menor de los dos importes legales y se restan las subvenciones; el suelo en `$0`
  # deja en cero una base que las subvenciones llevarían por debajo (ADR 003 §4.1). La comparación
  # y la resta son exactas al céntimo porque los dos operandos son `money` (ADR 003 §3.b).
  definition maximum_total_deduction_base equals
    Money.max of $0,
      ((Money.min of $180,000.00, (housing_acquisition_or_rehabilitation_amounts))
        - public_subsidies_received)

  # Art. 11 bis.2, párrafo segundo: «A su vez, la base máxima a aplicar en cada ejercicio será de
  # 9.040 euros».
  definition maximum_annual_deduction_base equals $9,040.00

  # Art. 11 bis.2: la base del ejercicio es «las cantidades satisfechas» por la adquisición o
  # rehabilitación, acotadas por el tope anual y por la base máxima total ya minorada. Las dos
  # acotaciones se hacen en `money`, sin redondeo alguno, y el suelo en `$0` deja en cero una
  # cantidad satisfecha negativa, que es un dato fuera de dominio del llamador (ADR 003 §4.1).
  definition deduction_base equals
    Money.max of $0,
      (Money.min of maximum_annual_deduction_base,
        (Money.min of housing_acquisition_or_rehabilitation_amounts,
          maximum_total_deduction_base))

  # Art. 11 bis.1: «el 10 por ciento de las cantidades que durante el período impositivo
  # satisfagan». El tipo es una fracción de [0, 1], la unidad de todo tipo de Quod (ADR 003
  # §3.e.2).
  definition coefficient equals 10%

  # Art. 11 bis.1.a), 11 bis.1.b) y 11 bis.5: sin uno de los tres requisitos simultáneos no hay
  # derecho a la deducción. «Población ... inferior a 3.000 habitantes» es `< 3000` en un entero
  # (ADR 003 §1.1); «a partir de la fecha de entrada en vigor» es `>= |2022-01-01|`, el primer día
  # incluido (ADR 003 §1.1 y §2.4); y el aumento patrimonial comprobado entra ya resuelto por el
  # llamador como un único booleano (ADR 003 §4.2). El derecho se declara con un `label` de importe
  # nulo y una excepción encadenada, no con condiciones negadas (`AGENTS.md` §1.2).
  label no_right_to_rural_primary_residence_deduction_art_11_bis
  definition rural_primary_residence_deduction equals $0

  # Art. 11 bis.1: «el 10 por ciento» sobre la base del art. 11 bis.2. La cadena se compone en
  # `decimal` y la conversión a `money` es única, al final (ADR 003 §3.d.1); la base ya está
  # acotada en `$0` y el resultado también, para que una deducción no sea nunca una minoración
  # negativa (ADR 003 §4.1).
  label rural_primary_residence_deduction_art_11_bis
  exception no_right_to_rural_primary_residence_deduction_art_11_bis
  definition rural_primary_residence_deduction
  under condition
    municipality_population < 3000
    and acquisition_or_rehabilitation_date >= |2022-01-01|
    and patrimony_increase_verified
  consequence equals
    $1.00 * (Decimal.max of 0.0, ((decimal of deduction_base) * coefficient))
```

```catala
scope ExtremaduraYoungMortgageInterestDeduction:
  # Art. 11 quater.1.b) y art. 61.3.ª LIRPF: edad cumplida a la fecha de devengo, con
  # `Fiscal_types.CompletedAge`, que recorta el aniversario al último día del mes cuando el 29 de
  # febrero no existe en el año de referencia (ADR 002 y ADR 003 §1.3 y §2.2).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 11 quater.1.b): «a la fecha de devengo del impuesto el contribuyente tenga menos de 36
  # años». «Menos de 36» es `< 36` en años cumplidos: treinta y seis años exactos en el día del
  # devengo ya no dan derecho (ADR 002 y ADR 003 §1.1).
  definition age_requirement_met equals taxpayer_age < 36

  # Art. 12 bis: «no existirá ningún límite en las bases imponibles general y del ahorro siempre
  # que se trate de contribuyentes con residencia habitual en municipios y entidades locales
  # menores con una población inferior a 3.000 habitantes y además: a) formen parte de una familia
  # ... numerosa, o b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos
  # hijos». Las dos condiciones se acumulan y la segunda es una alternativa entre los dos títulos
  # del precepto; los hechos llegan ya acreditados por el llamador (ADR 003 §4.2).
  definition article_12_bis_applies equals
    municipality_population < 3000
    and (large_family_title or single_parent_with_two_children)

  # Art. 11 quater.1: «con una base de deducción máxima de 1.000,00 euros anuales».
  definition maximum_deduction_base equals $1,000.00

  # Art. 11 quater.1: «el 25 % de los intereses satisfechos». Fracción de [0, 1] (ADR 003 §3.e.2).
  definition coefficient equals 25%

  # Art. 11 quater.1.d): «la suma de las bases imponibles general y del ahorro no supere los
  # 30.000 euros en tributación individual y 55.000 euros en tributación conjunta». La suma de dos
  # `money` es exacta (ADR 003 §3.b) y «no supere» es `<=` (ADR 003 §1.1), de modo que el importe
  # exacto conserva el derecho. Las bases pueden ser negativas y no se acotan: una suma negativa
  # queda por debajo de los dos umbrales (ADR 003 §4.1). El art. 12 bis abre una segunda vía al
  # mismo derecho: cuando concurre, no existe límite de renta y el requisito se entiende cumplido.
  definition income_limit_met equals
    article_12_bis_applies
    or ((general_tax_base + savings_tax_base)
      <= (if filing_mode = Individual then $30,000.00 else $55,000.00))

  # Art. 11 quater.1.a), b), c) y d): residencia habitual en Extremadura, menos de 36 años a la
  # fecha de devengo, primera vivienda y límite de bases imponibles. Los cuatro requisitos se
  # acumulan; sin uno de ellos la deducción es `$0`. Se declara con un `label` de importe nulo y
  # una excepción encadenada, no con condiciones negadas (`AGENTS.md` §1.2).
  label no_right_to_young_mortgage_interest_deduction_art_11_quater
  definition young_mortgage_interest_deduction equals $0

  # Art. 11 quater.1: «el 25 % de los intereses ... con una base de deducción máxima de 1.000,00
  # euros anuales». La base es el interés satisfecho acotado en el tope legal y en `$0` —un interés
  # negativo es un dato fuera de dominio (ADR 003 §4.1)—, y el producto se compone en `decimal`
  # con una única conversión a `money` (ADR 003 §3.d.1).
  label young_mortgage_interest_deduction_art_11_quater
  exception no_right_to_young_mortgage_interest_deduction_art_11_quater
  definition young_mortgage_interest_deduction
  under condition
    residence_in_extremadura
    and first_housing
    and age_requirement_met
    and income_limit_met
  consequence equals
    $1.00 * (Decimal.max of 0.0,
      ((decimal of (Money.max of $0,
        (Money.min of maximum_deduction_base, mortgage_interest_paid))) * coefficient))
```
