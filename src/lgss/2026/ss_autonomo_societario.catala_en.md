> Module Ss_autonomo_societario

# W4-SS-07 — Autónomo societario: control efectivo, rendimientos computables y base mínima del grupo 7

_Texto legal copiado literalmente de `sources/lgss_8_2015/2026/BOE-A-2015-11724.md` (BOE-A-2015-11724, commit 0ad8e3af910bb20bcf78c74380661288b1ebd12b) [LGSS_8_2015]. Los párrafos legales se transcriben sin retoque; las notas de modelado van en cursiva y no forman parte del texto del BOE._

_Alcance: el encuadramiento del socio de sociedad de capital en el Régimen Especial de los Trabajadores por Cuenta Propia o Autónomos (art. 305.2.b), el cómputo de sus rendimientos (art. 308.1.c) regla 1.ª, párrafo quinto) y la base mínima del grupo 7 que le cierra la base de cotización (art. 308.1.a) regla 4.ª, que nombra las letras b) y e) del art. 305.2). El art. 305.2.e) se transcribe y no genera scope propio: su control es la misma comparación del art. 305.2.b) (ADR 016 §8)._

## Interfaz congelada por el Planner

_La `catala-metadata` congelada del ticket (`docs/wave4_backlog/cotizaciones.json`, huella `6c0a0b70dde670a839852f43b625376052b537e7548eb6f6dfa36cacc5ab9645`), completa y sin cambios._

```catala-metadata
declaration scope SsCorporateAutonomoControlTest:
  # Art. 305.2.b): inclusión en el régimen especial de quien ejerce funciones de dirección y
  # gerencia o presta otros servicios a una sociedad de capital con control efectivo, directo o
  # indirecto. La mitad del capital opera «en todo caso» y no es presunción; las presunciones
  # 1.º a 3.º (la mitad distribuida entre convivientes y parientes, la tercera parte y la cuarta
  # parte con funciones de dirección y gerencia) son «salvo prueba en contrario», de modo que su
  # hecho negativo entra como `presumptions_rebutted`. Fuera de ellas la Administración puede
  # demostrar el control por cualquier medio de prueba.
  # Premisa del llamador: socio que presta servicios o ejerce dirección/gerencia a título
  # lucrativo, habitual, personal y directo conforme al art. 305.2.b). Este scope no
  # clasifica sujetos fuera de ese supuesto (ADR 036).
  # La tercera parte se compara exactamente: capital_share * 3.0 >= 100%, sin truncar.
  input capital_share content decimal
  input performs_direction_and_management_functions content boolean
  input family_holds_at_least_half_of_the_capital content boolean
  input presumptions_rebutted content boolean
  input administration_proves_effective_control content boolean
  output compulsorily_included_in_reta content boolean

declaration scope SsCorporateAutonomoComputableIncome:
  # Art. 308.1.c) regla 1.ª, párrafo quinto: rendimientos íntegros derivados de la participación en
  # los fondos propios de la entidad (participación igual o superior al 33 por ciento del capital
  # social o, con la condición de administrador, igual o superior al 25 por ciento) y rendimientos
  # de trabajo derivados de su actividad en la entidad. Los dos sumandos se acumulan en `money`
  # con su signo: el precepto computa «rendimientos íntegros» y no acota el resultado en `$0`.
  input capital_share content decimal
  input is_director content boolean
  input equity_profit_distributions content money
  input work_income_from_the_entity content money
  internal participation_threshold_met content boolean
  output computable_income content money

declaration enumeration SsDefinitiveBaseStatus:
  # Art. 308.1.a) regla 4.ª: estado de la base definitiva. Separa la cuantía determinada de los
  # datos fuera de dominio del llamador (ADR 003 §4.4), que no se acotan ni se publican como
  # cuantía (ADR 052): una base elegida negativa (`ChosenBaseOutOfDomain`), unos días en alta
  # negativos (`DaysOutOfDomain`) y una base mínima del grupo 7 no positiva cuando el requisito de
  # noventa días la hace aplicable (`Group7MinimumOutOfDomain`) dejan las cuantías en `Absent`.
  # `Group7MinimumNotApplicableInsufficientDays` es el único estado sin cota en el que la base
  # elegida sí se determina, porque con menos de noventa días el precepto no aplica cota alguna y
  # no hay mínimo legal que publicar. El estado no certifica que la base elegida pertenezca al
  # tramo de cotización: eso lo acredita el llamador y lo exige el consumidor.
  -- BaseDeterminedWithGroup7Minimum
  -- Group7MinimumNotApplicableInsufficientDays
  -- ChosenBaseOutOfDomain
  -- DaysOutOfDomain
  -- Group7MinimumOutOfDomain

declaration scope SsCorporateAutonomoContributionFloor:
  # Art. 308.1.a) regla 4.ª: base mínima de cotización del grupo 7 del Régimen General para los
  # autónomos de las letras b) y e) del art. 305.2, con el requisito de noventa días en alta en el
  # período a regularizar. `minimum_contribution_base` es la cota aplicable y pasa a `optional`:
  # no hay cota que publicar cuando el requisito de noventa días no se cumple o cuando el dato del
  # llamador está fuera de dominio, y entonces no se publica un `$0.00` que se leería como mínimo
  # legal (ADR 052).
  input general_regime_group_7_minimum_base content money
  input days_registered_in_special_regime content integer
  input chosen_contribution_base content money
  internal days_out_of_domain content boolean
  internal group_7_minimum_applicable content boolean
  internal group_7_minimum_out_of_domain content boolean
  output minimum_contribution_base content optional of money
  output definitive_base_status content SsDefinitiveBaseStatus
  output definitive_base content optional of money
```

## 1. Control efectivo del socio de sociedad de capital (`SsCorporateAutonomoControlTest`)

###### Artículo 305. Extensión.

1\. Estarán obligatoriamente incluidas en el campo de aplicación del Régimen Especial de la Seguridad Social de los Trabajadores por Cuenta Propia o Autónomos las personas físicas mayores de dieciocho años que realicen de forma habitual, personal, directa, por cuenta propia y fuera del ámbito de dirección y organización de otra persona, una actividad económica o profesional a título lucrativo, den o no ocupación a trabajadores por cuenta ajena, en los términos y condiciones que se determinen en esta ley y en sus normas de aplicación y desarrollo.

2\. A los efectos de esta ley se declaran expresamente comprendidos en este régimen especial:

a) Los trabajadores incluidos en el Sistema Especial para Trabajadores por Cuenta Propia Agrarios*.*

b) Quienes ejerzan las funciones de dirección y gerencia que conlleva el desempeño del cargo de consejero o administrador, o presten otros servicios para una sociedad de capital, a título lucrativo y de forma habitual, personal y directa, siempre que posean el control efectivo, directo o indirecto, de aquella. Se entenderá, en todo caso, que se produce tal circunstancia, cuando las acciones o participaciones del trabajador supongan, al menos, la mitad del capital social.

Se presumirá, salvo prueba en contrario, que el trabajador posee el control efectivo de la sociedad cuando concurra alguna de las siguientes circunstancias:

1.º Que, al menos, la mitad del capital de la sociedad para la que preste sus servicios esté distribuido entre socios con los que conviva y a quienes se encuentre unido por vínculo conyugal o de parentesco por consanguinidad, afinidad o adopción, hasta el segundo grado.

2.º Que su participación en el capital social sea igual o superior a la tercera parte del mismo.

3.º Que su participación en el capital social sea igual o superior a la cuarta parte del mismo, si tiene atribuidas funciones de dirección y gerencia de la sociedad.

En los supuestos en que no concurran las circunstancias anteriores, la Administración podrá demostrar, por cualquier medio de prueba, que el trabajador dispone del control efectivo de la sociedad.

c) Los socios industriales de sociedades regulares colectivas y de sociedades comanditarias a los que se refiere el artículo 1.2.a) de la Ley 20/2007, de 11 de julio, del Estatuto del trabajo autónomo.

d) Los comuneros de las comunidades de bienes y los socios de sociedades civiles irregulares, salvo que su actividad se limite a la mera administración de los bienes puestos en común, a los que se refiere el artículo 1.2.b) de la Ley 20/2007, de 11 de julio.

e) Los socios trabajadores de las sociedades laborales cuando su participación en el capital social junto con la de su cónyuge y parientes por consanguinidad, afinidad o adopción hasta el segundo grado con los que convivan alcance, al menos, el 50 por ciento, salvo que acrediten que el ejercicio del control efectivo de la sociedad requiere el concurso de personas ajenas a las relaciones familiares.

f) Los trabajadores autónomos económicamente dependientes a los que se refiere la Ley 20/2007, de 11 de julio.

_El art. 305.2.b) declara comprendidos en el régimen especial a quienes prestan servicios a una sociedad de capital «siempre que posean el control efectivo, directo o indirecto, de aquella», y resuelve el control con cuatro reglas encadenadas por el texto: el párrafo segundo lo entiende producido «en todo caso» con al menos la mitad del capital; el párrafo tercero lo presume «salvo prueba en contrario» con la mitad del capital distribuido entre socios convivientes unidos por vínculo conyugal o de parentesco hasta el segundo grado (1.º), con la tercera parte (2.º) o con la cuarta parte cuando se tienen atribuidas funciones de dirección y gerencia (3.º); y el párrafo final deja a la Administración la prueba por cualquier medio._

_Cada regla es una causa distinta del mismo resultado —estar comprendido en el régimen—, de modo que se transcriben como una disyunción y no como excepciones encadenadas: `label` y `exception` están para los supuestos con consecuencias distintas (AGENTS.md §1.2), y aquí no las hay. La tercera parte se compara con la fracción exacta: el precepto no escribe ningún porcentaje («su participación en el capital social sea igual o superior a la tercera parte del mismo», `:5571`) y una fracción de tres no tiene expansión decimal finita, así que se multiplica por 3 en `decimal` —`capital_share * 3.0 >= 100%`— y el umbral no se desplaza ni un dígito; un literal `33.33%` sería una truncación del umbral hacia abajo y el 33 por ciento del art. 308.1.c) es otro número, que se modela en la sección 2 (ADR 036 §1.1)._

_La mitad del capital (50 %) opera «en todo caso» y **no** es una presunción: no la alcanza la prueba en contrario. Las presunciones 1.º a 3.º son *iuris tantum* —«se presumirá, salvo prueba en contrario» (`:5567`)—, de modo que su hecho negativo entra como `presumptions_rebutted` y las deja sin efecto; y el párrafo final permite a la Administración probar el control «en los supuestos en que no concurran las circunstancias anteriores», que es lo que publica `administration_proves_effective_control` (ADR 036 §1.3). Un socio con la mitad del capital sigue comprendido aunque la presunción esté destruida; uno con la tercera parte o con la cuarta parte y funciones, no._

_El párrafo primero no comprende a cualquier socio: exige «quienes ejerzan las funciones de dirección y gerencia [...] o presten otros servicios para una sociedad de capital, a título lucrativo y de forma habitual, personal y directa» (`:5565`). Ese hecho es **precondición del llamador** (ADR 003 §4.4), como la mayoría de edad del art. 305.1: el `scope` publica la conclusión supuesta esa premisa y no clasifica sujetos fuera de ella (ADR 036 §1.4)._

```catala
scope SsCorporateAutonomoControlTest:
  # Contrato del llamador (ADR 003 §4.2 y §4.4):
  # -- capital_share: fracción en [0, 1] del capital social que el trabajador posee a la
  #    fecha de devengo del Impuesto sobre Sociedades (art. 305.2.b), párrafo segundo y
  #    presunciones 1.º a 3.º). Un porcentaje en escala 0-100 es un dato fuera de dominio:
  #    el contrato se documenta y no se corrige.
  # -- performs_direction_and_management_functions: hecho de que el trabajador tenga
  #    atribuidas funciones de dirección y gerencia de la sociedad (presunción 3.º).
  # -- family_holds_at_least_half_of_the_capital: hecho de la presunción 1.º, «al menos, la
  #    mitad del capital de la sociedad [...] esté distribuido entre socios con los que
  #    conviva y a quienes se encuentre unido por vínculo conyugal o de parentesco por
  #    consanguinidad, afinidad o adopción, hasta el segundo grado».
  # -- presumptions_rebutted: hecho negativo de las presunciones 1.º a 3.º, «salvo prueba en
  #    contrario» (art. 305.2.b), párrafo tercero). Destruye esas tres presunciones y no la
  #    mitad del capital, que el párrafo segundo declara «en todo caso»; con la Administración
  #    probando el control —párrafo final— el socio vuelve a estar comprendido.
  # -- administration_proves_effective_control: hecho del párrafo final, «la Administración
  #    podrá demostrar, por cualquier medio de prueba»; la prueba no es calculable.
  #
  # Precondición del llamador (ADR 003 §4.4 y ADR 036 §1.4): el socio ejerce funciones de
  # dirección y gerencia o presta otros servicios a la sociedad «a título lucrativo y de forma
  # habitual, personal y directa» (art. 305.2.b), párrafo primero). Este scope publica la
  # conclusión supuesta esa premisa y no clasifica a quien queda fuera de ella.

  # Art. 305.2.b): el párrafo segundo entiende producido el control «en todo caso» con al
  # menos la mitad del capital; el párrafo tercero presume las presunciones 1.º a 3.º «salvo
  # prueba en contrario», que es `presumptions_rebutted`; el párrafo final deja a la
  # Administración la prueba por cualquier medio. La tercera parte de la presunción 2.º
  # —«igual o superior a la tercera parte del mismo» (:5571)— se compara sin truncar:
  # capital_share * 3.0 >= 100% (ADR 036 §1.1).
  label half_of_capital_art_305_2_b
  definition compulsorily_included_in_reta equals
    capital_share >= 50%
    or (not presumptions_rebutted
      and (family_holds_at_least_half_of_the_capital
        or capital_share * 3.0 >= 100%
        or (capital_share >= 25% and performs_direction_and_management_functions)))
    or administration_proves_effective_control
```

## 2. Rendimientos computables del socio (`SsCorporateAutonomoComputableIncome`)

### Artículo 308.1.c) regla 1.ª, párrafo quinto.

En el caso de los trabajadores por cuenta propia o autónomos a los que se refiere el artículo 305.2.b), se computarán en los términos que se determinen reglamentariamente, la totalidad de los rendimientos íntegros, dinerarios o en especie, derivados de la participación en los fondos propios de aquellas entidades en las que reúna, en la fecha de devengo del Impuesto sobre Sociedades, una participación igual o superior al 33 % del capital social o teniendo la condición de administrador, una participación igual o superior al 25%, así como la totalidad de los rendimientos de trabajo derivados de su actividad en dichas entidades.

_El párrafo quinto tiene dos umbrales propios, el 33 por ciento del capital social y el 25 por ciento con la condición de administrador, y los dos son distintos de los del art. 305.2.b) (la mitad, la tercera parte y la cuarta parte): el ADR 016 §8 prohíbe unificarlos, y el 33 por ciento no es la tercera parte. La condición de administrador es un hecho del llamador (`is_director`) que el precepto nombra como alternativa del umbral, no una excepción._

_La participación se compara en `decimal` sobre la fracción del capital (ADR 003 §3.a): un producto por un porcentaje en `money` desplazaría el umbral un céntimo. El precepto computa «la totalidad de los rendimientos íntegros» y no contiene cláusula de no negatividad: los dos sumandos se acumulan **con su signo** y el suelo `$0` no recae sobre ninguno de ellos (ADR 003 §4.1 y ADR 036 §1.5). Un rendimiento negativo de la participación existe —la entidad puede repartir con cargo a reservas o devolver aportaciones— y acotarlo no sería acotar el resultado, sino cambiar la operación que el texto manda hacer con esa cifra._

_La cláusula «en dichas entidades» alcanza a los dos sumandos: los rendimientos de trabajo que el precepto computa son los derivados de la actividad en las entidades en las que se reúne el umbral de participación, de modo que `participation_threshold_met` cierra el cómputo entero. La duda 1 del cierre deja constancia de la lectura alternativa._

```catala
scope SsCorporateAutonomoComputableIncome:
  # Contrato del llamador (ADR 003 §4.2 y §4.4):
  # -- capital_share: fracción en [0, 1] del capital social en la fecha de devengo del
  #    Impuesto sobre Sociedades (art. 308.1.c) regla 1.ª, párrafo quinto).
  # -- is_director: hecho de tener la condición de administrador de la entidad.
  # -- equity_profit_distributions: rendimientos íntegros derivados de la participación en
  #    los fondos propios de la entidad, que el llamador entrega ya determinados por las
  #    normas del IRPF (art. 308.1.c) regla 1.ª, párrafo primero).
  # -- work_income_from_the_entity: rendimientos de trabajo derivados de su actividad en la
  #    entidad (art. 308.1.c) regla 1.ª, párrafo quinto).

  # Art. 308.1.c) regla 1.ª, párrafo quinto: «aquellas entidades en las que reúna, en la
  # fecha de devengo del Impuesto sobre Sociedades, una participación igual o superior al
  # 33 % del capital social o teniendo la condición de administrador, una participación
  # igual o superior al 25%».
  label participation_threshold_art_308_1_c
  definition participation_threshold_met equals
    capital_share >= 33%
    or (is_director and capital_share >= 25%)

  # Art. 308.1.c) regla 1.ª, párrafo quinto (:5663): «se computarán [...] la totalidad de
  # los rendimientos íntegros [...] derivados de la participación en los fondos propios de
  # aquellas entidades [...] así como la totalidad de los rendimientos de trabajo derivados
  # de su actividad en dichas entidades». Es una suma algebraica: cada sumando conserva su
  # signo y no hay suelo `$0` por sumando (ADR 036 §1.5).
  label computable_income_art_308_1_c
  definition computable_income equals
    if participation_threshold_met then
      equity_profit_distributions + work_income_from_the_entity
    else $0
```

## 3. Base mínima de cotización del grupo 7 (`SsCorporateAutonomoContributionFloor`)

### Artículo 308.1.a) regla 4.ª.

4.ª Los familiares de las personas trabajadoras por cuenta propia o autónomas incluidas en este régimen especial al amparo de lo establecido en el artículo 305.2.k), así como las personas trabajadoras por cuenta propia o autónomas incluidas en este régimen especial al amparo de lo establecido en las letras b) y e) del artículo 305.2 de esta ley no podrán elegir una base de cotización mensual inferior a aquella que determine la correspondiente Ley de Presupuestos Generales del Estado como base de cotización mínima para contingencias comunes para los trabajadores incluidos en el Régimen General de la Seguridad Social del grupo de cotización 7. A tal efecto, en el procedimiento de regularización a que se refiere el apartado c) del presente artículo, la base de cotización definitiva no podrá ser inferior a dicha base mínima.

Para la aplicación de esta base de cotización mínima bastará con haber figurado noventa días en alta en este régimen especial, en cualquiera de los supuestos contemplados en las referidas letras, durante el período a regularizar al que se refiere la letra c).

_La regla 4.ª nombra las letras b) y e) del art. 305.2 y remite la base mínima a la Ley de Presupuestos Generales del Estado: es un dato que el llamador entrega ya resuelto y el módulo no lo deriva del salario mínimo interprofesional (ADR 016 §9)._

_El requisito de los noventa días es de aplicación, no de cómputo: sin los noventa días en alta en el período a regularizar no hay base mínima del grupo 7 que aplicar, de modo que la base definitiva se queda en la elegida y el estado lo declara (`Group7MinimumNotApplicableInsufficientDays`). No se publica una «base mínima de cero euros»: `minimum_contribution_base` es `optional` y queda `Absent`, porque un `$0.00` en esa salida se leería como un mínimo legal (ADR 052, que enmienda ADR 036 §1.6). La base que se publica ya elevada evita que el llamador de `W4-SS-04` repita el umbral._

_El `Money.max of $0` sobre `general_regime_group_7_minimum_base` **se retira** (ADR 052). La base mínima del grupo 7 la fija la Ley de Presupuestos y nunca es negativa, así que un valor no positivo solo puede ser un dato fuera de dominio del llamador; acotarlo en `$0` convertía ese dato en «sin cota» y publicaba la base elegida como si el requisito de los noventa días no se hubiera cumplido. Ahora, cuando el requisito se cumple y la cota no es una base mínima legal, el estado es `Group7MinimumOutOfDomain` y las dos cuantías quedan `Absent`. Sigue sin ser un suelo de sumando como el que el art. 308.1.c) no manda (ADR 036 §1.5)._

_Contrato de la base elegida (ADR 046 y ADR 052). `chosen_contribution_base` es la base de cotización
mensual que el trabajador elige dentro de su tramo. Una base de cotización negativa no es una base: es
un dato fuera de dominio del llamador (ADR 003 §4.4) y el módulo no lo convierte en una cuantía. Por
eso `definitive_base_status` distingue la invalidez de la cuantía y `definitive_base` es `optional`:
con `ChosenBaseOutOfDomain` no hay importe que consumir, ni el `$0.00` que nadie eligió ni la base
mínima del grupo 7. Elevar una base negativa a la cota del grupo 7 sería publicar una cotización
válida a partir de un dato inválido, que es el defecto que el art. 308.1.a) regla 4.ª no manda: la
regla presupone una base elegida dentro de su tramo. Cuando la base elegida es válida, `definitive_base`
se publica con su cuantía; el máximo de las dos magnitudes es lo que manda «la base de cotización
definitiva no podrá ser inferior a dicha base mínima»._

_El tramo no se certifica aquí (ADR 052). El módulo no recibe ni el máximo del tramo de cotización ni
un hecho de pertenencia, así que no puede afirmar que la base elegida esté dentro del rango legal: la
pertenencia al tramo la acredita el llamador y el consumidor tiene que exigirla. Sin esa acreditación
la base no es determinable para el consumidor, aunque el módulo haya podido aplicar la cota del grupo
7, porque la regla 4.ª solo fija el suelo del tramo y no su techo. Inventar aquí el rango máximo sería
cobertura que el texto no da (ADR 003 §1.2.6)._

_Los días en alta negativos son un dato fuera de dominio (`DaysOutOfDomain`), no un requisito
incumplido: el precepto cuenta días en alta y una cifra negativa no es un cómputo. Con `0` a `89` días
el requisito simplemente no se cumple y la cota no aplica, que es el estado
`Group7MinimumNotApplicableInsufficientDays`._

```catala
scope SsCorporateAutonomoContributionFloor:
  # Contrato del llamador (ADR 003 §4.2 y §4.4):
  # -- general_regime_group_7_minimum_base: base de cotización mínima para contingencias
  #    comunes del grupo de cotización 7 del Régimen General, la que determine la Ley de
  #    Presupuestos Generales del Estado (art. 308.1.a) regla 4.ª).
  # -- days_registered_in_special_regime: días en alta en el régimen especial durante el
  #    período a regularizar del art. 308.1.c), «en cualquiera de los supuestos contemplados
  #    en las referidas letras» b) y e) del art. 305.2.
  # -- chosen_contribution_base: base de cotización mensual elegida por el trabajador dentro
  #    del tramo, antes de la cota del grupo 7 (art. 308.1.a) reglas 1.ª y 2.ª). Un importe
  #    negativo es un dato fuera de dominio del llamador (ADR 003 §4.4): no es una base, no se
  #    corrige y no se eleva a la cota, porque el módulo no fabrica una cotización válida a
  #    partir de un dato inválido (ADR 046).

  # Art. 308.1.a) regla 4.ª: «Para la aplicación de esta base de cotización mínima bastará
  # con haber figurado noventa días en alta en este régimen especial [...] durante el
  # período a regularizar». Los días negativos son un dato fuera de dominio y no un
  # requisito incumplido (ADR 052).
  label ninety_days_requirement_art_308_1_a_4
  definition days_out_of_domain equals days_registered_in_special_regime < 0

  definition group_7_minimum_applicable equals days_registered_in_special_regime >= 90

  definition group_7_minimum_out_of_domain equals
    group_7_minimum_applicable and general_regime_group_7_minimum_base <= $0

  # La cota aplicable solo se publica cuando existe: con menos de noventa días el precepto no
  # aplica cota alguna y con un dato fuera de dominio no hay base mínima legal que publicar, así
  # que la salida queda `Absent` en vez de un `$0.00` que se leería como mínimo (ADR 052).
  definition minimum_contribution_base equals
    if not (group_7_minimum_applicable) or group_7_minimum_out_of_domain then Absent
    else Present content general_regime_group_7_minimum_base

  # Art. 308.1.a) regla 4.ª: «no podrán elegir una base de cotización mensual inferior a
  # aquella que determine la correspondiente Ley de Presupuestos Generales del Estado como
  # base de cotización mínima [...] del grupo de cotización 7. A tal efecto [...] la base de
  # cotización definitiva no podrá ser inferior a dicha base mínima». Cada dato fuera de dominio
  # tiene su estado y no se acota (ADR 052). El orden de las ramas es el de la premisa: sin una
  # base elegida no hay nada que elevar, y sin días válidos no hay requisito que evaluar.
  label definitive_base_art_308_1_a_4
  definition definitive_base_status equals
    if days_out_of_domain then DaysOutOfDomain
    else if chosen_contribution_base < $0 then ChosenBaseOutOfDomain
    else if group_7_minimum_out_of_domain then Group7MinimumOutOfDomain
    else if group_7_minimum_applicable then BaseDeterminedWithGroup7Minimum
    else Group7MinimumNotApplicableInsufficientDays

  # La cuantía solo existe cuando los datos son del dominio y, si la cota aplica, cuando la cota es
  # a su vez una base mínima legal. Con los tres estados de invalidez no se publica ni el máximo con
  # la cota ni un `$0` de sustitución: el consumidor de `W4-SS-04` tiene que desenvolver el
  # `optional` y rechazar la entrada, no cotizar sobre ella (ADR 046 y ADR 052). Con menos de
  # noventa días no hay cota y la base definitiva es la elegida, que es lo que manda la regla 4.ª al
  # no aplicar la base mínima.
  definition definitive_base equals
    if days_out_of_domain then Absent
    else if chosen_contribution_base < $0 then Absent
    else if group_7_minimum_out_of_domain then Absent
    else if group_7_minimum_applicable then
      Present content (Money.max of chosen_contribution_base, general_regime_group_7_minimum_base)
    else Present content chosen_contribution_base
```
