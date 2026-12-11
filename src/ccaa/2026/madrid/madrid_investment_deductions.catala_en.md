> Module Madrid_investment_deductions

# W2-M-15 — Deducciones por inversión en nuevas entidades, en entidades del Mercado Alternativo Bursátil y por inversiones de nuevos contribuyentes procedentes del extranjero (arts. 15, 17 y 17 bis)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado.
Las tres redacciones que el fichero fijado contiene en el cuerpo son las vigentes: los apartados 1 y
2 del art. 15 se deben al art. único.8 de la Ley 10/2023, de 12 de abril, y el apartado 5 al art.
único.19 de la Ley 13/2023, de 15 de diciembre, con efectos para los períodos impositivos que se
inicien a partir del 1 de enero de 2023; el art. 17 al art. único.21 de la misma Ley 13/2023; y el
art. 17 bis lo añade el art. único.4 de la Ley 4/2024, de 20 de noviembre, aplicable a los períodos
impositivos que se inicien a partir del 1 de enero de 2024. `sources/README.md` no registra
redacción posterior de ninguno de los tres en el fichero fijado.

Los tres *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-15`, huella
`79518c5ac9c455c9e40a5eb330f4a2eabb217762a3d412b8ff3635ae10e82615`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration structure MadridEntityInvestment:
  data investment_amount content money
  data university_or_research_entity content boolean
  data requirements_met content boolean

declaration scope MadridNewEntityInvestmentDeduction:
  # Art. 15: 40 % de las cantidades invertidas (50 % cuando la sociedad la
  # crean o participan universidades o centros de investigación), con los
  # límites de 9.279 euros y 12.372,00 euros anuales.
  input investments content list of MadridEntityInvestment
  internal amount_per_investment content list of decimal
  output new_entity_investment_deduction content money

declaration scope MadridMabInvestmentDeduction:
  # Art. 17: 20 % de las cantidades invertidas, con un máximo de 10.310 euros.
  input investment_amount content money
  input requirements_met content boolean
  internal deduction_amount content decimal
  output mab_investment_deduction content money

declaration scope MadridNewResidentInvestmentDeduction:
  # Art. 17 bis: 20 % del valor de adquisición de los elementos patrimoniales;
  # el precepto no fija máximo y el art. 17 bis.5 la declara incompatible con
  # las deducciones de los arts. 15 y 17 para las mismas inversiones.
  input acquisition_value content money
  input requirements_met content boolean
  input articles_15_and_17_deductions_applied content boolean
  internal deduction_amount content decimal
  output new_resident_investment_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Cada tipo del art. 15 se compone por inversión en `decimal` y se convierte a `money` una sola
   vez.** «El 40 por ciento de las cantidades invertidas durante el ejercicio» (apartado 1) y «el 50
   por 100 de las cantidades invertidas» (apartados 4 y 5) son un producto de porcentaje por importe,
   y el interno congelado `amount_per_investment` lo lleva en `decimal`, sin redondear: la conversión
   a `money` se hace al cerrar el grupo. Nunca se encadenan dos productos sobre `money` (ADR 003
   §3.c.1 y §3.d.1).
2. **Los tipos de inversión del art. 15 tienen límites «distintos e independientes», y así se
   aplican.** El Manual práctico de Renta 2025 de la AEAT, epígrafe «Por inversión en la adquisición
   de acciones y participaciones sociales de nuevas entidades o de reciente creación», advierte:
   «téngase en cuenta que la deducción se aplica por tres tipos de inversiones diferentes, para cada
   una de las cuales se establece un límite distinto e independiente». La lectura contraria —un solo
   tope anual sobre la suma de todos los tipos— dejaría sin efecto el segundo y el tercer límite del
   precepto. Con la spec congelada, que tiene un único booleano, los dos supuestos del 50 por 100
   —universidades o centros de investigación (apartado 4) y sociedades anónimas laborales, sociedades
   de responsabilidad limitada laborales y sociedades cooperativas (apartado 5)— comparten porcentaje
   y tope, de modo que el *scope* separa dos grupos: el del 40 por 100, acotado en 9.279,00 euros, y
   el del 50 por 100, acotado en 12.372,00 euros, y la deducción es la suma de los dos importes ya
   acotados. Los tests `Test_W2M15_Art15_Independent_Limits_Of_Both_Types` y
   `Test_W2M15_Art15_Single_Rounding_Of_The_Group` fijan la lectura.
3. **`university_or_research_entity` marca el régimen del 50 por 100 de los apartados 4 y 5.** El
   nombre lo fija la spec congelada y solo menciona el supuesto de universidades y centros de
   investigación, pero el apartado 5 remite al «porcentaje y límite establecidos en el apartado 4»
   para las sociedades anónimas laborales, las sociedades de responsabilidad limitada laborales y las
   sociedades cooperativas, y el Manual lo escribe igual («El 50 por 100 de las cantidades invertidas
   … El límite de la deducción aplicable es de 12.372 euros.»). Como el contrato no distingue los dos
   supuestos y la cifra es la misma, el llamador pone `true` en los dos; ver la duda 1 del cierre.
4. **`requirements_met` acredita el apartado 3, y el límite de participación del 40 por 100 llega
   resuelto.** El apartado 3 exige que la participación adquirida, computada con la del cónyuge y la
   de los parientes hasta el tercer grado, no llegue a superar el 40 por 100 del capital ni de los
   derechos de voto, que se mantenga un mínimo de tres años y que la entidad tenga el domicilio social
   y fiscal en la Comunidad de Madrid, desarrolle una actividad económica y cumpla la plantilla media
   aplicable. La `catala-metadata` congelada recibe un booleano por inversión y ningún dato de capital
   ni de plantilla, así que el cómputo es contrato del llamador y se documenta como precondición
   (ADR 003 §4.4 y §4.2): el *scope* no lo reconstruye ni lo sustituye por una cifra propia.
5. **Los dos topes del art. 15 recaen sobre la deducción, no sobre las cantidades invertidas.** «El
   límite de deducción aplicable será de 9.279 euros anuales» (apartado 2) y «con un límite de
   12.372,00 euros» (apartado 4) acompañan al importe que se deduce; el Manual dice «El límite de la
   deducción es de 12.372 euros». Se aplican con `Money.min` sobre el importe ya compuesto (ADR 003
   §3.b), no recortando la base de la deducción, que convertiría el tope en un porcentaje distinto.
6. **Un solo redondeo por grupo del art. 15.** Dos inversiones de un céntimo en el tipo general suman
   en `decimal` 0,008 y dan un céntimo de deducción; redondear cada inversión por separado daría cero
   y se apartaría de la cifra de la AEAT (ADR 003 §3.d.1). El tope se aplica después, sobre el importe
   ya redondeado, porque es un límite legal en `money`.
7. **La lista vacía del art. 15 da `$0.00` sin regla aparte.** `Decimal.sum` de una lista vacía es
   cero, así que ni «ninguna inversión» ni «ninguna inversión con los requisitos acreditados»
   necesitan un supuesto propio; es la clase de entrada `empty_and_singleton_list` del ticket, probada
   con `[]` y con listas de un solo elemento.
8. **Ninguna de las tres deducciones puede ser negativa.** Una deducción en cuota es una minoración y
   su importe nunca es negativo: si una cantidad invertida o un valor de adquisición
   fuera de dominio diera un resultado negativo, la salida se acota con
   `Money.max of $0, (…)` (ADR 003 §4.1). El acotado no es una corrección del dato del llamador
   (ADR 003 §4.4), sino la garantía de que la minoración no cambia de signo.
9. **El art. 15 no lleva excepción porque el precepto no declara ninguna incompatibilidad.** Las de
   los arts. 17.4 y 17 bis.5 se resuelven en los *scope* de esos artículos y en el llamador (decisiones
   11 y 13); el *scope* del art. 15 no recibe ningún booleano de selección y no inventa una prelación
   que el texto no fija.
10. **El art. 17 aplica el 20 por 100 en `decimal` y su tope sobre la deducción.** «Con un máximo de
    10.310 euros de deducción» (apartado 1) y el Manual, «El límite máximo de la deducción es de
    10.310 euros», sitúan el tope en el importe deducible; la conversión a `money` es única y el
    `Money.min` se aplica después (ADR 003 §3.b, §3.c.1 y §3.d.1).
11. **El art. 17.4 no llega como dato y por eso no se modela dentro del *scope*.** La deducción por
    inversiones en entidades del Mercado Alternativo Bursátil es incompatible «para las mismas
    inversiones» con la del art. 15, pero la `catala-metadata` congelada del art. 17 solo recibe
    `investment_amount` y `requirements_met`: el contribuyente elige y el *scope* no puede negar una
    deducción por un dato que no recibe. `requirements_met` se documenta como el booleano que el
    llamador pone en `false` cuando ya aplicó la deducción del art. 15 sobre la misma inversión, para
    que la incompatibilidad no se pierda; ver la duda 2 del cierre.
12. **El art. 17.2 y el 17.3 llegan resueltos en `requirements_met`.** El mantenimiento de dos años,
    la participación no superior al 10 por 100 del capital social —que además tiene que cumplirse
    durante todo el plazo de mantenimiento (apartado 3)—, el domicilio social y fiscal en la Comunidad
    de Madrid y la actividad no patrimonial son datos que `sources/` no contiene: el 10 por 100 es
    contrato del llamador (ADR 003 §4.4) y el *scope* no lo recalcula porque la spec congelada no
    recibe el porcentaje de participación.
13. **El art. 17 bis.5 se modela con `label` y `exception` encadenadas, nunca con una condición
    negativa.** El orden de prelación es el del texto: la regla general «sin los requisitos del
    precepto no hay deducción» ($0), la excepción del supuesto con derecho —los requisitos de los
    apartados 2 a 4 acreditados en `requirements_met`— y, sobre ella, la del apartado 5: si el
    contribuyente aplica las deducciones de los arts. 15 y 17 sobre las mismas inversiones
    (`articles_15_and_17_deductions_applied`), la del art. 17 bis no procede. La incompatibilidad va la
    última porque en Catala 1.3.2 la excepción más específica prevalece y es el apartado 5 el que
    excluye la deducción cuando concurre el supuesto con derecho; el test
    `Test_W2M15_Art17bis_Incompatible_With_Articles_15_And_17` lo fija (AGENTS.md §1.2 y ADR 003 §4.3).
14. **El art. 17 bis no tiene máximo y no se le añade uno.** El precepto concede «el 20 por ciento del
    valor de adquisición» sin tope, y el Manual de Renta 2025 tampoco publica ninguno: no se inventa
    una cifra que la norma no fija (ADR 003 §4.2). El valor de adquisición incluye «los gastos y
    tributos inherentes a la adquisición, excluidos los intereses», de modo que llega ya formado y el
    *scope* no recompone la base ni separa conceptos que el texto no cuantifica.
15. **La insuficiencia de cuota íntegra y el período de mantenimiento del art. 17 bis son del
    integrador.** El apartado 3 permite aplicar la deducción en el ejercicio de la inversión y en los
    cinco siguientes «en caso de insuficiencia de cuota íntegra», y el apartado 4 pierde la deducción
    si se incumple el mantenimiento o se pierde la residencia. El *scope* devuelve el importe de la
    deducción, no el aplicable a la cuota líquida: el reparto plurianual y el tope de la cuota lo
    resuelven `Madrid_regional_settlement` y el llamador, y el módulo lo documenta como precondición
    (ADR 003 §4.4).
16. **El módulo no divide por nada.** Los tres porcentajes son productos sobre `decimal` y ningún
    `scope` calcula un cociente, así que no hay denominador que blindar con `Integer.max of (…, 1)`
    (ADR 003 §4.4) y no hay reparto mensual ni prorrateo que modelar.
17. **Ninguna regla general lleva condiciones negativas para evitar un `Conflict`** (AGENTS.md §1.2).
    El único `not` del módulo está dentro del filtro que reparte las inversiones entre los dos tipos y
    límites del art. 15 (decisión 2): no excluye un supuesto regulado ni convive con dos excepciones
    hermanas sobre la misma salida.

## Artículo 15. Deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación.

1\. Los contribuyentes podrán aplicar una deducción del 40 por ciento de las cantidades invertidas durante el ejercicio en la adquisición de acciones y participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles que revistan la forma de sociedad anónima y sociedad de responsabilidad limitada.

2\. El límite de deducción aplicable será de 9.279 euros anuales.

3\. Para la aplicación de la deducción deberán cumplirse los siguientes requisitos:

a) Que, como consecuencia de la participación adquirida por el contribuyente, computada junto con la que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de parentesco, en línea recta o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no se llegue a poseer durante ningún día del año natural más del 40 por 100 del total del capital social de la entidad o de sus derechos de voto.

b) Que dicha participación se mantenga un mínimo de tres años.

c) Que la entidad de la que se adquieran las acciones o participaciones cumpla los siguientes requisitos:

1.º Que tenga su domicilio social y fiscal en la Comunidad de Madrid.

2.º Que desarrolle una actividad económica. A estos efectos no se considerará que desarrolla una actividad económica cuando tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4.ocho.dos.a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

3.º Que, para el caso en que la inversión efectuada corresponda a la constitución de la entidad, desde el primer ejercicio fiscal esta cuente, al menos, con una persona contratada con contrato laboral y a jornada completa y dada de alta en el Régimen General de la Seguridad Social.

4.º Que, para el caso en que la inversión efectuada corresponda a una ampliación de capital de la entidad, dicha entidad hubiera sido constituida dentro de los tres años anteriores a la ampliación de capital y que la plantilla media de la entidad durante los dos ejercicios fiscales posteriores al de la ampliación se incremente respecto de la plantilla media que tuviera en los doce meses anteriores al menos en una persona con los requisitos anteriores, y dicho incremento se mantenga durante al menos otros veinticuatro meses. Para el cálculo de la plantilla media total de la entidad y de su incremento se tomarán las personas empleadas en los términos que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación a la jornada completa.

4\. La deducción contenida en este artículo será del 50 por 100 de las cantidades invertidas, con un límite de 12.372,00 euros, en el caso de sociedades creadas o participadas por universidades o centros de investigación.

5\. La deducción contenida en este artículo también será aplicable, en el porcentaje y límite establecidos en el apartado 4 y cumpliendo los requisitos establecidos en el apartado 3, excepto el contenido en el párrafo 3.º de dicho apartado, por las cantidades invertidas en el ejercicio en la adquisición de acciones, participaciones y aportaciones sociales como consecuencia de acuerdos de constitución o de ampliación de capital de sociedades anónimas laborales, sociedades de responsabilidad limitada laborales y sociedades cooperativas.

El precepto tiene dos regímenes de cuantía —40 por 100 con el tope de 9.279,00 euros del apartado 2
y 50 por 100 con el de 12.372,00 euros de los apartados 4 y 5— y el Manual de la AEAT los declara
independientes (decisión 2). El *scope* compone el tipo general en `amount_per_investment` (decisión
1), lo acota con el tope del apartado 2, acota por separado el tipo del 50 por 100 con el de los
apartados 4 y 5 (decisiones 3 y 5), suma los dos importes ya redondeados (decisión 6) y acota el
resultado en `$0` (decisión 8). Los requisitos del apartado 3 y el límite de participación del 40 por
100 llegan resueltos por inversión (decisión 4), y una lista vacía da `$0.00` (decisión 7).

```catala
scope MadridNewEntityInvestmentDeduction:
  # Art. 15.1: «una deducción del 40 por ciento de las cantidades invertidas durante el ejercicio»
  # por el tipo general. La composición se lleva en `decimal` —porcentaje por importe, sin
  # redondear— para que el grupo se convierta a `money` una sola vez (ADR 003 §3.c.1 y §3.d.1). El
  # filtro reparte las inversiones entre los dos tipos y límites del precepto (decisión 2) y no
  # excluye ningún supuesto regulado: no hay `Conflict` que silenciar (AGENTS.md §1.2).
  # El importe de cada inversión se acota en `0.00` —una inversión negativa está fuera de contrato—
  # antes de multiplicarlo por el porcentaje y de sumarlo con las demás (ADR 003 §4.1 y §4.4).
  definition amount_per_investment equals
    map each investment among
      (list of investment among investments such that
         investment.requirements_met and not investment.university_or_research_entity) to
      (Decimal.max of (decimal of investment.investment_amount), 0.00) * 40%

  # Art. 15.1 a 15.5: la deducción es la suma de los dos tipos que el precepto dota de límite
  # propio. El del 40 por 100 se acota en 9.279,00 euros («El límite de deducción aplicable será de
  # 9.279 euros anuales», apartado 2) y el del 50 por 100 en 12.372,00 euros (apartados 4 y 5). Los
  # dos topes se aplican con `Money.min` sobre el importe ya compuesto (ADR 003 §3.b) y el total se
  # acota en `$0` porque una deducción en cuota nunca es negativa (ADR 003 §4.1). El Manual de Renta
  # 2025 fija que los límites de los tres tipos de inversiones son «distintos e independientes»
  # (decisión 2). Una lista vacía —ninguna inversión, o ninguna con los requisitos del apartado 3
  # acreditados— da `$0.00` sin regla aparte, porque `Decimal.sum` de una lista vacía es cero
  # (decisión 7). Los dos `Money.min` van entre paréntesis por la precedencia de
  # `docs/CATALA_1X_SPEC.md` §6.
  label new_entity_investment_deduction_art_15
  definition new_entity_investment_deduction equals
    let general_basket equals
          Money.max of $0,
            (Money.min of ($1.00 * (Decimal.sum of amount_per_investment)), $9,279.00) in
    let research_basket equals
          Money.max of $0,
            (Money.min of (
               $1.00
               * (Decimal.sum of (map each investment among
                    (list of investment among investments such that
                       investment.requirements_met
                       and investment.university_or_research_entity) to
                    (Decimal.max of (decimal of investment.investment_amount), 0.00) * 50%)),
               $12,372.00)) in
    Money.max of $0, (general_basket + research_basket)
```

## Artículo 17. Deducción por inversiones realizadas en entidades cotizadas en el Mercado Alternativo Bursátil.

1\. Los contribuyentes podrán deducir de la cuota íntegra autonómica el 20 por 100 de las cantidades invertidas en la adquisición de acciones correspondientes a procesos de ampliación de capital o de oferta pública de valores, en ambos casos a través del segmento de empresas en expansión del Mercado Alternativo Bursátil aprobado por Acuerdo del Consejo de Ministros del 30 de diciembre de 2005, con un máximo de 10.310 euros de deducción.

2\. Para poder aplicar la deducción será necesario que se cumplan los siguientes requisitos:

a) Que las acciones o participaciones adquiridas se mantengan al menos durante dos años.

b) Que la participación en la entidad a la que correspondan las acciones o participaciones no sea superior al 10 por 100 del capital social.

c) La sociedad en que se produzca la inversión debe tener el domicilio social y fiscal en la Comunidad de Madrid, y no debe tener como actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con los requisitos establecidos en el artículo 4.ocho.dos.a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

3\. Los requisitos indicados en los apartados b) y c) anteriores deberán cumplirse durante todo el plazo de mantenimiento indicado en el apartado a).

4\. La deducción contenida en este artículo resultará incompatible, para las mismas inversiones, con la deducción establecida en el artículo 15 de esta ley.

El apartado 1 describe una sola operación —el 20 por 100 de las cantidades invertidas, con el tope de
10.310 euros de deducción— que el *scope* compone en `decimal` y acota una vez (decisión 10). Los
requisitos de los apartados a) a c) y el mantenimiento del apartado 3 llegan resueltos en
`requirements_met`, con el 10 por 100 de participación como precondición del llamador (decisión 12);
la incompatibilidad del apartado 4 no viaja en la spec congelada y se documenta como contrato del
llamador (decisión 11).

```catala
scope MadridMabInvestmentDeduction:
  # Art. 17.1: «el 20 por 100 de las cantidades invertidas en la adquisición de acciones». El
  # porcentaje se aplica en `decimal` y la conversión a `money` se hace una sola vez en la
  # consecuencia (ADR 003 §3.a, §3.c.1 y §3.d.1).
  definition deduction_amount equals
    decimal of investment_amount * 20%

  # Art. 17.2 y 17.3: sin los requisitos del precepto no hay deducción.
  label no_right_to_mab_investment_deduction_art_17
  definition mab_investment_deduction equals $0

  # Art. 17.1: «con un máximo de 10.310 euros de deducción»; el Manual de Renta 2025 lo escribe «El
  # límite máximo de la deducción es de 10.310 euros», así que el tope recae sobre el importe
  # deducible (decisión 10) y se aplica con `Money.min` sobre él ya compuesto (ADR 003 §3.b). La
  # salida se acota en `$0` porque una deducción en cuota nunca es negativa (ADR 003 §4.1).
  label mab_investment_deduction_art_17_1
  exception no_right_to_mab_investment_deduction_art_17
  definition mab_investment_deduction
  under condition requirements_met
  consequence equals
    Money.max of $0, (Money.min of ($1.00 * deduction_amount), $10,310.00)
```

## Artículo 17 bis. Deducción por inversiones de nuevos contribuyentes procedentes del extranjero.

1\. Las personas físicas no residentes en España que se conviertan en contribuyentes del Impuesto sobre la Renta de las Personas Físicas en la Comunidad de Madrid, podrán aplicar una deducción del 20 por ciento del valor de adquisición, incluyendo los gastos y tributos inherentes a la adquisición, excluidos los intereses, que hubieran sido satisfechos por el adquirente, de los siguientes elementos patrimoniales:

a) Valores representativos de la cesión a terceros de capitales propios, negociados o no, en mercados organizados.

b) Valores representativos de la participación en fondos propios de cualquier tipo de entidad, negociados o no, en mercados organizados.

2\. Para la aplicación de la presente deducción será necesario que se cumplan los siguientes requisitos:

a) En el caso de inversión en valores representativos de la participación en fondos propios de cualquier tipo de entidad, no negociados en mercados organizados, la entidad no podrá estar constituida ni domiciliada en un paraíso fiscal y la participación directa o indirecta del contribuyente, junto con la que posean en la misma entidad su cónyuge o cualquier persona unida al contribuyente por parentesco, en línea recta o colateral, por consanguinidad o afinidad, hasta el segundo grado incluido, no puede ser, durante ningún día de los años naturales de mantenimiento de la participación, superior al 40 por ciento del capital social de la entidad o de sus derechos de voto, no pudiendo el contribuyente en ningún caso llevar a cabo funciones ejecutivas ni de dirección ni mantener una relación laboral en la entidad objeto de la inversión.

b) La inversión debe ser realizada en el propio ejercicio de la adquisición de la residencia fiscal en la Comunidad de Madrid, conforme a la normativa del Impuesto sobre la Renta de las Personas Físicas, o en el ejercicio siguiente. En el caso de inversión en valores representativos de la cesión a terceros de capitales propios emitidos por entidades españolas y de valores representativos de la participación en fondos propios de entidades españolas, la inversión también podrá realizarse en el ejercicio anterior al de la adquisición de la citada residencia.

El contribuyente deberá mantener la inversión adquirida durante un plazo de seis años, siendo válidas las transmisiones onerosas de los elementos patrimoniales adquiridos con reinversión total del importe obtenido con la trasmisión, en el plazo de un mes desde las mismas, en cualquiera de los elementos patrimoniales mencionados en el apartado 1 de este artículo.

Cuando la inversión inicial haya concurrido en el ejercicio anterior al de la adquisición de la residencia fiscal, teniendo por objeto entidades de nacionalidad española, se deberá mantener la inversión realizada hasta que adquiera dicha residencia, pudiendo reinvertir, en los activos y con los requisitos señalados en este artículo, a partir del ejercicio de adquisición de la residencia.

c) Que el contribuyente no haya sido residente en España durante los cinco años anteriores al cambio de residencia a territorio de la Comunidad de Madrid.

3\. La deducción podrá ser aplicada en el ejercicio en el que se produzca la inversión y en los cinco ejercicios siguientes inmediatos y sucesivos en caso de insuficiencia de cuota íntegra. En caso de concurrir con otras deducciones autonómicas, esta deducción se aplicará con posterioridad al resto de deducciones a las que tenga derecho el contribuyente.

En el caso de que la inversión se haya realizado en el ejercicio anterior al de la adquisición de la condición de contribuyente del Impuesto sobre la Renta de las Personas Físicas en la Comunidad de Madrid, para los bienes respecto de los cuales se prevé esta posibilidad en el apartado 2.b), la deducción podrá ser aplicada en el ejercicio en el que se adquiera la citada residencia fiscal o en los cinco ejercicios siguientes inmediatos y sucesivos, en caso de insuficiencia de cuota íntegra.

4\. Esta deducción podrá ser de aplicación a todas aquellas personas que se conviertan en contribuyentes del Impuesto sobre la Renta de las Personas Físicas en la Comunidad de Madrid a partir del 1 de enero de 2024 aun cuando las inversiones se hayan realizado durante el ejercicio anterior, en los supuestos recogidos en el apartado 2.b).

Además, el contribuyente deberá mantener la condición de tal en el Impuesto sobre la Renta de las Personas Físicas en la Comunidad de Madrid hasta el último ejercicio del periodo de mantenimiento de la inversión.

La pérdida de la residencia en la Comunidad de Madrid en el período de obligación de mantenimiento de la inversión o el incumplimiento de la obligación de mantenimiento de la inversión realizada, incluyendo el supuesto de transmisión sin reinversión total, originarán la pérdida de la deducción aplicada.

5\. La deducción contenida en este artículo resultará incompatible, para las mismas inversiones, con las deducciones establecidas en los artículos 15 y 17.

El apartado 1 concede el 20 por 100 del valor de adquisición sin máximo (decisión 14) y los requisitos
de los apartados 2 a 4 llegan acreditados en `requirements_met` (decisiones 12 y 15). La
incompatibilidad del apartado 5 se resuelve con una excepción encadenada sobre la regla del supuesto
con derecho y no con una condición negativa en la regla general (decisión 13).

```catala
scope MadridNewResidentInvestmentDeduction:
  # Art. 17 bis.1: «una deducción del 20 por ciento del valor de adquisición». El porcentaje se
  # aplica en `decimal` sobre el valor que llega formado —con los gastos y tributos inherentes y sin
  # los intereses— y la conversión a `money` es única (ADR 003 §3.c.1 y §3.d.1).
  definition deduction_amount equals
    decimal of acquisition_value * 20%

  # Art. 17 bis.2 a 17 bis.4: sin los requisitos del precepto no hay deducción.
  label no_right_to_new_resident_investment_deduction_art_17_bis
  definition new_resident_investment_deduction equals $0

  # Art. 17 bis.1: el precepto no fija ningún máximo y el Manual de Renta 2025 tampoco publica uno,
  # así que no se añade un tope que el texto no tiene (ADR 003 §4.2: prohibido inventar cifras). La
  # salida se acota en `$0` porque una deducción en cuota nunca es negativa (ADR 003 §4.1).
  label new_resident_investment_deduction_art_17_bis
  exception no_right_to_new_resident_investment_deduction_art_17_bis
  definition new_resident_investment_deduction
  under condition requirements_met
  consequence equals
    Money.max of $0, ($1.00 * deduction_amount)

  # Art. 17 bis.5: «La deducción contenida en este artículo resultará incompatible, para las mismas
  # inversiones, con las deducciones establecidas en los artículos 15 y 17». El contribuyente elige:
  # si ya aplicó la del art. 15 o la del art. 17 sobre las mismas inversiones, la del art. 17 bis no
  # procede aunque cumpla los requisitos del apartado 2, así que la incompatibilidad es la última
  # excepción de la cadena y prevalece sobre el supuesto con derecho. `label` propio, sin condición
  # negativa en la regla general (AGENTS.md §1.2; ADR 003 §4.3).
  label new_resident_investment_deduction_precluded_by_articles_15_and_17_art_17_bis_5
  exception new_resident_investment_deduction_art_17_bis
  definition new_resident_investment_deduction
  under condition articles_15_and_17_deductions_applied
  consequence equals $0
```
