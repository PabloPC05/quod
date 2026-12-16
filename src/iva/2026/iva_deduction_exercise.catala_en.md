> Module Iva_deduction_exercise

> Using Fiscal_types

# W4-IVA-08 — Ejercicio del derecho a la deducción: plazo de cuatro años, caducidad y compensación del exceso de cuotas

Ejercicio del derecho a deducir las cuotas de IVA soportadas y destino de la parte que no cabe en el
período: el momento en que las cuotas se entienden soportadas (art. 99.cuatro), la rectificación por
alteración del destino previsible y su excepción (art. 99.dos), el plazo de cuatro años con la
caducidad y las dos ramas del concurso y de la controversia pendiente (art. 99.tres y art. 100), y la
compensación del exceso de cuotas deducibles con la opción por la devolución (art. 99.cinco).

Texto literal copiado sin modificar de `sources/liva_37_1992/2026/BOE-A-1992-28740.md`
(BOE-A-1992-28740, norma fijada `LIVA_37_1992`): art. 99, apartados uno a cinco con todos sus
párrafos, en las líneas 4261 a 4287 del fichero fijado, y art. 100, en las líneas 4303 a 4305. Se
omiten de ese rango los encabezados `######` de los dos artículos (líneas 4259 y 4301), que se dan en
los títulos de las dos secciones, y las notas `<small>` de consolidación (líneas 4289 a 4299 y 4307),
que no forman parte del texto articulado; ninguna línea de este fichero empieza por `>` fuera de las
directivas Catala.

## Decisiones de modelado que la letra de la ley no cierra

1. **El módulo no aplica ningún tipo ni calcula ninguna cuota.** El art. 99.uno permite deducir
   «globalmente el montante total de las cuotas deducibles soportadas» frente a «el importe total de
   las cuotas … devengadas», pero la cuantía de cada una la fijan otros tickets: la base y la cuota
   devengada en `W4-IVA-01` y `W4-IVA-04`, los límites y las exclusiones en `W4-IVA-06`, la prorrata
   en `W4-IVA-09` y la liquidación del período en `W4-IVA-14`. Aquí los dos importes entran como
   hechos del llamador y lo que se modela es el **ejercicio** del derecho y el **destino del exceso**:
   es la frontera entre la cuota soportada y la cuota recuperable.
2. **Art. 99.cuatro, párrafo primero, es la regla general y el párrafo segundo su precisión.** La
   cuota se entiende soportada cuando se recibe «la correspondiente factura o demás documentos
   justificativos», y si el devengo es posterior a esa recepción, cuando se devenga. Las dos ramas
   caben en una sola comparación de fechas: la posterior de las dos, con la igualdad resuelta en la
   fecha de la factura, que es el momento que el párrafo primero señala. El párrafo tercero —el
   supuesto del art. 98.cuatro— es una excepción a ese cómputo y va encadenada con
   `label`/`exception` (`AGENTS.md` §1.2), no con una condición negativa.
3. **El plazo de cuatro años se computa con `Date.add_round_down` (ADR 003 §2.2).** El art. 99.tres
   exige que «no hubiera transcurrido el plazo de cuatro años, contados a partir del nacimiento del
   derecho»: el derecho sigue vivo el día exacto del vencimiento y se agota al día siguiente, de modo
   que `deduction_right_has_lapsed` compara con `>` y no con `>=`. El vencimiento que cae en un día
   inexistente se recorta al último día del mes por el redondeo de `Date.add_round_down` (un derecho
   nacido el 29 de febrero de un año bisiesto vence el 28 de febrero del cuarto año).
4. **Concurso: una sola fecha inicial, el nacimiento del derecho (art. 99.tres, párrafos segundo y
   tercero).** El párrafo segundo ancla el ejercicio al «periodo de liquidación en el que se hubieran
   soportado» las cuotas, y el párrafo tercero abre la rectificación de esa declaración con una sola
   condición: «siempre que no hubiera transcurrido el plazo de cuatro años, contados a partir del
   nacimiento del derecho a la deducción de tales cuotas». Es el mismo término del párrafo primero —el
   párrafo cuarto lo repite: «En todo caso, unas y otras cuotas solo podrán deducirse cuando no haya
   transcurrido el plazo a que se refiere el primer párrafo»—, así que el concurso cambia la vía
   (rectificar la declaración del período en que se soportaron las cuotas) y no la fecha desde la que
   se cuenta. Por eso `deduction_period_rectification_available` compara `deduction_exercise_date` con
   `four_year_period_end`, el vencimiento que nace de `deduction_right_accrual_date`: el fin del período
   cuya declaración se rectifica (`insolvency_period_end_date`) no es una fecha inicial que el párrafo
   tercero admita. El contrato congelado por el Planner declara además el interno
   `insolvency_four_year_period_end`, que el módulo conserva definido —la `catala-metadata` la congela
   el Planner y se pega sin cambios—, pero que no decide ninguna salida: contarlo como término de la
   rectificación daría por caducada una vía que la ley mantiene, o la alargaría cuatro años más de lo
   escrito. La nota del ticket lo dice igual: «siempre dentro del mismo plazo».
5. **Art. 100, párrafo segundo: la controversia desplaza el término.** Cuando la procedencia o la
   cuantía de la deducción está pendiente de resolución administrativa o jurisdiccional, la caducidad
   se cuenta «desde la fecha en que la resolución o sentencia sean firmes». La entrada es
   `optional of date`: con `Absent` no hay controversia resuelta y rige el plazo del art. 99.tres; con
   `Present` el término son cuatro años desde esa firmeza, que es el único día inicial que el
   precepto admite para ese supuesto. La firmeza desplaza `deduction_exercise_deadline` —la caducidad
   del derecho— y no la condición del párrafo tercero del art. 99.tres, que sigue anclada en el
   nacimiento del derecho: si la controversia pendiente aplaza también la rectificación de la
   declaración del período en que se soportaron las cuotas es una duda que el texto fijado no resuelve,
   y este módulo no la decide; queda abierta para el auditor.
6. **El pendiente es el exceso neto de la compensación, y solo se acota en `$0.00` por el lado del
   exceso positivo.** El art. 99.cinco compensa «cuando la cuantía de las deducciones procedentes
   supere el importe de las cuotas devengadas»: con exceso positivo, compensar más de lo que hay no
   puede dejar un pendiente negativo; con un `excess_amount` negativo —dato fuera de dominio del
   llamador (ADR 003 §4.4), porque un saldo a ingresar no es un exceso— el `scope` no fabrica un
   saldo a favor ni acota el importe de entrada en `$0.00` (`ADR 003` §4.1: el modelo no pone suelos
   que la ley no escribe), sino que conserva el signo que llegó. Es lo que hace
   `Money.max of (Money.min of (excess_amount, $0.00)), (excess_amount - compensated_amount)`.
7. **La opción por la devolución excluye la compensación (art. 99.cinco, párrafo segundo).** «sin que
   en tal caso pueda efectuar su compensación en declaraciones-liquidaciones posteriores, cualquiera
   que sea el periodo de tiempo transcurrido hasta que dicha devolución se haga efectiva»: es una
   excepción a la regla del párrafo primero y se modela con `label`/`exception`. Por eso
   `compensation_applies` es falso tanto si el plazo se agotó como si el sujeto pasivo optó por la
   devolución. En los dos casos el pendiente **no** se pone a cero: el precepto impide compensar, no
   extingue el saldo, y publicar `$0.00` sería declarar consumido un exceso que sigue existiendo; por
   eso `pending_excess_after_compensation` devuelve el exceso entero cuando no hay compensación
   aplicable, y el llamador sabe por qué no la hay mirando `compensation_available` y la opción.
8. **Los dos párrafos del art. 99.tres que se transcriben y no se modelan.** El párrafo cuarto
   —requerimiento de la Administración o actuación inspectora— no añade ninguna fecha inicial: cierra
   con «En todo caso, unas y otras cuotas solo podrán deducirse cuando no haya transcurrido el plazo a
   que se refiere el primer párrafo», que es el mismo término que aplican `deduction_right_has_lapsed`
   y `deduction_period_rectification_available`, y el párrafo quinto (ventas ocasionales de medios de
   transporte nuevos, art. 5.uno.e) no tiene entrada en la `catala-metadata` congelada de este ticket.
   Los dos se copian literales porque el artículo se transcribe entero; ninguno de los dos cambia una
   salida de este módulo, y modelarlos exigiría campos que el Planner no congeló.

## Contrato del llamador

Entradas y salidas son las del bloque `catala-metadata` congelado por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-08`, huella
`349d5294689dabdb2764abba36b73ed91a8a8023f498999e5b1dc632fe24ca08`), que se pega completo y sin
cambios. En una frase: cuatro `scope` que no comparten ninguna cifra —el momento de la cuota
soportada, la rectificación por destino, el plazo y la caducidad, y el exceso a compensar— y que
reciben todos sus importes y todas sus fechas del llamador.

```catala-metadata
declaration scope IvaSupportedQuotaTiming:
  # Art. 99.cuatro: momento en que se entienden soportadas las cuotas.
  input invoice_receipt_date content date
  input operation_accrual_date content date
  input accrual_rule_under_article_98_four content boolean
  input deduction_right_accrual_date content date
  output quota_supported_date content date

declaration scope IvaDestinationRectification:
  # Art. 99.dos: rectificación por alteración del destino previsible.
  input intended_destination_changed content boolean
  input destruction_or_loss_not_attributable_to_taxpayer content boolean
  output rectification_required content boolean

declaration scope IvaDeductionExerciseDeadline:
  # Art. 99.tres y art. 100: plazo de cuatro años y caducidad, incluso en los
  # supuestos de concurso y de controversia pendiente.
  input deduction_right_accrual_date content date
  input deduction_exercise_date content date
  input insolvency_declared content boolean
  input insolvency_period_end_date content date
  input dispute_final_resolution_date content optional of date
  internal four_year_period_end content date
  internal insolvency_four_year_period_end content date
  output deduction_exercise_deadline content date
  output deduction_period_rectification_available content boolean
  output deduction_right_has_lapsed content boolean

declaration scope IvaExcessCompensation:
  # Art. 99.cinco: compensación del exceso de cuotas deducibles en periodos
  # posteriores, con el plazo de cuatro años y la opción por la devolución.
  input excess_amount content money
  input origin_period_filing_date content date
  input compensation_claim_date content date
  input compensated_amount content money
  input taxpayer_opts_for_refund content boolean
  internal four_year_period_end content date
  output compensation_deadline content date
  output compensation_available content boolean
  output compensation_applies content boolean
  output pending_excess_after_compensation content money
```

## Artículo 99, apartados uno a cuatro. Momento de la cuota soportada y plazo de ejercicio.

Uno. En las declaraciones-liquidaciones correspondientes a cada uno de los períodos de liquidación, los sujetos pasivos podrán deducir globalmente el montante total de las cuotas deducibles soportadas en dicho período del importe total de las cuotas del Impuesto sobre el Valor Añadido devengadas durante el mismo período de liquidación en el territorio de aplicación del Impuesto como consecuencia de las entregas de bienes, adquisiciones intracomunitarias de bienes o prestaciones de servicios por ellos realizadas.

Dos. Las deducciones deberán efectuarse en función del destino previsible de los bienes y servicios adquiridos, sin perjuicio de su rectificación posterior si aquél fuese alterado.

No obstante, en los supuestos de destrucción o pérdida de los bienes adquiridos o importados, por causa no imputable al sujeto pasivo debidamente justificada, no será exigible la referida rectificación.

Tres. El derecho a la deducción solo podrá ejercitarse en la declaración-liquidación relativa al periodo de liquidación en que su titular haya soportado las cuotas deducibles o en las de los sucesivos, siempre que no hubiera transcurrido el plazo de cuatro años, contados a partir del nacimiento del mencionado derecho.

Sin embargo, en caso de declaración de concurso, el derecho a la deducción de las cuotas soportadas con anterioridad a la misma, que estuvieran pendientes de deducir, deberá ejercitarse en la declaración-liquidación correspondiente al periodo de liquidación en el que se hubieran soportado.

Cuando no se hubieran incluido las cuotas soportadas deducibles a que se refiere el párrafo anterior en dichas declaraciones-liquidaciones, y siempre que no hubiera transcurrido el plazo de cuatro años, contados a partir del nacimiento del derecho a la deducción de tales cuotas, el concursado o, en los casos previstos por el artículo 86.3 de la Ley Concursal, la administración concursal, podrá deducirlas mediante la rectificación de la declaración-liquidación relativa al periodo en que fueron soportadas.

Cuando hubiese mediado requerimiento de la Administración o actuación inspectora, serán deducibles, en las liquidaciones que procedan, las cuotas soportadas que estuviesen debidamente contabilizadas en los libros registros establecidos reglamentariamente para este Impuesto, mientras que las cuotas no contabilizadas serán deducibles en la declaración-liquidación del periodo correspondiente a su contabilización o en las de los siguientes. En todo caso, unas y otras cuotas solo podrán deducirse cuando no haya transcurrido el plazo a que se refiere el primer párrafo.

En el supuesto de las ventas ocasionales a que se refiere el artículo 5, apartado uno, letra e), de esta Ley, el derecho a la deducción solo podrá ejercitarse en la declaración relativa al periodo en que se realice la entrega de los correspondientes medios de transporte nuevos.

Cuatro. Se entenderán soportadas las cuotas deducibles en el momento en que el empresario o profesional que las soportó reciba la correspondiente factura o demás documentos justificativos del derecho a la deducción.

Si el devengo del Impuesto se produjese en un momento posterior al de la recepción de la factura, dichas cuotas se entenderán soportadas cuando se devenguen.

En el caso al que se refiere el artículo 98, apartado cuatro de esta Ley, las cuotas deducibles se entenderán soportadas en el momento en que nazca el derecho a la deducción.

```catala
scope IvaSupportedQuotaTiming:
  # Entradas del llamador: las dos fechas del documento y del devengo y la fecha en que nace el
  # derecho a deducir cuando rige el art. 98.cuatro.

  # Art. 99.cuatro, párrafo primero: «en el momento en que el empresario o profesional que las
  # soportó reciba la correspondiente factura o demás documentos justificativos». Párrafo segundo:
  # «si el devengo del Impuesto se produjese en un momento posterior al de la recepción de la
  # factura, dichas cuotas se entenderán soportadas cuando se devenguen». Las dos ramas son la fecha
  # posterior de las dos; con las dos iguales rige la de la factura, que es el momento que el
  # párrafo primero señala y el que no deja de cumplirse (nota 2).
  label supported_when_invoice_received_or_accrued_art_99_four
  definition quota_supported_date equals
    if operation_accrual_date > invoice_receipt_date then
      operation_accrual_date
    else invoice_receipt_date

  # Art. 99.cuatro, párrafo tercero: en el supuesto del art. 98.cuatro «las cuotas deducibles se
  # entenderán soportadas en el momento en que nazca el derecho a la deducción». Es una excepción al
  # cómputo de los dos primeros párrafos y se encadena con `label`/`exception`, sin condición
  # negativa (AGENTS.md §1.2 y nota 2).
  label supported_when_deduction_right_accrues_art_98_four
  exception supported_when_invoice_received_or_accrued_art_99_four
  definition quota_supported_date
  under condition accrual_rule_under_article_98_four
  consequence equals
    deduction_right_accrual_date
```

```catala
scope IvaDestinationRectification:
  # Art. 99.dos, párrafo primero: la deducción se hace «en función del destino previsible» y se
  # rectifica «si aquél fuese alterado». Sin alteración del destino no hay nada que rectificar.
  label rectification_when_intended_destination_changed_art_99_dos
  definition rectification_required equals
    intended_destination_changed

  # Art. 99.dos, párrafo segundo: «en los supuestos de destrucción o pérdida de los bienes
  # adquiridos o importados, por causa no imputable al sujeto pasivo debidamente justificada, no
  # será exigible la referida rectificación». La excepción va encadenada a la regla general
  # (AGENTS.md §1.2): el hecho del llamador es la concurrencia de la causa no imputable, no su
  # negación.
  label no_rectification_on_destruction_or_loss_art_99_dos
  exception rectification_when_intended_destination_changed_art_99_dos
  definition rectification_required
  under condition destruction_or_loss_not_attributable_to_taxpayer
  consequence equals
    false
```

## Artículo 100. Caducidad del derecho a la deducción.

El derecho a la deducción caduca cuando el titular no lo hubiera ejercitado en los plazos y cuantías señalados en el artículo 99 de esta Ley.

No obstante, en los casos en que la procedencia del derecho a deducir o la cuantía de la deducción esté pendiente de la resolución de una controversia en vía administrativa o jurisdiccional, el derecho a la deducción caducará cuando hubiesen transcurrido cuatro años desde la fecha en que la resolución o sentencia sean firmes.

```catala
scope IvaDeductionExerciseDeadline:
  # Entradas del llamador: la fecha de nacimiento del derecho, la fecha en que se ejercita, y los
  # dos hechos de las ramas especiales —concurso con el fin del período en que se soportaron las
  # cuotas, y controversia con la fecha de firmeza.

  # Art. 99.tres, párrafo primero: «siempre que no hubiera transcurrido el plazo de cuatro años,
  # contados a partir del nacimiento del mencionado derecho». El vencimiento se computa de fecha a
  # fecha con `Date.add_round_down`, que recorta al último día del mes cuando el día equivalente no
  # existe (ADR 003 §2.2 y nota 3).
  definition four_year_period_end equals
    Date.add_round_down of deduction_right_accrual_date, 4 year

  # El contrato congelado por el Planner declara este interno y el módulo lo conserva definido, pero no
  # es el término de la rectificación del párrafo tercero: ese párrafo cuenta los cuatro años «a partir
  # del nacimiento del derecho a la deducción de tales cuotas», que es `four_year_period_end`, y no el
  # fin del período cuya declaración se rectifica (nota 4).
  definition insolvency_four_year_period_end equals
    Date.add_round_down of insolvency_period_end_date, 4 year

  # Art. 100, párrafo segundo: con controversia resuelta, la caducidad se cuenta «desde la fecha en
  # que la resolución o sentencia sean firmes», y no desde el nacimiento del derecho (nota 5). Sin
  # controversia (`Absent`) rige el plazo del art. 99.tres. La rama del concurso no desplaza el
  # término: el párrafo tercero del art. 99.tres vuelve a contar los cuatro años desde el nacimiento
  # del derecho (nota 4).
  definition deduction_exercise_deadline equals
    match dispute_final_resolution_date with pattern
    -- Absent: four_year_period_end
    -- Present content final_resolution:
      Date.add_round_down of final_resolution, 4 year

  # Art. 99.tres y art. 100: el derecho se agota cuando el ejercicio es **posterior** al
  # vencimiento; en el día exacto del vencimiento todavía no ha transcurrido el plazo (nota 3).
  # `Date` compara fechas completas y no redondea nada.
  definition deduction_right_has_lapsed equals
    deduction_exercise_date > deduction_exercise_deadline

  # Art. 99.tres, párrafo tercero: la rectificación de la declaración del período en que se soportaron
  # las cuotas está disponible en el concurso «siempre que no hubiera transcurrido el plazo de cuatro
  # años, contados a partir del nacimiento del derecho a la deducción de tales cuotas», que es el mismo
  # término del párrafo primero (nota 4). Fuera del concurso no hay período que rectificar y el
  # precepto no abre esta vía.
  definition deduction_period_rectification_available equals
    insolvency_declared
    and (deduction_exercise_date <= four_year_period_end)
```

## Artículo 99, apartado cinco. Compensación del exceso y opción por la devolución.

Cinco. Cuando la cuantía de las deducciones procedentes supere el importe de las cuotas devengadas en el mismo periodo de liquidación, el exceso podrá ser compensado en las declaraciones-liquidaciones posteriores, siempre que no hubiesen transcurrido cuatro años contados a partir de la presentación de la declaración-liquidación en que se origine dicho exceso.

No obstante, el sujeto pasivo podrá optar por la devolución del saldo existente a su favor cuando resulte procedente en virtud de lo dispuesto en el Capítulo II de este Título, sin que en tal caso pueda efectuar su compensación en declaraciones-liquidaciones posteriores, cualquiera que sea el periodo de tiempo transcurrido hasta que dicha devolución se haga efectiva.

En la declaración-liquidación, prevista reglamentariamente, referida a los hechos imponibles anteriores a la declaración de concurso se deberá aplicar la totalidad de los saldos acumulados a compensar de periodos de liquidación anteriores a dicha declaración.

```catala
scope IvaExcessCompensation:
  # Entradas del llamador: el exceso del período, la fecha de presentación de la declaración en que
  # se origina, la fecha de la reclamación de compensación, el importe que se compensa y la opción
  # por la devolución.

  # Art. 99.cinco, párrafo primero: «siempre que no hubiesen transcurrido cuatro años contados a
  # partir de la presentación de la declaración-liquidación en que se origine dicho exceso». El
  # término se computa con `Date.add_round_down` y se agota al día siguiente del vencimiento
  # (ADR 003 §2.2 y nota 3).
  definition four_year_period_end equals
    Date.add_round_down of origin_period_filing_date, 4 year

  # Art. 99.cinco, párrafo primero: el plazo de la compensación es ese vencimiento, y el exceso
  # sigue disponible en el día exacto.
  definition compensation_deadline equals
    four_year_period_end

  # Art. 99.cinco, párrafo primero: la compensación está disponible mientras el plazo no se haya
  # agotado, es decir, con la reclamación no posterior al vencimiento.
  definition compensation_available equals
    compensation_claim_date <= four_year_period_end

  # Art. 99.cinco, párrafo primero: con el plazo vivo, el exceso se compensa en las
  # declaraciones-liquidaciones posteriores.
  label compensation_within_four_years_art_99_five
  definition compensation_applies equals
    compensation_available

  # Art. 99.cinco, párrafo segundo: quien opta por la devolución «sin que en tal caso pueda efectuar
  # su compensación en declaraciones-liquidaciones posteriores, cualquiera que sea el periodo de
  # tiempo transcurrido hasta que dicha devolución se haga efectiva». Excepción encadenada, sin
  # condición negativa (AGENTS.md §1.2 y nota 7).
  label refund_option_excludes_later_compensation_art_99_five
  exception compensation_within_four_years_art_99_five
  definition compensation_applies
  under condition taxpayer_opts_for_refund
  consequence equals
    false

  # Art. 99.cinco, párrafo primero: lo que queda pendiente es el exceso menos lo compensado. Con
  # exceso positivo, compensar más de lo que hay no puede dejarlo negativo: el suelo es `$0.00`
  # (nota 6). Con un exceso de entrada negativo —fuera de dominio— no se acota el importe en `$0.00`
  # ni se fabrica un saldo a favor: el signo que llegó se conserva (ADR 003 §4.1), y por eso el suelo
  # es `Money.min of (excess_amount, $0.00)` y no `$0.00`. Sin compensación aplicable —plazo agotado u
  # opción por la devolución— el pendiente es el exceso entero: el precepto impide compensar, no
  # extingue el saldo (nota 7). `Money.max`, `Money.min` y la resta no redondean: son céntimos
  # exactos (ADR 003 §3.b).
  definition pending_excess_after_compensation equals
    let floor_amount equals Money.min of excess_amount, $0.00 in
    if compensation_applies then
      Money.max of floor_amount, (excess_amount - compensated_amount)
    else excess_amount
```
