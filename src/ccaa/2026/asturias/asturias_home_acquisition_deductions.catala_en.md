> Module Asturias_home_acquisition_deductions
> Using Fiscal_types

# W2-AS-06 — Deducciones por vivienda habitual con discapacidad y por vivienda habitual protegida (arts. 4 y 6)

Las dos deducciones de la cuota íntegra autonómica asturiana que recaen sobre la adquisición o la
adecuación de la vivienda habitual: la del art. 4, por las cantidades satisfechas para adquirir o
adecuar la vivienda habitual cuando el contribuyente —o un familiar conviviente— acredita un grado
de discapacidad igual o superior al 65 por ciento, y la del art. 6, por las cantidades satisfechas en
la adquisición o rehabilitación de una vivienda habitual que tenga la consideración de protegida.

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma
`CCAA_ASTURIAS` del `sources/MANIFEST.json`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`),
líneas 275 a 289 para el art. 4 y 297 a 321 para el art. 6. Las cinco notas `<small>` de consolidación
de los dos artículos se excluyen citándolas, conforme a `sources/README.md`: la del art. 4, del art.
39.1 de la Ley 4/2023, de 29 de diciembre (`BOE-A-2024-1776`), y las cuatro del art. 6, de las leyes
5/2025, 4/2023, 10/2022 y 3/2020. El cuerpo transcrito es el vigente en 2026, en el que los apartados
1 y 2 del art. 6 llevan la redacción del art. 39.1 de la Ley 5/2025, de 31 de diciembre
(`BOE-A-2026-2888`). El fichero fijado no contiene ninguna redacción con efectos 1 de enero de 2027
(`AGENTS.md` §5.10).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **Los hechos acreditados entran como booleanos (art. 4.1, 4.2 y 4.3; ADR 003 §4.2).** El grado de
   discapacidad igual o superior al 65 por ciento del contribuyente (art. 4.1) y el supuesto del art.
   4.2 —discapacidad del cónyuge, ascendientes o descendientes que convivan con el contribuyente más
   de 183 días al año y que no tengan rentas anuales, incluidas las exentas, superiores a 35.000
   euros— son las dos caras de una única entrada, `qualifying_disability_requirement_met`, porque las
   dos abren el mismo derecho y el texto no establece prelación entre ellas. La resolución o
   certificado de la consejería competente del art. 4.3 también es un hecho del llamador: el *scope*
   no lo comprueba ni lo sustituye.
2. **La base de las dos deducciones llega ya sumada (arts. 4.4 y 6.3).** «La base de la deducción la
   constituyen las cantidades satisfechas durante el ejercicio en la adquisición o rehabilitación de
   la vivienda, incluyéndose los importes destinados a la amortización de préstamos hipotecarios»: los
   dos *scope* reciben las cantidades con la amortización ya incorporada y no reconstruyen los pagos
   (ADR 003 §4.2).
3. **El art. 4.6 prorratea la base máxima y el art. 6.6 prorratea el importe máximo (nota 3 del
   backlog).** En el art. 4 el tope es una cota de la base («la base máxima de esta deducción será de
   15 000 euros», apartado 5) y el apartado 6 manda prorratear «la base máxima»: se divide el tope
   antes de aplicar el 3 por ciento, de modo que cada contribuyente acota lo que él ha satisfecho
   contra su parte de los 15.000 euros. En el art. 6 el tope es una cota de la deducción y el apartado
   6 manda prorratear «el importe máximo de la deducción»: se aplica primero el límite anual del
   apartado 1 y se divide después. Es el mismo criterio que el ADR 007 §6 fija para el art. 14.4 de
   esta comunidad —acotar primero, prorratear después cuando lo que se reparte es el importe máximo—
   y garantiza que la suma de lo deducido por todos los contribuyentes con derecho no supere nunca el
   límite legal: `n × (límite ÷ n) = límite`.
4. **El art. 6.2 se modela como `min(gasto efectivo; límite anual)` (nota 2 del backlog).** El
   apartado 2 fija el límite máximo en «la cuantía del citado gasto efectivo» cuando no supera los
   importes del apartado 1 y añade que «el importe total de esta deducción no podrá superar en ningún
   caso los importes fijados en el apartado anterior»: la deducción es el 100 por ciento del gasto
   efectivo acotado por el límite del año, sin porcentaje adicional que componer.
5. **El ejercicio del art. 6.1 lo decide el llamador.** «Hasta 5.000 euros en el ejercicio en el que
   se lleve a cabo la adquisición o rehabilitación» y «hasta 1.000 euros en los ejercicios sucesivos»
   dependen de si el período impositivo es el de la operación, y la rehabilitación puede dilatarse
   varios años: el dato entra como `first_year_of_acquisition_or_rehabilitation` (ADR 003 §4.2).
6. **Un solo redondeo por deducción (ADR 003 §3.c.1 y §3.d.1).** En el art. 4 la cadena es
   `decimal` —tope prorrateado, mínimo con las cantidades satisfechas y producto del 3 por ciento— y
   se convierte a `money` una sola vez con `$1.00 * (…)`; en el art. 6 la cadena es el gasto acotado
   por el límite anual, dividido entre los contribuyentes con derecho, con la misma conversión única.
   Las cotas se comparan en `decimal` y no en `money`, para no redondear antes de comparar (ADR 003
   §3.a y §3.b).
7. **Divisores a salvo de cero y fracciones acotadas (ADR 003 §3.e.2 y §4.4).** El número de
   contribuyentes con derecho es una precondición del llamador (entero mayor o igual que 1) que se
   blinda con `Integer.max of (…, 1)`, de modo que el valor fuera de contrato no divide por cero
   (clase `zero_divisor` del ticket) y la fracción de reparto queda en `(0, 1]`.
8. **Suelo `$0` en las dos deducciones (ADR 003 §4.1, regla de las deducciones).** Una cantidad
   satisfecha negativa es un dato fuera de dominio y ninguna deducción en cuota es negativa: la salida
   de los dos *scope* se acota en `$0`, y no se recorta el signo de ninguna base.
9. **Prohibidas las condiciones negativas (AGENTS.md §1.2).** En el art. 4 la regla general es «sin el
   grado de discapacidad acreditado no hay deducción» y el derecho entra como única `exception` de
   condición positiva; el art. 6 no tiene requisito subjetivo que modelar —la calificación de
   protegida la certifica el llamador al invocar el *scope*—, así que no hay ninguna excepción que
   encadenar ni ningún `Conflict` que silenciar.
10. **Fuera del *scope*: el arrastre y la acreditación documental.** El art. 6.5 —aplicación en los
    tres períodos impositivos siguientes del importe no deducido por insuficiencia de cuota íntegra
    autonómica— y el art. 6.4 —factura u otro medio de prueba del gasto— son del llamador, igual que
    el art. 4.3; la compensación entre ejercicios exige la cuota líquida de cada uno y no cabe en un
    *scope* de la deducción.
11. **La prelación por grado de parentesco del art. 4.6 queda en el llamador.** El segundo inciso
    («cuando los contribuyentes tengan distinto grado de parentesco … corresponderá a los de grado más
    cercano») decide quiénes son los contribuyentes con derecho: el *scope* recibe ya su número en
    `taxpayers_sharing_deduction` y no reconstruye el parentesco (ADR 003 §4.2).

## La `catala-metadata` congelada por el Planner

Es la de `docs/wave2_backlog/asturias.json`, ticket `W2-AS-06`, huella
`0c4b4dd40c6a8d698b2e8eec8cf83766f733f60caf5ca51af560b95864b5a184`, reproducida aquí completa y sin
cambios. No se modifica sin pasar por el Planner (`AGENTS.md` §5.1 y §5.8).

```catala-metadata
declaration scope AsturiasDisabledHousingDeduction:
  # Art. 4.1: 3 por ciento de las cantidades satisfechas en la adquisición o adecuación de
  # la vivienda que constituya o vaya a constituir la residencia habitual en el Principado,
  # para los contribuyentes que acrediten un grado de discapacidad igual o superior al 65
  # por ciento. Art. 4.2: también cuando la discapacidad sea del cónyuge, ascendientes o
  # descendientes que convivan más de 183 días al año y no tengan rentas anuales, incluidas
  # las exentas, superiores a 35.000 euros. Los dos hechos los acredita el llamador.
  # Art. 4.4: la base son las cantidades satisfechas durante el ejercicio, incluidas las de
  # amortización de préstamos hipotecarios. Art. 4.5: base máxima de 15.000 euros.
  # Art. 4.6: la base máxima se prorratea por partes iguales entre los contribuyentes con
  # derecho por los mismos ascendientes o descendientes.
  input qualifying_disability_requirement_met content boolean
  input amounts_paid content money
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction_base content decimal
  internal deduction_base content decimal
  internal sharing_share content decimal
  output disabled_housing_deduction content money

declaration scope AsturiasProtectedHousingDeduction:
  # Art. 6.1: hasta 5.000 euros en el ejercicio en que se lleve a cabo la adquisición o
  # rehabilitación de una vivienda habitual protegida y hasta 1.000 euros en los ejercicios
  # sucesivos, por las cantidades satisfechas en esa adquisición o rehabilitación.
  # Art. 6.2: el límite máximo es la cuantía del gasto efectivo cuando no supera esos
  # importes y el importe total de la deducción no puede superarlos en ningún caso, lo que
  # equivale al 100 por ciento del gasto acotado por el límite anual. Art. 6.3: la base son
  # las cantidades satisfechas, incluidas las de amortización de préstamos hipotecarios.
  # Art. 6.6: el importe máximo se prorratea por partes iguales entre los contribuyentes con
  # derecho por los mismos bienes.
  # Art. 6.5 (arrastre a los tres ejercicios siguientes por insuficiencia de cuota) queda
  # fuera del scope: la compensación entre ejercicios es del llamador.
  input first_year_of_acquisition_or_rehabilitation content boolean
  input eligible_expenditure content money
  input taxpayers_sharing_deduction content integer
  internal annual_cap content money
  internal sharing_share content decimal
  output protected_housing_deduction content money
```

###### Artículo 4. Deducción por adquisición o adecuación de vivienda habitual en el Principado de Asturias para contribuyentes con discapacidad.

1\. Los contribuyentes que acrediten un grado de discapacidad igual o superior al 65 por ciento, con residencia habitual en el Principado de Asturias, podrán deducir el 3 por ciento de las cantidades satisfechas durante el ejercicio en la adquisición o adecuación de aquella vivienda que constituya o vaya a constituir su residencia habitual.

2\. La presente deducción resultará igualmente aplicable cuando la discapacidad sea padecida por el cónyuge, ascendientes o descendientes que convivan con el contribuyente durante más de 183 días al año y que no tengan rentas anuales, incluidas las exentas, superiores a 35 000 euros.

3\. La adquisición de la nueva vivienda o, en su caso, las obras e instalaciones en que la adecuación consista, deberán resultar estrictamente necesarias para la accesibilidad y comunicación sensorial, de manera que faciliten el desenvolvimiento digno y adecuado de las personas con discapacidad, extremo que habrá de ser acreditado ante la administración tributaria mediante resolución o certificado expedido por la consejería competente en materia de valoración de discapacidad.

4\. La base de la deducción la constituyen las cantidades satisfechas durante el ejercicio en la adquisición o rehabilitación de la vivienda, incluyéndose los importes destinados a la amortización de préstamos hipotecarios.

5\. La base máxima de esta deducción será de 15 000 euros.

6\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos ascendientes o descendientes para un mismo período impositivo, la base máxima de la deducción se prorrateará entre ellos por partes iguales. No obstante, cuando los contribuyentes tengan distinto grado de parentesco con el ascendiente o descendiente, la aplicación de la reducción corresponderá a los de grado más cercano.

El apartado 1 fija el 3 por ciento y el grado de discapacidad del contribuyente, el apartado 2 el
mismo derecho cuando la discapacidad es de un familiar conviviente con el límite de rentas, los
apartados 4 y 5 la base y su máximo y el apartado 6 el prorrateo de ese máximo. El apartado 3 es un
hecho acreditado del llamador (nota 1).

```catala
scope AsturiasDisabledHousingDeduction:
  # Art. 4.5: «La base máxima de esta deducción será de 15 000 euros». Es una cota de la base y no
  # de la deducción, y se arrastra en `decimal` porque el art. 4.6 la divide antes de aplicar el 3
  # por ciento (nota 3 y ADR 003 §3.b y §3.c.1).
  definition maximum_deduction_base equals 15000.0

  # Art. 4.6: «la base máxima de la deducción se prorrateará entre ellos por partes iguales». El
  # número de contribuyentes con derecho es una precondición del llamador (entero >= 1) que se
  # blinda con `Integer.max of (…, 1)` para que el valor fuera de contrato no divida por cero ni la
  # fracción de reparto salga del intervalo `(0, 1]` (ADR 003 §3.e.2 y §4.4; clase `zero_divisor`
  # del ticket). La prelación por grado de parentesco del segundo inciso del apartado 6 la resuelve
  # el llamador antes de contar (nota 11).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Arts. 4.4 y 4.5: la base es lo satisfecho acotado por la base máxima prorrateada. El prorrateo
  # se aplica a la base máxima —no al resultado—, así que cada contribuyente compara lo que él ha
  # satisfecho con su parte del tope; el mínimo se hace en `decimal` para no redondear antes de
  # comparar (ADR 003 §3.a y §3.c.1, nota 3).
  definition deduction_base equals
    Decimal.min of ((decimal of amounts_paid), (maximum_deduction_base * sharing_share))

  # Art. 4.1: «podrán deducir el 3 por ciento de las cantidades satisfechas durante el ejercicio». El
  # porcentaje se compone en `decimal` —`3%` es la fracción 0,03— y el único paso a `money` es el de
  # la salida (ADR 003 §3.c.1 y §3.d.1). El coeficiente no se declara aparte porque la
  # `catala-metadata` congelada cierra la lista de variables del `scope`.

  # Arts. 4.1, 4.2 y 4.3: sin el grado de discapacidad acreditado —del contribuyente o del familiar
  # conviviente en el supuesto del apartado 2— no hay deducción. Es la regla general del `scope` y
  # el derecho entra como única `exception` de condición positiva, sin ninguna condición negativa
  # (AGENTS.md §1.2 y nota 9).
  label no_right_to_disabled_housing_deduction_art_4
  definition disabled_housing_deduction equals $0

  # Arts. 4.1, 4.4, 4.5 y 4.6: el 3 por ciento de la base, que nunca es negativa porque la
  # deducción en cuota es una minoración (ADR 003 §4.1 y nota 8).
  label disabled_housing_deduction_art_4
  exception no_right_to_disabled_housing_deduction_art_4
  definition disabled_housing_deduction
  under condition qualifying_disability_requirement_met
  consequence equals
    Money.max of $0, ($1.00 * (3% * deduction_base))
```

###### Artículo 6. Deducción por inversión en vivienda habitual que tenga la consideración de protegida.

1\. Los contribuyentes que adquieran o rehabiliten una vivienda habitual que tenga la consideración de protegida, conforme a la normativa estatal o autonómica en la materia, tendrán derecho a aplicar la siguiente deducción por las cantidades satisfechas durante el ejercicio en la adquisición o rehabilitación de aquella:

Hasta 5.000 euros en el ejercicio en el que se lleve a cabo la adquisición o rehabilitación.

Hasta 1.000 euros en los ejercicios sucesivos.

2\. En el supuesto de que el gasto que origine el derecho a la deducción no resulte superior a los importes establecidos en el apartado anterior, el límite máximo de la deducción se fijará en la cuantía del citado gasto efectivo. El importe total de esta deducción no podrá superar en ningún caso los importes fijados en el apartado anterior.

3\. La base de la deducción la constituyen las cantidades satisfechas durante el ejercicio en la adquisición o rehabilitación de la vivienda, incluyéndose los importes destinados a la amortización de préstamos hipotecarios.

4\. En su caso, la acreditación documental de los gastos que generen derecho a deducción deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

5\. En el supuesto en que el contribuyente carezca de cuota íntegra autonómica suficiente para aplicarse el total de la deducción en el período impositivo en que se lleve a cabo el gasto, el importe no deducido podrá aplicarse en los tres períodos impositivos siguientes hasta agotar, en su caso, el importe total de la deducción respetando lo previsto en el apartado 2. La aplicación de las cantidades pendientes de ejercicios previos se llevará a cabo después de aplicar las deducciones del ejercicio a las que el contribuyente tenga derecho.

6\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos bienes para un mismo período impositivo, el importe máximo de la deducción se prorrateará entre ellos por partes iguales, aplicándose el beneficio fiscal únicamente en la declaración de aquéllos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

El apartado 1 fija los dos límites anuales —5.000 euros en el ejercicio de la operación y 1.000 en
los sucesivos—; el apartado 2 los convierte en el límite máximo de la deducción, que es el gasto
efectivo cuando no los supera y nunca más que ellos; el apartado 3 define la base; el apartado 6
prorratea el importe máximo entre los contribuyentes con derecho por los mismos bienes. Los apartados
4 y 5 son del llamador (nota 10).

```catala
scope AsturiasProtectedHousingDeduction:
  # Art. 6.1: «Hasta 5.000 euros en el ejercicio en el que se lleve a cabo la adquisición o
  # rehabilitación» y «Hasta 1.000 euros en los ejercicios sucesivos». El ejercicio lo decide el
  # llamador, también en la rehabilitación que se dilata varios años (nota 5).
  definition annual_cap equals
    if first_year_of_acquisition_or_rehabilitation then $5,000.00 else $1,000.00

  # Art. 6.6: «el importe máximo de la deducción se prorrateará entre ellos por partes iguales». El
  # número de contribuyentes con derecho es una precondición (entero >= 1) que se blinda con
  # `Integer.max of (…, 1)` contra el divisor cero (ADR 003 §3.e.2 y §4.4; clase `zero_divisor`).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Arts. 6.1, 6.2, 6.3 y 6.6: la deducción es el gasto efectivo acotado por el límite anual del
  # apartado 1 —«el límite máximo de la deducción se fijará en la cuantía del citado gasto efectivo»
  # y «en ningún caso» más que esos importes— y después repartido por partes iguales entre los
  # contribuyentes con derecho, porque lo que el apartado 6 prorratea es el importe máximo de la
  # deducción y no el gasto (notas 3 y 4; ADR 007 §6). La cadena se arrastra en `decimal` y el único
  # paso a `money` es el de la salida (ADR 003 §3.c.1 y §3.d.1); una deducción en cuota nunca es
  # negativa (ADR 003 §4.1).
  definition protected_housing_deduction equals
    Money.max of $0,
      ($1.00 * ((decimal of (Money.min of eligible_expenditure, annual_cap)) * sharing_share))
```
