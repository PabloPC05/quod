> Module Iva_retail_surcharge_rate

# W4-IVR-07 — Recargo de equivalencia: tipos del artículo 161 y cuota repercutida

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-07`; artículos: LIVA 161, LIVA 162). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `533028ee3379d089b3749e702d38c2dd3d2d252906ec9d1404d7568f86b66b92`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaRetailSurchargeRateClass:
  # Art. 161: tipos del recargo de equivalencia.
  -- General
  -- GoodsUnderTheArticle91OneRate
  -- GoodsUnderTheArticle91TwoRate
  -- ManufacturedTobacco

declaration scope IvaRetailSurchargeRate:
  # Art. 161: tipo del recargo aplicable a la operación.
  input rate_class content IvaRetailSurchargeRateClass
  output surcharge_rate content decimal

declaration scope IvaRetailSurchargeAmount:
  # Arts. 161 y 162: cuota del recargo repercutida y liquidada con el Impuesto.
  input rate_class content IvaRetailSurchargeRateClass
  input vat_taxable_base_of_the_operation content money
  internal applicable_surcharge_rate content decimal
  output surcharge_amount content money
```
