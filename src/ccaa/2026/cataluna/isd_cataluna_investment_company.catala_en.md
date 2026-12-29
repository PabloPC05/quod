> Module Isd_cataluna_investment_company
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-09 — ISD 2026 · Cataluña · Entidades patrimoniales

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:665-683`

###### Artículo 631-12. Concepto de entidad que gestiona un patrimonio mobiliario o inmobiliario.

1\. A efectos de la aplicación de la reducción establecida en esta subsección, tiene la consideración de entidad que gestiona un patrimonio mobiliario o inmobiliario aquella entidad en la que, durante más de noventa días del año natural inmediatamente anterior a la fecha de la muerte del causante, más de la mitad del activo estuviera constituido por valores o más de la mitad del activo no estuviera afecto a actividades económicas.

2\. Únicamente a efectos de determinar si se dan los requisitos para considerar que una entidad gestiona un patrimonio mobiliario o inmobiliario, el valor del activo y el valor de los elementos patrimoniales no afectos a actividades económicas son los que se deducen de la contabilidad, siempre y cuando esta refleje fielmente la verdadera situación patrimonial de la entidad.

3\. Para determinar, a efectos de lo establecido en el apartado 2, la parte del activo que está constituida por valores o elementos patrimoniales no afectos:

a) No se computan los siguientes valores:

– Los valores que se poseen en cumplimiento de obligaciones legales y reglamentarias.

– Los valores que incorporan derechos de crédito nacidos de relaciones contractuales establecidas como consecuencia del desarrollo de actividades económicas.

– Los valores poseídos por sociedades de valores como consecuencia del ejercicio de la actividad constitutiva de su objeto.

– Los valores que otorguen al menos el 5 % de los derechos de voto y se posean con la finalidad de dirigir y gestionar la participación, siempre y cuando se disponga a tales efectos de la correspondiente organización de medios materiales y personales y la entidad participada no tenga la consideración, de acuerdo con el apartado 1, de entidad que gestiona un patrimonio mobiliario o inmobiliario.

b) No se computan como valores ni como elementos no afectos a actividades económicas los valores o los elementos cuyo precio de adquisición no supere el importe de los beneficios no distribuidos obtenidos por la entidad, siempre y cuando provengan de la realización de sus actividades económicas, con el límite del importe de los beneficios obtenidos tanto durante el año en curso como durante los diez años anteriores. A tales efectos, se asimilan a los beneficios procedentes de actividades económicas los dividendos que procedan de los valores a que se refiere el último inciso de la letra *a*, si al menos el 90 % de los ingresos obtenidos por la entidad participada proceden de la realización de actividades económicas.

```catala-metadata
declaration scope CataloniaIsdInvestmentCompany:
  input days_over_half_after_exclusions content integer
  input voting_rights content decimal
  input management_resources content boolean
  input dividend_activity_share content decimal
  input acquisition_cost content money
  input undistributed_operating_profits content money
  input dividends_received content money
  input other_excluded_securities content money
  output passive_company content boolean
  output excluded_participation content boolean
  output excluded_retained_assets content money
```

```catala
scope CataloniaIsdInvestmentCompany:
  # La prueba diaria recibe el recuento tras depurar ambas categorías.
  definition passive_company equals days_over_half_after_exclusions > 90
  definition excluded_participation equals voting_rights >= 5% and management_resources

  # Coste agregado de los activos restantes, sin los valores ya excluidos.
  definition excluded_retained_assets equals
    let profits equals (decimal of (Money.max of $0, undistributed_operating_profits)) +
      (if excluded_participation and dividend_activity_share >= 90%
       then decimal of (Money.max of $0, dividends_received) else 0.0) in
    $1.00 * ((decimal of (Money.max of $0, other_excluded_securities)) +
      (Decimal.min of (decimal of (Money.max of $0, acquisition_cost)), profits))
```
