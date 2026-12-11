> Module CastileLaMancha_relocation_deduction
> Using Fiscal_types

# W2-CM-11 — Deducción por traslado de vivienda habitual a municipios en riesgo de despoblación (art. 12 quater)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-11`; artículos: Castilla-La Mancha 12 quater). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ff401a912c40e49d23fd95012568fedd8403ccea00ed5511a36b71969c1e842e`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileLaManchaRelocationDeduction:
  # Art. 12 quater.1: 500 euros por los gastos ocasionados al trasladar la residencia habitual
  # por motivos laborales a un municipio de las zonas del art. 12 de la Ley 2/2021, en el período
  # impositivo del cambio y en el siguiente. En tributación conjunta se aplica por cada
  # contribuyente que traslade su residencia (apartado 1.c).
  input relocating_taxpayers content integer
  # Art. 12 quater.1.a): la base liquidable del período en que comenzaron a aplicarse las
  # deducciones debe ser inferior a 22.946 euros en tributación individual o a 31.485 euros en
  # tributación conjunta.
  input general_taxable_base content money
  input savings_taxable_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 12 quater.1.b) y c): el importe no puede exceder de la parte autonómica de la cuota
  # íntegra procedente de los rendimientos del trabajo y de las actividades económicas. El Manual
  # de Renta 2025 precisa que en tributación conjunta el límite es único para la declaración
  # aunque la deducción sea de 500 euros por contribuyente.
  input regional_gross_tax_on_employment_and_business_income content money
  internal combined_taxable_base content money
  internal income_limit_met content boolean
  internal gross_amount content money
  output relocation_deduction content money
```
