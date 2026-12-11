> Module Valencia_tax_liability
> Using Fiscal_types

# W2-CV-24 — Cierre de la comunidad: cuota íntegra, deducción por dos o más descendientes y cuota líquida autonómica (art. 4.Uno.t, LIRPF 73 y 77)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-24`; artículos: Valencia 4.Uno.t, LIRPF 73, LIRPF 77). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a8dddb63cf3e39b57298101a8f186e7a7846571b0a748e47ca587d0d62fbec89`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaTaxLiability:
  # Arts. 73 y 74.1 LIRPF: cuota íntegra autonómica de cada tipo de renta, que calcula
  # Valencia_scale.
  input general_base_regional_gross_tax content money
  input savings_base_regional_gross_tax content money
  # Art. 56.3 LIRPF: mínimo personal y familiar autonómico y estatal, para el ajuste del art. 56.3.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68».
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del art. 4 de la Ley 13/1997 que el contribuyente
  # aplica, cada una ya con sus límites y con las incompatibilidades resueltas por quien llama.
  # La deducción de la letra t) no entra en esta lista: se calcula sobre el resultado.
  input regional_deductions content list of money
  # Art. 4.Uno.t): «Por contribuyentes con dos o más descendientes: el 10 % del importe de la cuota
  # íntegra autonómica, en tributación individual o conjunta, una vez deducidas de la misma las
  # minoraciones para determinar la cuota líquida autonómica, excluida la presente deducción».
  input two_or_more_allowance_generating_descendants content boolean
  # Art. 4.Uno.t).2: «Que la suma de las siguientes bases imponibles no sea superior a 30.000
  # euros»: la del contribuyente, la de los descendientes con derecho al mínimo y la de los demás
  # miembros de la unidad familiar que tributen conjuntamente.
  input family_unit_tax_bases_sum content money
  # Disposición adicional 48.ª LIRPF: la deducción «aplicable a las unidades familiares
  # formadas por residentes fiscales en Estados miembros de la Unión Europea o del Espacio
  # Económico Europeo» (casilla 0566), en la parte imputada a la cuota autonómica, minora
  # también la base de la letra t). Es lo que el Manual de Renta 2025 resta además de las
  # demás deducciones autonómicas, «una vez deducidas de la misma las minoraciones para
  # determinar la cuota líquida autonómica, excluida la presente deducción» (ADR 005 §15).
  input additional_provision_48_deduction_imputed_to_regional_quota content money
  internal half_of_article_68_2_to_68_5_deductions content decimal
  internal regional_deductions_total content decimal
  # Cuota íntegra autonómica menos el 50 % del art. 68, las deducciones autonómicas y la
  # DA 48.ª, en `decimal` y con suelo en $0 antes de aplicar el 10 %.
  internal multi_descendant_deduction_base content decimal
  internal regional_net_tax_liability_before_floor content decimal
  # Art. 4.Uno.t): se publica aparte para que el Integrador la reste como una deducción más del
  # art. 77.1.b) sin volver a calcular su base.
  output regional_multi_descendant_deduction content money
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
  output regional_net_tax_liability content money
```
