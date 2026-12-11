> Module BalearicIslands_language_and_third_sector_donations_deductions
> Using Fiscal_types

# W2-IB-09 — Deducciones por donaciones al fomento de la lengua catalana y a entidades del tercer sector

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-09`; artículos: Illes Balears 5 quater, Illes Balears 5 quinquies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `83d029968391fb3e65b4be39833bc3318caf2195638a4d3cbe68ff3af87c9018`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BalearicIslandsCatalanLanguageDonationsDeduction:
  # Art. 5 quater.1: «una deducción del 15 % de las donaciones dinerarias ..., hasta el límite
  # del 10 % de la cuota íntegra autonómica, a entidades que tengan por objeto el fomento de la
  # lengua catalana».
  input donations_amount content money
  # Cuota íntegra autonómica (salida `regional_gross_tax` de BalearicIslandsGrossTax,
  # W2-IB-01); en la tanda paralela entra como dato del llamador.
  input regional_gross_tax content money
  # Art. 5 quater.2: certificado de la entidad donataria y, para la letra c), resolución de la
  # consejería competente en materia de política lingüística: hechos del llamador.
  input requirements_met content boolean
  internal donation_deduction content decimal
  internal gross_tax_cap content decimal
  output catalan_language_donations_deduction content money

declaration scope BalearicIslandsThirdSectorDonationsDeduction:
  # Art. 5 quinquies.1: «una deducción del 25 %, aplicable sobre una base máxima de 165 euros, de
  # las donaciones dinerarias que se hagan durante el periodo impositivo, a favor de las
  # entidades sin ánimo de lucro a las que se refiere la Ley 3/2018 ... que, además, cumplan los
  # requisitos de los artículos 2 y 3 de la Ley 49/2002 ... o estén parcialmente exentas del
  # impuesto sobre sociedades de acuerdo con el artículo 9.3 de la Ley 27/2014».
  input donations_amount content money
  # Art. 5 quinquies.2: certificado de la entidad beneficiaria (hecho del llamador).
  input certificate_available content boolean
  internal deductible_base content decimal
  output third_sector_donations_deduction content money
```
