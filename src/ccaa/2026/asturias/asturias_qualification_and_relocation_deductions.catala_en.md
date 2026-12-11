> Module Asturias_qualification_and_relocation_deductions
> Using Fiscal_types

# W2-AS-13 — Gastos de formación de trabajos cualificados y traslado del domicilio fiscal por motivos laborales (arts. 14 septies y 14 octies)

El módulo modela el par de deducciones que la ley declara incompatible entre sí. El art. 14 septies
deduce **el importe** de los gastos de formación satisfechos por quien desarrolla trabajos
especialmente cualificados, con el límite máximo de 2.000 euros. El art. 14 octies deduce el 15 por
ciento de los gastos que genera el traslado del domicilio fiscal al Principado por motivos laborales,
con el límite de 1.000 euros, que pasa a 2.000 cuando el trabajo es de los definidos en el art. 14
septies.3. Ninguna de las dos tiene límite de base imponible (`docs/wave2_backlog/asturias.json`).

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma
`CCAA_ASTURIAS` del `sources/MANIFEST.json`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`,
SHA-256 `7caf36926a2d1d13cb06ac72640a33dfc854814d48353e7c7771113c9daff1fe`, líneas 561 a 613 para el
art. 14 septies y 615 a 647 para el art. 14 octies). Las notas de consolidación de los dos artículos se
transcriben como citas. El texto fijado es el vigente en el ejercicio 2026 y no trae redacción con
efectos 1 de enero de 2027 (AGENTS.md §5.10).

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **El art. 14 septies deduce el 100 por cien de los gastos, no un porcentaje.** El apartado 1 concede
   «una deducción por el importe de los gastos de formación satisfechos, con el límite máximo de 2.000
   euros», y el Manual práctico de Renta 2025, «Por gastos de formación en que hayan incurrido los
   contribuyentes que desarrollen trabajos especialmente cualificados…», confirma el 100 por cien con
   límite de 2.000 euros. La salida es por tanto `min(gastos; 2.000)`, sin producto ni cadena en
   `decimal`: los dos operandos son ya `money` y el céntimo del resultado no depende de ningún redondeo
   (ADR 003 §3.b).
2. **El art. 14 octies es un solo tope, el que corresponde a este contribuyente.** El Manual precisa que
   en tributación conjunta «el límite de la deducción será respectivamente de 1.000 o 2.000 euros por
   cada contribuyente que tengan derecho a su aplicación», así que el `scope` no prorratea: recibe los
   gastos del contribuyente y devuelve su propio tope, que la regla fija en el interno `annual_cap`
   (art. 14 octies.1, párrafo segundo).
3. **Redondeo único (AGENTS.md §5.4 y ADR 003 §3.d.1).** El 15 por ciento se aplica en `decimal` sobre
   los gastos, el tope se compara en esa misma cadena y la conversión a `money` es única, con
   `$1.00 * (…)`. Con 6.666,60 euros de gastos el 15 por ciento son 999,99 y con 6.666,70 son 1.000,005,
   que el tope devuelve a 1.000,00: acotar en `money` después de convertir cada paso redondearía dos
   veces sobre la misma magnitud.
4. **La deducción nunca es negativa (ADR 003 §4.1).** Una cantidad de gastos negativa entregada por el
   llamador no puede producir una deducción negativa: el importe se acota en `$0` con
   `Money.max of $0, (…)` **después** del tope, que es el último paso de la cadena.
5. **Los requisitos y los plazos son hechos acreditados del llamador (ADR 003 §4.2 y §4.4).** Las letras
   a) a c) del art. 14 septies.1 —tres años desde el fin de la formación académica, residencia habitual
   en el Principado mantenida tres años y contrato de trabajo o alta en el régimen especial—, la
   consideración de trabajo especialmente cualificado del apartado 3 —Grupo de Cotización 1 y las
   actividades enumeradas, con el informe favorable del 4.º para el «software» avanzado— y la regla del
   apartado 2 —una sola vez, en el período de incorporación al mercado laboral— viajan en
   `training_requirements_met`. Las letras a) a d) del art. 14 octies.1 y los plazos del apartado 2 —el
   período del traslado y los tres ejercicios posteriores, con la precisión del Manual de que en los
   posteriores «se exige que continúen desarrollándose trabajos especialmente cualificados»— viajan en
   `relocation_period_applies`. El módulo recibe los dos hechos como booleanos y no reconstruye ninguna
   fecha ni ningún porcentaje de participación.
6. **Qué gastos se generan como consecuencia del traslado lo decide el art. 14 octies.3 y los agrega el
   llamador.** Las tres letras —viaje y mudanza, escolarización en el Principado de los descendientes y
   adquisición o arrendamiento de la vivienda habitual con los servicios y suministros vinculados— no se
   modelan por separado: `relocation_expenses` llega como una sola cantidad ya compuesta por quien
   llama, que es el único que puede comprobar a qué concepto responde cada factura.
7. **La incompatibilidad de los arts. 14 septies.4 y 14 octies.5 no se resuelve aquí y no se silencia
   (AGENTS.md §1.2 y ADR 004 §2).** El texto declara la incompatibilidad sin ordenar cuál de las dos
   deducciones se pierde, y el contrato congelado no recibe ninguna señal de la otra: los dos `scope`
   calculan su importe con hechos independientes y es el llamador —el cierre
   `Asturias_tax_liability`— quien entrega `$0` en la que no aplique, por contribuyente y no por
   declaración, que es lo que el backlog publica en `incompatibilities` con `chooser: contribuyente`. Ni
   una condición negativa artificial ni un `Conflict` inventado.
8. **El derecho es una sola regla con su excepción positiva (AGENTS.md §1.2).** En cada `scope` la regla
   general es `$0` y el derecho al importe entra como `exception` de condición positiva, declarada bajo
   su `label`: el texto no ordena las letras de los requisitos, de modo que se exigen todas a la vez y
   ninguna condición negativa desactiva la otra.
9. **Ninguno de los dos artículos prorratea la deducción entre declarantes.** El art. 14 octies no tiene
   apartado de reparto y el art. 14 septies tampoco: el tope es del contribuyente que soporta el gasto,
   como precisa el Manual para la conjunta. La aplicación a la cuota líquida autonómica, la suma con las
   demás deducciones y su límite son del ticket de cierre `W2-AS-20` (`Asturias_tax_liability`).

## Los `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/asturias.json`, huella
`cac4c6df18742139a4095daaec1f8209975db0a841e9d17953b08745de8d5bed`). No se modifica sin pasar por el
Planner.

```catala-metadata
declaration scope AsturiasTrainingExpensesDeduction:
  # Art. 14 septies.1: el importe de los gastos de formación satisfechos para el desarrollo
  # de trabajos especialmente cualificados relacionados con actividades de investigación y
  # desarrollo, científicas o de carácter técnico, con el límite máximo de 2.000 euros, con
  # los requisitos de las letras a) a c), que el llamador acredita en
  # `training_requirements_met`: no más de tres años desde el fin de la formación académica,
  # residencia habitual en el Principado mantenida tres años y contrato de trabajo o alta en
  # el régimen especial. Art. 14 septies.2: la deducción se aplica una sola vez, en el
  # período de incorporación al mercado laboral. Art. 14 septies.4: incompatible con la
  # deducción del art. 14 octies.
  input qualifying_training_expenses content money
  input training_requirements_met content boolean
  output training_expenses_deduction content money

declaration scope AsturiasRelocationDeduction:
  # Art. 14 octies.1: el 15 por ciento de los gastos que se generen como consecuencia del
  # traslado del domicilio fiscal al Principado por motivos laborales, con el límite de
  # 1.000 euros, que pasa a 2.000 cuando el contribuyente desarrolla trabajos especialmente
  # cualificados de los definidos en el art. 14 septies.3. El Manual práctico de Renta 2025
  # precisa que en tributación conjunta el límite es por cada contribuyente con derecho a
  # su aplicación, y no por declaración. Art. 14 octies.2: la deducción se aplica en el
  # período del traslado y en los tres ejercicios posteriores. Art. 14 octies.5: es
  # incompatible con la del art. 14 septies para los trabajadores que desarrollen trabajos
  # especialmente cualificados, incompatibilidad que el Manual determina por contribuyente y
  # no por declaración.
  input relocation_expenses content money
  input relocation_period_applies content boolean
  input highly_qualified_work content boolean
  internal annual_cap content money
  output relocation_deduction content money
```

## Artículo 14 septies. Deducción por gastos de formación en que hayan incurrido los contribuyentes que desarrollen trabajos especialmente cualificados, relacionados directa y principalmente con actividades de investigación y desarrollo, científicas o de carácter técnico.

1\. Los contribuyentes que hayan incurrido en gastos de formación para el desarrollo de trabajos especialmente cualificados, relacionados directa y principalmente con actividades de investigación y desarrollo, científicas o de carácter técnico, podrán practicar en la cuota íntegra autonómica una deducción por el importe de los gastos de formación satisfechos, con el límite máximo de 2.000 euros, siempre que se cumplan las siguientes condiciones:

a) Que no hayan transcurrido más de tres años desde que el contribuyente finalizase su formación académica.

b) Que el contribuyente tenga su residencia habitual en el Principado de Asturias y la misma se mantenga durante al menos tres años.

c) Que, si la actividad se desarrolla por cuenta ajena, exista un contrato de trabajo. Si la actividad se desarrolla por cuenta propia, el contribuyente deberá figurar de alta en el régimen especial de la Seguridad Social o en la mutualidad de previsión social correspondiente.

2\. Esta deducción se aplicará una sola vez, por todos los gastos en que hayan incurrido los contribuyentes durante la formación, en el período impositivo en el que se produzca la incorporación al mercado laboral, entendiendo por tal, para el supuesto de inicio de actividades por cuenta ajena, la fecha de firma del contrato de trabajo y, para el inicio de actividades por cuenta propia, la fecha del alta en el régimen especial de la Seguridad Social o en la mutualidad de previsión social correspondiente. En este último supuesto, la situación de alta habrá de mantenerse durante un período mínimo de un año, salvo fallecimiento dentro de dicho período.

3\. A los efectos de la presente deducción, tendrán la consideración de trabajos especialmente cualificados aquellos realizados por personas trabajadoras con una categoría profesional comprendida en el Grupo de Cotización 1 del Régimen General de la Seguridad Social, conforme a lo dispuesto por la normativa vigente al efecto, relacionados, directa y principalmente, con las siguientes actividades:

a) Actividades de investigación y desarrollo, comprendiendo:

1.º La “investigación básica” o la indagación original y planificada que persiga descubrir nuevos conocimientos y una superior comprensión en el ámbito científico o tecnológico, desvinculada de fines comerciales o industriales.

2.º La “investigación aplicada” o la indagación original y planificada que persiga la obtención de nuevos conocimientos con el propósito de que los mismos puedan ser utilizados en el desarrollo de nuevos productos, procesos o servicios, o en la mejora significativa de los ya existentes.

3.º El “desarrollo experimental” o la materialización de los resultados de la investigación aplicada en un plan, esquema o diseño de nuevos productos, procesos o servicios, o su mejora significativa, así como la creación de prototipos no comercializables y los proyectos de demostración inicial o proyectos piloto, siempre que los mismos no puedan convertirse o utilizarse para aplicaciones industriales o para su explotación comercial.

4.º La concepción de “software” avanzado, entendiendo como tal el que suponga la implementación de soluciones innovadoras. No se incluyen a estos efectos las actividades habituales o rutinarias relacionadas con el “software”. En cualquier caso, este supuesto deberá contar con informe favorable por parte de los órganos de la Administración del Principado de Asturias con competencias en este ámbito.

b) Actividades científicas y de carácter técnico, comprendiendo:

1.º La “innovación tecnológica” entendida como aquella actividad cuyo resultado sea un avance tecnológico en la obtención de nuevos productos o procesos de producción o mejoras sustanciales de los ya existentes. Se considerarán nuevos aquellos productos o procesos cuyas características o aplicaciones, desde el punto de vista tecnológico, difieran sustancialmente de las existentes con anterioridad. Esta actividad incluirá la materialización de los nuevos productos o procesos en un plan, esquema o diseño, así como la elaboración de estudios de viabilidad y la creación de prototipos y los proyectos de demostración inicial o proyectos piloto, incluso los que puedan convertirse o utilizarse para aplicaciones industriales o para su explotación comercial. También se incluyen las actividades de diagnóstico tecnológico tendentes a la identificación, la definición y la orientación de soluciones tecnológicas avanzadas.

2.º Las actividades relacionadas con proyectos dentro del ámbito del desarrollo sostenible y de la protección y mejora medioambiental que tengan como objeto:

La minimización, reutilización y valoración de residuos.

La movilidad y el transporte sostenible.

La regeneración medioambiental de espacios naturales consecuencia de la ejecución de medidas compensatorias o de otro tipo de actuaciones voluntarias.

La minimización del consumo de agua y su depuración.

El empleo de energías renovables y eficiencia energética.

3.º Las actividades que se presten para entidades que se consideren “empresas innovadoras” por cumplir los requisitos establecidos en la normativa comunitaria.

4.º Las actividades que se presten a entidades que cumplan con la finalidad de promoción empresarial y reforzamiento de la actividad productiva. Se entenderá que cumplen dicha finalidad las empresas que implementen proyectos empresariales relevantes que supongan el desarrollo de nuevas actividades, productos o mercados, la ampliación o consolidación de otros existentes o la creación de empleos estables. A estos efectos, la entidad para la que preste servicios la persona trabajadora deberá justificar el cumplimiento de la finalidad de promoción empresarial y reforzamiento de la actividad productiva resultante de su actividad.

5.º Las actividades que se presten para entidades que se encuentren en la etapa inicial de desarrollo de un nuevo proyecto empresarial o en su fase de desarrollo, siempre que se trate de microempresas y pequeñas y medianas empresas con alto potencial de crecimiento.

4\. La presente deducción será incompatible con la prevista en el artículo 14 octies del presente texto refundido.

- <small>Se añade el apartado 4 por el art. 38.14 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

- <small>Se modifican el título y los apartados 1 y 2 por el art. 39.2 de la Ley 6/2021, de 30 de diciembre. [Ref. BOE-A-2022-863](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-863)</small>

- <small>Se añade por el art. 39.6 de la Ley 3/2020, de 30 de diciembre. [Ref. BOE-A-2021-905](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-905)</small>

## Artículo 14 octies. Deducción para contribuyentes que trasladen su domicilio fiscal al Principado de Asturias por motivos laborales.

1\. Los contribuyentes que trasladen su domicilio fiscal al Principado de Asturias por motivos laborales, podrán practicar en la cuota íntegra autonómica una deducción del 15 por ciento de los gastos que se generen como consecuencia del citado traslado, con el límite de 1000 euros, siempre que se cumplan las siguientes condiciones:

a) Que el contribuyente no haya tenido su residencia habitual en el Principado de Asturias durante los cuatro años anteriores a la fecha del traslado por motivos laborales.

b) Que el contribuyente fije su residencia habitual en el Principado de Asturias y la misma se mantenga durante al menos tres años adicionales al del propio traslado.

c) Que, en el supuesto de trabajos por cuenta ajena, exista un contrato de trabajo.

d) Que, en el supuesto de trabajos por cuenta propia, el contribuyente se encuentre en situación de alta en el régimen especial de la Seguridad Social o en la mutualidad de previsión social correspondiente.

En el supuesto en que el contribuyente desarrolle trabajos especialmente cualificados, relacionados directa y principalmente con actividades de investigación y desarrollo, científicas o de carácter técnico, el límite de la deducción será de 2000 euros.

2\. Esta deducción se aplicará en el período impositivo en el que se produzca el traslado de domicilio por motivos laborales y durante los tres ejercicios posteriores.

3\. A los efectos de la presente deducción, se considerarán gastos generados como consecuencia del traslado de domicilio los siguientes:

a) Gastos de viaje y mudanza necesarios para el establecimiento del contribuyente y los miembros de su unidad familiar en el Principado de Asturias.

b) Gastos derivados de la escolarización en el Principado de Asturias de los descendientes del contribuyente.

c) Gastos por adquisición o arrendamiento de vivienda habitual del contribuyente en el Principado de Asturias, incluyéndose a estos efectos los gastos originados por la contratación de servicios o suministros vinculados a la misma.

4\. A los efectos de la presente deducción, tendrán la consideración de trabajos especialmente cualificados los definidos en el apartado 3 del artículo 14 septies.

5\. Para los trabajadores que desarrollen trabajos especialmente cualificados, relacionados directa y principalmente con actividades de investigación y desarrollo, científicas o de carácter técnico, la presente deducción será incompatible con la prevista en el artículo 14 septies del presente texto refundido.

- <small>Se modifica por el art. 39.8 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

- <small>Se añade el apartado 5 por el art. 38.15 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

- <small>Se añade por el art. 39.7 de la Ley 3/2020, de 30 de diciembre. [Ref. BOE-A-2021-905](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-905)</small>

## El cálculo

El art. 14 septies no tiene cadena que redondear: el tope de 2.000 euros se aplica sobre el importe de
los gastos con `Money.min` y el suelo en `$0` cierra el resultado (notas 1 y 4). El art. 14 octies
arrastra el 15 por ciento en `decimal`, compara el tope del interno `annual_cap` en esa misma cadena y
convierte a `money` una sola vez (nota 3).

```catala
scope AsturiasTrainingExpensesDeduction:
  # Art. 14 septies.1: «podrán practicar en la cuota íntegra autonómica una deducción por el importe
  # de los gastos de formación satisfechos, con el límite máximo de 2.000 euros». La deducción es el
  # 100 por cien del importe satisfecho (nota 1): sin producto, el tope entra con `Money.min` sobre
  # `money` y los dos operandos son importes legales exactos (ADR 003 §3.b).
  # Art. 14 septies.1, letras a) a c), el apartado 2 y el apartado 3: los requisitos, la aplicación
  # única en el período de incorporación al mercado laboral y la consideración de trabajo
  # especialmente cualificado son hechos acreditados del llamador (nota 5) y el texto no establece
  # prelación entre ellos: sin el hecho no hay deducción, y esa es la regla general del `scope`, con el
  # derecho como única `exception` de condición positiva (nota 8 y AGENTS.md §1.2).
  label training_requirements_of_article_14_septies_not_met
  definition training_expenses_deduction equals $0

  # Art. 14 septies.1: «el importe de los gastos de formación satisfechos, con el límite máximo de
  # 2.000 euros». El tope se aplica sobre el importe de los gastos y el suelo en `$0` se aplica
  # después: una deducción en cuota es una minoración y su importe nunca es negativo (nota 4 y
  # ADR 003 §4.1).
  label training_expenses_deduction_rule_art_14_septies
  exception training_requirements_of_article_14_septies_not_met
  definition training_expenses_deduction
  under condition training_requirements_met
  consequence equals
    Money.max of $0, (Money.min of qualifying_training_expenses, $2,000.00)

scope AsturiasRelocationDeduction:
  # Art. 14 octies.1: «con el límite de 1000 euros» y, «en el supuesto en que el contribuyente
  # desarrolle trabajos especialmente cualificados, […] el límite de la deducción será de 2000 euros».
  # El tope es el de este contribuyente y no se prorratea (nota 2): el interno decide entre los dos
  # importes legales del apartado 1.
  definition annual_cap equals
    if highly_qualified_work then $2,000.00 else $1,000.00

  # Art. 14 octies.2: «Esta deducción se aplicará en el período impositivo en el que se produzca el
  # traslado de domicilio por motivos laborales y durante los tres ejercicios posteriores»; las letras
  # a) a d) del apartado 1 y el mantenimiento de los trabajos especialmente cualificados son hechos
  # acreditados del llamador (nota 5). Fuera de ese período no hay deducción.
  label relocation_period_of_article_14_octies_2_not_applicable
  definition relocation_deduction equals $0

  # Art. 14 octies.1: «una deducción del 15 por ciento de los gastos que se generen como consecuencia
  # del citado traslado». El porcentaje se aplica en `decimal` sobre la cantidad que el llamador
  # compone con las tres letras del apartado 3 (nota 6), el tope del apartado 1 se compara en esa misma
  # cadena y la conversión a `money` es única (nota 3 y ADR 003 §3.d.1). El suelo en `$0` cierra el
  # resultado (nota 4 y ADR 003 §4.1).
  label relocation_deduction_rule_art_14_octies
  exception relocation_period_of_article_14_octies_2_not_applicable
  definition relocation_deduction
  under condition relocation_period_applies
  consequence equals
    Money.max of $0,
      ($1.00 * (Decimal.min of ((decimal of relocation_expenses) * 15%, decimal of annual_cap)))
```
