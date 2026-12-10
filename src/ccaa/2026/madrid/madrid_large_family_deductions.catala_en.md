> Module Madrid_large_family_deductions
> Using Fiscal_types

# W2-M-14 — Deducción por la obtención de la condición de familia numerosa y para familias con dos o más descendientes e ingresos reducidos (arts. 13 bis y 14)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-14`; artículos: CCAA_MADRID 13 bis, CCAA_MADRID 14). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `b6cf3042923bb9e89d930895a791b30df1ac17ef5a4c74f38e4523e62f6c7b1b`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration enumeration MadridLargeFamilyCategory:
  -- General
  -- Special

declaration scope MadridLargeFamilyDeduction:
  # Art. 13 bis: 50 % de la cuota íntegra autonómica en la categoría general,
  # con el límite de 6.186 euros individuales y 12.372 conjuntos, y 100 % en la
  # especial, con el límite de 12.372 euros individuales y 24.744 conjuntos.
  input regional_gross_tax content money
  input large_family_category content MadridLargeFamilyCategory
  input filing_mode content Fiscal_types.FilingMode
  internal deduction_amount content decimal
  internal annual_cap content money
  output large_family_deduction content money

declaration scope MadridLowIncomeLargeFamilyDeduction:
  # Art. 14: 10 % de la cuota íntegra autonómica minorada en el resto de
  # deducciones autonómicas y en la parte estatal aplicada sobre ella, si la
  # suma de bases imponibles no supera 24.744 euros.
  input regional_gross_tax content money
  input other_regional_deductions content money
  input state_deductions_against_regional_gross_tax content money
  input general_tax_base content money
  input savings_tax_base content money
  input entitled_descendants_count content integer
  internal remaining_regional_gross_tax content decimal
  internal deduction_amount content decimal
  output low_income_large_family_deduction content money
```
