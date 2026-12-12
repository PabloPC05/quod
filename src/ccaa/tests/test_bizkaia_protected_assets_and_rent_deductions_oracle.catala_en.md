> Using Bizkaia_protected_assets_and_rent_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-BI-22 Deducción por aportaciones al patrimonio protegido (art. 85) y por alquiler de vivienda habitual (art. 86)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada no reproducen la Norma Foral, y se escala con el cierre JSON del
ticket.

Texto fijado: `sources/ccaa/2026/bizkaia/NF-13-2013.md` (texto derivado del PDF oficial
`sources/ccaa/2026/bizkaia/NF-13-2013_consolidada_2026-01-01.pdf`, SHA-256 `2b7cc6bf5473…`,
consolidado a 2026-01-01; ADR 008), **artículo 85** (líneas 2418-2436) y **artículo 86** (líneas
2438-2468) de la Norma Foral 13/2013, de 5 de diciembre, del Impuesto sobre la Renta de las Personas
Físicas. La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/bizkaia.json`, con huella
`551e31d684d59fc02f4bbcbd51fd15a3ab33c888c4ca31b89a96309ebda84fd9`.

## 0. Texto de los dos artículos (cita literal)

### Artículo 85 (líneas 2418-2436)

Artículo 85. Deducción por aportaciones realizadas al patrimonio protegido de la persona con discapacidad.

1. Los y las contribuyentes podrán aplicar una deducción del 30 por 100, con el límite anual máximo de 3.000 euros, por las aportaciones al patrimonio protegido de la persona con discapacidad, regulado en la Ley 41/2003, de 18 de noviembre, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la Normativa Tributaria con esta finalidad.

2. La deducción a que se refiere el apartado anterior se podrá aplicar por las siguientes personas contribuyentes:

a) Aquéllas que tengan con la persona con discapacidad una relación de parentesco en línea directa o colateral, hasta el cuarto grado inclusive.

b) El o la cónyuge o pareja de hecho de la persona con discapacidad.

c) Aquéllas que estén vinculadas con la persona con discapacidad por razones de tutela o acogimiento o quienes, en el marco de lo dispuesto en el Título XI del Código Civil, ejerzan respecto de la misma la curatela con facultades de representación.

En ningún caso darán derecho a la aplicación de esta deducción las aportaciones efectuadas por la propia persona con discapacidad titular del patrimonio protegido.

3. Tratándose de aportaciones no dinerarias se tomará como importe de la aportación el que resulte de lo previsto en el artículo 21 de la Norma Foral 4/2019, de 20 de marzo, de Régimen Fiscal de las Entidades sin fines lucrativos y de los Incentivos Fiscales al Mecenazgo.

4. Las adquisiciones de bienes y derechos que correspondan a las aportaciones al patrimonio protegido de la persona con discapacidad a que se refiere el presente artículo, estarán exentas en el Impuesto sobre Sucesiones y Donaciones.

CAPÍTULO IV DEDUCCIONES POR VIVIENDA

### Artículo 86 (líneas 2438-2468)

Artículo 86. Deducción por alquiler de vivienda habitual.

1. Los y las contribuyentes no incluidos en los colectivos a que se refiere el apartado 2 de este artículo y que satisfagan durante el período impositivo cantidades por el alquiler de su vivienda habitual, podrán aplicar una deducción del 20 por ciento de las cantidades satisfechas en el período impositivo, con un límite de deducción de 1.600 euros anuales.

2. Podrán aplicar una deducción del 35 por ciento de las cantidades satisfechas en el período impositivo, con un límite de deducción de 2.800 euros anuales:

a) Las personas contribuyentes que sean titulares de familia numerosa.

b) Las personas contribuyentes que formen parte de una unidad familiar a la que se refieren las letras B) y C) del artículo 98.1 de esta Norma Foral.

c) Las personas contribuyentes que tengan una edad inferior a 36 años.

d) Las personas contribuyentes que tengan reconocida una discapacidad con un grado igual o superior al 65 % o tengan reconocidos alguno de los grados de dependencia, de acuerdo con lo previsto en el Real Decreto 174/2011, de 11 de febrero, por el que se aprueba el baremo de valoración de la situación de dependencia establecido por la Ley 39/2006, de 14 de diciembre, de Promoción de la Autonomía Personal y Atención a las personas en situación de dependencia, así como quienes convivan con los anteriores,

e) Las personas contribuyentes que tengan la consideración de víctimas de violencia doméstica o de género acreditada en los términos que reglamentariamente se establezcan.

3. A efectos del cálculo de la deducción prevista en los apartados anteriores, de las cantidades satisfechas se restará el importe de las subvenciones que el o la contribuyente hubiere, en su caso, recibido para el alquiler de vivienda que resulten exentas en aplicación de la normativa reguladora de este impuesto.

4. A los efectos de lo dispuesto en este Capítulo, para la determinación de las situaciones referidas en el apartado 2 anterior, se atenderá a la situación existente a la fecha de devengo del Impuesto.

5. En el supuesto de que se opte por la tributación conjunta, cuando existan varias personas con derecho a aplicar la deducción que cumplan los requisitos para la aplicación del porcentaje incrementado de deducción previsto en el apartado 2 anterior y otras que no los cumplan, se aplicará el porcentaje y límite previsto en dicho apartado.

6. En los supuestos en los que, por decisión judicial, se hubiera establecido la obligación de pagar el alquiler de la vivienda familiar a cargo exclusivo del o de la contribuyente, éste tendrá derecho a practicar en su declaración la deducción a que se refiere este artículo. Si tal obligación correspondiera a ambos contribuyentes, la deducción se prorrateará entre ellos y se practicará en la declaración de cada uno en la proporción que corresponda, con el porcentaje y el límite establecidos en el párrafo primero de los apartados 1 y 2 de este artículo según corresponda a cada uno de ellos.

7. A los efectos de lo dispuesto en los apartados anteriores, se asimilarán a las cantidades satisfechas por el alquiler de vivienda habitual, los cánones o rentas sociales abonados por las viviendas en régimen de cesión de uso, que tengan la consideración de vivienda habitual, por los socios y socias de cooperativas de vivienda u otras formas asociativas, o por los asociados de asociaciones sin ánimo de lucro, siempre y cuando no se presten servicios complementarios propios de la industria hotelera, tales como los de restaurante, limpieza, lavado de ropa u otros análogos, o servicios de asistencia social o sanitarios.

No obstante, no se asimilarán a las cantidades satisfechas por el alquiler de vivienda habitual, los cánones o rentas sociales abonados por las viviendas en régimen de cesión de uso, que tengan la consideración de vivienda habitual, que incorporen un derecho de opción de compra o cláusula de transferencia de la propiedad, así como aquellos otros abonados por los socios y socias de cooperativas de vivienda u otras formas asociativas, o por los asociados de asociaciones sin ánimo de lucro, en los que no se cumplan todas las condiciones previstas en la Disposición adicional tercera de la Ley 3/2015, de 18 de junio, de Vivienda.

En caso de promociones de viviendas de protección pública realizadas mediante la constitución de un derecho de superficie sobre terrenos propiedad de una Administración pública, el carácter indefinido del derecho de uso se entenderá cumplido cuando la duración del derecho de uso de los asociados sea acorde a la duración del derecho de superficie citado.

8. La aplicación de la deducción prevista en este artículo requerirá que el o la contribuyente tenga una base liquidable general y, en su caso, una base liquidable del ahorro, iguales o inferiores a 68.000 euros.

## 1. Reglas de traducción aplicadas

| Frase del texto fijado | Operación que se prueba | Respaldo |
| :--- | :--- | :--- |
| art. 85.1: «una deducción del 30 por 100, con el límite anual máximo de 3.000 euros, por las aportaciones» | `deducción = min(30 % × aportaciones, $3,000.00)`, con el 30 % compuesto en `decimal` y una sola conversión a `money` | literal del art. 85.1; ADR 003 §3.d |
| art. 85.1: «límite anual máximo» | el tope se aplica al **importe de la deducción**, no a la base: la aportación no se acota | literal del art. 85.1 |
| art. 85, nota del backlog: el límite es por contribuyente aportante y el artículo no lo prorratea | ninguna entrada reparte el tope: entra un solo importe de aportaciones y un solo tope | nota 1 del ticket; art. 99.2 |
| art. 86.1: «Los y las contribuyentes no incluidos en los colectivos a que se refiere el apartado 2 … una deducción del 20 por ciento … con un límite de deducción de 1.600 euros anuales» | tramo general: `min(20 % × base, $1,600.00)` | literal del art. 86.1 |
| art. 86.2 (letras a a e): «Podrán aplicar una deducción del 35 por ciento … con un límite de deducción de 2.800 euros anuales» | tramo incrementado: `min(35 % × base, $2,800.00)`; las cinco letras son **alternativas** (disyunción) | literal del art. 86.2 |
| art. 86.2.c): «una edad inferior a 36 años» | `taxpayer_age < 36` (35 años cumple, 36 no) | literal del art. 86.2.c); ADR 002 y ADR 003 §1.3 |
| art. 86.2.d): «una discapacidad con un grado igual o superior al 65 %» | `disability_level = AtLeast65`; `Between33And65` y `None` quedan fuera | literal del art. 86.2.d); `Fiscal_types.DisabilityLevel` |
| art. 86.2, letras a), b) y e) | no son expresables con la interfaz congelada (familia numerosa, unidad familiar del art. 98.1 B) y C), víctimas de violencia): entran resueltas por `belongs_to_an_increased_percentage_collective` | nota 2 del ticket; ADR 003 §4.4 (precondiciones del llamador) |
| art. 86.3: «de las cantidades satisfechas se restará el importe de las subvenciones» | `base = max(amounts_paid_for_rent − exempt_subsidies_for_rent, $0.00)` | literal del art. 86.3; ADR 003 §4.1 |
| art. 86.6: «la deducción se prorrateará entre ellos … con el porcentaje y el límite establecidos en el párrafo primero de los apartados 1 y 2 … según corresponda a cada uno de ellos» | el coeficiente se aplica a las cantidades satisfechas y el tope de 1.600 o 2.800 euros se aplica **íntegro** en cada declaración (duda D-15, congelada) | literal del art. 86.6; nota 4 del ticket |
| art. 86.8: «una base liquidable general y, en su caso, una base liquidable del ahorro, iguales o inferiores a 68.000 euros» | las dos bases se comparan por separado con `<= $68,000.00`; no se suman; si alguna excede, la deducción es `$0.00` | literal del art. 86.8; `global_caps` del backlog |
| art. 86.6, coeficiente de reparto | fracción que prorratea: se acota en `[0, 1]` antes de multiplicar | ADR 003 §3.e.2 |
| redondeo | toda la cadena en `decimal` y una sola conversión a `money` al final, al céntimo más próximo con la mitad al alza | ADR 003 §3.d.1; `src/core/fiscal_types.catala_en.md` §4 |

La fórmula que se prueba es, por tanto:

```
protected_assets_deduction = money( max( min( decimal(contributions_to_protected_assets) × 0.30,
                                              decimal($3,000.00) ), 0.00 ) )

rent_base        = decimal( Money.max of ($0.00, (amounts_paid_for_rent − exempt_subsidies_for_rent)) )
rent_prorated    = rent_base × clamp(judicially_shared_proration_coefficient, 0, 1)
rate             = 0.35 si el contribuyente está en algún colectivo del art. 86.2; si no, 0.20
cap              = $2,800.00 si el contribuyente está en algún colectivo del art. 86.2; si no, $1,600.00
rent_deduction   = money( max( min( rent_prorated × rate, decimal(cap) ), 0.00 ) )
                   si general_taxable_base <= $68,000.00 y savings_taxable_base <= $68,000.00;
                   $0.00 en caso contrario
```

### 1.1 Contrato del llamador que fijan los casos

1. **Los tres canales del art. 86.2 se suman con `or`.** El apartado 2 enumera cinco colectivos en
   letras alternativas («a) … e)»), así que pertenece al tramo incrementado quien cumpla
   **cualquiera** de ellas. La interfaz congelada puede expresar tres: el hecho ya resuelto por el
   llamador (`belongs_to_an_increased_percentage_collective`, que cubre las letras a), b) y e)) y dos
   umbrales que el artículo escribe con número y por eso viajan como entradas propias
   (`taxpayer_age < 36` para la letra c) y `disability_level = AtLeast65` para la letra d)). Los casos
   de §4.4 a §4.6 prueban cada canal **en solitario** con los otros dos apagados, para que la
   disyunción se vea: si el módulo se queda con uno solo de los tres, esos casos fallan. Queda como
   duda §6.2.
2. **Cada canal apagado se entrega con su valor nulo**, no con un valor arbitrario: `false` para el
   booleano, `disability_level = None` para el grado y una edad que no cumple el umbral (36 o más)
   cuando el canal que se prueba es otro.
3. **El coeficiente del art. 86.6 se aplica a las cantidades satisfechas** (ya netas de subvenciones)
   y el tope entra después, íntegro (nota 4 del ticket y D-15). Un coeficiente de `1.00` modela el
   caso en que el alquiler está a cargo exclusivo de un contribuyente (art. 86.6, primer supuesto) o
   en que no hay decisión judicial.
4. **Orden de la resta de subvenciones y del coeficiente.** El art. 86.3 resta las subvenciones «de
   las cantidades satisfechas» y el art. 86.6 reparte después la deducción, de modo que este fichero
   resta primero y prorratea después. Ningún caso depende de esa elección: **cuando el coeficiente no
   es `1.00` las subvenciones son `$0.00`, y cuando hay subvenciones el coeficiente es `1.00`**.
5. **Subvenciones negativas, bases negativas y coeficiente negativo quedan fuera de dominio** y no se
   afirman (§6.3): el texto no dice qué hacer con un dato imposible del llamador. Sí se afirma el
   coeficiente **por encima de 1**, porque el ADR 003 §3.e.2 manda acotarlo en `[0, 1]`.
6. **No hay escala autonómica en estos dos artículos.** El art. 85 y el art. 86 son deducciones en
   cuota con importe fijo, no una escala: no hay tramos que probar ni columna de «cuota íntegra» que
   cuadrar en este ticket (`table_verification` del backlog no cita ningún cuadro para el 85 ni el 86).
7. **Hechos que acredita el llamador y que la `catala-metadata` congelada no recibe como entrada:** el
   grado de parentesco, el cónyuge o pareja de hecho, la tutela o curatela (art. 85.2), que las
   aportaciones no procedan de la propia persona con discapacidad (art. 85, último párrafo del
   apartado 2), el carácter habitual de la vivienda, el régimen de cesión de uso (art. 86.7) y la
   modalidad de tributación conjunta (art. 86.5). Quien invoca el *scope* afirma que concurren
   (ADR 003 §4.4). Este fichero no los prueba porque no hay campo donde hacerlos fallar.

## 2. Cuentas a mano

### 2.1 Artículo 85 — los diez casos

| Caso | Aportaciones | 30 % (decimal) | Antes del tope | Tope | Deducción |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Art85_Zero_Contribution | 0,00 | 0,000 | $0.00 | $3,000.00 | $0.00 |
| Art85_One_Cent | 0,01 | 0,003 | $0.00 | $3,000.00 | $0.00 |
| Art85_One_Thousand | 1.000,00 | 300,00 | $300.00 | $3,000.00 | $300.00 |
| Art85_Three_Thousand_One_Cent | 3.000,01 | 900,003 | $900.00 | $3,000.00 | $900.00 |
| Art85_Nine_Thousand | 9.000,00 | 2.700,00 | $2,700.00 | $3,000.00 | $2,700.00 |
| Art85_Below_Cap_One_Cent | 9.999,97 | 2.999,991 | $2,999.99 | $3,000.00 | $2,999.99 |
| Art85_At_Cap | 10.000,00 | 3.000,00 | $3,000.00 | $3,000.00 | $3,000.00 |
| Art85_Above_Cap_One_Cent | 10.000,03 | 3.000,009 | $3,000.01 (acotado) | $3,000.00 | $3,000.00 |
| Art85_Twice_The_Cap | 20.000,00 | 6.000,00 | $6,000.00 (acotado) | $3,000.00 | $3,000.00 |
| Art85_Negative_Contribution | −1.000,00 | −300,00 | suelos a $0.00 | $3,000.00 | $0.00 |

Las dos cuentas que no son un producto exacto, escritas enteras:

1. **Art85_Below_Cap_One_Cent**: 9.999,97 × 0,30 = 2.999,991 → al céntimo más próximo, mitad al alza,
   `$2,999.99`. Es el punto `u − 0,01` del umbral de 3.000 euros por el lado del importe publicado: el
   céntimo por debajo del tope **sí** es alcanzable con una aportación en céntimos, porque el 30 % de
   un céntimo de aportación vale 0,3 céntimos y el redondeo hace el resto (la aportación que lo
   produce es 9.999,97).
2. **Art85_Above_Cap_One_Cent**: 10.000,03 × 0,30 = 3.000,009 → `$3,000.01` antes del tope, y el tope
   del art. 85.1 lo deja en `$3,000.00`. Es el punto `u + 0,01`: la deducción nunca publica
   `$3,000.01`.

### 2.2 Artículo 86 — los treinta y cuatro casos

`sub` = `exempt_subsidies_for_rent`; «colectivo» resume los tres canales del art. 86.2 que la interfaz
puede expresar (`col` = `belongs_to_an_increased_percentage_collective`, `edad` = `taxpayer_age`,
`grado` = `disability_level`); `coef` = `judicially_shared_proration_coefficient`; `BLG` y `BLA` =
bases liquidables general y del ahorro. Salvo donde el caso lo diga, `BLG` = 30.000,00 y `BLA` = 0,00
(muy por debajo de los 68.000 euros del art. 86.8, de modo que esos casos no dependen de ese
requisito).

| Caso | Cantidades | Sub | col | edad | grado | coef | Base | Tipo | Límite | Antes del tope | Deducción |
| :--- | ---: | ---: | :---: | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Rent_Zero | 0,00 | 0,00 | false | 40 | None | 1,00 | 0,00 | 20 % | $1,600.00 | $0.00 | $0.00 |
| Rent_One_Cent | 0,01 | 0,00 | false | 40 | None | 1,00 | 0,01 | 20 % | $1,600.00 | $0.00 | $0.00 |
| Rent_Below_Limit_At_Twenty_Percent | 7.999,95 | 0,00 | false | 40 | None | 1,00 | 7.999,95 | 20 % | $1,600.00 | $1,599.99 | $1,599.99 |
| Rent_At_Limit_At_Twenty_Percent | 8.000,00 | 0,00 | false | 40 | None | 1,00 | 8.000,00 | 20 % | $1,600.00 | $1,600.00 | $1,600.00 |
| Rent_Above_Limit_At_Twenty_Percent | 8.000,05 | 0,00 | false | 40 | None | 1,00 | 8.000,05 | 20 % | $1,600.00 | $1,600.01 (acotado) | $1,600.00 |
| Rent_Twice_The_Limit_At_Twenty_Percent | 20.000,00 | 0,00 | false | 40 | None | 1,00 | 20.000,00 | 20 % | $1,600.00 | $4,000.00 (acotado) | $1,600.00 |
| Rent_Below_Limit_At_Thirty_Five_Percent | 7.999,97 | 0,00 | true | 40 | None | 1,00 | 7.999,97 | 35 % | $2,800.00 | $2,799.99 | $2,799.99 |
| Rent_At_Limit_At_Thirty_Five_Percent | 8.000,00 | 0,00 | true | 40 | None | 1,00 | 8.000,00 | 35 % | $2,800.00 | $2,800.00 | $2,800.00 |
| Rent_Above_Limit_At_Thirty_Five_Percent | 8.000,03 | 0,00 | true | 40 | None | 1,00 | 8.000,03 | 35 % | $2,800.00 | $2,800.01 (acotado) | $2,800.00 |
| Rent_Twice_The_Limit_At_Thirty_Five_Percent | 20.000,00 | 0,00 | true | 40 | None | 1,00 | 20.000,00 | 35 % | $2,800.00 | $7,000.00 (acotado) | $2,800.00 |
| Rent_Age_Thirty_Five | 7.000,00 | 0,00 | false | 35 | None | 1,00 | 7.000,00 | 35 % | $2,800.00 | $2,450.00 | $2,450.00 |
| Rent_Age_Thirty_Six | 7.000,00 | 0,00 | false | 36 | None | 1,00 | 7.000,00 | 20 % | $1,600.00 | $1,400.00 | $1,400.00 |
| Rent_Age_Thirty_Seven | 7.000,00 | 0,00 | false | 37 | None | 1,00 | 7.000,00 | 20 % | $1,600.00 | $1,400.00 | $1,400.00 |
| Rent_Disability_At_Least_65 | 7.000,00 | 0,00 | false | 40 | AtLeast65 | 1,00 | 7.000,00 | 35 % | $2,800.00 | $2,450.00 | $2,450.00 |
| Rent_Disability_Between_33_And_65 | 7.000,00 | 0,00 | false | 40 | Between33And65 | 1,00 | 7.000,00 | 20 % | $1,600.00 | $1,400.00 | $1,400.00 |
| Rent_Disability_None | 7.000,00 | 0,00 | false | 40 | None | 1,00 | 7.000,00 | 20 % | $1,600.00 | $1,400.00 | $1,400.00 |
| Rent_Collective_Flag_Only | 7.000,00 | 0,00 | true | 40 | None | 1,00 | 7.000,00 | 35 % | $2,800.00 | $2,450.00 | $2,450.00 |
| Rent_Collective_Precedence_Over_Base_Rate | 8.000,00 | 0,00 | true | 40 | None | 1,00 | 8.000,00 | 35 % | $2,800.00 | $2,800.00 | $2,800.00 |
| Rent_General_Base_At_68K | 8.000,00 | 0,00 | false | 40 | None | 1,00 | 8.000,00 | 20 % | $1,600.00 | $1,600.00 | $1,600.00 |
| Rent_General_Base_Below_One_Cent | 8.000,00 | 0,00 | false | 40 | None | 1,00 | 8.000,00 | 20 % | $1,600.00 | $1,600.00 | $1,600.00 |
| Rent_General_Base_Above_One_Cent | 8.000,00 | 0,00 | false | 40 | None | 1,00 | 8.000,00 | 20 % | $1,600.00 | $1,600.00 | $0.00 |
| Rent_Savings_Base_At_68K | 8.000,00 | 0,00 | false | 40 | None | 1,00 | 8.000,00 | 20 % | $1,600.00 | $1,600.00 | $1,600.00 |
| Rent_Savings_Base_Above_One_Cent | 8.000,00 | 0,00 | false | 40 | None | 1,00 | 8.000,00 | 20 % | $1,600.00 | $1,600.00 | $0.00 |
| Rent_Both_Bases_Forty_Thousand | 8.000,00 | 0,00 | false | 40 | None | 1,00 | 8.000,00 | 20 % | $1,600.00 | $1,600.00 | $1,600.00 |
| Rent_Subsidy_Subtracted | 8.000,00 | 1.000,00 | false | 40 | None | 1,00 | 7.000,00 | 20 % | $1,600.00 | $1,400.00 | $1,400.00 |
| Rent_Subsidy_Equals_Amounts | 8.000,00 | 8.000,00 | false | 40 | None | 1,00 | 0,00 | 20 % | $1,600.00 | $0.00 | $0.00 |
| Rent_Subsidy_Above_Amounts | 8.000,00 | 9.000,00 | false | 40 | None | 1,00 | 0,00 | 20 % | $1,600.00 | $0.00 | $0.00 |
| Rent_Subsidy_Leaves_Below_Limit | 9.000,00 | 1.000,50 | false | 40 | None | 1,00 | 7.999,50 | 20 % | $1,600.00 | $1,599.90 | $1,599.90 |
| Rent_Coefficient_Half | 8.000,00 | 0,00 | false | 40 | None | 0,50 | 8.000,00 | 20 % | $1,600.00 | $800.00 | $800.00 |
| Rent_Coefficient_Zero | 8.000,00 | 0,00 | false | 40 | None | 0,00 | 8.000,00 | 20 % | $1,600.00 | $0.00 | $0.00 |
| Rent_Coefficient_Above_One | 4.000,00 | 0,00 | false | 40 | None | 1,50 | 4.000,00 | 20 % | $1,600.00 | $800.00 | $800.00 |
| Rent_Coefficient_Half_With_Full_Limit | 20.000,00 | 0,00 | false | 40 | None | 0,50 | 20.000,00 | 20 % | $1,600.00 | $2,000.00 (acotado) | $1,600.00 |
| Rent_Coefficient_Half_Thirty_Five_Full_Limit | 20.000,00 | 0,00 | true | 40 | None | 0,50 | 20.000,00 | 35 % | $2,800.00 | $3,500.00 (acotado) | $2,800.00 |
| Rent_Negative_Amounts | −1.000,00 | 0,00 | false | 40 | None | 1,00 | 0,00 | 20 % | $1,600.00 | $0.00 | $0.00 |

Las cuentas que no son un producto exacto, escritas enteras:

1. **Rent_One_Cent**: 0,01 × 0,20 = 0,002 → `$0.00`.
2. **Rent_Below_Limit_At_Twenty_Percent**: 7.999,95 × 0,20 = 1.599,99 → `$1,599.99`. Es el punto
   `u − 0,01` del límite de 1.600 euros.
3. **Rent_Above_Limit_At_Twenty_Percent**: 8.000,05 × 0,20 = 1.600,01 → el tope de 1.600 euros lo
   deja en `$1,600.00`. Es el punto `u + 0,01`.
4. **Rent_Below_Limit_At_Thirty_Five_Percent**: 7.999,97 × 0,35 = 2.799,9895 → `$2,799.99`
   (`u − 0,01` del límite de 2.800).
5. **Rent_Above_Limit_At_Thirty_Five_Percent**: 8.000,03 × 0,35 = 2.800,0105 → `$2,800.01` antes del
   tope, que lo deja en `$2,800.00` (`u + 0,01`).
6. **Rent_Subsidy_Leaves_Below_Limit**: 9.000,00 − 1.000,50 = 7.999,50; 7.999,50 × 0,20 = 1.599,90 →
   `$1,599.90`.
7. **Rent_Coefficient_Half**: 8.000,00 × 0,50 = 4.000,00; × 0,20 = 800,00 → `$800.00`.
8. **Rent_Coefficient_Above_One**: el coeficiente 1,50 se acota en 1 (ADR 003 §3.e.2), luego
   4.000,00 × 0,20 = 800,00 → `$800.00`; sin acotar daría 1.200,00, y el caso discrimina las dos
   lecturas.
9. **Rent_Coefficient_Half_With_Full_Limit** (la lectura D-15): 20.000,00 × 0,50 = 10.000,00;
   × 0,20 = 2.000,00; el tope de 1.600 euros se aplica **íntegro** en la declaración de cada uno y no
   se reparte, así que la deducción es `$1,600.00` y no `$800.00` (la lectura del tope compartido daría
   20.000,00 × 0,20 = 4.000,00 acotado a 1.600,00 y repartido al 50 % = 800,00). El mismo contraste en
   el tramo del 35 %: **Rent_Coefficient_Half_Thirty_Five_Full_Limit** da `$2,800.00` y la lectura del
   tope compartido daría `$1,400.00`.

## 3. Casos del artículo 85 (aportaciones al patrimonio protegido)

Cada caso declara solo `contributions_to_protected_assets`: el art. 85.1 tiene una única entrada y un
único tope. Notación de los comentarios: el porcentaje se compone en `decimal` y se convierte a `money`
una sola vez (ADR 003 §3.d).

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Art85_Zero_Contribution:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_Oracle_Bizkaia_W2BI22_Art85_Zero_Contribution:
  # Art. 85.1 con la aportacion en cero: 0,00 x 30 % = 0,00. El suelo de la deduccion (ADR 003 §4.1)
  # coincide aqui con el producto exacto.
  definition result.contributions_to_protected_assets equals $0.00
  assertion result.protected_assets_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Art85_One_Cent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_Oracle_Bizkaia_W2BI22_Art85_One_Cent:
  # Un centimo de aportacion: 0,01 x 30 % = 0,003, que al centimo mas proximo es 0,00. Prueba que el
  # 30 % se compone en decimal y se convierte a money una sola vez (ADR 003 §3.d).
  definition result.contributions_to_protected_assets equals $0.01
  assertion result.protected_assets_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Art85_One_Thousand:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_Oracle_Bizkaia_W2BI22_Art85_One_Thousand:
  # El tipo del art. 85.1 es el 30 por 100: 1.000,00 x 0,30 = 300,00. Un 20 % daria 200,00 y un 35 %
  # daria 350,00; el caso fija el 30 % del articulo.
  definition result.contributions_to_protected_assets equals $1,000.00
  assertion result.protected_assets_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Art85_Three_Thousand_One_Cent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_Oracle_Bizkaia_W2BI22_Art85_Three_Thousand_One_Cent:
  # 3.000,01 x 0,30 = 900,003 -> 900,00 al centimo. El importe del umbral (3.000 euros) es el TOPE de la
  # deduccion y no una base maxima: una aportacion de 3.000,01 euros no se acota (art. 85.1).
  definition result.contributions_to_protected_assets equals $3,000.01
  assertion result.protected_assets_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Art85_Nine_Thousand:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_Oracle_Bizkaia_W2BI22_Art85_Nine_Thousand:
  # 9.000,00 x 0,30 = 2.700,00, por debajo del tope de 3.000 euros.
  definition result.contributions_to_protected_assets equals $9,000.00
  assertion result.protected_assets_deduction = $2,700.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Art85_Below_Cap_One_Cent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_Oracle_Bizkaia_W2BI22_Art85_Below_Cap_One_Cent:
  # Frontera del umbral de 3.000 euros por el lado del importe publicado: 9.999,97 x 0,30 = 2.999,991
  # -> 2.999,99. Un centimo por debajo del tope y sin tocar el tope.
  definition result.contributions_to_protected_assets equals $9,999.97
  assertion result.protected_assets_deduction = $2,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Art85_At_Cap:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_Oracle_Bizkaia_W2BI22_Art85_At_Cap:
  # 10.000,00 x 0,30 = 3.000,00: la aportacion que agota el tope sin superarlo.
  definition result.contributions_to_protected_assets equals $10,000.00
  assertion result.protected_assets_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Art85_Above_Cap_One_Cent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_Oracle_Bizkaia_W2BI22_Art85_Above_Cap_One_Cent:
  # Un centimo por encima del tope por el lado del importe: 10.000,03 x 0,30 = 3.000,009, que antes del
  # tope valdria 3.000,01 y el limite anual maximo del art. 85.1 deja en 3.000,00.
  definition result.contributions_to_protected_assets equals $10,000.03
  assertion result.protected_assets_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Art85_Twice_The_Cap:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_Oracle_Bizkaia_W2BI22_Art85_Twice_The_Cap:
  # 20.000,00 x 0,30 = 6.000,00 frente al limite de 3.000 euros: se publica el limite, no el doble ni el
  # producto. El articulo no prorratea el tope (nota 1 del ticket).
  definition result.contributions_to_protected_assets equals $20,000.00
  assertion result.protected_assets_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Art85_Negative_Contribution:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_Oracle_Bizkaia_W2BI22_Art85_Negative_Contribution:
  # Dato fuera de dominio del llamador: -1.000,00 x 0,30 = -300,00, y una deduccion negativa sumaria a
  # la cuota. El suelo en $0 de ADR 003 §4.1 la deja en cero. Evidencia de negative_money.
  definition result.contributions_to_protected_assets equals -$1,000.00
  assertion result.protected_assets_deduction = $0.00
```

## 4. Casos del artículo 86 (alquiler de vivienda habitual)

Salvo donde el caso lo diga: `general_taxable_base` = `$30,000.00`, `savings_taxable_base` = `$0.00`
(las dos muy por debajo de los 68.000 euros del art. 86.8), `taxpayer_age` = 40, `disability_level` =
`None`, `belongs_to_an_increased_percentage_collective` = `false`, `exempt_subsidies_for_rent` =
`$0.00` y `judicially_shared_proration_coefficient` = `1.00`. Cada caso repite las ocho entradas
aunque coincidan con el defecto: el oráculo escribe siempre lo que entrega el llamador.

### 4.1 Cero y un céntimo

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Zero:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Zero:
  # Art. 86.1 sin cantidades satisfechas: 0,00 x 0,20 = 0,00.
  definition result.amounts_paid_for_rent equals $0.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_One_Cent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_One_Cent:
  # Un centimo de alquiler: 0,01 x 0,20 = 0,002 -> 0,00 al centimo mas proximo.
  definition result.amounts_paid_for_rent equals $0.01
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $0.00
```

### 4.2 Frontera del límite de 1.600 euros (tramo del 20 %)

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Below_Limit_At_Twenty_Percent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Below_Limit_At_Twenty_Percent:
  # Punto u - 0,01 del limite de 1.600 euros: 7.999,95 x 0,20 = 1.599,99, por debajo del tope.
  definition result.amounts_paid_for_rent equals $7,999.95
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,599.99
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_At_Limit_At_Twenty_Percent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_At_Limit_At_Twenty_Percent:
  # Punto u del limite: 8.000,00 x 0,20 = 1.600,00, exactamente el limite del art. 86.1.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Above_Limit_At_Twenty_Percent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Above_Limit_At_Twenty_Percent:
  # Punto u + 0,01 del limite: 8.000,05 x 0,20 = 1.600,01 antes del tope; el limite de 1.600 euros del
  # art. 86.1 lo deja en 1.600,00.
  definition result.amounts_paid_for_rent equals $8,000.05
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Twice_The_Limit_At_Twenty_Percent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Twice_The_Limit_At_Twenty_Percent:
  # 20.000,00 x 0,20 = 4.000,00 frente al limite de 1.600 euros: con alquiler de 20.000 euros el tope
  # muerde y el articulo no eleva el limite (art. 99.2: ni se eleva ni se multiplica).
  definition result.amounts_paid_for_rent equals $20,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,600.00
```

### 4.3 Frontera del límite de 2.800 euros (tramo del 35 %)

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Below_Limit_At_Thirty_Five_Percent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Below_Limit_At_Thirty_Five_Percent:
  # Punto u - 0,01 del limite de 2.800 euros: 7.999,97 x 0,35 = 2.799,9895 -> 2.799,99.
  definition result.amounts_paid_for_rent equals $7,999.97
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $2,799.99
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_At_Limit_At_Thirty_Five_Percent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_At_Limit_At_Thirty_Five_Percent:
  # Punto u del limite: 8.000,00 x 0,35 = 2.800,00, exactamente el limite del art. 86.2.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $2,800.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Above_Limit_At_Thirty_Five_Percent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Above_Limit_At_Thirty_Five_Percent:
  # Punto u + 0,01 del limite: 8.000,03 x 0,35 = 2.800,0105, que antes del tope valdria 2.800,01; el
  # limite de 2.800 euros del art. 86.2 lo deja en 2.800,00.
  definition result.amounts_paid_for_rent equals $8,000.03
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $2,800.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Twice_The_Limit_At_Thirty_Five_Percent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Twice_The_Limit_At_Thirty_Five_Percent:
  # 20.000,00 x 0,35 = 7.000,00 frente al limite de 2.800 euros: se publica el tope del apartado 2.
  definition result.amounts_paid_for_rent equals $20,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $2,800.00
```

### 4.4 Colectivos del art. 86.2: umbral de 36 años

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Age_Thirty_Five:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Age_Thirty_Five:
  # Art. 86.2.c) «una edad inferior a 36 años»: 35 años cumple -> 35 % de 7.000,00 = 2.450,00. Con el
  # 20 % del art. 86.1 serian 1.400,00, asi que el caso fija el tipo incrementado.
  definition result.amounts_paid_for_rent equals $7,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $2,450.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Age_Thirty_Six:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Age_Thirty_Six:
  # El umbral exacto de 36 años NO cumple («inferior a 36»): 7.000,00 x 0,20 = 1.400,00 y el limite
  # vuelve a 1.600 euros (art. 86.1).
  definition result.amounts_paid_for_rent equals $7,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,400.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Age_Thirty_Seven:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Age_Thirty_Seven:
  # Un año por encima del umbral: 7.000,00 x 0,20 = 1.400,00, sin cambio de tramo.
  definition result.amounts_paid_for_rent equals $7,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 37
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,400.00
```

### 4.5 Colectivos del art. 86.2: grado de discapacidad del 65 %

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Disability_At_Least_65:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Disability_At_Least_65:
  # Art. 86.2.d) «un grado igual o superior al 65 %»: AtLeast65 cumple -> 7.000,00 x 0,35 = 2.450,00.
  definition result.amounts_paid_for_rent equals $7,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals AtLeast65
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $2,450.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Disability_Between_33_And_65:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Disability_Between_33_And_65:
  # Un grado entre el 33 % y el 65 % no alcanza el umbral del art. 86.2.d): 7.000,00 x 0,20 = 1.400,00.
  # El articulo fija el corte en el 65 %, no en el 33 %.
  definition result.amounts_paid_for_rent equals $7,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals Between33And65
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,400.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Disability_None:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Disability_None:
  # Sin discapacidad reconocida: 7.000,00 x 0,20 = 1.400,00.
  definition result.amounts_paid_for_rent equals $7,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,400.00
```

### 4.6 Colectivos del art. 86.2: hecho resuelto por el llamador y prelación sobre el tramo general

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Collective_Flag_Only:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Collective_Flag_Only:
  # Familia numerosa (letra a), unidad familiar del art. 98.1 B) y C) (letra b) o victima de violencia
  # (letra e): el hecho entra ya resuelto y basta por si solo -> 7.000,00 x 0,35 = 2.450,00.
  definition result.amounts_paid_for_rent equals $7,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $2,450.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Collective_Precedence_Over_Base_Rate:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Collective_Precedence_Over_Base_Rate:
  # El art. 86.1 excluye a los colectivos del apartado 2 y el 86.2 les da el 35 % con 2.800 euros:
  # 8.000,00 x 0,35 = 2.800,00 y no los 1.600,00 del tramo general. Es la unica prelacion de los dos
  # articulos y el caso la aisla: mismo alquiler que Rent_At_Limit_At_Twenty_Percent y 1.200 euros mas
  # de deduccion.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $2,800.00
```

### 4.7 Requisito de base liquidable del art. 86.8 (frontera de 68.000 euros)

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_General_Base_At_68K:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_General_Base_At_68K:
  # Art. 86.8 «iguales o inferiores a 68.000 euros»: 68.000,00 cumple -> 8.000,00 x 0,20 = 1.600,00.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_General_Base_Below_One_Cent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_General_Base_Below_One_Cent:
  # Un centimo por debajo del umbral: 67.999,99 de base liquidable general cumple -> 1.600,00.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $67,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_General_Base_Above_One_Cent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_General_Base_Above_One_Cent:
  # Un centimo por encima del umbral: 68.000,01 de base liquidable general deja la deduccion en cero
  # (art. 86.8), aunque las cantidades satisfechas den 1.600,00.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Savings_Base_At_68K:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Savings_Base_At_68K:
  # La base del ahorro tiene su propio umbral de 68.000 euros: 68.000,00 cumple -> 1.600,00.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $68,000.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Savings_Base_Above_One_Cent:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Savings_Base_Above_One_Cent:
  # 68.000,01 de base liquidable del ahorro, con la general en cero, deja la deduccion en cero: el
  # art. 86.8 exige que las dos sean iguales o inferiores al umbral.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $68,000.01
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Both_Bases_Forty_Thousand:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Both_Bases_Forty_Thousand:
  # El art. 86.8 acota cada base, no su suma: 40.000,00 + 40.000,00 = 80.000,00 en total y cada una es
  # inferior a 68.000 euros, luego la deduccion se practica: 1.600,00. Una lectura que sumara las dos
  # bases daria cero.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $40,000.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,600.00
```

### 4.8 Resta de subvenciones del art. 86.3

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Subsidy_Subtracted:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Subsidy_Subtracted:
  # Art. 86.3: (8.000,00 - 1.000,00) x 0,20 = 1.400,00. La subvencion exenta minora las cantidades
  # satisfechas antes de aplicar el porcentaje.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $1,000.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,400.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Subsidy_Equals_Amounts:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Subsidy_Equals_Amounts:
  # Subvencion igual al alquiler: 8.000,00 - 8.000,00 = 0,00 y la deduccion es cero. La resta es
  # exacta, de modo que el caso no depende de la acotacion de la base.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $8,000.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Subsidy_Above_Amounts:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Subsidy_Above_Amounts:
  # Subvencion superior al alquiler: 8.000,00 - 9.000,00 = -1.000,00. La base negativa daria una
  # deduccion de -200,00 que sumaria a la cuota; el suelo en $0 de ADR 003 §4.1 la deja en cero. El
  # texto no autoriza a contar la subvencion como rendimiento negativo.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $9,000.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Subsidy_Leaves_Below_Limit:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Subsidy_Leaves_Below_Limit:
  # La resta de la subvencion baja la base justo por debajo del tope: 9.000,00 - 1.000,50 = 7.999,50 y
  # 7.999,50 x 0,20 = 1.599,90 (< 1.600,00). Prueba que se resta el importe exacto con decimales.
  definition result.amounts_paid_for_rent equals $9,000.00
  definition result.exempt_subsidies_for_rent equals $1,000.50
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $1,599.90
```

### 4.9 Coeficiente de reparto del art. 86.6 (duda D-15)

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Coefficient_Half:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Coefficient_Half:
  # Art. 86.6: dos contribuyentes obligados al pago, cada uno al 50 %. 8.000,00 x 0,50 = 4.000,00,
  # x 0,20 = 800,00 y el tope de 1.600 euros no muerde.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 0.50
  assertion result.rent_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Coefficient_Zero:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Coefficient_Zero:
  # Coeficiente cero: la proporcion que corresponde al contribuyente es nula, 8.000,00 x 0,00 = 0,00 y
  # la deduccion es cero. Extremo inferior del rango [0, 1] de ADR 003 §3.e.2.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 0.00
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Coefficient_Above_One:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Coefficient_Above_One:
  # Coeficiente fuera de rango (1,50): ADR 003 §3.e.2 acota la fraccion que prorratea en [0, 1], luego
  # se aplica como 1 -> 4.000,00 x 0,20 = 800,00. Sin acotar daria 6.000,00 x 0,20 = 1.200,00.
  definition result.amounts_paid_for_rent equals $4,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.50
  assertion result.rent_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Coefficient_Half_With_Full_Limit:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Coefficient_Half_With_Full_Limit:
  # Lectura congelada de D-15 y del art. 86.6: se reparte la deduccion y cada contribuyente aplica su
  # limite integro. 20.000,00 x 0,50 = 10.000,00; x 0,20 = 2.000,00; el tope de 1.600 euros entra entero
  # en esta declaracion -> 1.600,00. La lectura del tope compartido daria 800,00.
  definition result.amounts_paid_for_rent equals $20,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 0.50
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Coefficient_Half_Thirty_Five_Full_Limit:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Coefficient_Half_Thirty_Five_Full_Limit:
  # El mismo contraste de D-15 en el tramo incrementado: 20.000,00 x 0,50 = 10.000,00; x 0,35 =
  # 3.500,00; tope integro de 2.800 euros -> 2.800,00. La lectura del tope compartido daria 1.400,00.
  definition result.amounts_paid_for_rent equals $20,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 0.50
  assertion result.rent_deduction = $2,800.00
```

### 4.10 Cantidades negativas

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI22_Rent_Negative_Amounts:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_Oracle_Bizkaia_W2BI22_Rent_Negative_Amounts:
  # Cantidades satisfechas negativas (dato fuera de dominio): -1.000,00 x 0,20 = -200,00 y el suelo en
  # $0 de ADR 003 §4.1 deja la deduccion en cero. Evidencia de negative_money.
  definition result.amounts_paid_for_rent equals -$1,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.00
  assertion result.rent_deduction = $0.00
```

## 5. Fronteras y clases cubiertas

### 5.1 Umbrales en dinero del backlog

| Umbral | `u − 0.01` | `u` | `u + 0.01` | Cómo se alcanza |
| :--- | :--- | :--- | :--- | :--- |
| `$3,000.00` (tope del art. 85.1) | `$2,999.99` en `Art85_Below_Cap_One_Cent` (aportación 9.999,97) | `$3,000.00` en `Art85_At_Cap` (aportación 10.000,00) | `$3,000.01` antes del tope en `Art85_Above_Cap_One_Cent` (aportación 10.000,03), acotado a `$3,000.00` | el tope se aplica a la deducción, no a la aportación |
| `$1,600.00` (límite del art. 86.1) | `$1,599.99` en `Rent_Below_Limit_At_Twenty_Percent` (alquiler 7.999,95) | `$1,600.00` en `Rent_At_Limit_At_Twenty_Percent` (alquiler 8.000,00) | `$1,600.01` antes del tope en `Rent_Above_Limit_At_Twenty_Percent` (alquiler 8.000,05), acotado a `$1,600.00` | los tres puntos son alcanzables al céntimo con el 20 % |
| `$2,800.00` (límite del art. 86.2) | `$2,799.99` en `Rent_Below_Limit_At_Thirty_Five_Percent` (alquiler 7.999,97) | `$2,800.00` en `Rent_At_Limit_At_Thirty_Five_Percent` (alquiler 8.000,00) | `$2,800.01` antes del tope en `Rent_Above_Limit_At_Thirty_Five_Percent` (alquiler 8.000,03), acotado a `$2,800.00` | los tres puntos son alcanzables al céntimo con el 35 % |
| `$68,000.00` (art. 86.8) | `$67,999.99` en `Rent_General_Base_Below_One_Cent` | `$68,000.00` en `Rent_General_Base_At_68K` y `Rent_Savings_Base_At_68K` | `$68,000.01` en `Rent_General_Base_Above_One_Cent` y `Rent_Savings_Base_Above_One_Cent` | las dos bases liquidables se prueban por separado |

### 5.2 Umbrales en años y porcentajes

| Umbral | Valor exacto | Casos |
| :--- | :--- | :--- |
| 30 % (art. 85.1) | tipo del art. 85 | `Art85_One_Thousand` ($300.00 sobre 1.000,00), frente al 20 % y al 35 % de los casos de alquiler |
| 20 % (art. 86.1) | tipo general | `Rent_At_Limit_At_Twenty_Percent` y `Rent_Age_Thirty_Six` (1.400,00 sobre 7.000,00) |
| 35 % (art. 86.2) | tipo incrementado | `Rent_At_Limit_At_Thirty_Five_Percent`, `Rent_Age_Thirty_Five` y `Rent_Disability_At_Least_65` (2.450,00 sobre 7.000,00) |
| 36 años (art. 86.2.c) | 35 cumple, 36 no | `Rent_Age_Thirty_Five`, `Rent_Age_Thirty_Six`, `Rent_Age_Thirty_Seven` |
| 65 % de discapacidad (art. 86.2.d) | `AtLeast65` cumple | `Rent_Disability_At_Least_65`, `Rent_Disability_Between_33_And_65`, `Rent_Disability_None` |

### 5.3 Clases de entrada

| Clase | Declarada por el ticket | Evidencia |
| :--- | :--- | :--- |
| `negative_money` | sí | `Art85_Negative_Contribution` (`-$1,000.00`) y `Rent_Negative_Amounts` (`-$1,000.00`) |
| `zero_divisor` | no | el ticket no la declara. Aun así, el único divisor potencial es el coeficiente del art. 86.6 y su extremo `0.00` está en `Rent_Coefficient_Zero` |
| `empty_and_singleton_list` | no | la `catala-metadata` congelada no tiene ninguna entrada de tipo lista |
| `boundary_dates` | no | la `catala-metadata` congelada no tiene ninguna entrada de tipo fecha: el art. 86.4 remite la situación al devengo y esa fecha la resuelve el llamador antes de invocar el *scope* |

## 6. Dudas y límites de este fichero

### 6.1 El art. 85.2 y el último párrafo del apartado 2 no tienen entrada

El art. 85.2 limita la deducción a determinadas personas (parentesco hasta el cuarto grado, cónyuge o
pareja de hecho, tutela, acogimiento o curatela con facultades de representación) y el párrafo final
excluye «las aportaciones efectuadas por la propia persona con discapacidad titular del patrimonio
protegido». La `catala-metadata` congelada solo recibe `contributions_to_protected_assets`, sin campo
que declare el vínculo ni quién aportó: son precondiciones del llamador (ADR 003 §4.4) y este fichero
no puede hacerlas fallar. Si el Planner quiere probar la exclusión, hace falta una entrada nueva.

### 6.2 La combinación de los tres canales del art. 86.2 no está escrita en la spec

La `catala-metadata` congela `belongs_to_an_increased_percentage_collective`, `taxpayer_age` y
`disability_level` sin decir cómo se combinan. Este fichero aplica la lectura literal del apartado 2
—letras alternativas, luego disyunción: cualquiera de los tres canales activa el 35 % y el límite de
2.800 euros (§1.1, punto 1)— y prueba cada canal en solitario. Si el módulo se queda con el booleano y
trata la edad y el grado como datos informativos, fallan `Rent_Age_Thirty_Five` y
`Rent_Disability_At_Least_65`; si los combina con `and`, fallan además
`Rent_Collective_Flag_Only`. Se abre como duda de contrato del llamador, no como contradicción con el
BOE: el texto no admite otra lectura que la disyunción.

### 6.3 Datos fuera de dominio que no se afirman

Un coeficiente negativo, una subvención negativa y una base liquidable negativa son datos imposibles
del llamador y el texto no dice qué hacer con ellos. Este fichero afirma solo el coeficiente por encima
de 1 (acotado a 1 por ADR 003 §3.e.2) y los importes negativos de las dos deducciones (suelo `$0` por
ADR 003 §4.1), que sí tienen respaldo en los ADR.

### 6.4 El art. 86.7 no se prueba

La asimilación de los cánones o rentas sociales de las cooperativas de vivienda y de las asociaciones
sin ánimo de lucro (con sus exclusiones por opción de compra, servicios hoteleros y Disposición
adicional tercera de la Ley 3/2015) es una calificación del hecho: la entrada es un único importe de
«cantidades satisfechas» y la calificación la hace el llamador (ADR 003 §4.4). No hay campo donde
probarla.

### 6.5 El art. 86.5 (tributación conjunta) llega resuelto

La regla de la conjunta —si alguna persona con derecho cumple los requisitos del apartado 2, se aplica
el porcentaje y el límite de ese apartado, sin multiplicarlo por el número de miembros (art. 99.2)— la
resuelve el llamador antes de invocar el *scope*: la `catala-metadata` no tiene modalidad de declaración
ni número de miembros. `Rent_Collective_Precedence_Over_Base_Rate` fija el resultado que el módulo debe
publicar cuando el hecho llega ya resuelto en el booleano. Es la duda D-12 del backlog.

No hay ninguna otra prelación en los dos artículos: aparte de la exclusión del art. 86.1 («no incluidos
en los colectivos a que se refiere el apartado 2»), los requisitos son copulativos y cada uno falla en
solitario en los casos de §4.7 y §4.8, de modo que el modelo no puede inventar una cadena de
excepciones que el texto no tiene.
