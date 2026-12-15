> Module Lis_loss_offset
> Using Fiscal_types

# W4-IS-05 — Ley 27/2014 (LIS) — Artículo 26. Compensación de bases imponibles negativas

Texto literal copiado sin modificar de `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (norma
`LIS_27_2014` del `sources/MANIFEST.json`: `BOE-A-2014-12328`, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`, líneas 1478 a 1490 para los apartados 1 a 3 del
art. 26, líneas 1492 a 1510 para los apartados 4 y 5, y líneas 1422 a 1476 para el art. 25). El
apartado 5 se transcribe porque fija la prescripción de las bases que este módulo compensa, y el
art. 25 se transcribe porque el art. 26.1 lo nombra al definir la base imponible previa, aunque no
se modele.

El ticket modela los apartados 1 a 4 del art. 26 en un solo `scope`: la base imponible previa y el
saldo de bases negativas por ejercicio entran del llamador, y el *scope* decide cuánto se compensa
en el período y qué saldo queda. El art. 26.5 se cita y no se calcula (ADR 011 §10) y el art. 25
queda fuera del alcance de la oleada.

Decisiones de modelado que la letra de los artículos no cierra sola y que se aplican aquí:

1. **El importe compensado nunca supera la base imponible previa positiva** (ADR 025 §2.1). El
   párrafo primero dice que las bases negativas «podrán ser compensadas con las rentas positivas de
   los períodos impositivos siguientes»: con base previa `$0.00` o negativa no hay renta positiva con
   la que compensar y el importe compensado es `$0.00`, aunque el millón del párrafo segundo valga el
   millón entero. Ese párrafo dice cuántas bases negativas entran, no contra qué renta se compensan,
   y la lectura contraria dejaría la base del período en negativa —una base nueva que el propio art.
   26 obligaría a compensar en los períodos siguientes—.
2. **El tramo de quitas y esperas se compensa sin el 70 por ciento y sin el millón** (ADR 025 §2.2).
   El párrafo tercero tiene dos frases y las dos obligan: la limitación «no resultará de aplicación en
   el importe de las rentas correspondientes a quitas o esperas» y las bases compensadas con ellas «no
   se tendrán en consideración respecto del importe de 1 millón de euros». El techo tiene por tanto
   dos tramos: la quita, acotada solo en la base previa positiva porque no se puede compensar más
   renta de la que hay, y el resto de la base con el mayor del 70 por ciento y del millón. El millón
   queda entero para el tramo ordinario: restarle la quita sería modelar la primera frase e ignorar la
   segunda.
3. **El techo del párrafo primero es el mayor de los dos importes legales** (ADR 011 §4): el 70 por
   ciento de la base previa sujeta y el millón prorrateado. «En todo caso, se podrán compensar en el
   período impositivo bases imponibles negativas hasta el importe de 1 millón de euros» introduce un
   supuesto de compensación incondicional, no una ampliación del techo porcentual: acumular los dos
   importes dejaría el «en todo caso» sin efecto. Los dos son importes legales ya redondeados, así que
   el máximo no añade ningún redondeo (ADR 003 §3.c.2).
4. **El 70 por ciento se compone en una sola conversión a `money`.** La base sujeta al límite es la
   base previa menos las rentas de quitas y esperas del párrafo tercero, acotada en `$0`, y el
   producto por el 70 por ciento se hace en `decimal` con una única conversión al final (ADR 003
   §3.d), sin encadenar dos operaciones sobre `money`.
5. **El millón se prorratea con 365 días de denominador** (ADR 011 §7): el art. 26.2 dice «la
   proporción existente entre la duración del período impositivo respecto del año» y el
   art. 29.1 de la misma Ley declara ese denominador expresamente. La proporción se acota en
   `[0, 1]` (ADR 003 §3.e.2) y el divisor queda a salvo de cero acotando los días en `0`, que es lo
   que hace `Integer.max of (…, 0)`.
6. **El art. 26.3 exime solo el límite porcentual, no el millón** (ADR 025 §2.3). El apartado tres
   dice que «El límite establecido en el primer párrafo del apartado 1 … no resultará de aplicación»:
   la exención alcanza al 70 por ciento y no al «en todo caso» del párrafo segundo, de modo que en los
   tres primeros períodos con base positiva de una entidad de nueva creación el techo aplicable es el
   millón prorrateado. `offset_limit_applies` publica `false` en esos períodos porque la limitación
   del 70 por ciento no procede, y el techo sigue siendo el millón.
7. **El párrafo cuarto del art. 26.1 exime el apartado entero, no la renta disponible.** «El límite
   previsto en este apartado no se aplicará en el período impositivo en que se produzca la extinción
   de la entidad» se refiere a todo el apartado uno, así que en el período de extinción no hay techo
   porcentual ni millón; el techo aplicable es la base imponible previa positiva, porque sigue rigiendo
   el recorte del primer párrafo (nota 1). La excepción de la operación de reestructuración del
   Capítulo VII del Título VII viaja en el contrato de la entrada `period_is_entity_extinction`,
   porque el régimen fiscal especial no se modela en esta oleada.
8. **El art. 26.4 decide la no compensabilidad y no la cuantifica.** Cuando concurren la adquisición
   del art. 26.4.a), la participación previa inferior al 25 por ciento del art. 26.4.b) y alguna de
   las circunstancias del art. 26.4.c), las bases negativas «no podrán ser objeto de compensación»:
   `applied_loss_offset` es `$0`, el límite aplicable es `$0` y el saldo devuelto es el de entrada,
   sin cuantificar nada. La lectura del apartado cuatro es de todo o nada: el precepto no reparte la
   no compensabilidad entre ejercicios.
9. **Orden de aplicación y forma del saldo** (ADR 011 §5 y ADR 025 §2.4): primero las bases de
   generación más antigua, por año de generación, que es el único criterio que evita un resultado
   arbitrario y el que el contribuyente necesita para acreditar la antigüedad que el art. 26.5 le
   exige. El saldo se devuelve con una entrada por cada elemento de la lista de entrada, en el mismo
   orden, y un ejercicio totalmente consumido aparece con `$0.00` para no perder la correspondencia
   con la entrada. El importe compensado se descuenta una sola vez por ejercicio (ADR 025 §2.4.3) y
   el contrato del campo `pending_negative_bases` es «saldo pendiente de compensación por ejercicio
   de generación»: **un elemento por ejercicio**. Con ese contrato —el único que la spec congelada
   describe— el saldo de cada elemento es una **resta exacta**, `pendiente − compensado del
   ejercicio`, y el reparto por años «opera sobre `money` y solo suma y resta: no añade redondeos»,
   que es la nota de redondeo congelada del ticket. Si el llamador entrega dos o más entradas del
   mismo ejercicio (fuera de ese contrato) el importe del año se reparte a prorrata de su importe,
   porque el lenguaje no expone la posición del elemento en la lista (`AGENTS.md` §1.2 prohíbe
   inventar un orden que la entrada no lleva); ese reparto **sí puede redondear por elemento y no
   siempre conserva el total del ejercicio**: con tres bases de `$0.01` del mismo año y `$0.01`
   compensado el saldo exacto del año es `$0.02`, mientras que las tres entradas redondeadas a
   prorrata suman `$0.03`. Ese supuesto no se publica como cifra acreditada: el estado
   `pending_base_defect` de la nota 14 lo declara antes de consumir la lista.

   **Divergencia declarada con ADR 025 §2.4.3.** El ADR fija que, dentro de un mismo año, la
   compensación se imputa «en el orden de la lista», mientras que este módulo reparte a prorrata y no
   puede hacer otra cosa: la posición del elemento no es expresable con las operaciones de lista de
   Catala 1.3.2. Las dos lecturas dan importes distintos en cuanto el año tiene dos entradas
   desiguales y la compensación no agota el año (con `[$400,000.00; $400,000.00]` y `$400,000.00`
   compensados, el ADR manda `$0.00` y `$400,000.00` y el módulo da `$200,000.00` y `$200,000.00`), y
   las expectativas del Oracle del ticket asertan hoy la prorrata. Reconciliar las tres piezas —ADR,
   lenguaje y esperados del Oracle— no es de este rol: queda como duda de severidad `alta` con
   `needs_adr` en el cierre, y ni el caso de las tres entradas ni el de las dos entradas desiguales
   se asertan como conservación: los dos quedan rechazados por `pending_base_defect` y el de las tres
   entradas se asevera como rechazo en §10 del fichero de pruebas.
10. **Suelo de `$0` en cada sumando y en el resultado** (ADR 003 §4.1): cada base pendiente entra
   acotada en `$0` antes de sumar, la base sujeta al límite porcentual se acota en `$0`, el importe
   compensado se acota en `$0` y el saldo de cada ejercicio se acota en `$0` para que una base
   negativa de entrada no reste del resto.
11. **`offset_limit_applies` publica solo la procedencia del límite del primer párrafo** (ADR 025
   §2.5): `false` en los dos supuestos en que la limitación no procede —el período de extinción y los
   tres primeros períodos con base positiva de una entidad de nueva creación— y `true` en el resto,
   incluso cuando el saldo pendiente ya cabe bajo el techo. No publica si el techo llegó a recortar:
   eso se lee en `applied_loss_offset`.
12. **El art. 26.5 se cita y no se calcula** (ADR 011 §10): la prescripción de 10 años y la
    acreditación con la liquidación y la contabilidad son una carga probatoria del contribuyente y
    no un cálculo de este *scope*. La antigüedad de cada base entra en `generation_tax_year`, que es
    lo que el llamador necesita para acreditarla.
13. **El art. 25 no se modela.** La reserva de capitalización es otro *scope* de la oleada: aquí
    solo se usa su mención para fijar el contrato de `prior_taxable_base`, que es la base previa a
    esa reserva y a la compensación, tal como dice el art. 26.1.
14. **El saldo por ejercicio se acredita antes de consumirlo, y el módulo no aborta** (ADR 055):
    `pending_base_defect` publica `Absent` cuando la lista cumple el contrato del campo —una entrada
    por ejercicio de generación, con importe no negativo— y `Present` con el defecto cuando no. El
    orden del estado es: primero el importe negativo, porque un saldo negativo no es una base
    pendiente acreditable y el suelo de `$0` de la nota 10 lo dejaría en cero sin decirlo; después el
    ejercicio duplicado, que es el dominio no modelado de la nota 9. El módulo **no asevera**: la
    `assertion` de conservación que cerraba el `scope` abortaba la ejecución y un aborto no deja leer
    ninguna salida ni distingue el defecto que lo provoca, así que no servía ni de prueba ni de
    contrato. Con `Present`, `applied_loss_offset` sigue siendo el importe compensado —no depende de
    cómo se reparte el saldo del año entre sus elementos— pero **el saldo por elemento no está
    acreditado** y ningún consumidor puede tomarlo como cifra: el reparto a prorrata de la nota 9 y el
    orden «en el orden de la lista» de ADR 025 §2.4.3 siguen sin conciliarse, y esa duda sigue siendo
    `alta` con `needs_adr`. Bloquear el saldo en el tipo (`optional of`) exige recongelar la metadata
    y un Oracle nuevo, que no son de este rol: el estado lo declara y el llamador agrupa las bases por
    año antes de consumirlas.
15. **El estado no recorta la lista de entrada.** `remaining_negative_bases` conserva su forma —una
    entrada por elemento entregado, en el mismo orden— para no perder la correspondencia con la
    entrada (nota 9) y para que el Oracle del ticket siga leyendo el mismo contrato. La acreditación
    viaja en `pending_base_defect`, no en un cambio de tipo de las salidas de importe.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave4_backlog/sociedades.json`, ticket
`W4-IS-05`, huella `203586b7ed5241dab9b32061f572686908cdbbb8bc2fee4829665ff65777e7a9`). No se
modifica sin pasar por el Planner.

```catala-metadata
declaration structure LisNegativeBaseCarryforward:
  # Art. 26.1: base imponible negativa de un período anterior pendiente de compensación.
  data generation_tax_year content integer
  data pending_amount content money

declaration enumeration LisPendingBaseDefect:
  # Art. 26.1 y 26.5: defecto del saldo por ejercicio que entrega el llamador, declarado antes de
  # consumirlo (nota 14). El contrato de `pending_negative_bases` es «saldo pendiente de compensación
  # por ejercicio de generación»: una entrada por ejercicio con un importe no negativo.
  # Dos o más entradas del mismo ejercicio: el reparto del saldo del ejercicio entre sus elementos no
  # está modelado y ADR 025 §2.4.3 fija el orden «de la lista», que Catala 1.3.2 no expone (nota 9).
  -- DuplicatedGenerationYear
  # Un importe pendiente negativo no es una base imponible negativa pendiente de compensación: el dato
  # no sirve para el cálculo (nota 10).
  -- NegativePendingAmount

declaration scope LisLossOffset:
  # Art. 26.1 a 26.4: compensación de bases imponibles negativas de períodos anteriores.
  input prior_taxable_base content money
  input pending_negative_bases content list of LisNegativeBaseCarryforward
  input tax_period_days content integer
  input entity_is_newly_created content boolean
  input positive_base_periods_as_new_entity content integer
  input period_is_entity_extinction content boolean
  input debt_waiver_income content money
  input ownership_acquired_after_period_end content boolean
  input acquirer_prior_participation_below_25_percent content boolean
  input entity_inactive_three_months_before_acquisition content boolean
  input entity_is_asset_holding content boolean
  internal total_pending_negative_bases content money
  internal seventy_percent_limit content money
  internal million_euro_limit content money
  internal applicable_offset_limit content money
  output pending_base_defect content optional of LisPendingBaseDefect
  output offset_limit_applies content boolean
  output applied_loss_offset content money
  output remaining_negative_bases content list of LisNegativeBaseCarryforward
```

## Artículo 26. Compensación de bases imponibles negativas (apartados 1 a 3)

###### Artículo 26. Compensación de bases imponibles negativas.

1\. Las bases imponibles negativas que hayan sido objeto de liquidación o autoliquidación podrán ser compensadas con las rentas positivas de los períodos impositivos siguientes con el límite del 70 por ciento de la base imponible previa a la aplicación de la reserva de capitalización establecida en el artículo 25 de esta Ley y a su compensación.

En todo caso, se podrán compensar en el período impositivo bases imponibles negativas hasta el importe de 1 millón de euros.

La limitación a la compensación de bases imponibles negativas no resultará de aplicación en el importe de las rentas correspondientes a quitas o esperas consecuencia de un acuerdo con los acreedores del contribuyente. Las bases imponibles negativas que sean objeto de compensación con dichas rentas no se tendrán en consideración respecto del importe de 1 millón de euros a que se refiere el párrafo anterior.

El límite previsto en este apartado no se aplicará en el período impositivo en que se produzca la extinción de la entidad, salvo que la misma sea consecuencia de una operación de reestructuración a la que resulte de aplicación el régimen fiscal especial establecido en el Capítulo VII del Título VII de esta Ley.

2\. Si el período impositivo tuviera una duración inferior al año, las bases imponibles negativas que podrán ser objeto de compensación en el período impositivo, en los términos establecidos en el segundo párrafo del apartado anterior, serán el resultado de multiplicar 1 millón de euros por la proporción existente entre la duración del período impositivo respecto del año.

3\. El límite establecido en el primer párrafo del apartado 1 de este artículo no resultará de aplicación en el caso de entidades de nueva creación a que se refiere el artículo 29.1 de esta Ley, en los 3 primeros períodos impositivos en que se genere una base imponible positiva previa a su compensación.

El apartado uno fija el techo porcentual y el suelo en importe, el dos prorratea ese suelo cuando el
período no dura un año y el tres exime el techo porcentual a las entidades de nueva creación.

## Artículo 26 (apartados 4 y 5): bases no compensables y prescripción

4\. No podrán ser objeto de compensación las bases imponibles negativas cuando concurran las siguientes circunstancias:

a) La mayoría del capital social o de los derechos a participar en los resultados de la entidad que hubiere sido adquirida por una persona o entidad o por un conjunto de personas o entidades vinculadas, con posterioridad a la conclusión del período impositivo al que corresponde la base imponible negativa.

b) Las personas o entidades a que se refiere el párrafo anterior hubieran tenido una participación inferior al 25 por ciento en el momento de la conclusión del período impositivo al que corresponde la base imponible negativa.

c) La entidad adquirida se encuentre en alguna de las siguientes circunstancias:

1.º No viniera realizando actividad económica alguna dentro de los 3 meses anteriores a la adquisición;

2.º Realizara una actividad económica en los 2 años posteriores a la adquisición diferente o adicional a la realizada con anterioridad, que determinara, en sí misma, un importe neto de la cifra de negocios en esos años posteriores superior al 50 por ciento del importe medio de la cifra de negocios de la entidad correspondiente a los 2 años anteriores. Se entenderá por actividad diferente o adicional aquella que tenga asignado diferente grupo a la realizada con anterioridad, en la Clasificación Nacional de Actividades Económicas.

3.º Se trate de una entidad patrimonial en los términos establecidos en el apartado 2 del artículo 5 de esta Ley.

4.º La entidad haya sido dada de baja en el índice de entidades por aplicación de lo dispuesto en la letra b) del apartado 1 del artículo 119 de esta Ley.

5\. El derecho de la Administración para iniciar el procedimiento de comprobación de las bases imponibles negativas compensadas o pendientes de compensación prescribirá a los 10 años a contar desde el día siguiente a aquel en que finalice el plazo establecido para presentar la declaración o autoliquidación correspondiente al período impositivo en que se generó el derecho a su compensación.

Transcurrido dicho plazo, el contribuyente deberá acreditar las bases imponibles negativas cuya compensación pretenda mediante la exhibición de la liquidación o autoliquidación y la contabilidad, con acreditación de su depósito durante el citado plazo en el Registro Mercantil.

El apartado cuatro enumera la concurrencia que deja las bases negativas fuera de compensación y el
cinco fija el plazo de comprobación y la acreditación de las bases cuya compensación se pretenda.

### Modelo del art. 26.1 a 26.4

El *scope* recibe el saldo de bases negativas por ejercicio y la base imponible previa, y devuelve el
importe compensado, si la limitación del 70 por ciento procede y el saldo que queda. Las notas 1 a 13
de la cabecera fijan las decisiones: el importe compensado se acota por la base previa positiva
(nota 1), el tramo de quitas y esperas se compensa sin el 70 por ciento y sin el millón (nota 2), el
techo del resto de la base es el mayor del 70 por ciento y del millón prorrateado (notas 3 a 5), el
art. 26.3 exime solo el porcentaje (nota 6), el párrafo cuarto del art. 26.1 exime el apartado entero
pero no la renta disponible (nota 7), el art. 26.4 decide la no compensabilidad sin cuantificarla
(nota 8) y el saldo se imputa por año y se descuenta una sola vez (nota 9), tal como arbitra el ADR
025 §2.

```catala
scope LisLossOffset:
  # Contrato del llamador (art. 26.1): «la base imponible previa a la aplicación de la reserva de
  # capitalización establecida en el artículo 25 de esta Ley y a su compensación». Es la base
  # imponible del período después de las correcciones y antes de la reserva del art. 25 y de esta
  # compensación (nota 13).
  # -- prior_taxable_base: base imponible previa, tal como la entrega el módulo del art. 10.
  # Contrato del llamador (art. 26.1): «Las bases imponibles negativas que hayan sido objeto de
  # liquidación o autoliquidación» de los períodos impositivos anteriores, con su ejercicio de
  # generación (art. 26.5: se acredita la antigüedad de la base).
  # -- pending_negative_bases: saldo pendiente de compensación por ejercicio de generación.
  # Contrato del llamador (art. 26.2 y art. 27): «la duración del período impositivo» en días.
  # -- tax_period_days: días del período impositivo; el año se computa con 365 (nota 5).
  # Contrato del llamador (art. 26.3, con el art. 29.1): «entidades de nueva creación a que se
  # refiere el artículo 29.1 de esta Ley».
  # -- entity_is_newly_created: la entidad se creó al amparo del art. 29.1.
  # Contrato del llamador (art. 26.3): ordinal del período actual entre «los 3 primeros períodos
  # impositivos en que se genere una base imponible positiva previa a su compensación»; el período
  # que se liquida cuenta en ese ordinal.
  # -- positive_base_periods_as_new_entity: ordinal del período con base positiva, empezando en 1.
  # Contrato del llamador (art. 26.1, párrafo cuarto): «el período impositivo en que se produzca la
  # extinción de la entidad, salvo que la misma sea consecuencia de una operación de
  # reestructuración» del Capítulo VII del Título VII. El llamador entrega `true` solo cuando la
  # extinción no está exceptuada, porque el régimen especial no se modela en esta oleada (nota 7).
  # -- period_is_entity_extinction: extinción no exceptuada en este período.
  # Contrato del llamador (art. 26.1, párrafo tercero): «el importe de las rentas correspondientes a
  # quitas o esperas consecuencia de un acuerdo con los acreedores del contribuyente», ya separado
  # de la base previa (nota 2).
  # -- debt_waiver_income: parte de la base previa que son rentas de quitas o esperas.
  # Contrato del llamador (art. 26.4.a)): «La mayoría del capital social o de los derechos a
  # participar en los resultados de la entidad … adquirida … con posterioridad a la conclusión del
  # período impositivo al que corresponde la base imponible negativa».
  # -- ownership_acquired_after_period_end: se adquirió la mayoría después del cierre del período.
  # Contrato del llamador (art. 26.4.b)): el adquirente «hubieran tenido una participación inferior
  # al 25 por ciento en el momento de la conclusión del período impositivo» de la base negativa.
  # -- acquirer_prior_participation_below_25_percent: participación previa inferior al 25 por ciento.
  # Contrato del llamador (art. 26.4.c) 1.º): la entidad adquirida «No viniera realizando actividad
  # económica alguna dentro de los 3 meses anteriores a la adquisición».
  # -- entity_inactive_three_months_before_acquisition: inactividad en los 3 meses anteriores.
  # Contrato del llamador (art. 26.4.c) 3.º, con el art. 5.2): la entidad adquirida «Se trate de una
  # entidad patrimonial».
  # -- entity_is_asset_holding: la entidad adquirida es patrimonial.

  # Art. 26.1 y 26.5 (nota 14): defecto del saldo entregado, calculado antes de consumir nada y sin
  # abortar la ejecución. El contrato del campo `pending_negative_bases` es «saldo pendiente de
  # compensación por ejercicio de generación»: una entrada por ejercicio con un importe no negativo.
  # `Absent` es la lista acreditada; `Present` nombra el defecto, primero el importe negativo —un saldo
  # negativo no es una base pendiente y el suelo de `$0` de la nota 10 lo dejaría en cero sin decirlo—
  # y después el ejercicio duplicado, cuyo reparto entre elementos no está modelado (nota 9).
  definition pending_base_defect equals
    if exists carryforward among pending_negative_bases such that
         carryforward.pending_amount < $0
    then Present content NegativePendingAmount
    else
      (if exists carryforward among pending_negative_bases such that
            (number of (list of sibling among pending_negative_bases such that
               sibling.generation_tax_year = carryforward.generation_tax_year)) > 1
       then Present content DuplicatedGenerationYear
       else Absent)

  # Art. 26.1: total de las bases negativas pendientes. Cada sumando entra acotado en `$0` para que
  # un saldo negativo de entrada no reste del resto (nota 10 y ADR 003 §4.1).
  definition total_pending_negative_bases equals
    Money.sum of
      (map each carryforward among pending_negative_bases to
        Money.max of $0, (carryforward.pending_amount))

  # Art. 26.1, párrafo primero: «el límite del 70 por ciento de la base imponible previa a la
  # aplicación de la reserva de capitalización … y a su compensación», sin las rentas de quitas y
  # esperas del párrafo tercero (nota 2): la base sujeta es el resto que deja el tramo de quita,
  # acotado en `$0`, y el producto se hace con una sola conversión a `money` (nota 4 y ADR 003 §3.d).
  definition seventy_percent_limit equals
    let positive_base equals Money.max of $0, prior_taxable_base in
    let debt_waiver_tranche equals
      Money.min of (positive_base, (Money.max of $0, debt_waiver_income))
    in
    (positive_base - debt_waiver_tranche) * 70%

  # Art. 26.1, párrafo segundo, y art. 26.2: «hasta el importe de 1 millón de euros», multiplicado
  # «por la proporción existente entre la duración del período impositivo respecto del año». La
  # proporción se acota en `[0, 1]`, los días se acotan en 0 para que el divisor nunca sea cero y el
  # año se computa con 365 días (ADR 011 §7 y ADR 003 §3.e.2).
  definition million_euro_limit equals
    $1,000,000
      * (Decimal.max of (0.0, Decimal.min of (1.0,
           (decimal of (Integer.max of (tax_period_days, 0))) / 365.0)))

  # Art. 26.1 y 26.3: procedencia de la limitación del 70 por ciento. No procede en el período de
  # extinción de la entidad (párrafo cuarto) ni en los 3 primeros períodos con base positiva de una
  # entidad de nueva creación (notas 6 y 7).
  definition offset_limit_applies equals
    not (period_is_entity_extinction)
      and not (entity_is_newly_created
                 and positive_base_periods_as_new_entity <= 3)

  # Art. 26.1 (ADR 011 §4) con los apartados 2, 3 y 4: límite aplicable a la compensación. Es el
  # tramo de quita más el mayor de los dos importes legales cuando la limitación procede; el tramo de
  # quita más el millón prorrateado cuando la exención del art. 26.3 alcanza solo al 70 por ciento; la
  # base imponible previa positiva cuando el párrafo cuarto levanta los dos techos; y `$0` cuando el
  # art. 26.4 deja las bases fuera de compensación (notas 2, 6, 7 y 8).
  definition applicable_offset_limit equals
    let losses_are_not_compensable equals
      ownership_acquired_after_period_end
        and acquirer_prior_participation_below_25_percent
        and (entity_inactive_three_months_before_acquisition or entity_is_asset_holding)
    in
    let positive_base equals Money.max of $0, prior_taxable_base in
    let debt_waiver_tranche equals
      Money.min of (positive_base, (Money.max of $0, debt_waiver_income))
    in
    if losses_are_not_compensable then $0
    else
      (if period_is_entity_extinction then positive_base
       else
         (if offset_limit_applies
          then debt_waiver_tranche
                 + (Money.max of (seventy_percent_limit, million_euro_limit))
          else debt_waiver_tranche + million_euro_limit))

  # Art. 26.1: «podrán ser compensadas con las rentas positivas de los períodos impositivos
  # siguientes» con el límite aplicable. La compensación no puede superar la renta positiva del
  # período —la base imponible previa acotada en `$0` (nota 1)—, ni el saldo pendiente, ni ser
  # negativa (nota 10 y ADR 025 §2.1).
  definition applied_loss_offset equals
    let losses_are_not_compensable equals
      ownership_acquired_after_period_end
        and acquirer_prior_participation_below_25_percent
        and (entity_inactive_three_months_before_acquisition or entity_is_asset_holding)
    in
    let positive_base equals Money.max of $0, prior_taxable_base in
    if losses_are_not_compensable then $0
    else
      Money.max of $0,
        (Money.min of (total_pending_negative_bases,
           (Money.min of (positive_base, applicable_offset_limit))))

  # Art. 26.1 con el art. 26.5, el ADR 011 §5 y el ADR 025 §2.4: saldo por elemento, aplicando primero
  # las bases de generación más antigua. El importe que alcanza a un ejercicio es el que no han
  # consumido los ejercicios anteriores y se descuenta una sola vez por ejercicio (nota 9). Con el
  # contrato del campo —una entrada por ejercicio de generación— el saldo es la resta exacta
  # `pendiente − compensado del ejercicio`, sin producto ni división. Solo si el llamador entrega
  # varias entradas del mismo ejercicio se reparte el importe del año a prorrata; ese reparto puede
  # redondear por elemento y no está acreditado: lo declara `pending_base_defect` antes del consumo
  # (nota 14), sin abortar la ejecución. El suelo de `$0` impide un saldo negativo (nota 10).
  definition remaining_negative_bases equals
    map each carryforward among pending_negative_bases to
      LisNegativeBaseCarryforward {
        -- generation_tax_year: carryforward.generation_tax_year
        -- pending_amount:
          (let year_total equals
             Money.sum of
               (map each sibling among pending_negative_bases to
                  (if sibling.generation_tax_year = carryforward.generation_tax_year
                   then Money.max of $0, (sibling.pending_amount)
                   else $0))
           in
           let applied_to_older_years equals
             Money.min of (applied_loss_offset,
               (Money.sum of
                 (map each older among pending_negative_bases to
                    (if older.generation_tax_year < carryforward.generation_tax_year
                     then Money.max of $0, (older.pending_amount)
                     else $0))))
           in
           let applied_to_this_year equals
             Money.max of $0,
               (Money.min of (year_total,
                 (applied_loss_offset - applied_to_older_years)))
           in
           let entries_in_year equals
             number of (list of sibling among pending_negative_bases such that
               sibling.generation_tax_year = carryforward.generation_tax_year)
           in
           let pending_amount equals Money.max of $0, (carryforward.pending_amount) in
           if year_total > $0
           then
             (if entries_in_year = 1
              then Money.max of $0, (pending_amount - applied_to_this_year)
              else
                Money.max of $0,
                  (pending_amount * ((year_total - applied_to_this_year) / year_total)))
           else $0)
      }
```

## Artículo 25. Reserva de capitalización

###### Artículo 25. Reserva de capitalización.

1\. Los contribuyentes que tributen al tipo de gravamen previsto en los apartados 1 o 6 del artículo 29 de esta ley tendrán derecho a una reducción en la base imponible del 20 por ciento del importe del incremento de sus fondos propios, siempre que se cumplan los siguientes requisitos:

a) Que el importe del incremento de los fondos propios de la entidad se mantenga durante un plazo de 3 años desde el cierre del período impositivo al que corresponda esta reducción, salvo por la existencia de pérdidas contables en la entidad.

b) Que se dote una reserva por el importe de la reducción, que deberá figurar en el balance con absoluta separación y título apropiado y será indisponible durante el plazo previsto en la letra anterior.

A estos efectos, no se entenderá que se ha dispuesto de la referida reserva, en los siguientes casos:

a) Cuando el socio o accionista ejerza su derecho a separarse de la entidad.

b) Cuando la reserva se elimine, total o parcialmente, como consecuencia de operaciones a las que resulte de aplicación el régimen fiscal especial establecido en el capítulo VII del título VII de esta ley.

c) Cuando la entidad deba aplicar la referida reserva en virtud de una obligación de carácter legal.

Sin perjuicio de lo anterior, el contribuyente tendrá derecho a una reducción en la base imponible, en los términos previstos en este apartado, del 23 por ciento del importe del incremento de los fondos propios, siempre que la plantilla media total del contribuyente, en el período impositivo, se haya incrementado, respecto de la plantilla media total del período impositivo inmediato anterior en un mínimo de un 2 por ciento sin superar un 5 por ciento. En el supuesto de que el incremento de la plantilla media total del contribuyente, en el período impositivo, respecto de la plantilla media total del período impositivo inmediato anterior, se encuentre entre un 5 y un 10 por ciento, el contribuyente tendrá derecho a una reducción en la base imponible del 26,5 por ciento del importe del incremento de los fondos propios. Cuando el referido incremento resulte superior a un 10 por ciento, la reducción a la que tendrá derecho el contribuyente será del 30 por ciento.

El referido incremento de plantilla deberá mantenerse durante un plazo de 3 años desde el cierre del período impositivo al que corresponda la reducción.

En ningún caso, el derecho a la reducción prevista en este apartado podrá superar el siguiente importe:

i) El 20 por ciento de la base imponible positiva del período impositivo previa a esta reducción, a la integración a que se refiere el apartado 12 del artículo 11 de esta ley y a la compensación de bases imponibles negativas.

ii) El 25 por ciento de la base imponible positiva del período impositivo previa a esta reducción, a la integración a que se refiere el apartado 12 del artículo 11 de esta ley y a la compensación de bases imponibles negativas, tratándose de contribuyentes cuyo importe neto de la cifra de negocios sea inferior a 1 millón de euros durante los 12 meses anteriores a la fecha en que se inicie el período impositivo al que corresponda esta reducción.

No obstante, en caso de insuficiente base imponible para aplicar la reducción, las cantidades pendientes podrán ser objeto de aplicación en los períodos impositivos que finalicen en los 2 años inmediatos y sucesivos al cierre del período impositivo en que se haya generado el derecho a la reducción, conjuntamente con la reducción que pudiera corresponder, en su caso, por aplicación de lo dispuesto en este artículo en el período impositivo correspondiente, y con el límite previsto en las letras i) e ii) anteriores.

2\. El incremento de fondos propios vendrá determinado por la diferencia positiva entre los fondos propios existentes al cierre del ejercicio sin incluir los resultados del mismo, y los fondos propios existentes al inicio del mismo, sin incluir los resultados del ejercicio anterior.

No obstante, a los efectos de determinar el referido incremento, no se tendrán en cuenta como fondos propios al inicio y al final del período impositivo:

a) Las aportaciones de los socios.

b) Las ampliaciones de capital o fondos propios por compensación de créditos.

c) Las ampliaciones de fondos propios por operaciones con acciones propias o de reestructuración.

d) Las reservas de carácter legal o estatutario.

e) Las reservas indisponibles que se doten por aplicación de lo dispuesto en el artículo 105 de esta Ley y en el artículo 27 de la Ley 19/1994, de 6 de julio, de modificación del Régimen Económico y Fiscal de Canarias.

f) Los fondos propios que correspondan a una emisión de instrumentos financieros compuestos.

g) Los fondos propios que se correspondan con variaciones en activos por impuesto diferido derivadas de una disminución o aumento del tipo de gravamen de este Impuesto.

Estas partidas tampoco se tendrán en cuenta para determinar el mantenimiento del incremento de fondos propios en cada período impositivo en que resulte exigible.

3\. La reducción correspondiente a la reserva prevista en este artículo será incompatible en el mismo período impositivo con la reducción en base imponible en concepto de factor de agotamiento prevista en los artículos 91 y 95 de esta Ley.

4\. El incumplimiento de los requisitos previstos en este artículo dará lugar a la regularización de las cantidades indebidamente reducidas, así como de los correspondientes intereses de demora, en los términos establecidos en el artículo 125.3 de esta Ley.

<small>Se modifica el apartado 1, con efectos para los períodos impositivos que se inicien a partir de 1 de enero de 2025, por la disposición final 8.2 de la Ley 7/2024, de 20 de diciembre. [Ref. BOE-A-2024-26694#df-8](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-26694)</small>

<small>Se modifica el apartado 1, con efectos para los períodos impositivos que se inicien a partir de 1 de enero de 2024, por el art. 4.2 del Real Decreto-ley 4/2024, de 26 de junio. [Ref. BOE-A-2024-12944#a4](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-12944)</small>

El art. 25 no se modela en este ticket (nota 13): se transcribe porque el art. 26.1 lo cita al fijar
la base imponible previa. Ninguno de sus porcentajes ni de sus requisitos entra en el cálculo de este
*scope*, y por eso `prior_taxable_base` es la base anterior a esa reserva y a la compensación, tal
como la entrega el llamador.
