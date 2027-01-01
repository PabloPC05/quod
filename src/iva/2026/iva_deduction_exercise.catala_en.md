> Module Iva_deduction_exercise
> Using Fiscal_types

# W4-IVA-08 — Ejercicio del derecho a la deducción: plazo de cuatro años, caducidad y compensación del exceso de cuotas

Texto literal de la Ley 37/1992 (LIVA), copiado de la instantánea fijada en `sources/MANIFEST.json`. La regla se implementa en los scopes declarados por la catala-metadata congelada.

###### Artículo 99. Ejercicio del derecho a la deducción.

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

Cinco. Cuando la cuantía de las deducciones procedentes supere el importe de las cuotas devengadas en el mismo periodo de liquidación, el exceso podrá ser compensado en las declaraciones-liquidaciones posteriores, siempre que no hubiesen transcurrido cuatro años contados a partir de la presentación de la declaración-liquidación en que se origine dicho exceso.

No obstante, el sujeto pasivo podrá optar por la devolución del saldo existente a su favor cuando resulte procedente en virtud de lo dispuesto en el Capítulo II de este Título, sin que en tal caso pueda efectuar su compensación en declaraciones-liquidaciones posteriores, cualquiera que sea el periodo de tiempo transcurrido hasta que dicha devolución se haga efectiva.

En la declaración-liquidación, prevista reglamentariamente, referida a los hechos imponibles anteriores a la declaración de concurso se deberá aplicar la totalidad de los saldos acumulados a compensar de periodos de liquidación anteriores a dicha declaración.

###### Artículo 100. Caducidad del derecho a la deducción.

El derecho a la deducción caduca cuando el titular no lo hubiera ejercitado en los plazos y cuantías señalados en el artículo 99 de esta Ley.

No obstante, en los casos en que la procedencia del derecho a deducir o la cuantía de la deducción esté pendiente de la resolución de una controversia en vía administrativa o jurisdiccional, el derecho a la deducción caducará cuando hubiesen transcurrido cuatro años desde la fecha en que la resolución o sentencia sean firmes.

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

```catala
scope IvaSupportedQuotaTiming:
  # Art. 99.cuatro: el derecho del art. 98.cuatro desplaza la regla de recepción de factura.
  definition quota_supported_date equals
    if accrual_rule_under_article_98_four then deduction_right_accrual_date
    else if invoice_receipt_date >= operation_accrual_date then invoice_receipt_date
    else operation_accrual_date

scope IvaDestinationRectification:
  # Art. 99.dos: la excepción legal de pérdida no imputable excluye la rectificación.
  label destination_change_requires_rectification_art_99_two
  definition rectification_required equals intended_destination_changed

  label justified_loss_exception_art_99_two
  exception destination_change_requires_rectification_art_99_two
  definition rectification_required
  under condition destruction_or_loss_not_attributable_to_taxpayer
  consequence equals false

scope IvaDeductionExerciseDeadline:
  # Art. 100, párrafo segundo: si hay controversia, el plazo nuevo corre desde la firmeza.
  definition four_year_period_end equals
    Date.add_round_down of deduction_right_accrual_date, 4 year

  definition insolvency_four_year_period_end equals
    Date.add_round_down of deduction_right_accrual_date, 4 year

  definition deduction_exercise_deadline equals
    match dispute_final_resolution_date with pattern
    -- Absent: four_year_period_end
    -- Present content final_resolution_date:
        Date.add_round_down of final_resolution_date, 4 year

  # Art. 99.tres: ejercicio ordinario hasta la fecha final; en concurso, la rectificación
  # de la declaración del periodo en que se soportó la cuota sigue dentro de ese mismo plazo.
  definition deduction_period_rectification_available equals
    insolvency_declared and deduction_exercise_date > insolvency_period_end_date
      and deduction_exercise_date <= insolvency_four_year_period_end

  # La caducidad ocurre una vez transcurrido el plazo, no en la fecha límite inclusive.
  definition deduction_right_has_lapsed equals
    deduction_exercise_date > deduction_exercise_deadline

scope IvaExcessCompensation:
  definition four_year_period_end equals
    Date.add_round_down of origin_period_filing_date, 4 year

  definition compensation_deadline equals four_year_period_end

  definition compensation_available equals
    excess_amount > $0 and compensation_claim_date <= compensation_deadline

  # El derecho a solicitar devolución excluye la compensación posterior (art. 99.cinco).
  label compensation_without_refund_option_art_99_five
  definition compensation_applies equals
    compensation_available and compensated_amount > $0

  label refund_option_excludes_later_compensation_art_99_five
  exception compensation_without_refund_option_art_99_five
  definition compensation_applies
    under condition taxpayer_opts_for_refund
    consequence equals false

  definition pending_excess_after_compensation equals
    if taxpayer_opts_for_refund then $0
    else Money.max of $0, ((Money.max of $0, excess_amount) - (Money.max of $0, compensated_amount))
```
