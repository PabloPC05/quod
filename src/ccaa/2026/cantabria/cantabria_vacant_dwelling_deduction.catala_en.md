> Module Cantabria_vacant_dwelling_deduction
> Using Fiscal_types

# W2-CB-13 — Deducción por el arrendamiento de viviendas vacías (art. 2.17)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-13`; artículos: Cantabria 2.17). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `9a028d93d135960ea06ea880891fef9d191266de3daf6a74b2b2ce20e00aaf61`) al implementar el bloque `catala`.

```catala-metadata
declaration structure CantabriaVacantDwellingLease:
  # Art. 2.17.3: «El importe de la deducción se prorrateará en función del porcentaje de
  # participación en la propiedad del inmueble», tanto en plena propiedad como en usufructo. La
  # fracción se acota en [0, 1] (ADR 003 §4.1).
  data ownership_share content decimal

declaration scope CantabriaVacantDwellingRentalDeduction:
  # Art. 2.17.1: «podrán deducir en la cuota íntegra autonómica 500 euros por cada uno de los
  # bienes inmuebles destinados al arrendamiento de una vivienda». Un elemento por inmueble que
  # cumpla los requisitos del apartado 4 y el límite de tres viviendas por contribuyente.
  input qualifying_vacant_dwellings content list of CantabriaVacantDwellingLease
  internal deduction_amount content decimal
  output vacant_dwelling_rental_deduction content money
```
