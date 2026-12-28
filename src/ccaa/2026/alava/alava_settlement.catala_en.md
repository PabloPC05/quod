> Module Alava_settlement

```catala-metadata
declaration structure AlavaPendingDescendantDeduction:
  data origin_year content integer
  data amount content money

declaration scope AlavaTaxLiability:
  # Arts. 78 y 94 bis. Importes documentados y pendientes del art. 79 por ejercicio.
  input gross_tax content money
  input descendants_deduction content money
  input disability_or_dependency_deduction content money
  input age_deduction content money
  input widowhood_deduction content money
  input other_admissible_deductions content money
  input taxpayer_age content integer
  input pending_descendant_deductions content list of AlavaPendingDescendantDeduction
  output eligible_prior_descendant_deduction content money
  output total_deductions content money
  output net_tax content money

declaration scope AlavaSettlement:
  # Art. 95. Retenciones y pagos documentados, sin solapamiento entre letras.
  input net_tax content money
  input withholdings content money
  input payments_on_account content money
  input instalment_payments content money
  input special_withholdings content money
  input acquired_residence_during_period content boolean
  input residence_change_withholdings_and_payments content money
  input non_resident_tax_paid_on_residence_change content money
  output total_payments_on_account content money
  output differential_tax content money
```

## NF-33-2013 · 2397-2401

Artículo 78. Concepto de cuota líquida.

1. Se entenderá por cuota líquida la cantidad resultante de minorar la cuota íntegra en el importe de las deducciones que procedan de las previstas en este Título, así como las que expresamente se indiquen en Norma Foral.

2. En ningún caso la cuota líquida podrá ser negativa.

## NF-33-2013 · 3279-3281

Artículo 94. Justificación documental.

La aplicación de las deducciones reguladas en este Título estará condicionada a la aportación de los documentos que las justifiquen. Dichos documentos deberán estar ajustados a los requisitos exigidos por las normas reguladoras del deber de expedir y entregar facturas que incumbe a los empresarios y profesionales, cuando así proceda.

## NF-33-2013 · 3287-3299

Artículo 94 bis. (35) Régimen especial para la aplicación de determinadas deducciones por las personas contribuyentes.

1. Las y los contribuyentes podrán deducir las cantidades correspondientes a las deducciones contempladas en el artículo 86 de esta Norma Foral que no hayan podido deducirse en el período impositivo en el que se generó el derecho a su aplicación, por insuficiencia de cuota íntegra, respetando los porcentajes, límites y demás requisitos establecidos para el período impositivo en que se generaron.

Adicionalmente, los y las contribuyentes menores de 36 años podrán deducir las cantidades correspondientes a las deducciones contempladas en los artículos 79 y 87 de esta Norma Foral que no hayan podido deducirse en el período impositivo en el que se generó el derecho a su aplicación por insuficiencia de cuota íntegra, respetando los porcentajes, límites y demás requisitos establecidos para el período impositivo en que se generaron.

Las cantidades no deducidas a las que se refieren los párrafos anteriores se podrán deducir hasta agotar el importe de la deducción correspondiente, en las autoliquidaciones de los periodos impositivos que finalicen en los cinco años inmediatos siguientes al período impositivo del que procedan, sin que puedan practicarse fuera del plazo de cinco años mediante la acumulación a deducciones pendientes de períodos impositivos posteriores.

En el supuesto de las deducciones generadas al amparo de los artículos 79 y 87 será requisito asimismo que a la fecha de devengo del Impuesto en el período en que se van a aplicar las cantidades no deducidas correspondientes a las deducciones trasladadas la o el contribuyente tenga menos de 36 años.

2. La aplicación de lo dispuesto en el apartado 1 anterior se realizará en el periodo impositivo inmediato en que exista cuota íntegra suficiente.

La aplicación de las deducciones generadas en los periodos impositivos anteriores se realizará con anterioridad a las deducciones que por dichos conceptos deducibles se hayan generado en el período impositivo en que se va a hacer efectivo, en todo o en parte, el traslado de deducciones pendientes de aplicación.

## NF-33-2013 · 3305-3315

Artículo 95. Cuota diferencial.

1. La cuota diferencial será el resultado de minorar la cuota líquida en las siguientes cuantías:

a) Las retenciones, los ingresos a cuenta y los pagos fraccionados previstos en la normativa tributaria.

b) Las retenciones a que se refiere el apartado 3 del artículo 106 de esta Norma Foral.

c) Cuando el contribuyente adquiera su condición por cambio de residencia, las retenciones e ingresos a cuenta a que se refiere el apartado 2 del artículo 106 de la presente Norma Foral, así como las cuotas satisfechas del Impuesto sobre la Renta de no Residentes y devengadas durante el período impositivo en que se produzca el cambio de residencia.

2. La deducción de las cantidades citadas en el apartado anterior estará condicionada, en todo caso, a la justificación documental de las mismas.

## W2-VI-12 · Cuota líquida, arrastre de descendientes y cuota diferencial

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

scope AlavaTaxLiability:
  label current_year
  definition eligible_prior_descendant_deduction equals $0
  exception current_year
  definition eligible_prior_descendant_deduction
  under condition taxpayer_age < 36
  consequence equals
    $1 * (Decimal.sum of (map each pending among pending_descendant_deductions to
      (if pending.origin_year >= 2021 and pending.origin_year < 2026
       then positive of pending.amount else 0.0)))

  definition total_deductions equals
    $1 * ((decimal of eligible_prior_descendant_deduction) + (positive of descendants_deduction)
      + (positive of disability_or_dependency_deduction) + (positive of age_deduction)
      + (positive of widowhood_deduction) + (positive of other_admissible_deductions))
  definition net_tax equals Money.max of $0, (gross_tax - total_deductions)

scope AlavaSettlement:
  definition total_payments_on_account equals
    let additional_payments equals
      if acquired_residence_during_period then
        (positive of residence_change_withholdings_and_payments)
          + (positive of non_resident_tax_paid_on_residence_change)
      else 0.0 in
    $1 * ((positive of withholdings) + (positive of payments_on_account)
      + (positive of instalment_payments) + (positive of special_withholdings)
      + additional_payments)
  definition differential_tax equals (Money.max of $0, net_tax) - total_payments_on_account
```
