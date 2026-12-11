> Module Valencia_deduction_limits
> Using Fiscal_types

# W2-CV-03 — Límites de base liquidable y minoración proporcional de las deducciones (art. 4.Cuatro, Cinco y art. 7)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-03`; artículos: Valencia 4.Cuatro, Valencia 4.Cinco, Valencia 7). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `acb3883e2f9b2580a21ed07a638a02000186280cf798696b56849e8e25f0454c`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaDeductionsIncomeLimits:
  # Art. 4.Cuatro, párrafo primero: «la suma de la base liquidable general y de la base
  # liquidable del ahorro no podrá ser superior a los 30.000 euros, en tributación individual, o
  # a 47.000 euros, en tributación conjunta», para las deducciones que el párrafo enumera.
  input general_taxable_base content money
  input savings_taxable_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 4.Cinco.1: «los importes y límites de deducción se aplicarán a los contribuyentes cuya
  # suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 27.000
  # euros, en tributación individual, o inferior a 44.000 euros, en tributación conjunta», y la
  # minoración proporcional entre esos importes y los del apartado cuatro.
  internal combined_taxable_base content money
  internal general_limit content money
  internal general_phase_out_floor content money
  internal general_phase_out_width content money
  internal high_income_limit content money
  internal high_income_floor content money
  internal high_income_width content money
  internal special_category_limit content money
  internal special_category_floor content money
  internal special_category_width content money
  # Art. 4.Cuatro, párrafo primero y Cinco.1: deducciones que llevan el límite general.
  output general_income_limit_met content boolean
  output deduction_amount_coefficient content decimal
  # Art. 4.Cuatro, párrafo segundo: «cuando el contribuyente pertenezca a una familia numerosa o
  # monoparental de categoría especial, la suma ... no podrá ser superior a 35.000 euros, en
  # tributación individual, o a 58.000 euros, en tributación conjunta»; Cinco.2 la minora entre
  # 31.000 y 35.000 euros (individual) y entre 54.000 y 58.000 (conjunta).
  output special_category_income_limit_met content boolean
  output special_category_deduction_coefficient content decimal
  # Letras ac, ad y ae del apartado uno: «no sea superior a 60.000 euros en tributación
  # individual y a 78.000 euros en caso de tributación conjunta», con el límite de deducción
  # aplicable por debajo de 54.000 y 72.000 euros y la fórmula 100 × (1 – diferencia / 6.000).
  output high_income_limit_met content boolean
  output high_income_deduction_coefficient content decimal
```
