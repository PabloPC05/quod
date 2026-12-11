> Module Valencia_household_employee_deduction
> Using Fiscal_types

# Ley 13/1997 (Comunitat Valenciana) — Artículo 4.Uno.i). Deducción por contratar de manera indefinida a personas afiliadas en el Sistema Especial de Empleados de Hogar

Deducción de la cuota íntegra autonómica valenciana que retribuye la contratación indefinida de
personas afiliadas en el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad
Social para el cuidado de personas: el 50 % de las cuotas satisfechas durante el período impositivo,
topado por un límite que depende de los menores de cinco años y de los ascendientes que el
contribuyente tenga a su cargo (art. 4.Uno.i de la Ley 13/1997, del tramo autonómico del IRPF).

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, `BOE-A-1998-8202`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`, líneas 388 a 406, que son las que declara `source_lines`
del ticket). La redacción con efectos 1 de enero de 2027 de esta ley está en la nota «Téngase en
cuenta» del artículo 2 —la escala— y no hay instantánea `pre2027` posible porque las dos redacciones
entraron en el mismo commit (`sources/README.md`, «Riesgos por comunidad para el Planner»); el
artículo 4 no aparece en esa nota. Las citas del artículo 4.Cuatro y del artículo 4.Cinco, que fijan
el perímetro de base liquidable y el coeficiente que este `scope` recibe ya calculados, se copian
también literales al final del módulo.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **El límite es la SUMA de los dos tramos (ADR 005 §13).** La letra i) fija el límite de los
   descendientes —660 euros con un menor, 1.100 con dos o más o con familia monoparental— y, en un
   párrafo aparte, el de los ascendientes —330 euros con uno, 550 con dos o más—. Se suman: el Manual
   práctico de Renta 2025 publica «Límite máximo: 1.430 euros (1.100 por los dos hijos + 330 por
   ascendiente…)». Es el caso de control de este módulo: dos menores y un ascendiente con 2.541,42
   euros de cuotas dan 1.270,71 euros, por debajo de los 1.430 de límite. El otro tramo no se resta
   ni se toma el mayor de los dos.
2. **El coeficiente del art. 4.Cinco minora el LÍMITE, no el resultado (ADR 005 §12).** La ley dice
   «los importes y límites de deducción» y el Manual de Renta 2025 lo aplica multiplicando «el límite
   máximo de la deducción» por el porcentaje, así que la cadena es
   `min(50 % × cuotas; límite × coeficiente)` y no `min(50 % × cuotas; límite) × coeficiente`. Con
   base liquidable de 28.500 euros el coeficiente vale 0,5: dos menores y un ascendiente dan 715
   euros de límite y no 1.430.
3. **La familia monoparental eleva el tramo de descendientes, no lo crea.** El párrafo exige que el
   contribuyente tenga a su cargo un menor para los 660 euros y sube a 1.100 euros cuando son dos o
   más «o se trate de familias monoparentales»: la elevación presupone el supuesto de hecho de la
   letra, es decir al menos un menor de cinco años a cargo, porque el requisito a) del precepto pide
   tener a cargo menores de cinco años o ascendientes y sin ninguno de los dos no hay deducción. Por
   eso `single_parent_family` sube el tramo del menor suelto a 1.100 y no convierte en deducción un
   supuesto sin personas a cargo. La lectura contraria —1.100 euros por la sola condición de familia
   monoparental, sumados a los 330 o 550 de los ascendientes— queda anotada como duda del ticket en
   el cierre JSON: el texto no la resuelve y la AEAT no publica un ejemplo de familia monoparental
   sin menores.
4. **Prorrateo del límite, no del resultado.** El párrafo quinto reparte el límite «entre ellos por
   partes iguales» cuando dos contribuyentes tienen derecho, y el ADR 005 §13 precisa que solo
   procede si dos o más han contratado durante el año: con un solo empleador el dato vale 1 y el
   límite no se divide. Se divide el límite ya formado —suma de tramos por coeficiente—, que es lo
   que la letra dice.
5. **Los requisitos de hecho y los umbrales de edad son del llamador (ADR 003 §4.2).** El contrato
   indefinido, la afiliación al Sistema Especial, la edad de los menores («menor de 5 años», es decir
   `completed_age < 5`, ADR 003 §1.3) y la de los ascendientes («mayores de 75 años, o de 65 años si
   tienen una discapacidad igual o superior al 65 % o un grado de discapacidad intelectual o mental
   igual o superior al 33 %», es decir `completed_age >= 75` o `>= 65` con el grado acreditado, ADR
   002) y los requisitos de convivencia y renta que dan derecho al mínimo por descendientes y por
   ascendientes llegan ya resueltos: los dos recuentos cuentan solo a las personas que los cumplen.
   El módulo no reclasifica a nadie ni calcula fechas. El filtro temporal del párrafo primero —la
   base son «las cotizaciones efectuadas durante el periodo impositivo por los meses en cuyo último
   día se cumplan los siguientes requisitos»— también es del llamador: `household_employee_contributions`
   llega con las cuotas de los meses que cumplían los requisitos el último día de cada uno, y el
   módulo no prorratea por meses ni reconstruye en qué día se cumplieron.
6. **Redondeo único (ADR 003 §3.d.1 y `AGENTS.md` §5.4).** La suma de tramos, el coeficiente, el
   prorrateo y el 50 % de las cuotas se arrastran en `decimal` y se comparan en `decimal`; la
   conversión a `money` es una sola, al final, con `$1.00 * (…)`. Dos productos o divisiones
   encadenados sobre `money` redondearían dos veces. El caso de tres contribuyentes lo fija: 1.430
   entre 3 son 476,67 euros y no los 476,66 de una cadena con el límite ya redondeado.
7. **Acotación a $0 (ADR 003 §4.1).** Una deducción en cuota es una minoración y nunca es negativa:
   unas cuotas satisfechas negativas son un dato fuera de dominio y devuelven `$0`, no un importe
   negativo.
8. **Precondiciones del llamador (ADR 003 §4.4).** Los recuentos de personas son no negativos, el
   coeficiente está en `[0, 1]` y el número de contribuyentes con derecho es al menos 1; el módulo
   acota el divisor con `Integer.max` para que un cero fuera de contrato no llegue nunca al
   denominador. Un dato fuera de estos dominios es un error de quien llama, no un supuesto regulado.
9. **Incompatibilidad con las letras e), f) y h) (ADR 004 §2).** El último párrafo declara la
   deducción incompatible con las del mismo apartado Uno, pero no dice cuál se pierde: el `scope`
   calcula la de la letra i) y la elección la hace el contribuyente, que entrega `$0` en la que no
   aplique al llevarlas al cierre. No hay aquí ningún `Conflict` que silenciar con condiciones
   negativas (`AGENTS.md` §1.2).

## Artículo 4.Uno.i) — texto literal


i) Por contratar de manera indefinida a personas afiliadas en el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social para el cuidado de personas: el 50 % de las cuotas satisfechas por las cotizaciones efectuadas durante el periodo impositivo por los meses en cuyo último día se cumplan los siguientes requisitos:

a) Que el contribuyente tenga a su cargo a:

– una o varias personas de edad menor de 5 años nacidas, adoptadas o acogidas que cumplan los requisitos de convivencia y renta que den derecho a la aplicación del mínimo por descendentes establecido en la normativa estatal reguladora del impuesto;

– una o varias personas ascendentes en línea directa, por consanguinidad, afinidad o adopción, mayores de 75 años, o de 65 años si tienen una discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 % y cumplan los requisitos de convivencia y renta que den derecho a la aplicación del mínimo por ascendientes establecido en la normativa estatal reguladora del impuesto.

b) Que los contribuyentes desarrollen actividades por cuenta propia o ajena por las cuales perciban rendimientos del trabajo o de actividades económicas.

La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no deberá ser superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

El límite de la deducción será de 660 euros en caso de que el contribuyente tenga a su cargo un menor, y de 1.100 euros en el supuesto de que sean dos menores o más o se trate de familias monoparentales, de acuerdo con lo que establece el Decreto 19/2018, de 9 de marzo, del Consell, por el que se regula el reconocimiento de la condición de familia monoparental en la Comunitat Valenciana.

Cuando el contribuyente tenga a su cargo un ascendiente el límite será de 330 euros, aumentando a 550 euros en el supuesto de que sean dos o más.

Cuando dos contribuyentes tengan derecho a la aplicación de esta deducción, su límite se prorrateará entre ellos por partes iguales.

Esta deducción resultará incompatible con las establecidas en las letras e, f y h de este apartado.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/comunitat_valenciana.json`,
ticket `W2-CV-08`, huella
`c5c1efae1fd9a47b286c375778999905d1d9e77bff0c54cb272251adcb4f68c3`), sin cambios:

```catala-metadata
declaration scope ValenciaHouseholdEmployeeDeduction:
  # Art. 4.Uno.i): «el 50 % de las cuotas satisfechas por las cotizaciones efectuadas durante el
  # periodo impositivo por los meses en cuyo último día se cumplan los siguientes requisitos», con
  # contrato indefinido en el Sistema Especial de Empleados del Hogar.
  input household_employee_contributions content money
  # «El límite de la deducción será de 660 euros en caso de que el contribuyente tenga a su cargo
  # un menor, y de 1.100 euros en el supuesto de que sean dos menores o más o se trate de
  # familias monoparentales»; «Cuando el contribuyente tenga a su cargo un ascendiente el límite
  # será de 330 euros, aumentando a 550 euros en el supuesto de que sean dos o más».
  input dependent_minors_under_five content integer
  input dependent_ascendants content integer
  input single_parent_family content boolean
  # Art. 4.Uno.i).b: los contribuyentes desarrollan actividades por cuenta propia o ajena.
  input taxpayer_works_for_third_parties content boolean
  input general_income_limit_met content boolean
  # Art. 4.Cinco sobre el art. 4.Uno.i): el coeficiente minora el LÍMITE de la deducción, no el
  # resultado (ADR 005 §12).
  input deduction_amount_coefficient content decimal
  # «Cuando dos contribuyentes tengan derecho a la aplicación de esta deducción, su límite se
  # prorrateará entre ellos por partes iguales». Precondición: >= 1. El prorrateo solo procede
  # cuando dos contribuyentes han contratado durante el año: con un solo empleador vale 1
  # (ADR 005 §13).
  input taxpayers_sharing_deduction content integer
  # Tramo de descendientes (0, 660 o 1.100 euros) y tramo de ascendientes (0, 330 o 550 euros), en
  # `decimal`: el límite es la SUMA de los dos tramos, no el mayor de ellos (ADR 005 §13, con el
  # ejemplo del Manual de Renta 2025: «Límite máximo: 1.430 euros (1.100 por los dos hijos + 330
  # por ascendiente…)»).
  internal descendants_limit content decimal
  internal ascendants_limit content decimal
  # (tramos × coeficiente) / contribuyentes con derecho, en `decimal`; el resultado se topa con
  # el 50 % de las cotizaciones satisfechas y se redondea una sola vez.
  internal deduction_limit content decimal
  output household_employee_deduction content money
```

## Reglas del `scope`

El requisito a) del precepto elige a quién se tiene a cargo y el párrafo tercero y el cuarto fijan el
límite de cada colectivo; el párrafo quinto lo prorratea y el art. 4.Cinco lo minora. El resultado es
el 50 % de las cuotas satisfechas, topado por ese límite. Los dos recuentos y las dos entradas que
llegan resueltas de `Valencia_deduction_limits.ValenciaDeductionsIncomeLimits` (ticket W2-CV-03)
—`general_income_limit_met` y `deduction_amount_coefficient`— son datos del llamador: el módulo no
lee bases liquidables ni calcula el coeficiente del art. 4.Cinco.

```catala
scope ValenciaHouseholdEmployeeDeduction:
  # Art. 4.Uno.i), párrafo tercero: 660 euros con un menor a cargo, 1.100 cuando son dos o más
  # o cuando se trata de una familia monoparental. La familia monoparental eleva el tramo del
  # menor suelto, no lo crea: sin ningún menor de cinco años a cargo el tramo es 0 (decisión 3).
  definition descendants_limit equals
    (if dependent_minors_under_five >= 2 then 1100.00
     else if (dependent_minors_under_five >= 1 and single_parent_family) then 1100.00
     else if dependent_minors_under_five = 1 then 660.00
     else 0.00)

  # Art. 4.Uno.i), párrafo cuarto: 330 euros con un ascendiente a cargo, 550 cuando son dos o
  # más.
  definition ascendants_limit equals
    (if dependent_ascendants >= 2 then 550.00
     else if dependent_ascendants = 1 then 330.00
     else 0.00)

  # ADR 005 §13: el límite es la SUMA de los dos tramos. ADR 005 §12: el coeficiente del
  # art. 4.Cinco minora el límite, no el resultado. Art. 4.Uno.i), párrafo quinto: el límite se
  # prorratea por partes iguales entre los contribuyentes con derecho, con el divisor acotado a
  # 1 para que un cero fuera de contrato no llegue al denominador (ADR 003 §4.4). La cadena se
  # arrastra en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1).
  definition deduction_limit equals
    (descendants_limit + ascendants_limit) * deduction_amount_coefficient
    / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4.Uno.i), párrafo primero: «el 50 % de las cuotas satisfechas por las cotizaciones
  # efectuadas durante el periodo impositivo». El tope con el límite y la conversión a `money`
  # son el único redondeo de la cadena; la acotación a $0 cubre unas cuotas negativas, que son
  # un dato fuera de dominio y no un supuesto regulado (ADR 003 §4.1).
  label deduction_limited_by_contributions_art_4_uno_i
  definition household_employee_deduction equals
    $1.00 *
      (Decimal.max of 0.0,
       (Decimal.min of ((decimal of household_employee_contributions) * 50%, deduction_limit)))

  # Art. 4.Uno.i).b: «Que los contribuyentes desarrollen actividades por cuenta propia o ajena
  # por las cuales perciban rendimientos del trabajo o de actividades económicas». El `not` no
  # esquiva ningún `Conflict`: la entrada es el resultado del test del requisito y esta
  # excepción es su otra rama.
  label activity_requirement_art_4_uno_i_b
  exception deduction_limited_by_contributions_art_4_uno_i
  definition household_employee_deduction
  under condition not taxpayer_works_for_third_parties
  consequence equals $0

  # Art. 4.Cuatro, párrafo primero, al que remite el párrafo sexto de la letra i): la suma de la
  # base liquidable general y de la del ahorro no puede superar 30.000 euros en tributación
  # individual ni 47.000 en conjunta. El dato llega ya resuelto del ticket W2-CV-03, que es el
  # que calcula el coeficiente del art. 4.Cinco sobre la misma suma.
  exception activity_requirement_art_4_uno_i_b
  definition household_employee_deduction
  under condition not general_income_limit_met
  consequence equals $0
```

## Artículo 4.Cuatro — límite de base liquidable al que remite la letra i)

Párrafo primero, en lo que afecta al «párrafo sexto de la letra i)» (el sexto cuenta desde el
párrafo que abre la letra, de modo que alcanza al límite de renta que precede a los tramos de 660 y
330 euros). El dato no se recalcula aquí: el llamador lo entrega resuelto en
`general_income_limit_met`.


Cuatro. A los efectos de lo dispuesto en los subapartados 1 y 2 del párrafo primero de la letra a), en el párrafo primero de la letra b), en el párrafo primero de la letra c), en el párrafo primero de la letra d), cuando el contribuyente pertenezca a una familia numerosa o monoparental de categoría general; en el punto 2 del párrafo segundo de la letra e), en el punto 3 del párrafo segundo de la letra f), en el párrafo primero de la letra g), en el párrafo primero de la letra h), en el párrafo sexto de la letra i), en el segundo párrafo de las letras k) y l), en el punto 4.º del párrafo segundo de la letra n), en el punto 3.º del párrafo segundo de la letra ñ), el cuarto párrafo de la letra u, en el punto 3 del párrafo segundo de la letra v), en el párrafo segundo de la letra w), en el párrafo primero de la letra y) y en el párrafo segundo de la letra Ab del apartado uno del artículo cuarto de esta ley la suma de la base liquidable general y de la base liquidable del ahorro no podrá ser superior a los 30.000 euros, en tributación individual, o a 47.000 euros, en tributación conjunta.

## Artículo 4.Cinco, apartado 1 — coeficiente que minora el límite

Es el que el llamador entrega en `deduction_amount_coefficient` (ADR 005 §12): por debajo de 27.000
euros en tributación individual el coeficiente vale 1 y la reducción solo aparece en el tramo que
llega hasta 30.000, que es el que la letra i) usa como perímetro. El apartado 2 se aplica a la
familia numerosa o monoparental de categoría especial, que no es el supuesto de esta letra.


Cinco. 1. En los supuestos a los que se refiere el párrafo primero del apartado cuatro de este artículo, los importes y límites de deducción se aplicarán a los contribuyentes cuya suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 27.000 euros, en tributación individual, o inferior a 44.000 euros, en tributación conjunta.

Cuando la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente esté comprendida entre 27.000 y 30.000 euros, en tributación individual, o entre 44.000 y 47.000 euros, en tributación conjunta, los importes y límites de deducción serán los siguientes:

a) En tributación individual, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 3.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 27.000).

b) En tributación conjunta, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 3.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 44.000).
