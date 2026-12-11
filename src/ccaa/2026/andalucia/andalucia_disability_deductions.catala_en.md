> Module Andalucia_disability_deductions
> Using Fiscal_types

# W2-AN-07 — Deducciones por discapacidad del contribuyente y de su cónyuge o pareja de hecho

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-07`; artículos: Andalucía 16, Andalucía 17). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `9f7f846b5b7a59ae8bb581b27a7c7488de5bbad1c8aaf12624431f883915b268`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AndaluciaTaxpayerDisabilityDeduction:
  # Arts. 3 y 16.1: 150 euros para los contribuyentes que tengan la consideración de
  # personas con discapacidad (grado igual o superior al 33 por ciento).
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  # Art. 16.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  output taxpayer_disability_deduction content money

declaration scope AndaluciaSpouseDisabilityDeduction:
  # Art. 17.1: 100 euros cuando el cónyuge o la pareja inscrita en el Registro de Parejas
  # de Hecho de Andalucía o en registro análogo no sea declarante por tributación
  # individual y tenga un grado de discapacidad igual o superior al 65 por ciento.
  input spouse_or_partner_disability_level content Fiscal_types.DisabilityLevel
  input spouse_or_partner_files_individual_return content boolean
  # Art. 17.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal spouse_requirement_met content boolean
  internal income_limit_met content boolean
  output spouse_disability_deduction content money
```
