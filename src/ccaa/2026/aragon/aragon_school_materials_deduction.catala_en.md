> Module Aragon_school_materials_deduction
> Using Fiscal_types

# W2-AR-08 — Deducción por adquisición de libros de texto y material escolar (Aragón)

Decreto Legislativo 1/2005, de 26 de septiembre, del Gobierno de Aragón, por el que se aprueba el
Texto Refundido de las disposiciones dictadas por la Comunidad Autónoma de Aragón en materia de
tributos cedidos. Texto literal copiado sin modificar de
`sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (`BOA-d-2005-90006`, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`, fijado en `sources/MANIFEST.json`): el art. 110-11 en
sus líneas 362–411 y el art. 160-2 en sus líneas 1833–1876. Se copia la redacción vigente en 2026 y
se omiten las notas `<small>` de consolidación que cierran los dos preceptos (historial de la
reforma, que no forma parte del texto articulado); la norma no contiene redacción con efectos 1 de
enero de 2027.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-08`, huella
`e9b741e753c2fedf98be5d6886e757ab0886b6801147813cb85739dbd4918cef`) y se reproduce aquí sin
cambios:

```catala-metadata
declaration structure AragonSchoolMaterialsExpense:
  # Art. 110-11.1 y 110-11.6: cantidades destinadas por este declarante a libros de texto y
  # material escolar del descendiente. La deducción es el 100 % del gasto (Manual práctico de
  # Renta 2025, Aragón), así que la base es el gasto ya atribuido, no un porcentaje.
  data deductible_expense content money
  # Art. 110-11.3: becas y ayudas percibidas que cubren total o parcialmente esos gastos; la
  # deducción resultante se minora, por cada descendiente, en esa cantidad.
  data public_scholarship_for_same_expenses content money

declaration scope AragonSchoolMaterialsDeduction:
  # Art. 110-11.4: solo llegan los descendientes que dan derecho al mínimo por descendientes del
  # art. 58 LIRPF, con el gasto y la beca atribuidos a este declarante.
  input descendants content list of AragonSchoolMaterialsExpense
  # Art. 110-11.2 y 110-11.5: suma de las bases imponibles general y del ahorro, que fija el
  # tramo del límite por descendiente y el acceso a la deducción.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 110-11.2.1.b) y 2.2.b): condición legal de familia numerosa (Ley 40/2003).
  input large_family_title content boolean
  # Art. 160-2.6: los límites por descendiente se incrementan un 20 por 100 con el régimen de
  # fiscalidad diferenciada del medio rural.
  input differentiated_taxation_regime content boolean
  internal income_sum content money
  internal access_limit_met content boolean
  internal maximum_deduction_per_descendant content money
  output school_materials_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **La base es el 100 % del gasto ya atribuido (art. 110-11.1 y 110-11.6).** El precepto permite
   deducir «las cantidades destinadas a la adquisición de libros de texto […] así como las
   cantidades destinadas a la adquisición de "material escolar"», sin porcentaje corrector (el
   Manual práctico de Renta 2025 de la AEAT, Aragón, lo confirma). `deductible_expense` llega,
   por tanto, como el importe que de verdad genera la deducción: la calificación del material
   escolar del párrafo segundo del apartado 1, la etapa educativa del descendiente y el reparto
   del apartado 6 entre los ascendientes son hechos del llamador (ADR 003 §4.2) y el módulo no los
   reconstruye ni los reparte.

2. **Un elemento por descendiente, no un importe agregado (art. 110-11.2 y 110-11.4).** Los
   límites son «por descendiente» y la beca del apartado 3 minora «por cada descendiente», así que
   la lista trae un elemento por descendiente con derecho al mínimo del art. 58 LIRPF. Con un
   importe agregado no se podría aplicar el límite ni la minoración a cada uno por separado: un
   descendiente con gasto de 1.000,00 euros y otro con 20,00 euros dan 100,00 + 20,00 = 120,00
   euros, mientras que el agregado acotaría en 100,00 (misma cuestión que el art. 15.1 de
   Andalucía, ADR 004 §8). La lista llega ya depurada: el llamador excluye a los descendientes que
   no generan el mínimo estatal, como pide el apartado 4.

3. **Los tramos del apartado 2 se cierran al céntimo y la modalidad decide la tabla.** Las tablas
   se publican con el límite inferior y el superior explícitos («Hasta 12.000 euros», «Entre
   12.000,01 y 20.000,00 euros»), así que el importe exacto del límite pertenece al tramo que lo
   nombra y el céntimo siguiente al siguiente: `<=` en `money`, sin ambigüedad de frontera (ADR 003
   §1.1 y §3.b). La tabla de 2.1 es la de las declaraciones conjuntas y la de 2.2 la de las
   individuales: son cifras distintas (12.000/20.000/25.000 frente a 6.500/10.000/12.500) y no se
   extrapola el par de una a otra.

4. **La familia numerosa no recorre la tabla (art. 110-11.2.1.b) y 2.2.b)).** Con el título de
   familia numerosa la cuantía es fija —150 euros por descendiente en conjunta y 75 en individual—
   y no depende del importe de la suma de las bases, que solo opera como requisito de acceso del
   apartado 5.b).

5. **El incremento del 20 % del art. 160-2.6 se aplica a la cuantía del apartado 2 que resulte
   aplicable.** El precepto remite al «punto 2.1» y al «punto 2.2» del art. 110-11, que comprenden
   sus dos letras: la tabla de la letra a) y la cuantía fija de la letra b). Por eso el incremento
   alcanza también los 150 y 75 euros de la familia numerosa (180 y 90 con el régimen de
   fiscalidad diferenciada), y no solo los tramos por base. El 20 por 100 entra con un único
   producto sobre la cuantía legal, que ya es un importe en céntimos (ADR 003 §3.c.1 y §3.d.1); los
   ocho importes resultantes (120,00, 60,00, 45,00, 180,00, 60,00, 45,00, 30,00 y 90,00) son
   céntimos exactos.

6. **Primero el límite del apartado 2 y después la beca del apartado 3.** «La deducción resultante
   de la aplicación de los apartados anteriores deberá minorarse […] en la cantidad correspondiente
   a las becas y ayudas percibidas»: la minoración opera sobre la deducción ya acotada, no sobre el
   gasto. Con un gasto de 1.000,00 euros, un límite de 100,00 y una beca de 40,00 la deducción es
   60,00, no 960,00 acotados después.

7. **Regla base de importe cero y excepción positiva (AGENTS.md §1.2).** La deducción se modela con
   una regla base de importe cero —el supuesto en que no se cumple el requisito de acceso del
   apartado 5— y la concesión como excepción de la anterior bajo la condición positiva
   `access_limit_met`. No aparece ningún `not` en `under condition`.

8. **Suelo en `$0` por sumando y en el total (ADR 003 §4.1).** Cada descendiente aporta `$0` si el
   gasto es negativo o si la beca agota la deducción, y el total vuelve a acotarse: una deducción en
   cuota es una minoración y nunca resta, de modo que un gasto de entrada negativo no rebaja la
   deducción de los demás descendientes.

9. **La acreditación documental del art. 110-11.5.c) no se modela.** El precepto admite la factura
   o «cualquier otro medio del tráfico jurídico o económico admitido en Derecho» y no convierte la
   tenencia del justificante en una condición cuyo incumplimiento reduzca el importe: es un hecho
   acreditado del llamador. El art. 160-2.9 fija además la entrada en vigor de las medidas el 1 de
   enero de 2023, anterior al ejercicio del módulo.

## Artículo 110-11. Deducción de la cuota íntegra autonómica por adquisición de libros de texto y material escolar.

1\. Los contribuyentes podrán deducirse las cantidades destinadas a la adquisición de libros de texto para sus descendientes, que hayan sido editados para Educación Primaria y Educación Secundaria Obligatoria, así como las cantidades destinadas a la adquisición de "material escolar" para dichos niveles educativos.

A estos efectos, se entenderá por material escolar el conjunto de medios y recursos que facilitan la enseñanza y el aprendizaje, destinados a ser utilizados por los alumnos para el desarrollo y aplicación de los contenidos determinados por el currículo de las enseñanzas de régimen general establecidas por la normativa académica vigente, así como la equipación y complementos que la Dirección y/o el Consejo Escolar del centro educativo haya aprobado para la etapa educativa de referencia.

2\. La deducción se aplicará con los siguientes límites:

2.1 En las declaraciones conjuntas, los contribuyentes para los que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro se encuentre comprendida en los tramos que se indican a continuación podrán deducirse hasta las siguientes cuantías:

a) En el supuesto de contribuyentes que no tengan la condición legal de "familia numerosa":

Hasta 12.000 euros: 100 euros por descendiente.

Entre 12.000,01 y 20.000,00 euros: 50 euros por descendiente.

Entre 20.000,01 y 25.000,00 euros: 37,50 euros por descendiente

b) En el supuesto de contribuyentes que tengan la condición legal de "familia numerosa", por cada descendiente: una cuantía fija de 150 euros.

2.2 En las declaraciones individuales, los contribuyentes para los que la cantidad resultante de la suma de la base imponible general y la base imponible del ahorro se encuentre comprendida en los tramos que se indican a continuación, podrán deducirse hasta las siguientes cuantías:

a) En el supuesto de contribuyentes que no tengan la condición legal de "familia numerosa":

Hasta 6.500 euros: 50 euros por descendiente.

Entre 6.500,01 y 10.000,00 euros: 37,50 euros por descendiente.

Entre 10.000,01 y 12.500,00 euros: 25 euros por descendiente.

b) En el supuesto de contribuyentes que tengan la condición legal de "familia numerosa", por cada descendiente: una cuantía fija de 75 euros.

3\. La deducción resultante de la aplicación de los apartados anteriores deberá minorarse, por cada descendiente, en la cantidad correspondiente a las becas y ayudas percibidas, en el período impositivo de que se trate, de la Administración de la Comunidad Autónoma de Aragón o de cualquier otra Administración pública que cubran la totalidad o parte de los gastos por adquisición de los libros de texto y material escolar señalados en el apartado 1.

4\. Para la aplicación de la presente deducción, solo se tendrán en cuenta aquellos descendientes que den derecho a la aplicación del mínimo por descendientes en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de otras leyes reguladoras de impuestos.

5\. Asimismo, para la aplicación de la deducción se exigirá, según los casos:

a) Con carácter general, que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro, no supere la cuantía de 25.000 euros en tributación conjunta y de 12.500 euros en tributación individual.

b) En el supuesto de contribuyentes que tengan la condición legal de "familia numerosa", que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro, no supere la cuantía de 40.000 euros en tributación conjunta y de 30.000 euros en tributación individual.

c) En su caso, la acreditación documental de la adquisición de los libros de texto y del material escolar podrá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

6\. La deducción corresponderá al ascendiente que haya satisfecho las cantidades destinadas a la adquisición de los libros de texto y del material escolar. No obstante, si se trata de matrimonios con el régimen económico del consorcio conyugal aragonés o análogo, las cantidades satisfechas se atribuirán a ambos cónyuges por partes iguales.

El apartado 1 fija la magnitud —las cantidades destinadas a la adquisición de libros de texto y
material escolar, sin porcentaje corrector—; el apartado 2 pone el techo por descendiente en una
tabla distinta para cada modalidad y con una cuantía fija para la familia numerosa; el apartado 3
manda minorar la deducción por descendiente en las becas y ayudas públicas que cubran esos mismos
gastos; el apartado 4 limita el universo de descendientes a los que generan el mínimo estatal; el
apartado 5 somete el derecho a la suma de las dos bases imponibles y admite la acreditación por
factura; y el apartado 6 atribuye la deducción al ascendiente que paga, con reparto por partes
iguales en el consorcio conyugal aragonés.

```catala
scope AragonSchoolMaterialsDeduction:
  # Art. 110-11.2 y 110-11.5: «la cantidad resultante de la suma de la base imponible general y de
  # la base imponible del ahorro». Es el único importe que fija a la vez el tramo del límite por
  # descendiente y el requisito de acceso, y se compara en `money` contra `money` (ADR 003 §3.b).
  # Una base imponible general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003
  # §4.1): la suma se cumple igual y no se recorta.
  definition income_sum equals general_tax_base + savings_tax_base

  # Art. 110-11.5.a): «Con carácter general, que la cantidad resultante de la suma … no supere la
  # cuantía de 25.000 euros en tributación conjunta y de 12.500 euros en tributación individual».
  # Art. 110-11.5.b): «En el supuesto de contribuyentes que tengan la condición legal de "familia
  # numerosa", que … no supere la cuantía de 40.000 euros en tributación conjunta y de 30.000 euros
  # en tributación individual». «No supere» es `<=` (ADR 003 §1.1): el importe exacto conserva el
  # derecho y el céntimo siguiente lo retira. La familia numerosa lleva sus propios techos y no se
  # le aplica el general, de modo que con 25.000,01 euros en conjunta la cuantía fija del art.
  # 110-11.2.1.b) sigue viva.
  definition access_limit_met equals
    if large_family_title and (filing_mode = Individual) then income_sum <= $30,000.00
    else if large_family_title then income_sum <= $40,000.00
    else if filing_mode = Individual then income_sum <= $12,500.00
    else income_sum <= $25,000.00

  # Art. 110-11.2.1 y 2.2, con el incremento del art. 160-2.6: cuantía máxima por descendiente. La
  # modalidad de declaración elige la tabla —la de 2.1 es la de las conjuntas y la de 2.2 la de las
  # individuales, con cifras distintas— y la condición de familia numerosa sustituye la tabla por la
  # cuantía fija de la letra b). Los tramos van cerrados al céntimo por el propio texto («Hasta
  # 12.000 euros», «Entre 12.000,01 y 20.000,00 euros»), así que el límite pertenece al tramo que lo
  # nombra y el céntimo siguiente al siguiente: `<=` en `money` (ADR 003 §1.1 y §3.b).
  #
  # Art. 160-2.6.1 y 6.2: «La deducción prevista en el punto 2.1 … se incrementará un 20 por 100
  # cuando resulte aplicable el régimen de fiscalidad diferenciada» y lo mismo para el punto 2.2.
  # La remisión es a los puntos enteros, letras a) y b) incluidas, así que el incremento alcanza
  # también la cuantía fija de la familia numerosa. El 20 por 100 entra con un único producto sobre
  # la cuantía legal, que ya es un importe en céntimos (ADR 003 §3.c.1 y §3.d.1): no hay dos
  # operaciones encadenadas sobre `money` y los ocho importes resultantes —120,00, 60,00, 45,00,
  # 180,00, 60,00, 45,00, 30,00 y 90,00— son céntimos exactos.
  definition maximum_deduction_per_descendant equals
    let legal_amount equals
      if large_family_title then
        if filing_mode = Individual then $75.00 else $150.00
      else if filing_mode = Individual then
        if income_sum <= $6,500.00 then $50.00
        else if income_sum <= $10,000.00 then $37.50
        else $25.00
      else if income_sum <= $12,000.00 then $100.00
      else if income_sum <= $20,000.00 then $50.00
      else $37.50
    in if differentiated_taxation_regime then legal_amount * 1.20 else legal_amount

  # Art. 110-11.5: sin la suma de las bases imponibles dentro del límite que corresponda a la
  # modalidad y a la condición de familia numerosa no hay derecho a la deducción. Es la regla base
  # del importe y la concede la excepción positiva de abajo, sin ningún `not` (AGENTS.md §1.2).
  label no_right_to_school_materials_deduction_art_110_11_5
  definition school_materials_deduction equals $0

  # Art. 110-11.1 a 110-11.3: la deducción es la suma de los importes por descendiente, cada uno
  # igual al gasto atribuido a este declarante acotado en la cuantía máxima del apartado 2 y minorado
  # después en las becas y ayudas del apartado 3, que es el orden literal del precepto («la
  # deducción resultante de la aplicación de los apartados anteriores deberá minorarse»). El
  # `Money.min` y la resta se hacen sobre céntimos exactos, sin producto ni división encadenados
  # (ADR 003 §3.d.1), y cada sumando se acota en `$0` antes de sumar, de modo que un gasto negativo
  # —entrada fuera de dominio, clase `negative_money` del ticket— aporta `$0` en lugar de restar de
  # los demás descendientes (ADR 003 §4.1). El total se acota también en `$0`.
  label school_materials_deduction_art_110_11_1
  exception no_right_to_school_materials_deduction_art_110_11_5
  definition school_materials_deduction
  under condition access_limit_met
  consequence equals
    Money.max of $0,
      (Money.sum of
        (map each d among descendants to
           let capped_deduction equals
             Money.min of maximum_deduction_per_descendant, d.deductible_expense
           in Money.max of $0, (capped_deduction - d.public_scholarship_for_same_expenses)))
```

## Artículo 160-2. Beneficios fiscales en el Impuesto sobre la Renta de las Personas Físicas.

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

De los nueve apartados del artículo, solo el 6 nombra la deducción de este ticket: el 6.1 incrementa
la cuantía del punto 2.1 del art. 110-11 y el 6.2 la del punto 2.2, en ambos casos un 20 por 100
«cuando resulte aplicable el régimen de fiscalidad diferenciada». Los demás apartados incrementan
otras deducciones autonómicas y no tienen *scope* aquí. El apartado 6 no fija importes propios:
incrementa la cuantía del art. 110-11 que resulte aplicable, y por eso se modela dentro de
`maximum_deduction_per_descendant` y no como una segunda regla sobre la salida. El apartado 9 fija la
entrada en vigor de las medidas el 1 de enero de 2023, anterior al ejercicio del módulo, y el régimen
de fiscalidad diferenciada llega como hecho acreditado del llamador
(`differentiated_taxation_regime`).
