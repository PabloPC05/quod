> Module Extremadura_employment_and_widowhood_deductions
> Using Fiscal_types

# W2-EX-02 — Deducciones por trabajo dependiente y para contribuyentes viudos

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-02`; artículos: Extremadura 2, Extremadura 7). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6eb94dc5cca06cdaa099fd4d9dae7bd2fc7d9a0d1fc7e38dc7a1c642d7eb9d46`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraEmploymentIncomeDeduction:
  # Art. 2: 75 euros para los contribuyentes que perciban rendimientos del trabajo cuyo importe
  # íntegro no supere 12.000 euros anuales, siempre que la suma del resto de los rendimientos
  # netos, ganancias y pérdidas patrimoniales e imputaciones de renta no exceda de 300 euros.
  input gross_employment_income content money
  input other_net_income_and_imputed_income content money
  internal requirements_met content boolean
  internal amount content money
  output employment_income_deduction content money

declaration scope ExtremaduraWidowhoodDeduction:
  # Art. 7.1: 100 euros para los contribuyentes viudos. Art. 7.2: 200 euros si el contribuyente
  # viudo tiene a su cargo uno o más descendientes que computan a efectos de aplicar el mínimo
  # por descendientes y que no perciben ningún tipo de renta.
  input widowed_taxpayer content boolean
  input dependent_descendants_computing_for_allowance content boolean
  # Art. 7.3: condena firme por delitos de violencia de género contra el cónyuge fallecido.
  input convicted_of_gender_violence_against_deceased_spouse content boolean
  # Art. 7.1 y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 12 bis: exclusión de los límites de renta para los contribuyentes con residencia
  # habitual en municipios y entidades locales menores de menos de 3.000 habitantes que formen
  # parte de una familia numerosa o sean ascendientes separados con dos hijos.
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  internal article_12_bis_applies content boolean
  internal income_limit_met content boolean
  internal base_amount content money
  output widowhood_deduction content money
```
