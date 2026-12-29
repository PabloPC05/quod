> Module Isd_illes_balears_inheritance_vehicle

# W8-IB-11 · ISD 2026 · Illes Balears · Sucesiones · vehículo

Una llamada por vehículo con su clasificación acreditada. La suma del
expediente utiliza `vehicle_reduction_exact` (ADR 084 §1).

```catala-metadata
declaration scope BalearicIslandsIsdInheritanceVehicle:
  input vehicle_value content money
  input spouse_or_direct_relative content boolean
  input zero_emissions content boolean
  input eco content boolean
  output vehicle_reduction content money
  output vehicle_reduction_exact content decimal
```

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1487-1491`

###### Artículo 32 bis. Reducción por la adquisición de determinados vehículos.

1\. Cuando en la base imponible de una adquisición por causa de muerte que corresponda al cónyuge, a los ascendientes o a los descendientes del causante esté incluido el valor de un vehículo con clasificación ambiental de cero emisiones, para obtener la base liquidable se aplicará a la base imponible una reducción del 50% del valor del vehículo.

2\. Cuando en la base imponible de una adquisición por causa de muerte que corresponda al cónyuge, a los ascendientes o a los descendientes del causante esté incluido el valor de un vehículo con clasificación ambiental ECO, para obtener la base liquidable se aplicará a la base imponible una reducción del 25% del valor del vehículo.

## Cálculo

```catala
scope BalearicIslandsIsdInheritanceVehicle:
  label unclassified
  definition vehicle_reduction_exact equals 0.0

  exception unclassified
  definition vehicle_reduction_exact
  under condition spouse_or_direct_relative and zero_emissions
  consequence equals (Decimal.max of 0.0, (decimal of vehicle_value)) * 50%

  exception unclassified
  definition vehicle_reduction_exact
  under condition spouse_or_direct_relative and eco
  consequence equals (Decimal.max of 0.0, (decimal of vehicle_value)) * 25%

  definition vehicle_reduction equals money of vehicle_reduction_exact
```
