> Module Galicia_isd_multiplier_coefficient
> Using Isd_state_tariff_and_tax

# W5-ISD-GA-06 — Coeficiente multiplicador gallego del patrimonio preexistente y cuota tributaria de la donación

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones.json`, ticket `W5-ISD-GA-06`; artículos: Galicia 10). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`e7b8e7c37461d0003e969282795591c41dea8e74560adfe56c15ee69933934d0`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
# Art. 10 del Decreto Legislativo 1/2011 (Galicia): coeficiente multiplicador autonómico y
# cuota tributaria de la donación. La tabla gallega mantiene el coeficiente 1 en los grupos I y
# II, de modo que la cuota tributaria coincide con la íntegra en esos grupos.
declaration scope GaliciaIsdMultiplierCoefficient:
  # Art. 10: «establecidos en función del patrimonio preexistente del contribuyente y del grupo,
  # según el grado de parentesco señalado en el artículo 6.dos de este texto refundido».
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  internal applicable_coefficient content decimal
  output multiplier_coefficient content decimal

declaration scope GaliciaIsdDonationTaxLiability:
  # Art. 10: «La cuota tributaria por el impuesto sobre sucesiones y donaciones se obtendrá
  # aplicando a la cuota íntegra el coeficiente multiplicador que corresponda». La cuota íntegra
  # llega del módulo de la tarifa autonómica (`W5-ISD-GA-05`).
  input gross_tax content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  # [sub-scope de la spec congelada; lo declara el Coder] coefficient_scope scope GaliciaIsdMultiplierCoefficient
  output multiplier_coefficient content decimal
  output tax_liability content money
```
