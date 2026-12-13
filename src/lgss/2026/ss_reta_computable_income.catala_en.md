> Module Ss_reta_computable_income

# W4-SS-03 — RETA: rendimiento computable, deducción por gastos genéricos y promedio mensual

El artículo 308.1.c) de la LGSS regula la regularización de la cotización del régimen especial de
los trabajadores por cuenta propia o autónomos. Este módulo implementa las tres piezas que
convierten el rendimiento neto del IRPF en el rendimiento que sitúa al autónomo en un tramo de la
tabla: el rendimiento computable de la regla 1.ª, la deducción por gastos genéricos de la regla 2.ª
y el promedio mensual que resulta de distribuir el rendimiento neto en el período a regularizar.

| Scope | Pregunta que resuelve | Artículos |
| :--- | :--- | :--- |
| `SsRetaComputableIncome` | ¿cuál es el rendimiento computable de la actividad? | LGSS 308.1.c) regla 1.ª, párrafos segundo a quinto; LIRPF 28.1 |
| `SsRetaGenericExpenseDeduction` | ¿cuánto minora la deducción por gastos genéricos y qué rendimiento neto queda? | LGSS 308.1.c) regla 2.ª |
| `SsRetaMonthlyAverageIncome` | ¿cuál es el promedio mensual que asigna el tramo? | LGSS 308.1.a) regla 1.ª y 308.1.c) regla 3.ª |

**Contrato de las entradas.** El módulo no recalcula el rendimiento neto del IRPF ni cuantifica la
minoración del método de estimación objetiva: recibe los importes ya determinados por su norma.

- `-- net_income`: rendimiento neto de la actividad en estimación directa, calculado con las normas
  del IRPF (LGSS 308.1.c) regla 1.ª, párrafo segundo, que remite a los arts. 28.1 y 30.2 de la
  LIRPF). Lo entrega el módulo del IRPF ya minorado en las cuotas de la Seguridad Social, que esta
  regla vuelve a sumar. El scope calcula una actividad, porque el incremento de las cuotas es por
  titular de la actividad; las sumas de la regla 1.ª son aditivas y el llamador puede entregar el
  agregado de `net_income` y el de las cuotas sin cambiar ningún resultado (ADR 028 §2.2).
- `-- social_security_and_mutual_fund_contributions`: «el importe de las cuotas de la Seguridad
  Social y aportaciones a mutualidades alternativas del titular de la actividad» (LGSS 308.1.c)
  regla 1.ª, párrafo tercero). Es el importe efectivamente satisfecho, no el que resulte de este
  módulo.
- `-- estimation_method`: método por el que la persona autónoma determina el rendimiento neto de su
  actividad (LIRPF 30.1). La elección, sus límites y su renuncia son materia del IRPF y de la Orden
  anual por la que se desarrolla el método de estimación objetiva, que no está en `sources/`.
- `-- objective_estimation_prior_net_income`: rendimiento neto previo del método de estimación
  objetiva (LGSS 308.1.c) regla 1.ª, párrafo cuarto). La Orden anual que lo cuantifica no está en
  `sources/`.
- `-- agricultural_forestry_or_livestock_minimisation`: minoración del rendimiento neto previo de las
  actividades agrícolas, forestales y ganaderas que ordena aplicar la regla 1.ª, párrafo cuarto; su
  cuantía está en las instrucciones del método de estimación objetiva, fuera de `sources/`.
- `-- agricultural_forestry_or_livestock_activity`: si la actividad es agrícola, forestal o
  ganadera, que es lo que decide si la minoración anterior opera.
- `-- income_imputed_by_entity_in_income_attribution`: si el rendimiento de la actividad lo imputa
  al contribuyente una entidad en atribución de rentas (LGSS 308.1.c) regla 1.ª, párrafo quinto).
  Con `true`, en estimación directa el rendimiento computable es el rendimiento neto sin el
  incremento de las cuotas del párrafo tercero; en estimación objetiva el párrafo quinto repite la
  regla del cuarto, así que el valor de la entrada no cambia el resultado (ADR 028 §2.1).
- `-- autonomous_worker_under_article_305_2_b_or_e`: si el alta en el régimen especial se ampara en
  las letras b) o e) del art. 305.2, que es el supuesto del tipo reducido del 3 por ciento (LGSS
  308.1.c) regla 2.ª, párrafo primero).
- `-- days_registered_in_special_regime`: días en alta en el régimen especial durante el período a
  regularizar, que es el requisito del 3 por ciento (LGSS 308.1.c) regla 2.ª, párrafo segundo).
- `-- months_of_the_regularised_period`: meses del período a regularizar sobre los que el art.
  308.1.c) regla 3.ª distribuye los rendimientos; sin alta durante todo el año el divisor no es 12.
  El módulo lo blinda con `Integer.max of (…, 1)` y nunca divide por cero.

**Fuera de alcance, con motivo.** El párrafo sexto de la regla 1.ª (rendimientos del autónomo
societario del art. 305.2.b) por su participación en la entidad) es materia de `W4-SS-07`; los
párrafos séptimo y octavo (socios trabajadores de cooperativas de trabajo asociado y letras c), d) y
e) del art. 305.2) no tienen una fórmula propia y entran sumados en `net_income` o en las cuotas
según su naturaleza. La regla 6.ª de la letra c) (efectos de las modificaciones posteriores de la
Administración tributaria), el art. 309 (cotización cuando se reconoce una prestación antes de la
regularización) y la Orden anual del método de estimación objetiva no se modelan aquí. El límite de
la deducción por aportaciones a mutualidades de previsión social del art. 30.2.1.ª LIRPF se
transcribe para fijar el enlace con `W4-SS-04`, pero su cálculo pertenece al módulo del IRPF que lo
consume.

Texto literal copiado sin modificar de `sources/lgss_8_2015/2026/BOE-A-2015-11724.md` (BOE-A-2015-11724)
y de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764), ambos fijados en
`sources/MANIFEST.json`.

## 1. Artículo 308.1.c) de la LGSS, regla 1.ª: los rendimientos computables

### LGSS, artículo 308.1.c), regla 1.ª — `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:5653-5667`

1.ª Los importes económicos que determinarán las bases de cotización y las cuotas mensuales definitivas estarán constituidos por los rendimientos computables procedentes de todas las actividades económicas, empresariales o profesionales, ejercidas por la persona trabajadora por cuenta propia o autónoma en cada ejercicio, a título individual o como socio o integrante de cualquier tipo de entidad en los términos establecidos en el presente artículo.

El rendimiento computable de cada una de las actividades ejercidas por la persona trabajadora por cuenta propia o autónoma se calculará de acuerdo con lo previsto en las normas del Impuesto sobre la Renta de las Personas Físicas para el cálculo del rendimiento neto, en los términos previstos en el presente artículo.

Para las actividades económicas que determinen el rendimiento neto por el método de estimación directa, el rendimiento computable será el rendimiento neto, incrementado en el importe de las cuotas de la Seguridad Social y aportaciones a mutualidades alternativas del titular de la actividad.

Para las actividades económicas que determinen el rendimiento neto por el método de estimación objetiva, el rendimiento computable será el rendimiento neto previo minorado en el caso de actividades agrícolas, forestales y ganaderas y el rendimiento neto previo en el resto de supuestos.

Para los rendimientos de actividades económicas imputados al contribuyente por entidades en atribución de rentas, el rendimiento computable imputado a la persona trabajadora por cuenta propia o autónoma será, para el método de estimación directa, el rendimiento neto y, para el método de estimación objetiva, en el caso de actividades agrícolas, forestales y ganaderas, el rendimiento neto minorado, y el rendimiento neto previo en el resto de los supuestos.

En el caso de los trabajadores por cuenta propia o autónomos a los que se refiere el artículo 305.2.b), se computarán en los términos que se determinen reglamentariamente, la totalidad de los rendimientos íntegros, dinerarios o en especie, derivados de la participación en los fondos propios de aquellas entidades en las que reúna, en la fecha de devengo del Impuesto sobre Sociedades, una participación igual o superior al 33 % del capital social o teniendo la condición de administrador, una participación igual o superior al 25%, así como la totalidad de los rendimientos de trabajo derivados de su actividad en dichas entidades.

Del mismo modo se computarán, de manera adicional a los rendimientos que pudieran obtener de su propia actividad económica, los rendimientos íntegros de trabajo o capital mobiliario, dinerarios o en especie, derivados de su condición de socios trabajadores de las cooperativas de trabajo asociado que hayan optado por su inclusión en el Régimen Especial de Trabajadores Autónomos en virtud de lo establecido en el artículo 14.

En el caso de las personas trabajadoras por cuenta propia o autónomas a los que se refiere el artículo 305.2, c), d) y e) se computarán además la totalidad de los rendimientos íntegros de trabajo o capital mobiliario, dinerarios o en especie, derivados de su condición de socios o comuneros en las entidades a las que se refiere dicho artículo.

### LIRPF, artículo 28.1 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:1134-1136`

1\. El rendimiento neto de las actividades económicas se determinará según las normas del Impuesto sobre Sociedades, sin perjuicio de las reglas especiales contenidas en este artículo, en el artículo 30 de esta Ley para la estimación directa, y en el artículo 31 de esta Ley para la estimación objetiva.

A efectos de lo dispuesto en el artículo 108 del texto refundido de la Ley del Impuesto sobre Sociedades, para determinar el importe neto de la cifra de negocios se tendrá en cuenta el conjunto de actividades económicas ejercidas por el contribuyente.

La regla 1.ª no cuantifica el rendimiento neto: lo recibe del IRPF, porque el párrafo segundo remite a
sus normas de cálculo. Lo que añade son tres especialidades —el incremento en las cuotas en
estimación directa, la minoración del rendimiento neto previo en las actividades agrícolas,
forestales y ganaderas y el rendimiento neto previo en el resto de los supuestos—, y son las tres
las que implementa `SsRetaComputableIncome`.

```catala-metadata
declaration enumeration SsIncomeEstimationMethod:
  # Art. 308.1.c) regla 1.ª: método por el que se determina el rendimiento neto a efectos del IRPF.
  -- DirectEstimation
  -- ObjectiveEstimation

declaration scope SsRetaComputableIncome:
  # Art. 308.1.c) regla 1.ª: rendimiento computable de cada actividad, calculado con las normas del
  # IRPF para el rendimiento neto e incrementado, en estimación directa, en las cuotas de la
  # Seguridad Social y aportaciones a mutualidades alternativas del titular (párrafo tercero); en
  # estimación objetiva es el rendimiento neto previo, minorado en las actividades agrícolas,
  # forestales y ganaderas (párrafo cuarto). El párrafo quinto —entidades en atribución de
  # rentas— quiere «el rendimiento neto» sin ese incremento y lo declara
  # `income_imputed_by_entity_in_income_attribution` (ADR 028 §2.1). El scope calcula una
  # actividad; las sumas de la regla 1.ª son aditivas y el llamador puede entregar el agregado
  # (ADR 028 §2.2).
  input net_income content money
  input social_security_and_mutual_fund_contributions content money
  input estimation_method content SsIncomeEstimationMethod
  input objective_estimation_prior_net_income content money
  input agricultural_forestry_or_livestock_minimisation content money
  input agricultural_forestry_or_livestock_activity content boolean
  input income_imputed_by_entity_in_income_attribution content boolean
  internal objective_estimation_computable_income content money
  output computable_income content money
```

```catala
scope SsRetaComputableIncome:
  # Art. 308.1.c) regla 1.ª, párrafo cuarto: en estimación objetiva el rendimiento computable es
  # «el rendimiento neto previo minorado en el caso de actividades agrícolas, forestales y
  # ganaderas y el rendimiento neto previo en el resto de supuestos». La minoración solo opera en
  # esas tres clases de actividad, así que el resto se queda en el rendimiento neto previo sin
  # tocar. Es una resta de dos importes legales y el signo se conserva (ADR 003 §4.1): un
  # rendimiento neto previo inferior a la minoración sigue siendo un rendimiento negativo.
  definition objective_estimation_computable_income equals
    if agricultural_forestry_or_livestock_activity then
      objective_estimation_prior_net_income - agricultural_forestry_or_livestock_minimisation
    else objective_estimation_prior_net_income

  # Art. 308.1.c) regla 1.ª, párrafo tercero: «el rendimiento computable será el rendimiento neto,
  # incrementado en el importe de las cuotas de la Seguridad Social y aportaciones a mutualidades
  # alternativas del titular de la actividad». Es una suma de importes que se liquidan, se hace en
  # `money` y no arrastra fracciones de céntimo (ADR 003 §3.b).
  #
  # Art. 308.1.c) regla 1.ª, párrafo quinto: para los rendimientos imputados al contribuyente por
  # entidades en atribución de rentas, «el rendimiento computable imputado a la persona trabajadora
  # por cuenta propia o autónoma será, para el método de estimación directa, el rendimiento neto»,
  # es decir, sin el incremento del párrafo tercero: las cuotas que ese incremento suma son las del
  # titular de la actividad y la que se ejerce a través de la entidad no lo es (ADR 028 §2.1). El
  # párrafo quinto repite la regla del cuarto en estimación objetiva, así que la entrada no altera
  # esa rama.
  label direct_estimation_rule_art_308_1_c_regla_1
  definition computable_income equals
    if income_imputed_by_entity_in_income_attribution then net_income
    else net_income + social_security_and_mutual_fund_contributions

  # Art. 308.1.c) regla 1.ª, párrafo cuarto: la rama de la estimación objetiva sustituye el
  # incremento en las cuotas por el rendimiento neto previo (minorado o no). Las dos ramas son
  # excluyentes por la enumeración, de modo que la segunda es excepción de la primera y las dos
  # conservan su `label` en lugar de resolverse con una condición negativa (AGENTS.md §1.2).
  label objective_estimation_rule_art_308_1_c_regla_1
  exception direct_estimation_rule_art_308_1_c_regla_1
  definition computable_income
  under condition estimation_method = ObjectiveEstimation
  consequence equals objective_estimation_computable_income
```

## 2. Artículo 308.1.c) de la LGSS, regla 2.ª: deducción por gastos genéricos

### LGSS, artículo 308.1.c), regla 2.ª — `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:5669-5671`

2.ª A los rendimientos indicados en la regla anterior se les aplicará una deducción por gastos genéricos del 7 por ciento, salvo en el caso de las personas trabajadoras por cuenta propia o autónomas incluidos en este régimen especial al amparo de lo establecido en las letras b) y e) del artículo 305.2 de esta ley, en que la deducción será del 3 por ciento.

Para la aplicación del último porcentaje indicado del 3 por ciento bastará con haber figurado noventa días en alta en este régimen especial, en cualquiera de los supuestos contemplados en las referidas letras, durante el período a regularizar.

El precepto principal es el 7 por ciento y el 3 por ciento es la excepción, que además exige el
requisito de suficiencia de los noventa días. El tipo entra en el cálculo como fracción en `[0, 1]`
(ADR 003 §3.e.2), así que `7%` es `0.07` y `3%` es `0.03`.

```catala-metadata
declaration scope SsRetaGenericExpenseDeduction:
  # Art. 308.1.c) regla 2.ª: deducción por gastos genéricos del 7 por ciento, o del 3 por ciento
  # para los autónomos de las letras b) y e) del art. 305.2, con el requisito de noventa días en
  # alta en el régimen especial durante el período a regularizar.
  input computable_income content money
  input autonomous_worker_under_article_305_2_b_or_e content boolean
  input days_registered_in_special_regime content integer
  internal generic_expense_deduction_rate content decimal
  output deductible_generic_expenses content money
  output net_computable_income content money
```

```catala
scope SsRetaGenericExpenseDeduction:
  # Art. 308.1.c) regla 2.ª, párrafo primero: el tipo general es el 7 por ciento, que el precepto
  # escribe como regla principal («se les aplicará una deducción ... del 7 por ciento»).
  label general_rate_art_308_1_c_regla_2
  definition generic_expense_deduction_rate equals 7%

  # Art. 308.1.c) regla 2.ª, párrafos primero y segundo: el 3 por ciento exige el alta al amparo de
  # las letras b) o e) del art. 305.2 y «haber figurado noventa días en alta ... durante el período
  # a regularizar». La regla es de suficiencia, así que con noventa días o más el tipo reducido
  # opera; por debajo no se alcanza el supuesto y rige el tipo general, que es el que el precepto
  # escribe como principal.
  label reduced_rate_art_308_1_c_regla_2
  exception general_rate_art_308_1_c_regla_2
  definition generic_expense_deduction_rate
  under condition autonomous_worker_under_article_305_2_b_or_e and days_registered_in_special_regime >= 90
  consequence equals 3%

  # Art. 308.1.c) regla 2.ª, párrafo primero: la deducción es un único producto `money * decimal`,
  # de modo que hay un solo redondeo al céntimo (ADR 003 §3.d). El suelo en `$0` es la regla de las
  # deducciones de ADR 003 §4.1: un rendimiento computable negativo no genera una deducción
  # negativa que engrose la pérdida.
  definition deductible_generic_expenses equals
    Money.max of $0, (computable_income * generic_expense_deduction_rate)

  # Art. 308.1.c) regla 2.ª: «a los rendimientos indicados en la regla anterior se les aplicará una
  # deducción», es decir, la deducción minora el rendimiento computable.
  definition net_computable_income equals
    computable_income - deductible_generic_expenses
```

## 3. Artículo 308.1.a) regla 1.ª y 308.1.c) regla 3.ª: el promedio mensual

### LGSS, artículo 308.1.a), regla 1.ª — `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:5633`

1.ª Las personas trabajadoras por cuenta propia o autónomas deberán elegir la base de cotización mensual que corresponda en función de su previsión del promedio mensual de sus rendimientos netos anuales dentro de la tabla general de bases fijada en la respectiva Ley de Presupuestos Generales del Estado.

### LGSS, artículo 308.1.c), regla 3.ª — `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:5673`

3.ª Una vez fijado el importe de los rendimientos, se distribuirá proporcionalmente en el período a regularizar y se determinarán las bases de cotización mensuales definitivas y se procederá a regularizar la cotización provisional mensual efectuada por cada persona trabajadora por cuenta propia o autónoma en el año anterior, en los términos que se establezcan reglamentariamente, siempre y cuando su base de cotización definitiva no esté comprendida entre la base de cotización mínima y la máxima correspondiente al tramo en el que estén comprendidos sus rendimientos.

El promedio mensual es una sola división: el rendimiento neto anual repartido en los meses del
período a regularizar. Se compone en `decimal` y se convierte a `money` una sola vez, porque de él
depende la asignación de tramo y encadenar redondeos desplazaría la frontera (ADR 003 §3.d).

```catala-metadata
declaration scope SsRetaMonthlyAverageIncome:
  # Art. 308.1.a) regla 1.ª y 308.1.c) regla 3.ª: promedio mensual de los rendimientos netos, que
  # sitúa al trabajador en un tramo de la tabla y del que se derivan las bases definitivas.
  input annual_net_computable_income content money
  input months_of_the_regularised_period content integer
  output monthly_average_net_income content money
```

```catala
scope SsRetaMonthlyAverageIncome:
  # Art. 308.1.a) regla 1.ª y 308.1.c) regla 3.ª: el promedio mensual es el rendimiento neto anual
  # repartido en el período a regularizar. El cociente se hace en `decimal` y se convierte a
  # `money` una sola vez en el producto final (ADR 003 §3.c.1 y §3.d), nunca dividiendo `money`.
  # El divisor se blinda con `Integer.max of (…, 1)` (ADR 003 §3.e.2): sin alta en el período, el
  # promedio no divide por cero.
  definition monthly_average_net_income equals
    $1.00 * ((decimal of annual_net_computable_income)
             / (decimal of (Integer.max of (months_of_the_regularised_period, 1))))
```

## 4. Artículo 30.2.1.ª de la LIRPF: el enlace de las mutualidades

### LIRPF, artículo 30.2 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:1172-1176`

2\. Junto a las reglas generales del artículo 28 de esta Ley se tendrán en cuenta las siguientes especiales:

1.ª No tendrán la consideración de gasto deducible las aportaciones a mutualidades de previsión social del propio empresario o profesional, sin perjuicio de lo previsto en el artículo 51 de esta Ley.

No obstante, tendrán la consideración de gasto deducible las cantidades abonadas en virtud de contratos de seguro, concertados con mutualidades de previsión social por profesionales no integrados en el régimen especial de la Seguridad Social de los trabajadores por cuenta propia o autónomos, cuando, a efectos de dar cumplimiento a la obligación prevista en la disposición adicional decimoquinta de la Ley 30/1995, de 8 de noviembre, de ordenación y supervisión de los seguros privados, actúen como alternativas al régimen especial de la Seguridad Social mencionado, en la parte que tenga por objeto la cobertura de contingencias atendidas por dicho régimen especial, con el límite de la cuota máxima por contingencias comunes que esté establecida, en cada ejercicio económico, en el citado régimen especial.

La relación con este ticket es la de la circularidad del art. 308.1.c) regla 1.ª: el rendimiento
neto del IRPF ya ha minorado las cuotas de la Seguridad Social como gasto deducible (arts. 28.1 y
30.2.1.ª de la LIRPF) y el RETA las vuelve a sumar. Por eso `net_income` se consume del módulo del
IRPF y las cuotas entran como importe del llamador: ninguna de las dos normas se resuelve como punto
fijo dentro de este módulo. El límite de la deducción de las aportaciones a mutualidades es la cuota
máxima por contingencias comunes del propio régimen especial, que publica `W4-SS-04`; su cálculo
pertenece al módulo del IRPF que lo consuma.

## 5. Decisiones de modelado

1. **Las cuotas se suman sin acotar y la deducción se acota.** El incremento del párrafo tercero de
   la regla 1.ª es una suma de dos importes legales en `money`: el rendimiento neto puede ser
   negativo —una pérdida de la actividad— y la ley no fija suelo para el resultado, así que el signo
   se conserva (ADR 003 §4.1). La deducción por gastos genéricos sí se acota en `$0`, porque es una
   minoración y la regla de las deducciones de ADR 003 §4.1 no admite deducciones negativas.
2. **La minoración de la estimación objetiva es del llamador.** La Orden anual por la que se
   desarrolla el método de estimación objetiva no está en `sources/`, así que el módulo no la
   cuantifica: recibe el rendimiento neto previo y la minoración ya calculados (ADR 003 §4.2). La
   minoración solo opera cuando la actividad es agrícola, forestal o ganadera, que es lo que el
   párrafo cuarto dice con «minorado en el caso de actividades agrícolas, forestales y ganaderas».
3. **Noventa días es una regla de suficiencia.** El párrafo segundo de la regla 2.ª dice que para
   aplicar el 3 por ciento «bastará con haber figurado noventa días en alta»: no exige el alta
   durante todo el período. Con noventa días o más opera el 3 por ciento; por debajo opera el 7 por
   ciento, que es la regla principal del párrafo primero.
4. **Un solo redondeo por magnitud.** El tipo del 7 y del 3 por ciento se aplica en un único
   producto `money * decimal` y el promedio mensual es un único cociente compuesto en `decimal` y
   convertido con un solo producto final (ADR 003 §3.c.1 y §3.d). No hay ningún `money` intermedio
   entre dos operaciones.
5. **El divisor del promedio es del llamador y se blinda.** El período a regularizar no siempre son
   doce meses (art. 308.1.c) regla 3.ª), así que `months_of_the_regularised_period` llega como dato
   y el módulo lo acota con `Integer.max of (…, 1)` (ADR 003 §3.e.2): con cero, el promedio es el
   rendimiento anual completo y nunca un cociente indefinido.
6. **Las rentas del autónomo societario y de las cooperativas no se desagregan.** Los párrafos
   sexto a octavo de la regla 1.ª computan rendimientos íntegros de trabajo o capital mobiliario
   por su regla propia: los del art. 305.2.b) viven en `W4-SS-07` y el resto entran sumados en
   `net_income` o en las cuotas según su naturaleza, porque el art. 308.1.c) no fija para ellos una
   fórmula distinta de la de la regla 1.ª.
7. **El rendimiento imputado por una entidad en atribución de rentas no lleva el incremento de las
   cuotas.** El párrafo quinto de la regla 1.ª dice «el rendimiento neto» donde el tercero dice «el
   rendimiento neto, incrementado en el importe de las cuotas»: es deliberado, porque las cuotas que
   el párrafo tercero suma son las del titular de la actividad y la que se ejerce a través de la
   entidad no lo es. La entrada `income_imputed_by_entity_in_income_attribution` distingue el
   supuesto y en estimación objetiva no cambia nada, porque el párrafo quinto repite la regla del
   cuarto (ADR 028 §2.1). Sin ella, un comunero obtendría un rendimiento computable más alto que el
   del texto y, con él, otro tramo.
