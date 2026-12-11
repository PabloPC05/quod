> Module Canarias_company_investment_deduction
> Using Fiscal_types

# Decreto Legislativo 1/2009 (Canarias) — Artículo 9. Deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación

Una sola deducción de la cuota íntegra autonómica canaria que cubre tres tipos de inversión, cada
uno con su propio porcentaje y su propio tope: el 20 por 100 de las cantidades invertidas en la
constitución o ampliación de capital de sociedades anónimas y de responsabilidad limitada, con
4.000,00 euros anuales (apartados 1 y 2); el 30 por 100 en sociedades creadas o participadas por
universidades o centros de investigación, con 6.000,00 euros (apartado 4); y ese mismo 30 por 100 con
el mismo tope de 6.000,00 euros en sociedades anónimas laborales, de responsabilidad limitada
laborales y cooperativas (apartado 5). El apartado 3 enumera los requisitos de la inversión y su letra
a) añade el techo de participación del 40 por 100 del capital social o de los derechos de voto.

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (norma
`CCAA_CANARIAS` del `sources/MANIFEST.json`, `BOC-j-2009-90008`, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`, SHA-256
`b71d656a2249fa546705f1b0e20709211922f93bef955e91dd2bbc985d4d05`, líneas 311 a 343). Se omiten
las tres notas `<small>` de consolidación que acompañan al artículo, que no forman parte del texto
articulado: se añade y se suprime una redacción con efectos de 1 de enero de 2025 por la disposición
final 11.4 de la Ley 9/2025 y la disposición final 10.4 de la Ley 5/2024, y se modifica el apartado 1
con efectos desde el 1 de enero de 2017 por la disposición final 8.6 de la Ley 7/2017. La redacción
aquí transcrita es la vigente en el ejercicio 2026 (AGENTS.md §5.10).

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Tres bases y tres topes independientes (apartados 2, 4 y 5).** El apartado 2 topa la deducción
   general en 4.000 euros anuales; el apartado 4 da al supuesto de las sociedades creadas o
   participadas por universidades o centros de investigación su propio porcentaje «con un límite de
   6.000 euros»; y el apartado 5 repite ese porcentaje y ese límite para las sociedades laborales y
   cooperativas. El Manual práctico de Renta 2025 de la AEAT lo confirma en la ficha de esta
   deducción: se aplica «por tres tipos de inversiones diferentes, para cada una de las cuales se
   establece un límite distinto e independiente», y el límite es «de 6.000 euros anuales» tanto en el
   supuesto de universidades y centros de investigación como en el de sociedades laborales y
   cooperativas. La salida es, por tanto, la suma de los tres sumandos acotados por separado: el 20
   por 100 de la base general hasta 4.000, el 30 por 100 de la base universitaria hasta 6.000 y el 30
   por 100 de la base laboral o cooperativa hasta 6.000. Caso de control: 30.000,00 euros de
   inversión general y 30.000,00 en una sociedad participada por una universidad dan
   4.000,00 + 6.000,00 = 10.000,00 euros, no los 6.000,00 de una lectura con un tope único.
2. **Un solo redondeo en toda la cadena (AGENTS.md §5.4 y ADR 003 §3.d.1).** Cada sumando se compone
   en `decimal` —el porcentaje por la base, acotado con `Decimal.min` en su tope— y la conversión a
   `money` es única, sobre la suma de los tres. Convertir cada sumando antes de sumar redondearía
   tres veces: con bases de 1.000,03, 30,01 y 0,05 euros el resultado es 209,02 euros con un solo
   redondeo, frente a 209,03 si cada sumando se redondea por su cuenta.
3. **Suelo `$0` en cada sumando (ADR 003 §4.1).** Una cantidad invertida negativa que entregue el
   llamador no puede restar de las otras dos bases: cada sumando se acota en `0.0` antes de
   acumularse, y la salida se acota además en `$0`, porque una deducción en cuota es siempre una
   minoración y nunca un importe negativo.
4. **Los topes son importes legales enteros (ADR 003 §3.b y §3.c.3).** 4.000 y 6.000 euros no tienen
   fracción de céntimo: entran como `4000.0` y `6000.0` y se comparan con la misma cadena `decimal`
   del producto, sin redondeo previo.
5. **Los requisitos del apartado 3 son precondiciones del llamador (ADR 003 §4.4).** Que la
   participación no llegue a superar el 40 por 100 del capital social ni de los derechos de voto
   (letra a), que el contribuyente no ejerza funciones ejecutivas ni de dirección (letra b), que la
   participación se mantenga tres años (letra c) y que la entidad tenga domicilio social y fiscal en
   Canarias, desarrolle una actividad económica y cumpla la plantilla del párrafo 3.º o del 4.º de la
   letra d) según sea constitución o ampliación de capital, son hechos acreditados que la
   `catala-metadata` congelada no recibe como entrada. El módulo no los reconstruye ni los
   enmascara: la frontera del 40 por 100 y la de una persona de plantilla pertenecen al contrato de
   la inversión que aporta el llamador, y así se documentan en lugar de añadir entradas que la spec
   congelada no tiene.
6. **Este módulo no lleva `label`/`exception`.** Ningún apartado del artículo 9 excluye a otro sobre
   esta salida: los tres supuestos se suman y no compiten por el mismo importe. La incompatibilidad
   del art. 4 bis.f) con esta deducción respecto de las mismas acciones o participaciones la declara
   el art. 18.2 y la resuelve el llamador, no una condición negativa sobre este resultado
   (AGENTS.md §1.2).

###### Artículo 9. Deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación.

1\. Los contribuyentes podrán aplicar una deducción del 20 % de las cantidades invertidas durante el ejercicio en la adquisición de acciones y participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles que revistan la forma de sociedad anónima y sociedad de responsabilidad limitada.

2\. El límite de deducción aplicable será de 4.000 euros anuales.

3\. Para la aplicación de la deducción deberán cumplirse los siguientes requisitos:

a) Que, como consecuencia de la participación adquirida por el contribuyente, computada junto con la que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de parentesco, en línea recta o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no se llegue a poseer durante ningún día del año natural más del 40 % del total del capital social de la entidad o de sus derechos de voto.

b) Que el contribuyente no ejerza funciones ejecutivas ni de dirección en la entidad participada.

c) Que dicha participación se mantenga un mínimo de tres años.

d) Que la entidad de la que se adquieran las acciones o participaciones cumpla los siguientes requisitos:

1.º Que tenga su domicilio social y fiscal en la Comunidad Autónoma de Canarias.

2.º Que desarrolle una actividad económica. A estos efectos no se considerará que desarrolla una actividad económica cuando tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4.ocho.dos a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

3.º Que, para el caso en que la inversión efectuada corresponda a la constitución de la entidad, desde el primer ejercicio fiscal esta cuente, al menos, con una persona contratada con contrato laboral y a jornada completa y dada de alta en el Régimen General de la Seguridad Social.

4.º Que, para el caso en que la inversión efectuada corresponda a una ampliación de capital de la entidad, dicha entidad hubiera sido constituida dentro de los tres años anteriores a la ampliación de capital y que la plantilla media de la entidad durante los dos ejercicios fiscales posteriores al de la ampliación se incremente respecto de la plantilla media que tuviera en los doce meses anteriores al menos en una persona con los requisitos anteriores, y dicho incremento se mantenga durante al menos otros veinticuatro meses. Para el cálculo de la plantilla media total de la entidad y de su incremento se tomarán las personas empleadas en los términos que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación con la jornada completa.

4\. La deducción contenida en este artículo será del 30 por 100 de las cantidades invertidas, con un límite de 6.000 euros, en el caso de sociedades creadas o participadas por universidades o centros de investigación.

5\. La deducción contenida en este artículo también será aplicable, en el porcentaje y límite establecidos en el apartado 4 y cumpliendo los requisitos establecidos en el apartado 3, excepto el contenido en el párrafo 3.º de dicho apartado, por las cantidades invertidas en el ejercicio en la adquisición de acciones, participaciones y aportaciones sociales como consecuencia de acuerdos de constitución o de ampliación de capital de sociedades anónimas laborales, sociedades de responsabilidad limitada laborales y sociedades cooperativa.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/canarias.json`, ticket `W2-CA-15`,
huella `aa7eab1f3086b36bb91af7d9caae134fe00fd8649b4c721fe2f1a34d68f7fb87`) se pega completa y sin
cambios, con el contrato de cada entrada al lado de su campo. El `scope` calcula los tres sumandos en
`decimal` —`general_investment_deduction`, `university_investment_deduction` y
`labour_investment_deduction`—, cada uno acotado en `0.0` y en su tope legal, y convierte la suma a
`money` una sola vez.

```catala-metadata
declaration scope CanariasCompanyInvestmentDeduction:
  # Art. 9.1 y 9.2: el 20 % de las cantidades invertidas en la constitución o ampliación de
  # capital de sociedades anónimas y de responsabilidad limitada, con el límite de 4.000
  # euros anuales.
  input general_investment_amount content money
  # Art. 9.4: el 30 %, con un límite de 6.000 euros, en sociedades creadas o participadas por
  # universidades o centros de investigación.
  input university_or_research_company_investment_amount content money
  # Art. 9.5: el mismo porcentaje y límite del apartado 4 para sociedades anónimas laborales,
  # sociedades de responsabilidad limitada laborales y sociedades cooperativas.
  input labour_company_or_cooperative_investment_amount content money
  internal general_investment_deduction content decimal
  internal university_investment_deduction content decimal
  internal labour_investment_deduction content decimal
  output company_investment_deduction content money
```

```catala
scope CanariasCompanyInvestmentDeduction:
  # Art. 9.1 y 9.2: «podrán aplicar una deducción del 20 % de las cantidades invertidas durante
  # el ejercicio» y «El límite de deducción aplicable será de 4.000 euros anuales». El sumando se
  # acota primero en `0.0` —una cantidad invertida negativa no resta de las demás bases
  # (ADR 003 §4.1)— y después en su tope legal, que es un importe entero y por eso entra en la
  # misma cadena `decimal` sin redondeo previo (ADR 003 §3.b y §3.c.3).
  definition general_investment_deduction equals
    Decimal.min of (Decimal.max of 0.0,
        (20% * (decimal of general_investment_amount))),
      4000.0

  # Art. 9.4: «La deducción contenida en este artículo será del 30 por 100 de las cantidades
  # invertidas, con un límite de 6.000 euros, en el caso de sociedades creadas o participadas por
  # universidades o centros de investigación». Tope propio e independiente del de 4.000 euros
  # (decisión 1); suelo `0.0` por sumando (ADR 003 §4.1).
  definition university_investment_deduction equals
    Decimal.min of (Decimal.max of 0.0,
        (30% * (decimal of university_or_research_company_investment_amount))),
      6000.0

  # Art. 9.5: «también será aplicable, en el porcentaje y límite establecidos en el apartado 4
  # [...] por las cantidades invertidas en el ejercicio en la adquisición de acciones,
  # participaciones y aportaciones sociales como consecuencia de acuerdos de constitución o de
  # ampliación de capital de sociedades anónimas laborales, sociedades de responsabilidad
  # limitada laborales y sociedades cooperativa». El mismo 30 por 100 y el mismo tope de 6.000
  # euros del apartado 4, con su propio suelo (ADR 003 §4.1).
  definition labour_investment_deduction equals
    Decimal.min of (Decimal.max of 0.0,
        (30% * (decimal of labour_company_or_cooperative_investment_amount))),
      6000.0

  # Art. 9: la deducción del artículo es la suma de los tres sumandos de los apartados 1 y 2, 4 y
  # 5, cada uno con su tope. La suma y la conversión a `money` son un solo paso, que es el único
  # redondeo legal (AGENTS.md §5.4 y ADR 003 §3.d.1). La salida se acota en `$0` porque una
  # deducción en cuota nunca es una minoración negativa (ADR 003 §4.1).
  definition company_investment_deduction equals
    Money.max of $0,
      ($1.00 * (general_investment_deduction
                + university_investment_deduction
                + labour_investment_deduction))
```
