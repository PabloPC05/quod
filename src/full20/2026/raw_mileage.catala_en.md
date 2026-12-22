> Module Raw_mileage

# R20-02

###### Artículo 1. Revisión del importe de la indemnización.

Se actualiza el importe de la indemnización a percibir como gasto de viaje por el uso de vehículo particular en comisión de servicio, prevista en el artículo 18.1 del Real Decreto 462/2002, de 24 de mayo, sobre indemnizaciones por razón del servicio, que queda fijado en 0,26 euros por kilómetro recorrido por el uso de automóviles y en 0,106 euros por kilómetro recorrido por el uso de motocicletas.

```catala-metadata
declaration scope RawMileage:
  input service_assignment content boolean
  input private_vehicle content boolean
  input vehicle_kind content integer
  input distance content decimal
  output covered content boolean
  output kilometre_rate content decimal
  output allowance content money

```

```catala
scope RawMileage:
  definition covered equals service_assignment and private_vehicle and (vehicle_kind = 1 or vehicle_kind = 2)
  definition kilometre_rate equals if covered then (if vehicle_kind = 1 then 0.26000000 else 0.10600000) else 0.0
  definition allowance equals $1.00 * (distance * kilometre_rate)
```
