> Module Galicia_empty_dwelling_deductions

# W2-GA-12 — Deducción por adecuación de inmuebles vacíos y por el arrendamiento de viviendas vacías

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-12`; artículos: Galicia 5.Veintidós, Galicia 5.Veintitrés). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `fb443f2a9a138f44a85ffce0246e0834affe014f98150f952d2cf57dfbb137e0`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope GaliciaEmptyDwellingRefurbishmentDeduction:
  # Art. 5.Veintidós.1: «el 15 % de las cantidades satisfechas por las obras de reparación
  # y conservación [...] en el periodo impositivo en que se constituya el arrendamiento».
  input works_deduction_base content money
  # Art. 5.Veintidós.3 y 5: base máxima anual de 3.000 euros por vivienda, ampliable a
  # 6.000 euros cuando convivan en el tiempo dos o tres viviendas.
  input dwellings_leased_in_period content integer
  # Art. 5.Veintidós.4: vacía durante al menos un año, obras concluidas en dos años,
  # arrendada en seis meses, valor no superior a 250.000 euros, arrendatario no pariente
  # hasta el tercer grado y un máximo de tres viviendas.
  input requirements_met content boolean
  # Art. 5.Veintidós.1 y 7: «La aplicación de la deducción no podrá dar como resultado una
  # cuota autonómica negativa». El suelo se aplica con `Money.min` sobre la cuota.
  input regional_gross_tax content money
  internal maximum_deduction_base content money
  internal coefficient content decimal
  internal deduction_before_quota_limit content money
  output empty_dwelling_refurbishment_deduction content money

declaration scope GaliciaEmptyDwellingLeaseDeduction:
  # Art. 5.Veintitrés.1: «podrán deducir 500 euros por vivienda de la cuota íntegra
  # autonómica del primer período impositivo en que pongan en arrendamiento la vivienda».
  input vacant_dwellings_leased content integer
  # Art. 5.Veintitrés.2: «El importe de la deducción se prorrateará en función del
  # porcentaje de participación en la propiedad del inmueble».
  input ownership_share content decimal
  # Art. 5.Veintitrés.3.b): «el precio mensual del alquiler [...] no supere los 700 euros».
  input monthly_rent content money
  # Art. 5.Veintitrés.3: vacía un año antes, arrendatario no pariente hasta el tercer
  # grado y un máximo de tres viviendas.
  input requirements_met content boolean
  # Art. 5.Veintitrés.5: la deducción no puede generar una cuota autonómica negativa.
  input regional_gross_tax content money
  internal deduction_before_share content money
  output empty_dwelling_lease_deduction content money
```
