> Module Valencia_rental_income_deduction
> Using Fiscal_types

# Ley 13/1997 (Comunitat Valenciana) — Artículos 4.Uno.j) y 4.Dos. Deducción por obtención de rentas derivadas del arrendamiento de vivienda

Deducción del 5 % de los rendimientos íntegros del arrendamiento de vivienda en la cuota íntegra
autonómica valenciana, con la base acotada en 3.300 euros anuales y sujeta a los cuatro requisitos
que enumera la letra y a la atestación de patrimonio del apartado Dos.

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`, líneas 408 a 418 y 772). La nota de consolidación del
artículo alcanza a las letras c), h), i), l), n) y z) del apartado uno —lo modifica el art. 82.1 de
la Ley 3/2026—, así que no hay redacción posterior que excluir ni en la letra j) ni en el apartado
Dos.

Decisiones de modelado que el texto del artículo no cierra y que se aplican aquí:

1. **Un solo `scope` para la letra j) y la atestación del apartado Dos.** El apartado Dos no concede
   nada por sí solo: condiciona «la aplicación de las deducciones recogidas en las letras j, k, l, m
   y o» a que el patrimonio comprobado crezca, al menos, en la cuantía de las inversiones
   realizadas. El hecho entra como atestación del llamador (`wealth_increase_covers_investment`): el
   «importe comprobado del patrimonio» es el resultado de un procedimiento de comprobación que no
   está en `sources/` y, por tanto, no se recalcula (ADR 003 §4.2).
2. **Los cuatro requisitos del número se exigen a la vez.** «siempre que se cumplan los requisitos
   siguientes» es una conjunción, de modo que el incumplimiento de uno solo deja la deducción en
   `$0`. Se modela con una regla base de importe `$0` con su `label` y una sola `exception` cuya
   condición es la conjunción positiva de los requisitos, así que el módulo no escribe ninguna
   condición `not` que silencie un `Conflict` (AGENTS.md §1.2) ni deja dos excepciones hermanas
   sobre la misma definición (ADR 003 §4.3).
3. **El requisito 2.º es el umbral en años de la letra y se mide en meses.** «una duración inferior
   a tres años» es `previous_lease_duration_months < 36` (ADR 003 §1.1: «inferior a» es el operador
   estricto y el valor exacto queda fuera), así que a 35 meses la persona inquilina tiene que ser
   distinta de la del contrato anterior y a 36 ya no se exige. El supuesto de hecho del número 2.º
   es que «la vivienda hubiese estado arrendada con anterioridad», de modo que con una duración de
   0 meses —la vivienda no se ha arrendado nunca— el número no se activa y no hay inquilino anterior
   con el que comparar; los meses llegan contados desde el contrato anterior, con la precondición
   «>= 0» del llamador y 0 como «sin arrendamiento previo» (ADR 003 §4.4), porque el precepto no
   dice cómo se computa una fracción de mes.
4. **La cabecera de la letra y el requisito 3.º comparten un solo booleano.** «cuya renta no supere
   el precio de referencia de los alquileres privados de la Comunitat Valenciana» y «La renta
   mensual pactada no supere el precio de referencia» comparan la misma renta con el mismo índice;
   el precio de referencia no está en `sources/` y entra resuelto en
   `monthly_rent_within_reference_price` (ADR 003 §4.2).
5. **El tope de 3.300 euros es una cota de la base, no del importe deducible.** «La base máxima
   anual de esta deducción se establece en 3.300 euros» acota los rendimientos íntegros deducibles
   y el 5 % se aplica después del tope, de modo que la deducción no puede exceder de 165 euros. El
   tope se expresa con `Money.min` sobre `money` y un literal sin fracción de céntimo, así que no
   introduce ningún redondeo (ADR 003 §3.b).
6. **Redondeo único (ADR 003 §3.d.1).** La base topada se arrastra en `money` exacto y el 5 % se
   compone en `decimal`, con una sola conversión a `money` al final: nunca dos productos
   encadenados sobre `money`. El suelo en `0.0` acota la salida en `$0` para que unos rendimientos
   negativos del llamador no devuelvan una deducción negativa, porque toda deducción en cuota es
   una minoración (ADR 003 §4.1).
7. **El coeficiente del apartado Cinco no alcanza a la letra j).** El apartado Cinco.1 reduce «los
   importes y límites de deducción» solo «en los supuestos a los que se refiere el párrafo primero
   del apartado cuatro», y esa enumeración —a).1 y .2, b), c), d) para la familia numerosa general,
   e).2, f).3, g), h), i).6, k), l), n).4, ñ).3, u).4, v).3, w).2, y).1 y ab).2— no incluye la letra
   j). La deducción se publica, por tanto, en su importe legal y sin coeficiente: el `scope` no
   recibe ni la base liquidable ni la minoración, que es lo que recoge la spec congelada.

## Artículo 4.Uno.j). Deducción por obtención de rentas derivadas del arrendamiento de vivienda

j) Por obtención de rentas derivadas de arrendamientos de vivienda, cuya renta no supere el precio de referencia de los alquileres privados de la Comunitat Valenciana: el 5 % de los rendimientos íntegros en el periodo impositivo, siempre que se cumplan los requisitos siguientes:

1\) El rendimiento íntegro derive de contratos de arrendamiento de vivienda, de conformidad con la legislación de arrendamientos urbanos, iniciados durante el periodo impositivo.

2\) En el caso de que la vivienda hubiese estado arrendada con anterioridad por una duración inferior a tres años, la persona inquilina no coincida con la establecida en el contrato anterior.

3\) La renta mensual pactada no supere el precio de referencia de los alquileres privados de la Comunitat Valenciana.

4\) Se haya constituido antes de la finalización del periodo impositivo el depósito de la fianza a la que se refiere la legislación de arrendamientos urbanos, a favor de la Generalitat.

La base máxima anual de esta deducción se establece en 3.300 euros.

## Artículo 4.Dos. Requisito de patrimonio de las letras j, k, l, m y o

Dos. La aplicación de las deducciones recogidas en las letras j, k, l, m y o del apartado uno precedente requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el periodo impositivo exceda del valor que arrojase su comprobación al comienzo del mismo en, al menos, la cuantía de las inversiones realizadas. A estos efectos, no se computarán los incrementos o disminuciones de valor experimentados durante el citado periodo impositivo por los bienes que al final del mismo sigan formando parte del patrimonio del contribuyente. Asimismo, la base de las deducciones a las que se refieren los números 2 y 3 de la letra q, la letra r y la letra s del citado apartado uno no podrá superar el 30 por cien de la base liquidable del contribuyente.

## El `scope` del ticket

La `catala-metadata` es la congelada por el Planner para `docs/wave2_backlog/comunitat_valenciana.json`
(ticket `W2-CV-09`, huella `e98ebc38b0363c6c72d5ea02e175b594f81de4ea3c7992b15d9fa33d4d41be60`) y se
reproduce completa y sin cambios.

```catala-metadata
declaration scope ValenciaRentalIncomeDeduction:
  # Art. 4.Uno.j): «el 5 % de los rendimientos íntegros en el periodo impositivo», con los
  # requisitos del precepto: contrato iniciado en el período, renta mensual que no supere el
  # precio de referencia y fianza depositada a favor de la Generalitat antes de que termine.
  input gross_rental_income content money
  input contract_started_in_period content boolean
  input monthly_rent_within_reference_price content boolean
  input deposit_paid_to_generalitat content boolean
  # Art. 4.Uno.j).2: «En el caso de que la vivienda hubiese estado arrendada con anterioridad por
  # una duración inferior a tres años, la persona inquilina no coincida con la establecida en el
  # contrato anterior».
  input previous_lease_duration_months content integer
  input tenant_differs_from_previous_contract content boolean
  # Art. 4.Dos: «La aplicación de las deducciones recogidas en las letras j, k, l, m y o ...
  # requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el periodo
  # impositivo exceda del valor que arrojase su comprobación al comienzo del mismo en, al menos,
  # la cuantía de las inversiones realizadas».
  input wealth_increase_covers_investment content boolean
  # Art. 4.Uno.j), último párrafo: «La base máxima anual de esta deducción se establece en 3.300
  # euros».
  internal deductible_rental_income content money
  output rental_income_deduction content money
```

## El cálculo de la deducción

La base se acota primero con el tope legal, que es exacto, y el 5 % se aplica después en `decimal`
con una sola conversión a `money` (decisiones 5 y 6). La deducción solo se devenga cuando concurren
a la vez los cuatro requisitos del número —contrato iniciado en el período, duración previa y
persona inquilina del número 2.º, precio de referencia y fianza— y la atestación del apartado Dos
(decisión 2).

```catala
scope ValenciaRentalIncomeDeduction:
  # Art. 4.Uno.j), párrafo último: «La base máxima anual de esta deducción se establece en 3.300
  # euros». Es una cota de la BASE —los rendimientos íntegros deducibles—, no un límite del importe
  # deducible: el 5 % se aplica después del tope, que por eso no llega a 165 euros de deducción
  # máxima (decisión 5 y ADR 003 §3.b).
  definition deductible_rental_income equals
    Money.min of gross_rental_income, $3,300.00

  # Art. 4.Uno.j) y 4.Dos: sin los cuatro requisitos del número y sin la atestación de patrimonio
  # del apartado Dos no hay deducción (decisión 2). La regla base no niega ningún supuesto con una
  # condición negativa: la concede la excepción, que es la que enumera los requisitos.
  label no_right_to_rental_income_deduction_art_4_uno_j
  definition rental_income_deduction equals $0

  # Art. 4.Uno.j): «siempre que se cumplan los requisitos siguientes» —contrato de arrendamiento de
  # vivienda iniciado en el período impositivo (1.º), persona inquilina distinta de la del contrato
  # anterior cuando la vivienda estuvo arrendada menos de tres años (2.º), renta mensual que no
  # supere el precio de referencia (3.º) y fianza depositada a favor de la Generalitat antes de que
  # termine el período (4.º)—, más la atestación del art. 4.Dos. El requisito 2.º se cumple con una
  # duración previa de 36 meses o más —«inferior a tres años» es el operador estricto, ADR 003
  # §1.1—, con un inquilino distinto del contrato anterior o con 0 meses de arrendamiento previo,
  # que es el caso en que el supuesto de hecho del número («hubiese estado arrendada con
  # anterioridad») no se da (decisión 3). El 5 % se arrastra en `decimal` sobre la base ya topada y
  # la conversión a `money` es única (decisión 6 y ADR 003 §3.d.1); el suelo en `0.0` acota la
  # deducción en `$0`, porque una deducción en cuota no puede ser negativa (ADR 003 §4.1).
  label rental_income_deduction_art_4_uno_j
  exception no_right_to_rental_income_deduction_art_4_uno_j
  definition rental_income_deduction
  under condition
    contract_started_in_period
    and monthly_rent_within_reference_price
    and deposit_paid_to_generalitat
    and wealth_increase_covers_investment
    and (previous_lease_duration_months <= 0
         or previous_lease_duration_months >= 36
         or tenant_differs_from_previous_contract)
  consequence equals
    Money.max of $0,
      ($1.00 * (5% * decimal of (deductible_rental_income)))
```
