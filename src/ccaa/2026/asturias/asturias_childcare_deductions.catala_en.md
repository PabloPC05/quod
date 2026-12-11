> Module Asturias_childcare_deductions
> Using Fiscal_types

# W2-AS-10 — Gastos de descendientes en centros de cero a tres años y cuidado de descendientes
# hasta 25 años (arts. 14 bis y 14 duodecies)

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md`
(`BOE-A-2015-945`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 2/2014, de 22 de octubre, por el que se aprueba el
texto refundido de las disposiciones legales del Principado de Asturias en materia de tributos
cedidos por el Estado. Se copia la redacción vigente en 2026 —la que resulta de la última reforma
del art. 14 bis (art. 39.4 de la Ley 5/2025) y del art. 14 duodecies (art. 39.16 de la misma
ley)— y se transcriben también las notas `<small>` de consolidación que documentan el historial de
reformas de los dos preceptos, porque el ticket las fija con su texto y `sources/README.md`
confirma que el fichero está consolidado a 2026-01-01 y que la norma no contiene redacción con
efectos 1 de enero de 2027.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-10`, huella
`481becbcf68389f7b518351bd3a01621c5069e48348be38bf50828bfaebc4b54`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration structure AsturiasChildcareExpense:
  data deductible_expense content money
  data regional_aid_for_same_care content money
  data qualifying_months content integer

declaration scope AsturiasChildcareDeduction:
  # Art. 14 bis.1: 15 por ciento de las cantidades satisfechas en el período en concepto de
  # gastos de descendientes en centros de cero a tres años, con el límite de 500 euros
  # anuales por cada descendiente que no supere esa edad. Art. 14 bis.2: 30 por ciento con
  # un límite de 1.000 euros anuales para los contribuyentes con residencia habitual en
  # concejos en riesgo de despoblamiento o en crisis demográfica. Art. 14 bis.3: base
  # imponible no superior a 26.000 euros en individual ni a 37.000 en conjunta, elevada a
  # 35.000 y 45.000 para los residentes en esos concejos. Art. 14 bis.4: en el período en
  # que el menor cumple los tres años, la deducción y su límite se calculan de forma
  # proporcional al número de meses en que se cumplen los requisitos. Art. 14 bis.5: la
  # deducción se minora, por cada descendiente, en las ayudas del Principado asociadas a
  # esos gastos; el Manual práctico de Renta 2025 precisa que la minoración va sobre la
  # deducción ya limitada y que el mes en que el menor cumple los tres años computa.
  # Art. 14 bis.6: prorrateo por partes iguales entre los contribuyentes con derecho.
  input childcare_expenses content list of AsturiasChildcareExpense
  input residence_in_depopulation_risk_council content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal deduction_percentage content decimal
  internal maximum_per_descendant content decimal
  internal sharing_share content decimal
  internal amount_per_descendant content list of decimal
  output childcare_deduction content money

declaration scope AsturiasDescendantCareDeduction:
  # Art. 14 duodecies.1: 600 euros por cada descendiente que genere derecho a la aplicación
  # del mínimo por descendientes del art. 58 LIRPF, y también hasta que el descendiente
  # cumpla los 26 años aunque no lo genere, si cumple los restantes requisitos de ese
  # artículo. Art. 14 duodecies.2: base imponible no superior a 35.000 euros en individual
  # ni a 45.000 en conjunta. Art. 14 duodecies.3: en el período en que el descendiente
  # cumpla veintiséis años, el importe se calcula de forma proporcional al número de meses
  # en que se cumplen los requisitos; el Manual práctico de Renta 2025 precisa que solo
  # computa hasta el mes anterior a aquel en que cumple esa edad. Art. 14 duodecies.4:
  # prorrateo por partes iguales entre los contribuyentes con derecho.
  input descendant_qualifying_months content list of integer
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal sharing_share content decimal
  internal amount_per_descendant content list of decimal
  output descendant_care_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **La lista de gastos llega ya depurada por el llamador (art. 14 bis.1 y 14 bis.6).** Cada
   elemento de `childcare_expenses` es un descendiente que da derecho a la deducción: el llamador
   comprueba que el menor no supera los tres años —salvo el período en que cumple los tres, que
   entra por el apartado 4—, que el gasto corresponde a un centro de cero a tres años y que los
   progenitores, adoptantes o tutores conviven con el menor (apartado 6). Esos hechos no están en
   `sources/` y el módulo no los recalifica (ADR 003 §4.2).

2. **Los concejos en riesgo de despoblamiento o en crisis demográfica son un hecho del llamador
   (art. 14 bis.2).** El apartado 2 remite a la clasificación del Decreto 83/2025, de 23 de junio,
   que no está en `sources/MANIFEST.json`: la entrada es el booleano
   `residence_in_depopulation_risk_council` y el módulo no interpreta la zonificación demográfica
   (ADR 003 §4.2). De ese booleano dependen las tres magnitudes que el precepto eleva: el
   porcentaje, el tope por descendiente y los dos límites de base imponible.

3. **El porcentaje y el tope viajan en `decimal` (art. 14 bis.1, 14 bis.2 y ADR 003 §3.d.1).** El
   15 % —30 % con residencia en los concejos del apartado 2— se aplica sobre el gasto y el tope de
   500,00 o 1.000,00 euros se aplica después, sobre el producto. Toda la cadena de cada descendiente
   —porcentaje, tope, meses, ayudas y prorrateo— se compone en `decimal` y se convierte a `money` una
   sola vez, al final del *scope*, de modo que no hay dos productos ni dos divisiones encadenadas
   sobre `money` (`AGENTS.md` §5.4). Por eso `maximum_per_descendant` es un `decimal` con el importe
   legal en euros y no un `money`: el tope entra en la comparación sin redondear nada.

4. **El prorrateo por meses del apartado 4 escala a la vez la deducción y su tope.** «La deducción y
   el límite a la misma […] se calcularán de forma proporcional al número de meses en que se cumplan
   los requisitos»: como las dos magnitudes se multiplican por el mismo cociente
   `meses ÷ 12`, el resultado es idéntico a `min(porcentaje × gasto; tope) × meses ÷ 12`, y así se
   calcula. El número de meses llega por descendiente en `qualifying_months`, ya contado como el
   Manual práctico de Renta 2025 precisa —el mes en que el menor cumple los tres años computa—, con
   la precondición de un entero en `[0, 12]` que el módulo acota por ambos extremos.

5. **La minoración por ayudas del apartado 5 va sobre la deducción ya limitada y después del
   prorrateo por meses.** El Manual práctico de Renta 2025 precisa el orden —minoración sobre la
   deducción ya limitada—, así que las ayudas del Principado asociadas al cuidado de hijos de cero a
   tres años se restan del importe que ya ha pasado por el porcentaje, por el tope y por los meses, y
   no de la base de la deducción. La resta se acota en `$0` porque una deducción en cuota nunca es
   negativa (ADR 003 §4.1): un importe de ayudas superior a la deducción deja ese descendiente en
   cero y no resta de los demás.

6. **Acotar primero y prorratear después (art. 14 bis.6).** «Cuando exista más de un contribuyente
   con derecho […], el importe de la deducción se prorrateará por partes iguales en la declaración de
   cada uno de ellos»: lo que se reparte es la deducción ya calculada por descendiente —con su tope y
   sus ayudas descontadas—, no una base de gasto por cabeza. La suma de las partes iguales no supera
   nunca el total, que es la única lectura en la que el prorrateo tiene algo que repartir; es la misma
   composición que el ADR 007 §6 fija para el art. 14 de esta ley. La suma de los importes por
   descendiente se arrastra en `decimal` y se multiplica por la parte una sola vez.

7. **El límite de renta del apartado 3 se mide sobre la suma de las bases imponibles y depende de la
   modalidad.** «No resulte superior» es `<=` (ADR 003 §1.1): 26.000,00 euros exactos en individual y
   37.000,00 en conjunta —35.000,00 y 45.000,00 con residencia en los concejos del apartado 2— dan
   derecho a la deducción, y un céntimo más lo retira. Una base imponible general negativa se conserva
   con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la suma se cumple igual y no se recorta. La
   salida es la misma para tributación individual y conjunta: el precepto no distingue el prorrateo
   por modalidad, solo el umbral.

8. **Sin derecho, importe cero: regla base y excepción positiva.** Como en `Andalucia_education_deduction`
   y `Andalucia_birth_and_adoption_deductions`, el importe se modela con una regla base de cero —el
   supuesto en que no se cumple el límite de renta del apartado 3— y la concesión como `exception` de
   la anterior bajo la condición positiva `income_limit_met`, sin ningún `not` en `under condition`
   (`AGENTS.md` §1.2 y `docs/CATALA_1X_SPEC.md` §3.3).

9. **La incompatibilidad de los arts. 14 bis.7 y 14 duodecies.5 no se modela dentro de un *scope*.**
   Los dos preceptos se declaran incompatibles entre sí, pero la incompatibilidad es una regla de
   agregación entre dos deducciones que la declaración aplica o no en bloque, y la `catala-metadata`
   congelada no recibe ninguna entrada que la exprese. Se documenta aquí y la resuelve el llamador al
   invocar los dos *scope*: no se inventa una condición que la spec no fija (`AGENTS.md` §1.1).

10. **El art. 14 duodecies se mide en meses por descendiente (art. 14 duodecies.3).** La cuantía es
    fija —600 euros por descendiente—, sin porcentaje ni tope individual, así que la única magnitud
    variable es el número de meses con derecho: 12 en un período completo y los que correspondan en el
    período en que el descendiente cumple veintiséis años, en el que el Manual práctico de Renta 2025
    precisa que solo computa hasta el mes anterior a aquel en que cumple esa edad. El dato entra ya
    contado en `descendant_qualifying_months`, un mes por elemento de la lista y por descendiente con
    derecho —incluidos los que no generan el mínimo por descendientes del art. 58 LIRPF y cumplen los
    restantes requisitos de ese artículo—, con la precondición de un entero en `[0, 12]`. El prorrateo
    del apartado 4 y el orden de la cadena siguen la decisión 6, con el mismo acotado en `$0` por
    sumando.

## Artículo 14 bis. Deducción por gastos de descendientes en centros de cero a tres años.

###### Artículo 14 bis. Deducción por gastos de descendientes en centros de cero a tres años.

1\. Los contribuyentes podrán deducir el 15 por ciento de las cantidades satisfechas en el período impositivo en concepto de gastos de descendientes en centros de cero a tres años con el límite de 500 euros anuales por cada descendiente que no supere la citada edad.

2\. El porcentaje de deducción será del 30 por ciento con un límite de 1.000 euros anuales para contribuyentes con residencia habitual en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias.

3\. Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 26.000 euros en tributación individual ni a 37.000 euros en tributación conjunta. No obstante, para contribuyentes con residencia en concejos en riesgo de despoblación, los límites de base imponible serán de 35.000 en tributación individual y 45.000 euros en tributación conjunta.

4\. La deducción y el límite a la misma en el período impositivo en el que el menor cumpla los tres años se calcularán de forma proporcional al número de meses en que se cumplan los requisitos previstos en el presente artículo.

5\. La deducción establecida en el presente artículo deberá minorarse, por cada descendiente, en la cantidad correspondiente a las ayudas percibidas en el período impositivo procedentes del Principado de Asturias asociadas a los gastos generados por el cuidado de hijos de cero a tres años.

6\. La deducción únicamente resultará aplicable cuando los progenitores, adoptantes, o tutores convivan con el menor. Cuando exista más de un contribuyente con derecho a la aplicación del beneficio fiscal, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos, aplicándose únicamente a aquellos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

7\. La presente deducción será incompatible con la prevista en el artículo 14 duodecies del presente texto refundido.

- <small>Se modifican los apartados 1 y 2 por el art. 39.4 de la Ley 5/2025, de 31 de diciembre. [Ref. BOE-A-2026-2888](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2888)</small>

- <small>Se modifica por el art. 38.9 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

- <small>Se modifica por el art. 39.3 de la Ley 3/2020, de 30 de diciembre. [Ref. BOE-A-2021-905](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-905)</small>

- <small>Se añade por el art. 13.2 de la Ley 11/2014, de 29 de diciembre. [Ref. BOE-A-2015-1764](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1764).</small>

El apartado 1 fija el porcentaje y el tope por descendiente —el 15 % de las cantidades satisfechas en
el período, con un máximo de 500 euros anuales por cada descendiente que no supere los tres años—; el
apartado 2 eleva las dos magnitudes al 30 % y 1.000 euros para los contribuyentes con residencia
habitual en los concejos que clasifica el Decreto 83/2025; el apartado 3 somete el derecho a la base
imponible, con dos pares de umbrales según esa misma residencia; el apartado 4 prorratea la deducción y
su límite por los meses en que se cumplen los requisitos en el período en que el menor cumple los tres
años; el apartado 5 resta de cada descendiente las ayudas del Principado asociadas al mismo cuidado; el
apartado 6 exige la convivencia con el menor y reparte el importe por partes iguales entre los
contribuyentes con derecho; y el apartado 7 declara la incompatibilidad con el art. 14 duodecies. El
tope de 500,00 o 1.000,00 euros es un importe legal en `money` que aquí se arrastra en `decimal` para
que el único redondeo de la cadena sea la conversión final (ADR 003 §3.d.1).

```catala
scope AsturiasChildcareDeduction:
  # Art. 14 bis.3: «Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no
  # resulte superior a 26.000 euros en tributación individual ni a 37.000 euros en tributación
  # conjunta. No obstante, para contribuyentes con residencia en concejos en riesgo de despoblación,
  # los límites de base imponible serán de 35.000 en tributación individual y 45.000 euros en
  # tributación conjunta». «No resulte superior» es `<=` (ADR 003 §1.1): 26.000,00 euros exactos en
  # individual y 37.000,00 en conjunta —35.000,00 y 45.000,00 con la residencia del apartado 2— dan
  # derecho, y un céntimo más lo retira. Una base imponible general negativa se conserva con su signo
  # (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la suma se cumple igual y no se recorta.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base)
         <= (if residence_in_depopulation_risk_council then $35,000.00 else $26,000.00)
    else (general_tax_base + savings_tax_base)
         <= (if residence_in_depopulation_risk_council then $45,000.00 else $37,000.00)

  # Art. 14 bis.1 y 14 bis.2: «el 15 por ciento» y «El porcentaje de deducción será del 30 por
  # ciento […] para contribuyentes con residencia habitual en concejos en riesgo de despoblamiento o
  # en crisis demográfica». El tipo se arrastra en `decimal` para que el único redondeo de cada
  # descendiente sea el de la conversión final a `money`.
  definition deduction_percentage equals
    if residence_in_depopulation_risk_council then 30% else 15%

  # Art. 14 bis.1 y 14 bis.2: «con el límite de 500 euros anuales por cada descendiente» y «con un
  # límite de 1.000 euros anuales» en los concejos del apartado 2. El tope es por descendiente y no
  # por declaración, y se guarda en `decimal` porque entra en la misma cadena que el porcentaje y los
  # meses (ADR 003 §3.d.1).
  definition maximum_per_descendant equals
    if residence_in_depopulation_risk_council then 1000.00 else 500.00

  # Art. 14 bis.6: «el importe de la deducción se prorrateará por partes iguales». El divisor se acota
  # con `Integer.max` para que ningún prorrateo divida por cero (precondición: entero >= 1).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 14 bis.1, 14 bis.2, 14 bis.4 y 14 bis.5, por descendiente: el porcentaje del gasto acotado en
  # el tope del apartado 1 o 2, el resultado prorrateado por los meses en que se cumplen los
  # requisitos y, por último, minorado en las ayudas del Principado. El apartado 4 prorratea «la
  # deducción y el límite a la misma», es decir los dos a la vez, de modo que el cociente de meses se
  # aplica después del `Decimal.min` y no dentro de él: con el tope de 1.000 euros y seis meses, la
  # deducción de un gasto de 4.000,00 es 500,00 y no 600,00. La resta se acota en `0.0` para que un
  # importe de ayudas superior a la deducción deje ese descendiente en `$0` y no reste del resto
  # (ADR 003 §4.1); el número de meses se acota en `[0, 12]` por ser una precondición del llamador.
  definition amount_per_descendant equals
    map each expense among childcare_expenses to
      let deduction_limited_by_months equals
        Decimal.min of maximum_per_descendant,
          (deduction_percentage * (decimal of expense.deductible_expense))
      in
      Decimal.max of 0.0,
        ((deduction_limited_by_months
          * ((decimal of (Integer.min of (Integer.max of (expense.qualifying_months, 0)), 12))
             / 12.0))
         - (decimal of expense.regional_aid_for_same_care))

  # Art. 14 bis.3: sin bases imponibles dentro del límite no hay derecho a la deducción. Es la regla
  # base del importe y la concede la excepción positiva de abajo, sin ningún `not` (AGENTS.md §1.2).
  label no_right_to_childcare_deduction_art_14_bis_3
  definition childcare_deduction equals $0

  # Art. 14 bis.1 a 14 bis.6: la deducción es la suma de los importes por descendiente —cada uno ya
  # acotado en su tope, en los meses y en `0.0`— repartida por partes iguales entre los contribuyentes
  # con derecho. La suma y el reparto se hacen en `decimal` y la conversión a `money` es única
  # (ADR 003 §3.d.1): no hay dos productos ni dos divisiones encadenados sobre `money`.
  label childcare_deduction_art_14_bis
  exception no_right_to_childcare_deduction_art_14_bis_3
  definition childcare_deduction
  under condition income_limit_met
  consequence equals
    $1.00 * ((Decimal.sum of amount_per_descendant) * sharing_share)
```

## Artículo 14 duodecies. Deducción por el cuidado de descendientes o adoptados de hasta 25 años de edad.

###### Artículo 14 duodecies. Deducción por el cuidado de descendientes o adoptados de hasta 25 años de edad.

1\. Los contribuyentes podrán deducir 600 euros por cada descendiente que genere derecho a la aplicación del mínimo por descendientes regulado en el artículo 58 de la Ley del Impuesto.

La deducción será igualmente aplicable hasta que el descendiente cumpla los 26 años de edad, aun cuando no genere derecho a la aplicación del mínimo por descendientes, siempre que cumplan los restantes requisitos definidos en el citado artículo 58.

2\. Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35 000 euros en tributación individual ni a 45 000 euros en tributación conjunta.

3\. En el período impositivo en el que el descendiente cumpla veintiséis años el importe de la deducción se calculará de forma proporcional al número de meses en que se cumplan los requisitos previstos en el presente artículo.

4\. La deducción únicamente resultará aplicable cuando los progenitores, adoptantes, o tutores convivan con el descendiente. Cuando exista más de un contribuyente con derecho a la aplicación del beneficio fiscal, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos, aplicándose únicamente a aquellos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

5\. La presente deducción será incompatible con la prevista en el artículo 14 bis del presente texto refundido.

- <small>Se modifica el apartado 1 por el art. 39.16 de la Ley 5/2025, de 31 de diciembre. [Ref. BOE-A-2026-2888](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2888)</small>

- <small>Se modifica el apartado 1 por el 39.4 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>

- <small>Se modifica por el art. 39.10 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

- <small>Se añade por el art. 38.17 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

El apartado 1 fija la cuantía —600 euros por cada descendiente que genere derecho al mínimo por
descendientes del art. 58 LIRPF, y también por el que cumpla los restantes requisitos de ese artículo
hasta que cumpla los 26 años aunque no lo genere—; el apartado 2 somete el derecho a la base imponible,
con 35.000 euros en tributación individual y 45.000 en conjunta; el apartado 3 prorratea el importe por
los meses en que se cumplen los requisitos en el período en que el descendiente cumple veintiséis años;
el apartado 4 exige la convivencia y reparte el importe por partes iguales entre los contribuyentes con
derecho; y el apartado 5 declara la incompatibilidad con el art. 14 bis. No hay porcentaje ni tope
individual: la única magnitud elástica es el número de meses con derecho, que llega ya contado por
descendiente en `descendant_qualifying_months`.

```catala
scope AsturiasDescendantCareDeduction:
  # Art. 14 duodecies.2: «Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible
  # no resulte superior a 35 000 euros en tributación individual ni a 45 000 euros en tributación
  # conjunta». «No resulte superior» es `<=` (ADR 003 §1.1): 35.000,00 euros exactos en individual y
  # 45.000,00 en conjunta dan derecho, y un céntimo más lo retira. Una base imponible general negativa
  # se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la suma se cumple igual y no se
  # recorta.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $35,000.00
    else (general_tax_base + savings_tax_base) <= $45,000.00

  # Art. 14 duodecies.4: «el importe de la deducción se prorrateará por partes iguales». El divisor se
  # acota con `Integer.max` para que ningún prorrateo divida por cero (precondición: entero >= 1).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 14 duodecies.1 y 14 duodecies.3, por descendiente: los 600 euros prorrateados por los meses
  # en que se cumplen los requisitos —12 en un período completo y los que correspondan en el período en
  # que el descendiente cumple los veintiséis años, contados por el llamador hasta el mes anterior a
  # aquel en que cumple esa edad—. El número de meses se acota en `[0, 12]` por ser una precondición
  # del llamador, de modo que un mes negativo deja ese descendiente en `0.0` y no resta del resto
  # (ADR 003 §4.1). La cadena se compone en `decimal` y no redondea nada por descendiente.
  definition amount_per_descendant equals
    map each months among descendant_qualifying_months to
      600.00
      * ((decimal of (Integer.min of (Integer.max of (months, 0)), 12)) / 12.0)

  # Art. 14 duodecies.2: sin bases imponibles dentro del límite no hay derecho a la deducción. Es la
  # regla base del importe y la concede la excepción positiva de abajo, sin ningún `not`
  # (AGENTS.md §1.2).
  label no_right_to_descendant_care_deduction_art_14_duodecies_2
  definition descendant_care_deduction equals $0

  # Art. 14 duodecies.1 a 14 duodecies.4: la deducción es la suma de los importes por descendiente
  # repartida por partes iguales entre los contribuyentes con derecho. La suma y el reparto se hacen en
  # `decimal` y la conversión a `money` es única (ADR 003 §3.d.1).
  label descendant_care_deduction_art_14_duodecies_1
  exception no_right_to_descendant_care_deduction_art_14_duodecies_2
  definition descendant_care_deduction
  under condition income_limit_met
  consequence equals
    $1.00 * ((Decimal.sum of amount_per_descendant) * sharing_share)
```
