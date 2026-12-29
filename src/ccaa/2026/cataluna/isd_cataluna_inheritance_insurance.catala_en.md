> Module Isd_cataluna_inheritance_insurance
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-06 — ISD 2026 · Cataluña · Sucesiones · seguros

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:593-597`

###### Artículo 631-5. Reducciones por seguros de vida.

1\. En las adquisiciones por causa de muerte, se aplica una reducción del 100 %, con un límite de 25.000 euros, de las cantidades percibidas por las personas beneficiarias de contratos de seguros de vida, si su parentesco con el contratante muerto es el de cónyuge, de descendiente o de ascendiente. En el caso de seguros colectivos o contratados por las empresas a favor de sus trabajadores, debe tenerse en cuenta el grado de parentesco entre la persona asegurada y la beneficiaria.

2\. La reducción por seguros de vida es única por sujeto pasivo, independientemente del número de contratos de seguros de vida de los que sea beneficiario. En caso de que tenga derecho al régimen de bonificaciones y reducciones que establece la disposición transitoria cuarta de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones, el sujeto pasivo puede optar entre aplicar este régimen o aplicar la reducción establecida en este artículo.

```catala-metadata
declaration scope CataloniaIsdInheritanceInsurance:
  input eligible_life_insurance content money
  input transitional_insurance_elected content boolean
  output life_insurance_reduction content money
  output life_insurance_reduction_exact content decimal
```

```catala
scope CataloniaIsdInheritanceInsurance:
  label regional_insurance
  definition life_insurance_reduction_exact equals
    Decimal.min of 25000.0, (decimal of (Money.max of $0, eligible_life_insurance))

  exception regional_insurance
  definition life_insurance_reduction_exact
  under condition transitional_insurance_elected
  consequence equals 0.0
  definition life_insurance_reduction equals $1.00 * life_insurance_reduction_exact
```
