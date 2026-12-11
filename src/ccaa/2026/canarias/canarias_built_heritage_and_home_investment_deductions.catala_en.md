> Module Canarias_built_heritage_and_home_investment_deductions
> Using Fiscal_types

# W2-CA-06 — Deducciones del inmueble: restauración de bienes de interés cultural e inversión en vivienda habitual

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-06`; artículos: Canarias 6, Canarias 14). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d683696a94b72ce592a5f029218a6cee0d1f91380bed71a38894e2ffce34fe9a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CanariasBuiltHeritageRestorationDeduction:
  # Art. 6: el 10 por 100 de las cantidades destinadas por los titulares de bienes inmuebles
  # ubicados en Canarias a su restauración, rehabilitación o reparación, con el límite del
  # 10 por 100 de la cuota íntegra autonómica.
  input restoration_expenses content money
  input regional_gross_tax content money
  internal deduction_before_limit content decimal
  internal quota_limit content money
  output built_heritage_restoration_deduction content money

declaration scope CanariasPrimaryResidenceInvestmentDeduction:
  # Art. 14: el 5 % si la renta es inferior a 26.035 euros y el 3,5 % si es igual o superior
  # a 26.035 e inferior a 46.455; el 5,5 % y el 4 % si el contribuyente es menor de 40 años.
  # La base máxima es de 6.000 euros anuales por contribuyente.
  input investment_amount content money
  # La renta de la tabla es la base imponible general y del ahorro del contribuyente en
  # régimen de tributación individual (Manual de Renta 2025, «Por inversión en vivienda
  # habitual»: casillas [0435] y [0460] «de su declaración en régimen de tributación
  # individual»), también cuando la declaración sea conjunta (art. 2.3).
  input general_tax_base content money
  input savings_tax_base content money
  input taxpayer_completed_age content integer
  internal contributor_tax_base content money
  internal applicable_rate content decimal
  internal limited_base content money
  output primary_residence_investment_deduction content money
```
