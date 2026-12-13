> Using Ss_reta_computable_income

# Tests (Oracle) — W4-SS-03 RETA: rendimientos computables, deducción por gastos genéricos y promedio mensual

Oracle ciego del ticket `W4-SS-03` (LGSS 308.1.c), reglas 1.ª y 2.ª, y LIRPF 30.2.1.ª; artículos de
apoyo LGSS 308.1.a) regla 1.ª, LGSS 308.1.c) regla 3.ª y LIRPF 28.1). Los valores esperados de este
fichero están deducidos **a mano** del texto fijado, con la aritmética escrita junto a cada caso, y
no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Texto fijado:
`sources/lgss_8_2015/2026/BOE-A-2015-11724.md` (BOE-A-2015-11724, commit
`0ad8e3af910bb20bcf78c74380661288b1ebd12b`) líneas 5653 a 5671, y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764, commit
`688dc2066620c95c604b1d2673bcc8e1b8c5386b`) líneas 1134 a 1136 y 1172 a 1176. La interfaz que se
prueba es la `catala-metadata` congelada en `docs/wave4_backlog/cotizaciones.json`, con huella
`37a237f4fc9670c718a829831912c25f6bc517bd4e0636b23737e76d61a80555`, que es la recongelación de
ADR 028 §2.1: añade la entrada `income_imputed_by_entity_in_income_attribution` para el párrafo
quinto de la regla 1.ª y fija la numeración de párrafos de su §2.5 (el párrafo quinto es el de las
entidades en atribución de rentas y el sexto el del autónomo societario del art. 305.2.b)).

## 1. El texto que fija los rendimientos computables

Art. 308.1.c) regla 1.ª, copiado literalmente del texto fijado
(`sources/lgss_8_2015/2026/BOE-A-2015-11724.md`, líneas 5653 a 5667):

1.ª Los importes económicos que determinarán las bases de cotización y las cuotas mensuales definitivas estarán constituidos por los rendimientos computables procedentes de todas las actividades económicas, empresariales o profesionales, ejercidas por la persona trabajadora por cuenta propia o autónoma en cada ejercicio, a título individual o como socio o integrante de cualquier tipo de entidad en los términos establecidos en el presente artículo.

El rendimiento computable de cada una de las actividades ejercidas por la persona trabajadora por cuenta propia o autónoma se calculará de acuerdo con lo previsto en las normas del Impuesto sobre la Renta de las Personas Físicas para el cálculo del rendimiento neto, en los términos previstos en el presente artículo.

Para las actividades económicas que determinen el rendimiento neto por el método de estimación directa, el rendimiento computable será el rendimiento neto, incrementado en el importe de las cuotas de la Seguridad Social y aportaciones a mutualidades alternativas del titular de la actividad.

Para las actividades económicas que determinen el rendimiento neto por el método de estimación objetiva, el rendimiento computable será el rendimiento neto previo minorado en el caso de actividades agrícolas, forestales y ganaderas y el rendimiento neto previo en el resto de supuestos.

Para los rendimientos de actividades económicas imputados al contribuyente por entidades en atribución de rentas, el rendimiento computable imputado a la persona trabajadora por cuenta propia o autónoma será, para el método de estimación directa, el rendimiento neto y, para el método de estimación objetiva, en el caso de actividades agrícolas, forestales y ganaderas, el rendimiento neto minorado, y el rendimiento neto previo en el resto de los supuestos.

En el caso de los trabajadores por cuenta propia o autónomos a los que se refiere el artículo 305.2.b), se computarán en los términos que se determinen reglamentariamente, la totalidad de los rendimientos íntegros, dinerarios o en especie, derivados de la participación en los fondos propios de aquellas entidades en las que reúna, en la fecha de devengo del Impuesto sobre Sociedades, una participación igual o superior al 33 % del capital social o teniendo la condición de administrador, una participación igual o superior al 25%, así como la totalidad de los rendimientos de trabajo derivados de su actividad en dichas entidades.

Del mismo modo se computarán, de manera adicional a los rendimientos que pudieran obtener de su propia actividad económica, los rendimientos íntegros de trabajo o capital mobiliario, dinerarios o en especie, derivados de su condición de socios trabajadores de las cooperativas de trabajo asociado que hayan optado por su inclusión en el Régimen Especial de Trabajadores Autónomos en virtud de lo establecido en el artículo 14.

En el caso de las personas trabajadoras por cuenta propia o autónomas a los que se refiere el artículo 305.2, c), d) y e) se computarán además la totalidad de los rendimientos íntegros de trabajo o capital mobiliario, dinerarios o en especie, derivados de su condición de socios o comuneros en las entidades a las que se refiere dicho artículo.

## 2. El texto que fija la deducción por gastos genéricos

Art. 308.1.c) regla 2.ª, copiado literalmente del texto fijado
(`sources/lgss_8_2015/2026/BOE-A-2015-11724.md`, líneas 5669 a 5671):

2.ª A los rendimientos indicados en la regla anterior se les aplicará una deducción por gastos genéricos del 7 por ciento, salvo en el caso de las personas trabajadoras por cuenta propia o autónomas incluidos en este régimen especial al amparo de lo establecido en las letras b) y e) del artículo 305.2 de esta ley, en que la deducción será del 3 por ciento.

Para la aplicación del último porcentaje indicado del 3 por ciento bastará con haber figurado noventa días en alta en este régimen especial, en cualquiera de los supuestos contemplados en las referidas letras, durante el período a regularizar.

## 3. El texto del IRPF al que remite

Art. 28.1 LIRPF, copiado literalmente del texto fijado
(`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, líneas 1134 a 1136):

1\. El rendimiento neto de las actividades económicas se determinará según las normas del Impuesto sobre Sociedades, sin perjuicio de las reglas especiales contenidas en este artículo, en el artículo 30 de esta Ley para la estimación directa, y en el artículo 31 de esta Ley para la estimación objetiva.

A efectos de lo dispuesto en el artículo 108 del texto refundido de la Ley del Impuesto sobre Sociedades, para determinar el importe neto de la cifra de negocios se tendrá en cuenta el conjunto de actividades económicas ejercidas por el contribuyente.

Art. 30.2.1.ª LIRPF, copiado literalmente del texto fijado
(`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, líneas 1172 a 1176):

2\. Junto a las reglas generales del artículo 28 de esta Ley se tendrán en cuenta las siguientes especiales:

1.ª No tendrán la consideración de gasto deducible las aportaciones a mutualidades de previsión social del propio empresario o profesional, sin perjuicio de lo previsto en el artículo 51 de esta Ley.

No obstante, tendrán la consideración de gasto deducible las cantidades abonadas en virtud de contratos de seguro, concertados con mutualidades de previsión social por profesionales no integrados en el régimen especial de la Seguridad Social de los trabajadores por cuenta propia o autónomos, cuando, a efectos de dar cumplimiento a la obligación prevista en la disposición adicional decimoquinta de la Ley 30/1995, de 8 de noviembre, de ordenación y supervisión de los seguros privados, actúen como alternativas al régimen especial de la Seguridad Social mencionado, en la parte que tenga por objeto la cobertura de contingencias atendidas por dicho régimen especial, con el límite de la cuota máxima por contingencias comunes que esté establecida, en cada ejercicio económico, en el citado régimen especial.

## 4. Qué se deduce de ese texto, magnitud a magnitud

Los tres *scopes* de la `catala-metadata` congelada, con su fórmula escrita a mano:

1. **`SsRetaComputableIncome`** (regla 1.ª). Dos ramas excluyentes por el método del IRPF:
   - estimación directa: `C = R + K`, con `R` = `net_income` y `K` =
     `social_security_and_mutual_fund_contributions`. La regla dice «el rendimiento computable será
     el rendimiento neto, **incrementado en** el importe de las cuotas»: es una suma de dos importes
     que se liquidan, se hace en `money` y no arrastra fracción de céntimo (ADR 003 §3.b).
   - estimación objetiva: `C = P − (si la actividad es agrícola, forestal o ganadera entonces M
     si no $0)`, con `P` = `objective_estimation_prior_net_income` y `M` =
     `agricultural_forestry_or_livestock_minimisation`. En el resto de supuestos el rendimiento
     computable es «el rendimiento neto previo», sin minoración: la minoración solo existe «en el
     caso de actividades agrícolas, forestales y ganaderas».
   - `net_income` y sus cuotas **no intervienen** en la rama objetiva, y `P` y `M` no intervienen en
     la directa. Eso es lo que fijan los casos 7 y 13: la rama que no aplica lleva importes
     deliberadamente distintos para que un módulo que sume de más quede en evidencia.
   - párrafo quinto (entidades en atribución de rentas), con
     `E` = `income_imputed_by_entity_in_income_attribution` = `true`: el precepto quiere «para el
     método de estimación directa, **el rendimiento neto**» —la misma expresión que el párrafo
     tercero, pero **sin** la coma y el «incrementado en el importe de las cuotas»—, de modo que
     `C = R` y `K` no se suma. En estimación objetiva el párrafo repite la regla del párrafo cuarto
     (agrícola, forestal o ganadera: minorada; resto: el rendimiento neto previo), así que la rama
     objetiva **no cambia** con `E`. Es la lectura de ADR 028 §2.1 y de su indicación al Oracle:
     `R = $10,000.00` con `K = $3,000.00` da `$13,000.00` en la actividad propia y `$10,000.00` en
     la imputada por la entidad; `P = $5,000.00` con `M = $500.00` da `$4,500.00` con las dos ramas
     de `E`. La deducción del 7 y del 3 por ciento no depende de `E` (casos 14 a 20 y la cadena del
     apartado 12).
   - párrafo sexto (autónomo societario del art. 305.2.b)) y párrafos séptimo y octavo (socios
     trabajadores de cooperativas y letras c) a e) del art. 305.2): no tienen scope propio en este
     ticket. El sexto vive en `W4-SS-07`; los rendimientos íntegros de los párrafos séptimo y octavo
     entran en `net_income` según su naturaleza y no se desagregan.
2. **`SsRetaGenericExpenseDeduction`** (regla 2.ª). Primero el tipo:
   `t = 3 %` si `autonomous_worker_under_article_305_2_b_or_e` **y**
   `days_registered_in_special_regime >= 90`; `t = 7 %` en todos los demás supuestos. Después la
   deducción y el neto: `G = money(max(0, C × t))` y `N = C − G`. La deducción es un único producto
   `money × decimal`, con un solo redondeo al céntimo (ADR 003 §3.d y §3.e.2), y el neto es una
   resta de importes en `money`.
3. **`SsRetaMonthlyAverageIncome`** (art. 308.1.a) regla 1.ª con el divisor de la regla 3.ª).
   `B = money(decimal(P anual) ÷ decimal(max(meses, 1)))`: una única división, con la cadena en
   `decimal` y una sola conversión a `money` (ADR 003 §3.c.1), y el divisor blindado con
   `Integer.max of (meses, 1)`.

### 4.1 Convenciones con las que se calculan los esperados

- **Redondeo único y mitad alejándose de cero.** `money` redondea a céntimos alejándose de cero en
  cada operación (`src/core/fiscal_types.catala_en.md` §4: `$0.05 / 2 = $0.03`, `$1 / 8 = $0.13`), y
  la norma de Quod es que la cadena se arrastra en `decimal` y se convierte **una sola vez** (ADR 003
  §3.c.1 y §3.d.1). Por eso los casos de medio céntimo están calculados con el valor exacto y un solo
  redondeo: `0,005` y `0,015` suben, y los negativos suben en valor absoluto.
- **El signo de los rendimientos se conserva.** La regla 1.ª no acota nada a `$0`: «solo se acota a
  `$0` donde la ley lo dice» (ADR 003 §4.1) y el art. 308.1.c) no lo dice. Un rendimiento neto
  negativo, o una minoración mayor que el rendimiento neto previo, dan un rendimiento computable
  negativo y el módulo lo publica con su signo: casos 5, 6, 12 y 13 del *scope* 1.
- **La deducción por gastos genéricos nunca es negativa.** Es una minoración de una deducción y, por
  la regla de las deducciones de ADR 003 §4.1, si la base fuera negativa su importe se acota en `$0`
  en lugar de convertirse en un gasto negativo (casos 15 y 16 del *scope* 2); el neto, en cambio,
  conserva el signo de la base.
- **El 7 por ciento es la regla general y el 3 por ciento la excepción condicionada.** El precepto
  escribe el 7 por ciento como principal y el 3 por ciento como «salvo … en que la deducción será
  del 3 por ciento», con la suficiencia de noventa días como condición del último porcentaje
  («bastará con haber figurado noventa días en alta … durante el período a regularizar»). Por debajo
  de noventa días no se alcanza el supuesto del 3 por ciento y opera el 7 por ciento (casos 3 y 5).
  Noventa días exactos ya son suficientes (caso 2), porque «bastará con haber figurado noventa días».
- **El tipo del 7 por ciento y el del 3 por ciento son fracciones en `[0, 1]`**: `7%` = `0.07` y
  `3%` = `0.03`, y se aplican como un producto único sobre el rendimiento computable.
- **El 7 por ciento no depende de los días de alta ni el 3 por ciento deja de exigirlos** cuando el
  trabajador es de las letras b) y e): el caso 5 prueba un autónomo de esas letras con cero días
  (7 por ciento) y el caso 4 uno con noventa y un días (3 por ciento).

## 5. Tabla de casos — `SsRetaComputableIncome` (regla 1.ª)

`R` = `net_income`, `K` = `social_security_and_mutual_fund_contributions`, `P` =
`objective_estimation_prior_net_income`, `M` = `agricultural_forestry_or_livestock_minimisation`,
`A` = `agricultural_forestry_or_livestock_activity`, `E` =
`income_imputed_by_entity_in_income_attribution`.

| # | Caso | Método | `E` | `R` | `K` | `P` | `M` | `A` | Cálculo a mano | Esperado |
| :-- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- | ---: |
| 1 | Estimación directa, los dos sumandos | Directa | no | 30.000,00 | 3.600,00 | 0,00 | 0,00 | no | 30.000,00 + 3.600,00 | 33.600,00 |
| 2 | Estimación directa sin cuotas | Directa | no | 30.000,00 | 0,00 | 0,00 | 0,00 | no | 30.000,00 + 0,00 | 30.000,00 |
| 3 | Frontera `$0` del rendimiento neto | Directa | no | 0,00 | 3.600,00 | 0,00 | 0,00 | no | 0,00 + 3.600,00 | 3.600,00 |
| 4 | Frontera `$0.01` del rendimiento neto | Directa | no | 0,01 | 3.600,00 | 0,00 | 0,00 | no | 0,01 + 3.600,00 | 3.600,01 |
| 5 | Rendimiento neto negativo que se enjuga | Directa | no | −1.000,00 | 1.500,00 | 0,00 | 0,00 | no | −1.000,00 + 1.500,00 | 500,00 |
| 6 | Pérdida que las cuotas no enjugan | Directa | no | −5.000,00 | 1.500,00 | 0,00 | 0,00 | no | −5.000,00 + 1.500,00 | −3.500,00 |
| 7 | Objetiva no agraria: la rama directa no suma | Objetiva | no | 99.999,00 | 5.000,00 | 12.345,67 | 1.234,56 | no | 12.345,67 (sin minorar) | 12.345,67 |
| 8 | Objetiva agraria con minoración | Objetiva | no | 99.999,00 | 5.000,00 | 12.345,67 | 1.234,56 | sí | 12.345,67 − 1.234,56 | 11.111,11 |
| 9 | Objetiva agraria con minoración cero | Objetiva | no | 0,00 | 0,00 | 12.345,67 | 0,00 | sí | 12.345,67 − 0,00 | 12.345,67 |
| 10 | Frontera `$0` del rendimiento neto previo | Objetiva | no | 0,00 | 0,00 | 0,00 | 1.234,56 | no | 0,00 (sin minorar) | 0,00 |
| 11 | Frontera `$0.01` del previo, agraria | Objetiva | no | 0,00 | 0,00 | 0,01 | 0,00 | sí | 0,01 − 0,00 | 0,01 |
| 12 | Minoración mayor que el previo | Objetiva | no | 0,00 | 0,00 | 1.000,00 | 1.500,00 | sí | 1.000,00 − 1.500,00 | −500,00 |
| 13 | Previo negativo, no agraria | Objetiva | no | 0,00 | 0,00 | −2.000,00 | 0,00 | no | −2.000,00 (sin minorar) | −2.000,00 |
| 14 | Imputada por la entidad, directa: no hay incremento | Directa | sí | 10.000,00 | 3.000,00 | 0,00 | 0,00 | no | 10.000,00 (sin sumar 3.000,00) | 10.000,00 |
| 15 | Imputada, directa, frontera `$0` | Directa | sí | 0,00 | 3.600,00 | 0,00 | 0,00 | no | 0,00 (sin sumar 3.600,00) | 0,00 |
| 16 | Imputada, directa, frontera `$0.01` | Directa | sí | 0,01 | 3.600,00 | 0,00 | 0,00 | no | 0,01 (sin sumar 3.600,00) | 0,01 |
| 17 | Imputada, directa, rendimiento negativo | Directa | sí | −1.000,00 | 1.500,00 | 0,00 | 0,00 | no | −1.000,00 (sin sumar 1.500,00) | −1.000,00 |
| 18 | Imputada, objetiva agraria: minoración sí | Objetiva | sí | 0,00 | 0,00 | 5.000,00 | 500,00 | sí | 5.000,00 − 500,00 | 4.500,00 |
| 19 | Imputada, objetiva no agraria: sin minorar | Objetiva | sí | 0,00 | 0,00 | 5.000,00 | 500,00 | no | 5.000,00 (sin minorar) | 5.000,00 |
| 20 | Imputada, objetiva agraria, minoración mayor | Objetiva | sí | 0,00 | 0,00 | 1.000,00 | 1.500,00 | sí | 1.000,00 − 1.500,00 | −500,00 |

## 6. Tabla de casos — `SsRetaGenericExpenseDeduction` (regla 2.ª)

`C` = `computable_income`, `BE` = `autonomous_worker_under_article_305_2_b_or_e`,
`D` = `days_registered_in_special_regime`, `t` = `generic_expense_deduction_rate`,
`G` = `deductible_generic_expenses`, `N` = `net_computable_income`.

| # | Caso | `C` | `BE` | `D` | `t` | `C × t` exacto | `G` | `N` |
| :-- | :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: |
| 1 | Tipo general del 7 % | 33.600,00 | no | 365 | 7 % | 2.352,000 | 2.352,00 | 31.248,00 |
| 2 | Frontera de 90 días, exactos | 33.600,00 | sí | 90 | 3 % | 1.008,000 | 1.008,00 | 32.592,00 |
| 3 | 89 días: no hay 3 % | 33.600,00 | sí | 89 | 7 % | 2.352,000 | 2.352,00 | 31.248,00 |
| 4 | 91 días: sigue el 3 % | 33.600,00 | sí | 91 | 3 % | 1.008,000 | 1.008,00 | 32.592,00 |
| 5 | Cero días de alta | 33.600,00 | sí | 0 | 7 % | 2.352,000 | 2.352,00 | 31.248,00 |
| 6 | Frontera `$0` de la base | 0,00 | sí | 90 | 3 % | 0,000 | 0,00 | 0,00 |
| 7 | Frontera `$0.01` de la base, 3 % | 0,01 | sí | 90 | 3 % | 0,0003 | 0,00 | 0,01 |
| 8 | Frontera `$0.01` de la base, 7 % | 0,01 | no | 0 | 7 % | 0,0007 | 0,00 | 0,01 |
| 9 | Medio céntimo en el 3 % | 0,50 | sí | 90 | 3 % | 0,015 | 0,02 | 0,48 |
| 10 | Medio céntimo en el 7 % | 0,50 | no | 0 | 7 % | 0,035 | 0,04 | 0,46 |
| 11 | Medio céntimo en el 3 %, base 1,50 | 1,50 | sí | 90 | 3 % | 0,045 | 0,05 | 1,45 |
| 12 | Redondeo único en el 7 % | 1.234.567,89 | no | 365 | 7 % | 86.419,7523 | 86.419,75 | 1.148.148,14 |
| 13 | Redondeo único en el 3 % | 1.234.567,89 | sí | 90 | 3 % | 37.037,0367 | 37.037,04 | 1.197.530,85 |
| 14 | Producto exacto sin fracción | 1.000,00 | no | 0 | 7 % | 70,000 | 70,00 | 930,00 |
| 15 | Base negativa, 7 % | −1.000,00 | no | 0 | 7 % | −70,000 | 0,00 | −1.000,00 |
| 16 | Base negativa, 3 % | −1.000,00 | sí | 90 | 3 % | −30,000 | 0,00 | −1.000,00 |

## 7. Tabla de casos — `SsRetaMonthlyAverageIncome` (art. 308.1.a) regla 1.ª y 308.1.c) regla 3.ª)

`B` = `annual_net_computable_income`, `m` = `months_of_the_regularised_period`.

| # | Caso | `B` | `m` | Divisor | Cálculo a mano | Esperado |
| :-- | :--- | ---: | ---: | ---: | :--- | ---: |
| 1 | Año completo | 43.200,00 | 12 | 12 | 43.200,00 ÷ 12 = 3.600,000000 | 3.600,00 |
| 2 | Doceavo con fracción de céntimo | 12.345,67 | 12 | 12 | 12.345,67 ÷ 12 = 1.028,805833 | 1.028,81 |
| 3 | Medio céntimo exacto | 7.200,01 | 2 | 2 | 7.200,01 ÷ 2 = 3.600,005 | 3.600,01 |
| 4 | Un solo mes | 43.200,00 | 1 | 1 | 43.200,00 ÷ 1 | 43.200,00 |
| 5 | **Divisor a cero** | 43.200,00 | 0 | 1 | 43.200,00 ÷ max(0, 1) | 43.200,00 |
| 6 | Once meses | 43.200,00 | 11 | 11 | 43.200,00 ÷ 11 = 3.927,272727 | 3.927,27 |
| 7 | Frontera `$0` del anual | 0,00 | 12 | 12 | 0,00 ÷ 12 | 0,00 |
| 8 | Frontera `$0.01` del anual | 0,01 | 12 | 12 | 0,01 ÷ 12 = 0,000833 | 0,00 |
| 9 | Anual negativo | −12.000,00 | 12 | 12 | −12.000,00 ÷ 12 | −1.000,00 |
| 10 | Anual negativo con medio céntimo | −7.200,01 | 2 | 2 | −7.200,01 ÷ 2 = −3.600,005 | −3.600,01 |
| 11 | Divisor negativo | 43.200,00 | −3 | 1 | 43.200,00 ÷ max(−3, 1) | 43.200,00 |

## 8. `SsRetaComputableIncome`: las dos ramas de la regla 1.ª

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Directa_Suma:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Directa_Suma:
  # Regla 1.ª, párrafo tercero: «el rendimiento computable será el rendimiento neto, incrementado
  # en el importe de las cuotas de la Seguridad Social y aportaciones a mutualidades alternativas
  # del titular de la actividad».
  # net_income: rendimiento neto de la actividad en estimación directa (W1-06, art. 28.1 LIRPF).
  # social_security_and_mutual_fund_contributions: cuotas satisfechas por el titular.
  # 30.000,00 + 3.600,00 = 33.600,00.
  definition result.net_income equals $30,000.00
  definition result.social_security_and_mutual_fund_contributions equals $3,600.00
  definition result.estimation_method equals DirectEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals $0.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = $33,600.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Directa_Sin_Cuotas:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Directa_Sin_Cuotas:
  # El incremento de la regla 1.ª no es una cuota estimada: sin cuotas satisfechas el rendimiento
  # computable es el rendimiento neto. 30.000,00 + 0,00 = 30.000,00.
  definition result.net_income equals $30,000.00
  definition result.social_security_and_mutual_fund_contributions equals $0.00
  definition result.estimation_method equals DirectEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals $0.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = $30,000.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Directa_Rendimiento_Cero:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Directa_Rendimiento_Cero:
  # Frontera inferior del umbral $0 en el rendimiento neto: 0,00 + 3.600,00 = 3.600,00. El cero no
  # es un importe negativo y el incremento se aplica igual.
  definition result.net_income equals $0.00
  definition result.social_security_and_mutual_fund_contributions equals $3,600.00
  definition result.estimation_method equals DirectEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals $0.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = $3,600.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Directa_Rendimiento_Un_Centimo:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Directa_Rendimiento_Un_Centimo:
  # Frontera $0,01 del rendimiento neto: 0,01 + 3.600,00 = 3.600,01. La suma se hace en money y no
  # pierde el céntimo (ADR 003 §3.b).
  definition result.net_income equals $0.01
  definition result.social_security_and_mutual_fund_contributions equals $3,600.00
  definition result.estimation_method equals DirectEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals $0.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = $3,600.01
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Directa_Rendimiento_Negativo:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Directa_Rendimiento_Negativo:
  # Clase de entrada negative_money: rendimiento neto negativo literal. El incremento de la regla
  # 1.ª se aplica sobre el importe con su signo: −1.000,00 + 1.500,00 = 500,00.
  definition result.net_income equals -$1,000.00
  definition result.social_security_and_mutual_fund_contributions equals $1,500.00
  definition result.estimation_method equals DirectEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals $0.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = $500.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Directa_Perdida_No_Enjugada:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Directa_Perdida_No_Enjugada:
  # La regla 1.ª no acota el resultado a $0: «solo se acota a $0 donde la ley lo dice» (ADR 003
  # §4.1) y el art. 308.1.c) no lo dice. −5.000,00 + 1.500,00 = −3.500,00, que se publica con su
  # signo para que la regularización y la base mínima de la tabla decidan después.
  definition result.net_income equals -$5,000.00
  definition result.social_security_and_mutual_fund_contributions equals $1,500.00
  definition result.estimation_method equals DirectEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals $0.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = -$3,500.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Objetiva_No_Agraria:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Objetiva_No_Agraria:
  # Regla 1.ª, párrafo cuarto: «en el resto de supuestos» el rendimiento computable es el
  # rendimiento neto previo, sin minoración, y las cuotas no se suman. Los datos de la rama directa
  # van deliberadamente cargados (99.999,00 + 5.000,00 = 104.999,00) para que un módulo que
  # incumpla la exclusión quede en evidencia: esperado 12.345,67.
  definition result.net_income equals $99,999.00
  definition result.social_security_and_mutual_fund_contributions equals $5,000.00
  definition result.estimation_method equals ObjectiveEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals $12,345.67
  definition result.agricultural_forestry_or_livestock_minimisation equals $1,234.56
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = $12,345.67
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Objetiva_Agraria:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Objetiva_Agraria:
  # «el rendimiento neto previo minorado en el caso de actividades agrícolas, forestales y
  # ganaderas»: 12.345,67 − 1.234,56 = 11.111,11. Es una resta de importes en money, sin fracción
  # de céntimo.
  definition result.net_income equals $99,999.00
  definition result.social_security_and_mutual_fund_contributions equals $5,000.00
  definition result.estimation_method equals ObjectiveEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals $12,345.67
  definition result.agricultural_forestry_or_livestock_minimisation equals $1,234.56
  definition result.agricultural_forestry_or_livestock_activity equals true
  assertion result.computable_income = $11,111.11
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Objetiva_Agraria_Minoracion_Cero:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Objetiva_Agraria_Minoracion_Cero:
  # Actividad agraria con minoración de importe cero (la instrucción de módulos del ejercicio puede
  # fijarla en 0): 12.345,67 − 0,00 = 12.345,67. La minoración no es un umbral, es un importe del
  # llamador.
  definition result.net_income equals $0.00
  definition result.social_security_and_mutual_fund_contributions equals $0.00
  definition result.estimation_method equals ObjectiveEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals $12,345.67
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals true
  assertion result.computable_income = $12,345.67
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Objetiva_Previo_Cero:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Objetiva_Previo_Cero:
  # Frontera $0 del umbral en la rama objetiva: rendimiento neto previo 0,00 y actividad no
  # agraria, de modo que no hay minoración que aplicar: 0,00.
  definition result.net_income equals $0.00
  definition result.social_security_and_mutual_fund_contributions equals $0.00
  definition result.estimation_method equals ObjectiveEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals $0.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $1,234.56
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = $0.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Objetiva_Previo_Un_Centimo:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Objetiva_Previo_Un_Centimo:
  # Frontera $0,01 del umbral en la rama objetiva, con minoración cero y actividad agraria:
  # 0,01 − 0,00 = 0,01.
  definition result.net_income equals $0.00
  definition result.social_security_and_mutual_fund_contributions equals $0.00
  definition result.estimation_method equals ObjectiveEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals $0.01
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals true
  assertion result.computable_income = $0.01
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Objetiva_Minoracion_Mayor_Que_Previo:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Objetiva_Minoracion_Mayor_Que_Previo:
  # La minoración agraria no está topada por el rendimiento neto previo en el texto: 1.000,00 −
  # 1.500,00 = −500,00, con el signo conservado (ADR 003 §4.1). Un tope a $0 sería una regla que el
  # art. 308.1.c) regla 1.ª no escribe.
  definition result.net_income equals $0.00
  definition result.social_security_and_mutual_fund_contributions equals $0.00
  definition result.estimation_method equals ObjectiveEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals $1,000.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $1,500.00
  definition result.agricultural_forestry_or_livestock_activity equals true
  assertion result.computable_income = -$500.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Objetiva_Previo_Negativo:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Objetiva_Previo_Negativo:
  # Segunda evidencia de la clase negative_money: rendimiento neto previo negativo en una actividad
  # no agraria. No hay minoración y el previo se publica tal cual: −2.000,00. La rama directa queda
  # cargada con 99.999,00 + 5.000,00 para descartar que se sume.
  definition result.net_income equals $99,999.00
  definition result.social_security_and_mutual_fund_contributions equals $5,000.00
  definition result.estimation_method equals ObjectiveEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals false
  definition result.objective_estimation_prior_net_income equals -$2,000.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = -$2,000.00
```

## 9. `SsRetaComputableIncome`: el párrafo quinto, entidades en atribución de rentas

El párrafo quinto quiere, para la estimación directa, «el rendimiento neto» **sin** el incremento
del párrafo tercero; para la estimación objetiva repite la regla del párrafo cuarto. La rama que
cambia es la directa y los casos 14 a 17 llevan cuotas deliberadamente grandes para que un módulo
que las sume igual quede en evidencia; los casos 18 a 20 prueban que la rama objetiva no cambia.

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Imputada_Directa_Sin_Incremento:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Imputada_Directa_Sin_Incremento:
  # Regla 1.ª, párrafo quinto: «para el método de estimación directa, el rendimiento neto» — sin la
  # coma y el «incrementado en el importe de las cuotas» del párrafo tercero. Caso del ADR 028 §2.1:
  # 10.000,00 de rendimiento neto imputado por la entidad y 3.000,00 de cuotas que NO se suman.
  # Esperado 10.000,00 (la actividad propia daría 13.000,00).
  definition result.net_income equals $10,000.00
  definition result.social_security_and_mutual_fund_contributions equals $3,000.00
  definition result.estimation_method equals DirectEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals true
  definition result.objective_estimation_prior_net_income equals $0.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = $10,000.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Imputada_Directa_Rendimiento_Cero:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Imputada_Directa_Rendimiento_Cero:
  # Frontera $0 del umbral en la rama imputada: 0,00 de rendimiento neto con 3.600,00 de cuotas da
  # 0,00. El cero no es negativo y tampoco se incrementa.
  definition result.net_income equals $0.00
  definition result.social_security_and_mutual_fund_contributions equals $3,600.00
  definition result.estimation_method equals DirectEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals true
  definition result.objective_estimation_prior_net_income equals $0.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = $0.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Imputada_Directa_Rendimiento_Un_Centimo:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Imputada_Directa_Rendimiento_Un_Centimo:
  # Frontera $0,01 del umbral en la rama imputada: 0,01 de rendimiento neto con 3.600,00 de cuotas
  # da 0,01, no 3.600,01.
  definition result.net_income equals $0.01
  definition result.social_security_and_mutual_fund_contributions equals $3,600.00
  definition result.estimation_method equals DirectEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals true
  definition result.objective_estimation_prior_net_income equals $0.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = $0.01
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Imputada_Directa_Rendimiento_Negativo:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Imputada_Directa_Rendimiento_Negativo:
  # Clase negative_money en la rama imputada: rendimiento neto imputado de −1.000,00 con 1.500,00 de
  # cuotas. Sin incremento el resultado conserva el signo (ADR 003 §4.1: el art. 308.1.c) no acota
  # a $0) y no se enjuga con las cuotas, que es lo que sí hace el párrafo tercero en el caso 5.
  definition result.net_income equals -$1,000.00
  definition result.social_security_and_mutual_fund_contributions equals $1,500.00
  definition result.estimation_method equals DirectEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals true
  definition result.objective_estimation_prior_net_income equals $0.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = -$1,000.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Imputada_Objetiva_Agraria:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Imputada_Objetiva_Agraria:
  # Regla 1.ª, párrafo quinto, estimación objetiva: en las actividades agrícolas, forestales y
  # ganaderas el rendimiento imputado es el minorado, exactamente como en el párrafo cuarto, de modo
  # que la entrada E no cambia nada. Caso del ADR 028 §2.1: 5.000,00 − 500,00 = 4.500,00.
  definition result.net_income equals $0.00
  definition result.social_security_and_mutual_fund_contributions equals $0.00
  definition result.estimation_method equals ObjectiveEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals true
  definition result.objective_estimation_prior_net_income equals $5,000.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $500.00
  definition result.agricultural_forestry_or_livestock_activity equals true
  assertion result.computable_income = $4,500.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Imputada_Objetiva_No_Agraria:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Imputada_Objetiva_No_Agraria:
  # Párrafo quinto, «el rendimiento neto previo en el resto de los supuestos»: la misma entrada del
  # caso anterior, pero sin actividad agraria, no minora. 5.000,00 tal cual; los 500,00 de
  # agricultural_forestry_or_livestock_minimisation se cargan para descartar que se resten.
  definition result.net_income equals $0.00
  definition result.social_security_and_mutual_fund_contributions equals $0.00
  definition result.estimation_method equals ObjectiveEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals true
  definition result.objective_estimation_prior_net_income equals $5,000.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $500.00
  definition result.agricultural_forestry_or_livestock_activity equals false
  assertion result.computable_income = $5,000.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla1_Imputada_Objetiva_Minoracion_Mayor:
  output result scope Ss_reta_computable_income.SsRetaComputableIncome
scope Test_Ss_W4SS03_Regla1_Imputada_Objetiva_Minoracion_Mayor:
  # Párrafo quinto con la minoración mayor que el previo: 1.000,00 − 1.500,00 = −500,00. El signo se
  # conserva también en la rama imputada y objetiva.
  definition result.net_income equals $0.00
  definition result.social_security_and_mutual_fund_contributions equals $0.00
  definition result.estimation_method equals ObjectiveEstimation
  definition result.income_imputed_by_entity_in_income_attribution equals true
  definition result.objective_estimation_prior_net_income equals $1,000.00
  definition result.agricultural_forestry_or_livestock_minimisation equals $1,500.00
  definition result.agricultural_forestry_or_livestock_activity equals true
  assertion result.computable_income = -$500.00
```

## 10. `SsRetaGenericExpenseDeduction`: el 7 por ciento, el 3 por ciento y los noventa días

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Tipo_General_Siete:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Tipo_General_Siete:
  # Regla 2.ª: «una deducción por gastos genéricos del 7 por ciento» es la regla general. Con un
  # trabajador que no es de las letras b) ni e) los días de alta son irrelevantes.
  # 33.600,00 × 7 % = 2.352,000 → 2.352,00; 33.600,00 − 2.352,00 = 31.248,00.
  definition result.computable_income equals $33,600.00
  definition result.autonomous_worker_under_article_305_2_b_or_e equals false
  definition result.days_registered_in_special_regime equals 365
  assertion result.deductible_generic_expenses = $2,352.00
  assertion result.net_computable_income = $31,248.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Frontera_Noventa_Dias:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Frontera_Noventa_Dias:
  # Párrafo segundo de la regla 2.ª: «bastará con haber figurado noventa días en alta en este
  # régimen especial». Noventa días exactos ya son suficientes, así que el tipo es el 3 por ciento.
  # 33.600,00 × 3 % = 1.008,000 → 1.008,00; 33.600,00 − 1.008,00 = 32.592,00.
  definition result.computable_income equals $33,600.00
  definition result.autonomous_worker_under_article_305_2_b_or_e equals true
  definition result.days_registered_in_special_regime equals 90
  assertion result.deductible_generic_expenses = $1,008.00
  assertion result.net_computable_income = $32,592.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Ochenta_Y_Nueve_Dias:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Ochenta_Y_Nueve_Dias:
  # u − 1 del umbral de 90 días: con 89 días no se alcanza el supuesto del 3 por ciento y opera la
  # regla general del 7 por ciento. 33.600,00 × 7 % = 2.352,00; neto 31.248,00.
  definition result.computable_income equals $33,600.00
  definition result.autonomous_worker_under_article_305_2_b_or_e equals true
  definition result.days_registered_in_special_regime equals 89
  assertion result.deductible_generic_expenses = $2,352.00
  assertion result.net_computable_income = $31,248.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Noventa_Y_Un_Dias:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Noventa_Y_Un_Dias:
  # u + 1 del umbral: 91 días siguen dando el 3 por ciento (la regla es de suficiencia, no de
  # igualdad). 33.600,00 × 3 % = 1.008,00; neto 32.592,00.
  definition result.computable_income equals $33,600.00
  definition result.autonomous_worker_under_article_305_2_b_or_e equals true
  definition result.days_registered_in_special_regime equals 91
  assertion result.deductible_generic_expenses = $1,008.00
  assertion result.net_computable_income = $32,592.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Cero_Dias_De_Alta:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Cero_Dias_De_Alta:
  # Frontera inferior del umbral de días y evidencia de zero_divisor del módulo (un campo
  # 'day' con valor 0): un autónomo de las letras b) y e) sin ningún día de alta en el período a
  # regularizar no llega al 3 por ciento. 33.600,00 × 7 % = 2.352,00; neto 31.248,00.
  definition result.computable_income equals $33,600.00
  definition result.autonomous_worker_under_article_305_2_b_or_e equals true
  definition result.days_registered_in_special_regime equals 0
  assertion result.deductible_generic_expenses = $2,352.00
  assertion result.net_computable_income = $31,248.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Base_Cero:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Base_Cero:
  # Frontera $0 del umbral: rendimiento computable de 0,00 y el supuesto del 3 por ciento cumplido.
  # 0,00 × 3 % = 0,000 → 0,00; neto 0,00 − 0,00 = 0,00.
  definition result.computable_income equals $0.00
  definition result.autonomous_worker_under_article_305_2_b_or_e equals true
  definition result.days_registered_in_special_regime equals 90
  assertion result.deductible_generic_expenses = $0.00
  assertion result.net_computable_income = $0.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Base_Un_Centimo_Tres_Por_Ciento:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Base_Un_Centimo_Tres_Por_Ciento:
  # Frontera $0,01 del umbral, con el 3 por ciento: 0,01 × 3 % = 0,0003, que a céntimos es 0,00;
  # neto 0,01 − 0,00 = 0,01. Un módulo que redondease el tipo o el producto a la baja de otro modo
  # seguiría dando 0,00; lo que este caso fija es que el neto no pierde el céntimo.
  definition result.computable_income equals $0.01
  definition result.autonomous_worker_under_article_305_2_b_or_e equals true
  definition result.days_registered_in_special_regime equals 90
  assertion result.deductible_generic_expenses = $0.00
  assertion result.net_computable_income = $0.01
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Base_Un_Centimo_Siete_Por_Ciento:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Base_Un_Centimo_Siete_Por_Ciento:
  # Frontera $0,01 del umbral, con el 7 por ciento: 0,01 × 7 % = 0,0007 → 0,00; neto 0,01.
  definition result.computable_income equals $0.01
  definition result.autonomous_worker_under_article_305_2_b_or_e equals false
  definition result.days_registered_in_special_regime equals 0
  assertion result.deductible_generic_expenses = $0.00
  assertion result.net_computable_income = $0.01
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Medio_Centimo_Tres_Por_Ciento:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Medio_Centimo_Tres_Por_Ciento:
  # Medio céntimo exacto en el 3 por ciento: 0,50 × 3 % = 0,015, que sube a 0,02 porque money
  # redondea alejándose de cero y la conversión es única (ADR 003 §3.c.1 y §3.d.1; semántica fijada
  # en src/core/fiscal_types.catala_en.md §4: $0.05 / 2 = $0.03). Neto 0,50 − 0,02 = 0,48.
  definition result.computable_income equals $0.50
  definition result.autonomous_worker_under_article_305_2_b_or_e equals true
  definition result.days_registered_in_special_regime equals 90
  assertion result.deductible_generic_expenses = $0.02
  assertion result.net_computable_income = $0.48
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Medio_Centimo_Siete_Por_Ciento:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Medio_Centimo_Siete_Por_Ciento:
  # Medio céntimo exacto en el 7 por ciento: 0,50 × 7 % = 0,035 → 0,04 (alejándose de cero).
  # Neto 0,50 − 0,04 = 0,46.
  definition result.computable_income equals $0.50
  definition result.autonomous_worker_under_article_305_2_b_or_e equals false
  definition result.days_registered_in_special_regime equals 0
  assertion result.deductible_generic_expenses = $0.04
  assertion result.net_computable_income = $0.46
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Medio_Centimo_Tres_Por_Ciento_Base_Un_Euro_Cincuenta:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Medio_Centimo_Tres_Por_Ciento_Base_Un_Euro_Cincuenta:
  # Segundo medio céntimo del 3 por ciento, con otra base: 1,50 × 3 % = 0,045 → 0,05. Neto
  # 1,50 − 0,05 = 1,45.
  definition result.computable_income equals $1.50
  definition result.autonomous_worker_under_article_305_2_b_or_e equals true
  definition result.days_registered_in_special_regime equals 90
  assertion result.deductible_generic_expenses = $0.05
  assertion result.net_computable_income = $1.45
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Redondeo_Unico_Siete_Por_Ciento:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Redondeo_Unico_Siete_Por_Ciento:
  # Redondeo único con fracción de céntimo: 1.234.567,89 × 7 % = 86.419,7523, que en un solo paso
  # es 86.419,75 (y no 86.419,75 redondeado dos veces). Neto 1.234.567,89 − 86.419,75 =
  # 1.148.148,14.
  definition result.computable_income equals $1,234,567.89
  definition result.autonomous_worker_under_article_305_2_b_or_e equals false
  definition result.days_registered_in_special_regime equals 365
  assertion result.deductible_generic_expenses = $86,419.75
  assertion result.net_computable_income = $1,148,148.14
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Redondeo_Unico_Tres_Por_Ciento:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Redondeo_Unico_Tres_Por_Ciento:
  # Redondeo único con el 3 por ciento: 1.234.567,89 × 3 % = 37.037,0367 → 37.037,04. Neto
  # 1.234.567,89 − 37.037,04 = 1.197.530,85.
  definition result.computable_income equals $1,234,567.89
  definition result.autonomous_worker_under_article_305_2_b_or_e equals true
  definition result.days_registered_in_special_regime equals 90
  assertion result.deductible_generic_expenses = $37,037.04
  assertion result.net_computable_income = $1,197,530.85
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Producto_Exacto:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Producto_Exacto:
  # Producto sin fracción de céntimo, para separar el redondeo de la aritmética: 1.000,00 × 7 % =
  # 70,000 → 70,00. Neto 1.000,00 − 70,00 = 930,00.
  definition result.computable_income equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_or_e equals false
  definition result.days_registered_in_special_regime equals 0
  assertion result.deductible_generic_expenses = $70.00
  assertion result.net_computable_income = $930.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Base_Negativa_Siete_Por_Ciento:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Base_Negativa_Siete_Por_Ciento:
  # Clase negative_money sobre la base de la deducción. El producto sería −1.000,00 × 7 % = −70,00,
  # y una deducción no puede ser negativa: la regla de las deducciones de ADR 003 §4.1 acota el
  # importe en $0. El neto conserva el signo de la base: −1.000,00 − 0,00 = −1.000,00.
  definition result.computable_income equals -$1,000.00
  definition result.autonomous_worker_under_article_305_2_b_or_e equals false
  definition result.days_registered_in_special_regime equals 0
  assertion result.deductible_generic_expenses = $0.00
  assertion result.net_computable_income = -$1,000.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Regla2_Base_Negativa_Tres_Por_Ciento:
  output result scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
scope Test_Ss_W4SS03_Regla2_Base_Negativa_Tres_Por_Ciento:
  # El mismo acotado con el 3 por ciento: −1.000,00 × 3 % = −30,000 → deducción 0,00 (ADR 003
  # §4.1) y neto −1.000,00.
  definition result.computable_income equals -$1,000.00
  definition result.autonomous_worker_under_article_305_2_b_or_e equals true
  definition result.days_registered_in_special_regime equals 90
  assertion result.deductible_generic_expenses = $0.00
  assertion result.net_computable_income = -$1,000.00
```

## 11. `SsRetaMonthlyAverageIncome`: el promedio mensual y el divisor blindado

```catala
#[test]
declaration scope Test_Ss_W4SS03_Promedio_Anual_Completo:
  output result scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Promedio_Anual_Completo:
  # Art. 308.1.a) regla 1.ª: «el promedio mensual de sus rendimientos netos anuales». Doce meses de
  # alta en el período a regularizar: 43.200,00 ÷ 12 = 3.600,000000 → 3.600,00.
  definition result.annual_net_computable_income equals $43,200.00
  definition result.months_of_the_regularised_period equals 12
  assertion result.monthly_average_net_income = $3,600.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Promedio_Doceavo_Con_Fraccion:
  output result scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Promedio_Doceavo_Con_Fraccion:
  # División con fracción de céntimo, resuelta con una sola conversión a money (ADR 003 §3.c.1):
  # 12.345,67 ÷ 12 = 1.028,8058333… → 1.028,81.
  definition result.annual_net_computable_income equals $12,345.67
  definition result.months_of_the_regularised_period equals 12
  assertion result.monthly_average_net_income = $1,028.81
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Promedio_Medio_Centimo:
  output result scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Promedio_Medio_Centimo:
  # Medio céntimo exacto en la división: 7.200,01 ÷ 2 = 3.600,005 → 3.600,01, alejándose de cero
  # (src/core/fiscal_types.catala_en.md §4).
  definition result.annual_net_computable_income equals $7,200.01
  definition result.months_of_the_regularised_period equals 2
  assertion result.monthly_average_net_income = $3,600.01
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Promedio_Un_Mes:
  output result scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Promedio_Un_Mes:
  # Un solo mes en el período a regularizar: 43.200,00 ÷ 1 = 43.200,00. Es el extremo superior del
  # divisor protegido, con el valor mínimo admitido.
  definition result.annual_net_computable_income equals $43,200.00
  definition result.months_of_the_regularised_period equals 1
  assertion result.monthly_average_net_income = $43,200.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Promedio_Divisor_Cero:
  output result scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Promedio_Divisor_Cero:
  # Clase zero_divisor sobre months_of_the_regularised_period (el divisor propio del ticket). Un
  # período sin meses es un dato fuera de dominio del llamador y el divisor blindado con
  # Integer.max of (meses, 1) lo absorbe: 43.200,00 ÷ 1 = 43.200,00, sin excepción de división.
  definition result.annual_net_computable_income equals $43,200.00
  definition result.months_of_the_regularised_period equals 0
  assertion result.monthly_average_net_income = $43,200.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Promedio_Once_Meses:
  output result scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Promedio_Once_Meses:
  # Período de once meses (alta a partir de febrero): 43.200,00 ÷ 11 = 3.927,272727… → 3.927,27. El
  # divisor no es 12: la regla 3.ª distribuye los rendimientos en el período a regularizar.
  definition result.annual_net_computable_income equals $43,200.00
  definition result.months_of_the_regularised_period equals 11
  assertion result.monthly_average_net_income = $3,927.27
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Promedio_Anual_Cero:
  output result scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Promedio_Anual_Cero:
  # Frontera $0 del umbral: 0,00 ÷ 12 = 0,00.
  definition result.annual_net_computable_income equals $0.00
  definition result.months_of_the_regularised_period equals 12
  assertion result.monthly_average_net_income = $0.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Promedio_Anual_Un_Centimo:
  output result scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Promedio_Anual_Un_Centimo:
  # Frontera $0,01 del umbral: 0,01 ÷ 12 = 0,0008333… → 0,00. El céntimo anual no llega al céntimo
  # mensual y el redondeo único lo deja en cero.
  definition result.annual_net_computable_income equals $0.01
  definition result.months_of_the_regularised_period equals 12
  assertion result.monthly_average_net_income = $0.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Promedio_Anual_Negativo:
  output result scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Promedio_Anual_Negativo:
  # Clase negative_money en el anual: −12.000,00 ÷ 12 = −1.000,00, con el signo conservado (ADR 003
  # §4.1: nada en el art. 308.1 lo acota a $0).
  definition result.annual_net_computable_income equals -$12,000.00
  definition result.months_of_the_regularised_period equals 12
  assertion result.monthly_average_net_income = -$1,000.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Promedio_Negativo_Medio_Centimo:
  output result scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Promedio_Negativo_Medio_Centimo:
  # Medio céntimo con signo negativo: −7.200,01 ÷ 2 = −3.600,005 → −3.600,01, porque el redondeo se
  # aleja de cero también en los negativos (src/core/fiscal_types.catala_en.md §4).
  definition result.annual_net_computable_income equals -$7,200.01
  definition result.months_of_the_regularised_period equals 2
  assertion result.monthly_average_net_income = -$3,600.01
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Promedio_Divisor_Negativo:
  output result scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Promedio_Divisor_Negativo:
  # Segundo valor fuera de dominio del mismo divisor: meses negativos. Integer.max of (−3, 1) = 1,
  # así que 43.200,00 ÷ 1 = 43.200,00 y el signo del anual no se invierte.
  definition result.annual_net_computable_income equals $43,200.00
  definition result.months_of_the_regularised_period equals -3
  assertion result.monthly_average_net_income = $43,200.00
```

## 12. Cadena completa: regla 1.ª, regla 2.ª y promedio mensual

```catala
#[test]
declaration scope Test_Ss_W4SS03_Cadena_Directa_Siete_Por_Ciento:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Cadena_Directa_Siete_Por_Ciento:
  # Cadena completa con estimación directa y tipo general, calculada a mano:
  # regla 1.ª: 30.000,00 + 3.600,00 = 33.600,00
  # regla 2.ª: 33.600,00 × 7 % = 2.352,00; neto 33.600,00 − 2.352,00 = 31.248,00
  # promedio: 31.248,00 ÷ 12 = 2.604,00
  definition income.net_income equals $30,000.00
  definition income.social_security_and_mutual_fund_contributions equals $3,600.00
  definition income.estimation_method equals DirectEstimation
  definition income.income_imputed_by_entity_in_income_attribution equals false
  definition income.objective_estimation_prior_net_income equals $0.00
  definition income.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition deduction.computable_income equals income.computable_income
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals false
  definition deduction.days_registered_in_special_regime equals 365
  definition average.annual_net_computable_income equals deduction.net_computable_income
  definition average.months_of_the_regularised_period equals 12
  assertion income.computable_income = $33,600.00
  assertion deduction.deductible_generic_expenses = $2,352.00
  assertion deduction.net_computable_income = $31,248.00
  assertion average.monthly_average_net_income = $2,604.00
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Cadena_Objetiva_Agraria_Tres_Por_Ciento:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Cadena_Objetiva_Agraria_Tres_Por_Ciento:
  # Cadena completa con estimación objetiva agraria y el 3 por ciento, calculada a mano:
  # regla 1.ª: 120.000,00 − 8.000,00 = 112.000,00 (las cuotas 7.500,00 no se suman en esta rama)
  # regla 2.ª: 112.000,00 × 3 % = 3.360,00; neto 112.000,00 − 3.360,00 = 108.640,00
  # promedio: 108.640,00 ÷ 12 = 9.053,333333… → 9.053,33
  definition income.net_income equals $0.00
  definition income.social_security_and_mutual_fund_contributions equals $7,500.00
  definition income.estimation_method equals ObjectiveEstimation
  definition income.income_imputed_by_entity_in_income_attribution equals false
  definition income.objective_estimation_prior_net_income equals $120,000.00
  definition income.agricultural_forestry_or_livestock_minimisation equals $8,000.00
  definition income.agricultural_forestry_or_livestock_activity equals true
  definition deduction.computable_income equals income.computable_income
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals true
  definition deduction.days_registered_in_special_regime equals 90
  definition average.annual_net_computable_income equals deduction.net_computable_income
  definition average.months_of_the_regularised_period equals 12
  assertion income.computable_income = $112,000.00
  assertion deduction.deductible_generic_expenses = $3,360.00
  assertion deduction.net_computable_income = $108,640.00
  assertion average.monthly_average_net_income = $9,053.33
```

```catala
#[test]
declaration scope Test_Ss_W4SS03_Cadena_Imputada_Directa_Siete_Por_Ciento:
  output income scope Ss_reta_computable_income.SsRetaComputableIncome
  output deduction scope Ss_reta_computable_income.SsRetaGenericExpenseDeduction
  output average scope Ss_reta_computable_income.SsRetaMonthlyAverageIncome
scope Test_Ss_W4SS03_Cadena_Imputada_Directa_Siete_Por_Ciento:
  # Cadena completa con un rendimiento imputado por una entidad en atribución de rentas, calculada a
  # mano: la deducción del 7 por ciento no depende de la entrada E (ADR 028 §2.1), solo cambia la
  # regla 1.ª.
  # regla 1.ª (párrafo quinto): 10.000,00, sin sumar las 3.000,00 de cuotas
  # regla 2.ª: 10.000,00 × 7 % = 700,00; neto 10.000,00 − 700,00 = 9.300,00
  # promedio: 9.300,00 ÷ 12 = 775,00
  definition income.net_income equals $10,000.00
  definition income.social_security_and_mutual_fund_contributions equals $3,000.00
  definition income.estimation_method equals DirectEstimation
  definition income.income_imputed_by_entity_in_income_attribution equals true
  definition income.objective_estimation_prior_net_income equals $0.00
  definition income.agricultural_forestry_or_livestock_minimisation equals $0.00
  definition income.agricultural_forestry_or_livestock_activity equals false
  definition deduction.computable_income equals income.computable_income
  definition deduction.autonomous_worker_under_article_305_2_b_or_e equals false
  definition deduction.days_registered_in_special_regime equals 365
  definition average.annual_net_computable_income equals deduction.net_computable_income
  definition average.months_of_the_regularised_period equals 12
  assertion income.computable_income = $10,000.00
  assertion deduction.deductible_generic_expenses = $700.00
  assertion deduction.net_computable_income = $9,300.00
  assertion average.monthly_average_net_income = $775.00
```

## 13. Fronteras y clases de entrada cubiertas

| Umbral del backlog | Casos |
| :--- | :--- |
| `$0` | `$0` en las tres magnitudes y en las dos ramas de la regla 1.ª: rendimiento neto propio (caso 3), rendimiento neto imputado por una entidad en atribución de rentas (caso 15), rendimiento neto previo (caso 10), base de la deducción (caso 6) y anual del promedio (caso 7). El punto inferior sería un importe negativo, que no es una base liquidable, y se cubre con los casos de signo. |
| `$0.01` | Fronteras `$0,01`: rendimiento neto propio (caso 4), rendimiento neto imputado (caso 16), previo (caso 11), base de la deducción con el 3 y el 7 por ciento (casos 7 y 8) y anual del promedio (caso 8). |
| `7 %` | Casos 1, 3, 5, 8, 10, 12, 14 y 15 del *scope* 2, más el aplicado a una base negativa (caso 15). |
| `3 %` | Casos 2, 4, 6, 7, 9, 11, 13 y 16 del *scope* 2, con el medio céntimo exacto en dos bases distintas. |
| `90 días` | `89` (caso 3), `90` (caso 2), `91` (caso 4) y `0` (caso 5) días de alta. |

Clases de entrada declaradas por el ticket:

- **`negative_money`**: `-$1,000.00` y `-$5,000.00` en el rendimiento neto propio (casos 5 y 6 del
  *scope* 1), `-$1,000.00` en el rendimiento neto imputado por una entidad en atribución de rentas
  (caso 17), `-$2,000.00` en el previo (caso 13), la minoración agraria mayor que el previo de la
  rama imputada (caso 20, que da `-$500.00`), `-$1,000.00` como base de la deducción (casos 15 y 16 del *scope* 2) y
  `-$12,000.00` y `-$7,200.01` en el anual del promedio (casos 9 y 10).
- **`zero_divisor`**: `months_of_the_regularised_period` a `0` (y a `-3`) en el promedio mensual, que
  es el divisor propio del ticket (`zero_divisor_fields`), y `days_registered_in_special_regime` a
  `0` en la deducción.

No hay listas ni fechas en la interfaz congelada, así que `empty_and_singleton_list` y
`boundary_dates` no se declaran en este ticket y no procede caso.

## 14. Dudas abiertas de este Oracle

1. **El divisor del promedio mensual es el de la regla 3.ª, no el 12 del año natural.** El
   art. 308.1.a) regla 1.ª habla del «promedio mensual de sus rendimientos netos anuales», que sobre
   un año completo es el doceavo; el art. 308.1.c) regla 3.ª distribuye los rendimientos «en el
   período a regularizar», que puede ser menor. La `catala-metadata` congelada resuelve el caso con
   un único divisor, `months_of_the_regularised_period`, y este fichero lo prueba así (casos 5, 6 y
   11 del *scope* 3). No contradice el BOE, pero conviene que la auditoría lo sepa: el caso 1 con
   doce meses coincide con la lectura literal del anual.
2. **Lo que ocurre por debajo de noventa días no se escribe en la regla 2.ª.** El texto dice que
   «bastará con haber figurado noventa días en alta» para el 3 por ciento y no dice qué tipo se
   aplica si no se alcanzan. Este fichero aplica el 7 por ciento, que es el porcentaje que la propia
   regla escribe como principal y la lectura que recoge la especificación congelada (casos 3 y 5 del
   *scope* 2). Si la DGT precisara otra cosa, el caso 3 tendría que cambiar a la vez que la spec.
3. **El art. 30.2.1.ª LIRPF no tiene *scope* propio en este ticket.** El límite de la cuota máxima
   por contingencias comunes que el precepto fija es consumidor de `W4-SS-04` y aquí solo se cita
   como la razón por la que las cuotas entran como `input` en lugar de recalcularse. Sin duda de
   cálculo: este fichero no prueba ningún importe del art. 30.2.1.ª.
4. **El párrafo cuarto dice «rendimiento neto previo minorado» y el quinto dice «rendimiento neto
   minorado».** La diferencia de redacción es real: para la actividad propia en estimación objetiva
   el precepto parte del «rendimiento neto previo» y para el rendimiento imputado por una entidad en
   atribución de rentas habla de «rendimiento neto minorado», y en el resto de supuestos de «el
   rendimiento neto previo». La `catala-metadata` congelada tiene una sola entrada para la rama
   objetiva, `objective_estimation_prior_net_income`, y una sola minoración, y este fichero la prueba
   igual con `income_imputed_by_entity_in_income_attribution` a `true` y a `false` (casos 8, 9, 18 y
   20). No contradice al BOE mientras el llamador entregue en ese campo el «rendimiento neto previo»
   del art. 31 LIRPF antes de las minoraciones, que es lo que el nombre de la entrada declara; si el
   llamador entregara el «rendimiento neto» ya minorado, la minoración del párrafo quinto se
   aplicaría dos veces. Queda documentado para la auditoría; no cambia ninguna cifra de este fichero.
5. **La numeración de párrafos del art. 308.1.c) regla 1.ª es la del ADR 028 §2.5.** El párrafo
   quinto es el de las entidades en atribución de rentas y el sexto el del autónomo societario del
   art. 305.2.b), que este ticket no modela (vive en `W4-SS-07`). Este fichero sigue esa numeración
   en sus comentarios y en la sección 4, y la huella de la metadata que prueba
   (`37a237f4fc9670c718a829831912c25f6bc517bd4e0636b23737e76d61a80555`) es la que la recongela.
