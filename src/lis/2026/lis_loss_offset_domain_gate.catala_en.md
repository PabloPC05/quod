> Module Lis_loss_offset_domain_gate
> Using Lis_loss_offset

# W4-IS-05 — Guarda ejecutable del dominio determinista de la compensación del art. 26 (un saldo, compensación nula o total, o reparto acreditado)

Este módulo **no es un ticket del Planner**: es la guarda ejecutable que pide la revisión `6360049927` de la
PR #59 («fuera de dominio `Absent`; no declarar resuelta prorrata legal, preservar duda y contraejemplo como
fragmento bloqueado con trazabilidad»), en su r2 la revisión `6361329421` de la PR #82 («separar dominio
determinista —un saldo o compensación nula/total; otros casos solo asignación acreditada, incluso años
distintos con parcial bloqueados— de orden/prorrata controvertido; no bajar severidad para verde») y, en su
r3, la revisión de la PR #83 («el reparto acreditado no rechaza dos entradas del mismo ejercicio cuando cubre
ese año una sola vez»).

No sustituye a `LisLossOffset` (W4-IS-05): envuelve su `scope`, **no cambia su `catala-metadata`** y no vuelve
a recongelar el ticket. Lo que hace es decidir **cuándo la cuantía es determinista** y, fuera de ese dominio,
no publicar cifra. La duda D-14 y el contraejemplo de la prorrata no se resuelven aquí: siguen bloqueados en
`docs/ADR/059-recongelado-w4-is-05-dominio-estrecho.md` (rama de la PR #82) y con la misma severidad.

**Por qué hace falta una guarda si el módulo ya publica un saldo.** La r2 del módulo imputa el importe
compensado «aplicando primero las bases de generación más antigua» y reparte cada ejercicio a prorrata de su
importe (ADR 025 §2.4). Ninguna de las dos lecturas está en el texto del art. 26: el art. 26.1 dice «podrán ser
compensadas» y no ordena. Mientras el orden y la prorrata no estén arbitrados (D-14), hay casos en los que dos
lecturas conservan la suma y solo una puede ser la buena:

- `[$400,000.00; $400,000.00]` del mismo ejercicio con `$400,000.00` compensados: por prorrata quedan
  `$200,000.00`/`$200,000.00`; por orden de lista, `$0.00`/`$400,000.00`. Las dos conservan la suma.
- Dos ejercicios distintos, parcial: `2020: $300,000.00` y `2021: $300,000.00` con `$400,000.00` compensados.
  Imputar primero la más antigua deja `$0.00`/`$200,000.00`; imputar por orden de lista con otro orden deja el
  reparto al revés. La unicidad de ejercicio **no** basta para que el saldo por ejercicio sea determinista.
- Tres entradas de un céntimo del mismo ejercicio y dos céntimos compensados: la prorrata redondea cada entrada
  a `$0.00` y el reparto por orden concentra el céntimo en la última.

Por eso el dominio de la guarda es: **un solo saldo**, o **compensación nula**, o **compensación total** (los
tres casos en los que el orden no puede cambiar el saldo por ejercicio), o **un reparto acreditado por el
llamador**. En cualquier otro caso `outcome` es `Absent`, con la duda intacta y sin cifra de relleno.

**El reparto acreditado es por ejercicio, no por entrada.** La revisión de la PR #83 señala el hueco de la r1: el
reparto cubre **cada año** una vez y con eso parecía bastar, pero un año con dos entradas sigue sin reparto
dentro del año, y publicar la resta del año en cada entrada la cuenta dos veces. Con `[$400,000.00;
$400,000.00]` de 2020 y `$400,000.00` compensados acreditados a 2020, la r1 publicaba `$0.00`/`$0.00` y perdía
`$400,000.00` del saldo. Esta r3 lo rechaza: el reparto acreditado exige además que **ningún ejercicio de
generación se repita** y que **ningún saldo de entrada sea negativo** (la misma condición del dominio, que la
rama del reparto no exigía). Los casos de año repetido con compensación nula o total siguen publicando: no hay
nada que repartir entre las entradas de un año.

**Sin bases negativas acreditadas el caso ordinario no se bloquea.** Una lista vacía, o una lista cuyo saldo
está íntegramente sin compensar porque no hay renta positiva, publica `$0.00` compensado y devuelve los saldos
tal como entraron. La guarda no exige acreditar una base negativa que no existe para dejar leer un cero.

## 1. Texto legal de referencia

`sources/lis_27_2014/2026/BOE-A-2014-12328.md` (LIS, `BOE-A-2014-12328`, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`), líneas 1478-1512:

###### Artículo 26. Compensación de bases imponibles negativas.

1\. Las bases imponibles negativas que hayan sido objeto de liquidación o autoliquidación podrán ser compensadas con las rentas positivas de los períodos impositivos siguientes con el límite del 70 por ciento de la base imponible previa a la aplicación de la reserva de capitalización establecida en el artículo 25 de esta Ley y a su compensación.

En todo caso, se podrán compensar en el período impositivo bases imponibles negativas hasta el importe de 1 millón de euros.

2\. Si el período impositivo tuviera una duración inferior al año, las bases imponibles negativas que podrán ser objeto de compensación en el período impositivo, en los términos establecidos en el segundo párrafo del apartado anterior, serán el resultado de multiplicar 1 millón de euros por la proporción existente entre la duración del período impositivo respecto del año.

5\. El derecho de la Administración para iniciar el procedimiento de comprobación de las bases imponibles negativas compensadas o pendientes de compensación prescribirá a los 10 años a contar desde el día siguiente a aquel en que finalice el plazo establecido para presentar la declaración o autoliquidación correspondiente al período impositivo en que se generó el derecho a su compensación.

## 2. Contrato

```catala-metadata
declaration enumeration LisLossOffsetAllocationAccreditation:
  # Estado del reparto por ejercicio que el llamador entrega. `Unknown` no es `NotAccredited`: el primero
  # significa que el llamador no sabe todavía cómo repartir y el segundo que no tiene reparto que dar. Los
  # dos dejan `outcome` en `Absent` cuando el dominio lo necesita (ADR 060 §5).
  -- Accredited
  -- NotAccredited
  -- Unknown

declaration structure LisLossOffsetYearAllocation:
  # Art. 26.1 con el art. 26.5: importe compensado que el llamador imputa a un ejercicio de generación
  # acreditado. Es un hecho del llamador, no una lectura del orden del art. 26.
  data generation_tax_year content integer
  data applied_amount content money

declaration structure LisLossOffsetDomainGateAmounts:
  # Art. 26.1: cuantías del período. El saldo por ejercicio solo se lee dentro del bloque.
  data offset_limit_applies content boolean
  data applied_loss_offset content money
  data remaining_negative_bases content list of Lis_loss_offset.LisNegativeBaseCarryforward

declaration scope LisLossOffsetDomainGate:
  # Art. 26.1 a 26.4: las mismas once entradas que `LisLossOffset`, más el reparto acreditado por ejercicio.
  input prior_taxable_base content money
  input pending_negative_bases content list of Lis_loss_offset.LisNegativeBaseCarryforward
  input tax_period_days content integer
  input entity_is_newly_created content boolean
  input positive_base_periods_as_new_entity content integer
  input period_is_entity_extinction content boolean
  input debt_waiver_income content money
  input ownership_acquired_after_period_end content boolean
  input acquirer_prior_participation_below_25_percent content boolean
  input entity_inactive_three_months_before_acquisition content boolean
  input entity_is_asset_holding content boolean
  input per_year_applied content list of LisLossOffsetYearAllocation
  input per_year_applied_accredited content LisLossOffsetAllocationAccreditation
  internal applied_offset content money
  internal offset_limit_applies content boolean
  internal carryforward_count content integer
  internal total_pending content money
  internal balances_are_not_negative content boolean
  internal balances_have_unique_generation_years content boolean
  internal compensation_is_null content boolean
  internal compensation_is_total content boolean
  internal domain_is_deterministic content boolean
  internal allocation_matches_each_year content boolean
  internal allocation_sums_to_applied content boolean
  internal allocation_is_within_balances content boolean
  internal remaining_negative_bases content list of Lis_loss_offset.LisNegativeBaseCarryforward
  loss_offset_scope scope Lis_loss_offset.LisLossOffset
  output outcome content optional of LisLossOffsetDomainGateAmounts
```

Contrato de las entradas nuevas:

- `per_year_applied`: art. 26.1 con el art. 26.5. El reparto del importe compensado entre los ejercicios de
  generación, tal como lo acredita el llamador con sus liquidaciones. Solo se lee cuando el dominio no es
  determinista por sí mismo y `per_year_applied_accredited` es `Accredited`; el módulo no lo sustituye por su
  propia prorrata.
- `per_year_applied_accredited`: estado de ese reparto. `Accredited` solo si el llamador acredita, para cada
  ejercicio de la lista, el importe que le imputa, y el reparto suma exactamente el importe compensado. No es
  una autorización para inventar orden: es la constancia de una imputación ya decidida y documentada.

## 3. Implementación

```catala
scope LisLossOffsetDomainGate:
  # Art. 26.1 a 26.4: el llamador entrega las once entradas tal cual; la guarda no recalcula ningún límite
  # (W4-IS-05 sigue siendo su dueño) y solo lee las dos salidas que publica.
  definition loss_offset_scope.prior_taxable_base equals prior_taxable_base
  definition loss_offset_scope.pending_negative_bases equals pending_negative_bases
  definition loss_offset_scope.tax_period_days equals tax_period_days
  definition loss_offset_scope.entity_is_newly_created equals entity_is_newly_created
  definition loss_offset_scope.positive_base_periods_as_new_entity equals positive_base_periods_as_new_entity
  definition loss_offset_scope.period_is_entity_extinction equals period_is_entity_extinction
  definition loss_offset_scope.debt_waiver_income equals debt_waiver_income
  definition loss_offset_scope.ownership_acquired_after_period_end equals ownership_acquired_after_period_end
  definition loss_offset_scope.acquirer_prior_participation_below_25_percent equals
    acquirer_prior_participation_below_25_percent
  definition loss_offset_scope.entity_inactive_three_months_before_acquisition equals
    entity_inactive_three_months_before_acquisition
  definition loss_offset_scope.entity_is_asset_holding equals entity_is_asset_holding

  # Art. 26.1: el importe compensado y la procedencia del límite son los del módulo; la guarda no los repite
  # para no abrir una segunda lectura del 70 por ciento ni del millón prorrateado.
  definition applied_offset equals loss_offset_scope.applied_loss_offset
  definition offset_limit_applies equals loss_offset_scope.offset_limit_applies

  # Art. 26.5: el contrato del campo es «saldo pendiente de compensación por ejercicio de generación», así
  # que un saldo negativo o un ejercicio repetido no son datos que la guarda pueda leer.
  definition carryforward_count equals
    Integer.sum of (map each carryforward among pending_negative_bases to 1)

  definition total_pending equals
    Money.sum of
      (map each carryforward among pending_negative_bases to
        Money.max of $0, (carryforward.pending_amount))

  definition balances_are_not_negative equals
    (Integer.sum of
       (map each carryforward among pending_negative_bases to
          (if carryforward.pending_amount < $0 then 1 else 0))) = 0

  # Art. 26.5: el contrato del campo es «saldo pendiente por ejercicio de generación», así que dos entradas del
  # mismo ejercicio no son dos saldos distintos que la guarda pueda leer. El importe acreditado se imputa a un
  # ejercicio, no a una entrada: el art. 26.1 («podrán ser compensadas») no reparte el año entre sus bases, y
  # sin ese reparto el saldo de cada entrada no está fijado (D-14, ADR 060 §5). No es un requisito del dominio
  # determinista: con compensación nula o total no hay nada que repartir dentro del ejercicio.
  definition balances_have_unique_generation_years equals
    (Integer.sum of
       (map each carryforward among pending_negative_bases to
          (if (Integer.sum of
                 (map each other_carryforward among pending_negative_bases to
                    (if other_carryforward.generation_tax_year = carryforward.generation_tax_year
                     then 1 else 0))) = 1
           then 0 else 1))) = 0

  # Art. 26.1: con compensación nula no hay reparto que hacer (no hay bases negativas acreditadas o no hay
  # renta positiva) y los saldos se devuelven tal como entraron. Es el caso ordinario y no se bloquea.
  definition compensation_is_null equals applied_offset = $0

  # Art. 26.1: con compensación total todos los saldos quedan a cero, cualquiera que sea el orden o la
  # prorrata con que se impute, así que el saldo por ejercicio es determinista.
  definition compensation_is_total equals applied_offset = total_pending

  # Dominio determinista: un solo saldo (el orden no tiene alternativa), compensación nula o compensación
  # total. La unicidad de ejercicio NO basta: con dos ejercicios y una compensación parcial el reparto por
  # antigüedad y el reparto por orden de lista dan saldos distintos (D-14, ADR 060 §5).
  definition domain_is_deterministic equals
    balances_are_not_negative
      and (carryforward_count <= 1 or compensation_is_null or compensation_is_total)

  # Art. 26.1 con el art. 26.5: el reparto acreditado cubre cada ejercicio de la lista exactamente una vez.
  # La igualdad se exige por ejercicio, de modo que un ejercicio repetido en la entrada también queda fuera.
  definition allocation_matches_each_year equals
    (Integer.sum of
       (map each carryforward among pending_negative_bases to
          (if (Integer.sum of
                 (map each allocation among per_year_applied to
                    (if allocation.generation_tax_year = carryforward.generation_tax_year
                     then 1 else 0))) = 1
           then 0 else 1))) = 0

  # Art. 26.1: el reparto acreditado suma exactamente el importe compensado; ni más ni menos.
  definition allocation_sums_to_applied equals
    (Money.sum of (map each allocation among per_year_applied to allocation.applied_amount))
      = applied_offset

  # Art. 26.5: ningún importe imputado es negativo ni excede el saldo de su ejercicio; un importe imputado a
  # un ejercicio que no está en la lista topa con un saldo de `$0` y queda fuera.
  definition allocation_is_within_balances equals
    (Integer.sum of
       (map each allocation among per_year_applied to
          (if allocation.applied_amount < $0
              or allocation.applied_amount
                   > (Money.sum of
                        (map each carryforward among pending_negative_bases to
                           (if carryforward.generation_tax_year = allocation.generation_tax_year
                            then Money.max of $0, (carryforward.pending_amount)
                            else $0)))
           then 1 else 0))) = 0

  # Art. 26.1: el saldo que queda por ejercicio. No se lee la prorrata del módulo: con compensación nula el
  # saldo es el de entrada, con compensación total es cero, con un solo saldo es la resta exacta y con varios
  # saldos es la resta del reparto acreditado. El suelo de `$0` impide un saldo negativo.
  definition remaining_negative_bases equals
    map each carryforward among pending_negative_bases to
      Lis_loss_offset.LisNegativeBaseCarryforward {
        -- generation_tax_year: carryforward.generation_tax_year
        -- pending_amount:
          Money.max of $0,
            (carryforward.pending_amount
              - (if compensation_is_null then $0
                 else
                   (if compensation_is_total then carryforward.pending_amount
                    else
                      (if carryforward_count <= 1 then applied_offset
                       else
                         Money.sum of
                           (map each allocation among per_year_applied to
                              (if allocation.generation_tax_year = carryforward.generation_tax_year
                               then allocation.applied_amount
                               else $0))))))
      }

  # Art. 26.1: solo con el dominio determinista o con el reparto acreditado se publica el bloque. El reparto
  # acreditado es por ejercicio y comparte las condiciones de entrada del dominio, así que exige un saldo no
  # negativo y que ningún ejercicio de generación se repita: con dos entradas del mismo año, el importe
  # acreditado al año no dice cuánto se imputa a cada entrada y publicar la resta del año en cada una la
  # contaría dos veces (revisión de la PR #83). Fuera de dominio no hay cifra de relleno: el consumidor que
  # necesita repartir tiene que decidir el orden o acreditar su reparto, y la duda D-14 se queda donde está.
  definition outcome equals
    if domain_is_deterministic
         or (balances_are_not_negative
             and per_year_applied_accredited = Accredited
             and allocation_matches_each_year
             and balances_have_unique_generation_years
             and allocation_sums_to_applied
             and allocation_is_within_balances)
    then
      Present content (LisLossOffsetDomainGateAmounts {
        -- offset_limit_applies: offset_limit_applies
        -- applied_loss_offset: applied_offset
        -- remaining_negative_bases: remaining_negative_bases })
    else Absent
```

## 4. Decisiones de modelado

1. **La guarda es un `scope` aparte y no recongela el ticket.** La r3 de la PR #82 cambia la `catala-metadata`
   de `W4-IS-05` (bloque opcional), y con ella la forma del contrato y el fragmento del Planner. Esta guarda no
   hace eso: envuelve el `scope` de la r1 y deja el contrato del ticket como está. La revisión pide separar el
   alcance determinista de la controversia, no volver a recongelar el ticket (ADR 060 §5).
2. **El dominio determinista es el de los tres casos en que el orden no puede cambiar el saldo.** Un solo saldo,
   compensación nula o compensación total. Son los únicos casos que se pueden publicar sin arbitrar el art. 26.1,
   y el tercero (total) es el que faltaba en la r1 de esta guarda: con el saldo íntegramente compensado, la
   prorrata y el orden dan el mismo resultado —cero en cada ejercicio—, así que bloquearlo era bloquear de más.
3. **La unicidad de ejercicio no es un dominio suficiente.** La r1 de la guarda exigía «una base por ejercicio y
   ninguna cantidad negativa». Con dos ejercicios distintos y una compensación parcial, imputar primero el más
   antiguo o imputar por orden de lista reparte el mismo importe de forma distinta y el saldo por ejercicio
   cambia. La r2 lo excluye: esos casos solo pasan con reparto acreditado (ADR 060 §5).
4. **El reparto acreditado es del llamador, no una inferencia de la guarda.** `per_year_applied` no es una
   autorización para elegir bando: es la constancia, con las liquidaciones del art. 26.5, de qué importe se
   imputó a cada ejercicio. La guarda lo valida (cubre cada ejercicio una vez, suma el importe compensado, no
   excede el saldo de su ejercicio, no es negativo) y no lo sustituye por la prorrata del módulo.
5. **El saldo no se lee de la prorrata del módulo.** `remaining_negative_bases` se calcula con las cuatro ramas
   deterministas, no copiando la distribución de `LisLossOffset`, porque esa distribución es justo la lectura
   que la D-14 declara no arbitrada. La guarda no publica una cifra que el propio repositorio no puede defender.
6. **Sin bases negativas acreditadas no se bloquea el caso ordinario.** Una lista vacía o un período sin renta
   positiva publica `$0.00` compensado y devuelve los saldos de entrada: no hay nada que repartir y no hay nada
   que acreditar. La revisión lo pide expresamente y la guarda no exige un hecho que el caso no necesita.
7. **La duda D-14 y su contraejemplo se conservan.** El contraejemplo de `[$400,000.00; $400,000.00]` con
   `$400,000.00` compensados y el de los tres céntimos siguen en el fichero de pruebas como **rechazo**, con su
   cálculo a la vista, y la duda sigue con severidad `alta` y `needs_adr: true` en el fragmento de la PR #82. Ni
   la guarda ni su ADR bajan esa severidad para poner una puerta en verde (ADR 060 §5).
8. **Fuera de dominio no hay cifras.** `outcome` es `Present` solo con el dominio determinista o el reparto
   acreditado, y `Absent` en el resto. No hay `$0.00` de relleno ni importe recortado: una ausencia no es una
   cifra cero, y el consumidor que necesita compensar tiene que decidir o acreditar antes de llamar.
9. **El reparto acreditado cubre ejercicios, y la guarda publica entradas.** Por eso el reparto no basta como
   dominio cuando un ejercicio de generación aparece dos veces en la lista de saldos: el importe acreditado al
   año no dice cuánto corresponde a cada entrada, y la resta del año aplicada a cada una descuenta el mismo
   importe dos veces (`[$400,000.00; $400,000.00]` con `$400,000.00` acreditados a 2020 publicaba `$0.00` y
   `$0.00`, perdiendo `$400,000.00`). La guarda no puede pedir un reparto por entrada sin inventar un orden
   dentro del año, así que esa forma de entrada queda fuera: un saldo por ejercicio de generación, que es lo que
   el contrato del campo dice (art. 26.5) y lo que el llamador puede consolidar sin decidir nada. La revisión de
   la PR #83 es el origen de esta condición y queda probada en `..._Ejercicio_Repetido_Reparto_Acreditado_Absent`
   (rechazo) frente a `..._Ejercicio_Repetido_Compensacion_Nula` y `..._Ejercicio_Repetido_Compensacion_Total`
   (publican, porque no reparten nada entre las entradas del año).
10. **Las condiciones de entrada valen en las dos ramas.** Un saldo negativo de entrada se rechaza en el dominio
    determinista desde la r1, y la rama del reparto acreditado se saltaba esa condición: con
    `[$400,000.00; -$50,000.00]` y un reparto acreditado de `$300,000.00` a 2020 publicaba `$100,000.00` y
    `$0.00`, con el negativo convertido en cero por el suelo. La r3 exige `balances_are_not_negative` también ahí
    (hallazgo de la caza adversarial de esta rama, no de la revisión). El suelo de `$0` de
    `remaining_negative_bases` es un suelo, no una amnistía.
