> Module Valencia_disabled_and_ascendants_deductions
> Using Fiscal_types

# W2-CV-07 — Deducciones por contribuyente con discapacidad y por ascendientes (art. 4.Uno.g, h)

Las dos letras del apartado uno del art. 4 de la Ley 13/1997, de 23 de diciembre, del tramo
autonómico del Impuesto sobre la Renta de las Personas Físicas y restantes tributos cedidos de la
Comunitat Valenciana, que conceden una deducción de cuantía fija por el contribuyente con
discapacidad y otra por cada ascendiente con derecho.

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`). Es la redacción vigente en el ejercicio 2026: el
cuerpo del fichero incorpora el art. 18 de la Ley 5/2026, de 31 de julio, con efectos 1 de enero de
2026. La redacción con efectos 1 de enero de 2027 que el mismo fichero lleva en una nota «Téngase en
cuenta» no se transcribe ni se usa (`sources/README.md`, «Comunitat Valenciana»: las dos redacciones
entraron en el mismo commit y no hay instantánea `pre2027` posible; `AGENTS.md` §5.10).

La `catala-metadata` es la congelada por el Planner en `docs/wave2_backlog/comunitat_valenciana.json`
(ticket `W2-CV-07`, huella `6c3ee6f361c74f9c5fb46a947ddd27972b8b04bb1e4712ece03779f16a4c79b8`) y se
reproduce aquí completa y sin cambios, con su sub-estructura `ValenciaAscendantWithDeduction`. La
`catala-metadata` congelada no lleva sub-scopes: el bloque `catala` de abajo la pega entera, tal cual.

Decisiones de modelado que la letra del artículo no cierra y que se aplican en este módulo:

1. **Grado de discapacidad (letra g).** «Un grado de discapacidad igual o superior al 33 %» es
   exactamente `Fiscal_types.DisabilityLevel` distinto de `None`, y el grado igual o superior al
   65 % es `AtLeast65`, la misma lectura que ya aplican `Valencia_minimum` y `Minimo_personal`.
   El grado llega acreditado por el llamador: el *scope* no recalcula ni gradúa ninguna
   minusvalía, solo compara el constructor recibido.
2. **Edad (letras g y h).** «De edad igual o superior a 65 años» (letra g) es `>= 65` —la
   desigualdad es literal del texto— y «mayores de 75 años» / «mayores de 65 años» (letra h) son
   `completed_age >= 75` y `>= 65` por el ADR 002 (integrado en el ADR 003 §1.3). En la letra g) la
   edad llega como `age_at_accrual`, que el llamador calcula con `Fiscal_types.CompletedAge` a la
   fecha de devengo del Impuesto: el tercer párrafo de la letra g) lo manda («la situación existente
   en la fecha del devengo del impuesto», art. 61.3.ª LIRPF). En la letra h) el *scope* recibe la
   fecha de nacimiento y la fecha de devengo y calcula la edad con el mismo `CompletedAge`, porque
   la lista puede traer varios ascendientes con edades distintas (regla 3.ª).
3. **Renta del ascendiente y declaración (letra h).** El párrafo primero exige que el ascendiente
   «no tenga rentas anuales, excluidas las exentas, superiores a 8.000 euros»: 8.000 euros exactos
   no son «superiores», así que la condición se cumple con `<= $8,000.00` (ADR 003 §1.1). La regla
   2.ª excluye la deducción cuando el ascendiente «presente declaración … con rentas superiores a
   1.800 euros»: son dos datos distintos —una renta anual y una renta declarada, con la declaración
   presentada o no— y se comprueban los dos, porque la segunda excluye aunque la primera se cumpla.
   La exclusión se escribe como la negación literal de su supuesto, `not (files_declaration and
   declaration_income > $1,800.00)`, dentro del filtro de la lista: no hay ningún `Conflict` que
   silenciar, porque el filtro no compite con otra regla de la misma definición (`AGENTS.md` §1.2).
4. **Convivencia (letra h, regla 3.ª).** «Será necesario que los ascendientes convivan con el
   contribuyente, al menos, la mitad del período impositivo» entra como el booleano ya resuelto
   `cohabited_at_least_half_period`: el cómputo de la mitad del período exige la duración del
   período y los días de convivencia, que este *scope* no recibe, y el ADR 003 §2.3 ordena
   resolverlo con `2 × convivencia >= duración` en el módulo que tiene esos datos, no aquí. El
   párrafo final del artículo —los ascendientes con discapacidad internados en centros
   especializados— es una presunción de convivencia y llega ya incorporada en ese booleano.
5. **Grado más cercano (letra h, regla 1.ª, párrafo segundo).** La preferencia «corresponderá a los
   de grado más cercano, salvo que estos no tengan rentas anuales … superiores a 8.000 euros, en cuyo
   caso corresponderá a los del siguiente grado» depende del grado de parentesco de cada
   contribuyente declarante frente al ascendiente, y la estructura congelada no lleva ese dato. La
   lista `ascendants` tiene que llegar ya depurada por el llamador con esa preferencia resuelta: el
   *scope* aplica sobre cada elemento las condiciones que sí lleva la estructura. Queda anotado como
   duda abierta en el cierre del ticket.
6. **Prorrateo entre declarantes (letra h, regla 1.ª, párrafo primero).** «Su importe se prorrateará
   entre ellos por partes iguales» se aplica por ascendiente, con el número de contribuyentes con
   derecho a ese ascendiente concreto (`taxpayers_sharing_deduction`), que es un dato del llamador
   con precondición `>= 1`; el divisor se acota a 1 para que un valor fuera de contrato no llegue
   al denominador (ADR 003 §4.4).
7. **La letra g) no prorratea.** «197 euros por cada contribuyente» retribuye al contribuyente que
   aplica la deducción, no a un familiar compartido, así que el importe no se divide entre
   declarantes; el `$197.00` es la cuantía de cada uno.
8. **Coeficiente del art. 4.Cinco (letras g y h).** Las dos letras están en la enumeración del
   párrafo primero del apartado Cuatro y del apartado Cinco; son deducciones de **cuantía fija**, de
   modo que el coeficiente multiplica el importe de la deducción y no un límite en euros (ADR 005
   §12). Las dos entradas que lo resuelven —`general_income_limit_met` y
   `deduction_amount_coefficient`— llegan resueltas de `Valencia_deduction_limits` (W2-CV-03) y el
   módulo no lee bases liquidables ni calcula el coeficiente.
9. **Redondeo único (ADR 003 §3.d.1 y `AGENTS.md` §5.4).** En la letra g) el producto y la
   acotación se hacen en `decimal` y la conversión a `money` es única, al final:
   `$1.00 * (Decimal.max of 0.0, (197.0 * deduction_amount_coefficient))`. En la letra h) la cadena de
   cada ascendiente —197 euros por el coeficiente y por el reparto entre declarantes— se arrastra
   entera en `decimal` (`qualifying_ascendant_amounts`), se suma también en `decimal` y se convierte
   a `money` una sola vez con `$1.00 * (…)`, que es el patrón ya fusionado en las demás comunidades
   y lo que manda el ADR 003 §3.d.1 para una magnitud compuesta. La nota de redondeo del ticket
   dice «una sola vez por sumando»: se lee como que la cadena de cada sumando no lleva ningún
   redondeo intermedio, y la conversión única se hace sobre el total, exactamente igual que en
   `Valencia_birth_and_foster_deductions` (W2-CV-04). Redondear cada sumando por separado diferiría
   un céntimo cuando el reparto entre declarantes no es exacto; queda en las dudas del cierre.
10. **Acotación a `$0` (ADR 003 §4.1 y ADR 005 §19).** Una deducción en cuota es una minoración y su
    importe nunca es negativo. Las dos salidas se acotan con `Decimal.max of 0.0, (…)` sobre el
    `decimal` de la cadena, y la conversión a `money` sigue siendo única (decisión 9): un coeficiente
    del art. 4.Cinco negativo —fuera de dominio, ADR 003 §4.4— da `$0.00` y no un importe negativo. En
    la letra h) el máximo se aplica a cada sumando decimal, antes de la suma, para que un ascendiente
    fuera de dominio no reste del importe de los demás.
11. **Naturaleza del grado en la letra h) (ADR 005 §19).** El párrafo primero admite, junto a los
    ascendientes «mayores de 75 años», a los «mayores de 65 años que tengan un grado de discapacidad
    igual o superior al 65 %, o un grado de discapacidad intelectual o mental reconocido de manera
    permanente igual o superior al 33 %». `Fiscal_types.DisabilityLevel` no distingue la naturaleza
    del grado, así que la estructura congelada lleva `permanent_intellectual_or_mental_disability`
    como dato del ascendiente: de 65 a 74 años cumplidos el derecho exige `AtLeast65`, o
    `Between33And65` con el booleano a *true*; con 75 años o más el grado no importa. La letra g)
    —el contribuyente— no recibe el booleano porque su texto no califica la discapacidad.

## Artículo 4, apartado Uno, letra g). Contribuyentes con discapacidad

g) Para contribuyentes con discapacidad, con un grado de discapacidad igual o superior al 33 %, de edad igual o superior a 65 años, siempre que la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no sea superior a los límites establecidos en el párrafo primero del apartado Cuatro de este artículo: 197 euros por cada contribuyente.

En cualquier caso, no procederá esta deducción si, como consecuencia de la situación de discapacidad contemplada en el párrafo anterior, el contribuyente percibe algún tipo de prestación que, de acuerdo con lo dispuesto en la normativa estatal reguladora del Impuesto sobre la Renta de las Personas Físicas, se halle exenta en el mismo.

La determinación de las circunstancias personales que deban tenerse en cuenta a los efectos de esta deducción se realizará atendiendo a la situación existente en la fecha del devengo del impuesto.

La prestación exenta del párrafo segundo es un hecho del llamador —`receives_exempt_disability_benefit`—: el *scope* no recalcula la exención del art. 7 LIRPF ni comprueba la causa de la prestación.

## Artículo 4, apartado Uno, letra h). Ascendientes

h) Por ascendientes mayores de 75 años, y por ascendientes mayores de 65 años que tengan un grado de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %, cuando, en ambos casos, convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros: 197 euros por cada ascendiente en línea directa por consanguinidad, afinidad o adopción, siempre que la suma de la base liquidable general y de la base liquidable del ahorro no sea superior a los límites establecidos en el párrafo primero del apartado Cuatro de este artículo.

Para la aplicación de esta deducción se deberán tener en cuenta las siguientes reglas:

1.º Cuando más de un contribuyente declarante tenga derecho a la aplicación de esta deducción respecto de los mismos ascendientes, su importe se prorrateará entre ellos por partes iguales.

No obstante, cuando los contribuyentes declarantes tengan distinto grado de parentesco con el ascendiente, la aplicación de la deducción corresponderá a los de grado más cercano, salvo que estos no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros, en cuyo caso corresponderá a los del siguiente grado.

2.º No procederá la aplicación de esta deducción cuando los ascendientes que generen el derecho a la misma presenten declaración por el Impuesto sobre la Renta de las Personas Físicas con rentas superiores a 1.800 euros.

3.º La determinación de las circunstancias personales y familiares que deban tenerse en cuenta se realizará atendiendo a la situación existente en la fecha de devengo del Impuesto sobre la Renta de las Personas Físicas. No obstante, será necesario que los ascendientes convivan con el contribuyente, al menos, la mitad del período impositivo.

Entre otros casos, se considerará que conviven con el contribuyente los ascendientes con discapacidad que, dependiendo del mismo, sean internados en centros especializados.

El grado del 33 % de la letra h) sí distingue la naturaleza de la discapacidad desde el ADR 005 §19:
`Fiscal_types.DisabilityLevel` solo separa «sin grado», «del 33 % al 65 %» y «65 % o más», así que la
recongelación del ticket añade al ascendiente el dato propio
`permanent_intellectual_or_mental_disability` (decisión 11).

```catala-metadata
declaration scope ValenciaDisabledTaxpayerDeduction:
  # Art. 4.Uno.g): «Para contribuyentes con discapacidad, con un grado de discapacidad igual o
  # superior al 33 %, de edad igual o superior a 65 años ...: 197 euros por cada contribuyente».
  input disability_level content Fiscal_types.DisabilityLevel
  input age_at_accrual content integer
  # «no procederá esta deducción si, como consecuencia de la situación de discapacidad ..., el
  # contribuyente percibe algún tipo de prestación que ... se halle exenta».
  input receives_exempt_disability_benefit content boolean
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  output disabled_taxpayer_deduction content money

declaration structure ValenciaAscendantWithDeduction:
  # Art. 4.Uno.h): «ascendientes mayores de 75 años, y ... mayores de 65 años que tengan un grado
  # de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental
  # reconocido de manera permanente igual o superior al 33 %», «cuando, en ambos casos, convivan
  # con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000
  # euros».
  data ascendant_birth_date content date
  data disability_level content Fiscal_types.DisabilityLevel
  # «o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o
  # superior al 33 %»: true si el grado acreditado es intelectual o mental y permanente
  # (ADR 005 §19). Con `Between33And65` y false, el ascendiente de 65 a 74 años no da derecho.
  data permanent_intellectual_or_mental_disability content boolean
  data non_exempt_annual_income content money
  # Regla 2.ª: «No procederá la aplicación de esta deducción cuando los ascendientes ... presenten
  # declaración ... con rentas superiores a 1.800 euros».
  data files_declaration content boolean
  data declaration_income content money
  # Regla 3.ª: «será necesario que los ascendientes convivan con el contribuyente, al menos, la
  # mitad del período impositivo».
  data cohabited_at_least_half_period content boolean
  # Regla 1.ª: prorrateo «entre ellos por partes iguales». Precondición: >= 1.
  data taxpayers_sharing_deduction content integer

declaration scope ValenciaAscendantsDeduction:
  # Art. 4.Uno.h): «197 euros por cada ascendiente en línea directa por consanguinidad, afinidad
  # o adopción».
  input ascendants content list of ValenciaAscendantWithDeduction
  input accrual_date content date
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  internal qualifying_ascendant_amounts content list of decimal
  output ascendants_deduction content money
```

## Letra g). Contribuyente con discapacidad

El párrafo primero concede los 197 euros al contribuyente que reúne los tres requisitos —grado del
33 % o más, edad igual o superior a 65 años y suma de bases liquidables dentro de los límites del
apartado Cuatro—, y el párrafo segundo excluye la deducción cuando percibe una prestación exenta. El
patrón es el que ya usan los demás módulos de deducción: una regla base de importe cero con su
`label` y una `exception` **positiva** que concede cuando se cumplen los tres requisitos, con la
exclusión por prestación exenta como excepción de la concesión —el texto dice «en cualquier
caso»—, de modo que dos supuestos que pueden concurrir no hagan saltar un `Conflict` (ADR 003 §4.3) y
sin ningún `not` que lo esconda (`AGENTS.md` §1.2).

```catala
scope ValenciaDisabledTaxpayerDeduction:
  # Art. 4.Uno.g): sin grado del 33 % o más, sin 65 años cumplidos o fuera de los límites de base
  # liquidable del apartado Cuatro no hay deducción. Es la regla base del importe y la concede la
  # excepción positiva de abajo, sin ningún `not` (`AGENTS.md` §1.2).
  label no_right_to_disabled_taxpayer_deduction_art_4_uno_g
  definition disabled_taxpayer_deduction equals $0

  # Art. 4.Uno.g), párrafo primero: «Para contribuyentes con discapacidad, con un grado de
  # discapacidad igual o superior al 33 %, de edad igual o superior a 65 años, siempre que la suma de
  # la base liquidable general y de la base liquidable del ahorro del contribuyente no sea superior a
  # los límites establecidos en el párrafo primero del apartado Cuatro de este artículo: 197 euros
  # por cada contribuyente». «Igual o superior al 33 %» son los dos constructores con grado de
  # `Fiscal_types.DisabilityLevel` (decisión 1); «igual o superior a 65 años» son 65 años cumplidos o
  # más (ADR 003 §1.3) y la edad llega calculada a la fecha de devengo (decisión 2); el límite llega
  # resuelto desde `Valencia_deduction_limits` (W2-CV-03). La letra es una deducción de cuantía fija,
  # así que el coeficiente del art. 4.Cinco multiplica el importe y no un límite en euros (ADR 005
  # §12). La cadena se arrastra en `decimal`, se acota en 0 —una deducción en cuota nunca es negativa
  # (ADR 003 §4.1 y ADR 005 §19)— y la conversión a `money` es única, al final (ADR 003 §3.d.1).
  label disabled_taxpayer_deduction_art_4_uno_g
  exception no_right_to_disabled_taxpayer_deduction_art_4_uno_g
  definition disabled_taxpayer_deduction
  under condition
    (disability_level = Between33And65 or disability_level = AtLeast65)
    and age_at_accrual >= 65
    and general_income_limit_met
  consequence equals $1.00 * (Decimal.max of 0.0, (197.0 * deduction_amount_coefficient))

  # Art. 4.Uno.g), párrafo segundo: «En cualquier caso, no procederá esta deducción si, como
  # consecuencia de la situación de discapacidad contemplada en el párrafo anterior, el contribuyente
  # percibe algún tipo de prestación que, de acuerdo con lo dispuesto en la normativa estatal
  # reguladora del Impuesto sobre la Renta de las Personas Físicas, se halle exenta en el mismo». «En
  # cualquier caso» la hace prevalecer sobre la concesión, que es el `label` anterior; el hecho —la
  # percepción y su exención— llega resuelto del llamador y el *scope* no recalcula la exención del
  # art. 7 LIRPF.
  label exempt_benefit_exclusion_art_4_uno_g
  exception disabled_taxpayer_deduction_art_4_uno_g
  definition disabled_taxpayer_deduction
  under condition receives_exempt_disability_benefit
  consequence equals $0
```

## Letra h). Ascendientes con derecho

El importe se compone por ascendiente: 197 euros por el coeficiente del art. 4.Cinco y dividido
entre los contribuyentes con derecho a ese ascendiente, todo en `decimal`, y la suma se convierte a
`money` una sola vez (decisión 9). Las cuatro condiciones —edad y grado, convivencia de al menos la
mitad del período, renta anual no superior a 8.000 euros y ausencia de declaración con rentas
superiores a 1.800 euros— filtran la lista; el ascendiente que no las cumple no devenga importe y no
impide el de los demás. El grado es el del ADR 005 §19: de 65 a 74 años cumplidos hace falta el 65 %,
o el 33 % con la discapacidad intelectual o mental reconocida de manera permanente, y con 75 años o
más el grado no importa. El importe nunca es negativo, por dos vías y las dos en `decimal`: el máximo
de cada sumando, para que un coeficiente fuera de dominio no reste del importe de los demás, y la
regla base de importe cero del límite de base liquidable, que concede la `exception` positiva del
párrafo primero (ADR 003 §4.1 y ADR 005 §19).

```catala
scope ValenciaAscendantsDeduction:
  # Art. 4.Uno.h), párrafo primero y reglas 1.ª a 3.ª: cada ascendiente devenga 197 euros por el
  # coeficiente del art. 4.Cinco —cuantía fija, ADR 005 §12— divididos entre los contribuyentes con
  # derecho a él «por partes iguales», y solo si cumple las cuatro condiciones del precepto. La
  # edad se calcula a la fecha de devengo con `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF y
  # regla 3.ª); «ascendientes mayores de 75 años» son 75 cumplidos o más y con esa edad el grado no
  # importa, y «mayores de 65 años» exigen un grado igual o superior al 65 % o un grado de
  # discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %, que
  # es el dato propio `permanent_intellectual_or_mental_disability` de la estructura (ADR 005 §19 y
  # decisión 11). Las rentas del ascendiente se comparan con 8.000 euros en `money` porque el texto
  # dice «no … superiores a 8.000 euros» (ADR 003 §1.1 y §3.b), y la regla 2.ª es la negación
  # literal de su supuesto —declarar con rentas superiores a 1.800 euros— dentro del filtro de la
  # lista, no una condición negativa que esquive un `Conflict` (`AGENTS.md` §1.2). El divisor se
  # acota a 1 porque la precondición «>= 1» es del llamador y un cero fuera de contrato no puede
  # llegar al denominador (ADR 003 §4.4). Todo se arrastra en `decimal` (decisión 9) y cada sumando
  # se acota en 0 antes de la suma (ADR 003 §4.1 y ADR 005 §19).
  definition qualifying_ascendant_amounts equals
    map each a among ascendants to
      (let ascendant_age equals
         (output of Fiscal_types.CompletedAge with {
           -- birth_date: a.ascendant_birth_date
           -- reference_date: accrual_date
         }).completed_age in
       if ((ascendant_age >= 75
            or (ascendant_age >= 65
                and (a.disability_level = AtLeast65
                     or (a.disability_level = Between33And65
                         and a.permanent_intellectual_or_mental_disability))))
           and a.cohabited_at_least_half_period
           and a.non_exempt_annual_income <= $8,000.00
           and not (a.files_declaration and a.declaration_income > $1,800.00))
       then
         Decimal.max of 0.0,
           ((197.0 * deduction_amount_coefficient)
             / (decimal of (Integer.max of (a.taxpayers_sharing_deduction, 1))))
       else 0.0)

  # Art. 4.Uno.h), párrafo primero, última oración: la deducción exige que la suma de la base
  # liquidable general y de la base liquidable del ahorro «no sea superior a los límites
  # establecidos en el párrafo primero del apartado Cuatro». Es la regla base del importe y la
  # concede en positivo la excepción de abajo, sin ningún `not` (`AGENTS.md` §1.2).
  label no_right_to_ascendants_deduction_art_4_uno_h
  definition ascendants_deduction equals $0

  # Art. 4.Uno.h), párrafo primero: «197 euros por cada ascendiente». La suma de los importes ya
  # repartidos se hace en `decimal` y la conversión a `money` es única, al final (ADR 003 §3.d.1);
  # sin ascendientes con derecho la suma vacía da `$0` y ningún sumando es negativo, así que el
  # total tampoco lo es (ADR 003 §4.1).
  label ascendants_deduction_art_4_uno_h
  exception no_right_to_ascendants_deduction_art_4_uno_h
  definition ascendants_deduction
  under condition general_income_limit_met
  consequence equals $1.00 * (Decimal.sum of qualifying_ascendant_amounts)
```
