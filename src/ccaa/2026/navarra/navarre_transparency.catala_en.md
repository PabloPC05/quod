> Module Navarre_transparency

# W2-NA-22 — Imputación de rentas en régimen de transparencia fiscal internacional (art. 51)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-22`; artículos: CCAA_NAVARRA 51). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d7cf8d925839908f4d35bb74dbd1e7d34c54d28581dd2673ee8c0406381f1078`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreTransparencyImputation:
  # Art. 51.1.a): participación igual o superior al 50 por 100 al cierre del ejercicio social.
  input ownership_percentage_at_closing content decimal
  # Art. 51.1.b): gravamen extranjero inferior al 75 por 100 del que habría correspondido.
  input foreign_tax_paid content money
  input foreign_tax_under_spanish_rules content money
  # Art. 51.2 y 3: medios materiales y personales, y rentas de las letras del apartado 3.
  input has_material_and_personnel_means content boolean
  input article_51_3_income_sum content money
  input total_entity_taxable_income content money
  input at_least_two_thirds_from_non_related_parties content boolean
  # Art. 51.4: no se imputan las rentas del apartado 3 que sumen menos del 15 por 100.
  # Art. 51.8: deducción por el impuesto satisfecho en el extranjero.
  internal imputation_threshold content decimal
  output imputed_income content money
  output foreign_tax_deduction_limit content money
```
