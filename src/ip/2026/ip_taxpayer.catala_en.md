> Module Ip_taxpayer
> Using Fiscal_types

# W5-IP-02 — Sujeto pasivo por obligación personal y real y ámbito territorial del impuesto

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (IP_19_1991, ejercicio 2026).

###### Artículo 2. Ambito territorial.

Uno. El Impuesto sobre el Patrimonio se aplicará en todo el territorio español, sin perjuicio de los regímenes tributarios forales de Concierto y Convenio Económico vigentes en los Territorios Históricos del País Vasco y de la Comunidad Foral de Navarra, respectivamente, y de lo dispuesto en los Tratados o Convenios internacionales que hayan pasado a formar parte del ordenamiento interno.

Dos. La cesión del Impuesto a las Comunidades Autónomas se regirá por lo dispuesto en las normas reguladoras de la Cesión de Tributos del Estado a las Comunidades Autónomas y tendrá el alcance y condiciones que para cada una de ellas establezca su específica Ley de Cesión.

Uno. Son sujetos pasivos del Impuesto:

a) Por obligación personal, las personas físicas que tengan su residencia habitual en territorio español, exigiéndose el impuesto por la totalidad de su patrimonio neto con independencia del lugar donde se encuentren situados los bienes o puedan ejercitarse los derechos.

Cuando un residente en territorio español pase a tener su residencia en otro país podrá optar por seguir tributando por obligación personal en España. La opción deberá ejercitarla mediante la presentación de la declaración por obligación personal en el primer ejercicio en el que hubiera dejado de ser residente en el territorio español.

b) Por obligación real, cualquier otra persona física por los bienes y derechos de que sea titular cuando los mismos estuvieran situados, pudieran ejercitarse o hubieran de cumplirse en territorio español.

A tales efectos, se considerarán situados en territorio español los valores representativos de la participación en fondos propios de cualquier tipo de entidad, no negociados en mercados organizados, cuyo activo esté constituido en al menos el 50 por ciento, de forma directa o indirecta, por bienes inmuebles situados en territorio español. Para realizar el cómputo del activo, los valores netos contables de todos los bienes contabilizados se sustituirán por sus respectivos valores de mercado determinados a la fecha de devengo del impuesto. En el caso de bienes inmuebles, los valores netos contables se sustituirán por los valores que deban operar como base imponible del impuesto en cada caso, conforme a lo dispuesto en el artículo 10 de esta ley.

En este caso, el impuesto se exigirá exclusivamente por estos bienes o derechos del sujeto pasivo teniendo en cuenta lo dispuesto en el apartado cuatro del artículo 9 de la presente ley.

Dos. Para la determinación de la residencia habitual se estará a los criterios establecidos en las normas del Impuesto sobre la Renta de las Personas Físicas.

Tres. Los representantes y funcionarios del Estado español en el extranjero y de Organismos, Instituciones o de Estado extranjeros en España, quedarán sujetos a este Impuesto por obligación personal o real, atendiendo a las mismas circunstancias y condiciones que las establecidas para tales sujetos pasivos en las normas del Impuesto sobre la Renta de las Personas Físicas.

```catala-metadata
# Arts. 2 y 5 de la Ley 19/1991: ámbito territorial y sujeto pasivo. La obligación personal se
# exige por el patrimonio mundial (art. 5.1.a) y la real solo por los bienes situados en España
# (art. 5.1.b). La residencia se determina con los criterios del IRPF (art. 5.2), que la Oleada 1
# publica como Fiscal_types.ResidenceTerritory.
declaration enumeration IpObligationType:
  -- Personal
  -- Real
  # Art. 5.1.b) LIP: sin bienes situados, ejercitables o exigibles en territorio español no hay
  # sujeción. No es una tercera clase de sujeto pasivo, sino la ausencia de hecho imponible para
  # el no residente (ADR 001 §2).
  -- NoObligation

declaration scope IpTaxpayerObligation:
  # Art. 5.2 LIP: «Para la determinación de la residencia habitual se estará a los criterios
  # establecidos en las normas del Impuesto sobre la Renta de las Personas Físicas».
  input residence_territory content Fiscal_types.ResidenceTerritory
  # Art. 5.1.a), párr. 2 LIP: «podrá optar por seguir tributando por obligación personal en
  # España», con la opción ejercitada en la primera declaración.
  input opt_to_keep_personal_obligation content boolean
  # Art. 5.1.b) LIP: «por los bienes y derechos de que sea titular cuando los mismos estuvieran
  # situados, pudieran ejercitarse o hubieran de cumplirse en territorio español».
  input holds_assets_situated_in_spain content boolean
  # Art. 5.1.b), párr. 2 LIP: los valores no negociados cuyo activo esté constituido «en al menos
  # el 50 por ciento, de forma directa o indirecta, por bienes inmuebles situados en territorio
  # español». La ratio la mide el llamador.
  input shares_spanish_real_estate_ratio content decimal
  # Art. 5.3 LIP: representantes y funcionarios del Estado español en el extranjero.
  input is_state_representative_abroad content boolean
  output obligation_type content IpObligationType
  # Art. 5.1.a) LIP: la obligación personal se exige «por la totalidad de su patrimonio neto con
  # independencia del lugar donde se encuentren situados los bienes».
  output taxes_worldwide_wealth content boolean
  # Art. 5.1.b), párr. 2 LIP: calificación de los valores como situados en España.
  output shares_located_in_spain content boolean
```

```catala
scope IpTaxpayerObligation:
  label personal_obligation_by_residence_art_5_1_a
  definition shares_located_in_spain equals shares_spanish_real_estate_ratio >= 50%
  definition taxes_worldwide_wealth equals
    match residence_territory with pattern
    -- AbroadRegime: opt_to_keep_personal_obligation
    -- CommonRegime content community: true
    -- ForalRegime content territory: true
    -- CityRegime content city: true
  definition obligation_type equals
    match residence_territory with pattern
    -- AbroadRegime:
      if opt_to_keep_personal_obligation then IpObligationType.Personal
      else if holds_assets_situated_in_spain or shares_located_in_spain then IpObligationType.Real
      else IpObligationType.NoObligation
    -- CommonRegime content community: IpObligationType.Personal
    -- ForalRegime content territory: IpObligationType.Personal
    -- CityRegime content city: IpObligationType.Personal
```
