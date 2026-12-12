> Module Bizkaia_scale
> Using Fiscal_types
> Using Fiscal_math

# W2-BI-16 — Cuota íntegra: escala general, escala del ahorro y tipos medios de gravamen (arts. 74, 75 y 76)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-16`; artículos: Bizkaia 74, Bizkaia 75, Bizkaia 76). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7ed26c562af46f29886749599d7ea905c591dd9cf4388411a142ef872857ecff`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaGeneralScale:
  # Art. 75.1: escala de ocho filas. Art. 75.2: tipo medio general en fracción, dos decimales.
  input general_taxable_base content money
  output general_scale content list of Fiscal_math.ScaleBracket
  output general_gross_tax content money
  output general_average_tax_rate content optional of decimal

declaration scope BizkaiaSavingsScale:
  # Art. 76.1: escala del ahorro de nueve filas. Art. 76.2: tipo medio del ahorro.
  input savings_taxable_base content money
  output savings_scale content list of Fiscal_math.ScaleBracket
  output savings_gross_tax content money
  output savings_average_tax_rate content optional of decimal

declaration scope BizkaiaGrossTax:
  # Art. 74: suma de la escala general, la del ahorro y, cuando proceda, el gravamen especial de
  # la disposición adicional vigesimocuarta. La minoración del art. 77 la aplica W2-BI-17 sobre la
  # parte general: aquí la escala general llega sin minorar.
  input general_gross_tax content money
  input savings_gross_tax content money
  input listed_securities_special_levy content money
  output gross_tax content money
```
