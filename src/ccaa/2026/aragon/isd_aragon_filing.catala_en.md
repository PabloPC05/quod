> Module Isd_aragon_filing

# W8-AR-02 · ISD 2026 · Aragón · Presentación y prórroga

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1501-1515`

###### Artículo 133-1. Presentación de las declaraciones o declaraciones-liquidaciones.

1\. Sin perjuicio de que el Consejero competente en materia de Hacienda autorice su ingreso en entidades colaboradoras, las declaraciones o autoliquidaciones del Impuesto sobre Sucesiones y Donaciones deberán presentarse directamente en las correspondientes Direcciones de los Servicios Provinciales del Departamento competente en materia de Hacienda o en las Oficinas Liquidadoras de Distrito Hipotecario que sean competentes por razón del territorio.

No obstante, el citado Consejero podrá autorizar la presentación de las citadas declaraciones o declaraciones-liquidaciones por medios telemáticos y llegar a acuerdos con otras Administraciones públicas o formalizar convenios con las entidades, instituciones y organismos a que se refiere el artículo 92 de la Ley 58/2003, de 17 de diciembre, General Tributaria, para hacer efectiva la colaboración social en la presentación e ingreso de las citadas declaraciones o declaraciones-liquidaciones mediante la utilización de técnicas y medios electrónicos, informáticos o telemáticos.

2\. Al objeto de facilitar el cumplimiento de las obligaciones tributarias de los contribuyentes, el Departamento competente en materia de Hacienda, en el ámbito de las competencias que tiene atribuidas, facilitará e impulsará la presentación telemática de las escrituras públicas que deban presentarse a liquidación, desarrollando los instrumentos jurídicos, técnicas, y medios electrónicos, informáticos o telemáticos que sean necesarios para la consecución de este fin.

3\. Para los hechos imponibles sujetos el Impuesto sobre Sucesiones y Donaciones, el plazo de presentación será el siguiente:

a) Cuando se trate de adquisiciones por causa de muerte, incluidas las de los beneficiarios de contratos de seguro de vida, será de seis meses contados desde el día siguiente a la fecha del devengo del impuesto. El mismo plazo será aplicable en las adquisiciones del usufructo pendientes del fallecimiento del usufructuario, aunque la desmembración del dominio se hubiese realizado por actos inter vivos.

b) Cuando se trate de adquisiciones de bienes y derechos por donación o cualquier otro negocio jurídico a título gratuito e inter vivos, será de un mes contado desde el día siguiente a la fecha del devengo del impuesto.

A estos efectos, cuando el último día del plazo coincidiese con sábado, domingo o festivo, se entenderá prorrogado al primer día hábil siguiente.

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1565-1567`

###### Artículo 133-5. Prórroga de los plazos de presentación.

Podrá solicitarse prórroga para la presentación de autoliquidaciones relativas a adquisiciones por causa de muerte dentro del plazo de seis meses a contar desde la fecha de devengo del impuesto, con los requisitos y efectos que se determinen reglamentariamente.


```catala-metadata
declaration scope AragonIsdFiling:
  input accrual_date content date
  input filing_date content date
  input on_death content boolean
  input deferred_usufruct content boolean
  input extension_request content optional of date
  input extended_deadline content optional of date
  input next_working_day content date
  input authorized_channel content boolean
  output extension_requested_in_time content boolean
  output filing_deadline content date
  output timely_filing content boolean
```

```catala
scope AragonIsdFiling:
  definition extension_requested_in_time equals
    match extension_request with pattern
    -- Absent: false
    -- Present content requested:
      on_death and requested >= accrual_date
      and requested <= (Date.add_round_down of accrual_date, 6 month)

  definition filing_deadline equals
    let start_date equals accrual_date + 1 day in
    let ordinary equals
      if on_death or deferred_usufruct then Date.add_round_down of start_date, 6 month
      else Date.add_round_down of start_date, 1 month
    in
    let deadline equals
      match extended_deadline with pattern
      -- Absent: ordinary
      -- Present content granted:
        if extension_requested_in_time and granted > ordinary then granted else ordinary
    in
    if next_working_day > deadline then next_working_day else deadline

  definition timely_filing equals
    authorized_channel and filing_date >= accrual_date and filing_date <= filing_deadline
```
