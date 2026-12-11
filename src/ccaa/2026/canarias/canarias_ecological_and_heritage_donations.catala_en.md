> Module Canarias_ecological_and_heritage_donations
> Using Fiscal_types

# W2-CA-04 — Donaciones con finalidad ecológica y para el patrimonio histórico de Canarias, con sus requisitos

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-04`; artículos: Canarias 3, Canarias 4, Canarias 5). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `4e190c676f25c8ce103ff9f508a4069f918c6d5719b8e8b9b456a4b8d44eff40`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CanariasEcologicalDonationsDeduction:
  # Art. 3.1: el 10 por 100 de las donaciones dinerarias puras y simples efectuadas a
  # entidades públicas canarias o a entidades sin fines lucrativos cuya finalidad exclusiva
  # sea la defensa del medio ambiente.
  input donation_amount content money
  # Art. 3.1 y 3.2: el importe no puede exceder del 10 % de la cuota íntegra autonómica ni
  # de 150 euros por contribuyente. En tributación conjunta cada contribuyente aplica su
  # límite individual de 150 euros y el 10 % se calcula sobre la cuota conjunta (Manual de
  # Renta 2025, «Por donaciones con finalidad ecológica»).
  input regional_gross_tax content money
  internal quota_limit content money
  internal annual_limit content money
  internal donation_deduction_before_limits content decimal
  output ecological_donations_deduction content money

declaration scope CanariasHeritageDonationsDeduction:
  # Art. 4.1: el 20 por 100 de las cantidades donadas para la rehabilitación o conservación
  # de bienes del patrimonio histórico de Canarias inscritos en el Registro Canario de
  # Bienes de Interés Cultural o incluidos en el Inventario de Bienes Muebles (art. 5 para
  # los requisitos de certificación).
  input donation_amount content money
  # Art. 4.1 y 4.2: límite del 10 % de la cuota íntegra autonómica y 150 euros por
  # contribuyente, con el mismo reparto en conjunta que la deducción ecológica.
  input regional_gross_tax content money
  internal quota_limit content money
  internal annual_limit content money
  internal donation_deduction_before_limits content decimal
  output heritage_donations_deduction content money
```
