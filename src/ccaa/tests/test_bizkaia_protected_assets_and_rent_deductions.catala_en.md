> Using Bizkaia_protected_assets_and_rent_deductions
> Using Fiscal_types

# Tests de frontera — W2-BI-22. Deducción por aportaciones al patrimonio protegido y por alquiler de vivienda habitual (arts. 85 y 86)

Los cuatro umbrales en dinero del ticket —3.000, 1.600, 2.800 y 68.000 euros— se prueban en
`u-0.01`, `u` y `u+0.01`, y la base de cada deducción en `$0` y `$0.01`. Los tres topes de la
deducción (3.000, 1.600 y 2.800) cortan el importe por arriba, así que su `u+0.01` no es alcanzable
como resultado: se prueba sobre el producto sin tope —una cantidad satisfecha cuyo porcentaje deja
un céntimo por encima del límite— y el tope devuelve el importe al valor legal. El umbral de 68.000
euros del art. 86.8 es un requisito `<=`, y se prueba por sus dos lados en cada una de las dos bases
liquidables. Los umbrales que no son importes se prueban como los trata el módulo: el 30 %, el 20 %
y el 35 % sobre bases que dejan el producto exacto y su céntimo; la edad de 36 años con 35, 36 y 37
años cumplidos a la fecha de devengo (art. 86.2.c) y el 65 % de discapacidad con los tres
constructores de `Fiscal_types.DisabilityLevel`, para comprobar que el grado entre el 33 % y el 65 %
no abre el porcentaje incrementado.

La clase de entrada `negative_money` del ticket se cubre con una aportación al patrimonio protegido
negativa, con un alquiler negativo y con subvenciones que superan las cantidades satisfechas: los
tres son datos fuera de dominio del llamador (ADR 003 §4.4) que el suelo en `$0` deja en `$0.00` en
lugar de minorar la cuota (ADR 003 §4.1). El coeficiente de reparto del art. 86.6 se prueba por sus
dos extremos de dominio —`1.5` y `-0.5`, que el `Decimal.min`/`Decimal.max` acotan en `[0, 1]`
(ADR 003 §3.e.2)— y con `0.5` para fijar que lo que se reparte son las cantidades satisfechas y que
cada contribuyente acota después con su límite íntegro, que es la lectura congelada (duda D-15).

Los importes esperados están calculados a mano desde los arts. 85 y 86 de la Norma Foral 13/2013, de
5 de diciembre, sin ejecutar el módulo:

- art. 85.1: `min(30 % × aportaciones; 3.000,00)`, nunca por debajo de `0,00`;
- art. 86: `min(porcentaje × (cantidades satisfechas − subvenciones exentas) × coeficiente de
  reparto; 1.600,00 o 2.800,00)`, nunca por debajo de `0,00`, con el porcentaje y el límite del
  apartado 1 o del apartado 2 y con el requisito de base liquidable del apartado 8.

## Art. 85 — el 30 % y sus topes

```catala
#[test]
declaration scope Test_W2BI22_Patrimonio_Treinta_Por_Ciento:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_Patrimonio_Treinta_Por_Ciento:
  definition result.contributions_to_protected_assets equals $1,000.00
  # Art. 85.1: el 30 por 100 de 1.000,00 euros.
  assertion result.protected_assets_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2BI22_Patrimonio_Limite_U_Menos:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_Patrimonio_Limite_U_Menos:
  # u-0.01 del límite de 3.000,00: una aportación de 2.999,99 euros da un 30 % de 899,997, que el
  # redondeo único al céntimo deja en 900,00.
  definition result.contributions_to_protected_assets equals $2,999.99
  assertion result.protected_assets_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2BI22_Patrimonio_Limite_U:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_Patrimonio_Limite_U:
  definition result.contributions_to_protected_assets equals $3,000.00
  # Art. 85.1: el 30 por 100 de 3.000,00 euros.
  assertion result.protected_assets_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2BI22_Patrimonio_Limite_U_Mas:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_Patrimonio_Limite_U_Mas:
  # u+0.01: una aportación de 3.000,01 euros da un 30 % de 900,003, que el redondeo único deja en
  # 900,00. El tope sigue siendo inerte aquí: solo muerde en 10.000,00 euros de aportación.
  definition result.contributions_to_protected_assets equals $3,000.01
  assertion result.protected_assets_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2BI22_Patrimonio_Tope_Exacto:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_Patrimonio_Tope_Exacto:
  # Art. 85.1: 10.000,00 × 30 % son exactamente los 3.000,00 del límite anual máximo.
  definition result.contributions_to_protected_assets equals $10,000.00
  assertion result.protected_assets_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI22_Patrimonio_Tope_Superado:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_Patrimonio_Tope_Superado:
  # Art. 85.1: 12.345,67 × 30 % son 3.703,701 → 3.703,70, que el límite devuelve a 3.000,00. El
  # punto u+0.01 del tope no es alcanzable como resultado: el tope devuelve el importe legal.
  definition result.contributions_to_protected_assets equals $12,345.67
  assertion result.protected_assets_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI22_Patrimonio_Base_Cero:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_Patrimonio_Base_Cero:
  # Sin aportaciones no hay cantidad que deducir.
  definition result.contributions_to_protected_assets equals $0
  assertion result.protected_assets_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI22_Patrimonio_Base_Un_Centimo:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_Patrimonio_Base_Un_Centimo:
  # El 30 % de 0,01 euros son 0,003 y el redondeo único al céntimo deja 0,00.
  definition result.contributions_to_protected_assets equals $0.01
  assertion result.protected_assets_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI22_Patrimonio_Aportacion_Negativa:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_Patrimonio_Aportacion_Negativa:
  # negative_money: una aportación negativa es un dato fuera de dominio del llamador (ADR 003 §4.4)
  # y el suelo en $0 impide que minore la cuota (ADR 003 §4.1).
  definition result.contributions_to_protected_assets equals -$1,234.56
  assertion result.protected_assets_deduction = $0.00
```

## Art. 86 — el 20 % y su tope de 1.600 euros

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Veinte_Por_Ciento:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Veinte_Por_Ciento:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  # Art. 86.1: el 20 por ciento de 5.000,00 euros.
  assertion result.rent_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Tope_U_Menos:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Tope_U_Menos:
  # u-0.01 del límite de 1.600,00: el 20 % de 7.999,95 son 1.599,99, un céntimo por debajo del tope.
  definition result.amounts_paid_for_rent equals $7,999.95
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,599.99
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Tope_U:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Tope_U:
  # u: el 20 % de 8.000,00 son exactamente los 1.600,00 del límite de deducción anual.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Tope_U_Mas:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Tope_U_Mas:
  # u+0.01: el 20 % de 8.000,05 son $1,600.01 (un céntimo por encima del tope), que devuelve el
  # importe a $1,600.00. El punto u+0.01 del tope no es alcanzable como resultado.
  definition result.amounts_paid_for_rent equals $8,000.05
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,600.00
```

## Art. 86.2 — el 35 % y su tope de 2.800 euros

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Treinta_Y_Cinco_Colecivo:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Treinta_Y_Cinco_Colecivo:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  # Art. 86.2.a): familia numerosa acreditada por el llamador.
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  # Art. 86.2: el 35 por ciento de 5.000,00 euros.
  assertion result.rent_deduction = $1,750.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Tope_Incrementado_U_Menos:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Tope_Incrementado_U_Menos:
  # u-0.01 del límite de 2.800,00: el 35 % de 7.999,97 son 2.799,9895 → 2.799,99.
  definition result.amounts_paid_for_rent equals $7,999.97
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $2,799.99
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Tope_Incrementado_U:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Tope_Incrementado_U:
  # u: el 35 % de 8.000,00 son exactamente los 2.800,00 del límite de deducción anual.
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $2,800.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Tope_Incrementado_U_Mas:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Tope_Incrementado_U_Mas:
  # u+0.01: el 35 % de 8.000,03 son 2.800,0105 → $2,800.01 (un céntimo por encima del tope), que
  # devuelve el importe a $2,800.00.
  definition result.amounts_paid_for_rent equals $8,000.03
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $2,800.00
```

## Art. 86.2.c) — «una edad inferior a 36 años»

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Edad_Treinta_Y_Cinco:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Edad_Treinta_Y_Cinco:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  # u-0.01 de la frontera de 36 años: 35 años cumplidos a la fecha de devengo abren el 35 %.
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,750.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Edad_Treinta_Y_Seis:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Edad_Treinta_Y_Seis:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  # u de la frontera: «una edad inferior a 36 años» es `< 36`, así que quien los cumple el día del
  # devengo queda fuera del porcentaje incrementado (ADR 003 §1.1).
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Edad_Treinta_Y_Siete:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Edad_Treinta_Y_Siete:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  # u+0.01 de la frontera: por encima de 36 años el porcentaje sigue siendo el del apartado 1.
  definition result.taxpayer_age equals 37
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,000.00
```

## Art. 86.2.d) — el grado de discapacidad del 65 %

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Discapacidad_Sesenta_Y_Cinco:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Discapacidad_Sesenta_Y_Cinco:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  # Art. 86.2.d): «un grado igual o superior al 65 %» es DisabilityLevel.AtLeast65; el 65 % exacto
  # está dentro del porcentaje incrementado.
  definition result.disability_level equals AtLeast65
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,750.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Discapacidad_Treinta_Y_Tres:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Discapacidad_Treinta_Y_Tres:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  # Frontera inferior del grado: el tramo entre el 33 % y el 65 % no abre el apartado 2.d), así que
  # el porcentaje se queda en el 20 % del apartado 1.
  definition result.disability_level equals Between33And65
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,000.00
```

## Art. 86.3 — la resta de subvenciones exentas

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Subvenciones_Restadas:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Subvenciones_Restadas:
  definition result.amounts_paid_for_rent equals $5,000.00
  # Art. 86.3: de las cantidades satisfechas se resta la subvención exenta: el 20 % de 4.000,00.
  definition result.exempt_subsidies_for_rent equals $1,000.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $800.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Subvenciones_Superan_Las_Cantidades:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Subvenciones_Superan_Las_Cantidades:
  definition result.amounts_paid_for_rent equals $1,000.00
  # negative_money: la subvención supera lo satisfecho, la base neta se acota en $0 y no hay
  # deducción en lugar de una deducción negativa (ADR 003 §4.1 y §4.4).
  definition result.exempt_subsidies_for_rent equals $2,000.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $0.00
```

## Art. 86.8 — el requisito de 68.000 euros

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Base_General_U_Menos:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Base_General_U_Menos:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  # u-0.01 del requisito del apartado 8: 67.999,99 euros de base liquidable general dan derecho.
  definition result.general_taxable_base equals $67,999.99
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Base_General_U:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Base_General_U:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  # Art. 86.8: «iguales o inferiores a 68.000 euros» es `<=`, el umbral exacto conserva el derecho.
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Base_General_U_Mas:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Base_General_U_Mas:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  # u+0.01 del requisito: un céntimo por encima de los 68.000,00 euros deja la deducción en $0.
  definition result.general_taxable_base equals $68,000.01
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Base_Ahorro_U:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Base_Ahorro_U:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  # Art. 86.8: la base liquidable del ahorro también se mide, y 68.000,00 euros exactos dan derecho.
  definition result.savings_taxable_base equals $68,000.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Base_Ahorro_U_Mas:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Base_Ahorro_U_Mas:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  # u+0.01 de la base del ahorro: un céntimo más y falta el requisito del apartado 8.
  definition result.savings_taxable_base equals $68,000.01
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $0.00
```

## Art. 86.6 — el reparto entre los contribuyentes

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Reparto_Por_Mitad:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Reparto_Por_Mitad:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  # Art. 86.6: «la proporción que corresponda» del 20 % de 5.000,00 euros, la mitad para cada uno.
  definition result.judicially_shared_proration_coefficient equals 0.5
  assertion result.rent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Reparto_Sin_Prorratear_El_Limite:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Reparto_Sin_Prorratear_El_Limite:
  definition result.amounts_paid_for_rent equals $20,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 0.5
  # Art. 86.6: lo que se reparte son las cantidades satisfechas —el 20 % de 20.000,00 es 4.000,00 y
  # la mitad 2.000,00—, y cada contribuyente acota después con su límite íntegro de 1.600,00, no con
  # la mitad de él: el límite no se prorratea (nota 8 y duda D-15).
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Coeficiente_Por_Encima_De_Uno:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Coeficiente_Por_Encima_De_Uno:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  # La fracción de reparto se acota en [0, 1] (ADR 003 §3.e.2): 1.5 vale la unidad y el 20 % de
  # 8.000,00 vuelve a dar el tope de 1.600,00.
  definition result.judicially_shared_proration_coefficient equals 1.5
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Coeficiente_Negativo:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Coeficiente_Negativo:
  definition result.amounts_paid_for_rent equals $5,000.00
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  # Una fracción negativa es un dato fuera de dominio del llamador y el suelo del coeficiente la
  # deja en 0 (ADR 003 §3.e.2 y §4.1).
  definition result.judicially_shared_proration_coefficient equals -0.5
  assertion result.rent_deduction = $0.00
```

## Art. 86.1 — la base en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Base_Cero:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Base_Cero:
  definition result.amounts_paid_for_rent equals $0
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  # Sin cantidades satisfechas no hay cantidad que deducir.
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Base_Un_Centimo:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Base_Un_Centimo:
  definition result.amounts_paid_for_rent equals $0.01
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  # El 20 % de 0,01 euros son 0,002 y el redondeo único al céntimo deja 0,00.
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI22_Alquiler_Cantidades_Negativas:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_Alquiler_Cantidades_Negativas:
  # negative_money: unas cantidades satisfechas negativas son un dato fuera de dominio del
  # llamador (ADR 003 §4.4) y el suelo en $0 impide una deducción negativa (ADR 003 §4.1).
  definition result.amounts_paid_for_rent equals -$1,234.56
  definition result.exempt_subsidies_for_rent equals $0
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.rent_deduction = $0.00
```
