> Module Canarias_relocation_and_unemployment_deductions
> Using Fiscal_types

# W2-CA-16 — Deducciones por traslado de residencia entre islas y por contribuyentes desempleados

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-16`; artículos: Canarias 8, Canarias 16 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `3646fe7976d1f6afacbc1378e5387147ad69bb2fcbb41c7fff8991b43dc2cb4e`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CanariasIslandRelocationDeduction:
  # Art. 8.1: 300 euros en el período impositivo del cambio de residencia y en el siguiente;
  # art. 8.2: en tributación conjunta se aplica «a cada uno de los contribuyentes que traslade
  # su residencia».
  input relocating_contributors_count content integer
  # Art. 8.1 y 8.2: el importe no puede exceder de «la parte autonómica de la cuota íntegra
  # procedente de rendimientos del trabajo y de actividades económicas», que en conjunta se
  # calcula de forma conjunta para todos los contribuyentes con derecho.
  input regional_gross_tax_from_employment_and_business_income content money
  # Art. 8.4: renta no superior a 46.455 euros (61.770 en conjunta) en el año del traslado.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal relocation_amount content decimal
  output island_relocation_deduction content money

declaration scope CanariasUnemployedDeduction:
  # Art. 16 bis: 120 euros para los contribuyentes que perciban prestaciones por desempleo.
  # El Manual de Renta 2025 precisa que en tributación conjunta puede aplicarla «cada uno de
  # los contribuyentes integrados en la unidad familiar que se encuentre en la indicada
  # situación de desempleo».
  input unemployed_contributors_count content integer
  # Art. 16 bis, guion primero: «Estar en situación legal de desempleo durante más de seis
  # meses del periodo impositivo».
  input legal_unemployment_months content integer
  # Art. 16 bis, guion segundo: rendimientos íntegros del trabajo «superior a 15.876 euros e
  # igual o inferior a 22.000 euros, tanto en tributación individual como en tributación
  # conjunta».
  input gross_employment_income content money
  # Art. 16 bis, guion tercero: la base imponible general y del ahorro, excluida la parte
  # correspondiente a los rendimientos del trabajo, no puede superar 1.600 euros.
  input general_tax_base content money
  input savings_tax_base content money
  input employment_income_in_tax_base content money
  internal unemployment_period_met content boolean
  internal income_conditions_met content boolean
  output unemployed_deduction content money
```
