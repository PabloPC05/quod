> Using Cantabria_investment_deductions

# Tests (Oracle) — W2-CB-12 Deducción por inversión en acciones de nuevas entidades y deducciones por inversiones o donaciones a entidades de la Economía Social (arts. 2.6 y 2.12)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §2 y §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que la implementación o la especificación congelada no reproducen el BOE, y se escala con
el cierre JSON del ticket, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), art. 2.6 (líneas 176-207) y art. 2.12 (líneas 298-337).
La interfaz que se prueba es la `catala-metadata` congelada por el Planner (huella
`043606a609196c10d3905c4742ff51d1298ab33f94117bdf1361a0361f571c17`):

- `CantabriaNewCompanyInvestmentDeduction`: `company_share_investment_amount content money`,
  `internal deduction_before_cap content decimal`,
  `output new_company_investment_deduction content money`.
- `CantabriaSocialEconomyDeduction`: `partnership_contributions content money`,
  `donations_for_economic_activity content money`,
  `donations_for_promotion_and_dissemination content money`,
  `internal deduction_before_cap content decimal`,
  `output social_economy_deduction content money`.

## 0. Texto de los dos preceptos (cita literal)

**Art. 2.6, líneas 176-207 de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md`:**

```text
6\. Deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación.

1\. Los contribuyentes podrán aplicar una deducción del 15% de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles que revistan la forma de Sociedad Anónima, Sociedad de Responsabilidad Limitada, Sociedad Anónima Laboral o Sociedad de Responsabilidad Limitada Laboral y que tengan la consideración de PYMES de acuerdo con la definición de las mismas dada por la Recomendación de la Comisión Europea de 6 de mayo de 2003.

2\. El límite de deducción aplicable será de 1.000 euros anuales.

3\. Para la aplicación de la deducción deberán cumplirse los siguientes requisitos:

a) Que, como consecuencia de la participación adquirida por el contribuyente, computada junto con la que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de parentesco, en línea recta o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no se llegue a poseer durante ningún día del año natural más del 40% del total del capital social de la entidad o de sus derechos de voto.

b) Que dicha participación se mantenga un mínimo de tres años.

c) Que la entidad de la que se adquieran las acciones o participaciones cumpla los siguientes requisitos:

1\. Que tenga su domicilio social y fiscal en la Comunidad Autónoma de Cantabria.

2\. Que desarrolle una actividad económica. A estos efectos no se considerará que desarrolla una actividad económica cuando tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4.ocho.dos.a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

3\. Que, para el caso en que la inversión efectuada corresponda a la constitución de la entidad, desde el primer ejercicio fiscal esta cuente, al menos, con una persona contratada, a jornada completa, dada de alta en la Seguridad Social y residente en la Comunidad Autónoma de Cantabria.

4\. Que, para el caso en que la inversión efectuada corresponda a una ampliación de capital de la entidad, dicha entidad hubiera sido constituida dentro de los tres años anteriores a la ampliación de capital y que la plantilla media de la entidad durante los dos ejercicios fiscales posteriores al de la ampliación se incremente respecto de la plantilla media que tuviera en los doce meses anteriores al menos en una persona con los requisitos anteriores, y dicho incremento se mantenga durante al menos otros veinticuatro meses.

Para el cálculo de la plantilla media total de la entidad y de su incremento se tomarán las personas empleadas en los términos que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación a la jornada completa.

d) El contribuyente o la contribuyente puede formar parte del consejo de administración de la sociedad en la que ha materializado la inversión, pero en ningún caso puede llevar a cabo funciones ejecutivas o de dirección. Tampoco puede mantener una relación laboral con la entidad objeto de la inversión.

e) Las operaciones en las que sea aplicable la deducción deben formalizarse en escritura pública, en la cual debe especificarse la identidad de los inversores y el importe de la respectiva inversión.

f) Los requisitos establecidos por los apartados a y d del artículo 3 así como en los puntos 1, 2 y 3 del apartado c del mismo artículo, deben cumplirse durante un período mínimo de tres años a partir de la fecha de efectividad del acuerdo de ampliación de capital o constitución que origine el derecho a la deducción.

4\. El incumplimiento de los requisitos y las condiciones establecidos comporta la pérdida del beneficio fiscal y el contribuyente o la contribuyente debe incluir en la declaración del impuesto correspondiente al ejercicio en el que se ha producido el incumplimiento la parte del impuesto que se ha dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengados.
```

**Art. 2.12, líneas 298-337 de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md`:**

```text
12\. Los contribuyentes podrán aplicar las siguientes deducciones por inversiones o donaciones a entidades de la Economía Social establecidas en Cantabria.

a) El 20 por 100 de las cantidades invertidas durante el ejercicio en las aportaciones realizadas con la finalidad de ser socio en entidades que formen parte de la Economía Social a que se refiere el apartado siguiente.

b) El 50 % de las cantidades donadas, con carácter irrevocable, a entidades que formen parte de la Economía social para el desarrollo de actividades económicas tanto nuevas como de afianzamiento de las ya realizadas.

c) El 25 % de las cantidades donadas, con carácter irrevocable, a entidades que formen parte de la Economía social para la realización de actividades de fomento y difusión de la Economía social, en los términos previstos en el artículo 8 de la Ley 5/2011, de 29 de marzo, de Economía Social (BOE del 30).

2\. Límite conjunto: El importe máximo de los tres supuestos contemplados de esta deducción es de 3.000 euros, tanto en tributación individual como en tributación conjunta, y sin que ninguna cantidad pueda ser objeto de deducción simultáneamente en dos o más de las modalidades de esta deducción.

Requisitos y otras condiciones para la aplicación de la deducción.

3\. La aplicación de esta deducción está sujeta al cumplimiento de los requisitos y condiciones siguientes.

a) La participación alcanzada por el contribuyente computado junto con las del cónyuge o personas unidas por razón de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no podrá ser superior al 40 por 100 del capital de la entidad objeto de la inversión o donación.

b) La entidad en la que debe materializarse la inversión o donación tendrá que cumplir los siguientes requisitos:

1.º Formar parte de la economía social, en los términos previstos en la Ley 5/2011, de 29 de marzo, de Economía Social y estar inscrita en los registros o catálogos establecidos que reconozcan la condición de entidad de economía social.

2.º Tener su domicilio social y fiscal en Cantabria.

3.º Contar, en promedio anual, con una persona ocupada con contrato laboral y a jornada completa, y dada de alta en el régimen general de la Seguridad Social.

Los requisitos establecidos en los puntos 1.º, 2.º y 3.º anteriores deberán cumplirse durante un periodo mínimo de tres años a contar desde la aportación o donación.

4\. Las operaciones en las que sea de aplicación la deducción deberán formalizarse en escritura pública, en la que se hará constar la identidad de los inversores y el importe de la inversión respectiva.

5\. Para tener derecho a esta deducción se debe acreditar la efectividad de la donación y el valor de la misma mediante certificación emitida por la entidad donataria.

6\. Las entregas o donaciones que forman la base de esta deducción deberán realizarse mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las entidades que reciban la donación.

En ningún caso, darán derecho a practicar esta deducción las aportaciones o donaciones satisfechas mediante entregas de dinero en efectivo.

7\. En el caso de la modalidad 12.a, la participación en el capital adquirido como consecuencia de la inversión realizada, habrá de mantenerse en el régimen de patrimonio del contribuyente durante un período mínimo de cinco años.

8\. El incumplimiento de los requisitos y condiciones establecidos en los apartados anteriores comportará la pérdida del beneficio fiscal y, en tal caso, el contribuyente deberá incluir en la declaración del impuesto correspondiente al ejercicio en que se haya producido el incumplimiento la parte del impuesto que se hubiera dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengados.

9\. Esta deducción será incompatible, para las mismas inversiones, con las deducciones “Por donativos a fundaciones o al Fondo Cantabria Coopera.” y “Deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación”.
```

## 1. Reglas de traducción aplicadas

| Fórmula del BOE | Operador / cálculo | Fuente |
| :--- | :--- | :--- |
| «una deducción del 15% de las cantidades invertidas» (art. 2.6.1) | `deduction_before_cap = decimal of company_share_investment_amount × 15%` | lectura literal |
| «El límite de deducción aplicable será de 1.000 euros anuales» (art. 2.6.2) | `min(deduction_before_cap, 1.000,00)` sobre el importe ya redondeado al céntimo | lectura literal; Manual 2025 precisa «tanto en tributación individual como en conjunta» |
| «El 20 por 100 de las cantidades invertidas … en las aportaciones realizadas con la finalidad de ser socio» (art. 2.12.a) | `× 20%` | lectura literal («20 por 100» = 20 %) |
| «El 50 % de las cantidades donadas, con carácter irrevocable, … para el desarrollo de actividades económicas» (art. 2.12.b) | `× 50%` | lectura literal |
| «El 25 % de las cantidades donadas, con carácter irrevocable, … para … fomento y difusión» (art. 2.12.c) | `× 25%` | lectura literal |
| «El importe máximo de los tres supuestos contemplados de esta deducción es de 3.000 euros» (art. 2.12.2) | el tope se aplica a la **suma** de los tres sumandos, no a cada modalidad | «límite conjunto» y «el importe máximo de los tres supuestos» |
| Redondeo | la cadena se arrastra en `decimal` y se convierte a `money` una sola vez, al céntimo más próximo y mitad al alza | ADR 003 §3.c.1, §3.d.1 y §3.d.2 (no se trunca) |
| Suelo de la deducción | toda deducción en cuota se acota en `$0`, y el suelo se aplica a **cada sumando** del art. 2.12 por separado | ADR 003 §4.1 (regla de las deducciones de la Oleada 2) |

### 1.1 Cómo se leen las fronteras de un porcentaje

Los cuatro umbrales del backlog (15 %, 20 %, 50 % y 25 %) son **tipos fijos**, no importes: la ley no
dice «a partir de» ni «hasta», de modo que no existe un `u − 0.01` sobre la base que cambie el tipo.
La frontera observable de cada uno es la del **importe que hace tocar el tope** con ese tipo, y es la
que se prueba:

| Tipo | Tope | Base en la que el producto toca el tope | Casos |
| :--- | ---: | ---: | :--- |
| 15 % (art. 2.6) | 1.000,00 | 1.000 ÷ 0,15 = 6.666,666… | §4.1 a §4.6 |
| 20 % (art. 2.12.a) | 3.000,00 | 3.000 ÷ 0,20 = 15.000,00 | §8.1 |
| 50 % (art. 2.12.b) | 3.000,00 | 3.000 ÷ 0,50 = 6.000,00 | §8.2 |
| 25 % (art. 2.12.c) | 3.000,00 | 3.000 ÷ 0,25 = 12.000,00 | §8.3 |

Como la base es `money` con dos decimales, el punto donde el redondeo cruza el tope no cae en una
base redonda: en el art. 2.6 la deducción redondeada alcanza 1.000,00 a partir de una base de
6.666,64 (6.666,63 × 0,15 = 999,9945 → 999,99; 6.666,64 × 0,15 = 999,996 → 1.000,00). Los dos casos
se prueban (§4.1 y §4.2) porque un modelo que redondee antes de aplicar el tope, o que aplique el
tope antes de redondear, se separa en uno de los dos.

### 1.2 Lo que este ticket no tiene

1. **No hay escala.** Ni el art. 2.6 ni el art. 2.12 traen tramos, tipos progresivos ni columna
   «cuota íntegra»: son un tipo fijo con tope (2.6) y tres tipos fijos con tope conjunto (2.12). La
   comprobación de la columna «cuota íntegra» del cuadro del BOE (ADR 003 §1.2) **no se aplica** aquí,
   y en su lugar se comprueban las fronteras de los cuatro tipos y de los dos topes.
2. **No hay `label` ni `exception`.** La `catala-metadata` congelada no publica ninguno: la
   incompatibilidad del art. 2.12.9 (con el art. 2.4 y con la propia deducción del art. 2.6) la
   resuelve el llamador entregando `$0` en la deducción que no aplica (ADR 004 §2), de modo que no hay
   cadena de excepciones que probar dentro del scope. Queda registrado como duda en el cierre JSON.
3. **No hay listas, ni fechas, ni divisores.** Las cinco entradas son `money` y no se divide por
   ninguna de ellas, así que las clases de entrada `empty_and_singleton_list`, `boundary_dates` y
   `zero_divisor` no son aplicables a esta interfaz; el backlog solo declara `negative_money`, que se
   cubre en §5 (art. 2.6) y §9 (art. 2.12). No se inventan casos de clases que la interfaz no admite.
4. **Los requisitos subjetivos y de la entidad son precondiciones del llamador** (art. 2.6.3.a a f) y
   art. 2.12.3 a 7): participación no superior al 40 %, tres o cinco años de mantenimiento, domicilio
   en Cantabria, forma societaria y condición de PYME, plantilla, escritura pública, certificación de
   la donación y medio de pago distinto del efectivo. Ninguno llega al scope como campo, y por tanto
   no se prueban aquí: se prueban en el cierre del art. 77.1.b) y en el contrato del llamador.

## 2. Aritmética a mano

### 2.1 Art. 2.6 — 15 % y tope de 1.000 euros

| Caso | `company_share_investment_amount` | Producto exacto (× 0,15) | Redondeo al céntimo | Aplicación del tope | Deducción |
| :--- | ---: | ---: | ---: | :--- | ---: |
| §3.1 | 0,00 | 0 | 0,00 | — | `0,00` |
| §3.2 | 0,03 | 0,0045 | 0,00 | — | `0,00` |
| §3.3 | 0,04 | 0,006 | 0,01 | — | `0,01` |
| §3.4 | 0,10 | 0,015 | 0,02 (mitad al alza) | — | `0,02` |
| §3.5 | 0,30 | 0,045 | 0,05 (mitad al alza) | — | `0,05` |
| §3.6 | 1.000,00 | 150,00 | 150,00 | no | `150,00` |
| §3.7 | 3.000,00 | 450,00 | 450,00 | no | `450,00` |
| §4.1 | 6.666,63 | 999,9945 | 999,99 | no | `999,99` |
| §4.2 | 6.666,64 | 999,996 | 1.000,00 | no (igual al tope) | `1.000,00` |
| §4.3 | 6.666,65 | 999,9975 | 1.000,00 | no (igual al tope) | `1.000,00` |
| §4.4 | 6.666,74 | 1.000,011 | 1.000,01 | sí | `1.000,00` |
| §4.5 | 10.000,00 | 1.500,00 | 1.500,00 | sí | `1.000,00` |
| §4.6 | 100.000,00 | 15.000,00 | 15.000,00 | sí | `1.000,00` |
| §5.1 | −1.000,00 | −150,00 | — acotado en 0 | — | `0,00` |
| §5.2 | −0,01 | −0,0015 | — acotado en 0 | — | `0,00` |
| §5.3 | −100.000,00 | −15.000,00 | — acotado en 0 | — | `0,00` |

Los casos que discriminan el modelo son cuatro:

- **§3.4 y §3.5** fijan el sentido del redondeo: 0,10 × 0,15 = 0,015 y 0,30 × 0,15 = 0,045 son
  mitades exactas de céntimo. Con «mitad al alza» (ADR 003 §3.d.1) dan 0,02 y 0,05; truncando darían
  0,01 y 0,04.
- **§4.1 frente a §4.2** fija dónde cruza el redondeo el tope: 999,99 frente a 1.000,00 con una base
  que solo cambia un céntimo.
- **§4.4** es el `u + 0,01` del tope medido en la deducción antes del tope: 6.666,74 × 0,15 =
  1.000,011 → 1.000,01, que el tope recorta a 1.000,00. Sin tope el resultado sería 1.000,01.
- **§4.6** fija que el tope es un tope y no un tipo: 15.000,00 de producto legal acaba en 1.000,00.

### 2.2 Art. 2.12 — 20 %, 50 % y 25 % con tope conjunto de 3.000 euros

| Caso | Aportaciones (20 %) | Donaciones actividad (50 %) | Donaciones fomento (25 %) | Suma exacta | Redondeo | Tope | Deducción |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- | ---: |
| §6.1 | 0,00 → 0 | 0,00 → 0 | 0,00 → 0 | 0 | 0,00 | no | `0,00` |
| §6.2 | 0,02 → 0,004 | 0 | 0 | 0,004 | 0,00 | no | `0,00` |
| §6.3 | 0,03 → 0,006 | 0 | 0 | 0,006 | 0,01 | no | `0,01` |
| §6.4 | 1.000,00 → 200,00 | 0 | 0 | 200,00 | 200,00 | no | `200,00` |
| §6.5 | 0 | 1.000,00 → 500,00 | 0 | 500,00 | 500,00 | no | `500,00` |
| §6.6 | 0 | 0 | 1.000,00 → 250,00 | 250,00 | 250,00 | no | `250,00` |
| §6.7 | 1.000,00 → 200,00 | 1.000,00 → 500,00 | 1.000,00 → 250,00 | 950,00 | 950,00 | no | `950,00` |
| §6.8 | 0,01 → 0,002 | 0,01 → 0,005 | 0 | 0,007 | 0,01 | no | `0,01` |
| §7.1 | 0 | 0,01 → 0,005 | 0,02 → 0,005 | 0,010 | 0,01 | no | `0,01` |
| §7.2 | 1.234,56 → 246,912 | 2.345,67 → 1.172,835 | 3.456,78 → 864,195 | 2.283,942 | 2.283,94 | no | `2.283,94` |
| §8.1 | 15.000,00 → 3.000,00 | 0 | 0 | 3.000,00 | 3.000,00 | no (igual al tope) | `3.000,00` |
| §8.2 | 0 | 6.000,00 → 3.000,00 | 0 | 3.000,00 | 3.000,00 | no (igual al tope) | `3.000,00` |
| §8.3 | 0 | 0 | 12.000,00 → 3.000,00 | 3.000,00 | 3.000,00 | no (igual al tope) | `3.000,00` |
| §8.4 | 4.999,95 → 999,99 | 2.000,00 → 1.000,00 | 4.000,00 → 1.000,00 | 2.999,99 | 2.999,99 | no | `2.999,99` |
| §8.5 | 5.000,00 → 1.000,00 | 2.000,00 → 1.000,00 | 4.000,00 → 1.000,00 | 3.000,00 | 3.000,00 | sí (igual al tope) | `3.000,00` |
| §8.6 | 5.000,05 → 1.000,01 | 2.000,00 → 1.000,00 | 4.000,00 → 1.000,00 | 3.000,01 | 3.000,01 | sí | `3.000,00` |
| §8.7 | 0 | 0 | 11.999,96 → 2.999,99 | 2.999,99 | 2.999,99 | no | `2.999,99` |
| §8.8 | 0 | 0 | 12.000,04 → 3.000,01 | 3.000,01 | 3.000,01 | sí | `3.000,00` |
| §8.9 | 100.000,00 → 20.000,00 | 100.000,00 → 50.000,00 | 100.000,00 → 25.000,00 | 95.000,00 | 95.000,00 | sí | `3.000,00` |
| §9.1 | −1.000,00 → −200,00 → 0 | 0 | 0 | 0 | 0,00 | no | `0,00` |
| §9.2 | −1.000,00 → 0 | 100,00 → 50,00 | −4.000,00 → −1.000,00 → 0 | 50,00 | 50,00 | no | `50,00` |
| §9.3 | 0 | 0 | −0,01 → −0,0025 → 0 | 0 | 0,00 | no | `0,00` |
| §9.4 | −100.000,00 → 0 | 100,00 → 50,00 | 0 | 50,00 | 50,00 | no | `50,00` |

Las tres discriminaciones del art. 2.12:

- **§7.1 y §7.2** fijan el **redondeo único sobre la suma** (ADR 003 §3.c.1 y §3.d.1). En §7.1 los
  dos sumandos valen medio céntimo cada uno: la suma exacta es 0,010 y da 0,01, mientras que redondear
  sumando a sumando daría 0,01 + 0,01 = 0,02. En §7.2 la suma exacta es 2.283,942 → 2.283,94, y
  redondear cada modalidad daría 246,91 + 1.172,84 + 864,20 = 2.283,95.
- **§8.1 a §8.3** fijan que el tope se alcanza igual por las tres vías: cada modalidad, por sí sola,
  puede llevar la deducción a 3.000,00, porque el tope es conjunto y no por modalidad.
- **§9.2 frente a §9.4** fijan el suelo por sumando: con aportaciones de −1.000,00 y una donación de
  100,00 el resultado es 50,00, no 0,00. Sumar primero (−200,00 + 50,00 = −150,00) y acotar después
  daría 0,00.

## 3. Art. 2.6 — el 15 % de la cantidad invertida

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Zero_Investment:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Zero_Investment:
  # Art. 2.6.1: sin «cantidades invertidas» no hay base de la deducción.
  # Cálculo: 0,00 × 0,15 = 0 → 0,00.
  definition result.company_share_investment_amount equals $0.00
  assertion result.new_company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_First_Cent_Below:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_First_Cent_Below:
  # Art. 2.6.1: base de tres céntimos. El 15 % es 0,45 céntimos, por debajo del medio céntimo.
  # Cálculo: 0,03 × 0,15 = 0,0045 → 0,00 al céntimo más próximo.
  definition result.company_share_investment_amount equals $0.03
  assertion result.new_company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_First_Cent:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_First_Cent:
  # Art. 2.6.1: base de cuatro céntimos. El 15 % es 0,6 céntimos, ya por encima del medio céntimo.
  # Cálculo: 0,04 × 0,15 = 0,006 → 0,01. Es el primer céntimo de deducción.
  definition result.company_share_investment_amount equals $0.04
  assertion result.new_company_investment_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Half_Cent_Up_Ten:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Half_Cent_Up_Ten:
  # Art. 2.6.1 con la regla de redondeo de ADR 003 §3.d.1 (céntimo más próximo, mitad al alza).
  # Cálculo: 0,10 × 0,15 = 0,015 exacto → 0,02. Truncar daría 0,01.
  definition result.company_share_investment_amount equals $0.10
  assertion result.new_company_investment_deduction = $0.02
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Half_Cent_Up_Thirty:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Half_Cent_Up_Thirty:
  # Art. 2.6.1: segunda mitad exacta de céntimo, sobre un producto mayor.
  # Cálculo: 0,30 × 0,15 = 0,045 exacto → 0,05. Truncar daría 0,04.
  definition result.company_share_investment_amount equals $0.30
  assertion result.new_company_investment_deduction = $0.05
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Percent_On_Thousand:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Percent_On_Thousand:
  # Art. 2.6.1: «una deducción del 15%». Un tipo del 20 % (el de otro precepto, art. 2.12.a),
  # daría 200,00 y dejaría fuera el caso.
  # Cálculo: 1.000,00 × 0,15 = 150,00, por debajo del tope de 1.000,00.
  definition result.company_share_investment_amount equals $1,000.00
  assertion result.new_company_investment_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Percent_On_Three_Thousand:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Percent_On_Three_Thousand:
  # Art. 2.6.1: el tipo del 15 % se aplica a la base, sin escalones ni cuantías fijas.
  # Cálculo: 3.000,00 × 0,15 = 450,00, todavía por debajo del tope.
  definition result.company_share_investment_amount equals $3,000.00
  assertion result.new_company_investment_deduction = $450.00
```

## 4. Art. 2.6.2 — el tope anual de 1.000 euros y su frontera

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Cap_Below_By_Cent:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Cap_Below_By_Cent:
  # Art. 2.6.2: «El límite de deducción aplicable será de 1.000 euros». La base que da justo el tope
  # es 1.000 ÷ 0,15 = 6.666,666…; un céntimo por debajo el producto redondeado se queda en 999,99.
  # Cálculo: 6.666,63 × 0,15 = 999,9945 → 999,99 (u - 0,01 del tope en la deducción).
  definition result.company_share_investment_amount equals $6,666.63
  assertion result.new_company_investment_deduction = $999.99
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Cap_Crossing_Cent:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Cap_Crossing_Cent:
  # Art. 2.6.2: la deducción redondeada alcanza el tope en la base de 6.666,64 (un céntimo más que
  # el caso anterior), porque 999,996 redondea a 1.000,00.
  # Cálculo: 6.666,64 × 0,15 = 999,996 → 1.000,00 (u exacta del tope).
  definition result.company_share_investment_amount equals $6,666.64
  assertion result.new_company_investment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Cap_At_Cent_Above:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Cap_At_Cent_Above:
  # Art. 2.6.2: la base de 6.666,65 sigue dando el tope tras redondear, no un importe superior.
  # Cálculo: 6.666,65 × 0,15 = 999,9975 → 1.000,00.
  definition result.company_share_investment_amount equals $6,666.65
  assertion result.new_company_investment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Cap_Above_By_Cent:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Cap_Above_By_Cent:
  # Art. 2.6.2: u + 0,01 del tope medido en la deducción antes del tope. La deducción antes del tope
  # es $1,000.01 y el límite la recorta a $1,000.00.
  # Cálculo: 6.666,74 × 0,15 = 1.000,011 → 1.000,01 → tope 1.000,00.
  definition result.company_share_investment_amount equals $6,666.74
  assertion result.new_company_investment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Cap_Binds_On_Ten_Thousand:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Cap_Binds_On_Ten_Thousand:
  # Art. 2.6.2: el límite es un tope y no un tipo. Sin tope la deducción sería 1.500,00.
  # Cálculo: 10.000,00 × 0,15 = 1.500,00 → tope 1.000,00.
  definition result.company_share_investment_amount equals $10,000.00
  assertion result.new_company_investment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Cap_Binds_On_Hundred_Thousand:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Cap_Binds_On_Hundred_Thousand:
  # Art. 2.6.2: el tope es anual y por declaración, con independencia del tamaño de la inversión.
  # Cálculo: 100.000,00 × 0,15 = 15.000,00 → tope 1.000,00.
  definition result.company_share_investment_amount equals $100,000.00
  assertion result.new_company_investment_deduction = $1,000.00
```

## 5. Art. 2.6 — clase de entrada `negative_money`

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Negative_Investment:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Negative_Investment:
  # Clase `negative_money`: importe negativo literal. Una deducción en cuota es una minoración y su
  # importe nunca es negativo (ADR 003 §4.1).
  # Cálculo: −1.000,00 × 0,15 = −150,00 → acotado en 0 → 0,00.
  definition result.company_share_investment_amount equals -$1,000.00
  assertion result.new_company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Negative_Cent:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Negative_Cent:
  # Clase `negative_money`: el importe negativo más pequeño posible en `money`, para que el suelo se
  # aplique por el signo y no por la magnitud.
  # Cálculo: −0,01 × 0,15 = −0,0015 → acotado en 0 → 0,00.
  definition result.company_share_investment_amount equals -$0.01
  assertion result.new_company_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_NewCompany_Negative_Huge:
  output result scope Cantabria_investment_deductions.CantabriaNewCompanyInvestmentDeduction
scope Test_Oracle_Cantabria_W2CB12_NewCompany_Negative_Huge:
  # Clase `negative_money`: un negativo cuya magnitud supera el tope. Ni el suelo ni el tope pueden
  # convertirlo en un importe positivo.
  # Cálculo: −100.000,00 × 0,15 = −15.000,00 → acotado en 0 → 0,00.
  definition result.company_share_investment_amount equals -$100,000.00
  assertion result.new_company_investment_deduction = $0.00
```

## 6. Art. 2.12.a), b) y c) — los tres tipos, uno por uno

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_All_Zero:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_All_Zero:
  # Art. 2.12, letras a), b) y c): sin aportaciones ni donaciones no hay deducción.
  # Cálculo: 0 × 0,20 + 0 × 0,50 + 0 × 0,25 = 0 → 0,00.
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  assertion result.social_economy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_First_Cent_Below:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_First_Cent_Below:
  # Art. 2.12.a): «El 20 por 100». Con dos céntimos el producto son 0,4 céntimos.
  # Cálculo: 0,02 × 0,20 = 0,004 → 0,00.
  definition result.partnership_contributions equals $0.02
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  assertion result.social_economy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_First_Cent:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_First_Cent:
  # Art. 2.12.a): con tres céntimos el producto son 0,6 céntimos y ya redondea a un céntimo.
  # Cálculo: 0,03 × 0,20 = 0,006 → 0,01.
  definition result.partnership_contributions equals $0.03
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  assertion result.social_economy_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Twenty_Percent:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Twenty_Percent:
  # Art. 2.12.a): «El 20 por 100 de las cantidades invertidas […] en las aportaciones realizadas con
  # la finalidad de ser socio». Un 15 % (art. 2.6) daría 150,00.
  # Cálculo: 1.000,00 × 0,20 = 200,00.
  definition result.partnership_contributions equals $1,000.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  assertion result.social_economy_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Fifty_Percent:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Fifty_Percent:
  # Art. 2.12.b): «El 50 % de las cantidades donadas […] para el desarrollo de actividades
  # económicas». Un 25 % (letra c) daría 250,00.
  # Cálculo: 1.000,00 × 0,50 = 500,00.
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $1,000.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  assertion result.social_economy_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Twenty_Five_Percent:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Twenty_Five_Percent:
  # Art. 2.12.c): «El 25 % de las cantidades donadas […] para la realización de actividades de
  # fomento y difusión de la Economía social».
  # Cálculo: 1.000,00 × 0,25 = 250,00.
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $1,000.00
  assertion result.social_economy_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Three_Modalities:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Three_Modalities:
  # Art. 2.12: las tres letras son acumulativas («las siguientes deducciones»), cada una con su tipo.
  # Cálculo: 200,00 + 500,00 + 250,00 = 950,00, por debajo del tope conjunto de 3.000,00.
  definition result.partnership_contributions equals $1,000.00
  definition result.donations_for_economic_activity equals $1,000.00
  definition result.donations_for_promotion_and_dissemination equals $1,000.00
  assertion result.social_economy_deduction = $950.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Half_Cent_Up:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Half_Cent_Up:
  # Art. 2.12, letras a) y b): suma de dos productos por debajo del céntimo, con mitad al alza
  # (ADR 003 §3.d.1).
  # Cálculo: 0,01 × 0,20 = 0,002; 0,01 × 0,50 = 0,005; suma exacta 0,007 → 0,01.
  definition result.partnership_contributions equals $0.01
  definition result.donations_for_economic_activity equals $0.01
  definition result.donations_for_promotion_and_dissemination equals $0.00
  assertion result.social_economy_deduction = $0.01
```

## 7. Art. 2.12 — un solo redondeo sobre la suma conjunta

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Single_Rounding_Two_Half_Cents:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Single_Rounding_Two_Half_Cents:
  # Art. 2.12 con ADR 003 §3.c.1 y §3.d.1: la cadena se arrastra en `decimal` y se redondea una sola
  # vez al final. Dos sumandos de medio céntimo exacto suman un céntimo, no dos.
  # Cálculo: 0,01 × 0,50 = 0,005; 0,02 × 0,25 = 0,005; suma 0,010 → 0,01.
  # (Redondeando sumando a sumando saldría 0,01 + 0,01 = 0,02.)
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $0.01
  definition result.donations_for_promotion_and_dissemination equals $0.02
  assertion result.social_economy_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Single_Rounding_Three_Modalities:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Single_Rounding_Three_Modalities:
  # Art. 2.12 con ADR 003 §3.c.1: una sola conversión a `money` para la suma conjunta de las tres
  # modalidades. Suma exacta 2.283,942 → 2.283,94; redondeando cada modalidad, 246,91 + 1.172,84 +
  # 864,20 = 2.283,95.
  # Cálculo: 1.234,56 × 0,20 = 246,912; 2.345,67 × 0,50 = 1.172,835;
  #          3.456,78 × 0,25 = 864,195; total 2.283,942 → 2.283,94.
  definition result.partnership_contributions equals $1,234.56
  definition result.donations_for_economic_activity equals $2,345.67
  definition result.donations_for_promotion_and_dissemination equals $3,456.78
  assertion result.social_economy_deduction = $2,283.94
```

## 8. Art. 2.12.2 — el límite conjunto de 3.000 euros y su frontera

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Cap_Reached_By_Twenty_Percent:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Cap_Reached_By_Twenty_Percent:
  # Art. 2.12.2: el tope es conjunto, no por modalidad, y la letra a) puede agotarlo por sí sola.
  # La base que da justo 3.000,00 al 20 % es 3.000 ÷ 0,20 = 15.000,00.
  # Cálculo: 15.000,00 × 0,20 = 3.000,00 (igual al tope, no se recorta).
  definition result.partnership_contributions equals $15,000.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  assertion result.social_economy_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Cap_Reached_By_Fifty_Percent:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Cap_Reached_By_Fifty_Percent:
  # Art. 2.12.2 con la letra b): la base que da justo 3.000,00 al 50 % es 6.000,00.
  # Cálculo: 6.000,00 × 0,50 = 3.000,00 (igual al tope).
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $6,000.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  assertion result.social_economy_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Cap_Reached_By_Twenty_Five_Percent:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Cap_Reached_By_Twenty_Five_Percent:
  # Art. 2.12.2 con la letra c): la base que da justo 3.000,00 al 25 % es 12.000,00.
  # Cálculo: 12.000,00 × 0,25 = 3.000,00 (igual al tope).
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $12,000.00
  assertion result.social_economy_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Joint_Cap_Below_By_Cent:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Joint_Cap_Below_By_Cent:
  # Art. 2.12.2: u - 0,01 del tope conjunto. La suma exacta es 2.999,99 y no hay recorte.
  # Cálculo: 4.999,95 × 0,20 = 999,99; 2.000,00 × 0,50 = 1.000,00;
  #          4.000,00 × 0,25 = 1.000,00; total 2.999,99.
  definition result.partnership_contributions equals $4,999.95
  definition result.donations_for_economic_activity equals $2,000.00
  definition result.donations_for_promotion_and_dissemination equals $4,000.00
  assertion result.social_economy_deduction = $2,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Joint_Cap_At_Three_Thousand:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Joint_Cap_At_Three_Thousand:
  # Art. 2.12.2: u exacta del tope conjunto, sin que el tope recorte nada.
  # Cálculo: 5.000,00 × 0,20 = 1.000,00; 2.000,00 × 0,50 = 1.000,00;
  #          4.000,00 × 0,25 = 1.000,00; total 3.000,00 → 3.000,00.
  definition result.partnership_contributions equals $5,000.00
  definition result.donations_for_economic_activity equals $2,000.00
  definition result.donations_for_promotion_and_dissemination equals $4,000.00
  assertion result.social_economy_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Joint_Cap_Above_By_Cent:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Joint_Cap_Above_By_Cent:
  # Art. 2.12.2: u + 0,01 del tope conjunto. La suma antes del tope es 3.000,01 y el límite la
  # recorta a 3.000,00.
  # Cálculo: 5.000,05 × 0,20 = 1.000,01; 2.000,00 × 0,50 = 1.000,00;
  #          4.000,00 × 0,25 = 1.000,00; total 3.000,01 → tope 3.000,00.
  definition result.partnership_contributions equals $5,000.05
  definition result.donations_for_economic_activity equals $2,000.00
  definition result.donations_for_promotion_and_dissemination equals $4,000.00
  assertion result.social_economy_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Cap_Above_By_Cent_One_Modality:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Cap_Above_By_Cent_One_Modality:
  # Art. 2.12.2 con una sola modalidad: la suma antes del tope es 3.000,01 y el límite recorta.
  # Cálculo: 12.000,04 × 0,25 = 3.000,01 → tope 3.000,00.
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $12,000.04
  assertion result.social_economy_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Cap_Below_By_Cent_One_Modality:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Cap_Below_By_Cent_One_Modality:
  # Art. 2.12.2 con una sola modalidad: un céntimo de base por debajo del tope no se recorta.
  # Cálculo: 11.999,96 × 0,25 = 2.999,99 → 2.999,99.
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $11,999.96
  assertion result.social_economy_deduction = $2,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Cap_Binds_On_Large_Amounts:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Cap_Binds_On_Large_Amounts:
  # Art. 2.12.2: «El importe máximo de los tres supuestos contemplados de esta deducción es de 3.000
  # euros». Sin tope la deducción sería 95.000,00.
  # Cálculo: 20.000,00 + 50.000,00 + 25.000,00 = 95.000,00 → tope 3.000,00.
  definition result.partnership_contributions equals $100,000.00
  definition result.donations_for_economic_activity equals $100,000.00
  definition result.donations_for_promotion_and_dissemination equals $100,000.00
  assertion result.social_economy_deduction = $3,000.00
```

## 9. Art. 2.12 — clase de entrada `negative_money`

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Negative_Contribution:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Negative_Contribution:
  # Clase `negative_money`: aportación negativa literal. La deducción nunca es negativa
  # (ADR 003 §4.1).
  # Cálculo: −1.000,00 × 0,20 = −200,00 → acotado en 0; 0 + 0 + 0 = 0 → 0,00.
  definition result.partnership_contributions equals -$1,000.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  assertion result.social_economy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Negative_Floor_Per_Term:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Negative_Floor_Per_Term:
  # Clase `negative_money` con el suelo por sumando (ADR 003 §4.1): el negativo de una modalidad no
  # resta a las demás.
  # Cálculo: max(0, −200,00) + 100,00 × 0,50 + max(0, −1.000,00) = 0 + 50,00 + 0 = 50,00.
  # (Sumando primero −200,00 + 50,00 − 1.000,00 = −1.150,00 y acotando después saldría 0,00.)
  definition result.partnership_contributions equals -$1,000.00
  definition result.donations_for_economic_activity equals $100.00
  definition result.donations_for_promotion_and_dissemination equals -$4,000.00
  assertion result.social_economy_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Negative_Cent:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Negative_Cent:
  # Clase `negative_money`: el negativo más pequeño en `money` sobre la modalidad del 25 %.
  # Cálculo: −0,01 × 0,25 = −0,0025 → acotado en 0 → 0,00.
  definition result.partnership_contributions equals $0.00
  definition result.donations_for_economic_activity equals $0.00
  definition result.donations_for_promotion_and_dissemination equals -$0.01
  assertion result.social_economy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Negative_Huge_With_Donation:
  output result scope Cantabria_investment_deductions.CantabriaSocialEconomyDeduction
scope Test_Oracle_Cantabria_W2CB12_SocialEconomy_Negative_Huge_With_Donation:
  # Clase `negative_money`: un negativo cuya magnitud, sin el suelo, se comería la donación positiva.
  # Cálculo: max(0, −20.000,00) + 100,00 × 0,50 + 0 = 50,00.
  definition result.partnership_contributions equals -$100,000.00
  definition result.donations_for_economic_activity equals $100.00
  definition result.donations_for_promotion_and_dissemination equals $0.00
  assertion result.social_economy_deduction = $50.00
```

## 10. Cierre del fichero

Las fronteras de los cuatro umbrales del backlog (15 %, 20 %, 50 % y 25 %) se prueban en §3 y §6; las
de los dos topes (1.000 y 3.000 euros) en §4 y §8 con `u - 0.01`, `u` y `u + 0.01`; la clase de
entrada `negative_money` en §5 y §9. Lo que la interfaz congelada no expone —escala, `label` y
`exception`, listas, fechas, divisores y los requisitos subjetivos de las letras a) a f) del art. 2.6.3
y de los apartados 3 a 7 del art. 2.12— se registra en §1.2 y en el cierre
`docs/ticket_reports/W2-CB-12__oracle.json`, no se inventa como aserción.
