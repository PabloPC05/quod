> Module Madrid_foster_care_deductions
> Using Fiscal_types

# W2-M-06 — Deducción por acogimiento familiar de menores y por acogimiento no remunerado de mayores de 65 años y/o con discapacidad (arts. 6 y 7)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado.
La última modificación de los dos artículos es la del art. único.8 y 9 de la Ley 13/2023, de 15 de
diciembre, con efectos desde el 1 de enero de 2023, y el fichero no contiene texto posterior en el
cuerpo (`sources/README.md`).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-06`, huella
`0dc288cab9f1d83fe513244f6474013707b190322de5401dc252e0d5f95485ca`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration structure MadridFosteredMinor:
  data foster_care_days content integer
  data adopted_during_period content boolean
  data taxpayers_sharing_deduction content integer

declaration structure MadridFosteredPerson:
  data age content integer
  data disability_level content Fiscal_types.DisabilityLevel
  data foster_care_days content integer
  data received_regional_grants content boolean
  data relationship_degree content integer
  data taxpayers_sharing_deduction content integer

declaration scope MadridFamilyFosterCareDeduction:
  # Art. 6.1 y 6.2: 618,60 euros por el primer menor, 773,25 por el segundo y
  # 927,90 por el tercero y siguientes, con más de 183 días de acogimiento.
  input fostered_minors content list of MadridFosteredMinor
  # Art. 18.1: límite de base imponible de las deducciones de los arts. 6 y 7.
  input articles_6_7_8_income_limit_met content boolean
  internal qualifying_minors content list of MadridFosteredMinor
  internal amount_per_minor content list of decimal
  output family_foster_care_deduction content money

declaration scope MadridUnpaidElderlyFosterCareDeduction:
  # Art. 7.1: 1.546,50 euros por persona acogida; el art. 7.2 excluye al
  # acogido mayor de 65 años con parentesco de grado igual o inferior al cuarto.
  input fostered_persons content list of MadridFosteredPerson
  # Art. 18.1: límite de base imponible de las deducciones de los arts. 6 y 7.
  input articles_6_7_8_income_limit_met content boolean
  internal qualifying_persons content list of MadridFosteredPerson
  internal amount_per_person content list of decimal
  output unpaid_elderly_foster_care_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El número de orden del art. 6.1 es la posición en la lista del llamador.** Las cuantías de las
   letras a) a c) —618,60, 773,25 y 927,90 euros— se aplican al primer, segundo y tercer menor «o
   sucesivo» en régimen de acogimiento familiar. La lista `fostered_minors` llega ordenada por el
   llamador y el ordinal se toma de la posición en la lista ya depurada, no de ningún dato del
   menor: el art. 6.1 no define ningún otro criterio de ordenación.
2. **«Más de ciento ochenta y tres días» es `> 183`.** La fórmula del BOE es «más de» y la tabla de
   `docs/ADR/003-convenciones-de-modelado.md` §1.1 la traduce a `> U`: los 183 días exactos no dan
   derecho ni cuentan para el número de orden del art. 6.2. Un `foster_care_days` negativo o menor
   que 184 deja al menor fuera de la deducción sin recortarlo a nada: es un dato del llamador que el
   *scope* no corrige (ADR 003 §4.4).
3. **El menor adoptado en el período no computa ni genera deducción.** El art. 6.2 dispone que «en
   ningún caso, se computarán los menores que hayan sido adoptados durante dicho período impositivo
   por el contribuyente» y el art. 6.3 niega la deducción del art. 6 al acogimiento familiar
   preadoptivo en que se produce la adopción, sin perjuicio de la deducción del art. 4. El booleano
   `adopted_during_period` aplica las dos reglas a la vez: el menor no entra en `qualifying_minors`,
   de modo que tampoco desplaza el ordinal de los demás. Ver la duda 4 del cierre sobre el supuesto
   que la spec congelada no distingue.
4. **El prorrateo «por partes iguales» es un dato del llamador.** El art. 6.4 y el art. 7.3 prorratean
   el importe entre los contribuyentes con derecho «si optaran por tributación individual», y la
   `catala-metadata` congelada no recibe `filing_mode`: el número de contribuyentes entra ya resuelto
   en `taxpayers_sharing_deduction`, que vale 1 cuando no hay prorrateo. Es una precondición (entero
   ≥ 1) y la división se protege con `Integer.max of (…, 1)`, la misma guarda de `Minimo_personal` y
   de `Madrid_descendantsAllowance`, para que un valor fuera de contrato no divida por cero.
5. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** Las cuantías del art. 6.1, del art. 7.1 y el
   prorrateo de los arts. 6.4 y 7.3 se componen **en `decimal`** en los internos `amount_per_minor` y
   `amount_per_person`, y la deducción se convierte a `money` una sola vez con
   `$1.00 * (Decimal.sum of …)`. Dos divisiones encadenadas sobre `money` redondearían por persona y
   se apartarían del céntimo de la AEAT.
6. **Las cuantías son sumandos fijos, no umbrales de comparación.** 618,60, 773,25, 927,90 y
   1.546,50 euros se suman y se prorratean; no se comparan con ninguna base, así que no hay operador
   de desigualdad que elegir ni frontera de céntimo que desplazar. Lo que sí es un umbral es el
   número de días (183) y, en el art. 7, la edad (65 años) y el grado de discapacidad (33 por 100).
7. **La edad del art. 7.1 es la edad cumplida.** «Mayor de sesenta y cinco años» es
   `age >= 65` (ADR 002, integrado en `docs/ADR/003-convenciones-de-modelado.md` §1.3): 65 años
   exactos dan derecho. El dato llega como entero porque la `catala-metadata` congelada no recibe la
   fecha de nacimiento ni la de devengo; el llamador lo calcula con `Fiscal_types.CompletedAge` a la
   fecha de devengo (art. 61.3.ª LIRPF, ADR 001 y ADR 003 §2.4).
8. **«Discapacidad igual o superior al 33 por 100» es `DisabilityLevel` distinto de `None`.** Es la
   lectura que fija el art. 60.3 LIRPF y que ya usan `Minimo_personal` y `Galicia_minimum`: el grado
   acreditado se recibe con la enumeración de `Fiscal_types`, no con un porcentaje suelto, porque la
   `catala-metadata` congelada no tiene campo de porcentaje.
9. **La exclusión del art. 7.2 es del perímetro de personas con derecho y solo alcanza a los mayores
   de 65 años.** «No se podrá practicar la presente deducción en el supuesto de acogimiento de
   mayores de sesenta y cinco años, cuando el acogido esté ligado al contribuyente por un vínculo de
   parentesco de consanguinidad o de afinidad de grado igual o inferior al cuarto» se aplica en el
   filtro de `qualifying_persons`, con el grado entre 1 y 4 y la edad de 65 años o más como únicos
   presupuestos: una persona con discapacidad menor de 65 años ligada por parentesco de grado igual o
   inferior al cuarto **sí** genera derecho, porque el precepto limita la exclusión al supuesto de
   acogimiento de mayores de 65 años. El grado entra como `relationship_degree`, con la precondición
   del llamador documentada en el comentario del alcance.
10. **El límite de base imponible del art. 18.1 no se recalcula aquí.** Llega resuelto como el
    booleano `articles_6_7_8_income_limit_met` de `Madrid_deduction_limits.MadridDeductionsIncomeLimits`
    (ticket W2-M-17), que es el que suma la base imponible general y la del ahorro y compara con
    26.414,22 euros en tributación individual y 37.322,20 en conjunta. Se aplica como `exception`
    encadenada de la regla general, nunca como condición negativa de la regla base.
11. **La lista vacía da `$0.00` sin regla aparte.** `Decimal.sum` de una lista vacía es cero, así que
    ni el art. 6 ni el art. 7 necesitan un supuesto de «ningún menor o persona acogida». Una lista
    con un solo elemento que cumpla los requisitos da exactamente la cuantía de su ordinal.

## Artículo 6. Deducción por acogimiento familiar de menores.

1\. Los contribuyentes podrán deducir, por cada menor en régimen de acogimiento familiar simple, permanente o preadoptivo, administrativo o judicial, siempre que convivan con el menor durante más de ciento ochenta y tres días del período impositivo, las siguientes cantidades:

a) 618,60 euros si se trata del primer menor en régimen de acogimiento familiar.

b) 773,25 euros si se trata del segundo menor en régimen de acogimiento familiar.

c) 927,90 euros si se trata del tercer menor en régimen de acogimiento familiar o sucesivo.

2\. A efectos de determinación del número de orden del menor acogido solamente se computarán aquellos menores que hayan permanecido en dicho régimen durante más de ciento ochenta y tres días del período impositivo. En ningún caso, se computarán los menores que hayan sido adoptados durante dicho período impositivo por el contribuyente.

3\. No dará lugar a esta deducción el supuesto de acogimiento familiar preadoptivo cuando se produjera la adopción del menor durante el período impositivo, sin perjuicio de la aplicación de la deducción establecida en el artículo 4 de esta ley.

4\. En el supuesto de acogimiento de menores por matrimonios o uniones de hecho, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos si optaran por tributación individual.

El art. 6.1 fija la cuantía por menor acogido —618,60 euros el primero, 773,25 el segundo y 927,90 el
tercero y sucesivos— y la condición de convivencia de más de 183 días del período impositivo. El
art. 6.2 depura el número de orden: solo computan los menores que han permanecido en el régimen más de
183 días y, en ningún caso, los adoptados durante el período. El art. 6.3 niega la deducción al
acogimiento preadoptivo en que se produce la adopción, y el art. 6.4 prorratea el importe por partes
iguales entre los cónyuges o miembros de la unión de hecho que tributen individualmente. La lista de
menores llega del llamador —el `scope` no califica el régimen de acogimiento, que el art. 6.1 enumera
como simple, permanente, preadoptivo, administrativo o judicial— y la cuantía de cada uno depende solo
de su posición entre los que tienen derecho.

```catala
scope MadridFamilyFosterCareDeduction:
  # Art. 6.1 y 6.2: solo generan la deducción y solo cuentan para el número de orden
  # los menores que han permanecido en régimen de acogimiento familiar más de
  # ciento ochenta y tres días del período impositivo («más de» es `>`, ADR 003
  # §1.1: los 183 exactos quedan fuera) y que no han sido adoptados en el período.
  # Las dos condiciones negativas son literales del precepto —«En ningún caso, se
  # computarán los menores que hayan sido adoptados durante dicho período
  # impositivo» (art. 6.2) y «No dará lugar a esta deducción el supuesto de
  # acogimiento familiar preadoptivo cuando se produjera la adopción del menor
  # durante el período impositivo» (art. 6.3)— y no silencian ningún `Conflict`:
  # el art. 6 no tiene dos reglas que concedan la misma deducción, sino un perímetro
  # de menores con derecho que este filtro delimita (AGENTS.md §1.2).
  label qualifying_minors_art_6_1
  definition qualifying_minors equals
    list of minor among fostered_minors such that
      minor.foster_care_days > 183 and not minor.adopted_during_period

  # Art. 6.1, letras a) a c): 618,60 euros si es el primer menor, 773,25 si es el
  # segundo y 927,90 si es el tercero o sucesivo. El ordinal es la posición en la
  # lista ya depurada por el art. 6.2 (decisión 1). Art. 6.4: el importe se
  # prorratea por partes iguales entre los contribuyentes con derecho, con el
  # divisor acotado a 1 para que un dato fuera de contrato no divida por cero. La
  # cadena se lleva en `decimal` —cuantía y prorrateo— y la conversión a `money` es
  # única, al final (ADR 003 §3.c.1).
  definition amount_per_minor equals
    map each position among
      (List.sequence of 1, ((number of qualifying_minors) + 1)) to
      (let slot equals List.nth_element of qualifying_minors, position in
       match slot with pattern
       # La rama `Absent` no se alcanza —el ordinal siempre existe en la lista— y
       # solo cierra el tipo del `optional`.
       -- Absent: 0.0
       -- Present content minor:
         (if position = 1 then 618.60
          else if position = 2 then 773.25
          else 927.90)
         / (decimal of (Integer.max of (minor.taxpayers_sharing_deduction, 1))))

  # Art. 6.1 a 6.4: la deducción es la suma de las cuantías de los menores con
  # derecho, con un solo redondeo al céntimo (ADR 003 §3.c.1). Una lista vacía —ningún
  # menor en acogimiento familiar más de 183 días— da $0.00 sin regla aparte.
  label family_foster_care_deduction_art_6_1
  definition family_foster_care_deduction equals
    $1.00 * (Decimal.sum of amount_per_minor)

  # Art. 18.1, párrafo primero: «Solo tendrán derecho a la aplicación de las
  # deducciones establecidas en los artículos 6, 7 y 8 aquellos contribuyentes cuya
  # base imponible ... no sea superior a 26.414,22 euros en tributación individual o
  # a 37.322,20 euros en tributación conjunta». El límite llega ya resuelto desde
  # `Madrid_deduction_limits.MadridDeductionsIncomeLimits` (ticket W2-M-17). El `not`
  # no esquiva ningún `Conflict`: la entrada es el resultado del test del precepto y
  # esta excepción es su otra rama («no sea superior a»).
  label articles_6_7_8_income_limit_art_18_1
  exception family_foster_care_deduction_art_6_1
  definition family_foster_care_deduction
  under condition not articles_6_7_8_income_limit_met
  consequence equals $0
```

## Artículo 7. Deducción por acogimiento no remunerado de mayores de sesenta y cinco años y/o con discapacidad.

1\. Los contribuyentes podrán deducir 1.546,50 euros por cada persona mayor de sesenta y cinco años o con discapacidad igual o superior al 33 por 100, que conviva con el contribuyente durante más de ciento ochenta y tres días al año en régimen de acogimiento sin contraprestación, cuando no diera lugar a la obtención de ayudas o subvenciones de la Comunidad de Madrid.

2\. No se podrá practicar la presente deducción en el supuesto de acogimiento de mayores de sesenta y cinco años, cuando el acogido esté ligado al contribuyente por un vínculo de parentesco de consanguinidad o de afinidad de grado igual o inferior al cuarto.

3\. Cuando la persona acogida genere el derecho a la deducción para más de un contribuyente simultáneamente, el importe de la misma se prorrateará por partes iguales en la declaración de cada uno de ellos si optaran por tributación individual.

El art. 7.1 concede 1.546,50 euros por cada persona acogida que sea mayor de 65 años o tenga una
discapacidad igual o superior al 33 por 100, conviva con el contribuyente más de 183 días al año en
régimen de acogimiento sin contraprestación y cuyo acogimiento no haya dado lugar a ayudas o
subvenciones de la Comunidad de Madrid. El art. 7.2 excluye el acogimiento de mayores de 65 años en
que el acogido está ligado al contribuyente por consanguinidad o afinidad de grado igual o inferior al
cuarto, y el art. 7.3 prorratea el importe por partes iguales cuando la persona genera el derecho para
más de un contribuyente. El certificado que el art. 18.4.b) exige para aplicar la deducción es un
requisito formal, no un dato del cálculo.

```catala
scope MadridUnpaidElderlyFosterCareDeduction:
  # Art. 7.1: personas acogidas con derecho a la deducción. Son las que conviven con el
  # contribuyente más de ciento ochenta y tres días al año («más de» es `>`, ADR 003
  # §1.1: los 183 exactos quedan fuera) en régimen de acogimiento sin contraprestación,
  # son mayores de 65 años —edad cumplida ≥ 65, ADR 002 y ADR 003 §1.3— o tienen una
  # discapacidad igual o superior al 33 por 100 (`DisabilityLevel` distinto de `None`,
  # art. 60.3 LIRPF), y cuyo acogimiento no ha dado lugar a ayudas o subvenciones de la
  # Comunidad de Madrid. La condición negativa de las ayudas es literal del precepto
  # —«cuando no diera lugar a la obtención de ayudas o subvenciones de la Comunidad de
  # Madrid»— y no silencia ningún `Conflict`: el art. 7 no tiene dos reglas que concedan
  # la misma deducción, sino un perímetro de personas con derecho que este filtro
  # delimita (AGENTS.md §1.2).
  #
  # Art. 7.2: «No se podrá practicar la presente deducción en el supuesto de acogimiento
  # de mayores de sesenta y cinco años, cuando el acogido esté ligado al contribuyente
  # por un vínculo de parentesco de consanguinidad o de afinidad de grado igual o
  # inferior al cuarto». La exclusión se limita a ese supuesto, de modo que una persona
  # con discapacidad menor de 65 años ligada por parentesco de grado igual o inferior al
  # cuarto sí genera derecho.
  #
  # `relationship_degree` es una precondición del llamador (ADR 003 §4.4): el grado de
  # consanguinidad o afinidad por el que el acogido está ligado al contribuyente, 0
  # cuando no existe vínculo y cualquier valor mayor que 4 cuando el vínculo excede del
  # cuarto grado. Solo los grados 1 a 4 activan la exclusión.
  label qualifying_persons_art_7_1
  definition qualifying_persons equals
    list of person among fostered_persons such that
      person.foster_care_days > 183
      and (person.age >= 65 or person.disability_level != None)
      and not person.received_regional_grants
      and (person.age < 65
           or person.relationship_degree < 1
           or person.relationship_degree > 4)

  # Art. 7.1 y 7.3: 1.546,50 euros por persona acogida, prorrateados por partes iguales
  # entre los contribuyentes con derecho, con el divisor acotado a 1 para que un valor
  # fuera de contrato no divida por cero. La cadena se lleva en `decimal` y la
  # conversión a `money` es única, al final (ADR 003 §3.c.1).
  definition amount_per_person equals
    map each person among qualifying_persons to
      (decimal of $1,546.50)
      / (decimal of (Integer.max of (person.taxpayers_sharing_deduction, 1)))

  # Art. 7.1: la deducción es la suma de las cuantías de las personas con derecho, con
  # un solo redondeo al céntimo (ADR 003 §3.c.1). Una lista vacía da $0.00 sin regla
  # aparte.
  label unpaid_elderly_foster_care_deduction_art_7_1
  definition unpaid_elderly_foster_care_deduction equals
    $1.00 * (Decimal.sum of amount_per_person)

  # Art. 18.1, párrafo primero: el mismo límite de base imponible de las deducciones de
  # los artículos 6, 7 y 8 llega resuelto desde
  # `Madrid_deduction_limits.MadridDeductionsIncomeLimits` (ticket W2-M-17). El `not` no
  # esquiva ningún `Conflict`: la entrada es el resultado del test del precepto y esta
  # excepción es su otra rama («no sea superior a»).
  label articles_6_7_8_income_limit_art_18_1
  exception unpaid_elderly_foster_care_deduction_art_7_1
  definition unpaid_elderly_foster_care_deduction
  under condition not articles_6_7_8_income_limit_met
  consequence equals $0
```
