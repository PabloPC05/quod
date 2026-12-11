> Using Madrid_investment_deductions

# Tests (Oracle) — W2-M-15 Deducciones por inversión en nuevas entidades, en entidades del Mercado Alternativo Bursátil y por inversiones de nuevos contribuyentes procedentes del extranjero (arts. 15, 17 y 17 bis)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículos 15, 17 y
17 bis, con las convenciones de `docs/ADR/003-convenciones-de-modelado.md` y el contraste con el
Manual práctico de Renta 2025 que exige `docs/ADR/004-dudas-planner-oleada-2a.md` §6. No se ha
leído ni ejecutado el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es que la
implementación (o la `catala-metadata` congelada) no reproduce el BOE, y se escala con el cierre
JSON sin tocar el caso.

## Texto de partida (cita literal)

- Art. 15.1: «Los contribuyentes podrán aplicar una deducción del 40 por ciento de las cantidades
  invertidas durante el ejercicio en la adquisición de acciones y participaciones sociales como
  consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las
  sociedades mercantiles que revistan la forma de sociedad anónima y sociedad de responsabilidad
  limitada.»
- Art. 15.2: «El límite de deducción aplicable será de 9.279 euros anuales.»
- Art. 15.3: «Para la aplicación de la deducción deberán cumplirse los siguientes requisitos: a)
  Que, como consecuencia de la participación adquirida por el contribuyente, computada junto con
  la que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de
  parentesco, en línea recta o colateral, por consanguinidad o afinidad hasta el tercer grado
  incluido, no se llegue a poseer durante ningún día del año natural más del 40 por 100 del total
  del capital social de la entidad o de sus derechos de voto. b) Que dicha participación se
  mantenga un mínimo de tres años. c) Que la entidad de la que se adquieran las acciones o
  participaciones cumpla los siguientes requisitos: (…)»
- Art. 15.4: «La deducción contenida en este artículo será del 50 por 100 de las cantidades
  invertidas, con un límite de 12.372,00 euros, en el caso de sociedades creadas o participadas
  por universidades o centros de investigación.»
- Art. 15.5: «La deducción contenida en este artículo también será aplicable, en el porcentaje y
  límite establecidos en el apartado 4 y cumpliendo los requisitos establecidos en el apartado 3,
  excepto el contenido en el párrafo 3.º de dicho apartado, por las cantidades invertidas en el
  ejercicio en la adquisición de acciones, participaciones y aportaciones sociales como
  consecuencia de acuerdos de constitución o de ampliación de capital de sociedades anónimas
  laborales, sociedades de responsabilidad limitada laborales y sociedades cooperativas.»
- Art. 17.1: «Los contribuyentes podrán deducir de la cuota íntegra autonómica el 20 por 100 de
  las cantidades invertidas en la adquisición de acciones correspondientes a procesos de
  ampliación de capital o de oferta pública de valores, en ambos casos a través del segmento de
  empresas en expansión del Mercado Alternativo Bursátil aprobado por Acuerdo del Consejo de
  Ministros del 30 de diciembre de 2005, con un máximo de 10.310 euros de deducción.»
- Art. 17.2 b): «Que la participación en la entidad a la que correspondan las acciones o
  participaciones no sea superior al 10 por 100 del capital social.»
- Art. 17.4: «La deducción contenida en este artículo resultará incompatible, para las mismas
  inversiones, con la deducción establecida en el artículo 15 de esta ley.»
- Art. 17 bis.1: «Las personas físicas no residentes en España que se conviertan en contribuyentes
  del Impuesto sobre la Renta de las Personas Físicas en la Comunidad de Madrid, podrán aplicar
  una deducción del 20 por ciento del valor de adquisición, incluyendo los gastos y tributos
  inherentes a la adquisición, excluidos los intereses, que hubieran sido satisfechos por el
  adquirente, de los siguientes elementos patrimoniales: a) Valores representativos de la cesión a
  terceros de capitales propios, negociados o no, en mercados organizados. b) Valores
  representativos de la participación en fondos propios de cualquier tipo de entidad, negociados o
  no, en mercados organizados.»
- Art. 17 bis.2 a): «(…) la participación directa o indirecta del contribuyente, junto con la que
  posean en la misma entidad su cónyuge o cualquier persona unida al contribuyente por parentesco,
  en línea recta o colateral, por consanguinidad o afinidad, hasta el segundo grado incluido, no
  puede ser, durante ningún día de los años naturales de mantenimiento de la participación,
  superior al 40 por ciento del capital social de la entidad o de sus derechos de voto (…)»
- Art. 17 bis.5: «La deducción contenida en este artículo resultará incompatible, para las mismas
  inversiones, con las deducciones establecidas en los artículos 15 y 17.»

El art. 18 **no** figura en este ticket: su apartado 1 se refiere a las deducciones de los arts. 6,
7 y 8 y su apartado 2 a las de los arts. 10, 10 bis, 10 ter, 11, 11 bis, 13 y 13 bis. Ninguna de
las tres deducciones de los arts. 15, 17 y 17 bis tiene límite de base imponible, y estas pruebas
no le añaden uno.

## Contraste con el Manual práctico de Renta 2025 (ADR 004 §6)

Páginas de la AEAT consultadas (parte 2 del Manual, deducciones autonómicas, Comunidad de Madrid):

- «Por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de
  reciente creación» (art. 15), <https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-madrid/inversion-adquisicion-acciones-participaciones-sociales.html>
- «Por inversiones realizadas en entidades cotizadas en el mercado alternativo bursátil» (art. 17),
  <https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-madrid/inversiones-realizadas-entidades-cotizadas.html>
- «Por inversiones de nuevos contribuyentes procedentes del extranjero» (art. 17 bis),
  <https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-madrid/inversiones-nuevos-contribuyentes-procedentes-extranjero.html>

Lo que el Manual añade o aclara, y que el BOE no dice con esta claridad:

1. **Art. 15, tres tipos de inversión con tres límites independientes.** El Manual transcribe los
   tres regímenes (40 % con 9.279 euros para sociedades anónimas y limitadas ordinarias; 50 % con
   12.372 euros para sociedades anónimas laborales, limitadas laborales y cooperativas; 50 % con
   12.372 euros para sociedades creadas o participadas por universidades o centros de
   investigación) y remata con un «Importante: téngase en cuenta que la deducción se aplica por
   tres tipos de inversiones diferentes, para cada una de las cuales se establece un límite
   distinto e independiente». Es la lectura que se fija aquí: el límite de 9.279 euros del art.
   15.2 grava el bloque general y el de 12.372,00 euros del art. 15.4 el bloque del 50 %, y **no se
   consumen entre sí**. Los casos `Independent_Limits_Mixed_List` y `Independent_Limits_Both_Capped`
   la discriminan: con un tope único global el máximo del ejercicio sería 9.279 o 12.372 euros y no
   21.651,00.
2. **Art. 17: 20 % y máximo de 10.310 euros**, sin tope adicional. El Manual añade que la
   participación no superior al 10 por 100 y el domicilio en Madrid se exigen «durante los dos años
   siguientes» a la adquisición, que es la lectura del art. 17.3 («deberán cumplirse durante todo
   el plazo de mantenimiento indicado en el apartado a)»). No cambia ninguna cifra.
3. **Art. 17 bis: 20 % del valor de adquisición, sin máximo.** El Manual no publica ningún tope
   para esta deducción, lo que confirma que el silencio del art. 17 bis.1 es deliberado y que
   añadirle uno sería inventar. Los nueve casos `Resident_No_Cap_*` recorren los tres importes del
   backlog y prueban que la deducción se paga entera por encima de ellos.
4. **Art. 17 bis, regla de fallecimiento.** El Manual cierra la sección con «La obligación de
   mantenimiento de la inversión concluirá, en su caso, en la fecha de fallecimiento del
   contribuyente». Esa frase **no está** en el texto fijado del art. 17 bis (verificado por
   búsqueda literal en `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`). No afecta a ningún
   importe y por eso no se prueba aquí, pero queda como duda en el cierre.
5. **Art. 15, requisitos de las inversiones universitarias.** El Manual abre el apartado de
   requisitos con «Los siguientes requisitos y condiciones no son exigibles cuando se trate de
   inversiones efectuadas en entidades creadas o participadas por universidades o centros de
   investigación». El BOE no exime de los requisitos del art. 15.3 en el apartado 4; solo exime
   del párrafo 3.º en el apartado 5, y solo para sociedades laborales y cooperativas. Como la
   exigencia entra por el campo `requirements_met` que fija el llamador, la discrepancia no cambia
   el contrato del `scope`, pero sí puede apagar una deducción que el Manual considera procedente.

Ninguna de las tres deducciones tiene, en el Manual, un porcentaje ni un tope distinto de los del
BOE: el contraste no descubre cifras nuevas y sí una regla de reparto (la independencia de los tres
límites del art. 15) que el BOE deja implícita y que se convierte en el caso de céntimo más
importante de este fichero.

## Cuentas a mano

### Redondeo y suelo

Todas las magnitudes se componen en `decimal` y se convierten a `money` **una sola vez**, en el
último paso (ADR 003 §3.c.1 y §3.d.1, ADR 004 §7): al céntimo más próximo, mitad al alza y alejándose
de cero (`src/core/fiscal_types.catala_en.md` §4). Los topes son importes legales y se comparan con
el valor **exacto** en `decimal`, nunca después de redondear. El resultado de toda deducción en
cuota se acota en `$0` (ADR 003 §4.1): un importe invertido negativo devuelve `$0`, no una
deducción negativa que aumentaría la cuota.

### Art. 15 — 40 % con 9.279,00 y 50 % con 12.372,00

Los dos límites son topes de la **deducción**, no de la inversión, así que la frontera se traduce
en euros invertidos:

| Tope de la deducción | Importe invertido que lo alcanza justo |
| ---: | ---: |
| 9.279,00 al 40 % | 9.279,00 ÷ 0,40 = **23.197,50** |
| 12.372,00 al 50 % | 12.372,00 ÷ 0,50 = **24.744,00** |

El 40 % de un importe con dos decimales es siempre múltiplo de 0,004, de modo que `u−0,01` y
`u+0,01` de la deducción **no** se alcanzan exactos: 23.197,49 da 9.278,996 (redondea a 9.279,00 y
no discrimina) y 23.197,51 da 9.279,004 (también 9.279,00). Los dos puntos que sí discriminan son
23.197,48 → 9.278,992 → `$9,278.99` y 23.197,52 → 9.279,008, el primero cuyo 40 % sin tope
redondearía a `$9,279.01`. Con el 50 % la granularidad es de medio céntimo y las fronteras sí son
exactas (±0,02 de inversión = ±0,01 de deducción).

| Caso | Cadena exacta en `decimal` | `money` |
| :--- | :--- | ---: |
| lista vacía | no hay inversión que componer | $0.00 |
| importe 0 (los dos regímenes) | 0,40 × 0 = 0 / 0,50 × 0 = 0 | $0.00 |
| 10.000,00 general | 0,40 × 10.000,00 = 4.000,00 | $4,000.00 |
| 10.000,00 universidad | 0,50 × 10.000,00 = 5.000,00 | $5,000.00 |
| 1.234,56 general | 493,824 | $493.82 |
| 1.234,57 general | 493,828 | $493.83 |
| 1.234,57 universidad | 617,285 (mitad exacta de céntimo) | $617.29 |
| 20.000,00 universidad | 0,50 × 20.000,00 = 10.000,00, por encima de 9.279 y por debajo de 12.372 | $10,000.00 |
| 23.197,48 general | 9.278,992, por debajo del tope | $9,278.99 |
| 23.197,50 general | 9.279,000, tope con igualdad | $9,279.00 |
| 23.197,52 general | 9.279,008, recortado por el tope | $9,279.00 |
| 24.743,98 universidad | 12.371,99, por debajo del tope | $12,371.99 |
| 24.744,00 universidad | 12.372,00, tope con igualdad | $12,372.00 |
| 24.744,02 universidad | 12.372,01, recortado por el tope | $12,372.00 |
| 3 × 333,33 general | 3 × 133,332 = 399,996 | $400.00 |
| 20.000,00 general + 20.000,00 universidad | 8.000,00 + 10.000,00 = 18.000,00 | $18,000.00 |
| 30.000,00 general + 30.000,00 universidad | 9.279,00 + 12.372,00 = 21.651,00 | $21,651.00 |
| 2 × 20.000,00 general | 16.000,00 → tope 9.279,00 | $9,279.00 |
| 10.000,00 + 13.000,00 general | 4.000,00 + 5.200,00 = 9.200,00 | $9,200.00 |

El caso de 3 × 333,33 fija el redondeo único de la lista: cada producto exacto es 133,332 y la
suma 399,996 se convierte a `money` una sola vez, `$400.00`; redondear cada inversión antes de sumar
daría 133,33 × 3 = `$399.99`. El contrato congelado declara
`amount_per_investment content list of decimal`, que es exactamente el arrastre exacto del ADR 003
§3.c.2.

### Art. 17 — 20 % con 10.310,00

10.310,00 ÷ 0,20 = **51.550,00** de inversión agota el tope; cada céntimo de inversión son dos
décimas de céntimo de deducción, así que ±0,05 de inversión = ±0,01 de deducción y las dos
fronteras son exactas.

| Caso | Cadena exacta en `decimal` | `money` |
| :--- | :--- | ---: |
| inversión 0 | 0,20 × 0 = 0 | $0.00 |
| 100.000,00 sin requisitos | no hay derecho a la deducción | $0.00 |
| 1.000,00 | 200,00 | $200.00 |
| 51.549,95 | 10.309,99 | $10,309.99 |
| 51.550,00 | 10.310,00, tope con igualdad | $10,310.00 |
| 51.550,05 | 10.310,01, recortado | $10,310.00 |
| −1.000,00 | −200,00 → suelo | $0.00 |
| 1.000,02 | 200,004 | $200.00 |
| 1.000,03 | 200,006 | $200.01 |
| 1.234,56 | 246,912 | $246.91 |

### Art. 17 bis — 20 % sin máximo

El precepto no fija tope, así que el backlog no tiene aquí un umbral que agotar: los importes
9.279,00, 10.310,00 y 12.372,00 se prueban como **sondas** de que no existe tope, con el valor de
la deducción en sus cuatro puntos (`0`, `u−0,01`, `u`, `u+0,01`) alrededor de cada uno.

| Caso | Cadena exacta en `decimal` | `money` |
| :--- | :--- | ---: |
| valor de adquisición 0 | 0,20 × 0 = 0 | $0.00 |
| 10.000,00 sin requisitos | no hay derecho a la deducción | $0.00 |
| 10.000,00 con el art. 15 o el 17 ya aplicado | incompatible para las mismas inversiones | $0.00 |
| 1.000,00 | 200,00 | $200.00 |
| 46.394,95 / 46.395,00 / 46.395,05 | 9.278,99 / 9.279,00 / 9.279,01 | $9,278.99 / $9,279.00 / $9,279.01 |
| 51.549,95 / 51.550,00 / 51.550,05 | 10.309,99 / 10.310,00 / 10.310,01 | $10,309.99 / $10,310.00 / $10,310.01 |
| 61.859,95 / 61.860,00 / 61.860,05 | 12.371,99 / 12.372,00 / 12.372,01 | $12,371.99 / $12,372.00 / $12,372.01 |
| 500.000,00 | 100.000,00 | $100,000.00 |
| −500,00 | −100,00 → suelo | $0.00 |
| 1.234,56 | 246,912 | $246.91 |
| 2.500,03 | 500,006 | $500.01 |

Los tres puntos de cada sonda son los que distinguen «sin tope» de «con el tope de la deducción
vecina»: si el módulo recortara en 9.279,00, 10.310,00 o 12.372,00, las filas `u+0,01` darían el
tope en lugar de `$9,279.01`, `$10,310.01` o `$12,372.01`.

### Umbrales de participación y de plantilla: no son aseverables

Los umbrales `40%` y `10%` del backlog son requisitos **de la inversión**, no del cálculo: el
art. 15.3 a) prohíbe poseer «más del 40 por 100» del capital, el art. 17.2 b) exige una
participación «no superior al 10 por 100» y el art. 17 bis.2 a) vuelve al «40 por ciento» para los
valores no negociados. Con la `catala-metadata` congelada los tres llegan resueltos en el booleano
`requirements_met`, de modo que este fichero prueba las dos ramas del booleano (con requisitos se
calcula la deducción; sin ellos vale `$0`) y **no** inventa una comparación de capital que el
contrato no recibe. Lo mismo vale para la plantilla del art. 15.3 c) 3.º y 4.º y para el plazo de
mantenimiento de tres, dos y seis años: son precondiciones del llamador (ADR 003 §4.4). Queda como
duda en el cierre que el `10%` y el `40%` del backlog no tengan un caso de frontera propio.

### Escala autonómica y columna «cuota íntegra»

El prompt del rol pide además los tramos de la escala autonómica en sus límites y la coherencia de
la columna «cuota íntegra» del cuadro del BOE, pero los arts. 15, 17 y 17 bis no contienen escala
ni cuota íntegra: la escala de Madrid es el art. 1 y su ticket es W2-M-01
(`Madrid_regional_gross_tax`), ya cubierto en `test_madrid_regional_gross_tax_oracle.catala_en.md`.
Aquí no se duplica ni se inventa.

Los dos `internal` de la spec (`amount_per_investment` y `deduction_amount`) no son aseverables
desde un `scope` de test: `clerk typecheck` responde que no son salidas declaradas del `scope`. Por
eso los porcentajes, los topes y el redondeo se fijan por la **salida** de cada escenario.

## Casos — Art. 15 (MadridNewEntityInvestmentDeduction)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Investments_Empty_List:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Investments_Empty_List:
  # empty_and_singleton_list: sin inversiones no hay cantidades que componer ni tope que aplicar.
  definition result.investments equals
      []
  assertion result.new_entity_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Singleton_Zero_Amount_General:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Singleton_Zero_Amount_General:
  # empty_and_singleton_list y frontera 0 del umbral: lista de una sola inversión de $0 al 40 %.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $0 -- university_or_research_entity: false -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Singleton_Zero_Amount_Fifty_Percent:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Singleton_Zero_Amount_Fifty_Percent:
  # Frontera 0 en el régimen del art. 15.4: 0,50 × $0 = $0 y el tope de 12.372,00 no interviene.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $0 -- university_or_research_entity: true -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_General_Forty_Percent:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_General_Forty_Percent:
  # Art. 15.1: 40 % de 10.000,00 = 4.000,00. Un módulo que aplique el 50 % del apartado 4 a todo
  # devuelve $5,000.00 y uno que aplique el 20 % del art. 17 devuelve $2,000.00.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $10,000.00 -- university_or_research_entity: false -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_University_Fifty_Percent:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_University_Fifty_Percent:
  # Art. 15.4: 50 % de 10.000,00 = 5.000,00. Es la frontera del porcentaje 50 % del backlog.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $10,000.00 -- university_or_research_entity: true -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_General_Rounding_Down:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_General_Rounding_Down:
  # 0,40 × 1.234,56 = 493,824: tercer decimal 4, baja a 493,82.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $1,234.56 -- university_or_research_entity: false -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $493.82
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_General_Rounding_Up:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_General_Rounding_Up:
  # 0,40 × 1.234,57 = 493,828: tercer decimal 8, sube a 493,83. Truncar daría $493.82.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $1,234.57 -- university_or_research_entity: false -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $493.83
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_University_Half_Cent_Tie:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_University_Half_Cent_Tie:
  # 0,50 × 1.234,57 = 617,285: medio céntimo exacto, que se redondea alejándose de cero (ADR 003
  # §3.d.1) a 617,29. Truncar daría $617.28.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $1,234.57 -- university_or_research_entity: true -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $617.29
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Cap_9279_Below:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Cap_9279_Below:
  # u−0,01 del tope de 9.279,00: 0,40 × 23.197,48 = 9.278,992, redondea a $9,278.99 y el tope no
  # interviene.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $23,197.48 -- university_or_research_entity: false -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $9,278.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Cap_9279_Exact:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Cap_9279_Exact:
  # u del tope de 9.279,00: es el importe invertido que lo agota justo, 9.279,00 ÷ 0,40 =
  # 23.197,50. La igualdad no recorta nada.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $23,197.50 -- university_or_research_entity: false -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $9,279.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Cap_9279_Above:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Cap_9279_Above:
  # u+0,01 del tope: con el 40 % no se alcanza exacto (los productos son múltiplos de 0,004).
  # 0,40 × 23.197,52 = 9.279,008 es el primer importe cuyo 40 % redondearía a $9,279.01 sin tope;
  # con el tope se queda en $9,279.00.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $23,197.52 -- university_or_research_entity: false -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $9,279.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Cap_12372_Below:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Cap_12372_Below:
  # u−0,01 del tope del art. 15.4: 0,50 × 24.743,98 = 12.371,99 exacto.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $24,743.98 -- university_or_research_entity: true -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $12,371.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Cap_12372_Exact:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Cap_12372_Exact:
  # u del tope del art. 15.4: 12.372,00 ÷ 0,50 = 24.744,00 de inversión.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $24,744.00 -- university_or_research_entity: true -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Cap_12372_Above:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Cap_12372_Above:
  # u+0,01 del tope del art. 15.4: 0,50 × 24.744,02 = 12.372,01, recortado a $12,372.00. Sin tope
  # serían $12,372.01.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $24,744.02 -- university_or_research_entity: true -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_University_Above_9279_Below_12372:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_University_Above_9279_Below_12372:
  # El tope de 9.279,00 del art. 15.2 no se aplica al régimen del art. 15.4: 0,50 × 20.000,00 =
  # 10.000,00, que supera 9.279 y cabe en 12.372. Un módulo con un solo tope de 9.279 devuelve
  # $9,279.00.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $20,000.00 -- university_or_research_entity: true -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Requirements_Not_Met:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Requirements_Not_Met:
  # Art. 15.3: «Para la aplicación de la deducción deberán cumplirse los siguientes requisitos».
  # Sin ellos no hay derecho aunque la inversión sea de 10.000,00.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $10,000.00 -- university_or_research_entity: false -- requirements_met: false }]
  assertion result.new_entity_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Requirements_Per_Investment:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Requirements_Per_Investment:
  # El requisito es de cada inversión, no de la lista: 0,40 × 10.000,00 de la que no cumple no
  # computa y la que sí cumple aporta 4.000,00. Un módulo que anule la lista entera devuelve $0.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $10,000.00 -- university_or_research_entity: false -- requirements_met: false }
      ; Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $10,000.00 -- university_or_research_entity: false -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Negative_Investment:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Negative_Investment:
  # negative_money: 0,40 × −1.000,00 = −400,00 es un importe fuera de dominio; el suelo en $0 de
  # toda deducción en cuota (ADR 003 §4.1) impide que aumente la cuota.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: -$1,000.00 -- university_or_research_entity: false -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Single_Rounding_Across_Investments:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Single_Rounding_Across_Investments:
  # ADR 003 §3.c.2 y §3.d.1: cada inversión de la lista se compone en decimal (0,40 × 333,33 =
  # 133,332) y la suma 399,996 se convierte a money una sola vez: $400.00. Redondear cada inversión
  # antes de sumar daría 133,33 × 3 = $399.99.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $333.33 -- university_or_research_entity: false -- requirements_met: true }
      ; Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $333.33 -- university_or_research_entity: false -- requirements_met: true }
      ; Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $333.33 -- university_or_research_entity: false -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Independent_Limits_Mixed_List:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Independent_Limits_Mixed_List:
  # Los tres límites del art. 15 son independientes (Manual práctico de Renta 2025, art. 15,
  # «límite distinto e independiente»; ADR 004 §6): 0,40 × 20.000,00 = 8.000,00 del bloque general
  # y 0,50 × 20.000,00 = 10.000,00 del bloque del 50 %, sin que ninguno consuma el del otro, porque
  # 8.000,00 cabe en 9.279,00 y 10.000,00 en 12.372,00. Con un tope único global serían 9.279,00 o
  # 12.372,00.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $20,000.00 -- university_or_research_entity: false -- requirements_met: true }
      ; Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $20,000.00 -- university_or_research_entity: true -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $18,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Independent_Limits_Both_Capped:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Independent_Limits_Both_Capped:
  # El máximo anual del art. 15 con los dos regímenes: el bloque general aporta su tope de 9.279,00
  # (0,40 × 30.000,00 = 12.000,00, recortado) y el del 50 % el suyo de 12.372,00 (0,50 × 30.000,00
  # = 15.000,00, recortado). Total 9.279,00 + 12.372,00 = $21,651.00.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $30,000.00 -- university_or_research_entity: false -- requirements_met: true }
      ; Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $30,000.00 -- university_or_research_entity: true -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $21,651.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Cap_Applies_To_Annual_Total:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Cap_Applies_To_Annual_Total:
  # El tope es «anual» (art. 15.2), no por inversión: dos inversiones de 20.000,00 al 40 % dan
  # 16.000,00 exactos y se recortan a $9,279.00. Un tope por inversión daría 8.000,00 × 2.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $20,000.00 -- university_or_research_entity: false -- requirements_met: true }
      ; Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $20,000.00 -- university_or_research_entity: false -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $9,279.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_List_Below_Cap:
  output result scope Madrid_investment_deductions.MadridNewEntityInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_List_Below_Cap:
  # Dos inversiones generales que suman 9.200,00, por debajo del tope: 4.000,00 + 5.200,00.
  definition result.investments equals
      [Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $10,000.00 -- university_or_research_entity: false -- requirements_met: true }
      ; Madrid_investment_deductions.MadridEntityInvestment { -- investment_amount: $13,000.00 -- university_or_research_entity: false -- requirements_met: true }]
  assertion result.new_entity_investment_deduction = $9,200.00
```

## Casos — Art. 17 (MadridMabInvestmentDeduction)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Mab_Zero_Amount:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Mab_Zero_Amount:
  # Frontera 0 del umbral: 0,20 × $0 = $0.
  definition result.investment_amount equals $0
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Mab_Requirements_Not_Met:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Mab_Requirements_Not_Met:
  # Art. 17.2: dos años de mantenimiento, participación no superior al 10 %, domicilio en Madrid y
  # actividad económica. Sin ellos, una inversión de 100.000,00 no deduce nada.
  definition result.investment_amount equals $100,000.00
  definition result.requirements_met equals false
  assertion result.mab_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Mab_Twenty_Percent:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Mab_Twenty_Percent:
  # Art. 17.1: 20 % de 1.000,00 = 200,00. Un módulo que aplique el 40 % del art. 15 devuelve
  # $400.00.
  definition result.investment_amount equals $1,000.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Mab_Cap_10310_Below:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Mab_Cap_10310_Below:
  # u−0,01 del máximo de 10.310,00: 0,20 × 51.549,95 = 10.309,99 exacto.
  definition result.investment_amount equals $51,549.95
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $10,309.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Mab_Cap_10310_Exact:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Mab_Cap_10310_Exact:
  # u del máximo: 10.310,00 ÷ 0,20 = 51.550,00 de inversión, tope con igualdad.
  definition result.investment_amount equals $51,550.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $10,310.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Mab_Cap_10310_Above:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Mab_Cap_10310_Above:
  # u+0,01 del máximo: 0,20 × 51.550,05 = 10.310,01, recortado a $10,310.00. Sin tope serían
  # $10,310.01.
  definition result.investment_amount equals $51,550.05
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $10,310.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Mab_Negative_Investment:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Mab_Negative_Investment:
  # negative_money: 0,20 × −1.000,00 = −200,00, acotado en $0 (ADR 003 §4.1).
  definition result.investment_amount equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Mab_Rounding_Down:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Mab_Rounding_Down:
  # 0,20 × 1.000,02 = 200,004: baja a $200.00.
  definition result.investment_amount equals $1,000.02
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Mab_Rounding_Up:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Mab_Rounding_Up:
  # 0,20 × 1.000,03 = 200,006: sube a $200.01. Truncar daría $200.00.
  definition result.investment_amount equals $1,000.03
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $200.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Mab_Rounding_Third_Decimal:
  output result scope Madrid_investment_deductions.MadridMabInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Mab_Rounding_Third_Decimal:
  # 0,20 × 1.234,56 = 246,912: un solo redondeo al céntimo, $246.91.
  definition result.investment_amount equals $1,234.56
  definition result.requirements_met equals true
  assertion result.mab_investment_deduction = $246.91
```

## Casos — Art. 17 bis (MadridNewResidentInvestmentDeduction)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_Zero_Value:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_Zero_Value:
  # Frontera 0: 0,20 × $0 = $0.
  definition result.acquisition_value equals $0
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_Requirements_Not_Met:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_Requirements_Not_Met:
  # Art. 17 bis.2: no residente los cinco años anteriores, inversión en el ejercicio de la
  # residencia o el siguiente, seis años de mantenimiento y, en valores no negociados, 40 % y
  # paraíso fiscal. Sin ellos no hay deducción.
  definition result.acquisition_value equals $10,000.00
  definition result.requirements_met equals false
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_Incompatible_With_15_And_17:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_Incompatible_With_15_And_17:
  # Art. 17 bis.5: incompatible «para las mismas inversiones» con los arts. 15 y 17; la elección
  # llega como dato. Con la deducción del 15 o del 17 ya aplicada, esta no se suma.
  definition result.acquisition_value equals $10,000.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals true
  assertion result.new_resident_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_Twenty_Percent:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_Twenty_Percent:
  # Art. 17 bis.1: 20 % de 1.000,00 = 200,00, con el valor de adquisición ya comprensivo de gastos
  # y tributos y sin intereses, que es lo que llega como dato.
  definition result.acquisition_value equals $1,000.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_9279_Below:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_9279_Below:
  # Sonda u−0,01 del tope del art. 15: 0,20 × 46.394,95 = 9.278,99 exacto.
  definition result.acquisition_value equals $46,394.95
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $9,278.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_9279_Exact:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_9279_Exact:
  # Sonda u del tope del art. 15: 0,20 × 46.395,00 = 9.279,00 exacto.
  definition result.acquisition_value equals $46,395.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $9,279.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_9279_Above:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_9279_Above:
  # Sonda u+0,01 del tope del art. 15: 0,20 × 46.395,05 = 9.279,01 y el precepto no fija máximo,
  # así que se paga entero. Con el tope de 9.279,00 devolvería $9,279.00.
  definition result.acquisition_value equals $46,395.05
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $9,279.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_10310_Below:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_10310_Below:
  # Sonda u−0,01 del máximo del art. 17: 0,20 × 51.549,95 = 10.309,99 exacto.
  definition result.acquisition_value equals $51,549.95
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $10,309.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_10310_Exact:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_10310_Exact:
  # Sonda u del máximo del art. 17: 0,20 × 51.550,00 = 10.310,00 exacto.
  definition result.acquisition_value equals $51,550.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $10,310.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_10310_Above:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_10310_Above:
  # Sonda u+0,01 del máximo del art. 17: 0,20 × 51.550,05 = 10.310,01 y se paga entero, porque el
  # art. 17 bis.1 no fija máximo. Con el máximo del art. 17 devolvería $10,310.00.
  definition result.acquisition_value equals $51,550.05
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $10,310.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_12372_Below:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_12372_Below:
  # Sonda u−0,01 del tope del art. 15.4: 0,20 × 61.859,95 = 12.371,99 exacto.
  definition result.acquisition_value equals $61,859.95
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $12,371.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_12372_Exact:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_12372_Exact:
  # Sonda u del tope del art. 15.4: 0,20 × 61.860,00 = 12.372,00 exacto.
  definition result.acquisition_value equals $61,860.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $12,372.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_12372_Above:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_No_Cap_At_12372_Above:
  # Sonda u+0,01 del tope del art. 15.4: 0,20 × 61.860,05 = 12.372,01 y se paga entero. Con el tope
  # de 12.372,00 devolvería $12,372.00.
  definition result.acquisition_value equals $61,860.05
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $12,372.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_Far_Above_Any_Cap:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_Far_Above_Any_Cap:
  # El art. 17 bis no tiene máximo: 0,20 × 500.000,00 = 100.000,00, muy por encima de los tres
  # importes del backlog. Cualquier tope añadido por el módulo se ve aquí.
  definition result.acquisition_value equals $500,000.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $100,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_Negative_Acquisition:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_Negative_Acquisition:
  # negative_money: 0,20 × −500,00 = −100,00, acotado en $0 (ADR 003 §4.1).
  definition result.acquisition_value equals -$500.00
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_Rounding_Down:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_Rounding_Down:
  # 0,20 × 1.234,56 = 246,912: baja a $246.91.
  definition result.acquisition_value equals $1,234.56
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $246.91
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M15_Resident_Rounding_Up:
  output result scope Madrid_investment_deductions.MadridNewResidentInvestmentDeduction
scope Test_Oracle_Madrid_W2M15_Resident_Rounding_Up:
  # 0,20 × 2.500,03 = 500,006: sube a $500.01. Truncar daría $500.00.
  definition result.acquisition_value equals $2,500.03
  definition result.requirements_met equals true
  definition result.articles_15_and_17_deductions_applied equals false
  assertion result.new_resident_investment_deduction = $500.01
```

## Qué fija cada caso y qué queda abierto

Los 50 escenarios cubren, en el orden del prompt del rol:

1. **Fronteras por umbral** (`0`, `u−0,01`, `u`, `u+0,01`) de los tres importes del backlog:
   9.279,00 (general del art. 15 y sonda en el 17 bis), 12.372,00 (art. 15.4 y sonda en el 17 bis)
   y 10.310,00 (art. 17 y sonda en el 17 bis). Los porcentajes 40 %, 50 % y 20 % se fijan con un
   caso de tasa limpio por régimen y con el de medio céntimo del 50 %. El 10 % y el 40 % de
   participación no son calculables desde el contrato congelado (ver arriba).
2. **`empty_and_singleton_list`:** lista vacía, lista de un solo elemento y listas de dos y tres.
3. **`negative_money`:** tres importes negativos literales, uno por `scope`, todos con suelo en `$0`
   (ADR 003 §4.1).
4. **Redondeo único y suelo en `$0`:** los casos de tercer decimal, el de medio céntimo exacto y el
   de 3 × 333,33 que separa «una conversión al final» de «una conversión por inversión».
5. **Cadena de excepciones del art. 17 bis:** el orden requisitos → incompatibilidad → cálculo, y el
   art. 15.3 por inversión en lugar de por lista.

Queda abierto y se escala en `docs/ticket_reports/W2-M-15__oracle.json`: la independencia de los
tres límites del art. 15 (que el BOE no dice y el Manual sí), el nombre `university_or_research_entity`
para un régimen que también cubre sociedades laborales y cooperativas, la exención de requisitos que
el Manual concede a las inversiones universitarias, y la regla de fallecimiento del art. 17 bis que
solo aparece en el Manual.
