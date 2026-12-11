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
(ticket `W2-CV-07`, huella `e2f8523f928e1d7cc0089f73d53fd430704c6debd6f7d451f57ed598c6f4eef0`) y se
reproduce aquí completa y sin cambios, con su sub-estructura `ValenciaAscendantWithDeduction`.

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
9. **Redondeo único (ADR 003 §3.d.1 y `AGENTS.md` §5.4).** En la letra g) hay un solo producto y
   por tanto un solo redondeo: `$197.00 * deduction_amount_coefficient`. En la letra h) la cadena de
   cada ascendiente —197 euros por el coeficiente y por el reparto entre declarantes— se arrastra
   entera en `decimal` (`qualifying_ascendant_amounts`), se suma también en `decimal` y se convierte
   a `money` una sola vez con `$1.00 * (…)`, que es el patrón ya fusionado en las demás comunidades
   y lo que manda el ADR 003 §3.d.1 para una magnitud compuesta. La nota de redondeo del ticket
   dice «una sola vez por sumando»: se lee como que la cadena de cada sumando no lleva ningún
   redondeo intermedio, y la conversión única se hace sobre el total, exactamente igual que en
   `Valencia_birth_and_foster_deductions` (W2-CV-04). Redondear cada sumando por separado diferiría
   un céntimo cuando el reparto entre declarantes no es exacto; queda en las dudas del cierre.
10. **Acotación a `$0` (ADR 003 §4.1).** Una deducción en cuota es una minoración y su importe nunca
    es negativo. Ninguna de las dos salidas puede serlo con las cuantías legales —197 euros por el
    coeficiente del art. 4.Cinco, que está en `[0, 1]`, y por un divisor `>= 1`—, así que el módulo
    no recorta con `Money.max`: un coeficiente o un reparto fuera de dominio son un error del
    llamador (ADR 003 §4.4) y se ven en el resultado.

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

El grado del 33 % de la letra h) no distingue entre la discapacidad intelectual o mental reconocida de
manera permanente y las demás: `Fiscal_types.DisabilityLevel` solo separa «sin grado», «del 33 % al
65 %» y «65 % o más». Un ascendiente de 65 a 74 años con un grado del 33 % al 65 % acreditado cumple
la condición, sea cual sea la naturaleza de su discapacidad; un ascendiente de esa edad con un grado
inferior al 33 % no la cumple. La diferencia con la letra del precepto —que exige, por debajo del
65 %, que la discapacidad sea intelectual o mental y permanente— no se puede representar con la
estructura congelada y queda como duda abierta del ticket.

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

La regla general concede los 197 euros y las cuatro excepciones se encadenan en el orden del texto
—requisito de grado, requisito de edad, prestación exenta y límite de base liquidable— para que dos
supuestos que pueden concurrir no hagan saltar un `Conflict` (ADR 003 §4.3). Las tres primeras son
requisitos del propio precepto; la cuarta remite al párrafo primero del apartado Cuatro.

```catala
scope ValenciaDisabledTaxpayerDeduction:
  # Art. 4.Uno.g), párrafo primero: «197 euros por cada contribuyente». La letra es una deducción
  # de cuantía fija, así que el coeficiente del art. 4.Cinco multiplica el importe y no un límite
  # en euros (ADR 005 §12). Es el único producto de la cadena y, por tanto, el único redondeo
  # (ADR 003 §3.d.1).
  label disabled_taxpayer_deduction_art_4_uno_g
  definition disabled_taxpayer_deduction equals $197.00 * deduction_amount_coefficient

  # Art. 4.Uno.g), párrafo primero: «con un grado de discapacidad igual o superior al 33 %». El
  # grado acreditado es cualquier constructor de `Fiscal_types.DisabilityLevel` distinto de `None`
  # (decisión 1); el grado no se recalcula aquí.
  label disability_requirement_art_4_uno_g
  exception disabled_taxpayer_deduction_art_4_uno_g
  definition disabled_taxpayer_deduction
  under condition disability_level = None
  consequence equals $0

  # Art. 4.Uno.g), párrafo primero: «de edad igual o superior a 65 años» son 65 años cumplidos o
  # más (ADR 003 §1.3). `age_at_accrual` llega calculada con `Fiscal_types.CompletedAge` a la
  # fecha de devengo, como exige el párrafo tercero (decisión 2).
  label age_requirement_art_4_uno_g
  exception disability_requirement_art_4_uno_g
  definition disabled_taxpayer_deduction
  under condition age_at_accrual < 65
  consequence equals $0

  # Art. 4.Uno.g), párrafo segundo: «no procederá esta deducción si, como consecuencia de la
  # situación de discapacidad …, el contribuyente percibe algún tipo de prestación que … se halle
  # exenta». El hecho —la percepción y su exención— llega resuelto del llamador.
  label exempt_benefit_exclusion_art_4_uno_g
  exception age_requirement_art_4_uno_g
  definition disabled_taxpayer_deduction
  under condition receives_exempt_disability_benefit
  consequence equals $0

  # Art. 4.Uno.g), párrafo primero, última oración: la deducción procede «siempre que la suma de la
  # base liquidable general y de la base liquidable del ahorro … no sea superior a los límites
  # establecidos en el párrafo primero del apartado Cuatro». El límite llega ya resuelto desde
  # `Valencia_deduction_limits.ValenciaDeductionsIncomeLimits` (W2-CV-03). El `not` no esquiva
  # ningún `Conflict`: la entrada es el resultado del test del precepto y esta excepción es su otra
  # rama («no sea superior a»).
  label income_limit_art_4_uno_g
  exception exempt_benefit_exclusion_art_4_uno_g
  definition disabled_taxpayer_deduction
  under condition not general_income_limit_met
  consequence equals $0
```

## Letra h). Ascendientes con derecho

El importe se compone por ascendiente: 197 euros por el coeficiente del art. 4.Cinco y dividido
entre los contribuyentes con derecho a ese ascendiente, todo en `decimal`, y la suma se convierte a
`money` una sola vez (decisión 9). Las cuatro condiciones —edad y grado, convivencia de al menos la
mitad del período, renta anual no superior a 8.000 euros y ausencia de declaración con rentas
superiores a 1.800 euros— filtran la lista; el ascendiente que no las cumple no devenga importe y no
impide el de los demás.

```catala
scope ValenciaAscendantsDeduction:
  # Art. 4.Uno.h), párrafo primero y reglas 1.ª a 3.ª: cada ascendiente devenga 197 euros por el
  # coeficiente del art. 4.Cinco —cuantía fija, ADR 005 §12— divididos entre los contribuyentes con
  # derecho a él «por partes iguales», y solo si cumple las cuatro condiciones del precepto. La
  # edad se calcula a la fecha de devengo con `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF y
  # regla 3.ª); «mayores de 75 años» y «mayores de 65 años» son 75 y 65 años cumplidos o más
  # (ADR 002, ADR 003 §1.3). Las rentas del ascendiente se comparan con 8.000 euros en `money`
  # porque el texto dice «no … superiores a 8.000 euros» (ADR 003 §1.1 y §3.b), y la regla 2.ª es
  # la negación literal de su supuesto —declarar con rentas superiores a 1.800 euros—, no una
  # condición negativa para esquivar un `Conflict` (AGENTS.md §1.2). El divisor se acota a 1
  # porque la precondición «>= 1» es del llamador y un cero fuera de contrato no puede llegar al
  # denominador (ADR 003 §4.4). Todo se arrastra en `decimal` (decisión 9).
  definition qualifying_ascendant_amounts equals
    map each a among ascendants to
      (let ascendant_age equals
         (output of Fiscal_types.CompletedAge with {
           -- birth_date: a.ascendant_birth_date
           -- reference_date: accrual_date
         }).completed_age in
       if ((ascendant_age >= 75
            or (ascendant_age >= 65 and a.disability_level != None))
           and a.cohabited_at_least_half_period
           and a.non_exempt_annual_income <= $8,000.00
           and not (a.files_declaration and a.declaration_income > $1,800.00))
       then
         (197.0 * deduction_amount_coefficient)
           / (decimal of (Integer.max of (a.taxpayers_sharing_deduction, 1)))
       else 0.0)

  # Art. 4.Uno.h), párrafo primero: «197 euros por cada ascendiente». La suma de los importes ya
  # repartidos se hace en `decimal` y la conversión a `money` es única, al final (ADR 003 §3.d.1);
  # sin ascendientes con derecho la suma vacía da `$0`.
  label ascendants_deduction_art_4_uno_h
  definition ascendants_deduction equals
    $1.00 * (Decimal.sum of qualifying_ascendant_amounts)

  # Art. 4.Uno.h), párrafo primero, última oración: la deducción exige que la suma de la base
  # liquidable general y de la base liquidable del ahorro «no sea superior a los límites
  # establecidos en el párrafo primero del apartado Cuatro». El límite llega resuelto desde
  # `Valencia_deduction_limits.ValenciaDeductionsIncomeLimits` (W2-CV-03) y el `not` es su otra
  # rama, igual que en la letra g).
  label income_limit_art_4_uno_h
  exception ascendants_deduction_art_4_uno_h
  definition ascendants_deduction
  under condition not general_income_limit_met
  consequence equals $0
```
