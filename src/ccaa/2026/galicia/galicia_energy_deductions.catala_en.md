> Module Galicia_energy_deductions

# W2-GA-10 — Deducción por climatización con energías renovables y por obras de mejora de eficiencia energética

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-10`; artículos: Galicia 5.Trece, Galicia 5.Dieciocho). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `2473a371ea80184518959e41ea9468955a6d67fc1c0ab3d80dcef78f6665b22b`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope GaliciaRenewableClimatizationDeduction:
  # Art. 5.Trece.1: «el 5 % de las cantidades satisfechas en el ejercicio por la
  # instalación en la vivienda habitual [...] con un límite de 280 euros por sujeto
  # pasivo».
  input installation_deduction_base content money
  # Art. 5.Trece.1, párrafo tercero: en propiedad horizontal, cada propietario aplica la
  # deducción «en el porcentaje que le corresponda en la comunidad de propietarios».
  input ownership_share content decimal
  # Art. 5.Trece.3 y 4: registro en la OVI y código de la instalación en la declaración.
  input requirements_met content boolean
  internal coefficient content decimal
  output renewable_climatization_deduction content money

declaration scope GaliciaEnergyEfficiencyWorksDeduction:
  # Art. 5.Dieciocho.1.a): «el 15 % de las cantidades totales invertidas» con una base
  # máxima de 9.000 € por sujeto pasivo.
  input works_deduction_base content money
  # Art. 5.Dieciocho.1.b): «el coste de los honorarios para la obtención del certificado
  # [...] así como las tasas [...] con un límite único de 150 € que será prorrateado en
  # función del porcentaje de titularidad de la vivienda».
  input certificate_fees_and_rates content money
  input ownership_share content decimal
  # Art. 5.Dieciocho.1, párrafos finales, y números 3 y 4: salto de letra, certificado
  # inscrito, facturas y número de inscripción en la declaración.
  input requirements_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  internal prorated_certificate_fees content money
  output energy_efficiency_works_deduction content money
```
