> Module Aragon_depopulation_residence_deduction
> Using Fiscal_types

# W2-AR-13 — Deducción por residencia en determinados municipios (régimen especial de fiscalidad diferenciada del medio rural)

El apartado 8 del artículo 160-2 es el único beneficio del régimen especial de fiscalidad
diferenciada de Aragón que el artículo 160-1 limita a los asentamientos rurales con riesgo extremo
de despoblación —los del Rango X— y no a los tres rangos que cubre el resto del régimen. El *scope*
publica la deducción de la cuota íntegra autonómica que corresponde a este contribuyente: 600 euros
por cada contribuyente que cumpla los requisitos, con un doble límite de renta y una condición sobre
la base imponible del ahorro. La aplicación a la cuota líquida autonómica y su encaje con las demás
deducciones del régimen son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (norma
`CCAA_ARAGON` del `sources/MANIFEST.json`, commit `b1bac943f0e5c237717b8bf1bf0cedca6b958352`),
líneas 1805 a 1876.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Los requisitos de residencia son del llamador, no del cálculo.** El último párrafo del art.
   160-1.2 (asentamiento del Rango X) y el art. 160-1.3 (residencia habitual en el año del devengo y
   en los cuatro siguientes, o en cualquiera de los cónyuges en tributación conjunta) no están en
   `sources/`: los rangos dependen del sistema de asentamientos de Aragón y el índice sintético de
   desarrollo territorial es un índice publicado, de modo que el módulo recibe ya contado cuántos
   contribuyentes los cumplen (ADR 003 §4.2).
2. **El límite de renta es doble y se mide sobre las bases liquidables.** El artículo dice «la suma
   de su base liquidable general y de la base liquidable del ahorro»: 35.000 euros con declaración
   individual y 50.000 con conjunta, y en los dos casos la comparación es estricta. «Inferior a» es
   `<` (ADR 003 §1.1): 35.000,00 y 50.000,00 euros exactos quedan fuera del beneficio, y 34.999,99 y
   49.999,99 dentro.
3. **La base imponible del ahorro no se prorratea ni depende de la modalidad.** El artículo dice
   «sea cual sea la modalidad de declaración»: el mismo límite de 4.000 euros se aplica a la
   declaración individual y a la conjunta, y «no supere» es `<=` (ADR 003 §1.1), así que 4.000,00
   euros exactos siguen dando derecho y 4.000,01 lo pierden.
4. **La cuantía es por contribuyente.** «En el supuesto de tributación conjunta, la cuantía de la
   deducción será aplicable por cada uno de los contribuyentes que cumpla los requisitos
   establecidos»: el módulo multiplica los 600 euros por el número de contribuyentes que el llamador
   declara. Con declaración individual el llamador entrega 0 o 1; con conjunta, 0, 1 o 2.
5. **No hay redondeo que hacer.** La cuantía es un importe legal fijo en `money` y el único producto
   es por un entero, de modo que la cadena no tiene fracción de céntimo (ADR 003 §3.b y §3.d.1). El
   suelo en `$0` de la regla que concede la deducción es el de toda deducción en cuota del ADR 003
   §4.1: un número de contribuyentes negativo, que está fuera del dominio del contrato, no puede
   producir una deducción negativa.

```catala-metadata
declaration scope AragonDepopulationResidenceDeduction:
  # Art. 160-2.8: 600 euros por cada contribuyente que resida en un asentamiento rural con riesgo
  # extremo de despoblación (Rango X) y cumpla los requisitos del art. 160-1.2, párrafo segundo,
  # y del art. 160-1.3.
  input contributors_meeting_requirements content integer
  # Art. 160-2.8: suma de la base liquidable general y de la base liquidable del ahorro y límite
  # de la base imponible del ahorro (4.000 euros).
  input general_taxable_base content money
  input savings_taxable_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deduction_per_contributor content money
  output depopulation_residence_deduction content money
```

```catala
scope AragonDepopulationResidenceDeduction:
  # Art. 160-2.8: «si la suma de su base liquidable general y de la base liquidable del ahorro es
  # inferior a 35.000 euros en declaraciones individuales, e inferior a 50.000 euros en declaraciones
  # conjuntas, siempre que la base imponible del ahorro, sea cual sea la modalidad de declaración, no
  # supere los 4.000 euros». «Inferior a» es `<` y «no supere» es `<=` (ADR 003 §1.1). Las dos bases
  # se suman con su signo, como llegan (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): una base general
  # negativa deja la suma por debajo del umbral y el límite se cumple igual, sin recortar la base.
  definition income_limit_met equals
    (general_taxable_base + savings_taxable_base)
      < (if filing_mode = Individual then $35,000.00 else $50,000.00)
    and savings_tax_base <= $4,000.00

  # Art. 160-2.8: «podrán deducir 600 euros de la cuota íntegra autonómica del impuesto». Es la
  # cuantía legal en `money`, no un umbral de comparación (ADR 003 §3.b).
  definition deduction_per_contributor equals $600.00

  # Art. 160-2.8: con la suma de bases por encima de su umbral, o con la base imponible del ahorro
  # por encima de 4.000 euros, no se practica deducción alguna en la cuota íntegra autonómica.
  label no_right_to_depopulation_residence_deduction_art_160_2_8
  definition depopulation_residence_deduction equals $0.00

  # Art. 160-2.8: «En el supuesto de tributación conjunta, la cuantía de la deducción será aplicable
  # por cada uno de los contribuyentes que cumpla los requisitos establecidos», es decir, 600 euros
  # por cada contribuyente que el llamador ha contado con los requisitos del art. 160-1.2, párrafo
  # segundo, y del art. 160-1.3. La condición es positiva y encadena la regla de importe cero como
  # excepción suya, sin ningún `not` (`AGENTS.md` §1.2). El producto por un entero no tiene fracción
  # de céntimo y el suelo en `$0` es el de toda deducción en cuota (ADR 003 §4.1).
  label depopulation_residence_deduction_art_160_2_8
  exception no_right_to_depopulation_residence_deduction_art_160_2_8
  definition depopulation_residence_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0.00,
      (deduction_per_contributor * (decimal of contributors_meeting_requirements))
```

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

El apartado 1 no contiene ningún mandato de cálculo. Del apartado 2 solo entra aquí el párrafo segundo,
que es el que aísla el beneficio del apartado 8 del art. 160-2 en los asentamientos del Rango X; el
resto del régimen —los incrementos del 20 por 100 de los apartados 1 a 3, los 300 euros del apartado 4,
el 7,5 por 100 del apartado 5, los límites del apartado 6 y los del apartado 7 del art. 160-2— afecta a
otras deducciones, que lo reciben como el booleano `differentiated_taxation_regime`. El apartado 3 fija
el requisito de residencia y su cómputo de cinco años; el apartado 4 abre la vía del traslado de
residencia para los beneficios ligados a inmuebles. Los tres son hechos que acredita el llamador: el
índice sintético de desarrollo territorial, los rangos del sistema de asentamientos y el traslado no
están en `sources/` (ADR 003 §4.2).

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

Del artículo solo se modela el apartado 8, que es el único que el ticket encomienda: los apartados 1 a 7
modifican el importe o los límites de otras deducciones autonómicas y se aplican dentro del *scope* de
cada una de ellas. El apartado 9 sitúa la eficacia temporal en el 1 de enero de 2023, anterior al
ejercicio 2026 que fija `sources/MANIFEST.json`, así que la redacción transcrita es la vigente en el
ejercicio.
