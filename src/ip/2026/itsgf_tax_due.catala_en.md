> Module Itsgf_tax_due

# W5-IP-25 — Cuota a ingresar del ITSGF: deducción de la cuota del Impuesto sobre el Patrimonio satisfecha y obligación de declarar

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/ip_itsgf.json`, ticket `W5-IP-25`; artículos: L38/2022 3.15, L38/2022 3.19, L38/2022 3.20). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `596ab44d93e597ace2c4fa1191832ff071def526082d76418f9d715235182569`) al implementar el bloque `catala`.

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
