> Module Murcia_housing_deductions
> Using Fiscal_types

# W2-MU-02 — Deducciones por adquisición de vivienda habitual: jóvenes de hasta 40 años y familias numerosas

Las dos deducciones de la cuota íntegra autonómica murciana que recaen sobre la adquisición de la
vivienda habitual: la del art. 1.Uno, por las cantidades satisfechas por la adquisición o
rehabilitación de la vivienda habitual de los contribuyentes de hasta 40 años con base imponible por
debajo de 40.000 euros, y la del art. 1.Quince, por la adquisición de una nueva vivienda habitual o
la ampliación de la actual por familias numerosas.

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (norma
`CCAA_MURCIA` del `sources/MANIFEST.json`, Decreto Legislativo 1/2010, de 5 de noviembre, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`, SHA-256
`8569e361abe5c359b06d124775c08a99a31c327210edb36f215849c74a8917f0`): art. 1.Uno, líneas 133 a 158,
y art. 1.Quince, líneas 481 a 502. El fichero fijado no lleva notas de consolidación en esos dos
bloques y no contiene ninguna redacción con efectos 1 de enero de 2027.

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **La edad del art. 1.Uno.1 es la cumplida a la fecha de devengo** (art. 61.3.ª LIRPF, ADR 001 y
   ADR 003 §1.3) y se computa con `Fiscal_types.CompletedAge`, que recorta el aniversario al último
   día del mes cuando el día de nacimiento no existe en el año de referencia. La condición se escribe
   `completed_age <= 40` porque el texto dice «cuya edad sea igual o inferior a 40 años» (ADR 003
   §1.1): 40 años exactos sí dan derecho y 41 ya no.
2. **El doble límite de renta son dos desigualdades distintas** (ADR 003 §1.1). «Cuya base imponible
   sea inferior a 40.000 euros» es `< 40.000` y se mide sobre la base imponible general (art. 48
   LIRPF), que es la que el precepto nombra con el artículo determinado; «siempre que la base
   imponible del ahorro no supere los 1.800 euros» es `<= 1.800` sobre la base del ahorro (art. 49
   LIRPF). Una base general negativa es un supuesto legal de los arts. 48.a) y 50.3 LIRPF y se
   conserva con su signo (ADR 003 §4.1): el límite se cumple igual.
3. **La base máxima del art. 1.Uno.6 es una cota de la base, minorada y nunca negativa.** «El importe
   anual establecido como límite para la deducción de vivienda habitual contemplada en la normativa
   estatal» es 9.040 euros —el art. 68.1.1.º LIRPF en la redacción vigente a 31 de diciembre de 2012,
   `sources/aux/2012/BOE-A-2006-20764.pre2013-898f5be7b355.md`, que el Manual de Renta 2025 confirma
   (duda D-14)— y se minora en las cantidades que ya sean base de la deducción estatal. «Sin que en
   ningún caso la diferencia pueda ser negativa» se modela con el suelo `$0` en el segundo argumento
   de `Money.max`, y la base se acota después con `Money.min` sobre las cantidades satisfechas. Por
   eso el campo se llama `maximum_deduction_base` y el tope de 300 euros `maximum_deduction`.
4. **El tope de 300 euros del art. 1.Uno.6, párrafo segundo, es una cota del importe deducible, no de
   la base**, y se aplica con `Money.min` sobre el producto ya expresado en euros (ADR 003 §3.b). El
   texto remite al «apartado 2 del artículo 1, Uno» por el número del apartado en el que se define la
   base de la deducción; su objeto es el importe de la deducción del art. 1.Uno, y el Manual de Renta
   2025 lo confirma para tributación individual y conjunta.
5. **Un solo redondeo por deducción (AGENTS.md §5.4 y ADR 003 §3.c.1 y §3.d.1).** El porcentaje se
   compone en `decimal` sobre la base ya acotada en su máximo legal y la conversión a `money` se hace
   una sola vez con `$1.00 * (…)`. El importe se acota después en `$0`, porque toda deducción en cuota
   es una minoración y no puede ser negativa (ADR 003 §4.1).
6. **Los porcentajes del art. 1.Quince.1 eligen el tipo, no la base.** La categoría general deduce el
   10 % y la especial el 15 % de la misma base; por eso el dato es la enumeración
   `MurciaLargeFamilyCategory` y el coeficiente se resuelve con un `if` sobre ella, sin duplicar la
   cadena de cálculo.
7. **El art. 1.Quince no modela requisitos subjetivos ni plazos.** La condición legal de familia
   numerosa, la adquisición dentro de los cinco años siguientes a la fecha en que la familia alcanzó
   esa consideración o al nacimiento o adopción de cada hijo (letra a), la venta de la vivienda
   anterior dentro de los cinco años siguientes (letra b) y el aumento de superficie útil en más de un
   10 % (letra c) son hechos y plazos que el llamador aporta ya resueltos; el período máximo de quince
   años del apartado 3 es igualmente precondición suya (nota del backlog). El *scope* recibe las
   cantidades satisfechas ya compuestas y acotadas por contrato y ejercicio, y el apartado 4 —la
   regularización por incumplimiento de la letra b)— es una obligación del contribuyente fuera de la
   deducción y no se modela.
8. **El concepto de vivienda habitual y el de rehabilitación no se modelan.** El art. 1.Uno.4 remite
   el primero a la residencia continuada de tres años con sus excepciones, el art. 1.Uno.5 el segundo
   a las obras calificadas como actuación protegida y el art. 1.Quince.1.a), párrafo tercero, el de
   vivienda habitual a la normativa estatal vigente a 31 de diciembre de 2012: son conceptos que el
   llamador aporta ya depurados, igual que el requisito de vivienda de nueva construcción del art.
   1.Uno.3 y la comparación patrimonial del art. 1.Uno.8.
9. **La incompatibilidad del art. 1.Uno.9 con la deducción del apartado Quince no se modela.** El
   texto la declara «incompatible» sin dar una prelación ni un importe: la elección es del
   contribuyente y el llamador entrega $0 en la deducción que no aplica. Ninguna condición negativa
   enfrenta las dos salidas (AGENTS.md §1.2).
10. **El art. 1.Uno es la deducción autonómica propia y se mantiene en 2026.** No es el tramo
    autonómico de la deducción estatal del art. 78 LIRPF (suprimido con efectos 1 de enero de 2013),
    que es el que resuelve `Murcia_transitional_housing_deductions` para las inversiones anteriores a
    esa fecha con el 7,5 % subsidiario del art. 78.2.a) (ADR 006 §8). El art. 1.Uno tiene requisitos
    propios —edad, base imponible general y base del ahorro— y su disposición transitoria primera.2 lo
    trata por separado.

## La `catala-metadata` congelada por el Planner

Es la de `docs/wave2_backlog/murcia.json`, ticket `W2-MU-02`, huella
`fdc3180f9fb7c16201e6a255e58debcf9f08f39b816a3a53fb9358a9e28003f5`, reproducida aquí completa y sin
cambios. No se modifica sin pasar por el Planner (`AGENTS.md` §5.1 y §5.8).

```catala-metadata
declaration enumeration MurciaLargeFamilyCategory:
  -- General
  -- Special

declaration scope MurciaHousingInvestmentDeduction:
  # Art. 1.Uno.1: «una deducción por inversión en vivienda habitual del 5 por 100 sobre la
  # base de deducción», con residencia habitual en la Región de Murcia, edad igual o
  # inferior a 40 años en el momento del devengo y base imponible inferior a 40.000 euros,
  # siempre que la base imponible del ahorro no supere los 1.800 euros.
  input housing_investment_amounts content money
  # Art. 1.Uno.6: la base máxima es el «importe anual establecido como límite para la
  # deducción de vivienda habitual contemplada en la normativa estatal» (9.040 euros, el
  # límite del art. 68.1 LIRPF en la redacción vigente a 31 de diciembre de 2012, Manual
  # 2025, duda D-14) minorado en las cantidades que constituyan base de la deducción
  # estatal, sin que la diferencia pueda ser negativa.
  input state_housing_deduction_base content money
  # Art. 1.Uno.1 y art. 61.3.ª LIRPF: la edad se mide en la fecha de devengo. El llamador
  # entrega la fecha de nacimiento de quien cumple el requisito.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 1.Uno.1: bases imponibles general y del ahorro para el doble límite de renta.
  input general_tax_base content money
  input savings_tax_base content money
  # Art. 1.Uno.6, párrafo segundo: el importe de la deducción no podrá superar los 300
  # euros anuales, «tanto en tributación individual como en conjunta» (Manual 2025).
  internal taxpayer_age content integer
  internal age_requirement_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction_base content money
  internal maximum_deduction content money
  internal coefficient content decimal
  output housing_investment_deduction content money

declaration scope MurciaLargeFamilyHousingDeduction:
  # Art. 1.Quince.1: deducción del 10 por 100 de la cantidad destinada a la adquisición de
  # una nueva vivienda habitual para las familias numerosas de categoría general y del 15
  # por 100 para las de categoría especial.
  input housing_acquisition_amounts content money
  input large_family_category content MurciaLargeFamilyCategory
  # Art. 1.Quince.2: «La base máxima de la deducción es de 5.000 euros anuales».
  # Art. 1.Quince.3: se puede aplicar «por un período máximo de quince años»; el período es
  # precondición del llamador y no se modela.
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output large_family_housing_deduction content money
```

## Artículo 1. Uno. Deducción por inversión en vivienda habitual.

Uno. Deducción por inversión en vivienda habitual.

1\. De acuerdo con lo dispuesto en el artículo 46.1 c), de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las comunidades autónomas de régimen común y ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se establece una deducción por inversión en vivienda habitual del 5 por 100 sobre la base de deducción, que podrán aplicar los contribuyentes con residencia habitual en la Región de Murcia cuya edad sea igual o inferior a 40 años en el momento del devengo del impuesto y cuya base imponible sea inferior a 40.000 euros, siempre que la base imponible del ahorro no supere los 1.800 euros.

2\. La base de esta deducción estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda incluidos los gastos originarios que hayan corrido a cargo del contribuyente, y, en el caso de financiación ajena, la amortización, los intereses y demás gastos derivados de la misma.

3\. Para poder aplicar esta deducción, será requisito indispensable que las cantidades satisfechas en el ejercicio por la adquisición de la vivienda que constituya o vaya a constituir la vivienda habitual, lo sean en viviendas de nueva construcción. A estos efectos se considerará vivienda nueva aquella cuya adquisición represente la primera transmisión de la misma con posterioridad a la declaración de obra nueva, siempre que no hayan transcurrido tres años desde ésta.

4\. Se entenderá por vivienda habitual la vivienda en la que el contribuyente resida por un plazo continuado de tres años. No obstante, se entenderá que la vivienda tuvo aquel carácter cuando, a pesar de no haber transcurrido dicho plazo, se produzca el fallecimiento del contribuyente o concurran circunstancias que necesariamente exijan el cambio de vivienda, tales como separación matrimonial, traslado laboral, obtención de primer empleo, de empleo más ventajoso u otros análogos.

5\. Se considerará rehabilitación de vivienda las obras en la misma que cumplan cualquiera de los siguientes requisitos:

a) Que hayan sido calificadas o declaradas como actuación protegida en materia de rehabilitación de viviendas en los términos previstos en el Real Decreto 2066/2008, de 12 de diciembre, por el que se regula el Plan Estatal de Vivienda y Rehabilitación 2009-2012, o con aquellas normas de ámbito estatal o autonómico que las sustituyan.

b) Los establecidos en la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas.

6\. La base máxima de esta deducción vendrá constituida por el importe anual establecido como límite para la deducción de vivienda habitual contemplada en la normativa estatal, minorado en aquellas cantidades que constituyan para el contribuyente base de dicha deducción estatal, sin que en ningún caso la diferencia pueda ser negativa.

En todo caso, el importe de la deducción prevista en el apartado 2 del artículo 1, Uno, del presente Texto Refundido no podrá superar los 300 euros anuales.

7\. Las limitaciones a la deducción cuando se hubiera disfrutado de la deducción por otras viviendas habituales anteriores, cuando la enajenación de una vivienda habitual hubiera generado una ganancia patrimonial exenta por reinversión, así como las especialidades en caso de tributación conjunta, serán las establecidas con carácter general en la normativa estatal reguladora del Impuesto sobre la Renta de las Personas Físicas.

8\. La presente deducción requerirá que el importe comprobado del patrimonio del sujeto pasivo, al finalizar el período de la imposición, exceda del valor que arrojase su comprobación al final del mismo, al menos en la cuantía de las inversiones realizadas, de acuerdo con los requisitos establecidos con carácter general por la normativa estatal reguladora del Impuesto sobre la Renta de las Personas Físicas.

9\. La presente deducción será incompatible con la deducción por adquisición de nueva vivienda habitual o ampliación de la vivienda habitual actual por familias numerosas, establecida en el apartado Quince del presente artículo.

El apartado 1 fija el 5 por ciento, la edad de hasta 40 años y el doble límite de renta —base
imponible general inferior a 40.000 euros y base del ahorro que no supere 1.800 euros—; el apartado 2
define la base; el apartado 6 la acota en el límite estatal minorado en lo que ya sea base de la
deducción estatal y pone el tope de 300 euros al importe. Los apartados 3 a 5 y 7 a 9 son conceptos y
hechos del llamador o incompatibilidades (notas 2, 3, 4, 8 y 9).

```catala
scope MurciaHousingInvestmentDeduction:
  # Art. 1.Uno.1 y art. 61.3.ª LIRPF: «cuya edad sea igual o inferior a 40 años en el momento del
  # devengo del impuesto». La edad cumplida a la fecha de devengo se computa con
  # `Fiscal_types.CompletedAge` (ADR 001 y ADR 003 §1.3), que recorta el aniversario al último día del
  # mes cuando el día de nacimiento no existe en el año de referencia.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 1.Uno.1: «cuya edad sea igual o inferior a 40 años» es `<= 40` (ADR 003 §1.1): 40 años
  # exactos sí dan derecho y 41 ya no.
  definition age_requirement_met equals taxpayer_age <= 40

  # Art. 1.Uno.1: «cuya base imponible sea inferior a 40.000 euros» es `< $40,000.00` sobre la base
  # imponible general (art. 48 LIRPF) y «siempre que la base imponible del ahorro no supere los 1.800
  # euros» es `<= $1,800.00` sobre la base del ahorro (art. 49 LIRPF). Las dos desigualdades se
  # comparan en `money`, que es exacta (ADR 003 §3.b). Una base general negativa es un supuesto legal
  # de los arts. 48.a) y 50.3 LIRPF y se conserva con su signo (ADR 003 §4.1).
  definition income_limit_met equals
    general_tax_base < $40,000.00 and savings_tax_base <= $1,800.00

  # Art. 1.Uno.6: «el importe anual establecido como límite para la deducción de vivienda habitual
  # contemplada en la normativa estatal» —9.040 euros, art. 68.1.1.º LIRPF a 31 de diciembre de 2012,
  # Manual 2025 duda D-14— «minorado en aquellas cantidades que constituyan para el contribuyente
  # base de dicha deducción estatal, sin que en ningún caso la diferencia pueda ser negativa». El
  # suelo `$0` es el segundo argumento de `Money.max` (ADR 003 §3.b y §4.1).
  definition maximum_deduction_base equals
    Money.max of $0, ($9,040.00 - state_housing_deduction_base)

  # Art. 1.Uno.6, párrafo segundo: «el importe de la deducción [...] no podrá superar los 300 euros
  # anuales». Es una cota del importe deducible y no de la base (nota 4).
  definition maximum_deduction equals $300.00

  # Art. 1.Uno.1: «una deducción por inversión en vivienda habitual del 5 por 100».
  definition coefficient equals 5%

  # Art. 1.Uno.1 y 6: sin el requisito de edad o sin las dos bases imponibles dentro de sus límites no
  # hay deducción.
  label no_right_to_housing_investment_deduction_art_1_uno
  definition housing_investment_deduction equals $0

  # Art. 1.Uno.1, 2 y 6: las cantidades satisfechas se acotan en la base máxima y el 5 por 100 se
  # compone en `decimal`, con una sola conversión a `money` (ADR 003 §3.d.1); el tope de 300 euros se
  # aplica después con `Money.min` sobre ese importe y el resultado se acota en `$0` porque ninguna
  # deducción en cuota puede ser negativa (ADR 003 §3.b y §4.1).
  label housing_investment_deduction_art_1_uno
  exception no_right_to_housing_investment_deduction_art_1_uno
  definition housing_investment_deduction
  under condition age_requirement_met and income_limit_met
  consequence equals
    Money.max of $0,
      (Money.min of maximum_deduction,
        ($1.00
         * (coefficient
            * decimal of (Money.min of housing_investment_amounts, maximum_deduction_base))))
```

## Artículo 1. Quince. Deducción por adquisición de nueva vivienda habitual o ampliación de la vivienda habitual actual por familias numerosas.

Quince. Deducción por adquisición de nueva vivienda habitual o ampliación de la vivienda habitual actual por familias numerosas.

1\. Se establece para los contribuyentes del impuesto sobre la renta de las personas físicas con residencia habitual en la Región de Murcia que sean miembros de una familia que tenga la condición legal de familia numerosa una deducción en la cuota íntegra autonómica del 10 % de la cantidad destinada a la adquisición de una nueva vivienda habitual. En el caso de familias numerosas de categoría especial el porcentaje de deducción será del 15 %. Para la aplicación de esta deducción deberán cumplirse las siguientes condiciones:

a) Que la adquisición de la nueva vivienda habitual tenga lugar dentro de los cinco años siguientes a la fecha en que la familia del sujeto pasivo haya alcanzado la consideración legal de numerosa o, si ya lo fuese con anterioridad, en el plazo de los cino años siguientes al nacimiento o adopción de cada hijo.

Se entenderá comprendido en el supuesto anterior la adquisición de un inmueble contiguo a la vivienda habitual que dentro del plazo indicado anteriormente se una físicamente a esta para formar una única vivienda de mayor superficie, aunque se mantengan registralmente como fincas distintas.

El concepto de vivienda habitual será el fijado por la normativa estatal del impuesto sobre la renta de las personas físicas vigente a 31 de diciembre de 2012.

b) Que dentro del plazo de cinco años desde la adquisición de la nueva vivienda habitual se proceda a la venta de la anterior, salvo que se trate de adquisición de un inmueble para ampliación de la vivienda actual.

c) Que la superficie útil de la vivienda adquirida sea superior en más de un 10 % a la superficie útil de la anterior vivienda habitual.

En el caso de que el inmueble adquirido sea contiguo a la vivienda habitual y se una físicamente a esta, para el cómputo del aumento de superficie se considerará la superficie total resultante de dicha unión. A estos efectos se atenderá a la información que conste en el Catastro.

2\. La base máxima de la deducción es de 5.000 euros anuales y está constituida por las cantidades satisfechas para la adquisición de la vivienda, incluidos los gastos originados a cargo del adquirente y, en caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios, y demás gastos derivados de la misma. Si se aplicaran estos instrumentos de cobertura, los intereses satisfechos por el contribuyente se minoran en las cantidades obtenidas por su aplicación.

3\. La presente deducción se podrá aplicar por un período máximo de quince años a partir del ejercicio en el que se lleve a cabo la adquisición de la nueva vivienda o del inmueble destinado a la ampliación de la vivienda actual.

4\. Cuando se pierda el derecho a las deducciones practicadas por incumplimiento del requisito de la venta de la vivienda anterior o ampliación de la vivienda habitual, en el plazo establecido, el contribuyente estará obligado a sumar a la cuota líquida autonómica devengada en el ejercicio en que se hayan incumplido dicho requisito, las cantidades indebidamente deducidas, más los intereses de demora correspondientes.

El apartado 1 fija los dos porcentajes según la categoría de la familia numerosa y remite las
condiciones de las letras a) a c) a hechos y plazos del llamador; el apartado 2 fija la base máxima de
5.000 euros; el apartado 3 el período máximo de quince años, que es precondición del llamador; y el
apartado 4 la regularización por incumplimiento, que no forma parte de la deducción (nota 7).

```catala
scope MurciaLargeFamilyHousingDeduction:
  # Art. 1.Quince.2: «La base máxima de la deducción es de 5.000 euros anuales».
  definition maximum_deduction_base equals $5,000.00

  # Art. 1.Quince.1: «una deducción en la cuota íntegra autonómica del 10 %» y, «en el caso de
  # familias numerosas de categoría especial el porcentaje de deducción será del 15 %». La categoría
  # elige el tipo; la base es la misma (nota 6).
  definition coefficient equals
    if large_family_category = Special then 15% else 10%

  # Art. 1.Quince.1 y 2: las cantidades satisfechas se acotan en la base máxima de 5.000 euros y el
  # porcentaje se compone en `decimal`, con una sola conversión a `money` (ADR 003 §3.d.1); el importe
  # se acota en `$0` porque ninguna deducción en cuota puede ser negativa (ADR 003 §4.1).
  definition large_family_housing_deduction equals
    Money.max of $0,
      ($1.00
       * (coefficient
          * decimal of (Money.min of housing_acquisition_amounts, maximum_deduction_base)))
```
