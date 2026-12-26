> Module Navarre_deductions_limits
Catala-metadata congelada por el Planner en `docs/wave2_backlog/navarra.json` (huella `dfcf86b64384fa8b31c159675afdc81a6936c253cbd7a0e6a40a110bc9a59f01`):

```catala-metadata
declaration scope NavarreDeductionBasesCap:
  # Art. 64.1: la suma de las bases de las deducciones de los apartados 4, 6, 8, 12, 13 y 14 del
  # art. 62 no puede exceder del 25 por 100 de la base liquidable del sujeto pasivo.
  input general_taxable_base content money
  input savings_taxable_base content money
  input donation_basis content money
  input union_dues_basis content money
  input political_party_basis content money
  input renewable_energy_basis content money
  input electric_vehicle_basis content money
  input charging_point_basis content money
  internal global_cap content decimal
  internal applied_share content decimal
  output deduction_bases_cap content money
  output applied_share_of_deduction_bases content decimal

declaration scope NavarreDeductionsAgainstGrossTax:
  # Art. 61 y 64.3: cada deducción se aplica una sola vez sobre la cuota íntegra.
  input housing_lease_deduction content money
  input work_deduction content money
  input business_activity_deduction content money
  input union_dues_deduction content money
  input political_party_deduction content money
  input personal_minimum_deduction content money
  input family_minimum_deduction content money
  input care_deduction content money
  input employee_shareholding_deduction content money
  input renewable_energy_deduction content money
  input electric_vehicle_deduction content money
  input charging_point_deduction content money
  input energy_efficiency_deduction content money
  input primary_residence_investment_deduction content money
  input assisted_relative_deduction content money
  internal total_amount content decimal
  output total_deductions content money
```

## Artículo 64. Normas de aplicación de las deducciones

1\. La suma de las bases de deducciones a que se refieren los apartados 4, 6, 8, 12, 13 y 14 del artículo 62 no podrán exceder del 25 por 100 de la base liquidable del sujeto pasivo.

No obstante, tratándose de las deducciones establecidas en los apartados 12, 13 y 14 del artículo 62 las cantidades no deducidas por exceder del límite señalado en el párrafo anterior o por insuficiencia de cuota podrán aplicarse, respetando el mencionado límite, en los periodos impositivos que finalicen en los cuatro ejercicios siguientes.

2\. Los límites de las deducciones a que se refiere el artículo 62.3 se aplicarán conjuntamente sobre la cuota líquida determinada según lo establecido en el artículo 61.

3\. Una misma inversión no podrá dar lugar a la aplicación de más de una deducción, salvo disposición expresa.

4\. En el caso de que para financiar la inversión se hayan concedido subvenciones que se consideren exentas del impuesto, estas minorarán la base de la deducción.

La base de la deducción será el importe de la inversión, salvo que este sea superior al límite máximo que se haya establecido en cuyo caso la base de la deducción será el mencionado límite.

5\. El concepto de rentas a que se refieren los artículos 62.2, 62.9.a), 62.9.b).b’).2.º, 62.13, 68 y 68 quater, incluirá los rendimientos netos del trabajo, del capital, de actividades empresariales o profesionales, los incrementos y disminuciones de patrimonio y las atribuciones e imputaciones de renta, sin aplicación de exenciones o integración parcial de prestaciones, ni de las reducciones previstas en los artículos 17.2, 25.2 y 3, 32.2, 34.6, ni en la disposición adicional tercera de la Ley Foral 26/2016, del Impuesto sobre Sociedades.

## Implementación

```catala
scope NavarreDeductionBasesCap:
  definition global_cap equals
    ((decimal of (Money.max of $0, general_taxable_base)) + (decimal of (Money.max of $0, savings_taxable_base))) * 25%
  definition applied_share equals
    if
      ((decimal of (Money.max of $0, donation_basis))
       + (decimal of (Money.max of $0, union_dues_basis))
       + (decimal of (Money.max of $0, political_party_basis))
       + (decimal of (Money.max of $0, renewable_energy_basis))
       + (decimal of (Money.max of $0, electric_vehicle_basis))
       + (decimal of (Money.max of $0, charging_point_basis))) = 0.0
    then 0.0
    else if
      ((decimal of (Money.max of $0, donation_basis))
       + (decimal of (Money.max of $0, union_dues_basis))
       + (decimal of (Money.max of $0, political_party_basis))
       + (decimal of (Money.max of $0, renewable_energy_basis))
       + (decimal of (Money.max of $0, electric_vehicle_basis))
       + (decimal of (Money.max of $0, charging_point_basis))) <= global_cap
    then 1.0
    else global_cap /
      ((decimal of (Money.max of $0, donation_basis))
       + (decimal of (Money.max of $0, union_dues_basis))
       + (decimal of (Money.max of $0, political_party_basis))
       + (decimal of (Money.max of $0, renewable_energy_basis))
       + (decimal of (Money.max of $0, electric_vehicle_basis))
       + (decimal of (Money.max of $0, charging_point_basis)))
  definition deduction_bases_cap equals
    $1.00 * (
      ((decimal of (Money.max of $0, donation_basis))
       + (decimal of (Money.max of $0, union_dues_basis))
       + (decimal of (Money.max of $0, political_party_basis))
       + (decimal of (Money.max of $0, renewable_energy_basis))
       + (decimal of (Money.max of $0, electric_vehicle_basis))
       + (decimal of (Money.max of $0, charging_point_basis))) * applied_share
    )
  definition applied_share_of_deduction_bases equals applied_share

scope NavarreDeductionsAgainstGrossTax:
  definition total_amount equals
    (decimal of (Money.max of $0, housing_lease_deduction))
    + (decimal of (Money.max of $0, work_deduction))
    + (decimal of (Money.max of $0, business_activity_deduction))
    + (decimal of (Money.max of $0, union_dues_deduction))
    + (decimal of (Money.max of $0, political_party_deduction))
    + (decimal of (Money.max of $0, personal_minimum_deduction))
    + (decimal of (Money.max of $0, family_minimum_deduction))
    + (decimal of (Money.max of $0, care_deduction))
    + (decimal of (Money.max of $0, employee_shareholding_deduction))
    + (decimal of (Money.max of $0, renewable_energy_deduction))
    + (decimal of (Money.max of $0, electric_vehicle_deduction))
    + (decimal of (Money.max of $0, charging_point_deduction))
    + (decimal of (Money.max of $0, energy_efficiency_deduction))
    + (decimal of (Money.max of $0, primary_residence_investment_deduction))
    + (decimal of (Money.max of $0, assisted_relative_deduction))
  definition total_deductions equals $1.00 * total_amount
```
