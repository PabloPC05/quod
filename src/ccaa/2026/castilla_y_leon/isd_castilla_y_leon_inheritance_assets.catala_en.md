> Module Isd_castilla_y_leon_inheritance_assets

# W8-CL-02 · ISD 2026 · Castilla y León · Sucesiones · cultura, indemnizaciones y víctimas

## `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:574-582`

###### Artículo 14. Reducción en las adquisiciones de bienes muebles integrantes del patrimonio cultural.

En los supuestos de adquisiciones de bienes muebles integrantes del patrimonio cultural e inscritos en el Inventario General del Patrimonio Cultural a que se refiere la Ley de Patrimonio Histórico Español, se aplicará una reducción propia de la Comunidad del 99 por 100 del valor de los mismos siempre que sean cedidos para su exposición en las siguientes condiciones:

a) Que la cesión se efectúe a favor de la Administración de la Comunidad de Castilla y León, Corporaciones Locales de la Comunidad, museos de titularidad pública de la Comunidad de Castilla y León u otras instituciones culturales dependientes de los entes públicos territoriales de la Comunidad de Castilla y León.

b) Que el bien se ceda gratuitamente.

c) El período de cesión sea superior a 10 años.

## `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:584-596`

###### Artículo 15. Reducción por indemnizaciones y por adquisiciones de víctimas del terrorismo y de violencia de género.

1\. En las indemnizaciones satisfechas por las administraciones públicas a los herederos de los afectados por el Síndrome Tóxico se aplicará una reducción propia de la Comunidad del 99 por 100 sobre los importes percibidos, con independencia de las otras reducciones que procedieran, teniendo la misma carácter retroactivo.

2\. Asimismo, se aplicará el mismo porcentaje de reducción y con el mismo carácter a las prestaciones públicas extraordinarias por actos de terrorismo percibidas por los herederos.

3\. Esta reducción se aplicará siempre y cuando no corresponda tributar en el Impuesto sobre la Renta de las Personas Físicas por las indemnizaciones percibidas.

4\. Se aplicará una reducción propia de la Comunidad del 99 por ciento en las siguientes adquisiciones “mortis causa”:

Cuando la persona causante sea víctima del terrorismo o víctima de violencia de género.

Cuando el adquirente sea víctima del terrorismo.

## Contrato de cálculo · ADR 083

El expediente acredita la inscripción del bien y la entidad cesionaria. Se agregan solo las prestaciones excluidas del IRPF antes de redondear. La concurrencia de víctimas activa una única reducción sobre la base positiva.

Remisiones de entrada del expediente · `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:734-758`.

```catala-metadata
declaration scope IsdCastillaYLeonCulturalAssets:
  input inventory_value content money
  input free_public_exhibition content boolean
  input transfer_date content date
  input exhibition_end content date
  output cultural_reduction content money

declaration scope IsdCastillaYLeonVictims:
  input taxable_base content money
  input toxic_syndrome_compensation content money
  input terrorism_benefits content money
  input compensation_taxable_in_irpf content boolean
  input benefits_taxable_in_irpf content boolean
  input deceased_terrorism_or_gender_victim content boolean
  input heir_terrorism_victim content boolean
  output compensation_reduction content money
  output victim_reduction content money
```

```catala
scope IsdCastillaYLeonCulturalAssets:
  assertion inventory_value >= $0
  assertion exhibition_end >= transfer_date
  definition cultural_reduction equals
    if free_public_exhibition and exhibition_end > (Date.add_round_down of transfer_date, 10 year)
    then money of ((decimal of inventory_value) * 99%) else $0

scope IsdCastillaYLeonVictims:
  assertion toxic_syndrome_compensation >= $0 and terrorism_benefits >= $0
  definition compensation_reduction equals
    let compensation equals
      if compensation_taxable_in_irpf then 0.0 else decimal of toxic_syndrome_compensation in
    let benefits equals
      if benefits_taxable_in_irpf then 0.0 else decimal of terrorism_benefits in
    money of ((compensation + benefits) * 99%)

  definition victim_reduction equals
    if deceased_terrorism_or_gender_victim or heir_terrorism_victim
    then money of ((Decimal.max of 0.0, (decimal of taxable_base)) * 99%) else $0
```
