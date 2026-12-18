> Module Business_direct_estimation
> Using Fiscal_types

# Ley 35/2006 (LIRPF) y Real Decreto 439/2007 (RIRPF) — rendimiento neto de actividades económicas en estimación directa

Texto legal copiado byte a byte del BOE consolidado fijado en `sources/MANIFEST.json`: LIRPF
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (commit `688dc2066620c95c604b1d2673bcc8e1b8c5386b`,
SHA-256 `37c43499c50d45cb82a18330281d91de82840cc4073a2faac854fadf1db07347`) y RIRPF
`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md` (commit `d21982c4b567d6ec3694c18ed93c3e5fbf1ad76d`,
SHA-256 `475b41ff1678c27a334e833ac2afcb607addb961c059aa5b2d6eb177bd3b48d6`). Los párrafos
legales se transcriben íntegros y el comentario de modelado va fuera de la cita, marcado como
nota. Ninguno de los artículos transcritos figura en la lista de redacciones con efectos
1-1-2027 de `sources/README.md`, así que lo fijado es la redacción aplicable en 2026.

## Qué modela el módulo

| Scope | Pregunta que resuelve | Artículos |
| :--- | :--- | :--- |
| `DirectEstimationEligibility` | ¿hay rendimiento de actividad económica y con qué modalidad del método de estimación directa se determina, normal o simplificada? | LIRPF 27 y 30.1; RIRPF 22 a 24, 27, 28 y 29 |
| `SimplifiedDirectExpenses` | ¿cuánto minoran cada año las provisiones deducibles y los gastos de difícil justificación en la modalidad simplificada? | LIRPF 30.2.4.ª; RIRPF 30, párrafo introductorio y regla 2.ª |
| `DirectBusinessNetIncome` | ¿cuál es el rendimiento neto de la actividad económica? | LIRPF 28, 29 y 30.2; RIRPF 30 |

`DirectBusinessNetIncome` compone el cálculo de `SimplifiedDirectExpenses` como subscope, de
modo que el porcentaje reglamentario y el tope legal se escriben una sola vez.

**Contrato de las entradas.** El módulo no cuantifica gastos por su cuenta:

- `deductible_business_expenses` entra ya cuantificada conforme a los arts. 28 y 30.2 LIRPF y
  a la regla 1.ª del art. 30 RIRPF: retribuciones al cónyuge y a los hijos menores (art.
  30.2.2.ª), cesiones de bienes de éstos (art. 30.2.3.ª), primas de seguro de enfermedad (art.
  30.2.5.ª a), suministros de la vivienda parcialmente afecta (art. 30.2.5.ª b), manutención
  (art. 30.2.5.ª c) y amortización lineal (art. 30.1.ª RIRPF) ya aplicadas. Cada límite
  necesita su propio scope de cuantificación; aquí solo se exige el importe resultante.
- `net_turnover_previous_year` entra ya elevado al año cuando la actividad se inició en el
  ejercicio anterior: el art. 28.2 RIRPF ordena elevar el importe neto de la cifra de
  negocios al año pero no fija el método, así que la elevación es precondición de quien llama.

**Fuera de alcance, con motivo.** Los arts. 28.2 y 28.3 LIRPF remiten a la sección 4.ª del
capítulo y no cuantifican el rendimiento neto anual; los arts. 25 y 26 RIRPF desarrollan la
reducción del art. 32 LIRPF y el art. 31 RIRPF las entidades en atribución del art. 87 LIRPF,
materias de otros tickets que no intervienen en estos tres scopes.

**Nota de modelado: el suelo de la minoración del 5 por ciento.** La regla 2.ª del art. 30
RIRPF cuantifica provisiones deducibles y gastos de difícil justificación como un porcentaje
del rendimiento neto y solo fija un límite superior, el importe del art. 30.2.4.ª LIRPF. No
dice qué ocurre si el rendimiento neto previo es nulo o negativo: leída de forma puramente
aritmética, la minoración negativa sería un gasto deducible que aumenta la pérdida, es decir,
un gasto que la ley no reconoce como tal. Por eso `SimplifiedDirectExpenses` la acota
inferiormente en 0 con `Money.max`, decisión de modelado y no cita, fijada por el test de
frontera de 0 € (-0,01 €, 0 € y 0,01 €). Como en `docs/ADR/001-territorio-fiscal.md`, este
módulo no inventa redondeos ni cuantías: si una consulta de la DGT o una instrucción de la
AEAT fijaran otro criterio, el cambio es una sola línea.

**Nota de modelado: renuncia y bloqueo de tres años.** El art. 29.1 RIRPF fija un efecto
mínimo de tres años para la renuncia, el art. 29.3 RIRPF extiende el bloqueo a la exclusión
por rebasar el límite y la prórroga tácita mantiene la renuncia mientras no se revoque. En
vez de modelar un calendario, `renounces_simplified_modality` es la renuncia vigente en el
ejercicio tal como la pide el art. 28.1.c) RIRPF; su precondición es la del art. 29.1: no
puede levantarse antes de tres años desde que surtió efecto.

## 1. Ámbito, métodos y modalidad: la elección entre estimación directa normal y simplificada

### LIRPF, artículo 27. Rendimientos íntegros de actividades económicas.

1\. Se considerarán rendimientos íntegros de actividades económicas aquellos que, procediendo del trabajo personal y del capital conjuntamente, o de uno solo de estos factores, supongan por parte del contribuyente la ordenación por cuenta propia de medios de producción y de recursos humanos o de uno de ambos, con la finalidad de intervenir en la producción o distribución de bienes o servicios.

En particular, tienen esta consideración los rendimientos de las actividades extractivas, de fabricación, comercio o prestación de servicios, incluidas las de artesanía, agrícolas, forestales, ganaderas, pesqueras, de construcción, mineras, y el ejercicio de profesiones liberales, artísticas y deportivas.

No obstante, tratándose de rendimientos obtenidos por el contribuyente procedentes de una entidad en cuyo capital participe derivados de la realización de actividades incluidas en la Sección Segunda de las Tarifas del Impuesto sobre Actividades Económicas, aprobadas por el Real Decreto Legislativo 1175/1990, de 28 de septiembre, tendrán esta consideración cuando el contribuyente esté incluido, a tal efecto, en el régimen especial de la Seguridad Social de los trabajadores por cuenta propia o autónomos, o en una mutualidad de previsión social que actúe como alternativa al citado régimen especial conforme a lo previsto en la disposición adicional decimoquinta de la Ley 30/1995, de 8 de noviembre, de ordenación y supervisión de los seguros privados.

2\. A efectos de lo dispuesto en el apartado anterior, se entenderá que el arrendamiento de inmuebles se realiza como actividad económica, únicamente cuando para la ordenación de esta se utilice, al menos, una persona empleada con contrato laboral y a jornada completa.

### LIRPF, artículo 30 (apartado 1). Normas para la determinación del rendimiento neto en estimación directa.

1\. La determinación de los rendimientos de actividades económicas se efectuará, con carácter general, por el método de estimación directa, admitiendo dos modalidades, la normal y la simplificada.

La modalidad simplificada se aplicará para determinadas actividades económicas cuyo importe neto de cifra de negocios, para el conjunto de actividades desarrolladas por el contribuyente, no supere los 600.000 euros en el año inmediato anterior, salvo que renuncie a su aplicación, en los términos que reglamentariamente se establezcan.

En los supuestos de renuncia o exclusión de la modalidad simplificada del método de estimación directa, el contribuyente determinará el rendimiento neto de todas sus actividades económicas por la modalidad normal de este método durante los tres años siguientes, en las condiciones que reglamentariamente se establezcan.

### RIRPF, artículo 27. Métodos de determinación de los rendimientos de actividades económicas.

1\. De acuerdo con lo previsto en el artículo 16.2 de la Ley del Impuesto, existirán los siguientes métodos de determinación de los rendimientos de actividades económicas:

1.º Estimación directa, que tendrá dos modalidades, normal y simplificada.

2.º Estimación objetiva.

2\. Los contribuyentes aplicarán alguno de los métodos anteriores teniendo en cuenta los límites de aplicación y las reglas de incompatibilidad, renuncia y exclusión contenidas en los artículos siguientes.

### RIRPF, artículo 28. Ámbito de aplicación del método de estimación directa simplificada.

1\. Los contribuyentes que ejerzan actividades económicas determinarán el rendimiento neto de todas sus actividades por la modalidad simplificada del método de estimación directa, siempre que:

a) No determinen el rendimiento neto de estas actividades por el método de estimación objetiva.

b) El importe neto de la cifra de negocios del conjunto de estas actividades, definido de acuerdo al artículo 191 del texto refundido de la Ley de Sociedades Anónimas, aprobado por el Real Decreto Legislativo 1564/1989, de 22 de diciembre, no supere los 600.000 euros anuales en el año inmediato anterior.

c) No renuncien a esta modalidad.

2\. El importe neto de la cifra de negocios que se establece como límite para la aplicación de la modalidad simplificada del método de estimación directa, tendrá como referencia el año inmediato anterior a aquél en que deba aplicarse esta modalidad.

Cuando en el año inmediato anterior no se hubiese ejercido actividad alguna, se determinará el rendimiento neto por esta modalidad, salvo que se renuncie a la misma en los términos previstos en el artículo siguiente.

Cuando en el año inmediato anterior se hubiese iniciado una actividad, el importe neto de la cifra de negocios se elevará al año.

3\. Los contribuyentes que determinen el rendimiento neto de alguna de sus actividades económicas por la modalidad normal del método de estimación directa, determinarán el rendimiento neto de todas sus actividades por la modalidad normal.

No obstante, cuando se inicie durante el año alguna actividad económica por la que se renuncie a esta modalidad, la incompatibilidad a que se refiere el párrafo anterior no surtirá efectos para ese año respecto a las actividades que se venían realizando con anterioridad.

### RIRPF, artículo 29. Renuncia y exclusión al método de estimación directa simplificada.

1\. La renuncia a la modalidad simplificada del método de estimación directa deberá efectuarse durante el mes de diciembre anterior al inicio del año natural en que deba surtir efecto.

La renuncia tendrá efectos para un período mínimo de tres años. Transcurrido este plazo, se entenderá prorrogada tácitamente para cada uno de los años siguientes en que pudiera resultar aplicable la modalidad, salvo que en el plazo previsto en el párrafo anterior se revoque aquélla.

La renuncia así como su revocación se efectuarán de conformidad con lo previsto en el Real Decreto 1041/2003, de 1 de agosto, por el que se aprueba el Reglamento por el que se regulan determinados censos tributarios y se modifican otras normas relacionadas con la gestión del Impuesto sobre Actividades Económicas.

En caso de inicio de actividad, la renuncia se efectuará según lo previsto en el párrafo anterior.

2\. Será causa determinante de la exclusión de la modalidad simplificada del método de estimación directa haber rebasado el límite establecido en el artículo anterior.

La exclusión producirá efectos desde el inicio del año inmediato posterior a aquel en que se produzca dicha circunstancia.

3\. La renuncia o la exclusión de la modalidad simplificada del método de estimación directa supondrá que el contribuyente determinará durante los tres años siguientes el rendimiento neto de todas sus actividades económicas por la modalidad normal de este método.

**Nota de modelado.** `simplified_modality_applies` responde a la pregunta del art. 28.1 RIRPF
con la regla general del art. 30.1 LIRPF: la modalidad simplificada se aplica y decae por las
cuatro causas reglamentarias (estimación objetiva, límite del importe neto de la cifra de
negocios, renuncia e incompatibilidad con la modalidad normal de otra actividad), encadenadas
como excepciones etiquetadas por precepto y sin condiciones negativas en la regla general.
`direct_estimation_modality` traduce el booleano a la enumeración del art. 30.1 LIRPF.

`estimation_method` es la clasificación completa del art. 27.1 LIRPF —«por los métodos de
estimación directa y objetiva»— y no una segunda lectura de la anterior: el art. 30.1 solo
enumera las dos modalidades de la estimación directa, así que, cuando concurre la estimación
objetiva (art. 31.1), la modalidad directa no está en juego y el método es `Objective`. Sus
variantes se llaman `DirectNormal` y `DirectSimplified` para no colisionar con las de
`DirectEstimationModality` en el mismo módulo: dos enumeraciones que compartieran constructor
harían ambigua cualquier mención de `Normal` o `Simplified`. Este es
el tipo que consume `Business_objective_and_reductions.BusinessIncomeReductions` (W1-07): el
art. 32.2 y el art. 32.3 exigen que el rendimiento se determine «por el método de estimación
directa», y ese requisito se lee del método, no de un booleano que quien llama tenga que
reducir.

El límite del art. 28.1.b) RIRPF se compara con `>` y no con `>=` porque el precepto exige que
el importe neto de la cifra de negocios «no supere» el umbral: el valor exacto sigue dentro de
la modalidad simplificada (599.999,99 €, 600.000,00 € y 600.000,01 € en los tests). El art.
30.1 LIRPF y el art. 28.1.b) RIRPF fijan el mismo umbral y año, así que hay una sola constante.

`business_income_applies` recoge la única regla cuantificable del art. 27: sin la persona
empleada del art. 27.2 LIRPF el arrendamiento tributa como rendimiento del capital, así que
`simplified_modality_applies` no se usa y la precondición es `business_income_applies = true`.

```catala-metadata
declaration enumeration DirectEstimationModality:
  -- Normal
  -- Simplified

declaration enumeration EstimationMethod:
  -- DirectNormal
  -- DirectSimplified
  -- Objective

declaration scope DirectEstimationEligibility:
  input real_estate_leasing content boolean
  input full_time_employee_for_leasing content boolean
  input objectively_estimated content boolean
  input net_turnover_previous_year content money
  input renounces_simplified_modality content boolean
  input normal_modality_used_for_any_activity content boolean
  internal turnover_limit_exceeded content boolean
  output real_estate_leasing_is_economic_activity content boolean
  output business_income_applies content boolean
  output simplified_modality_applies content boolean
  output direct_estimation_modality content DirectEstimationModality
  output estimation_method content EstimationMethod
```

```catala
scope DirectEstimationEligibility:
  # Art. 28.1.b) RIRPF: el límite es el importe neto de la cifra de negocios del año
  # inmediato anterior y opera sobre el conjunto de las actividades. «No supere»
  # deja dentro del límite el valor exacto, de ahí la comparación estricta.
  definition turnover_limit_exceeded equals net_turnover_previous_year > $600,000.00

  # Art. 27.2 LIRPF: el arrendamiento de inmuebles solo es actividad económica con una
  # persona empleada con contrato laboral y jornada completa; se conjunta con
  # `real_estate_leasing` para no afirmar nada cuando no se arrienda.
  definition real_estate_leasing_is_economic_activity equals
    real_estate_leasing and full_time_employee_for_leasing

  label business_income_general_rule_art_27_1
  definition business_income_applies equals true

  label real_estate_leasing_rule_art_27_2
  exception business_income_general_rule_art_27_1
  definition business_income_applies
  under condition real_estate_leasing
  consequence equals real_estate_leasing_is_economic_activity

  # Art. 30.1 LIRPF y art. 28.1 RIRPF: las cuatro causas de no aplicación se encadenan
  # como excepciones sucesivas, cada una con el label de su precepto, porque Catala levanta
  # `Conflict` si dos excepciones del mismo label concurren aunque la consecuencia coincida.
  # Las cuatro consecuencias son `false`, así que el orden de la cadena es inocuo.
  label simplified_modality_general_rule_art_30_1
  definition simplified_modality_applies equals true

  label objective_estimation_incompatibility_rirpf_28_1_a
  exception simplified_modality_general_rule_art_30_1
  definition simplified_modality_applies
  under condition objectively_estimated
  consequence equals false

  label turnover_limit_rule_rirpf_28_1_b
  exception objective_estimation_incompatibility_rirpf_28_1_a
  definition simplified_modality_applies
  under condition turnover_limit_exceeded
  consequence equals false

  label renunciation_rule_rirpf_28_1_c
  exception turnover_limit_rule_rirpf_28_1_b
  definition simplified_modality_applies
  under condition renounces_simplified_modality
  consequence equals false

  label normal_modality_incompatibility_rirpf_28_3
  exception renunciation_rule_rirpf_28_1_c
  definition simplified_modality_applies
  under condition normal_modality_used_for_any_activity
  consequence equals false

  # Art. 30.1 LIRPF: la modalidad normal es la residual; la simplificada, la excepción.
  label normal_modality_default_rule_art_30_1
  definition direct_estimation_modality equals Normal

  label simplified_modality_rule_art_30_1
  exception normal_modality_default_rule_art_30_1
  definition direct_estimation_modality
  under condition simplified_modality_applies
  consequence equals Simplified

  # Art. 27.1 LIRPF: el rendimiento neto se determina por estimación directa (normal o
  # simplificada) o por estimación objetiva. La modalidad del art. 30.1 decide entre las dos
  # formas de la directa.
  label estimation_method_direct_rule_art_27_1
  definition estimation_method equals
    if simplified_modality_applies then DirectSimplified else DirectNormal

  # Art. 31.1 LIRPF y art. 28.1.a) RIRPF: cuando el contribuyente determina el rendimiento por
  # estimación objetiva, el método no es la directa; su modalidad del art. 30.1 queda sin efecto.
  label estimation_method_objective_rule_art_31_1
  exception estimation_method_direct_rule_art_27_1
  definition estimation_method
  under condition objectively_estimated
  consequence equals Objective
```

## 2. Cálculo del rendimiento neto y especialidades de la modalidad simplificada

### LIRPF, artículo 28. Reglas generales de cálculo del rendimiento neto.

1\. El rendimiento neto de las actividades económicas se determinará según las normas del Impuesto sobre Sociedades, sin perjuicio de las reglas especiales contenidas en este artículo, en el artículo 30 de esta Ley para la estimación directa, y en el artículo 31 de esta Ley para la estimación objetiva.

A efectos de lo dispuesto en el artículo 108 del texto refundido de la Ley del Impuesto sobre Sociedades, para determinar el importe neto de la cifra de negocios se tendrá en cuenta el conjunto de actividades económicas ejercidas por el contribuyente.

2\. Para la determinación del rendimiento neto de las actividades económicas no se incluirán las ganancias o pérdidas patrimoniales derivadas de los elementos patrimoniales afectos a las mismas, que se cuantificarán conforme a lo previsto en la sección 4.ª de este capítulo.

3\. La afectación de elementos patrimoniales o la desafectación de activos fijos por el contribuyente no constituirá alteración patrimonial, siempre que los bienes o derechos continúen formando parte de su patrimonio.

Se entenderá que no ha existido afectación si se llevase a cabo la enajenación de los bienes o derechos antes de transcurridos tres años desde ésta.

4\. Se atenderá al valor normal en el mercado de los bienes o servicios objeto de la actividad, que el contribuyente ceda o preste a terceros de forma gratuita o destine al uso o consumo propio.

Asimismo, cuando medie contraprestación y ésta sea notoriamente inferior al valor normal en el mercado de los bienes y servicios, se atenderá a este último.

### LIRPF, artículo 29. Elementos patrimoniales afectos.

1\. Se considerarán elementos patrimoniales afectos a una actividad económica:

a) Los bienes inmuebles en los que se desarrolla la actividad del contribuyente.

b) Los bienes destinados a los servicios económicos y socioculturales del personal al servicio de la actividad. No se consideran afectos los bienes de esparcimiento y recreo o, en general, de uso particular del titular de la actividad económica.

c) Cualesquiera otros elementos patrimoniales que sean necesarios para la obtención de los respectivos rendimientos. En ningún caso tendrán esta consideración los activos representativos de la participación en fondos propios de una entidad y de la cesión de capitales a terceros.

2\. Cuando se trate de elementos patrimoniales que sirvan sólo parcialmente al objeto de la actividad económica, la afectación se entenderá limitada a aquella parte de los mismos que realmente se utilice en la actividad de que se trate. En ningún caso serán susceptibles de afectación parcial elementos patrimoniales indivisibles.

Reglamentariamente se determinarán las condiciones en que, no obstante su utilización para necesidades privadas de forma accesoria y notoriamente irrelevante, determinados elementos patrimoniales puedan considerarse afectos a una actividad económica.

3\. La consideración de elementos patrimoniales afectos lo será con independencia de que la titularidad de éstos, en caso de matrimonio, resulte común a ambos cónyuges.

### LIRPF, artículo 30 (apartado 2). Normas para la determinación del rendimiento neto en estimación directa.

2\. Junto a las reglas generales del artículo 28 de esta Ley se tendrán en cuenta las siguientes especiales:

1.ª No tendrán la consideración de gasto deducible las aportaciones a mutualidades de previsión social del propio empresario o profesional, sin perjuicio de lo previsto en el artículo 51 de esta Ley.

No obstante, tendrán la consideración de gasto deducible las cantidades abonadas en virtud de contratos de seguro, concertados con mutualidades de previsión social por profesionales no integrados en el régimen especial de la Seguridad Social de los trabajadores por cuenta propia o autónomos, cuando, a efectos de dar cumplimiento a la obligación prevista en la disposición adicional decimoquinta de la Ley 30/1995, de 8 de noviembre, de ordenación y supervisión de los seguros privados, actúen como alternativas al régimen especial de la Seguridad Social mencionado, en la parte que tenga por objeto la cobertura de contingencias atendidas por dicho régimen especial, con el límite de la cuota máxima por contingencias comunes que esté establecida, en cada ejercicio económico, en el citado régimen especial.

2.ª Cuando resulte debidamente acreditado, con el oportuno contrato laboral y la afiliación al régimen correspondiente de la Seguridad Social, que el cónyuge o los hijos menores del contribuyente que convivan con él, trabajan habitualmente y con continuidad en las actividades económicas desarrolladas por el mismo, se deducirán, para la determinación de los rendimientos, las retribuciones estipuladas con cada uno de ellos, siempre que no sean superiores a las de mercado correspondientes a su cualificación profesional y trabajo desempeñado. Dichas cantidades se considerarán obtenidas por el cónyuge o los hijos menores en concepto de rendimientos de trabajo a todos los efectos tributarios.

3.ª Cuando el cónyuge o los hijos menores del contribuyente que convivan con él realicen cesiones de bienes o derechos que sirvan al objeto de la actividad económica de que se trate, se deducirá, para la determinación de los rendimientos del titular de la actividad, la contraprestación estipulada, siempre que no exceda del valor de mercado y, a falta de aquella, podrá deducirse la correspondiente a este último. La contraprestación o el valor de mercado se considerarán rendimientos del capital del cónyuge o los hijos menores a todos los efectos tributarios.

Lo dispuesto en esta regla no será de aplicación cuando se trate de bienes y derechos que sean comunes a ambos cónyuges.

4.ª Reglamentariamente podrán establecerse reglas especiales para la cuantificación de determinados gastos deducibles en el caso de empresarios y profesionales en estimación directa simplificada, incluidos los de difícil justificación. La cuantía que con arreglo a dichas reglas especiales se determine para el conjunto de provisiones deducibles y gastos de difícil justificación no podrá ser superior a 2.000 euros anuales.

5.ª Tendrán la consideración de gasto deducible para la determinación del rendimiento neto en estimación directa:

a) Las primas de seguro de enfermedad satisfechas por el contribuyente en la parte correspondiente a su propia cobertura y a la de su cónyuge e hijos menores de veinticinco años que convivan con él. El límite máximo de deducción será de 500 euros por cada una de las personas señaladas anteriormente o de 1.500 euros por cada una de ellas con discapacidad.

b) En los casos en que el contribuyente afecte parcialmente su vivienda habitual al desarrollo de la actividad económica, los gastos de suministros de dicha vivienda, tales como agua, gas, electricidad, telefonía e Internet, en el porcentaje resultante de aplicar el 30 por ciento a la proporción existente entre los metros cuadrados de la vivienda destinados a la actividad respecto a su superficie total, salvo que se pruebe un porcentaje superior o inferior.

c) Los gastos de manutención del propio contribuyente incurridos en el desarrollo de la actividad económica, siempre que se produzcan en establecimientos de restauración y hostelería y se abonen utilizando cualquier medio electrónico de pago, con los límites cuantitativos establecidos reglamentariamente para las dietas y asignaciones para gastos normales de manutención de los trabajadores.

### RIRPF, artículo 22. Elementos patrimoniales afectos a una actividad.

1\. Se considerarán elementos patrimoniales afectos a una actividad económica desarrollada por el contribuyente, con independencia de que su titularidad, en caso de matrimonio, resulte común a ambos cónyuges, los siguientes:

a) Los bienes inmuebles en los que se desarrolle la actividad.

b) Los bienes destinados a los servicios económicos y socioculturales del personal al servicio de la actividad.

c) Cualesquiera otros elementos patrimoniales que sean necesarios para la obtención de los respectivos rendimientos.

En ningún caso tendrán la consideración de elementos afectos a una actividad económica los activos representativos de la participación en fondos propios de una entidad y de la cesión de capitales a terceros y los destinados al uso particular del titular de la actividad, como los de esparcimiento y recreo.

2\. Sólo se considerarán elementos patrimoniales afectos a una actividad económica aquellos que el contribuyente utilice para los fines de la misma.

No se entenderán afectados:

1.º Aquéllos que se utilicen simultáneamente para actividades económicas y para necesidades privadas, salvo que la utilización para estas últimas sea accesoria y notoriamente irrelevante de acuerdo con lo previsto en el apartado 4 de este artículo.

2.º Aquellos que, siendo de la titularidad del contribuyente, no figuren en la contabilidad o registros oficiales de la actividad económica que esté obligado a llevar el contribuyente, salvo prueba en contrario.

Los apartados 3 y 4 del art. 22 RIRPF (afectación parcial de elementos con aprovechamiento
separado, bienes indivisibles, uso en días inhábiles y exclusión de turismos) y el art. 23
RIRPF (valores de afectación y desafectación) clasifican y valoran elementos patrimoniales,
no cuantifican el rendimiento anual, por lo que no se transcriben aquí.

### RIRPF, artículo 24. Atribución de rentas.

A efectos de determinar el resultado de las actividades económicas de las entidades a que se refiere el artículo 87 de la Ley del Impuesto, el importe neto de la cifra de negocios previsto en el artículo 108 del texto refundido de la Ley del Impuesto sobre Sociedades, tendrá en cuenta exclusivamente el conjunto de las actividades económicas ejercidas por dichas entidades.

### RIRPF, artículo 30. Determinación del rendimiento neto en el método de estimación directa simplificada.

El rendimiento neto de las actividades económicas, a las que sea de aplicación la modalidad simplificada del método de estimación directa, se determinará según las normas contenidas en los artículos 28 y 30 de la Ley del Impuesto, con las especialidades siguientes:

1.ª Las amortizaciones del inmovilizado material se practicarán de forma lineal, en función de la tabla de amortizaciones simplificada que se apruebe por el Ministro de Hacienda y Administraciones Públicas. Sobre las cuantías de amortización que resulten de estas tablas serán de aplicación las normas del régimen especial de entidades de reducida dimensión previstas en la Ley del Impuesto sobre Sociedades que afecten a este concepto.

2.ª El conjunto de las provisiones deducibles y los gastos de difícil justificación se cuantificará aplicando el porcentaje del 5 por ciento sobre el rendimiento neto, excluido este concepto, sin que la cuantía resultante pueda superar 2.000 euros anuales. No obstante, no resultará de aplicación dicho porcentaje de deducción cuando el contribuyente opte por la aplicación de la reducción prevista en el artículo 26.1 de este Reglamento.

**Nota de modelado.** `DirectBusinessNetIncome` aplica los arts. 28.1 y 30.2 LIRPF
—rendimiento íntegro menos gastos deducibles— como regla general y añade la minoración del
art. 30 RIRPF como `exception` cuando la modalidad es la simplificada. El rendimiento neto
puede ser negativo (pérdida) y no se acota: la ley no fija suelo para el resultado, y por
eso el test de frontera de 0 € comprueba -0,01 €, 0 € y 0,01 €.

`SimplifiedDirectExpenses` aísla la regla 2.ª del art. 30 RIRPF con el tope del art.
30.2.4.ª LIRPF. La base es el rendimiento neto «excluido este concepto», es decir,
`net_income_before_provisions`, el que resulta de los arts. 28 y 30.2 LIRPF antes de la
minoración: el porcentaje se calcula sobre ese importe y nunca sobre el ya minorado, que
sería una dependencia circular. La renuncia al porcentaje cuando el contribuyente opta por
la reducción del art. 26.1 RIRPF es una `exception` sobre el mismo `label`, con el mismo
efecto cero.

`money` redondea a céntimos en cada operación y alejándose de cero
(`src/core/fiscal_types.catala_en.md` §4), así que el orden importa y es el que fija la ley:
primero el porcentaje sobre el rendimiento neto y después el tope. No se modela ningún
redondeo adicional de la AEAT porque `sources/` no contiene ninguna regla de redondeo para
estos artículos.

```catala-metadata
declaration scope SimplifiedDirectExpenses:
  input net_income_before_provisions content money
  input opts_for_art_26_1_reduction content boolean
  output five_percent_of_net_income content money
  internal capped_amount content money
  output provisions_and_hard_to_justify_expenses content money
```

```catala
scope SimplifiedDirectExpenses:
  # Art. 30, regla 2.ª RIRPF: porcentaje sobre el rendimiento neto, «excluido este
  # concepto», es decir, sobre el rendimiento previo a la propia minoración. Se
  # publica para que el test de frontera pueda comprobar el importe del 5 por
  # ciento antes del tope del art. 30.2.4.ª LIRPF, que es la magnitud frente a la
  # que la ley compara los 2.000 euros anuales.
  definition five_percent_of_net_income equals net_income_before_provisions * 5%

  # Art. 30, regla 2.ª RIRPF y art. 30.2.4.ª LIRPF: tope conjunto anual.
  definition capped_amount equals Money.min of five_percent_of_net_income, $2,000.00

  label provisions_general_rule_rirpf_30_2
  # El 5 por ciento no puede convertirse en una minoración negativa que engrose la
  # pérdida: se acota en 0 (ver la nota sobre la ambigüedad al principio del módulo).
  definition provisions_and_hard_to_justify_expenses equals Money.max of capped_amount, $0

  label art_26_1_reduction_option_rirpf_30_2
  exception provisions_general_rule_rirpf_30_2
  definition provisions_and_hard_to_justify_expenses
  under condition opts_for_art_26_1_reduction
  consequence equals $0
```

```catala-metadata
declaration scope DirectBusinessNetIncome:
  input gross_business_income content money
  input deductible_business_expenses content money
  input simplified_modality_applies content boolean
  input opts_for_art_26_1_reduction content boolean
  simplified_expenses scope SimplifiedDirectExpenses
  internal net_income_before_provisions content money
  output direct_business_net_income content money
```

```catala
scope DirectBusinessNetIncome:
  # Arts. 28.1 y 30.2 LIRPF: rendimiento íntegro menos gastos deducibles.
  definition net_income_before_provisions equals
    gross_business_income - deductible_business_expenses

  definition simplified_expenses.net_income_before_provisions equals net_income_before_provisions
  definition simplified_expenses.opts_for_art_26_1_reduction equals opts_for_art_26_1_reduction

  label direct_estimation_general_rule_art_28_1
  definition direct_business_net_income equals net_income_before_provisions

  label simplified_modality_provisions_rule_rirpf_30_2
  exception direct_estimation_general_rule_art_28_1
  definition direct_business_net_income
  under condition simplified_modality_applies
  consequence equals
    net_income_before_provisions - simplified_expenses.provisions_and_hard_to_justify_expenses
```
