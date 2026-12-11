> Module Madrid_mortgage_interest_deductions

# W2-M-12 — Deducción por el incremento de los costes de la financiación ajena de la vivienda habitual y por intereses de préstamos de jóvenes menores de 30 años (arts. 10 y 12)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado;
entre ellas la del art. 12 que deroga la redacción anterior del precepto (Ley 8/2012, de 28 de
diciembre), porque la vigente es la que añade la Ley 13/2023, de 15 de diciembre, con efectos para
los períodos impositivos que se inicien a partir del 1 de enero de 2023. El art. 10 se debe a la
redacción del art. único.5 de la Ley 5/2024, de 20 de noviembre, aplicable a los períodos
impositivos que se inicien a partir del 1 de enero de 2024, y el fichero fijado no contiene
redacción posterior de ninguno de los dos en el cuerpo (`sources/README.md`).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-12`, huella
`db63784b286be9dce5235afc9fb82beeddd14575e5e79a20a6f07c4b129e27cc`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope MadridMortgageCostIncreaseDeduction:
  # Art. 10: 25 % del exceso de intereses sobre los que resultarían del euríbor
  # de diciembre de 2022, con el límite de 300 euros anuales y precio de
  # adquisición igual o inferior a 390.000,00 euros. El art. 10.4 la declara
  # incompatible con la deducción del art. 12.
  input interest_paid content money
  input interest_at_december_2022_euribor content money
  input acquisition_price content money
  input articles_10_to_13_bis_income_limit_met content boolean
  input article_12_deduction_applied content boolean
  internal excess_interest content decimal
  internal deduction_amount content decimal
  output mortgage_cost_increase_deduction content money

declaration scope MadridYoungMortgageInterestDeduction:
  # Art. 12: 25 % de los intereses satisfechos, con el límite de 1.031 euros
  # anuales, por los intereses devengados hasta el mes anterior a aquel en que
  # el contribuyente cumpla los treinta años.
  input taxpayer_age content integer
  input interest_paid content money
  internal deduction_amount content decimal
  output young_mortgage_interest_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El exceso del art. 10.2 es la diferencia entre los intereses satisfechos y los que resultarían
   del euríbor de diciembre de 2022, y se arrastra en `decimal`.** El precepto describe una sola
   magnitud —«el exceso correspondiente a los intereses satisfechos en el período impositivo …
   sobre los intereses que se hubieran satisfecho … si se hubiera aplicado … el euríbor
   correspondiente al mes de diciembre de 2022»— y la `catala-metadata` congelada le da el interno
   `excess_interest content decimal`. La resta de los dos importes es exacta al céntimo (los dos son
   `money` de dos decimales) y la conversión a `decimal` no redondea, así que la cadena no pierde
   precisión antes de aplicar el porcentaje.
2. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** El 25 por ciento se aplica sobre el exceso en
   `decimal` y la conversión a `money` se hace una sola vez, con `$1.00 * deduction_amount`; nunca
   se encadenan dos productos sobre `money`. Con un exceso de 1.000,03 euros la deducción es
   250,01 euros (250,0075 arrastrados) y no el céntimo que daría redondear dos veces. El límite de
   300 euros se aplica después, sobre el importe ya convertido, porque es un importe legal.
3. **El límite de 300 euros anuales del art. 10.2 recae sobre la deducción, no sobre el exceso.**
   El apartado 2 admite dos lecturas y se aplica la primera: «La deducción a practicar será el
   resultado de aplicar el porcentaje de deducción del 25 por ciento sobre el exceso …, con el
   límite de 300 euros anuales»; el límite acompaña a la deducción a practicar, que es el sujeto
   gramatical de la frase. El Manual práctico de Renta 2025 de la AEAT, epígrafe 10.12.19 («Por el
   incremento de los costes de la financiación ajena para la inversión en vivienda habitual
   derivado del alza de los tipos de interés»), lo confirma en los mismos términos: «El límite
   máximo de la deducción es de 300 euros anuales, tanto en tributación individual como en
   conjunta», y la Dirección General de Tributos de la Comunidad de Madrid lo repite en la
   contestación CTE 26-25/R («el máximo de la deducción es de 300 euros anuales, tanto en
   declaración individual como en conjunta»). La otra lectura —topar el exceso a 300 euros—
   convertiría el tope legal en una deducción máxima de 75 euros y deja el precepto sin sentido.
4. **El límite de 1.031 euros anuales del art. 12.1 recae sobre la deducción, no sobre los
   intereses.** El precepto no admite duda literal —«con el límite máximo de deducción de 1.031
   euros anuales»— y el Manual de Renta 2025, epígrafe 10.12.15 («Por el pago de intereses de
   préstamos para adquisición de vivienda por jóvenes menores de 30 años»), lo escribe igual: «El
   límite máximo de deducción es de 1.031 euros anuales tanto en tributación individual como en
   conjunta». La Dirección General de Tributos de la Comunidad de Madrid registró esa misma
   pregunta en la contestación CTE 25-24/R («si la limitación de 1.031 euros anuales corresponde al
   importe de los intereses satisfechos o al importe de la deducción»). Los dos topes —300 y
   1.031 euros— son anuales y por declaración, igual en tributación individual que en conjunta,
   porque así lo dicen las dos fuentes.
5. **El porcentaje de los dos *scope* es `25%`, una fracción de la unidad (`0.25`), y se aplica en
   `decimal`** (ADR 003 §3.a y `docs/CATALA_1X_SPEC.md` §2). Multiplicar `money` por `decimal`
   redondearía a céntimos antes de comparar y desplazaría el tope hasta un céntimo, que es lo que
   el ADR prohíbe.
6. **«Precio de adquisición … sea igual o inferior a 390.000,00 euros» es
   `acquisition_price <= $390,000.00`** (art. 10.3; ADR 003 §1.1: «igual o inferior» incluye el
   valor exacto). Los 390.000,00 euros exactos dan derecho y los 390.000,01 no. El precio entra
   «sin considerar los gastos y tributos inherentes a la adquisición», de modo que el dato ya
   formado lo aporta el llamador: el *scope* no recompone la base ni separa conceptos que el texto
   no cuantifica (ADR 003 §4.2).
7. **El exceso negativo se acota en `$0` y es la clase de entrada `negative_money` del ticket.**
   Si el euríbor de diciembre de 2022 aplicado a las condiciones del préstamo supera el tipo
   realmente satisfecho, el exceso del art. 10.2 es negativo; una deducción en cuota es una
   minoración y su importe nunca es negativo (ADR 003 §4.1), así que la salida lleva
   `Money.max of $0, (…)`. El acotado solo actúa sobre un dato fuera de dominio del llamador —un
   importe negativo de intereses— y no lo convierte en una minoración (ADR 003 §4.4).
8. **La comparación mes a mes del art. 10.2 es contrato del llamador.** El Manual de Renta 2025,
   epígrafe 10.12.19, precisa que el exceso «debe calcularse comparando mes a mes los intereses
   realmente satisfechos con los que se habrían pagado aplicando a las condiciones del préstamo el
   euríbor correspondiente al mes de diciembre de 2022» y que «si … existen meses del período
   impositivo en los que no se produce el exceso … no procederá practicar la deducción respecto a
   dichos meses». La `catala-metadata` congelada recibe dos importes agregados y no el detalle
   mensual, así que los dos se tienen que referir al mismo conjunto de meses —los que arrojan
   exceso— y el *scope* no reconstruye el devengo mensual (ADR 003 §2.3; duda D-5 del Planner).
9. **La incompatibilidad del art. 10.4 se modela con `label` y `exception` encadenadas, nunca con
   una condición negativa** (AGENTS.md §1.2 y ADR 003 §4.3). El orden de prelación es el del texto:
   la regla general «sin los requisitos del precepto no hay deducción» ($0), la excepción del
   supuesto con derecho —precio de adquisición del apartado 3 y límite de base imponible del
   art. 18.2— y, sobre ella, la del art. 10.4: si el contribuyente aplica la deducción del art. 12
   —la elección llega en `article_12_deduction_applied`—, la del art. 10 no procede aunque cumpla
   los requisitos. La incompatibilidad va la última porque en Catala 1.3.2 la excepción más
   específica prevalece, y es el art. 10.4 el que excluye la deducción cuando concurre el supuesto
   con derecho; el test `Test_Art10_4_Article_12_Deduction_Applied` lo fija. El *scope* del art. 12
   no recibe el booleano: la incompatibilidad la resuelve el contribuyente y la suma de las dos
   deducciones la hace el integrador autonómico.
10. **El límite de base imponible del art. 18.2 llega resuelto y solo para el art. 10.** El
    apartado 2 enumera las deducciones de los artículos 10, 10 bis, 10 ter, 11, 11 bis, 13 y 13 bis
    —no la del artículo 12— y exige que la base imponible del contribuyente, junto con la del resto
    de miembros de su unidad familiar, no supere el resultado de multiplicar 30.930 euros por el
    número de miembros de la unidad familiar. La entrada `articles_10_to_13_bis_income_limit_met`
    es la salida homónima de `Madrid_deduction_limits.MadridDeductionsIncomeLimits` (ticket
    W2-M-17) y el *scope* no la recalcula. La deducción del art. 12 no tiene límite de renta.
11. **Los requisitos de los dos artículos que la `catala-metadata` congelada no recibe son
    precondiciones del llamador y se documentan, no se enmascaran** (ADR 003 §4.4 y §4.2): que el
    préstamo del art. 10 sea hipotecario y esté concertado con entidad financiera a tipo de interés
    variable, que se haya efectuado antes del inicio del período impositivo, que el inmueble siga
    teniendo la consideración de vivienda habitual en el momento de aplicar la deducción, y la
    definición de vivienda habitual de la disposición adicional vigésima tercera de la Ley 35/2006
    que los dos artículos se remiten; en el art. 12, que el préstamo hipotecario se haya obtenido
    para la adquisición de la vivienda habitual del contribuyente. `sources/` no contiene la
    escritura del préstamo ni el expediente del contribuyente y el *scope* no los reconstruye.
12. **La edad del art. 12 se modela como `taxpayer_age <= 30`, con la edad cumplida al devengo, y
    es la única lectura que deja en pie el art. 12.2.** Las dos lecturas posibles del requisito
    «menores de treinta años» del apartado 1 son:
    - la estricta del ADR 003 §1.1 (`taxpayer_age < 30` con la edad al devengo), que deja el
      apartado 2 sin ningún efecto: el contribuyente que cumple los treinta años durante el
      ejercicio tiene 30 años el 31 de diciembre y no podría deducirse nunca los intereses
      devengados hasta el mes anterior a su cumpleaños, que es exactamente lo que el apartado 2
      concede;
    - la que se aplica aquí, en la que el requisito se cumple «a lo largo del período impositivo»:
      el Manual de Renta 2025, epígrafe 10.12.15, avisa de que «la deducción resultará aplicable
      por los intereses satisfechos hasta el mes anterior a aquel en el que el contribuyente cumpla
      los 30 años de edad» y resuelve el caso de los cotitulares con la fórmula «sólo uno de los
      propietarios cumpla dicha circunstancia de edad a lo largo del periodo impositivo», y la
      Dirección General de Tributos de la Comunidad de Madrid lee el art. 12 en la contestación
      CTE 31-25/R como un límite temporal de los intereses («haber satisfecho … intereses …
      hasta el mes anterior a aquel en que el contribuyente cumpla los treinta años de edad»). Con
      la edad al devengo, 29 años o menos significa que el cumpleaños está por venir y todo el
      ejercicio da derecho, 30 años significa que cayó dentro del ejercicio —y los intereses ya
      vienen limitados por el llamador, que es el reparto mensual de la duda D-5 del Planner— y 31
      años o más significa que cayó en un ejercicio anterior y no hay derecho. Los tres casos están
      probados en 29, 30 y 31 años. El llamador calcula `taxpayer_age` con
      `Fiscal_types.CompletedAge` y la fecha de devengo (art. 61.3.ª LIRPF; ADR 003 §1.3 y §2.4).
13. **El módulo no divide por nada, así que no hay divisor que blindar.** Los dos porcentajes son
    productos sobre `decimal` y el reparto mensual de los intereses y de las cuotas es del llamador
    (ADR 003 §2.3; duda D-5 del Planner); la guarda `Integer.max of (…, 1)` de ADR 003 §4.4 no
    tiene aquí ningún denominador sobre el que actuar.
14. **Ninguna condición negativa en las reglas generales** (AGENTS.md §1.2). Cada *scope* tiene una
    regla general «sin los requisitos del precepto no hay deducción» y las excepciones encadenadas
    en el orden de prelación del texto; no hay dos supuestos hermanos que puedan concurrir sobre la
    misma salida y ningún `Conflict` que silenciar.

## Artículo 10. Deducción por el incremento de los costes de la financiación ajena para la inversión en vivienda habitual derivado del alza de los tipos de interés.

1\. Los contribuyentes que satisfagan sumas en concepto de intereses derivados de un préstamo hipotecario constituido para la adquisición de la vivienda habitual podrán aplicar una deducción por el incremento de los costes financieros derivado de la variación de los tipos de interés.

Serán requisitos necesarios para la aplicación de esta deducción que la adquisición de la vivienda habitual se realice mediante un préstamo hipotecario concertado con entidad financiera a tipo de interés variable y se haya efectuado antes del inicio del período impositivo y que, en el momento de aplicar la deducción, el inmueble siga teniendo la consideración de vivienda habitual del contribuyente.

A tal efecto, se considerará vivienda habitual la que se ajusta a la definición y requisitos establecidos en la disposición adicional vigésima tercera de la Ley 35/2006, de 28 de noviembre, y en su normativa de desarrollo.

2\. La deducción a practicar será el resultado de aplicar el porcentaje de deducción del 25 por ciento sobre el exceso correspondiente a los intereses satisfechos en el período impositivo, según las condiciones particulares del préstamo hipotecario, sobre los intereses que se hubieran satisfecho en el período impositivo si se hubiera aplicado a las citadas condiciones, en ese ejercicio, el euríbor correspondiente al mes de diciembre de 2022, con el límite de 300 euros anuales.

3\. Sólo tendrán derecho a la aplicación de la deducción los contribuyentes que hayan adquirido una vivienda cuyo precio de adquisición, sin considerar los gastos y tributos inherentes a la adquisición, sea igual o inferior a 390.000,00 euros.

4\. Esta deducción es incompatible con la deducción que regula el artículo 12.

El apartado 2 describe una sola operación: el 25 por ciento del exceso de los intereses satisfechos
sobre los que se habrían satisfecho aplicando a las condiciones del préstamo el euríbor de diciembre
de 2022, con el tope de 300 euros anuales (decisiones 1 a 5). El apartado 3 añade el requisito del
precio de adquisición, que se compara aquí con una desigualdad no estricta (decisión 6), y el
apartado 4 la incompatibilidad con la deducción del art. 12, que se resuelve con una excepción
encadenada y no con una condición negativa (decisión 9). Los requisitos del apartado 1 —préstamo
hipotecario a tipo variable concertado antes del inicio del período impositivo y vivienda que sigue
siendo habitual— y el límite de base imponible del art. 18.2 llegan resueltos del llamador
(decisiones 10 y 11), y el exceso negativo se acota en `$0` (decisión 7).

```catala
scope MadridMortgageCostIncreaseDeduction:
  # Art. 10.2: «el exceso correspondiente a los intereses satisfechos en el período impositivo,
  # según las condiciones particulares del préstamo hipotecario, sobre los intereses que se
  # hubieran satisfecho en el período impositivo si se hubiera aplicado a las citadas condiciones,
  # en ese ejercicio, el euríbor correspondiente al mes de diciembre de 2022». La resta es exacta
  # al céntimo y se arrastra en `decimal`: no hay redondeo antes de aplicar el porcentaje
  # (ADR 003 §3.c.1).
  definition excess_interest equals
    decimal of (interest_paid - interest_at_december_2022_euribor)

  # Art. 10.2: «aplicar el porcentaje de deducción del 25 por ciento sobre el exceso». El
  # porcentaje se aplica en `decimal` y la conversión a `money` se hace una sola vez en la
  # consecuencia (ADR 003 §3.a, §3.c.1 y §3.d.1).
  definition deduction_amount equals
    excess_interest * 25%

  # Art. 10.1: sin los requisitos del precepto no hay deducción.
  label no_right_to_mortgage_cost_increase_deduction_art_10
  definition mortgage_cost_increase_deduction equals $0

  # Art. 10.3: «sea igual o inferior a 390.000,00 euros», con la desigualdad no estricta del
  # ADR 003 §1.1, y art. 18.2: el límite de base imponible de los arts. 10 a 13 bis llega resuelto
  # de `Madrid_deduction_limits.MadridDeductionsIncomeLimits`. El tope de 300 euros anuales del
  # apartado 2 recae sobre la deducción ya calculada (decisión 3) y el resultado se acota en `$0`
  # porque una deducción en cuota nunca es negativa (ADR 003 §4.1). El `Money.min` lleva el
  # segundo argumento entre paréntesis por la precedencia de `docs/CATALA_1X_SPEC.md` §6.
  label mortgage_cost_increase_deduction_art_10
  exception no_right_to_mortgage_cost_increase_deduction_art_10
  definition mortgage_cost_increase_deduction
  under condition
    acquisition_price <= $390,000.00
    and articles_10_to_13_bis_income_limit_met
  consequence equals
    Money.max of $0, (Money.min of ($1.00 * deduction_amount), $300.00)

  # Art. 10.4: «Esta deducción es incompatible con la deducción que regula el artículo 12». La
  # elige el contribuyente: si aplica la del art. 12, la del art. 10 no procede aunque se cumplan
  # los requisitos del apartado 3, así que la incompatibilidad es la última excepción de la cadena
  # y prevalece sobre el supuesto con derecho. `label` propio, sin condición negativa en la regla
  # general (AGENTS.md §1.2; ADR 003 §4.3).
  label mortgage_cost_increase_deduction_precluded_by_article_12_art_10_4
  exception mortgage_cost_increase_deduction_art_10
  definition mortgage_cost_increase_deduction
  under condition article_12_deduction_applied
  consequence equals $0
```

## Artículo 12. Deducción por el pago de intereses de préstamos para la adquisición de vivienda por jóvenes menores de treinta años.

1\. Los contribuyentes menores de treinta años podrán deducirse el 25 por ciento de los intereses satisfechos durante el período impositivo por préstamos hipotecarios obtenidos para la adquisición de su vivienda habitual, con el límite máximo de deducción de 1.031 euros anuales.

A tal efecto, se considerará vivienda habitual la que se ajusta a la definición y requisitos establecidos en la disposición adicional vigésima tercera de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, y en su normativa de desarrollo, en su redacción vigente desde el 1 de enero de 2013.

2\. La deducción resultará aplicable por los intereses satisfechos hasta el mes anterior a aquel en que el contribuyente cumpla los treinta años de edad.

El apartado 1 concede el 25 por ciento de los intereses satisfechos por préstamos hipotecarios
obtenidos para la adquisición de la vivienda habitual, con el tope de 1.031 euros anuales, y el
apartado 2 limita el derecho a los intereses devengados hasta el mes anterior al cumpleaños de los
treinta años. Esa segunda regla es la que fija la lectura del requisito de edad (decisión 12) y la
que traslada el reparto mensual al llamador (decisión 13). El porcentaje se aplica en `decimal` y
la conversión a `money` es única (decisión 2); el tope es de la deducción y no de la base
(decisión 4), y la salida se acota en `$0` (decisión 14).

```catala
scope MadridYoungMortgageInterestDeduction:
  # Art. 12.1: «el 25 por ciento de los intereses satisfechos durante el período impositivo». El
  # porcentaje se aplica en `decimal` sobre los intereses y la conversión a `money` se hace una
  # sola vez (ADR 003 §3.a, §3.c.1 y §3.d.1). Los intereses llegan ya referidos a los meses que da
  # derecho el apartado 2 (ADR 003 §2.3; duda D-5 del Planner).
  definition deduction_amount equals
    decimal of interest_paid * 25%

  # Art. 12.1 y 12.2: sin los requisitos del precepto no hay deducción.
  label no_right_to_young_mortgage_interest_deduction_art_12
  definition young_mortgage_interest_deduction equals $0

  # Art. 12.1: «Los contribuyentes menores de treinta años», leído con el apartado 2 —«la deducción
  # resultará aplicable por los intereses satisfechos hasta el mes anterior a aquel en que el
  # contribuyente cumpla los treinta años de edad»—, que es el requisito que se cumple a lo largo
  # del período impositivo: con la edad al devengo, 30 años es el ejercicio del cumpleaños y
  # 31 años o más deja el supuesto fuera (decisión 12). El tope de 1.031 euros anuales del
  # apartado 1 recae sobre la deducción ya calculada (decisión 4) y la salida se acota en `$0`
  # porque una deducción en cuota nunca es negativa (ADR 003 §4.1).
  label young_mortgage_interest_deduction_art_12
  exception no_right_to_young_mortgage_interest_deduction_art_12
  definition young_mortgage_interest_deduction
  under condition taxpayer_age <= 30
  consequence equals
    Money.max of $0, (Money.min of ($1.00 * deduction_amount), $1,031.00)
```
