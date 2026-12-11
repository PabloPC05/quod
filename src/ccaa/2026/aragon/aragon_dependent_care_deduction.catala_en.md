> Module Aragon_dependent_care_deduction
> Using Fiscal_types

# W2-AR-04 — Deducción por el cuidado de personas dependientes (art. 110-5) y su cuantía con el régimen de fiscalidad diferenciada (art. 160-2.4)

La deducción de la cuota íntegra autonómica aragonesa por el cuidado de personas dependientes que
convivan con el contribuyente al menos durante la mitad del período impositivo. El art. 110-5 fija
la cuantía en 150 euros, el régimen de quién es persona dependiente, dos límites —las rentas de la
propia persona dependiente y el tamaño de las bases del contribuyente— y la regla de prorrateo entre
los contribuyentes con derecho a la misma persona. El art. 160-2.4 eleva la cuantía a 300 euros
cuando resulte aplicable el régimen especial de fiscalidad diferenciada de los asentamientos rurales
con riesgo de despoblación que regula el art. 160-1.

Texto literal copiado sin modificar de `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (norma
`CCAA_ARAGON` del `sources/MANIFEST.json`, commit `b1bac943f0e5c237717b8bf1bf0cedca6b958352`): el
art. 110-5 en las líneas 238 a 257, el art. 160-1 en las líneas 1805 a 1832 y el art. 160-2 en las
líneas 1833 a 1876. Las notas de consolidación del BOE se transcriben con el texto, porque son
aparte del articulado y no modifican el derecho aplicable en 2026.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **El importe es por persona dependiente, no por declaración (ADR 006 §1).** El párrafo primero
   habla de «personas dependientes» en plural y de «una deducción de 150 euros» en singular; la
   letra d) prorratea «su importe» entre los contribuyentes con derecho a la misma persona y ordena
   la prelación por grado de parentesco, cosas que solo tienen sentido operativo persona a persona.
   Cada persona dependiente que cumple la letra a), no supera el límite de rentas de la letra b) y
   cuyo cuidado corresponde a este contribuyente aporta su propio sumando, y el total es la suma.
2. **La calificación de persona dependiente de la letra a) llega hecha por el llamador.** El
   ascendiente mayor de 75 años —edad cumplida a la fecha de devengo, ADR 002 y ADR 003 §1.3— y el
   ascendiente o descendiente con un grado de discapacidad igual o superior al 65 por 100 llegan ya
   identificados en la lista `dependents`; el contrato congelado no lleva ni fecha de nacimiento ni
   grado, y el umbral de los 75 años no se puede probar desde esta interfaz. Lo mismo ocurre con la
   prelación por grado de parentesco del párrafo segundo de la letra d): el llamador aplica la regla
   —también cuando los de grado más cercano superan los 8.000 euros de rentas— y entrega solo las
   personas cuya deducción corresponde a este contribuyente.
3. **La letra b) se compara con `<=` sobre las rentas de cada persona (ADR 003 §1.1).** «No
   procederá la deducción si la persona dependiente tiene rentas anuales, excluidas las exentas,
   superiores a 8.000 euros» solo deja fuera lo que excede esa cifra: 8.000,00 euros exactos
   conservan el derecho y 8.000,01 lo retiran. El umbral es por persona dependiente, no por el
   contribuyente.
4. **La letra c) se compara en `money`, con el límite de cada modalidad de declaración (ADR 003
   §1.1 y §3.b).** La magnitud es «la suma de la base imponible general y la base imponible del
   ahorro, menos el mínimo del contribuyente y el mínimo por descendientes», y «no puede ser
   superior a» es `<=`: 35.000,00 euros exactos en declaración conjunta y 21.000,00 en individual
   conservan la deducción, y un céntimo más la retira. Una base imponible negativa se conserva con
   su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la suma se cumple igual y no se recorta.
5. **La mitad del período se comprueba con el doble de los meses de convivencia frente a doce (ADR
   003 §2.3).** «Convivan con el contribuyente, al menos durante la mitad del periodo impositivo» se
   modela como `2 × meses >= 12`, que es la lectura exacta de «al menos la mitad» sin redondear
   fracciones de día. El llamador aporta los meses ya contados, también en el supuesto de
   fallecimiento de la persona dependiente dentro del período.
6. **El prorrateo de la letra d) es por persona y por partes iguales (ADR 003 §3.d.1 y §4.4).**
   Cada persona lleva su propio divisor `taxpayers_sharing_deduction`, que el módulo acota a 1 con
   `Integer.max` para que un dato fuera de contrato no llegue nunca al denominador; el llamador pasa
   1 cuando la deducción no se comparte.
7. **Redondeo único por persona (ADR 003 §3.c.1 y §3.c.2, `rounding_notes` del ticket).** El importe
   de cada persona dependiente —150 o 300 euros divididos entre los contribuyentes con derecho a esa
   persona— es él mismo un importe legal de la letra d), así que su cadena se compone en `decimal` y
   se convierte a `money` una sola vez (`$1.00 * (…)`), sin encadenar dos divisiones ni un producto
   sobre `money`. Los sumandos, ya en céntimos exactos, se agregan con `Money.sum`: dos personas de
   300 euros compartidas por siete contribuyentes aportan 42,86 euros cada una y suman 85,72, no los
   85,71 de redondear el agregado de una vez. Cada sumando se acota en cero con `Money.max of $0` y
   el total también, como exige el suelo de toda deducción (ADR 003 §4.1).

## Artículo 110-5. Deducción de la cuota íntegra autonómica del impuesto por el cuidado de personas dependientes.

###### Artículo 110-5. Deducción de la cuota íntegra autonómica del impuesto por el cuidado de personas dependientes.

El cuidado de personas dependientes que convivan con el contribuyente, al menos durante la mitad del periodo impositivo, otorgará el derecho a una deducción de 150 euros sobre la cuota íntegra autonómica del impuesto, conforme al siguiente régimen:

a) A los efectos de esta deducción se considerará persona dependiente al ascendiente mayor de 75 años y al ascendiente o descendiente con un grado de discapacidad igual o superior al 65 por 100, cualquiera que sea su edad.

b) No procederá la deducción si la persona dependiente tiene rentas anuales, excluidas las exentas, superiores a 8.000 euros.

c) La cantidad resultante de la suma de la base imponible general y la base imponible del ahorro, menos el mínimo del contribuyente y el mínimo por descendientes, no puede ser superior a 35.000 euros en declaración conjunta y 21.000 euros en declaración individual.

d) Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción, su importe se prorrateará por partes iguales. Cuando la deducción corresponda a contribuyentes con distinto grado de parentesco, su aplicación corresponderá a los de grado más cercano, salvo que éstos no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros, en cuyo caso corresponderá a los del siguiente grado.

- <small>Se modifica la letra c) por el art. 1.3 de la Ley 2/2014, de 23 de enero. [Ref. BOE-A-2014-1510](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-1510).</small>

- <small>Se renumera por el art. 1.3 de la Ley 12/2010, de 29 de diciembre. [Ref. BOE-A-2011-3639](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-3639).</small>

- <small>Su anterior numeración era art. 110-4.</small>

- <small>Se añade por el art. 3 de la Ley 13/2005, de 30 de diciembre. [Ref. BOA-d-2005-90009](https://www.boe.es/buscar/doc.php?id=BOA-d-2005-90009).</small>

## Artículo 160-1. Régimen especial de fiscalidad diferenciada.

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

- <small>Se modifica por la disposición final 2 de la Ley 13/2023, de 30 de marzo. [Ref. BOE-A-2023-10878#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-10878)</small>

- <small>Se añade por el art. 5 de la Ley 10/2015, de 28 de diciembre. [Ref. BOE-A-2016-822](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-822).</small>

- <small>Téngase en cuenta que esta adición tiene efectos desde el 1 de enero de 2016, según establece la disposición final 2.2 de la citada ley.</small>

## Artículo 160-2. Beneficios fiscales en el Impuesto sobre la Renta de las Personas Físicas.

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

- <small>Se modifica por la disposición final 2 de la Ley 13/2023, de 30 de marzo. [Ref. BOE-A-2023-10878#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-10878)</small>

- <small>Se añade por el art. 5 de la Ley 10/2015, de 28 de diciembre. [Ref. BOE-A-2016-822](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-822).</small>

- <small>Téngase en cuenta que esta adición tiene efectos desde el 1 de enero de 2016, según establece la disposición final 2.2 de la citada ley.</small>

## El `scope` del ticket

```catala-metadata
declaration structure AragonDependentPerson:
  # Art. 110-5.b): rentas anuales de la persona dependiente, excluidas las exentas (8.000 euros).
  data annual_income_excluding_exempt content money
  # Art. 110-5, párrafo primero: convivencia con el contribuyente al menos durante la mitad del
  # período impositivo, expresada en meses ya contados por el llamador.
  data cohabitation_months content integer
  # Art. 110-5.d): contribuyentes con derecho a la deducción por esa misma persona, que la
  # prorratean por partes iguales. Precondición: entero >= 1.
  data taxpayers_sharing_deduction content integer

declaration scope AragonDependentCareDeduction:
  # Art. 110-5: solo llegan las personas dependientes del apartado a) cuya deducción
  # corresponde a este contribuyente tras la prelación por grado de parentesco del apartado d).
  # El importe es por persona: cada una aporta 150 euros (300 con el régimen de fiscalidad
  # diferenciada del art. 160-2.4), prorrateados entre los contribuyentes con derecho a esa
  # persona, y el total es la suma de los sumandos (ADR 006 §1).
  input dependents content list of AragonDependentPerson
  # Art. 110-5.c): suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  # Arts. 57 y 58 LIRPF: mínimo del contribuyente y mínimo por descendientes (casillas [0511] y
  # [0513] del Manual).
  input taxpayer_personal_allowance content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 160-2.4: 300 euros con el régimen de fiscalidad diferenciada.
  input differentiated_taxation_regime content boolean
  internal income_limit_met content boolean
  internal deduction_per_dependent content money
  output dependent_care_deduction content money
```

## Implementación

```catala
scope AragonDependentCareDeduction:
  # Art. 110-5.c): «La cantidad resultante de la suma de la base imponible general y la base
  # imponible del ahorro, menos el mínimo del contribuyente y el mínimo por descendientes, no puede
  # ser superior a 35.000 euros en declaración conjunta y 21.000 euros en declaración individual».
  # «No puede ser superior» es `<=` (ADR 003 §1.1): el límite exacto conserva la deducción y un
  # céntimo más la retira. La comparación se hace en `money` con `money`, que es exacta (ADR 003
  # §3.b), y una base imponible negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF): la
  # suma se cumple igual y no se recorta.
  definition income_limit_met equals
    if filing_mode = Joint
    then (general_tax_base + savings_tax_base
          - taxpayer_personal_allowance - descendants_allowance) <= $35,000.00
    else (general_tax_base + savings_tax_base
          - taxpayer_personal_allowance - descendants_allowance) <= $21,000.00

  # Art. 110-5, párrafo primero, y art. 160-2.4: «una deducción de 150 euros» por cada persona
  # dependiente (ADR 006 §1), que pasa a «300 euros cuando resulte aplicable el régimen de
  # fiscalidad diferenciada». Es un importe legal, así que se arrastra en `money` y se prorratea por
  # persona con el único redondeo de su conversión a céntimos (ADR 003 §3.c.1 y §3.c.2).
  definition deduction_per_dependent equals
    if differentiated_taxation_regime then $300.00 else $150.00

  # Art. 110-5.c): fuera del límite de bases no procede la deducción. Es la regla base del importe
  # y no niega ninguna excepción: la concede la condición positiva de abajo (AGENTS.md §1.2).
  label no_income_limit_art_110_5_c
  definition dependent_care_deduction equals $0

  # Art. 110-5, párrafo primero y letras b) y d), y art. 160-2.4: la deducción es la suma de los
  # sumandos de las personas dependientes que cumplen la convivencia de al menos la mitad del
  # período —`2 × meses >= 12`, que es la lectura exacta de «al menos la mitad» sin redondear
  # fracciones de día (ADR 003 §2.3)— y no superan los 8.000 euros de rentas de la letra b), cada
  # uno dividido entre los contribuyentes con derecho a esa persona (letra d), con el divisor
  # acotado a 1 para que el cero no llegue al denominador (ADR 003 §4.4).
  #
  # El importe de cada persona dependiente es una magnitud legal propia de la letra d), así que su
  # cadena se compone en `decimal` y se convierte a `money` una sola vez (`$1.00 * …`); los sumandos
  # ya en céntimos se agregan con `Money.sum` (ADR 003 §3.c.1 y §3.c.2, `rounding_notes` del
  # ticket). Dos personas de 300 euros compartidas por siete contribuyentes aportan 42,86 euros cada
  # una —300,00 ÷ 7 = 42,857…— y suman 85,72, no los 85,71 de redondear el agregado de una vez. Cada
  # sumando se acota en cero con `Money.max of $0` y el total también (ADR 003 §4.1).
  label dependent_care_deduction_art_110_5
  exception no_income_limit_art_110_5_c
  definition dependent_care_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      (Money.sum of (map each dependent among dependents to
        if (dependent.annual_income_excluding_exempt <= $8,000.00)
           and ((dependent.cohabitation_months * 2) >= 12)
        then
          Money.max of $0,
            ($1.00 * ((decimal of deduction_per_dependent)
                      / (decimal of (Integer.max of (dependent.taxpayers_sharing_deduction, 1)))))
        else $0))
```
