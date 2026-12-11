> Module Valencia_birth_and_foster_deductions
> Using Fiscal_types

# Ley 13/1997 (Comunitat Valenciana) — Artículo 4.Uno.a). Deducciones por nacimiento, adopción, acogimiento familiar y delegación de guarda con fines de adopción

Dos deducciones de cuantía fija de la cuota íntegra autonómica valenciana que comparten la escala de
importes, 600, 750 y 900 euros según el ordinal del hijo o del menor, pero no el presupuesto de
hecho. El número 1 retribuye el nacimiento o la adopción de un hijo durante el período impositivo y
permite aplicar la deducción también en los dos ejercicios siguientes; el número 2 retribuye el
acogimiento familiar en cualquiera de sus modalidades y la delegación de guarda con fines de
adopción, prorratea la cantidad por los días de duración cuando la situación no cubre todo el
período y exige más de 183 días a las personas computadas a partir de la segunda.

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`): líneas 270 a 298 para la letra a), 812 para el párrafo
primero del apartado Cuatro y 816 a 822 para el apartado Cinco.1. Las notas de consolidación
`<small>` del artículo uno no alcanzan a la letra a) —la del apartado uno se refiere a otras
letras—, así que no hay redacción posterior que excluir.

## Artículo 4.Uno.a) — las dos deducciones de la letra

a) Por nacimiento, adopción, delegación de guarda con fines de adopción o acogimiento familiar, las siguientes deducciones:

1\) Por nacimiento o adopción durante el período impositivo por cada hijo o hija nacido o adoptado, siempre que el mismo cumpla, a su vez, los demás requisitos que den derecho a la aplicación del correspondiente mínimo por descendientes establecido por la normativa estatal reguladora del impuesto, y que la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo:

a. 600 euros si se trata del primero.

b. 750 euros si se trata del segundo.

c. 900 euros si se trata del tercero y sucesivos.

Esta deducción podrá ser aplicada también en los dos ejercicios posteriores al del nacimiento o adopción.

2\) Por acogimiento familiar en cualquiera de sus modalidades, así como por la delegación de guarda con fines de adopción, previstas en los artículos 127 y 149 de la Ley 26/2018, de 21 de diciembre, de derechos y garantías de la infancia y la adolescencia, cuando tal situación comprenda la totalidad del periodo impositivo, las siguientes cantidades:

a. 600 euros si se trata del primer niño, niña o adolescente en régimen de acogimiento familiar o delegación de guarda con fines de adopción.

b. 750 euros si se trata del segundo.

c. 900 euros si se trata del tercero o sucesivos.

En el supuesto de que la duración del acogimiento o delegación sea inferior a la duración del período impositivo, se prorrateará dicha cantidad en función del número de días de duración dentro del período impositivo.

Para que puedan aplicarse los importes de las letras b) y c) anteriores será necesario que la primera y sucesivas personas computadas hayan permanecido acogidas o guardadas por el contribuyente durante más de ciento ochenta y tres días del período impositivo. En ningún caso, se computarán aquellas que hayan sido adoptadas durante dicho período impositivo por el contribuyente, sin perjuicio de la aplicación de la deducción establecida en el número 1 del artículo cuarto, apartado uno, letra a) de esta ley.

Para la aplicación de esta deducción se exige que la persona acogida o guardada cumpla, a su vez, los demás requisitos que den derecho a la aplicación del correspondiente mínimo por descendientes establecido por la normativa estatal reguladora del impuesto, y que la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

Cuando más de un contribuyente declarante tenga derecho a la aplicación de las deducciones a las que se refiere esta letra a), su importe respectivo se prorrateará entre ellos por partes iguales.

La aplicación de estas deducciones resultará compatible con la de las recogidas en las letras b), c) y d) de este apartado uno.

## Artículo 4.Cuatro, párrafo primero — límite de renta al que remiten los dos números

Es el perímetro de renta de la letra a): la suma de la base liquidable general y de la del ahorro no
puede superar 30.000 euros en tributación individual ni 47.000 en conjunta. El módulo no recibe esas
bases: el hecho entra como `general_income_limit_met`, que publica el ticket W2-CV-03.

Cuatro. A los efectos de lo dispuesto en los subapartados 1 y 2 del párrafo primero de la letra a), en el párrafo primero de la letra b), en el párrafo primero de la letra c), en el párrafo primero de la letra d), cuando el contribuyente pertenezca a una familia numerosa o monoparental de categoría general; en el punto 2 del párrafo segundo de la letra e), en el punto 3 del párrafo segundo de la letra f), en el párrafo primero de la letra g), en el párrafo primero de la letra h), en el párrafo sexto de la letra i), en el segundo párrafo de las letras k) y l), en el punto 4.º del párrafo segundo de la letra n), en el punto 3.º del párrafo segundo de la letra ñ), el cuarto párrafo de la letra u, en el punto 3 del párrafo segundo de la letra v), en el párrafo segundo de la letra w), en el párrafo primero de la letra y) y en el párrafo segundo de la letra Ab del apartado uno del artículo cuarto de esta ley la suma de la base liquidable general y de la base liquidable del ahorro no podrá ser superior a los 30.000 euros, en tributación individual, o a 47.000 euros, en tributación conjunta.

## Artículo 4.Cinco, apartado 1 — minoración proporcional del importe

Para las deducciones de cuantía fija el coeficiente multiplica el importe de la deducción, no un
límite en euros (ADR 005 §12). El módulo lo recibe ya calculado en `deduction_amount_coefficient`,
también del ticket W2-CV-03, y no rehace la fórmula del apartado.

Cinco. 1. En los supuestos a los que se refiere el párrafo primero del apartado cuatro de este artículo, los importes y límites de deducción se aplicarán a los contribuyentes cuya suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 27.000 euros, en tributación individual, o inferior a 44.000 euros, en tributación conjunta.

Cuando la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente esté comprendida entre 27.000 y 30.000 euros, en tributación individual, o entre 44.000 y 47.000 euros, en tributación conjunta, los importes y límites de deducción serán los siguientes:

a) En tributación individual, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 3.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 27.000).

b) En tributación conjunta, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 3.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 44.000).

## Decisiones de modelado

1. **Un `scope` por número de la letra.** El número 1 y el número 2 se refieren a hechos distintos
   —nacimiento o adopción, de un lado, y acogimiento o delegación de guarda, del otro—, devengan en
   períodos distintos y solo el segundo prorratea por días. Separarlos permite que el llamador
   aplique cada uno sin arrastrar las entradas del otro, y es lo que recoge el contrato congelado con
   `ValenciaBirthOrAdoptionDeduction` y `ValenciaFosterCareDeduction`.
2. **El importe lo fija el ordinal del hijo o del menor, no el número total.** Los tres tramos
   dependen de la posición (600 el primero, 750 el segundo, 900 el tercero y sucesivos), y el ordinal
   entra como dato del llamador —`child_position_among_qualifying_children` en el número 1 y
   `position_among_fostered_minors` en el número 2—, porque contarlo exige decidir antes qué hijos o
   menores dan derecho al mínimo por descendientes, que es un hecho de la declaración y no del
   precepto. Una posición menor que 1 está fuera de la precondición y no devenga importe.
3. **Ventana de tres ejercicios en el número 1.** «Esta deducción podrá ser aplicada también en los
   dos ejercicios posteriores al del nacimiento o adopción»: 0 es el período del nacimiento o
   adopción y 1 y 2 los dos siguientes, de modo que en el tercer ejercicio posterior ya no hay
   deducción. Los umbrales de frontera del ticket —1 año y 2 años— se prueban en los tres ejercicios
   que devengan y en el primero que no. Un período negativo queda fuera del dominio y tampoco
   devenga.
4. **Prorrateo por días del número 2.** «En el supuesto de que la duración del acogimiento o
   delegación sea inferior a la duración del período impositivo, se prorrateará dicha cantidad en
   función del número de días de duración dentro del período impositivo». Se aplica la misma fórmula
   en todos los casos —cantidad multiplicada por los días de la situación y dividida por los días del
   período—, de modo que la duración completa devuelve la cantidad legal sin una regla aparte. La
   precondición es que los días de la situación no superen los del período y que el período tenga
   días: sin días de duración no hay cantidad que prorratear y el módulo devuelve 0, y el divisor se
   acota a 1 para que un cero fuera de contrato no llegue al denominador (ADR 003 §4.4).
5. **«Más de ciento ochenta y tres días» condiciona solo las letras b) y c).** El párrafo exige que
   «la primera y sucesivas personas computadas» hayan permanecido acogidas o guardadas más de 183
   días para poder aplicar los importes de las letras b) y c), es decir los de la segunda posición y
   siguientes; el primer menor no necesita el requisito. La condición se modela como acumulativa por
   posición: el menor de posición *p* devenga 750 o 900 euros solo si todas las personas computadas
   hasta *p* —él incluido— superan los 183 días, que es la lectura literal de «la primera y sucesivas
   personas computadas». La comparación «más de 183 días» es `>` y no `>=` (ADR 003 §1.1) y la
   resuelve el llamador, que entrega el hecho ya contrastado en `kept_more_than_183_days`.
6. **Los menores adoptados en el período no se computan.** «En ningún caso, se computarán aquellas
   que hayan sido adoptadas durante dicho período impositivo por el contribuyente, sin perjuicio de
   la aplicación de la deducción establecida en el número 1». Un menor con `adopted_within_period` no
   devenga cantidad en este `scope` y tampoco ocupa ordinal: las posiciones las asigna el llamador
   entre los menores que se computan. La adopción tributa por el número 1, que es otro `scope`.
7. **La minoración del art. 4.Cinco alcanza a las dos deducciones.** La letra a) está en la
   enumeración cerrada del párrafo primero del apartado Cuatro y del apartado Cinco.1, y en las
   deducciones de cuantía fija el coeficiente multiplica el importe (ADR 005 §12). Las dos entradas
   que lo resuelven —`general_income_limit_met` y `deduction_amount_coefficient`— llegan del ticket
   W2-CV-03; el módulo no lee bases liquidables ni rehace la fórmula del apartado.
8. **Prorrateo entre declarantes por partes iguales.** «Cuando más de un contribuyente declarante
   tenga derecho a la aplicación de las deducciones a las que se refiere esta letra a), su importe
   respectivo se prorrateará entre ellos por partes iguales»: el importe se divide entre los
   declarantes con derecho y el divisor se acota a 1, porque el reparto del dato es una precondición
   del llamador (ADR 003 §4.4) y un cero fuera de contrato no puede llegar al denominador.
9. **Redondeo único y suelo en cero (ADR 003 §3.d.1).** La cadena —importe por el coeficiente y por
   el reparto, o importe por días del período— se arrastra en `decimal` y se convierte a `money` una
   sola vez con `$1.00 * (…)`: nunca hay dos productos ni dos divisiones encadenados sobre `money`.
   El resultado se acota en cero porque una deducción en cuota es una minoración y su importe no es
   negativo (ADR 003 §4.1).
10. **Compatibilidad con las letras b), c) y d).** El último párrafo de la letra declara compatibles
    estas deducciones con las de las letras b), c) y d) del apartado uno: no hay incompatibilidad que
    modelar ni elección que resolver, y el `scope` publica su importe sin condicionarlo a las demás
    (ADR 004 §2).
11. **Los requisitos de acreditación y el mínimo por descendientes son hechos del llamador.** «Siempre
    que el mismo cumpla, a su vez, los demás requisitos que den derecho a la aplicación del
    correspondiente mínimo por descendientes establecido por la normativa estatal reguladora del
    impuesto»: el título de familia numerosa, la resolución administrativa de acogimiento y la
    inscripción en el Registro Civil no se modelan, y el ordinal que entrega el llamador ya los tiene
    en cuenta.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner para `docs/wave2_backlog/comunitat_valenciana.json`
(ticket `W2-CV-04`, huella `e0804731bcd070e143f397b44e896531f87a2cee1b325e9bbe272932dcebc77f`) y se
reproduce completa y sin cambios:

```catala-metadata
declaration structure ValenciaFosteredMinor:
  # Art. 4.Uno.a).2: acogimiento familiar en cualquiera de sus modalidades o delegación de guarda
  # con fines de adopción. `days_in_period` son los días de la situación dentro del período
  # impositivo, que prorratean la cantidad cuando la duración es inferior a la del período.
  data days_in_period content integer
  data kept_more_than_183_days content boolean
  data adopted_within_period content boolean
  data position_among_fostered_minors content integer

declaration scope ValenciaBirthOrAdoptionDeduction:
  # Art. 4.Uno.a).1: «600 euros si se trata del primero», «750 euros si se trata del segundo»,
  # «900 euros si se trata del tercero y sucesivos», «por cada hijo o hija nacido o adoptado» y
  # «Esta deducción podrá ser aplicada también en los dos ejercicios posteriores al del
  # nacimiento o adopción». 0 es el período del nacimiento o adopción; 1 y 2, los dos siguientes.
  input periods_since_birth_or_adoption content integer
  input child_position_among_qualifying_children content integer
  input general_income_limit_met content boolean
  # Art. 4.Cinco.1: el importe se multiplica por la minoración proporcional.
  input deduction_amount_coefficient content decimal
  # «Cuando más de un contribuyente declarante tenga derecho a la aplicación de las deducciones
  # a las que se refiere esta letra a), su importe respectivo se prorrateará entre ellos por
  # partes iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output birth_or_adoption_deduction content money

declaration scope ValenciaFosterCareDeduction:
  # Art. 4.Uno.a).2: 600, 750 y 900 euros según la posición del menor acogido o guardado; «Para
  # que puedan aplicarse los importes de las letras b) y c) anteriores será necesario que la
  # primera y sucesivas personas computadas hayan permanecido acogidas o guardadas por el
  # contribuyente durante más de ciento ochenta y tres días del período impositivo».
  input fostered_minors content list of ValenciaFosteredMinor
  # «se prorrateará dicha cantidad en función del número de días de duración dentro del período
  # impositivo». Precondición: > 0.
  input period_days content integer
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  internal fostered_minor_amounts content list of decimal
  output foster_care_deduction content money
```

## Reglas del `scope`

Las dos salidas son cuantías de la cuota íntegra autonómica y nunca son negativas. La regla general
de cada `scope` es el caso sin deducción —requisito de renta del art. 4.Cuatro, párrafo primero, no
cumplido en el número 1; el mismo requisito en el número 2—, y el derecho es su única `exception`,
con condición positiva: no hay aquí una regla que niegue a otra ni un `Conflict` que silenciar
(`AGENTS.md` §1.2).


```catala
scope ValenciaBirthOrAdoptionDeduction:
  # Art. 4.Uno.a), último párrafo: «su importe respectivo se prorrateará entre ellos por partes
  # iguales». Va en `decimal` para poder arrastrarlo hasta el único redondeo de la cadena, y el
  # divisor se acota a 1 porque el reparto del dato es una precondición del llamador (ADR 003 §4.4).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4.Uno.a).1: sin el requisito de renta del art. 4.Cuatro, párrafo primero, y fuera de los
  # tres ejercicios en que la deducción se devenga —el del nacimiento o adopción y los dos
  # siguientes— no hay deducción. Es la regla general del `scope`; el derecho es la única
  # `exception` y lleva condición positiva (AGENTS.md §1.2).
  label requirements_of_article_4_uno_a_1_not_met
  definition birth_or_adoption_deduction equals $0

  # Art. 4.Uno.a).1: «600 euros si se trata del primero», «750 euros si se trata del segundo», «900
  # euros si se trata del tercero y sucesivos», por cada hijo o hija nacido o adoptado; «Esta
  # deducción podrá ser aplicada también en los dos ejercicios posteriores al del nacimiento o
  # adopción». ADR 005 §12: en las cuantías fijas el coeficiente del art. 4.Cinco minora el importe.
  # ADR 003 §3.d.1: el producto y el reparto se hacen en `decimal` y la conversión a `money` es
  # única, al final; el suelo en cero cubre un coeficiente negativo fuera de dominio (ADR 003 §4.1).
  label birth_or_adoption_deduction_art_4_uno_a_1
  exception requirements_of_article_4_uno_a_1_not_met
  definition birth_or_adoption_deduction
  under condition general_income_limit_met
                and periods_since_birth_or_adoption >= 0
                and periods_since_birth_or_adoption <= 2
  consequence equals
    $1.00 *
      (Decimal.max of 0.0,
       ((if child_position_among_qualifying_children = 1 then 600.00
         else if child_position_among_qualifying_children = 2 then 750.00
         else if child_position_among_qualifying_children >= 3 then 900.00
         else 0.00)
        * deduction_amount_coefficient
        * sharing_share))
```

```catala
scope ValenciaFosterCareDeduction:
  # Art. 4.Uno.a), último párrafo: el importe se reparte «por partes iguales» entre los
  # contribuyentes con derecho, en `decimal` y con el divisor acotado a 1 (ADR 003 §4.4).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4.Uno.a).2 y ADR 003 §3.d.1: la cantidad de cada menor se queda en `decimal` —prorrateo
  # por días incluido— y solo la suma convertida se redondea una vez en el resultado del `scope`.
  #   - «En ningún caso, se computarán aquellas que hayan sido adoptadas durante dicho período
  #     impositivo por el contribuyente»: el menor adoptado en el período no devenga cantidad aquí.
  #   - «Para que puedan aplicarse los importes de las letras b) y c) anteriores será necesario que
  #     la primera y sucesivas personas computadas hayan permanecido acogidas o guardadas por el
  #     contribuyente durante más de ciento ochenta y tres días del período impositivo»: el ordinal
  #     primero no necesita el requisito y del segundo en adelante lo devenga solo si todas las
  #     personas computadas hasta él —él incluido— superan los 183 días (ADR 003 §1.1: «más de» es
  #     `>`). El hecho lo contrasta el llamador y entra ya resuelto.
  #   - «se prorrateará dicha cantidad en función del número de días de duración dentro del período
  #     impositivo»: la cantidad se multiplica por los días de la situación y se divide por los del
  #     período, de modo que la duración completa devuelve la cantidad legal. Sin días de duración no
  #     hay cantidad que prorratear y el divisor se acota a 1 para que un cero fuera de contrato no
  #     llegue al denominador (ADR 003 §4.4).
  definition fostered_minor_amounts equals
    map each fostered_minor among fostered_minors to
      (if fostered_minor.adopted_within_period then 0.0
       else if (fostered_minor.position_among_fostered_minors <= 1
                or for all other among fostered_minors we have
                     (other.position_among_fostered_minors
                        > fostered_minor.position_among_fostered_minors
                      or other.kept_more_than_183_days))
       then
         (if fostered_minor.days_in_period <= 0 or period_days <= 0 then 0.0
          else
            (if fostered_minor.position_among_fostered_minors >= 3 then 900.00
             else if fostered_minor.position_among_fostered_minors = 2 then 750.00
             else if fostered_minor.position_among_fostered_minors = 1 then 600.00
             else 0.0)
            * (decimal of fostered_minor.days_in_period)
            / (decimal of (Integer.max of (period_days, 1))))
       else 0.0)

  # Art. 4.Uno.a).2, párrafo penúltimo: «la suma de la base liquidable general y de la base
  # liquidable del ahorro del contribuyente no sea superior a los límites establecidos en el párrafo
  # primero del apartado cuatro». Es la regla general del `scope`; el derecho es la única
  # `exception` y lleva condición positiva (AGENTS.md §1.2).
  label requirements_of_article_4_uno_a_2_not_met
  definition foster_care_deduction equals $0

  # Art. 4.Uno.a).2 y ADR 003 §3.d.1: la suma de las cantidades prorrateadas se multiplica por el
  # coeficiente del art. 4.Cinco y se reparte entre los declarantes con derecho en `decimal`, y se
  # convierte a `money` una sola vez; el suelo en cero cubre un dato negativo fuera de dominio
  # (ADR 003 §4.1) y evita que el resultado sea una deducción negativa.
  label foster_care_deduction_art_4_uno_a_2
  exception requirements_of_article_4_uno_a_2_not_met
  definition foster_care_deduction
  under condition general_income_limit_met
  consequence equals
    $1.00 *
      (Decimal.max of 0.0,
       ((Decimal.sum of fostered_minor_amounts)
        * deduction_amount_coefficient
        * sharing_share))
```
