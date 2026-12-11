> Module Canarias_rental_market_placement_deduction
> Using Fiscal_types

# W2-CA-10 — Deducción por la puesta de viviendas en el mercado de arrendamiento de viviendas habituales

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-10`; artículos: Canarias 16). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7102f12084af0de50157fd959bffcd8ecec0095d249176975ec165a5b82d2a37`) al implementar el bloque `catala`.

```catala-metadata
declaration structure CanariasPropertyPlacedInRentalMarket:
  # Art. 16.1: 1.000 euros por cada bien inmueble radicado en Canarias destinado al
  # arrendamiento de vivienda; art. 16.2: el importe se prorratea en función del porcentaje
  # de participación en la propiedad o usufructo.
  data ownership_share content decimal

declaration scope CanariasRentalMarketPlacementDeduction:
  # Art. 16.1 y 16.3.c): la deducción es única por cada inmueble y se aplica a un máximo de
  # cinco inmuebles, excluidos garajes y trasteros; la lista llega del llamador con los
  # inmuebles arrendados a los que se aplica la deducción (precondición: cinco como máximo).
  input placed_properties content list of CanariasPropertyPlacedInRentalMarket
  internal prorated_deductions content list of decimal
  output rental_market_placement_deduction content money
```
