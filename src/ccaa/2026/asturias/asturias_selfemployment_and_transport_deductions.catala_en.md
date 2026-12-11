> Module Asturias_selfemployment_and_transport_deductions
> Using Fiscal_types

# W2-AS-12 — Establecimiento como autónomos y gastos de transporte público en concejos en riesgo de despoblamiento (arts. 14 quinquies y 14 sexies)

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md`
(`BOE-A-2015-945`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 2/2014, de 22 de octubre, por el que se aprueba el
texto refundido de las disposiciones legales del Principado de Asturias en materia de tributos
cedidos por el Estado. Se copia la redacción vigente en 2026 de los arts. 14 quinquies
(líneas 509 a 529) y 14 sexies (líneas 531 a 559), con sus notas `<small>` de consolidación, que
`sources/README.md` identifica como notas y no como texto articulado. Las notas se transcriben sin el
marcador de cita `> ` de Markdown que llevan en `sources/`: el lector de Markdown de Catala 1.3.2 no
admite una línea que empiece por `>` fuera de un bloque de código («Parsing error after token " "»),
y el texto de la nota queda intacto byte a byte.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-12`, huella
`20a4caafb84e258afbddc72be275e5540ef1e783d0261292da3ed5158a28460a`) y se reproduce aquí sin
cambios:

```catala-metadata
declaration scope AsturiasNewSelfEmploymentDeduction:
  # Art. 14 quinquies.1: 1.000 euros para los contribuyentes que comiencen el ejercicio de
  # una actividad en el Principado como trabajadores autónomos o por cuenta propia, cuando
  # su residencia habitual se ubique en concejos en riesgo de despoblamiento o en crisis
  # demográfica. Art. 14 quinquies.3: se aplica en el período del alta y la situación ha de
  # mantenerse un año, salvo fallecimiento. Art. 14 quinquies.4: no alcanza a quien cesó en
  # la misma actividad en los seis meses anteriores. Art. 14 quinquies.5: base imponible no
  # superior a 35.000 euros en individual ni a 45.000 en conjunta y, en tributación
  # conjunta, el importe se multiplica por el número de contribuyentes con derecho.
  input entitled_taxpayers content integer
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  output new_self_employment_deduction content money

declaration scope AsturiasPublicTransportDeduction:
  # Art. 14 sexies.1: el importe de los gastos en abonos de transporte público de carácter
  # unipersonal y nominal, con el límite de 100 euros. El cuarto párrafo del apartado 2
  # multiplica ese límite por el número de contribuyentes con derecho cuando se tributa
  # conjuntamente, siempre con el límite de los gastos efectivos en que se haya incurrido.
  # Art. 14 sexies.2: además, el 10 por ciento de los gastos de transporte de cada
  # descendiente que genere derecho al mínimo por descendientes y curse bachillerato,
  # formación profesional o enseñanzas universitarias fuera del concejo, con el límite de
  # 300 euros. Art. 14 sexies.5: base imponible no superior a 35.000 euros en individual ni
  # a 45.000 en conjunta.
  # Precondición del llamador: `descendants_studying_outside_council_expenses` llega ya
  # atribuido a este contribuyente —el apartado 2 prorratea por partes iguales entre los de
  # idéntico grado de parentesco y atribuye la deducción a los de grado más cercano—, igual
  # que los abonos de los contribuyentes con derecho en el límite de 100 euros.
  input transport_pass_expenses content money
  input entitled_taxpayers content integer
  input descendants_studying_outside_council_expenses content list of money
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal transport_pass_limit content decimal
  internal descendant_increments content list of decimal
  output public_transport_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **La condición de autónomo y el arraigo en el concejo son hechos del llamador (arts. 14
   quinquies.1 a 4).** El apartado 1 exige comenzar «el ejercicio de una actividad en el Principado
   de Asturias como trabajadores autónomos o por cuenta propia» con residencia habitual en un
   concejo «así clasificados según lo dispuesto en el Decreto 83/2025»; el apartado 2 excluye a los
   autónomos colaboradores y a los socios de sociedades mercantiles de capital; el apartado 3 ancla
   el derecho al período del alta y a su mantenimiento «durante un período mínimo de un año, salvo
   fallecimiento»; y el apartado 4 excluye a quien cesó en la misma actividad en los seis meses
   anteriores. Ninguna de esas circunstancias está en `sources/` —la clasificación de los concejos
   la fija el Decreto 83/2025, que no está en `sources/MANIFEST.json`— y ninguna es una entrada del
   *scope* congelado, así que las acredita el llamador al entregar `entitled_taxpayers` (ADR 003
   §4.2). El módulo no las supone ni las recorta.

2. **`entitled_taxpayers` multiplica, no prorratea (art. 14 quinquies.5).** «Si más de un
   contribuyente de la unidad familiar cumpliese los requisitos para la aplicación de la deducción,
   el importe de la misma será el resultado de multiplicar la deducción de 1.000 euros por el
   número de contribuyentes con derecho a deducción»: es una multiplicación y no un reparto, así
   que no hay divisor que blindar ni parte que componer. En tributación individual el contrato del
   llamador es `entitled_taxpayers = 1`, porque la deducción es «por contribuyente» y la individual
   tiene uno. El contador se acota en 0 con `Integer.max of (…, 0)`: un valor negativo es una
   entrada fuera de dominio y no puede restar del importe (ADR 003 §4.1 y §4.4).

3. **El límite de renta es el mismo en los dos artículos y depende de la modalidad (art. 14
   quinquies.5 y art. 14 sexies.5).** «Base imponible no resulte superior a 35.000 euros en
   tributación individual ni a 45.000 euros en tributación conjunta»: «no resulte superior» es `<=`
   (ADR 003 §1.1), de modo que 35.000,00 euros exactos en individual y 45.000,00 en conjunta dan
   derecho y un céntimo más lo retira. La base imponible que se compara es la suma de las bases
   imponibles general y del ahorro, que es la lectura fijada para la misma expresión del art. 14 en
   el ADR 007 §7. Una base imponible general negativa se conserva con su signo (arts. 48.a y 50.3
   LIRPF, ADR 003 §4.1): el límite se cumple igual y no se recorta.

4. **Sin derecho, importe cero: regla base y excepción positiva.** Los dos *scopes* se modelan como
   las deducciones de `Andalucia_education_deduction`: una regla base de importe cero —el supuesto
   en que no se cumple el límite de renta— y la concesión como excepción de la anterior bajo la
   condición positiva `income_limit_met`. Así no aparece ningún `not` en `under condition`
   (`AGENTS.md` §1.2).

5. **Redondeo único (ADR 003 §3.d.1).** La cadena del art. 14 sexies se arrastra en `decimal` —lo
   que la propia `catala-metadata` fija al declarar `transport_pass_limit` y `descendant_increments`
   como `decimal`— y se convierte a `money` una sola vez con `$1.00 * (…)`. No hay dos productos ni
   dos divisiones encadenados sobre `money`: el 10 % de cada gasto, el tope de 300 euros y el límite
   de 100 euros se componen en `decimal`, se suman y el resultado se redondea al céntimo al final.
   Los 1.000 euros del art. 14 quinquies se multiplican una sola vez sobre `money` por un contador
   entero, producto que no tiene fracción de céntimo.

6. **Suelo en `$0` en cada sumando (ADR 003 §4.1).** Toda deducción en cuota es una minoración y
   nunca es negativa: un gasto negativo —entrada fuera de dominio, clase `negative_money` del
   ticket— aporta `0,00` en lugar de restar de los demás sumandos, tanto en el importe de los
   abonos como en el incremento de cada descendiente.

7. **El límite de 100 euros se multiplica solo en tributación conjunta (art. 14 sexies.1 y 14
   sexies.2, cuarto párrafo).** El apartado 1 fija el límite de 100 euros por contribuyente y el
   cuarto párrafo del apartado 2 dice que, «en el supuesto de tributación conjunta», «el importe de
   la misma será el resultado de multiplicar la deducción por el número de contribuyentes con
   derecho a deducción, siempre con el límite de los gastos efectivos en los que se haya incurrido».
   De ahí las dos operaciones del *scope*: el límite es 100 euros multiplicados por
   `entitled_taxpayers` cuando se tributa conjuntamente y 100 euros cuando se tributa
   individualmente, y la deducción de los abonos es el mínimo entre ese límite y los gastos
   efectivos, que es la cláusula final del párrafo.

8. **El incremento del 10 % es por descendiente y con tope de 300 euros por descendiente (art. 14
   sexies.2).** «Por cada descendiente que genere derecho a la aplicación del mínimo por
   descendientes regulado en el artículo 58 de la Ley del Impuesto y que curse estudios […], el 10
   por ciento de los gastos de transporte originados con el límite de 300 euros»: el tope recae
   sobre el incremento de cada descendiente y no sobre la suma, y no se prorratea —el prorrateo por
   partes iguales y la preferencia del grado de parentesco son del llamador y llegan ya resueltos en
   `descendants_studying_outside_council_expenses`, como fija la precondición de la `catala-metadata`
   y el ADR 004 §8.

9. **La acreditación documental y el período de imputación no se modelan (arts. 14 sexies.3 y
   14 sexies.4).** El apartado 3 exige factura «o cualquier otro medio del tráfico jurídico o
   económico admitido en Derecho» y el apartado 4 imputa la deducción al período en que se efectúa
   el gasto «con independencia del período de vigencia del abono adquirido»: son hechos del
   llamador, que entrega el gasto acreditado y del período, y ningún precepto fijado convierte la
   tenencia del justificante en una condición cuyo incumplimiento reduzca el importe.

## Artículo 14 quinquies. Deducción para contribuyentes que se establezcan como trabajadores por cuenta propia, o autónomos en concejos en riesgo de despoblamiento o en crisis demográfica.

###### Artículo 14 quinquies. Deducción para contribuyentes que se establezcan como trabajadores por cuenta propia, o autónomos en concejos en riesgo de despoblamiento o en crisis demográfica.

1\. Tendrán derecho a practicar una deducción de 1.000 euros los contribuyentes que comiencen el ejercicio de una actividad en el Principado de Asturias como trabajadores autónomos o por cuenta propia cuando su residencia habitual se ubique en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias.

2\. A efectos de la presente deducción, y con independencia de su situación de alta en el régimen especial de la Seguridad Social o en la mutualidad de previsión social correspondiente, no tendrán la consideración de trabajadores por cuenta propia o autónomos, los autónomos colaboradores ni los socios de sociedades mercantiles de capital.

3\. Esta deducción se aplicará en el período impositivo en el que se produzca el inicio de la actividad, entendiendo por tal la fecha del alta en el régimen especial de la Seguridad Social o en la mutualidad de previsión social correspondiente. La situación de alta habrá de mantenerse durante un período mínimo de un año, salvo fallecimiento dentro de dicho período.

4\. No podrán beneficiarse de la presente deducción quienes, en los seis meses inmediatamente anteriores a la fecha de inicio de la actividad que sirve de base a la deducción, hubieran cesado en la misma actividad. A estos efectos, se entenderá como fecha de cese en la actividad la de la baja en el régimen especial de la Seguridad Social o, en su caso, en la mutualidad correspondiente.

5\. Solo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35.000 euros en tributación individual ni a 45.000 euros en tributación conjunta. En el supuesto de tributación conjunta, si más de un contribuyente de la unidad familiar cumpliese los requisitos para la aplicación de la deducción, el importe de la misma será el resultado de multiplicar la deducción de 1.000 euros por el número de contribuyentes con derecho a deducción.

6\. **(Suprimido)**

<small>Se modifican la rúbrica y el apartado 1 y se suprime el 6 por el art. 39.8 a 10 de la Ley 5/2025, de 31 de diciembre. [Ref. BOE-A-2026-2888](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2888)</small>

<small>Se modifica por el art. 38.12 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

<small>Se modifica el apartado 6 por el art. 39.4 de la Ley 3/2020, de 30 de diciembre. [Ref. BOE-A-2021-905](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-905)</small>

<small>Se añade por el art. 37.2 de la Ley 8/2019, de 30 de diciembre. [Ref. BOE-A-2020-1203](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-1203)</small>

El apartado 1 fija la magnitud —1.000 euros— y su hecho: comenzar el ejercicio de una actividad como
trabajador autónomo o por cuenta propia con residencia habitual en un concejo en riesgo de
despoblamiento o en crisis demográfica; el apartado 2 excluye a los autónomos colaboradores y a los
socios de sociedades mercantiles de capital; el apartado 3 ancla el derecho al período del alta y
exige mantenerla un año salvo fallecimiento; el apartado 4 excluye a quien cesó en los seis meses
anteriores; y el apartado 5 pone el límite de base imponible y la multiplicación por contribuyente
en la conjunta. Todos esos hechos llegan acreditados en `entitled_taxpayers` (decisión 1) y el
módulo aplica la cuantía y el límite de renta.

```catala
scope AsturiasNewSelfEmploymentDeduction:
  # Contrato de las entradas:
  # -- entitled_taxpayers: integer. Art. 14 quinquies.5: «el número de contribuyentes con derecho a
  #    deducción» de la unidad familiar. Es 1 en tributación individual. El llamador acredita las
  #    circunstancias de los apartados 1 a 4: el alta en el régimen especial de la Seguridad Social o
  #    en la mutualidad en el período, su mantenimiento durante un año salvo fallecimiento, la
  #    ausencia de cese en la misma actividad en los seis meses anteriores, la condición de
  #    trabajador por cuenta propia no colaborador ni socio de sociedad mercantil de capital y la
  #    residencia habitual en un concejo clasificado por el Decreto 83/2025 (decisión 1).
  # -- general_tax_base: money. Art. 14 quinquies.5: base imponible general de la declaración, la que
  #    publica `Tax_bases_integration`. Se conserva con su signo (arts. 48.a y 50.3 LIRPF).
  # -- savings_tax_base: money. Art. 14 quinquies.5: base imponible del ahorro de la declaración.
  # -- filing_mode: Fiscal_types.FilingMode. Art. 14 quinquies.5: «tributación individual» frente a
  #    «tributación conjunta», que decide el umbral aplicable.

  # Art. 14 quinquies.5: «base imponible no resulte superior a 35.000 euros en tributación individual
  # ni a 45.000 euros en tributación conjunta». «No resulte superior» es `<=` (ADR 003 §1.1):
  # 35.000,00 euros exactos en individual y 45.000,00 en conjunta dan derecho, y un céntimo más lo
  # retira. La base imponible es la suma de las dos bases (ADR 007 §7) y una base general negativa se
  # conserva con su signo (ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $35,000.00
    else (general_tax_base + savings_tax_base) <= $45,000.00

  # Art. 14 quinquies.5: sin bases imponibles dentro del límite no hay derecho a la deducción. Es la
  # regla base del importe y la concede la excepción positiva de abajo, sin ninguna condición negativa
  # en `under condition` (AGENTS.md §1.2).
  label no_right_to_new_self_employment_deduction_art_14_quinquies_5
  definition new_self_employment_deduction equals $0

  # Art. 14 quinquies.1 y 14 quinquies.5: 1.000 euros por cada contribuyente con derecho. Es una
  # multiplicación y no un prorrateo, así que no hay divisor y el contador se acota en 0 (decisión 2;
  # ADR 003 §4.1 y §4.4). El producto sobre `money` es único y exacto: el contador es entero y la
  # cuantía es un importe legal con céntimos, de modo que no hay fracción de céntimo que redondear
  # (ADR 003 §3.d.1).
  label new_self_employment_deduction_art_14_quinquies_1
  exception no_right_to_new_self_employment_deduction_art_14_quinquies_5
  definition new_self_employment_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      ($1,000.00 * (decimal of (Integer.max of (entitled_taxpayers, 0))))
```

## Artículo 14 sexies. Deducción por gastos de transporte público para residentes en concejos en riesgo de despoblamiento o en crisis demográfica.

###### Artículo 14 sexies. Deducción por gastos de transporte público para residentes en concejos en riesgo de despoblamiento o en crisis demográfica.

1\. Los contribuyentes que tengan su residencia habitual en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias, podrán practicar una deducción por el importe de los gastos en que incurran para adquirir abonos de transporte público de carácter unipersonal y nominal, con el límite de 100 euros.

2\. Adicionalmente, los contribuyentes podrán deducirse por cada descendiente que genere derecho a la aplicación del mínimo por descendientes regulado en el artículo 58 de la Ley del Impuesto y que curse estudios de bachillerato, de formación profesional o enseñanzas universitarias fuera del concejo en riesgo de despoblación, el 10 por ciento de los gastos de transporte originados con el límite de 300 euros, siempre y cuando los citados gastos se deban a la adquisición de abonos de transporte público de carácter unipersonal y nominal.

Cuando varios contribuyentes tengan distinto grado de parentesco con quien curse los estudios que originan el derecho a la deducción, solamente podrán practicar la deducción los de grado más cercano.

Cuando el descendiente conviva con más de un contribuyente con los que tenga idéntico grado de parentesco, el importe de la deducción se prorrateará entre ellos por partes iguales aplicándose la deducción en la declaración de aquellos que cumplan los requisitos establecidos.

En el supuesto de tributación conjunta, si más de un contribuyente de la unidad familiar cumpliese los requisitos para la aplicación de la deducción de hasta 100 euros, el importe de la misma será el resultado de multiplicar la deducción por el número de contribuyentes con derecho a deducción, siempre con el límite de los gastos efectivos en los que se haya incurrido.

3\. En su caso, la acreditación documental de los gastos que generen derecho a deducción deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

4\. Esta deducción se aplicará en el período impositivo en el que se efectúe el gasto con independencia del período de vigencia del abono adquirido.

5\. Solo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35.000 euros en tributación individual ni a 45.000 euros en tributación conjunta.

6\. **(Suprimido)**

<small>Se modifican la rúbrica y el apartado 1 y se suprime el 6 por el art. 39.11 a 13 de la Ley 5/2025, de 31 de diciembre. [Ref. BOE-A-2026-2888](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2888)</small>

<small>Se modifica por el art. 38.13 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

<small>Se modifica por el art. 39.1 de la Ley 6/2021, de 30 de diciembre. [Ref. BOE-A-2022-863](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-863)</small>

<small>Se modifica por el art. 39.5 de la Ley 3/2020, de 30 de diciembre. [Ref. BOE-A-2021-905](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-905)</small>

<small>Se añade por el art. 37.3 de la Ley 8/2019, de 30 de diciembre. [Ref. BOE-A-2020-1203](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-1203)</small>

El apartado 1 da el importe de los gastos en abonos de transporte público unipersonales y nominales
con el límite de 100 euros; el apartado 2 añade el 10 por ciento de los gastos de transporte de cada
descendiente que curse estudios fuera del concejo con el límite de 300 euros, prorratea entre los
contribuyentes del mismo grado de parentesco, prefiere a los de grado más cercano y multiplica el
límite de 100 euros por el número de contribuyentes con derecho en la conjunta, siempre con el tope
de los gastos efectivos; el apartado 5 pone el límite de base imponible, igual al del art. 14
quinquies.5. El reparto entre contribuyentes y la calificación del descendiente llegan resueltos en
la entrada, según la precondición de la `catala-metadata` (decisión 8).

```catala
scope AsturiasPublicTransportDeduction:
  # Contrato de las entradas:
  # -- transport_pass_expenses: money. Art. 14 sexies.1: «el importe de los gastos en que incurran
  #    para adquirir abonos de transporte público de carácter unipersonal y nominal» de los
  #    contribuyentes con derecho, acreditados con factura o medio admitido en Derecho (apartado 3) y
  #    del período en que se efectúa el gasto (apartado 4).
  # -- entitled_taxpayers: integer. Art. 14 sexies.2, cuarto párrafo: «el número de contribuyentes con
  #    derecho a deducción» de la unidad familiar; 1 en tributación individual.
  # -- descendants_studying_outside_council_expenses: list of money. Art. 14 sexies.2: un elemento
  #    por descendiente que genere derecho al mínimo por descendientes del art. 58 LIRPF y curse
  #    bachillerato, formación profesional o enseñanzas universitarias fuera del concejo, con el
  #    gasto de transporte en abonos unipersonales y nominales ya atribuido a este contribuyente: el
  #    párrafo segundo prefiere a los de grado más cercano y el tercero prorratea por partes iguales
  #    entre los del mismo grado (decisión 8).
  # -- general_tax_base: money. Art. 14 sexies.5: base imponible general de la declaración, que se
  #    conserva con su signo (arts. 48.a y 50.3 LIRPF).
  # -- savings_tax_base: money. Art. 14 sexies.5: base imponible del ahorro de la declaración.
  # -- filing_mode: Fiscal_types.FilingMode. Art. 14 sexies.2, cuarto párrafo, y 14 sexies.5: decide la
  #    multiplicación del límite y el umbral aplicable.

  # Art. 14 sexies.5: «base imponible no resulte superior a 35.000 euros en tributación individual ni a
  # 45.000 euros en tributación conjunta». Mismo umbral y mismo operador que el art. 14 quinquies.5,
  # con la base imponible como suma de las dos bases (ADR 003 §1.1 y ADR 007 §7).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $35,000.00
    else (general_tax_base + savings_tax_base) <= $45,000.00

  # Art. 14 sexies.1 y 14 sexies.2, cuarto párrafo: el límite de 100 euros, multiplicado por el número
  # de contribuyentes con derecho solo «en el supuesto de tributación conjunta». El contador se acota
  # en 0 (ADR 003 §4.1 y §4.4) y se arrastra en `decimal`, no en `money`, para que la comparación con
  # los gastos efectivos y la suma con los incrementos de los descendientes ocurran sin redondeos
  # intermedios (ADR 003 §3.d.1).
  definition transport_pass_limit equals
    if filing_mode = Joint
    then 100.0 * (decimal of (Integer.max of (entitled_taxpayers, 0)))
    else 100.0

  # Art. 14 sexies.2: «el 10 por ciento de los gastos de transporte originados con el límite de 300
  # euros» por cada descendiente. El tope es de cada sumando y no de la suma (decisión 8) y el suelo
  # en 0.0 deja un gasto negativo en 0,00 en lugar de restar de los demás descendientes (ADR 003
  # §4.1). Los dos términos se componen en `decimal`: la conversión a `money` es una sola, al final.
  definition descendant_increments equals
    map each expense among descendants_studying_outside_council_expenses to
      Decimal.max of (0.0,
        Decimal.min of (300.0, 10% * (decimal of expense)))

  # Art. 14 sexies.5: sin bases imponibles dentro del límite no hay derecho a la deducción. Regla base
  # del importe, con la concesión como excepción positiva y sin ninguna condición negativa
  # (AGENTS.md §1.2).
  label no_right_to_public_transport_deduction_art_14_sexies_5
  definition public_transport_deduction equals $0

  # Art. 14 sexies.1 y 14 sexies.2: la deducción es el mínimo entre los gastos efectivos en abonos y
  # el límite de 100 euros —multiplicado por contribuyente en la conjunta—, más el 10 por ciento de
  # los gastos de cada descendiente acotado en 300 euros. Los dos sumandos se acotan en 0 por
  # separado (ADR 003 §4.1) y toda la cadena se convierte a `money` una sola vez (ADR 003 §3.d.1), de
  # modo que el 10 por ciento de un gasto con fracción de céntimo se redondea al céntimo más próximo
  # solo al final.
  label public_transport_deduction_art_14_sexies_1
  exception no_right_to_public_transport_deduction_art_14_sexies_5
  definition public_transport_deduction
  under condition income_limit_met
  consequence equals
    $1.00 * (Decimal.max of (0.0,
               Decimal.min of ((decimal of transport_pass_expenses), transport_pass_limit))
             + Decimal.sum of descendant_increments)
```
