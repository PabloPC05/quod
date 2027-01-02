> Module Itsgf_joint_limit

# W5-IP-24 — Límite conjunto de las cuotas de IRPF, Patrimonio y Grandes Fortunas

El límite resta las partes excluidas por remisión al artículo 31 de la LIP. La reducción se limita al 80 % de la cuota íntegra ITSGF; en tributación familiar se acumulan las cuotas ITSGF y se reparte la reducción según la cuota individual.

Doce. Límite de la cuota íntegra.

1\. La cuota íntegra de este impuesto, conjuntamente con las cuotas del Impuesto sobre la Renta de las Personas Físicas y del Impuesto sobre el Patrimonio, no podrá exceder, para los sujetos pasivos sometidos al impuesto por obligación personal, del 60 por 100 de la suma de las bases imponibles del primero.

A estos efectos, resultarán aplicables las reglas sobre el límite de la cuota íntegra del Impuesto sobre el Patrimonio, establecidas en la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, si bien, en el supuesto de que la suma de las cuotas de los tres impuestos supere el límite anterior, se reducirá la cuota de este impuesto hasta alcanzar el límite indicado, sin que la reducción pueda exceder del 80 por 100.

2\. Cuando los componentes de una unidad familiar hayan optado por la tributación conjunta en el Impuesto sobre la Renta de las Personas Físicas, el límite de las cuotas íntegras conjuntas de dicho impuesto, de la del Impuesto sobre el Patrimonio y de la de este impuesto, se calculará acumulando las cuotas íntegras devengadas por aquellos en estos dos últimos tributos. En su caso, la reducción que proceda practicar se prorrateará entre los sujetos pasivos en proporción a sus respectivas cuotas íntegras en este impuesto, sin perjuicio de lo dispuesto en el apartado anterior.

Trece. Impuestos satisfechos en el extranjero. En el caso de obligación personal de contribuir y sin perjuicio de lo que se disponga en los Tratados o Convenios Internacionales, resultará aplicable en este impuesto la deducción por impuestos satisfechos en el extranjero en los términos establecidos en la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

Catorce. Bonificación de la cuota en Ceuta y Melilla. Si entre los bienes o derechos de contenido económico computados para la determinación de la base imponible figurase alguno situado o que debiera ejercitarse o cumplirse en Ceuta y Melilla y sus dependencias, a la parte de la cuota que proporcionalmente corresponda a los mencionados bienes o derechos le resultará aplicable la bonificación de la cuota en Ceuta y Melilla regulada en la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

```catala-metadata
# Art. 3, apartados Doce a Catorce, de la Ley 38/2022: límite conjunto del 60 por 100 de la suma de las
# bases imponibles del IRPF para las cuotas del IRPF, del Impuesto sobre el Patrimonio y del Impuesto
# Temporal de Solidaridad de las Grandes Fortunas, con la reducción tope del 80 por 100 sobre la cuota
# del ITSGF, más la deducción por impuestos satisfechos en el extranjero y la bonificación de Ceuta y
# Melilla por remisión a la Ley 19/1991.
declaration scope ItsgfJointLimit:
  # Art. 3.Doce.1 L38/2022: «La cuota íntegra de este impuesto, conjuntamente con las cuotas del
  # Impuesto sobre la Renta de las Personas Físicas y del Impuesto sobre el Patrimonio, no podrá
  # exceder [...] del 60 por 100 de la suma de las bases imponibles del primero».
  input itsgf_gross_tax content money
  input ip_gross_tax content money
  input irpf_gross_tax content money
  input irpf_general_taxable_base content money
  input irpf_savings_taxable_base content money
  # Art. 3.Doce.1 L38/2022: «resultarán aplicables las reglas sobre el límite de la cuota íntegra del
  # Impuesto sobre el Patrimonio, establecidas en la Ley 19/1991», con las exclusiones de las letras
  # a) y b) del art. 31.1 LIP.
  input long_term_gains_in_savings_base content money
  input irpf_gross_tax_on_long_term_gains content money
  input itsgf_gross_tax_on_assets_not_producing_irpf_income content money
  # Art. 3.Doce.2 L38/2022: tributación conjunta de la unidad familiar, con acumulación de las cuotas
  # del IP y del ITSGF y prorrateo «en proporción a sus respectivas cuotas íntegras en este impuesto».
  input joint_filing_in_family_unit content boolean
  input family_unit_itsgf_gross_tax content list of money
  # Art. 3.Doce.1 y 3.Doce.2 L38/2022, por remisión al art. 31.uno.b) LIP: se excluyen las partes
  # familiares de las cuotas de IP e ITSGF correspondientes a bienes no susceptibles de producir
  # rendimientos gravados por IRPF.
  input ip_gross_tax_on_assets_not_producing_irpf_income content money
  input family_unit_ip_gross_tax content list of money
  input family_unit_ip_gross_tax_on_assets_not_producing_irpf_income content money
  input family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income content money
  internal adjusted_bases_sum content money
  internal adjusted_itsgf_gross_tax content money
  internal family_reduction_amount_decimal content decimal
  internal reduction_amount_decimal content decimal
  output limit_amount content money
  output excess_amount content money
  output reduction_amount content money
  output net_gross_tax content money

declaration scope ItsgfForeignTaxDeduction:
  # Art. 3.Trece L38/2022: «resultará aplicable en este impuesto la deducción por impuestos
  # satisfechos en el extranjero en los términos establecidos en la Ley 19/1991», es decir, el art. 32
  # LIP con su tipo medio efectivo expresado con dos decimales (art. 32.2 LIP).
  input foreign_tax_paid content money
  input gross_tax content money
  input liquidable_base content money
  input foreign_taxed_liquidable_base content money
  output effective_average_rate content decimal
  output deduction_amount content money

declaration scope ItsgfCeutaMelillaBonus:
  # Art. 3.Catorce L38/2022: «a la parte de la cuota que proporcionalmente corresponda a los
  # mencionados bienes o derechos le resultará aplicable la bonificación de la cuota en Ceuta y
  # Melilla regulada en la Ley 19/1991».
  input ceuta_melilla_assets_value content money
  input total_computable_assets_value content money
  input gross_tax content money
  output asset_share content decimal
  output bonus_amount content money
```

```catala
scope ItsgfJointLimit:
  definition adjusted_bases_sum equals
    (Money.max of $0.00, irpf_general_taxable_base)
    + (Money.max of $0.00, (irpf_savings_taxable_base - long_term_gains_in_savings_base))
  # La cuota acumulada conserva su importe íntegro para el tope del 80 %. La exclusión de la
  # letra b) por remisión se aplica solo al exceso comparado con el 60 % (ADR 086).
  definition adjusted_itsgf_gross_tax equals
    if joint_filing_in_family_unit
    then Money.sum of (map each quota among family_unit_itsgf_gross_tax to Money.max of $0.00, quota)
    else itsgf_gross_tax
  definition limit_amount equals $1.00 * (60% * (decimal of adjusted_bases_sum))
  definition excess_amount equals
    Money.max of $0.00,
      ((Money.max of (irpf_gross_tax - irpf_gross_tax_on_long_term_gains), $0.00)
        + (if joint_filing_in_family_unit
           then Money.max of $0.00,
             (Money.sum of (map each quota among family_unit_ip_gross_tax to Money.max of $0.00, quota)
               - Money.max of $0.00, family_unit_ip_gross_tax_on_assets_not_producing_irpf_income)
           else Money.max of $0.00,
             (ip_gross_tax - Money.max of $0.00, ip_gross_tax_on_assets_not_producing_irpf_income))
        + (Money.max of
            (adjusted_itsgf_gross_tax
              - (if joint_filing_in_family_unit
                 then Money.max of $0.00, family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income
                 else Money.max of $0.00, itsgf_gross_tax_on_assets_not_producing_irpf_income)),
            $0.00)
        - limit_amount)
  definition family_reduction_amount_decimal equals
    if adjusted_itsgf_gross_tax > $0.00
    then Decimal.min of
      (decimal of excess_amount),
      (80% * (decimal of adjusted_itsgf_gross_tax))
    else 0.0
  definition reduction_amount_decimal equals
    if joint_filing_in_family_unit
    then
      if Money.sum of (map each quota among family_unit_itsgf_gross_tax to
        Money.max of $0.00, quota) = $0.00
      then 0.0
      else
        family_reduction_amount_decimal
          * (decimal of (Money.max of $0.00, itsgf_gross_tax)
            / decimal of (Money.sum of (map each quota among family_unit_itsgf_gross_tax to
                Money.max of $0.00, quota)))
    else family_reduction_amount_decimal
  definition reduction_amount equals money of reduction_amount_decimal
  definition net_gross_tax equals
    money of (Decimal.max of 0.0,
      ((decimal of itsgf_gross_tax) - reduction_amount_decimal))

scope ItsgfForeignTaxDeduction:
  # Art. 32.2 LIP manda expresar el tipo medio efectivo con dos decimales: el porcentaje se
  # redondea primero conforme al ADR 003 §3.e.1; el importe se calcula después en decimal (§3.c.1).
  definition effective_average_rate equals
    if liquidable_base > $0.00
    then Decimal.round_to_decimal of
      (100.0 * ((decimal of (Money.max of $0.00, gross_tax)) / (decimal of liquidable_base))), 2
    else 0.0
  definition deduction_amount equals
    Money.min of (Money.max of $0.00, foreign_tax_paid),
      money of
        ((effective_average_rate / 100.0)
          * (decimal of (Money.max of $0.00, foreign_taxed_liquidable_base)))

scope ItsgfCeutaMelillaBonus:
  definition asset_share equals
    if total_computable_assets_value > $0.00
    then (decimal of (Money.max of $0.00, ceuta_melilla_assets_value))
      / (decimal of total_computable_assets_value)
    else 0.0
  definition bonus_amount equals
    Money.max of $0.00,
      money of (75% * asset_share * (decimal of (Money.max of $0.00, gross_tax)))
```
