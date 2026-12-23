> Module Itsgf_tax_due

# W5-IP-25 — Cuota a ingresar y obligación de declarar del ITSGF

La cuota del Impuesto sobre el Patrimonio solo se deduce hasta el importe que reste de la cuota ITSGF tras las deducciones anteriores. Las deducciones y la cuota final tienen suelo cero.

Quince. Cuota a ingresar del Impuesto sobre el Patrimonio. De la cuota resultante de la aplicación de los apartados anteriores el sujeto pasivo podrá deducir la cuota del Impuesto sobre el Patrimonio del ejercicio efectivamente satisfecha.

Diecinueve. Personas obligadas a presentar declaración. Están obligados a presentar declaración los sujetos pasivos cuya cuota tributaria, determinada de acuerdo con las normas reguladoras del impuesto y una vez aplicadas las deducciones o bonificaciones que procedieren, resulte a ingresar.

No obstante, no están obligados a presentar declaración los sujetos pasivos que tributen directamente al Estado, por no estar cedido el rendimiento del Impuesto sobre el Patrimonio a ninguna Comunidad Autónoma, conforme a lo dispuesto en el artículo 31 de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, salvo que la cuota tributaria de este impuesto resulte a ingresar.

Veinte. Presentación de la declaración. La declaración se efectuará en la forma, plazos y modelos que establezca la persona titular del Ministerio de Hacienda y Función Pública. La presentación de la declaración se realizará por medios telemáticos.

Los sujetos pasivos deberán cumplimentar la totalidad de los datos que les afecten contenidos en las declaraciones y acompañar los documentos y justificantes que se establezcan por la persona titular del Ministerio de Hacienda y Función Pública.

```catala-metadata
# Art. 3, apartados Quince, Diecinueve y Veinte, de la Ley 38/2022: cuota a ingresar del Impuesto
# Temporal de Solidaridad de las Grandes Fortunas con la deducción de la cuota del Impuesto sobre el
# Patrimonio efectivamente satisfecha, y obligación de declarar de los sujetos que tributan
# directamente al Estado por no estar cedido el rendimiento del IP.
declaration scope ItsgfTaxDue:
  # Art. 3.Quince L38/2022: «De la cuota resultante de la aplicación de los apartados anteriores el
  # sujeto pasivo podrá deducir la cuota del Impuesto sobre el Patrimonio del ejercicio efectivamente
  # satisfecha». La cuota del IP llega ya reducida por el art. 31 LIP y con su bonificación
  # autonómica (duda A-2).
  input net_gross_tax content money
  input foreign_tax_deduction content money
  input ceuta_melilla_bonus content money
  input ip_tax_actually_paid content money
  output quota_after_deductions content money
  output ip_quota_deductible content money
  output tax_due content money

declaration scope ItsgfFilingObligation:
  # Art. 3.Diecinueve L38/2022: «Están obligados a presentar declaración los sujetos pasivos cuya cuota
  # tributaria [...] resulte a ingresar».
  input tax_due content money
  # Art. 3.Diecinueve, párr. 2 L38/2022: «no están obligados a presentar declaración los sujetos
  # pasivos que tributen directamente al Estado, por no estar cedido el rendimiento del Impuesto sobre
  # el Patrimonio a ninguna Comunidad Autónoma [...] salvo que la cuota tributaria de este impuesto
  # resulte a ingresar».
  input ip_revenue_ceded_to_community content boolean
  output filing_obligation content boolean
  output exempt_from_filing content boolean
```

```catala
scope ItsgfTaxDue:
  definition quota_after_deductions equals
    Money.max of
      (net_gross_tax - Money.max of (foreign_tax_deduction, $0.00)
        - Money.max of (ceuta_melilla_bonus, $0.00)),
      $0.00
  definition ip_quota_deductible equals
    Money.min of (Money.max of $0.00, ip_tax_actually_paid), quota_after_deductions
  definition tax_due equals Money.max of (quota_after_deductions - ip_quota_deductible), $0.00

scope ItsgfFilingObligation:
  definition filing_obligation equals tax_due > $0.00
  definition exempt_from_filing equals ip_revenue_ceded_to_community = false and tax_due <= $0.00
```
