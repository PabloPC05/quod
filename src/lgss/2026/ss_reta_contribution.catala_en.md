> Module Ss_reta_contribution

> Using Ss_contribution_quota

# W4-SS-04 — RETA: tramo de la tabla, base de cotización elegida y cuota mensual

Cotización al Régimen Especial de los Trabajadores por Cuenta Propia o Autónomos en el caso
ordinario: el tramo que corresponde al promedio mensual de rendimientos netos (art. 308.1, párrafos
tercero y cuarto, y regla 2.ª del apartado a)), la base de cotización mensual elegida dentro de los
dos topes de ese tramo con la base mínima del grupo 7 del Régimen General para las letras b), e) y
k) del art. 305.2 y la base mínima del tramo 1 de la tabla general en las altas de oficio (reglas 1.ª
a 5.ª), y la cuota mensual por contingencia (art. 308.1.b)).

Texto literal copiado sin modificar de `sources/lgss_8_2015/2026/BOE-A-2015-11724.md`
(BOE-A-2015-11724, commit `0ad8e3af910bb20bcf78c74380661288b1ebd12b`, norma fijada `LGSS_8_2015`):
`art. 308.1`, párrafos tercero y cuarto, y `art. 308.1.a)` reglas 1.ª a 6.ª y `art. 308.1.b)`, en las
líneas 5625 a 5649 del fichero fijado. Se omiten las notas `<small>` de consolidación, que no forman
parte del texto articulado, y ninguna línea del fichero empieza por `>` fuera de las directivas
Catala.

## Decisiones de modelado que la letra de la ley no cierra

1. **Ni una cifra de tabla ni un tipo de cotización dentro del módulo.** Las dos tablas de bases
   (general y reducida) y los tipos de las contingencias se fijan «anualmente» en la Ley de
   Presupuestos Generales del Estado (art. 308.1, párrafo tercero, y art. 308.1.b)), y esa ley no
   está en `sources/` (ADR 016 §1). Entran como parámetros del llamador —`general_table_brackets`,
   `reduced_table_brackets`, `contingency_rates`— y el módulo no contiene ninguna base, ningún tramo
   ni ningún tipo: lo que caduca es el llamador, no el modelo. Un llamador sin tabla no deja este
   `scope` a medias: la tabla vacía no es un supuesto del precepto y el propio contrato lo excluye
   (nota 8).
2. **La frontera de la tabla reducida es una sola y es estricta.** El art. 308.1, párrafo cuarto,
   fija el límite inferior de rendimientos del tramo 1 de la tabla general en «el importe de la base
   mínima de cotización establecida para el Régimen General», y la regla 2.ª manda ir a la tabla
   reducida a quien prevea quedar «por debajo» de ese importe. La comparación es, por tanto, `<` y
   no `<=`: en el importe exacto el trabajador está en el tramo 1 de la tabla general y elige dentro
   de ella. Por eso `general_regime_minimum_contribution_base` es una sola entrada con dos papeles
   —la base mínima del Régimen General y el límite inferior de rendimientos del tramo 1—: la ley usa
   el mismo importe para las dos cosas.
3. **El tramo se elige por el techo, y el límite pertenece al tramo inferior (ADR 003 §1.2 y
   ADR 028 §3.2).** «Ambas tablas se dividirán en tramos consecutivos de importes de rendimientos
   netos mensuales» (art. 308.1, párrafo tercero): el techo de un tramo es el suelo del siguiente, así
   que el importe exacto del límite es ambiguo si se resuelve por el suelo. El arbitraje del repo ya
   lo cerró: en una tabla de tramos consecutivos el límite pertenece al tramo inferior, de modo que un
   promedio de `1.500,00` con techo `1.500,00` en el tramo 1 y suelo `1.500,00` en el tramo 2 cae en
   el tramo 1, y solo `1.500,01` entra en el tramo 2. Por eso el `scope` cuenta los techos que quedan
   **por debajo** del promedio y suma uno, sin mirar los suelos, y publica el `bracket_ceiling` tal
   cual lo entrega el llamador: si sus techos son incoherentes con sus suelos, el dato es suyo
   (ADR 003 §4.4). El último tramo de cada tabla puede venir sin techo (`Absent`), que es como se
   expresa la tabla abierta por arriba; los demás tramos tienen que traerlo, porque el recuento se
   hace sobre los techos.
4. **Promedio nulo o negativo cae en el tramo 1 de la tabla reducida (ADR 028 §3.2).** Ningún techo
   de la tabla es menor que un promedio negativo, así que el recuento de techos por debajo del
   rendimiento es cero y el índice es 1: el tramo de menor rendimiento. Un rendimiento neto nulo o
   negativo sigue siendo un rendimiento computable (art. 308.1.a) regla 2.ª y art. 308.1.c) regla
   2.ª), así que cae en un tramo y no en un limbo. Con una tabla de un solo tramo —el caso degenerado
   que sí es una tabla— la misma expresión devuelve ese tramo para cualquier promedio.
5. **Regla 4.ª: los noventa días se cuentan por su umbral exacto.** «Para la aplicación de esta base
   de cotización mínima bastará con haber figurado noventa días en alta en este régimen especial»:
   con 90 días la base mínima del grupo 7 ya se aplica y con 89 no. La condición de colectivo
   —letras b), e) o k) del art. 305.2— la declara el llamador en
   `autonomous_worker_under_article_305_2_b_e_or_k`; el módulo no la deduce de ninguna otra entrada.
   El mínimo aplicable es `Money.max` de la base mínima del tramo y la del grupo 7, porque la regla
   4.ª es una prohibición de elegir por debajo, no una sustitución de la base del tramo: si la del
   tramo ya es superior, no se rebaja. `minimum_base_raised_to_group_7` publica la elevación
   **efectiva** y no la concurrencia del supuesto (ADR 028 §3.4): es verdadero solo si concurren las
   letras b), e) o k) del art. 305.2, hay noventa días o más en alta, la base mínima del grupo 7
   supera la del tramo y la base resultante es la del grupo 7 —es decir, si el mínimo del grupo 7 es
   el que ha operado—; con una base elegida ya superior al grupo 7 es falso, aunque el mínimo se
   hubiera elevado.
6. **Regla 5.ª y prelación con la regla 4.ª.** En los períodos de alta de oficio «la base de
   cotización mensual aplicable será la base mínima del tramo 1 de la tabla general …, salvo que, en
   las altas de oficio efectuadas a propuesta de la Inspección de Trabajo y Seguridad Social, esta
   hubiese fijado expresamente otra base de cotización mensual superior». La regla 3.ª excluye la
   opción de base justamente en los supuestos de las reglas 4.ª y 5.ª: cuando concurren, la base no
   se elige, y el período de la regla 5.ª se rige por ella. Se modela con `label`/`exception` y no
   con una condición negativa (`AGENTS.md` §1.2): la definición general es la de las reglas 1.ª a 4.ª
   y la excepción es el alta de oficio. La base que fije la Inspección llega por
   `chosen_contribution_base` —el contrato de esa entrada es doble a propósito, porque la regla 5.ª
   solo admite que sea superior—; quien no tenga base fijada entrega `$0.00` y entonces
   `Money.max` devuelve la base mínima del tramo 1, que es lo que la regla manda sin base expresa.
7. **Una sola base para todas las contingencias (art. 308.1.a)).** «La base de cotización para todas
   las contingencias y situaciones amparadas por la acción protectora de este régimen especial» es
   una sola magnitud, así que `applies_to_overtime_remuneration` de cada `SsContingencyRate` no
   discrimina nada aquí: en el RETA no hay horas extraordinarias que separar y el art. 308.1.b)
   remite los tipos a esa única base. La cuota de cada contingencia es, entonces, un producto único
   `base * (employer_rate + employee_rate)` —la misma persona paga las dos aportaciones—, que es el
   único redondeo de esa contingencia (ADR 003 §3.c.2), y `monthly_quota` es la suma de céntimos
   exactos de esos productos (ADR 003 §3.c.1). No se acota nada en `$0`: el art. 308.1.b) no
   contiene cláusula de no negatividad y la cuota conserva el signo del producto (ADR 028 §0.2). Sin
   tipos, `Money.sum` de la lista vacía es `$0.00`.
8. **Dominio del llamador.** Las tablas deben ser no vacías y de tramos consecutivos (art. 308.1,
   párrafo tercero) y el tramo 1 de la tabla general debe tener por límite inferior la base mínima
   del Régimen General (párrafo cuarto). Una tabla vacía, unos techos incoherentes con los suelos o
   un `maximum_contribution_base` menor que el mínimo aplicable son datos fuera de dominio que el
   `scope` no corrige ni sustituye por un tramo inventado (ADR 003 §4.4). La tabla vacía no tiene
   tramo que publicar y el contrato congelado no admite una salida opcional: el `scope` devuelve un
   tramo neutro —suelo, base mínima y base máxima en `$0.00`, sin techo— que no es un tramo legal y
   que el llamador tiene que distinguir mirando su propia tabla, no el resultado. La base elegida sí se
   acota: por arriba en el tope máximo del tramo y por abajo en el mínimo aplicable, en ese orden,
   para que la base mínima legal —incluida la del grupo 7 de la regla 4.ª— prevalezca siempre.

## Contrato del llamador

Entradas y salidas son las del bloque `catala-metadata` congelado por el Planner
(`docs/wave4_backlog/cotizaciones.json`, ticket `W4-SS-04`, huella
`a3ec17320af9c95ff7b013095157a2345f81f69723aaf2ecda93585e0e115ac9`), que se pega completo y sin
cambios. En una frase:

| Scope | Recibe | Publica |
| :--- | :--- | :--- |
| `SsRetaContributionBracket` | promedio mensual de rendimientos netos (W4-SS-03), las dos tablas y la base mínima del Régimen General | si rige la tabla reducida y el tramo aplicable |
| `SsRetaContributionBase` | base elegida, tramo aplicable, base mínima del grupo 7, base mínima del tramo 1 general, colectivo del art. 305.2 b), e) o k), días en alta y alta de oficio | base de cotización mensual y si el mínimo se elevó al grupo 7 |
| `SsRetaMonthlyQuota` | base de cotización y los tipos por contingencia (W4-SS-02) | cuota mensual y su desglose por contingencia |

```catala-metadata
declaration structure SsRetaBracket:
  # Art. 308.1, párrafo tercero, y 308.1.a) reglas 1.ª y 2.ª: tramo de la tabla general o reducida
  # que fija anualmente la Ley de Presupuestos Generales del Estado, con la base mínima y la base
  # máxima mensuales asignadas al tramo.
  data bracket_floor content money
  data bracket_ceiling content optional of money
  data minimum_contribution_base content money
  data maximum_contribution_base content money

declaration scope SsRetaContributionBracket:
  # Art. 308.1, párrafo tercero, y 308.1.a) reglas 1.ª y 2.ª: las dos tablas se dividen en tramos
  # consecutivos de rendimientos netos mensuales y el tramo 1 de la tabla general arranca en la base
  # mínima de cotización del Régimen General. Un promedio mensual negativo sigue siendo un
  # rendimiento computable (regla 2.ª) y cae en el primer tramo de la tabla reducida
  # (ADR 028 §3.2).
  input monthly_average_net_income content money
  input general_table_brackets content list of SsRetaBracket
  input reduced_table_brackets content list of SsRetaBracket
  input general_regime_minimum_contribution_base content money
  output reduced_table_applies content boolean
  output applicable_bracket content SsRetaBracket

declaration scope SsRetaContributionBase:
  # Art. 308.1.a) reglas 1.ª a 5.ª: base de cotización mensual elegida dentro de la base mínima y la
  # base máxima de su tramo, con la base mínima del grupo 7 del Régimen General para las letras b),
  # e) y k) del art. 305.2 y la base mínima del tramo 1 en las altas de oficio. En los períodos
  # de la regla 5.ª la base elegida no opera —la regla 3.ª excluye la opción—:
  # `chosen_contribution_base` lleva ahí la base que la Inspección de Trabajo y Seguridad Social
  # haya fijado expresamente, que el precepto exige superior, y sin ella la base es la mínima
  # del tramo 1 (ADR 028 §3.1).
  input chosen_contribution_base content money
  input applicable_bracket content SsRetaBracket
  input general_regime_group_7_minimum_base content money
  input first_general_table_bracket_minimum_base content money
  input autonomous_worker_under_article_305_2_b_e_or_k content boolean
  input days_registered_in_special_regime content integer
  input ex_officio_registration content boolean
  internal minimum_contribution_base content money
  internal maximum_contribution_base content money
  output contribution_base content money
  output minimum_base_raised_to_group_7 content boolean

declaration scope SsRetaMonthlyQuota:
  # Art. 308.1.b): cuota mensual obtenida aplicando a la base de cotización los tipos que la Ley de
  # Presupuestos Generales del Estado fija para las contingencias comunes y profesionales, la
  # protección por cese de actividad y la formación profesional.
  input contribution_base content money
  input contingency_rates content list of Ss_contribution_quota.SsContingencyRate
  output monthly_quota content money
  output monthly_quota_by_contingency content list of money
```

## Artículo 308.1, párrafos tercero y cuarto, y regla 2.ª del apartado a). Las dos tablas y el tramo.

En este sentido, la Ley de Presupuestos Generales del Estado establecerá anualmente una tabla general y una tabla reducida de bases de cotización para este régimen especial. Ambas tablas se dividirán en tramos consecutivos de importes de rendimientos netos mensuales. A cada uno de dichos tramos de rendimientos netos se asignará una base de cotización mínima mensual y una base de cotización máxima mensual.

En el caso de la tabla general de rendimientos, el tramo 1 tendrá como límite inferior de rendimientos el importe de la base mínima de cotización establecida para el Régimen General de la Seguridad Social.

a) La base de cotización para todas las contingencias y situaciones amparadas por la acción protectora de este régimen especial se determinará durante cada año natural conforme a las siguientes reglas, así como a las demás condiciones que se determinen reglamentariamente:

2.ª Cuando prevean que el promedio mensual de sus rendimientos netos anuales pueda quedar por debajo del importe de aquellos que determinen la base mínima del tramo 1 de la tabla general establecida para cada ejercicio en este régimen especial, las personas trabajadoras por cuenta propia o autónomas deberán elegir una base de cotización mensual inferior a aquella, dentro de la tabla reducida de bases que se determinará al efecto, anualmente en la Ley de Presupuestos Generales del Estado.

```catala
scope SsRetaContributionBracket:
  # Entradas del llamador: el promedio mensual del rendimiento neto computable (lo publica
  # `W4-SS-03`), las dos tablas del ejercicio y la base mínima de cotización del Régimen General.
  # Ninguna de las tres está en `sources/` (nota 1): sin ellas no hay tramo y no hay cuota.

  # Art. 308.1, párrafo cuarto, y regla 2.ª: la tabla reducida es la de quien prevé quedar «por
  # debajo del importe de aquellos que determinen la base mínima del tramo 1 de la tabla general»,
  # y ese importe es «la base mínima de cotización establecida para el Régimen General». En el
  # importe exacto se está en el tramo 1 de la tabla general (nota 2): la comparación es estricta.
  definition reduced_table_applies equals
    monthly_average_net_income < general_regime_minimum_contribution_base

  # Reglas 1.ª y 2.ª: las dos tablas son alternativas entre sí, no una jerarquía de tramos. La que
  # rige la decide `reduced_table_applies`.
  #
  # Art. 308.1, párrafo tercero: «tramos consecutivos» de rendimientos netos mensuales. El tramo se
  # elige por el techo y no por el suelo: en una tabla de tramos consecutivos el importe exacto del
  # límite pertenece al tramo inferior (ADR 003 §1.2 y ADR 028 §3.2), así que el índice es uno más
  # el número de techos que quedan por debajo del promedio. Contar techos —y no suelos— resuelve el
  # céntimo del límite: 1.500,00 con techo 1.500,00 en el tramo 1 se queda en el tramo 1 y solo
  # 1.500,01 pasa al tramo 2 (nota 3). El último tramo puede venir sin techo y entonces no suma,
  # que es lo que hace falta para que la tabla abierta por arriba recoja cualquier importe. Con un
  # promedio nulo o negativo ningún techo queda por debajo y el índice es 1, el tramo de menor
  # rendimiento (nota 4).
  #
  # La tabla vacía no es un supuesto del precepto (nota 8) y el contrato congelado no tiene salida
  # opcional: en ese caso se publica el tramo neutro —suelo, base mínima y base máxima en `$0.00` y
  # sin techo— en lugar de un tramo inventado, y el llamador que necesite distinguirlo mira su propia
  # tabla. Ningún otro caso llega a `Absent`: el índice es al menos 1 y una tabla no vacía tiene ese
  # tramo.
  definition applicable_bracket equals
    let table equals
      (if reduced_table_applies then reduced_table_brackets else general_table_brackets)
    in
    let brackets_below_income equals
      Integer.sum of (map each bracket among table to
        (match bracket.bracket_ceiling with pattern
         -- Absent: 0
         -- Present content ceiling: (if ceiling < monthly_average_net_income then 1 else 0)))
    in
    let bracket_index equals brackets_below_income + 1 in
    let selected_bracket equals
      List.nth_element of table, bracket_index
    in
    match selected_bracket with pattern
    -- Present content bracket: bracket
    -- Absent: SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $0.00 -- maximum_contribution_base: $0.00 }
```

## Artículo 308.1.a), reglas 1.ª a 6.ª. Base de cotización mensual.

1.ª Las personas trabajadoras por cuenta propia o autónomas deberán elegir la base de cotización mensual que corresponda en función de su previsión del promedio mensual de sus rendimientos netos anuales dentro de la tabla general de bases fijada en la respectiva Ley de Presupuestos Generales del Estado.

3.ª Las personas trabajadoras por cuenta propia o autónomas deberán cambiar su base de cotización, en los términos que se determinen reglamentariamente, a fin de ajustar su cotización anual a las previsiones que vayan teniendo de sus rendimientos netos anuales, pudiendo optar a tal efecto por cualquiera de las bases de cotización comprendidas en las tablas a que se refieren las reglas 1.ª y 2.ª, excepto en los supuestos a que se refieren las reglas 4.ª y 5.ª

4.ª Los familiares de las personas trabajadoras por cuenta propia o autónomas incluidas en este régimen especial al amparo de lo establecido en el artículo 305.2.k), así como las personas trabajadoras por cuenta propia o autónomas incluidas en este régimen especial al amparo de lo establecido en las letras b) y e) del artículo 305.2 de esta ley no podrán elegir una base de cotización mensual inferior a aquella que determine la correspondiente Ley de Presupuestos Generales del Estado como base de cotización mínima para contingencias comunes para los trabajadores incluidos en el Régimen General de la Seguridad Social del grupo de cotización 7. A tal efecto, en el procedimiento de regularización a que se refiere el apartado c) del presente artículo, la base de cotización definitiva no podrá ser inferior a dicha base mínima.

Para la aplicación de esta base de cotización mínima bastará con haber figurado noventa días en alta en este régimen especial, en cualquiera de los supuestos contemplados en las referidas letras, durante el período a regularizar al que se refiere la letra c).

5.ª En los supuestos de alta de oficio en este régimen especial, durante el período comprendido entre la fecha del alta y el último día del mes natural inmediatamente anterior a la fecha de efectos del alta, así como durante el período comprendido entre el inicio de la actividad por cuenta propia y el mes en el que se solicite el alta, de formularse esta solicitud a partir del mes siguiente al del inicio de la actividad, la base de cotización mensual aplicable será la base mínima del tramo 1 de la tabla general a que se refiere la regla 1.ª, establecida en cada ejercicio, salvo que, en las altas de oficio efectuadas a propuesta de la Inspección de Trabajo y Seguridad Social, esta hubiese fijado expresamente otra base de cotización mensual superior. En los períodos indicados no resultará de aplicación el procedimiento de regularización a que se refiere el párrafo c) de este apartado 1.

6.ª Las bases de cotización mensuales elegidas dentro de cada año conforme a lo indicado en las reglas 1.ª a 5.ª tendrán carácter provisional, hasta que se proceda a su regularización en los términos del párrafo c).

```catala
scope SsRetaContributionBase:
  # Entradas del llamador: la base elegida, el tramo aplicable que publica el scope anterior, las
  # dos bases mínimas (grupo 7 del Régimen General y tramo 1 de la tabla general), el colectivo del
  # art. 305.2 b), e) o k), los días en alta y si el período es de alta de oficio. Las cuantías no
  # están en `sources/` (nota 1).

  # Regla 4.ª, párrafos primero y segundo: «bastará con haber figurado noventa días en alta» —con
  # 90 días la base mínima del grupo 7 ya se aplica y con 89 no (nota 5)— y la base mínima del grupo
  # 7 es un suelo de la base elegida, no una sustitución de la base mínima del tramo: `Money.max` de
  # las dos conserva el suelo del tramo cuando ya es superior y no rebaja ninguna base legal. La
  # condición de colectivo la declara el llamador; el precepto no la deduce de ningún otro hecho del
  # caso. El predicado se escribe aquí y no se lee de `minimum_base_raised_to_group_7` porque ese
  # booleano publica la elevación **efectiva** —que depende de la base ya calculada— y usarlo aquí
  # cerraría un ciclo de definiciones.
  definition minimum_contribution_base equals
    if autonomous_worker_under_article_305_2_b_e_or_k
       and (days_registered_in_special_regime >= 90) then
      Money.max of applicable_bracket.minimum_contribution_base, general_regime_group_7_minimum_base
    else applicable_bracket.minimum_contribution_base

  # Reglas 1.ª a 3.ª: el tope máximo de la base es el del tramo. Ni la regla 4.ª ni la regla 5.ª lo
  # elevan: la primera es un mínimo y la segunda sustituye la base en su período.
  definition maximum_contribution_base equals
    applicable_bracket.maximum_contribution_base

  # Reglas 1.ª a 4.ª: la base elegida se acota por arriba en el tope máximo del tramo y por abajo en
  # el mínimo aplicable, en ese orden, de modo que el mínimo legal —incluido el del grupo 7 de la
  # regla 4.ª— prevalece sobre una base elegida por debajo y sobre un tope máximo incoherente con
  # ese mínimo (nota 8). `Money.min` y `Money.max` no redondean: son comparaciones de céntimos
  # (ADR 003 §3.b).
  label elected_base_within_bracket_limits_rules_1_to_4
  definition contribution_base equals
    let capped_base equals Money.min of chosen_contribution_base, maximum_contribution_base in
    Money.max of capped_base, minimum_contribution_base

  # Regla 5.ª: en el período de alta de oficio la base elegida no opera —la regla 3.ª excluye la
  # opción— y la aplicable es la base mínima del tramo 1 de la tabla general, «salvo que … la
  # Inspección … hubiese fijado expresamente otra base de cotización mensual superior». La
  # excepción va encadenada a la regla general con `label`/`exception` y no con una condición
  # negativa (AGENTS.md §1.2). `Money.max` implementa el «superior» del precepto: una base de la
  # Inspección que no supere la mínima del tramo 1 no puede rebajarla, y un llamador sin base
  # fijada entrega `$0.00` y recibe la mínima del tramo 1 (nota 6).
  exception elected_base_within_bracket_limits_rules_1_to_4
  definition contribution_base
  under condition ex_officio_registration
  consequence equals
    Money.max of first_general_table_bracket_minimum_base, chosen_contribution_base

  # Regla 4.ª con ADR 028 §3.4: el booleano publica la elevación **efectiva** del mínimo, no la
  # simple concurrencia del supuesto. Es verdadero cuando concurren las letras b), e) o k) del
  # art. 305.2, hay noventa días o más en alta, la base mínima del grupo 7 supera la del tramo y la
  # base resultante es precisamente la del grupo 7 —es decir, cuando el mínimo del grupo 7 es el que
  # ha operado—; con una base elegida ya por encima del grupo 7 vale falso, y también en los
  # períodos de la regla 5.ª salvo que la base de la Inspección coincida con el mínimo del grupo 7,
  # en cuyo caso el valor coincide y el booleano no añade nada.
  definition minimum_base_raised_to_group_7 equals
    autonomous_worker_under_article_305_2_b_e_or_k
    and (days_registered_in_special_regime >= 90)
    and (general_regime_group_7_minimum_base > applicable_bracket.minimum_contribution_base)
    and (contribution_base = general_regime_group_7_minimum_base)
```

## Artículo 308.1.b). Cuota mensual.

b) La cotización mensual en este régimen especial se obtendrá mediante la aplicación, a la base de cotización determinada conforme al párrafo a), de los tipos de cotización que la Ley de Presupuestos Generales del Estado establezca cada año para financiar las contingencias comunes y profesionales de la Seguridad Social, la protección por cese de actividad y la formación profesional de las personas trabajadoras por cuenta propia o autónomas incluidas en el mismo.

```catala
scope SsRetaMonthlyQuota:
  # Entradas del llamador: la base de cotización que publica el scope anterior y los tipos por
  # contingencia. Los tipos no están en `sources/` (nota 1) y llegan como fracción en `[0, 1]` por
  # contingencia (ADR 003 §3.e.2), con la forma que ya usa `W4-SS-02`.

  # Art. 308.1.b) con el art. 308.1.a): una sola base para todas las contingencias y situaciones
  # amparadas por la acción protectora del régimen, así que el tipo de cada contingencia se aplica
  # a esa misma base. La cuota de cada contingencia es un producto único
  # `base * (employer_rate + employee_rate)` —la misma persona paga las dos aportaciones, y sumar
  # los dos tipos antes de multiplicar deja el redondeo en uno solo (ADR 003 §3.c.2)—; el producto
  # conserva el signo y no se acota en `$0` (ADR 028 §0.2 y nota 7). Sin tipos, la lista vacía da
  # `[]` y la cuota `$0.00`.
  definition monthly_quota_by_contingency equals
    map each rate among contingency_rates to
      (contribution_base * (rate.employer_rate + rate.employee_rate))

  # Art. 308.1.b): la cuota mensual del régimen es la suma de las cuotas de sus contingencias, que
  # ya son importes al céntimo; la suma de céntimos exactos no vuelve a redondear (ADR 003 §3.c.1).
  definition monthly_quota equals
    Money.sum of monthly_quota_by_contingency
```
