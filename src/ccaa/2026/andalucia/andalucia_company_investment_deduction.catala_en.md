> Module Andalucia_company_investment_deduction
> Using Fiscal_types

# Ley 5/2021 (Andalucía) — Artículo 20. Deducción autonómica por inversión en la adquisición de acciones y participaciones sociales como consecuencia de acuerdos de constitución de sociedades o ampliación de capital en determinadas sociedades mercantiles.

Deducción de la cuota íntegra autonómica andaluza por el dinero que el contribuyente invierte en el
ejercicio al suscribir acciones o participaciones sociales en la constitución de una sociedad o en
una ampliación de su capital. El precepto tiene cuatro apartados: el primero fija el 20 por ciento y
las formas sociales admitidas, el segundo un tope de 4.000 euros anuales, el tercero cinco requisitos
y el cuarto un 50 por ciento con un tope propio de 12.000 euros para las sociedades creadas o
participadas por universidades o centros de investigación.

Texto literal copiado sin modificar de `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (norma
`CCAA_ANDALUCIA` del `sources/MANIFEST.json`, commit `feeb17585f1e3df312b83aae43ad8f81ce6f41f2`,
SHA-256 `dc52bd9a0cea483fe84f9c78c4b146be5370a84d4c6398db0dd98f5bec6097de`, líneas 401 a 429). El
artículo no lleva nota de consolidación: el texto fijado es el original de la Ley 5/2021 y no
contiene redacción con efectos 1 de enero de 2027 (AGENTS.md §5.10).

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Dos bases y dos topes independientes (ADR 005 §1).** El apartado 2 limita la deducción general
   en 4.000 euros anuales y el apartado 4 da al supuesto de las sociedades creadas o participadas por
   universidades o centros de investigación su propio 50 por ciento «con un límite de 12.000 euros».
   El Manual práctico de Renta 2025, «Por inversión en la adquisición de acciones y participaciones
   sociales» (AEAT), confirma que «el límite incrementado de 12.000 euros es independiente del límite
   general de 4.000 euros establecido para el resto de las inversiones que originan el derecho a la
   deducción». Por eso el contrato recibe dos bases separadas y la salida es
   `min(20 % × base general; 4.000) + min(50 % × base universitaria; 12.000)`. Caso de control:
   30.000,00 euros de inversión general y 30.000,00 en una sociedad participada por una universidad
   dan 4.000,00 + 12.000,00 = 16.000,00 euros y no 12.000,00, que es lo que daría un tope único.
2. **Un solo redondeo en toda la cadena (AGENTS.md §5.4 y ADR 003 §3.c.1 y §3.d.1).** Cada sumando se
   compone en `decimal` —el porcentaje por la base, con su tope con `Decimal.min` sobre esa misma
   cadena— y la conversión a `money` es única, con `$1.00 * (…)` sobre la suma. Convertir cada sumando
   a `money` antes de sumar redondearía dos veces: con una base general de 1.000,03 euros y una base
   universitaria de 30,01 el resultado es 215,01 euros con un solo redondeo, frente a 215,02 si se
   redondean los dos sumandos por separado.
3. **Los topes son importes legales enteros y no se comparan con nada.** 4.000 y 12.000 euros no
   tienen fracción de céntimo, así que entran como `4000.0` y `12000.0` con `Decimal.min` sobre la
   misma cadena exacta y no hace falta redondear el producto antes de acotarlo (ADR 003 §3.b y
   §3.c.3).
4. **La deducción nunca es negativa (ADR 003 §4.1).** Una base negativa entregada por el llamador no
   puede producir una deducción negativa: el importe se acota con `Money.max of $0, (…)` **después**
   de la suma, que es donde el ADR 005 §1 cierra la cadena, y no sumando a la base de la otra
   sociedad.
5. **`requirements_met` son los hechos acreditados del apartado 3 (ADR 003 §4.2 y §4.4).** Las letras
   a) a e) —participación no superior al 40 por ciento del capital social o de los derechos de voto
   «durante ningún día del año natural», mantenimiento de la participación «un mínimo de tres años»,
   ausencia de funciones ejecutivas o de dirección y de relación laboral, escritura pública y domicilio
   social y fiscal en Andalucía con actividad económica y la plantilla exigida— no se reconstruyen en
   el módulo: llegan como un booleano del llamador. El 40 por ciento y los tres años no son umbrales
   que este `scope` compare, porque el contrato congelado no recibe el porcentaje poseído ni las
   fechas de adquisición y de mantenimiento. El apartado 4 somete la sociedad universitaria a «los
   mismos requisitos de los apartados anteriores», así que el hecho cubre las dos bases.
6. **El derecho es una sola regla, sin prelación entre letras (AGENTS.md §1.2 y ADR 003 §4.3).** La
   regla general del `scope` es `$0` y el derecho al importe entra como única `exception` con la
   condición positiva `requirements_met`: el texto no ordena las letras del apartado 3, de modo que se
   exigen todas a la vez y ninguna condición negativa silencia un `Conflict`.
7. **La forma social y el origen de la inversión son precondiciones del llamador (ADR 003 §4.4).** El
   apartado 1 alcanza solo a las sociedades anónimas, anónimas laborales, de responsabilidad limitada,
   limitadas laborales y cooperativas, y solo a las acciones o participaciones adquiridas «como
   consecuencia de acuerdos de constitución de sociedades o de ampliación de capital». El contrato
   congelado no recibe esas condiciones como entradas y el módulo no inventa ninguna: el llamador solo
   aporta a `general_investment_base` y a `university_or_research_center_investment_base` las
   cantidades que ya cumplen el supuesto. Por la misma razón las bases llegan acotadas al ejercicio
   —«cantidades invertidas durante el ejercicio»— y el módulo no recibe fechas de suscripción.
8. **No hay reparto entre declarantes ni incompatibilidades.** El artículo no prorratea la deducción ni
   la declara incompatible con otra; los dos topes son del contribuyente que realiza la inversión. La
   aplicación a la cuota líquida autonómica, la suma con las demás deducciones y su límite son del
   ticket de cierre `W2-AN-12` (`Andalucia_tax_liability`) y no de este módulo.
9. **La justificación documental del art. 60 no se modela.** Es un deber de acreditación, no una
   magnitud de la deducción, y el ticket solo fija el art. 20.

## El `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/andalucia.json`, huella
`221a885905d3daff382ff2c0a85934c4a0ddb15dc421e12b54803d702584f5a4`). No se modifica sin pasar por el
Planner.

```catala-metadata
declaration scope AndaluciaCompanyInvestmentDeduction:
  # Art. 20.1: «una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las
  # personas físicas del 20% de las cantidades invertidas durante el ejercicio en la adquisición
  # de acciones o participaciones sociales como consecuencia de acuerdos de constitución de
  # sociedades o de ampliación de capital», en sociedades anónimas, anónimas laborales, de
  # responsabilidad limitada, limitadas laborales o cooperativas.
  # Art. 20.2: «En todo caso, el límite de deducción aplicable será de 4.000 euros anuales».
  input general_investment_base content money
  # Art. 20.4: «La deducción prevista en este artículo, con los mismos requisitos de los
  # apartados anteriores, será del 50%, con un límite de 12.000 euros, en el caso de sociedades
  # creadas o participadas por universidades o centros de investigación». El límite de 12.000
  # euros es independiente del de 4.000 euros del apartado 2 (ADR 005 §1).
  input university_or_research_center_investment_base content money
  # Art. 20.3 a) a e): participación no superior al 40 por ciento del capital o de los derechos
  # de voto, mantenimiento de tres años, ausencia de funciones ejecutivas o de dirección,
  # escritura pública y domicilio y actividad económica en Andalucía con la plantilla exigida:
  # hechos acreditados del llamador (ADR 003 §4.2).
  input requirements_met content boolean
  # Los dos sumandos se arrastran en `decimal`, cada uno con su tope, y se convierten a `money`
  # una sola vez en la salida (ADR 003 §3.d.1 y ADR 005 §1).
  internal general_deduction content decimal
  internal university_or_research_center_deduction content decimal
  output company_investment_deduction content money
```

## Artículo 20. Deducción autonómica por inversión en la adquisición de acciones y participaciones sociales como consecuencia de acuerdos de constitución de sociedades o ampliación de capital en determinadas sociedades mercantiles.

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas del 20% de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital, cuando se trate de sociedades mercantiles que revistan la forma de sociedad anónima, sociedad anónima laboral, sociedad de responsabilidad limitada, sociedad de responsabilidad limitada laboral o sociedad cooperativa.

2\. En todo caso, el límite de deducción aplicable será de 4.000 euros anuales.

3\. Para la aplicación de la deducción deberán cumplirse los siguientes requisitos:

a) Que como consecuencia de la participación adquirida por el contribuyente, computada junto con la que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de parentesco, en línea recta o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no se llegue a poseer durante ningún día del año natural más del 40% del total del capital social de la entidad o de sus derechos de voto.

b) Que dicha participación se mantenga un mínimo de tres años.

c) Que el contribuyente no ejerza funciones ejecutivas ni de dirección ni mantenga una relación laboral con la entidad objeto de la inversión.

d) Que la adquisición se formalice en escritura pública, en la que conste la identidad de los inversores y el importe de la inversión.

e) Que la entidad de la que se adquieran las acciones o participaciones cumpla los siguientes requisitos:

1.º Que tenga su domicilio social y fiscal en la Comunidad Autónoma de Andalucía.

2.º Que desarrolle una actividad económica. A estos efectos no se considerará que desarrolla una actividad económica cuando tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4.Ocho.Dos.a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

3.º Que, para el caso en que la inversión efectuada corresponda a la constitución de la entidad, desde el primer ejercicio fiscal ésta cuente al menos con una persona con contrato laboral a jornada completa, dada de alta en el Régimen correspondiente de la Seguridad Social, y que se mantengan las condiciones del contrato durante al menos veinticuatro meses.

4.º Que, para el caso en que la inversión efectuada corresponda a una ampliación de capital de la entidad, dicha entidad hubiera sido constituida dentro de los tres años anteriores a la ampliación de capital y la plantilla media de la entidad durante los dos ejercicios fiscales posteriores al de la ampliación se incremente respecto de la plantilla media que tuviera en los doce meses anteriores al menos en una persona, con los requisitos del párrafo 3.º anterior, y dicho incremento se mantenga durante al menos otros veinticuatro meses.

Para el cálculo de la plantilla media total de la entidad y de su incremento se computará el número de personas empleadas, en los términos que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación a la jornada completa.

4\. La deducción prevista en este artículo, con los mismos requisitos de los apartados anteriores, será del 50%, con un límite de 12.000 euros, en el caso de sociedades creadas o participadas por universidades o centros de investigación.

## El cálculo

Los dos sumandos del apartado 2 y del apartado 4 se acotan cada uno con su tope sobre la misma cadena
en `decimal` (nota 3), se suman en `decimal` y se convierten a `money` una sola vez (nota 2). El
derecho entero depende del hecho acreditado del apartado 3 (notas 5 y 6): sin él la salida es `$0`.

```catala
scope AndaluciaCompanyInvestmentDeduction:
  # Art. 20.1 y 20.2: «del 20% de las cantidades invertidas durante el ejercicio» con «el límite
  # de deducción aplicable será de 4.000 euros anuales». El 20 % se arrastra en `decimal` y el tope
  # entra con `Decimal.min` sobre esa misma cadena; 4.000 euros no tienen fracción de céntimo, así
  # que la comparación no pierde precisión y no hay redondeo previo del producto (ADR 003 §3.b,
  # §3.c.3 y §3.d.1).
  definition general_deduction equals
    Decimal.min of ((decimal of general_investment_base) * 20%, 4000.0)

  # Art. 20.4: «será del 50%, con un límite de 12.000 euros, en el caso de sociedades creadas o
  # participadas por universidades o centros de investigación». El tope de 12.000 euros es
  # independiente del de 4.000 del apartado 2 (ADR 005 §1), de modo que se aplica a su propia base y
  # no al total de la inversión (nota 1).
  definition university_or_research_center_deduction equals
    Decimal.min of ((decimal of university_or_research_center_investment_base) * 50%, 12000.0)

  # Art. 20.3, primer párrafo: «Para la aplicación de la deducción deberán cumplirse los siguientes
  # requisitos». Los cinco requisitos de las letras a) a e) —incluidos el 40 por ciento del capital o
  # de los derechos de voto «durante ningún día del año natural» y el mantenimiento «un mínimo de
  # tres años»— son hechos acreditados del llamador (nota 5) y el texto no establece prelación entre
  # las letras: sin el hecho no hay deducción, y esa es la regla general del `scope`, con el derecho
  # como única `exception` de condición positiva (nota 6 y AGENTS.md §1.2). El apartado 4 somete la
  # sociedad universitaria a «los mismos requisitos de los apartados anteriores», así que el hecho
  # cubre las dos bases.
  label requirements_of_article_20_3_not_met
  definition company_investment_deduction equals $0

  # Art. 20.1, 20.2 y 20.4: la deducción es la suma de los dos sumandos ya acotados, cada uno
  # compuesto en `decimal` y la suma convertida a `money` una sola vez con `$1.00 * (…)`
  # (AGENTS.md §5.4, ADR 003 §3.c.1 y §3.d.1 y ADR 005 §1). El importe se acota en `$0` después de
  # la suma: una deducción en cuota es una minoración y su importe nunca es negativo (nota 4 y
  # ADR 003 §4.1).
  label company_investment_deduction_rule_art_20
  exception requirements_of_article_20_3_not_met
  definition company_investment_deduction
  under condition requirements_met
  consequence equals
    Money.max of $0, ($1.00 * (general_deduction + university_or_research_center_deduction))
```
