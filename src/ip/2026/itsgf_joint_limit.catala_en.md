> Module Itsgf_joint_limit

# W5-IP-24 — Límite conjunto de las cuotas de IRPF, Patrimonio y Grandes Fortunas, impuestos satisfechos en el extranjero y bonificación de Ceuta y Melilla

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/ip_itsgf.json`, ticket `W5-IP-24`; artículos: L38/2022 3.12, L38/2022 3.13, L38/2022 3.14). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `c7b8426bd27fa330a90a291fddaa70c49fa66f6e7f5c392c3196df492c2b1eec`) al implementar el bloque `catala`.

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
  internal adjusted_bases_sum content money
  internal adjusted_itsgf_gross_tax content money
  output limit_amount content money
  output excess_amount content money
  output reduction_amount content money
  output net_gross_tax content money

declaration scope ItsgfForeignTaxDeduction:
  # Art. 3.Trece L38/2022: «resultará aplicable en este impuesto la deducción por impuestos
  # satisfechos en el extranjero en los términos establecidos en la Ley 19/1991», es decir, el art. 32
  # LIP con su tipo medio efectivo.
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
