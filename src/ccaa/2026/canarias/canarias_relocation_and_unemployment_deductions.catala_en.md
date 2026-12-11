> Module Canarias_relocation_and_unemployment_deductions
> Using Fiscal_types

# W2-CA-16 — Deducciones por traslado de residencia entre islas y por contribuyentes desempleados

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md`
(`BOC-j-2009-90008`, commit `7951aeec6dd13c96af46133e271ba20e790e01e2`, fijado en
`sources/MANIFEST.json`): Decreto-Legislativo 1/2009, de 21 de abril, por el que se aprueba el Texto
Refundido de las disposiciones legales vigentes dictadas por la Comunidad Autónoma de Canarias en
materia de tributos cedidos. Se transcriben los dos bloques que el ticket fija —el art. 8 (líneas
293 a 309 del fichero fijado) y el art. 16 bis (líneas 681 a 699)— con la redacción consolidada a
2026 y se omiten las notas `<small>` de consolidación del BOE, que no forman parte del texto
articulado y que se resumen aquí: el art. 8, con efectos de 1 de enero de 2025, a la disposición
final 11.3 de la Ley 9/2025, de 23 de diciembre, con efectos desde el 1 de enero de 2024 a la
disposición final 10.3 de la Ley 5/2024, de 26 de diciembre, y su apartado 4 al art. 45.4 de la Ley
4/2012, de 25 de junio (con efectos desde el 1 de enero de 2012, disposición final 9.2); el art. 16
bis, con efectos de 1 de enero de 2025 a la disposición final 11.14 de la Ley 9/2025, con efectos
desde el 1 de enero de 2024 a la disposición final 10.18 de la Ley 5/2024, y a la disposición final
1 de la Ley 13/2009, de 28 de diciembre (con efectos desde el 1 de enero de 2012, disposición final
9.2) y al art. 45.10 de la Ley 4/2012. La norma no tiene redacción con efectos 1 de enero de 2027 en
el cuerpo: `source_effective_date` es 2026-01-01 y la última actualización del `MANIFEST` es de
2026-08-14.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-16`; artículos: Canarias 8, Canarias 16 bis;
huella `3646fe7976d1f6afacbc1378e5387147ad69bb2fcbb41c7fff8991b43dc2cb4e`) y se reproducen aquí
completos y sin cambios:

```catala-metadata
declaration scope CanariasIslandRelocationDeduction:
  # Art. 8.1: 300 euros en el período impositivo del cambio de residencia y en el siguiente;
  # art. 8.2: en tributación conjunta se aplica «a cada uno de los contribuyentes que traslade
  # su residencia».
  input relocating_contributors_count content integer
  # Art. 8.1 y 8.2: el importe no puede exceder de «la parte autonómica de la cuota íntegra
  # procedente de rendimientos del trabajo y de actividades económicas», que en conjunta se
  # calcula de forma conjunta para todos los contribuyentes con derecho.
  input regional_gross_tax_from_employment_and_business_income content money
  # Art. 8.4: renta no superior a 46.455 euros (61.770 en conjunta) en el año del traslado.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal relocation_amount content decimal
  output island_relocation_deduction content money

declaration scope CanariasUnemployedDeduction:
  # Art. 16 bis: 120 euros para los contribuyentes que perciban prestaciones por desempleo.
  # El Manual de Renta 2025 precisa que en tributación conjunta puede aplicarla «cada uno de
  # los contribuyentes integrados en la unidad familiar que se encuentre en la indicada
  # situación de desempleo».
  input unemployed_contributors_count content integer
  # Art. 16 bis, guion primero: «Estar en situación legal de desempleo durante más de seis
  # meses del periodo impositivo».
  input legal_unemployment_months content integer
  # Art. 16 bis, guion segundo: rendimientos íntegros del trabajo «superior a 15.876 euros e
  # igual o inferior a 22.000 euros, tanto en tributación individual como en tributación
  # conjunta».
  input gross_employment_income content money
  # Art. 16 bis, guion tercero: la base imponible general y del ahorro, excluida la parte
  # correspondiente a los rendimientos del trabajo, no puede superar 1.600 euros.
  input general_tax_base content money
  input savings_tax_base content money
  input employment_income_in_tax_base content money
  internal unemployment_period_met content boolean
  internal income_conditions_met content boolean
  output unemployed_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **La «renta» del art. 8.4 es la base imponible general más la base imponible del ahorro.** Lo dice
   el art. 17 del mismo texto refundido —«las referencias contenidas a la expresión "renta" en las
   normas reguladoras de las mismas deberán entenderse hechas a la base imponible general y del
   ahorro definida en la Ley 35/2006»— y es la lectura que el módulo de las normas comunes
   (`Canarias_deduction_limits`, W2-CA-03) ya aplica a los artículos 10 y 15. Las dos bases se suman
   con su signo, sin suelo `$0`: el suelo recae sobre el importe de la deducción, no sobre la
   magnitud que mide el umbral (ADR 003 §4.1).
2. **Los dos umbrales de renta del art. 8.4 son literales y disjuntos.** «no hayan obtenido rentas …
   por importe superior a 46.455 euros» y, «en el supuesto de tributación conjunta, cuando la unidad
   familiar no haya obtenido rentas por importe superior a 61.770 euros»: el texto fija las dos cifras
   —no hay aquí un incremento que componer— y el derecho se conserva en el importe exacto, porque lo
   excluido es lo «superior a» (ADR 003 §1.1). En tributación conjunta la base comparada es la de la
   declaración conjunta, que es la que el llamador entrega (art. 2.3 del texto).
3. **La deducción del art. 8 son 300 euros por cada contribuyente que traslada su residencia.** El
   apartado 1 concede «una deducción de 300 euros» al contribuyente que traslada y el apartado 2 la
   extiende expresamente a «cada uno de los contribuyentes que traslade su residencia» en conjunta,
   de modo que el número de sujetos con derecho llega como dato del llamador
   (`relocating_contributors_count`) y el importe se compone multiplicando la cuantía legal por ese
   número. Un número fuera de dominio —negativo— no tiene encaje legal y se acota en 0 antes de
   multiplicar (ADR 003 §4.1).
4. **El límite del art. 8.1 recae sobre el importe total, también en tributación conjunta.** La parte
   autonómica de la cuota íntegra procedente de rendimientos del trabajo y de actividades económicas
   «se calcula de forma conjunta para ambos» cónyuges cuando los dos han trasladado la residencia
   (Manual de Renta 2025, «Por traslado de residencia»), y por eso el *scope* recibe una sola
   magnitud y la acota una sola vez sobre la suma de las cuantías de todos los contribuyentes con
   derecho. El tope no puede ser negativo (ADR 003 §4.1).
5. **Un solo redondeo por resultado legal.** La cuantía del art. 8 se compone en `decimal` —300,00
   euros por el número de contribuyentes— y se convierte a `money` una sola vez, en la misma
   expresión que aplica el tope (ADR 003 §3.c.1 y §3.d). Con la cuantía legal, que es un número
   entero de euros, el producto es exacto y no hay fracción de céntimo que redondear.
6. **El art. 8.3 y la permanencia en la isla de destino no se modelan.** La exigencia de permanecer
   en la isla de destino el año del traslado y los tres siguientes, y la integración de lo deducido
   con intereses de demora si se incumple, son requisitos y regularizaciones de un ejercicio
   posterior: se documentan y quedan fuera del cálculo del período, como precondiciones del llamador
   (ADR 003 §4.4). El art. 8.4 se mide solo en el año del traslado y no en el siguiente, que es lo
   que precisa el Manual de Renta 2025.
7. **La deducción del art. 16 bis son 120 euros por cada contribuyente desempleado.** El precepto
   concede «la cantidad de 120 euros» a quien percibe prestaciones por desempleo y el Manual de Renta
   2025 precisa que en tributación conjunta puede aplicarla «cada uno de los contribuyentes
   integrados en la unidad familiar que se encuentre en la indicada situación de desempleo», de modo
   que el número de sujetos con derecho llega como dato del llamador
   (`unemployed_contributors_count`). El número se acota en 0 antes de multiplicar (ADR 003 §4.1).
8. **«más de seis meses» es `legal_unemployment_months > 6`.** La magnitud es un número entero de
   meses —el texto no habla de días ni de fracciones—, de modo que el rango se cierra por los dos
   extremos con enteros y el mes sexto no alcanza el requisito (ADR 003 §1.2.4). Los meses los cuenta
   el llamador según el reglamento, y el *scope* no los reconstruye a partir de fechas.
9. **El tramo de rendimientos íntegros del trabajo del art. 16 bis es único.** «superior a 15.876
   euros e igual o inferior a 22.000 euros, tanto en tributación individual como en tributación
   conjunta»: los dos extremos se comparan en `money` (ADR 003 §3.b), el inferior es estricto y el
   superior entra en el derecho (ADR 003 §1.1), y el tramo no se dobla en conjunta porque el precepto
   dice expresamente que es el mismo.
10. **La base del guion tercero del art. 16 bis se resta en `money` y puede ser negativa.** La suma de
    la base imponible general y del ahorro, minorada en la parte que corresponde a los rendimientos
    del trabajo, se compara con 1.600 euros sin suelo `$0`: una base negativa cumple el requisito
    —«no podrá superar»— y recortarla falsearía la comparación (ADR 003 §4.1, que acota solo las
    magnitudes que la ley quiere no negativas).
11. **Suelo `$0` en las dos deducciones.** Toda deducción en cuota es una minoración y su importe
    nunca es negativo: si una entrada fuera de dominio —un número de contribuyentes negativo, una
    cuota negativa— diera un resultado negativo, la salida se acota en `$0` (ADR 003 §4.1).
12. **Los requisitos que no se cuantifican son precondiciones del llamador.** Que el contribuyente
    perciba prestaciones por desempleo y esté en situación legal de desempleo (art. 16 bis), que
    traslade su residencia habitual desde otra isla del archipiélago para realizar una actividad
    laboral por cuenta ajena o una actividad económica (art. 8.1) y que permanezca en la isla de
    destino (art. 8.3) no tienen magnitud en el texto fijado: se documentan y no se reconstruyen
    (ADR 003 §4.4).
13. **Ninguno de los dos *scope* recibe fechas ni las comprueba.** El período impositivo del ejercicio
    es el del devengo —último día del período, `|2026-12-31|` para 2026 (art. 61.3.ª LIRPF y ADR 003
    §2.4)—, pero el art. 8 se cuantifica con el número de contribuyentes que trasladan la residencia
    y el art. 16 bis con meses y con importes: la clase de entrada `boundary_dates` del ticket no
    tiene en este contrato una frontera de fechas que probar y así se registra en el cierre.

## Artículo 8. Deducción por traslado de residencia.

###### Artículo 8. Deducción por traslado de residencia.

1\. Los contribuyentes que trasladen su residencia habitual desde la isla en la que esta figurare a cualquiera de las demás islas del archipiélago para realizar una actividad laboral por cuenta ajena o una actividad económica, siempre que permanezcan en la isla de destino durante el año en el que se produzca el traslado y los tres siguientes, podrán practicar una deducción de 300 euros en la cuota íntegra autonómica en el periodo impositivo en el que se produzca el cambio de residencia y en el siguiente, con el límite de la parte autonómica de la cuota íntegra procedente de rendimientos del trabajo y de actividades económicas en cada uno de los dos ejercicios en que sea aplicable la deducción.

2\. En el supuesto de tributación conjunta, la deducción de 300 euros se aplicará, en cada uno de los dos periodos impositivos en los que sea aplicable la deducción, a cada uno de los contribuyentes que traslade su residencia en los términos previstos en el apartado anterior, con el límite de la parte autonómica de la cuota íntegra procedente de rendimientos del trabajo y de actividades económicas que corresponda a las personas contribuyentes que generen derecho a la aplicación de la deducción.

3\. El incumplimiento de las condiciones de la deducción regulada en el apartado anterior dará lugar a la integración de las cantidades deducidas en la cuota íntegra autonómica del ejercicio en el que se produce el incumplimiento, con los correspondientes intereses de demora.

4\. Solo tendrán derecho a la aplicación de esta deducción los contribuyentes que no hayan obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción por importe superior a 46.455 euros; y en el supuesto de tributación conjunta, cuando la unidad familiar no haya obtenido rentas por importe superior a 61.770 euros.

El apartado 1 fija la cuantía de 300 euros, el tope de la parte autonómica de la cuota íntegra
procedente de rendimientos del trabajo y de actividades económicas y el requisito de permanencia
(decisiones 3 a 6); el apartado 2 extiende la cuantía a cada contribuyente que traslada su
residencia en tributación conjunta (decisiones 3 y 4); el apartado 3 es la regularización de un
ejercicio posterior y no se modela (decisión 6); el apartado 4 fija los dos umbrales de renta
(decisiones 1 y 2).

```catala
scope CanariasIslandRelocationDeduction:
  # Art. 8.4, con el art. 17 del texto refundido: la «renta» es la base imponible general más la del
  # ahorro, y los dos umbrales son literales y disjuntos (46.455 euros en individual y 61.770 en
  # conjunta: el texto fija las dos cifras). Lo excluido es haber obtenido rentas «por importe
  # superior a» el umbral, de modo que el derecho se conserva en el importe exacto y el céntimo de
  # más queda fuera (ADR 003 §1.1).
  definition income_limit_met equals
    if filing_mode = Individual then
      ((general_tax_base + savings_tax_base) <= $46,455.00)
    else
      ((general_tax_base + savings_tax_base) <= $61,770.00)

  # Art. 8.1 y 8.2: «podrán practicar una deducción de 300 euros» y, en tributación conjunta, «a cada
  # uno de los contribuyentes que traslade su residencia». La cadena se arrastra en `decimal` y se
  # convierte a `money` una sola vez (ADR 003 §3.c.1 y §3.d); con la cuantía legal, que es un número
  # entero de euros, el producto es exacto. Un número de contribuyentes fuera de dominio —negativo—
  # no tiene encaje legal y se acota en 0 antes de multiplicar (ADR 003 §4.1).
  definition relocation_amount equals
    300.00 * (decimal of (Integer.max of (relocating_contributors_count, 0)))

  # Art. 8.4: sin derecho por renta no hay deducción. Es la regla general del *scope* y la excepción
  # es el supuesto que el apartado 4 declara con derecho (ADR 003 §4.3): ninguna condición niega a
  # otra.
  label no_income_right_art_8_4
  definition island_relocation_deduction equals $0.00

  # Art. 8.1 y 8.2: con derecho, la deducción es la cuantía de 300 euros por contribuyente con el
  # límite de la parte autonómica de la cuota íntegra procedente de rendimientos del trabajo y de
  # actividades económicas, que en conjunta se calcula de forma conjunta para todos los
  # contribuyentes con derecho (decisión 4). El único paso a `money` de la cuantía está aquí
  # (ADR 003 §3.d) y el mínimo se toma entre dos importes ya redondeados al céntimo; el suelo `$0`
  # cierra el extremo negativo de la deducción y del tope (ADR 003 §4.1).
  label income_right_art_8_4
  exception no_income_right_art_8_4
  definition island_relocation_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      (Money.min of ($1.00 * relocation_amount),
        (Money.max of $0, (regional_gross_tax_from_employment_and_business_income)))
```

## Artículo 16 bis. Deducción por contribuyentes desempleados.

###### Artículo 16 bis. Deducción por contribuyentes desempleados.

Los contribuyentes que perciban prestaciones por desempleo podrán deducir la cantidad de 120 euros siempre que concurran todos los siguientes requisitos:

– Estar en situación legal de desempleo durante más de seis meses del periodo impositivo.

– La suma de los rendimientos íntegros del trabajo ha de ser superior a 15.876 euros e igual o inferior a 22.000 euros, tanto en tributación individual como en tributación conjunta.

– La suma de la base imponible general y del ahorro, excluida la parte correspondiente a los rendimientos del trabajo, no podrá superar la cantidad de 1.600 euros.

El primer párrafo fija la cuantía de 120 euros por contribuyente desempleado y los tres guiones son
los tres requisitos acumulativos: el período de desempleo (decisión 8), el tramo de rendimientos
íntegros del trabajo (decisión 9) y la base restante (decisión 10). Que se perciban prestaciones por
desempleo es precondición del llamador (decisión 12).

```catala
scope CanariasUnemployedDeduction:
  # Art. 16 bis, guion primero: «Estar en situación legal de desempleo durante más de seis meses del
  # periodo impositivo». El número de meses es entero y el mes sexto no alcanza el requisito, así que
  # «más de seis meses» es `> 6` (ADR 003 §1.2.4). Los meses los cuenta el llamador (decisión 8).
  definition unemployment_period_met equals
    legal_unemployment_months > 6

  # Art. 16 bis, guiones segundo y tercero. El tramo de rendimientos íntegros del trabajo es el mismo
  # en individual y en conjunta —el precepto lo dice expresamente—, con el extremo inferior estricto
  # y el superior incluido en el derecho (ADR 003 §1.1), y se compara en `money` (ADR 003 §3.b). La
  # base del guion tercero se resta en `money` sin suelo `$0`: una base negativa cumple «no podrá
  # superar» y recortarla falsearía la comparación (ADR 003 §4.1).
  definition income_conditions_met equals
    gross_employment_income > $15,876.00
    and gross_employment_income <= $22,000.00
    and (((general_tax_base + savings_tax_base) - employment_income_in_tax_base) <= $1,600.00)

  # Art. 16 bis: mientras no concurran todos los requisitos no hay deducción. Es la regla general del
  # *scope* y la excepción es el supuesto en el que concurren (ADR 003 §4.3); ninguna condición niega
  # a otra.
  label no_requirements_met_art_16_bis
  definition unemployed_deduction equals $0.00

  # Art. 16 bis: con todos los requisitos, «podrán deducir la cantidad de 120 euros» por cada
  # contribuyente que esté en la situación de desempleo, también en tributación conjunta (Manual de
  # Renta 2025, decisión 7). La cuantía se compone en `decimal` y se convierte a `money` una sola vez
  # (ADR 003 §3.c.1 y §3.d); un número de contribuyentes fuera de dominio se acota en 0 antes de
  # multiplicar (ADR 003 §4.1).
  label requirements_met_art_16_bis
  exception no_requirements_met_art_16_bis
  definition unemployed_deduction
  under condition (unemployment_period_met and income_conditions_met)
  consequence equals
    Money.max of $0,
      ($1.00 * (120.00 * (decimal of (Integer.max of (unemployed_contributors_count, 0)))))
```
