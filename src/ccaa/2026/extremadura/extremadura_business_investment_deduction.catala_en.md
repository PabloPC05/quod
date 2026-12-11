> Module Extremadura_business_investment_deduction

# W2-EX-08 — Deducción por inversión en la adquisición de acciones y participaciones sociales

Deducción de la cuota íntegra autonómica extremeña por las cantidades invertidas en el ejercicio en
la adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución
de sociedades o de ampliación de capital en sociedades mercantiles. El art. 11.1 fija el 20 por
ciento de las cantidades invertidas y un límite de 4.000 euros anuales; el art. 11.2 enumera los
requisitos (participación no superior al 40 por ciento del capital o de los derechos de voto,
mantenimiento de las participaciones tres años sin funciones ejecutivas ni de dirección, domicilio
social y fiscal y actividad económica en Extremadura con la plantilla exigida y escritura pública);
y el art. 11.3 regula la pérdida del beneficio si se incumplen.

Texto literal copiado sin modificar de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (norma
`CCAA_EXTREMADURA` del `sources/MANIFEST.json`, commit `63d32a0bcea7b274aeb235759cbe7879c99d2eb1`),
líneas 451 a 477. No lleva nota de redacción con efectos 1 de enero de 2027 (AGENTS.md §5.10).

Decisiones de modelado:

1. **Un solo producto con un solo redondeo (ADR 003 §3.d.1).** La deducción es el 20 por ciento de
   las cantidades invertidas, acotada en 4.000 euros anuales. El producto se compone en `decimal`
   —el coeficiente `20%` por la base— y se convierte a `money` una sola vez al final; el tope legal
   de 4.000 euros, que es un importe entero sin fracción de céntimo, se compara en la misma cadena
   decimal antes de la conversión. No hay dos productos ni dos redondeos encadenados.
2. **El tope de 4.000 euros es del contribuyente y del ejercicio.** El párrafo segundo del art. 11.1
   lo formula como «el límite de deducción aplicable será de 4.000 euros anuales», sin reparto entre
   declarantes; el art. 11 no prevé prorrateo ni incompatibilidad con otra deducción.
3. **Los requisitos del art. 11.2 son hechos acreditados del llamador (ADR 003 §4.2 y §4.4).** El
   40 por ciento del capital o de los derechos de voto «durante ningún día del año natural», el
   mantenimiento «durante un período mínimo de tres años», la ausencia de funciones ejecutivas o de
   dirección, el domicilio y la actividad económica en Extremadura con la plantilla mínima, la
   escritura pública y la forma social del art. 11.1 no se reconstruyen en el módulo: el contrato
   congelado no recibe el porcentaje poseído ni las fechas y los aporta como el booleano
   `requirements_met`. Las cantidades llegan ya limitadas al ejercicio —«cantidades invertidas
   durante el ejercicio»— y, por la misma razón, el módulo no recibe fechas de suscripción.
4. **Regla general `$0` y derecho como única `exception` (AGENTS.md §1.2).** «Para la aplicación de
   la deducción deberán cumplirse los siguientes requisitos»: sin el hecho acreditado no hay
   deducción, y el texto no ordena las letras del apartado 2, de modo que se exigen todas a la vez.
   No hay condición negativa que silencie ningún `Conflict`.
5. **Suelo en `$0` (ADR 003 §4.1).** Una cantidad invertida negativa, fuera de dominio del
   llamador, no puede producir una deducción negativa: el importe se acota en `$0` después de la
   conversión, y una deducción en cuota es siempre una minoración no negativa.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/extremadura.json`, huella
`758a807661a23615cbc567566e4ec492994774c800d1de2686fb61205ba8fed2`). No se modifica sin pasar por el
Planner.

```catala-metadata
declaration scope ExtremaduraCompanyInvestmentDeduction:
  # Art. 11.1: 20 % de las cantidades invertidas en el ejercicio en la adquisición de acciones o
  # participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de
  # ampliación de capital. Párrafo segundo: el límite de deducción aplicable será de 4.000 euros
  # anuales.
  input investment_amounts content money
  # Art. 11.2 a) a d): participación no superior al 40 % del capital o de los derechos de voto,
  # mantenimiento durante tres años sin funciones ejecutivas ni de dirección, domicilio social y
  # fiscal y actividad económica en Extremadura con la plantilla exigida y escritura pública.
  input requirements_met content boolean
  internal coefficient content decimal
  internal maximum_deduction content money
  output company_investment_deduction content money
```

## Texto literal del BOE

###### Artículo 11. Deducción autonómica por inversión en la adquisición de acciones y participaciones sociales como consecuencia de acuerdos de constitución de sociedades o ampliación de capital en las sociedades mercantiles.

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas del 20 % de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles que revistan la forma de Sociedad Anónima, Sociedad de Responsabilidad Limitada, Sociedad Anónima Laboral, Sociedad de Responsabilidad Limitada Laboral o Sociedad Cooperativa.

El límite de deducción aplicable será de 4.000 euros anuales.

2\. Para la aplicación de la deducción deberán cumplirse los siguientes requisitos:

a) Que como consecuencia de la participación adquirida por el contribuyente, computada junto con la que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de parentesco, en línea recta o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no se llegue a poseer durante ningún día del año natural más del 40 % del total del capital social de la entidad o de sus derechos de voto.

b) Las participaciones adquiridas deben mantenerse en el patrimonio del contribuyente durante un período mínimo de tres años, siguientes a la constitución o ampliación, y este no debe ejercer funciones ejecutivas ni de dirección en la entidad.

c) Que la entidad de la que se adquieran las acciones o participaciones cumpla los siguientes requisitos:

1.º Que tenga su domicilio social y fiscal en la Comunidad Autónoma de Extremadura.

2.º Que desarrolle una actividad económica. A estos efectos no se considerará que desarrolla una actividad económica cuando tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4. Ocho Dos. a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

3.° Que, para el caso en que la inversión efectuada corresponda a la constitución de la entidad, desde el primer ejercicio fiscal ésta cuente al menos con una persona con contrato laboral a jornada completa o con dos personas con contrato laboral a tiempo parcial, siempre que el cómputo total de horas en el supuesto de contrato laboral a tiempo parcial sea igual o superior al establecido para una persona con contrato laboral a jornada completa. En cualquier caso, los trabajadores deberán estar dados de alta en el Régimen correspondiente de la Seguridad Social y las condiciones del contrato deberán mantenerse durante al menos 24 meses.

4.º Que, para el caso en que la inversión efectuada corresponda a una ampliación de capital de la entidad, dicha entidad hubiera sido constituida dentro de los tres años anteriores a la ampliación de capital y la plantilla media de la entidad durante los dos ejercicios fiscales posteriores al de la ampliación se incremente respecto de la plantilla media que tuviera en los doce meses anteriores al menos en una persona con los requisitos del párrafo 3.º anterior, y dicho incremento se mantenga durante al menos otros veinticuatro meses.

Para el cálculo de la plantilla media total de la entidad y de su incremento se computará el número de personas empleadas, en los términos que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación con la jornada completa.

d) Las operaciones en las que sea aplicable la deducción deben formalizarse en escritura pública, en la que se debe especificar la identidad de los inversores y el importe de la inversión respectiva.

3\. El incumplimiento de los requisitos y de las condiciones establecidas conlleva la pérdida del beneficio fiscal, y el contribuyente debe incluir en la declaración del impuesto correspondiente al ejercicio en el que se produjo el incumplimiento la parte del impuesto que se dejó de pagar como consecuencia de la deducción practicada junto con los intereses de demora devengados.

## El cálculo

El art. 11.1 solo tiene un producto: el 20 por ciento de la cantidad invertida. El coeficiente y el
tope se declaran como internos con la `catala-metadata` congelada, y la cadena se resuelve entera en
`decimal` antes de la única conversión a `money` (nota 1). El derecho al importe depende del hecho
acreditado del art. 11.2 (notas 3 y 4) y el resultado nunca es negativo (nota 5).

```catala
scope ExtremaduraCompanyInvestmentDeduction:
  # Art. 11.1: «del 20 % de las cantidades invertidas durante el ejercicio en la adquisición de
  # acciones o participaciones sociales». El porcentaje se arrastra en `decimal`.
  definition coefficient equals 20%

  # Art. 11.1, párrafo segundo: «El límite de deducción aplicable será de 4.000 euros anuales».
  definition maximum_deduction equals $4,000.00

  # Art. 11.2: «Para la aplicación de la deducción deberán cumplirse los siguientes requisitos».
  # Las letras a) a d) son hechos acreditados del llamador (nota 3) y el texto no establece
  # prelación: sin el hecho no hay deducción, y esa es la regla general del `scope`, con el
  # derecho como única `exception` de condición positiva (nota 4 y AGENTS.md §1.2).
  label requirements_of_article_11_2_not_met
  definition company_investment_deduction equals $0

  # Art. 11.1: la deducción es el 20 % de la cantidad invertida, acotada en 4.000 euros anuales.
  # El producto y el tope se resuelven en `decimal` y la conversión a `money` es única
  # (nota 1, ADR 003 §3.d.1). El resultado se acota en `$0` después de la conversión: una
  # deducción en cuota nunca es negativa (nota 5 y ADR 003 §4.1).
  label company_investment_deduction_rule_art_11
  exception requirements_of_article_11_2_not_met
  definition company_investment_deduction
  under condition requirements_met
  consequence equals
    Money.max of $0, ($1.00 * (Decimal.min of ((decimal of investment_amounts) * coefficient, (decimal of maximum_deduction))))
```
