> Module Bizkaia_settlement
> Using Fiscal_types

# W2-BI-29 — Cuota diferencial y gravamen especial sobre valores admitidos a negociación (art. 95 y disposición adicional vigesimocuarta)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-29`; artículos: Bizkaia 95, Bizkaia disposición adicional vigesimocuarta). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `cf70fc3911edcc7fbd54beeb5cee29ab1b26ae5021303c908da55a42e2328759`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaListedSecuritiesSpecialLevy:
  # Disposición adicional vigesimocuarta: 3 % sobre el valor de transmisión cuando el conjunto de
  # los valores transmitidos en el ejercicio es inferior a 10.000 euros.
  input transmission_value_of_listed_securities content money
  input option_for_the_special_levy content boolean
  output listed_securities_special_levy content money

declaration scope BizkaiaSettlement:
  # Art. 95: cuota líquida menos retenciones, ingresos a cuenta, pagos fraccionados y, en su caso,
  # cuotas del Impuesto sobre la Renta de no Residentes del período del cambio de residencia.
  input net_tax content money
  input withholdings_and_payments_on_account content money
  input non_resident_tax_paid_on_residence_change content money
  input territory content Fiscal_types.BasqueHistoricalTerritory
  output residence_territory content Fiscal_types.ForalTerritory
  output differential_tax content money
```
