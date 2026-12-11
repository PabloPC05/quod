> Module Asturias_company_investment_deduction
> Using Fiscal_types

# W2-AS-19 — Inversión en acciones y participaciones de nuevas entidades o de reciente creación (art. 14 octodecies)

Deducción de la cuota íntegra autonómica del Principado de Asturias por el dinero que el
contribuyente invierte en el ejercicio al suscribir acciones o participaciones sociales como
consecuencia de un acuerdo de constitución de sociedad o de ampliación de capital. El precepto tiene
tres apartados: el primero fija el 30 por ciento y las formas sociales admitidas, el segundo un tope
de 6.000 euros anuales y el tercero la batería de requisitos de la letra a) —participación no superior
al 40 por ciento del capital o de los derechos de voto—, de la letra b) —mantenimiento de la
participación tres años— y de la letra c) —domicilio social y fiscal en Asturias, condición de
microempresa o pyme, actividad económica y plantilla de la entidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma
`CCAA_ASTURIAS` del `sources/MANIFEST.json`, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`, líneas 801 a 823). Se transcribe el cuerpo del artículo
—apartados 1 a 3 con sus letras— y se omite la nota `<small>` de consolidación de la línea 825
(«Se añade por el 39.8 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124]»), que no forma
parte del texto articulado y que no introduce ninguna redacción con efectos 1 de enero de 2027
(AGENTS.md §5.10): solo identifica la norma que añadió el precepto.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Un solo producto y un solo redondeo (AGENTS.md §5.4 y ADR 003 §3.d.1).** La magnitud legal es
   `30 % × cantidades invertidas`, acotada después por el tope del apartado 2. La cadena se arrastra
   en `decimal` —el porcentaje por la base y, sobre esa misma cadena, `Decimal.min` con el límite— y
   se convierte a `money` una sola vez, con `$1.00 * (…)`, ya dentro del suelo en `$0` del punto 4.
   Convertir el producto a `money` antes de acotarlo redondearía dos veces.
2. **El tope de 6.000 euros es un importe legal sin fracción de céntimo.** Entra como `6000.0` en
   `decimal`, de modo que la comparación no pierde precisión y no hace falta redondear el producto
   antes de acotarlo (ADR 003 §3.b y §3.c.3). El tope corta la deducción por arriba: el 30 por ciento
   de 20.000,00 euros son exactamente los 6.000,00 del apartado 2 y a partir de ahí el importe ya no
   crece.
3. **El tope es por contribuyente y no se prorratea.** El apartado 2 fija el límite «en 6.000 euros
   anuales» sin regla de reparto y el precepto no menciona a los cotitulares ni a la unidad familiar;
   la nota del `docs/wave2_backlog/asturias.json` recoge además que el Manual práctico de Renta 2025
   aplica el límite a las inversiones de cada miembro de la unidad familiar que cumpla los requisitos
   en tributación conjunta. El contrato congelado no recibe ningún número de declarantes, así que el
   módulo no reparte nada: cada llamada es la inversión y la deducción de un contribuyente.
4. **La deducción nunca es negativa (ADR 003 §4.1).** Una cantidad invertida negativa —dato fuera de
   dominio del llamador— no puede producir una deducción negativa: el importe se acota con
   `Money.max of $0, (…)` como último paso. El texto no dice que la deducción pueda ser negativa y una
   minoración en cuota no lo es.
5. **Los requisitos del apartado 3 son hechos acreditados del llamador (ADR 003 §4.2 y §4.4).** Las
   letras a), b) y c) no se reconstruyen en el módulo: el 40 por ciento del capital o de los derechos
   de voto «durante ningún día del año natural», el mantenimiento de la participación «un mínimo de
   tres años» y las condiciones de la entidad —domicilio, tamaño, actividad económica y plantilla, con
   las dos variantes de constitución y de ampliación de capital— llegan como el booleano
   `company_investment_requirements_met`. El contrato congelado no recibe el porcentaje poseído, las
   fechas de adquisición ni los datos de la entidad, y el módulo no inventa esas comparaciones. La
   consecuencia es que el 40 por ciento y los tres años no son umbrales que este `scope` compare.
6. **El derecho al importe es una sola regla, sin prelación entre letras (AGENTS.md §1.2 y ADR 003
   §4.3).** La regla general del `scope` es `$0` y el derecho entra como única `exception` con la
   condición positiva `company_investment_requirements_met`: el apartado 3 exige que se cumplan todos
   los requisitos a la vez y ninguna condición negativa silencia un `Conflict`.
7. **La forma social y el origen de la inversión son precondiciones del llamador (ADR 003 §4.4).** El
   apartado 1 alcanza solo a las sociedades anónimas, de responsabilidad limitada y cooperativas,
   incluidas las sociedades laborales, y solo a las acciones o participaciones adquiridas «como
   consecuencia de acuerdos de constitución de sociedades o de ampliación de capital». El contrato
   congelado no recibe esas condiciones como entradas; el llamador aporta a `investment_amount` las
   cantidades que ya cumplen el supuesto y acotadas al ejercicio, porque la letra habla de «las
   cantidades invertidas durante el ejercicio».
8. **La aplicación a la cuota líquida autonómica no es de este módulo.** El art. 14 octodecies no se
   declara incompatible con ninguna otra deducción del fragmento, no fija umbral de base imponible y su
   suma con las demás deducciones y el límite conjunto son del ticket de cierre `W2-AS-20`
   (`Asturias_tax_liability`).

## El `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/asturias.json`, huella
`f48cbadc64065973f00ad1e7bbac5d9f895d003b786a16f4f2efe16d6cbecf82`). No se modifica sin pasar por el
Planner.

```catala-metadata
declaration scope AsturiasCompanyInvestmentDeduction:
  # Art. 14 octodecies.1: 30 por ciento de las cantidades invertidas durante el ejercicio en
  # la adquisición de acciones y participaciones sociales como consecuencia de acuerdos de
  # constitución de sociedades o de ampliación de capital en sociedades anónimas, de
  # responsabilidad limitada y cooperativas, incluidas las sociedades laborales.
  # Art. 14 octodecies.2: el límite de deducción es de 6.000 euros anuales; el Manual
  # práctico de Renta 2025 precisa que en tributación conjunta se aplica a las inversiones de
  # cada uno de los miembros de la unidad familiar que cumplan los requisitos, de modo que no
  # hay prorrateo. Art. 14 octodecies.3: los requisitos de la letra a) —no superar el 40 por
  # ciento del capital—, de la letra b) —mantener la participación tres años— y de la letra
  # c) —domicilio, tamaño, actividad económica y plantilla de la entidad— los acredita el
  # llamador en `company_investment_requirements_met`.
  input investment_amount content money
  input company_investment_requirements_met content boolean
  output company_investment_deduction content money
```

###### Artículo 14 octodecies. Deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación.

1\. Los contribuyentes podrán aplicar una deducción del 30 por ciento de las cantidades invertidas durante el ejercicio en la adquisición de acciones y participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles que revistan la forma de sociedad anónima, sociedad de responsabilidad limitada y sociedad cooperativa, incluidas las sociedades laborales.

2\. El límite de deducción aplicable será de 6.000 euros anuales.

3\. Para la aplicación de la deducción deberán cumplirse los siguientes requisitos:

a) Que, como consecuencia de la participación adquirida por el contribuyente, computada junto con la que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de parentesco, en línea recta o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no se llegue a poseer durante ningún día del año natural más del 40 por ciento del total del capital social de la entidad o de sus derechos de voto.

b) Que dicha participación se mantenga un mínimo de tres años.

c) Que la entidad de la que se adquieran las acciones o participaciones cumpla los siguientes requisitos:

– Que tenga su domicilio social y fiscal en el Principado de Asturias.

– Que tenga la condición de microempresa o pequeña y mediana empresa.

– Que desarrolle una actividad económica. A estos efectos no se considerará que desarrolla una actividad económica cuando tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4.ocho.dos.a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

– Que, para el caso en que la inversión efectuada corresponda a la constitución de la entidad, desde el primer ejercicio fiscal esta cuente, al menos, con una persona contratada con contrato laboral y a jornada completa y dada de alta en el Régimen General de la Seguridad Social.

– Que, para el caso en que la inversión efectuada corresponda a una ampliación de capital de la entidad, dicha entidad hubiera sido constituida dentro de los tres años anteriores a la ampliación de capital y que la plantilla media de la entidad durante los dos ejercicios fiscales posteriores al de la ampliación se incremente respecto de la plantilla media que tuviera en los doce meses anteriores al menos en una persona con los requisitos anteriores, y dicho incremento se mantenga durante al menos otros veinticuatro meses. Para el cálculo de la plantilla media total de la entidad y de su incremento se tomarán las personas empleadas en los términos que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación a la jornada completa.

## El cálculo

El derecho entero depende del hecho acreditado del apartado 3 (nota 5): sin él la salida es `$0` y esa
es la regla general del `scope`. Con el hecho cumplido, la deducción es el 30 por ciento de la
inversión acotado por el tope de 6.000 euros del apartado 2, compuesto en `decimal` y convertido a
`money` una sola vez (notas 1 y 2), con el suelo en `$0` como último paso (nota 4).

```catala
scope AsturiasCompanyInvestmentDeduction:
  # Art. 14 octodecies.3, primer párrafo: «Para la aplicación de la deducción deberán cumplirse los
  # siguientes requisitos». Los requisitos de las letras a), b) y c) —incluidos el 40 por ciento del
  # capital o de los derechos de voto «durante ningún día del año natural» y el mantenimiento «un
  # mínimo de tres años»— son hechos acreditados del llamador (nota 5) y el texto no establece
  # prelación entre las letras: sin el hecho no hay deducción, y esa es la regla general del `scope`,
  # con el derecho como única `exception` de condición positiva (nota 6 y AGENTS.md §1.2).
  label requirements_of_article_14_octodecies_3_not_met
  definition company_investment_deduction equals $0

  # Art. 14 octodecies.1 y .2: «una deducción del 30 por ciento de las cantidades invertidas durante
  # el ejercicio» con «el límite de deducción aplicable será de 6.000 euros anuales». El porcentaje
  # se arrastra en `decimal` y el tope entra con `Decimal.min` sobre esa misma cadena; 6.000 euros no
  # tienen fracción de céntimo, así que la comparación no pierde precisión y no hay redondeo previo
  # del producto (notas 1 y 2 y ADR 003 §3.b, §3.c.3 y §3.d.1). La conversión a `money` es única y va
  # dentro del suelo en `$0`: una deducción en cuota es una minoración y su importe nunca es negativo
  # (nota 4 y ADR 003 §4.1).
  label company_investment_deduction_rule_art_14_octodecies
  exception requirements_of_article_14_octodecies_3_not_met
  definition company_investment_deduction
  under condition company_investment_requirements_met
  consequence equals
    Money.max of $0,
      ($1.00 * (Decimal.min of ((decimal of investment_amount) * 30%, 6000.0)))
```
