> Module Isd_cataluna_inheritance_business
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-08 — ISD 2026 · Cataluña · Sucesiones · actividad económica

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:601-611`

###### Artículo 631-6. Supuestos de aplicación.

1\. En las adquisiciones por causa de muerte que correspondan al cónyuge, a los descendientes, a los ascendientes o a los colaterales hasta el tercer grado del causante, tanto por consanguinidad o adopción como por afinidad, puede aplicarse a la base imponible una reducción del 95 % del valor neto de los elementos patrimoniales afectos a una actividad empresarial o profesional del causante.

2\. La reducción que establece el apartado 1 también se aplica respecto a los bienes del causante utilizados en el desarrollo de la actividad empresarial o profesional ejercida por el cónyuge superviviente, cuando este sea el adjudicatario de los bienes en la partición hereditaria o el causante se los haya atribuido.

3\. También pueden disfrutar de la reducción establecida en el apartado 1 las personas que, sin tener la relación de parentesco que se especifica, y sin perjuicio de que deban cumplir los demás requisitos y condiciones que determina esta subsección, cumplan en la fecha de la muerte del causante los siguientes requisitos:

a) Tener una vinculación laboral o de prestación de servicios con la empresa o el negocio profesional del causante con una antigüedad mínima acreditada de diez años.

b) Tener encargadas tareas de responsabilidad en la gestión o dirección de la empresa o el negocio profesional del causante, con una antigüedad mínima de cinco años en el ejercicio de estas tareas. Se entiende que tiene encomendadas estas tareas si acredita la categoría laboral correspondiente a los grupos 1 y 2 de cotización del régimen general de la Seguridad Social o si el causante le había otorgado un apoderamiento especial para llevar a cabo las actuaciones habituales de gestión de la empresa.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:635-637`

###### Artículo 631-9. Regla de mantenimiento.

El disfrute definitivo de la reducción establecida en esta subsección queda condicionado al mantenimiento del ejercicio de la actividad empresarial o profesional durante los cinco años siguientes a la muerte del causante, salvo que el adquirente fallezca en este plazo, así como al mantenimiento en el patrimonio del adquirente, durante el mismo plazo y con la misma excepción, de los mismos bienes y derechos, o de bienes y derechos subrogados de valor equivalente, y de su afectación a la actividad.

```catala-metadata
declaration scope CataloniaIsdInheritanceBusiness:
  input reduction_base content decimal
  input economic_activity content boolean
  input business_use_fraction content decimal
  input surviving_spouse_operator content boolean
  input retention_met content boolean
  input eligible_relative content boolean
  input service_years content integer
  input management_years content integer
  input necessary_assets content boolean
  output family_business_reduction content money
  output family_business_reduction_exact content decimal
```

```catala
scope CataloniaIsdInheritanceBusiness:
  definition family_business_reduction_exact equals
    let eligible_acquirer equals
      eligible_relative or surviving_spouse_operator or (service_years >= 10 and management_years >= 5) in
    if eligible_acquirer and economic_activity and necessary_assets and retention_met
    then (Decimal.max of 0.0, reduction_base)
         * (Decimal.max of 0.0, (Decimal.min of 1.0, business_use_fraction)) * 95%
    else 0.0
  definition family_business_reduction equals $1.00 * family_business_reduction_exact
```
