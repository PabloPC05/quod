> Module Bizkaia_tax_liability
> Using Fiscal_types

# W2-BI-17 — Minoración de cuota por declaración y concepto de cuota líquida (arts. 77 y 78)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-17`; artículos: Bizkaia 77, Bizkaia 78). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `931c5d6c722eef6478965621a3b96fddf6a59cb43c64535840a64807dccfc6c7`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaTaxLiability:
  # Art. 77: minoración de 1.615 euros por declaración. Art. 78: cuota líquida nunca negativa.
  input gross_tax content money
  input general_scale_gross_tax content money
  input total_deductions content money
  internal general_scale_after_reduction content money
  output gross_tax_after_reduction content money
  output net_tax content money
```
