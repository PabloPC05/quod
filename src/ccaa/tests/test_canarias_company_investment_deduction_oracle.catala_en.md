> Using Canarias_company_investment_deduction

# Tests (Oracle) — W2-CA-15 Deducción por inversión en acciones y participaciones sociales de nuevas entidades o de reciente creación

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Norma fijada: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`), **artículo 9** (líneas 311-343). La interfaz que se
prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/canarias.json`, con
huella `aa7eab1f3086b36bb91af7d9caae134fe00fd8649b4c721fe2f1a34d68f7fb87`.

## 0. Texto fijado (cita literal, líneas 311-343)

```text
###### Artículo 9. Deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación.

1\. Los contribuyentes podrán aplicar una deducción del 20 % de las cantidades invertidas durante el ejercicio en la adquisición de acciones y participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles que revistan la forma de sociedad anónima y sociedad de responsabilidad limitada.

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
```

## 1. Fórmula que se prueba, deducida del texto

La `catala-metadata` congelada entrega tres cantidades invertidas y un solo importe de deducción.
Con `G` = `general_investment_amount`, `U` = `university_or_research_company_investment_amount` y
`L` = `labour_company_or_cooperative_investment_amount`:

- art. 9.1 y 9.2 → `20 % × G`, con el límite de 4.000 euros anuales;
- art. 9.4 → `30 % × U`, con el límite de 6.000 euros;
- art. 9.5 → «el porcentaje y límite establecidos en el apartado 4» → `30 % × L`, con el mismo
  límite de 6.000 euros;
- `company_investment_deduction = D_G + D_U + D_L`, cada sumando con **su propio** tope y su propio
  suelo `$0`.

Tres precisiones que fijan los esperados de este fichero:

1. **Los tres límites son independientes y se suman.** La especificación congelada declara tres
   entradas separadas justamente para que «cada límite se agote por su cuenta», y el Manual de Renta
   2025 que cita el backlog del ticket lo dice con todas las letras: «la presente deducción se aplica
   por tres tipos de inversiones diferentes, para cada una de las cuales se establece un límite
   distinto e independiente». Es la misma lección de ADR 004 §6 y del ADR 005 §1 (allí, 4.000 +
   12.000; aquí, 4.000 + 6.000 + 6.000). Un único límite de 6.000 euros sobre la suma sería otra
   lectura, y es la que el caso 13 descarta.
2. **Redondeo único por resultado legal (ADR 003 §3.c.1 y §3.d.1).** Los tres productos y su suma se
   arrastran en `decimal` —los tres internos de la especificación son `decimal`— y se convierten a
   `money` una sola vez. El caso 19 aísla este punto: con los tres productos con milésimas, sumar los
   redondeos de cada sumando da un céntimo menos que redondear la suma exacta.
3. **Suelo `$0` (ADR 003 §4.1).** Una deducción en cuota nunca es negativa. El suelo se aplica a cada
   sumando, de modo que una cantidad invertida fuera de dominio en una de las tres bases no puede
   comerse la deducción legítima de las otras dos: los tres tipos de inversión son independientes y
   un error del llamador en uno de ellos no reduce los otros (casos 26 y 28). Los casos 21 a 25 fijan
   las tres bases negativas, solas y en conjunto.

**Umbrales del ticket y dónde están aquí:** `$4,000.00` en los casos 6, 7 y 8; `$6,000.00` en los
casos 9 a 14; el `20 %` del art. 9.1 en los casos 3, 15 y 16; el `30 %` de los arts. 9.4 y 9.5 en
los casos 4, 5, 17 y 18; y el `$0` en los casos 1 y 2.

**El `40 %` del art. 9.3.a) no se prueba aquí y no puede probarse con esta interfaz:** es un
requisito de la participación adquirida («no se llegue a poseer durante ningún día del año natural
más del 40 % del total del capital social»), la especificación congelada no declara ningún campo de
porcentaje de participación y la nota del backlog lo deja en el llamador («los requisitos […] son
condiciones de las cantidades invertidas que aporta el llamador»). Probarlo exigiría una entrada que
la `catala-metadata` no tiene; queda registrado como duda en el cierre del ticket.

**Sin escalas, sin listas y sin fechas:** este *scope* es aritmética pura sobre tres `money`. No hay
tramo de escala que comprobar (el tramo y la columna «cuota íntegra» del capítulo son de
`Canarias_scale`), no hay lista de la que probar el caso vacío y el de un elemento, y no hay fecha de
devengo ni plazo que probar en fin de mes o en 29 de febrero. Por eso la única clase de entrada del
ticket, `negative_money`, es también la única que se evidencia aquí.

**Sin cadena de excepciones:** el artículo 9 no declara incompatibilidades ni exenciones propias —el
legislador canario las declara donde las quiere (arts. 4 ter.3, 14 bis.6, 15 ter.6 y 18.2) y el
artículo 9 no es uno de esos sitios—, y la especificación congelada no tiene ningún `label` ni
`exception`. No hay prelación que probar dentro de este módulo: la incompatibilidad del art. 4 bis.f)
con esta deducción vive en el *scope* de límites del capítulo.

La tabla de casos, con la aritmética a la vista:

| # | Caso | `G` | `U` | `L` | 20 % / 30 % exactos | Suma exacta | Esperado | Artículo |
| :-- | :--- | ---: | ---: | ---: | :--- | ---: | ---: | :--- |
| 1 | Las tres bases a cero | 0,00 | 0,00 | 0,00 | 0,000 + 0,000 + 0,000 | 0,000 | 0,00 | 9.1-9.5 |
| 2 | Un céntimo en cada base | 0,01 | 0,01 | 0,01 | 0,002 + 0,003 + 0,003 | 0,008 | 0,01 | 9.1-9.5 |
| 3 | Solo la base del 20 % | 1.000,00 | 0,00 | 0,00 | 200,000 | 200,000 | 200,00 | 9.1 |
| 4 | Solo la base universitaria | 0,00 | 1.000,00 | 0,00 | 300,000 | 300,000 | 300,00 | 9.4 |
| 5 | Solo la base laboral | 0,00 | 0,00 | 1.000,00 | 300,000 | 300,000 | 300,00 | 9.5 |
| 6 | Tope 4.000, `u - 0,01` | 19.999,95 | 0,00 | 0,00 | 3.999,990 | 3.999,990 | 3.999,99 | 9.2 |
| 7 | Tope 4.000, `u` | 20.000,00 | 0,00 | 0,00 | 4.000,000 | 4.000,000 | 4.000,00 | 9.2 |
| 8 | Tope 4.000, `u + 0,01` | 20.000,01 | 0,00 | 0,00 | 4.000,002 → tope | 4.000,000 | 4.000,00 | 9.2 |
| 9 | Tope 6.000 U, `u - 0,01` | 0,00 | 19.999,98 | 0,00 | 5.999,994 | 5.999,994 | 5.999,99 | 9.4 |
| 10 | Tope 6.000 U, `u` | 0,00 | 20.000,00 | 0,00 | 6.000,000 | 6.000,000 | 6.000,00 | 9.4 |
| 11 | Tope 6.000 U, `u + 0,01` | 0,00 | 20.000,01 | 0,00 | 6.000,003 → tope | 6.000,000 | 6.000,00 | 9.4 |
| 12 | Tope 6.000 L, `u - 0,01` | 0,00 | 0,00 | 19.999,98 | 5.999,994 | 5.999,994 | 5.999,99 | 9.5 |
| 13 | Tope 6.000 L, `u` | 0,00 | 0,00 | 20.000,00 | 6.000,000 | 6.000,000 | 6.000,00 | 9.5 |
| 14 | Tope 6.000 L, `u + 0,01` | 0,00 | 0,00 | 20.000,01 | 6.000,003 → tope | 6.000,000 | 6.000,00 | 9.5 |
| 15 | 20 % céntimo abajo | 999,95 | 0,00 | 0,00 | 199,990 | 199,990 | 199,99 | 9.1 |
| 16 | 20 % céntimo arriba | 1.000,05 | 0,00 | 0,00 | 200,010 | 200,010 | 200,01 | 9.1 |
| 17 | 30 % céntimo abajo | 0,00 | 999,94 | 0,00 | 299,982 | 299,982 | 299,98 | 9.4 |
| 18 | 30 % céntimo arriba | 0,00 | 0,00 | 1.000,04 | 300,012 | 300,012 | 300,01 | 9.5 |
| 19 | **Redondeo único** (tres milésimas) | 10.000,01 | 10.000,01 | 10.000,01 | 2.000,002 + 3.000,003 + 3.000,003 | 8.000,008 | 8.000,01 | ADR 003 §3.d.1 |
| 20 | Milésima en un solo sumando | 10.000,01 | 0,00 | 0,00 | 2.000,002 | 2.000,002 | 2.000,00 | ADR 003 §3.d.1 |
| 21 | Medio céntimo exacto | 1.000,01 | 1.000,01 | 0,00 | 200,002 + 300,003 | 500,005 | 500,01 | ADR 003 §3.d |
| 22 | **Control: los tres topes a la vez** | 30.000,00 | 30.000,00 | 30.000,00 | 4.000 + 6.000 + 6.000 | 16.000,000 | 16.000,00 | 9.2, 9.4 y 9.5 |
| 23 | Los tres topes en su punto exacto | 20.000,00 | 20.000,00 | 20.000,00 | 4.000 + 6.000 + 6.000 | 16.000,000 | 16.000,00 | 9.2, 9.4 y 9.5 |
| 24 | Los tres justo por debajo | 19.999,90 | 19.999,90 | 19.999,90 | 3.999,980 + 5.999,970 + 5.999,970 | 15.999,920 | 15.999,92 | 9.2, 9.4 y 9.5 |
| 25 | Los tres justo por encima | 20.000,01 | 20.000,01 | 20.000,01 | tope + tope + tope | 16.000,000 | 16.000,00 | 9.2, 9.4 y 9.5 |
| 26 | Un tope y dos bases pequeñas | 20.000,01 | 1.000,00 | 1.000,00 | 4.000 + 300 + 300 | 4.600,000 | 4.600,00 | 9.2, 9.4 y 9.5 |
| 27 | Las tres bases negativas | −5.000,00 | −5.000,00 | −5.000,00 | −1.000 − 1.500 − 1.500 | 0 → suelo | 0,00 | ADR 003 §4.1 |
| 28 | Negativa solo la general | −5.000,00 | 0,00 | 0,00 | −1.000,000 | 0 → suelo | 0,00 | ADR 003 §4.1 |
| 29 | Negativa solo la universitaria | 0,00 | −1.000,00 | 0,00 | −300,000 | 0 → suelo | 0,00 | ADR 003 §4.1 |
| 30 | Negativa solo la laboral | 0,00 | 0,00 | −1.000,00 | −300,000 | 0 → suelo | 0,00 | ADR 003 §4.1 |
| 31 | Un céntimo negativo en las tres | −0,01 | −0,01 | −0,01 | −0,002 − 0,003 − 0,003 | 0 → suelo | 0,00 | ADR 003 §4.1 |
| 32 | Mixto: una base negativa, otra legítima | 10.000,00 | −1.000,00 | 0,00 | 2.000,000 − 300 → 0 | 2.000,000 | 2.000,00 | ADR 003 §4.1 |
| 33 | Negativa con las otras dos topadas | −1.000,00 | 20.000,00 | 20.000,00 | 0 + 6.000 + 6.000 | 12.000,000 | 12.000,00 | ADR 003 §4.1 |
| 34 | Mixto con la general negativa y tope U | −20.000,00 | 19.999,98 | 0,00 | 0 + 5.999,994 | 5.999,994 | 5.999,99 | ADR 003 §4.1 |

## 2. Las tres bases a cero y el céntimo mínimo

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Bases_Nulas:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Bases_Nulas:
  # Caso 1. Las tres cantidades invertidas a 0,00: 20 % × 0,00 = 0,000; 30 % × 0,00 = 0,000 (dos
  # veces). Suma 0,000 → 0,00. El suelo no actúa y la base del $0 queda probada en su punto bajo.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Un_Centimo:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Un_Centimo:
  # Caso 2. Un céntimo en cada base: 20 % × 0,01 = 0,002; 30 % × 0,01 = 0,003; 30 % × 0,01 =
  # 0,003. Suma exacta 0,008 → 0,01 al céntimo (ADR 003 §3.d.1: una sola conversión a money). Un
  # redondeo por sumando daría 0,00 + 0,00 + 0,00 = 0,00: este caso es además la frontera $0,01 del
  # umbral $0.
  definition result.general_investment_amount equals $0.01
  definition result.university_or_research_company_investment_amount equals $0.01
  definition result.labour_company_or_cooperative_investment_amount equals $0.01
  assertion result.company_investment_deduction = $0.01
```

## 3. El 20 % del art. 9.1 y el 30 % de los arts. 9.4 y 9.5

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_General_1000:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_General_1000:
  # Caso 3. Art. 9.1: 20 % × 1.000,00 = 200,000. Las otras dos bases a 0,00. Tope 4.000,00: no
  # recorta. Salida 200,00.
  definition result.general_investment_amount equals $1,000.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Universitaria_1000:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Universitaria_1000:
  # Caso 4. Art. 9.4: 30 % × 1.000,00 = 300,000. Tope 6.000,00: no recorta. Salida 300,00. Si el
  # módulo aplicara el 20 % del apartado 1 a esta base daría 200,00: el caso lo descarta.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $1,000.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Laboral_1000:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Laboral_1000:
  # Caso 5. Art. 9.5: «en el porcentaje y límite establecidos en el apartado 4» → 30 % × 1.000,00 =
  # 300,000, con tope de 6.000,00. Salida 300,00.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $1,000.00
  assertion result.company_investment_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Porcentaje_Centimo_Abajo_20:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Porcentaje_Centimo_Abajo_20:
  # Caso 15. Frontera del 20 % del art. 9.1 un céntimo por debajo de 1.000,00:
  # 20 % × 999,95 = 199,990 → 199,99. Si el módulo aplicara el 30 % daría 299,99, y si aplicara el
  # 20 % sobre otra base daría otro importe: el céntimo discrimina el porcentaje.
  definition result.general_investment_amount equals $999.95
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $199.99
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Porcentaje_Centimo_Arriba_20:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Porcentaje_Centimo_Arriba_20:
  # Caso 16. Frontera del 20 % un céntimo por encima de 1.000,00: 20 % × 1.000,05 = 200,010 →
  # 200,01.
  definition result.general_investment_amount equals $1,000.05
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $200.01
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Porcentaje_Centimo_Abajo_30:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Porcentaje_Centimo_Abajo_30:
  # Caso 17. Frontera del 30 % de la base universitaria un céntimo por debajo de 1.000,00:
  # 30 % × 999,94 = 299,982 → 299,98. Con el 20 % del apartado 1 serían 199,99.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $999.94
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $299.98
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Porcentaje_Centimo_Arriba_30:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Porcentaje_Centimo_Arriba_30:
  # Caso 18. Frontera del 30 % de la base laboral un céntimo por encima de 1.000,00:
  # 30 % × 1.000,04 = 300,012 → 300,01.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $1,000.04
  assertion result.company_investment_deduction = $300.01
```

## 4. Frontera del límite de 4.000 euros (art. 9.2)

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Cap_4000_Menos_001:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Cap_4000_Menos_001:
  # Caso 6. u − 0,01 del límite: 20 % × 19.999,95 = 3.999,990 → 3.999,99, un céntimo por debajo de
  # los 4.000,00 del art. 9.2. El tope no llega a actuar.
  definition result.general_investment_amount equals $19,999.95
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Cap_4000_Exacto:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Cap_4000_Exacto:
  # Caso 7. u del límite: 20 % × 20.000,00 = 4.000,000, exactamente «el límite de deducción
  # aplicable […] de 4.000 euros anuales» (art. 9.2). Salida 4.000,00.
  definition result.general_investment_amount equals $20,000.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Cap_4000_Mas_001:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Cap_4000_Mas_001:
  # Caso 8. u + 0,01 del límite: 20 % × 20.000,01 = 4.000,002, que el tope absorbe hasta 4.000,00.
  # Las milésimas que sobran se descartan con el tope y no se redondean al alza.
  definition result.general_investment_amount equals $20,000.01
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Cap_4000_Muy_Por_Encima:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Cap_4000_Muy_Por_Encima:
  # Complemento del caso 8: 20 % × 1.000.000,00 = 200.000,00, que el límite de 4.000 euros deja en
  # 4.000,00.
  definition result.general_investment_amount equals $1,000,000.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $4,000.00
```

## 5. Frontera del límite de 6.000 euros del art. 9.4 (sociedades universitarias)

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Cap_6000_U_Menos_001:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Cap_6000_U_Menos_001:
  # Caso 9. u − 0,01 del límite del art. 9.4: 30 % × 19.999,98 = 5.999,994 → 5.999,99.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $19,999.98
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $5,999.99
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Cap_6000_U_Exacto:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Cap_6000_U_Exacto:
  # Caso 10. u del límite: 30 % × 20.000,00 = 6.000,000, exactamente «un límite de 6.000 euros»
  # (art. 9.4).
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $20,000.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Cap_6000_U_Mas_001:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Cap_6000_U_Mas_001:
  # Caso 11. u + 0,01: 30 % × 20.000,01 = 6.000,003 → el tope deja 6.000,00 y descarta las
  # milésimas sin redondear al alza.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $20,000.01
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $6,000.00
```

## 6. Frontera del límite de 6.000 euros del art. 9.5 (sociedades laborales y cooperativas)

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Cap_6000_L_Menos_001:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Cap_6000_L_Menos_001:
  # Caso 12. u − 0,01 del límite del art. 9.5: 30 % × 19.999,98 = 5.999,994 → 5.999,99.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $19,999.98
  assertion result.company_investment_deduction = $5,999.99
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Cap_6000_L_Exacto:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Cap_6000_L_Exacto:
  # Caso 13. u del límite: 30 % × 20.000,00 = 6.000,000. El art. 9.5 remite al «porcentaje y
  # límite establecidos en el apartado 4», así que el tope es el mismo de 6.000 euros, y es propio
  # de esta base: no se comparte con la universitaria del caso 10.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $20,000.00
  assertion result.company_investment_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Cap_6000_L_Mas_001:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Cap_6000_L_Mas_001:
  # Caso 14. u + 0,01: 30 % × 20.000,01 = 6.000,003 → 6.000,00 por el tope.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $20,000.01
  assertion result.company_investment_deduction = $6,000.00
```

## 7. Redondeo único: la cadena se arrastra en `decimal` y se convierte una sola vez

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Redondeo_Unico_Tres_Milesimas:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Redondeo_Unico_Tres_Milesimas:
  # Caso 19. Los tres productos tienen milésimas: 20 % × 10.000,01 = 2.000,002; 30 % × 10.000,01 =
  # 3.000,003; 30 % × 10.000,01 = 3.000,003. Suma exacta 8.000,008 → 8.000,01 (ADR 003 §3.d.1, un
  # solo redondeo final). Redondear cada sumando antes de sumar daría 2.000,00 + 3.000,00 +
  # 3.000,00 = 8.000,00: el céntimo que separa las dos lecturas es el hallazgo que este caso busca.
  definition result.general_investment_amount equals $10,000.01
  definition result.university_or_research_company_investment_amount equals $10,000.01
  definition result.labour_company_or_cooperative_investment_amount equals $10,000.01
  assertion result.company_investment_deduction = $8,000.01
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Redondeo_Unico_Un_Sumando:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Redondeo_Unico_Un_Sumando:
  # Caso 20. Una sola base con milésimas: 20 % × 10.000,01 = 2.000,002 → 2.000,00 al céntimo
  # (mitad al alza, ADR 003 §3.d: aquí la fracción es 0,002 y baja). Las otras dos bases a 0,00.
  definition result.general_investment_amount equals $10,000.01
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Medio_Centimo_Al_Alza:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Medio_Centimo_Al_Alza:
  # Caso 21. Medio céntimo exacto en la suma: 20 % × 1.000,01 = 200,002 y 30 % × 1.000,01 =
  # 300,003; suma exacta 500,005, que es justo medio céntimo. ADR 003 §3.d fija el criterio de
  # `money` (y el de la AEAT): mitad al alza → 500,01.
  definition result.general_investment_amount equals $1,000.01
  definition result.university_or_research_company_investment_amount equals $1,000.01
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $500.01
```

## 8. Los tres límites son independientes y se suman

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Control_Tres_Topes:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Control_Tres_Topes:
  # Caso 22, el de control de la especificación congelada: con las tres cantidades muy por encima
  # de sus umbrales, cada límite se agota por su cuenta.
  # min(20 % × 30.000,00; 4.000,00) = min(6.000,00; 4.000,00) = 4.000,00   (art. 9.2)
  # min(30 % × 30.000,00; 6.000,00) = min(9.000,00; 6.000,00) = 6.000,00   (art. 9.4)
  # min(30 % × 30.000,00; 6.000,00) = min(9.000,00; 6.000,00) = 6.000,00   (art. 9.5)
  # 4.000,00 + 6.000,00 + 6.000,00 = 16.000,00, y NO 6.000,00 (un tope único sobre la suma) ni
  # 10.000,00 (un tope único de 6.000 sobre universitaria y laboral juntas más 4.000).
  definition result.general_investment_amount equals $30,000.00
  definition result.university_or_research_company_investment_amount equals $30,000.00
  definition result.labour_company_or_cooperative_investment_amount equals $30,000.00
  assertion result.company_investment_deduction = $16,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Control_Tres_Topes_Exactos:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Control_Tres_Topes_Exactos:
  # Caso 23. Las tres bases en el punto en que cada tope se agota exactamente: 20 % × 20.000,00 =
  # 4.000,000; 30 % × 20.000,00 = 6.000,000 (dos veces). Suma 16.000,000 → 16.000,00.
  definition result.general_investment_amount equals $20,000.00
  definition result.university_or_research_company_investment_amount equals $20,000.00
  definition result.labour_company_or_cooperative_investment_amount equals $20,000.00
  assertion result.company_investment_deduction = $16,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Tres_Topes_Por_Debajo:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Tres_Topes_Por_Debajo:
  # Caso 24. Las tres fronteras un céntimo por debajo, con importes que no dejan milésimas para que
  # el redondeo no se mezcle con la frontera: 20 % × 19.999,90 = 3.999,980; 30 % × 19.999,90 =
  # 5.999,970 (dos veces). Suma 15.999,920 → 15.999,92.
  definition result.general_investment_amount equals $19,999.90
  definition result.university_or_research_company_investment_amount equals $19,999.90
  definition result.labour_company_or_cooperative_investment_amount equals $19,999.90
  assertion result.company_investment_deduction = $15,999.92
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Tres_Topes_Por_Encima:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Tres_Topes_Por_Encima:
  # Caso 25. Las tres fronteras un céntimo por encima: 4.000,002 → 4.000,00; 6.000,003 → 6.000,00
  # (dos veces). Suma 16.000,000 → 16.000,00.
  definition result.general_investment_amount equals $20,000.01
  definition result.university_or_research_company_investment_amount equals $20,000.01
  definition result.labour_company_or_cooperative_investment_amount equals $20,000.01
  assertion result.company_investment_deduction = $16,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Un_Tope_Dos_Bases_Pequenas:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Un_Tope_Dos_Bases_Pequenas:
  # Caso 26. Solo la base general agota su tope: 20 % × 20.000,01 = 4.000,002 → 4.000,00 (art.
  # 9.2); 30 % × 1.000,00 = 300,000 (art. 9.4); 30 % × 1.000,00 = 300,000 (art. 9.5). Suma
  # 4.600,000 → 4.600,00.
  definition result.general_investment_amount equals $20,000.01
  definition result.university_or_research_company_investment_amount equals $1,000.00
  definition result.labour_company_or_cooperative_investment_amount equals $1,000.00
  assertion result.company_investment_deduction = $4,600.00
```

## 9. Clase de entrada `negative_money`: el suelo `$0` (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Tres_Bases_Negativas:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Tres_Bases_Negativas:
  # Caso 27. Las tres cantidades invertidas negativas (entrada fuera de dominio: no hay inversión
  # negativa). 20 % × (−5.000,00) = −1.000,00; 30 % × (−5.000,00) = −1.500,00 (dos veces). La suma
  # es negativa y el suelo la deja en 0,00: una deducción en cuota nunca minora al revés.
  definition result.general_investment_amount equals -$5,000.00
  definition result.university_or_research_company_investment_amount equals -$5,000.00
  definition result.labour_company_or_cooperative_investment_amount equals -$5,000.00
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Negativa_Solo_General:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Negativa_Solo_General:
  # Caso 28. Solo la base del 20 % es negativa: 20 % × (−5.000,00) = −1.000,00; las otras dos a
  # 0,00. Suma −1.000,000 → suelo 0,00.
  definition result.general_investment_amount equals -$5,000.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Negativa_Solo_Universitaria:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Negativa_Solo_Universitaria:
  # Caso 29. Solo la base universitaria es negativa: 30 % × (−1.000,00) = −300,000. Suma
  # −300,000 → suelo 0,00.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals -$1,000.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Negativa_Solo_Laboral:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Negativa_Solo_Laboral:
  # Caso 30. Solo la base laboral es negativa: 30 % × (−1.000,00) = −300,000. Suma −300,000 →
  # suelo 0,00.
  definition result.general_investment_amount equals $0.00
  definition result.university_or_research_company_investment_amount equals $0.00
  definition result.labour_company_or_cooperative_investment_amount equals -$1,000.00
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Un_Centimo_Negativo:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Un_Centimo_Negativo:
  # Caso 31. Un céntimo negativo en cada base, que es la frontera inferior del suelo $0:
  # 20 % × (−0,01) = −0,002; 30 % × (−0,01) = −0,003 (dos veces). Suma −0,008 → suelo 0,00, y no
  # −0,01 por redondeo del signo.
  definition result.general_investment_amount equals -$0.01
  definition result.university_or_research_company_investment_amount equals -$0.01
  definition result.labour_company_or_cooperative_investment_amount equals -$0.01
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Mixta_Una_Negativa:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Mixta_Una_Negativa:
  # Caso 32. Una base fuera de dominio y otra legítima: 20 % × 10.000,00 = 2.000,000 y 30 % ×
  # (−1.000,00) = −300,000. El suelo se aplica a cada sumando (ADR 003 §4.1): el sumando negativo
  # queda en 0,000 y la deducción legítima de la otra base no se ve reducida → 2.000,000 → 2.000,00.
  # Netear el sumando negativo daría 1.700,00, que dejaría que un error del llamador en una base
  # rebajara la deducción de otra: los tres tipos de inversión del art. 9 son independientes.
  definition result.general_investment_amount equals $10,000.00
  definition result.university_or_research_company_investment_amount equals -$1,000.00
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Negativa_Con_Dos_Topes:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Negativa_Con_Dos_Topes:
  # Caso 33. La base del 20 % negativa (20 % × (−1.000,00) = −200,000 → 0,000 por el suelo) y las
  # otras dos por encima de su tope: min(30 % × 20.000,00; 6.000,00) = 6.000,00 cada una. Suma
  # 12.000,000 → 12.000,00.
  definition result.general_investment_amount equals -$1,000.00
  definition result.university_or_research_company_investment_amount equals $20,000.00
  definition result.labour_company_or_cooperative_investment_amount equals $20,000.00
  assertion result.company_investment_deduction = $12,000.00
```

```catala
#[test]
declaration scope Test_W2CA15_Oracle_Art9_Mixta_General_Negativa_Con_Tope_U:
  output result scope Canarias_company_investment_deduction.CanariasCompanyInvestmentDeduction
scope Test_W2CA15_Oracle_Art9_Mixta_General_Negativa_Con_Tope_U:
  # Caso 34. La base del 20 % muy negativa: 20 % × (−20.000,00) = −4.000,000, que el suelo deja en
  # 0,000 (y no en −4.000,00, que tampoco podría toparse en +4.000,00). La base universitaria un
  # céntimo por debajo de su frontera: 30 % × 19.999,98 = 5.999,994 → 5.999,99. Salida 5.999,99.
  definition result.general_investment_amount equals -$20,000.00
  definition result.university_or_research_company_investment_amount equals $19,999.98
  definition result.labour_company_or_cooperative_investment_amount equals $0.00
  assertion result.company_investment_deduction = $5,999.99
```
