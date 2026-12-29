> Module Isd_illes_balears_inheritance_home

# W8-IB-05 · ISD 2026 · Illes Balears · Sucesiones · vivienda y seguro

`habitual_home_value` es la cuota individual adjudicada según régimen matrimonial
y derecho transmitido. Para el tipo medio se evalúa aparte el pleno dominio.
El ajuar conserva su base original. La edad procede de `Fiscal_types.CompletedAge`
al devengo (ADR 002). `retained_or_death` acredita el compromiso quinquenal.
Los contratos ordinarios elegibles y los excepcionales llegan en sumas disjuntas
por beneficiario. La documentación y los plazos se comprueban fuera de este cálculo.

```catala-metadata
declaration scope BalearicIslandsIsdInheritanceHome:
  input habitual_home_value content money
  input home_direct_relative_or_spouse content boolean
  input collateral_relative content boolean
  input completed_age content integer
  input cohabitation_years content integer
  input retained_or_death content boolean
  input usufruct_consolidation content boolean
  input previous_usufruct_relief content money
  input eligible_life_insurance content money
  input exceptional_life_insurance content money
  input transitional_insurance_relief_applies content boolean
  output habitual_home_reduction content money
  output habitual_home_reduction_exact content decimal
  output life_insurance_reduction content money
  output life_insurance_reduction_exact content decimal
```

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1275-1303`

###### Artículo 23. Reducción por adquisición de la vivienda habitual.

1\. Las adquisiciones por causa de muerte tendrán una reducción del 100 % del valor de la vivienda habitual del causante, con el límite de 270.151,20 euros por cada sujeto pasivo, siempre que los derechohabientes sean el cónyuge, los ascendientes o los descendientes, o los parientes colaterales mayores de sesenta y cinco años que hayan convivido con el causante durante los dos años anteriores al devengo del impuesto.

2\. Para aplicar esta reducción será necesario que la adquisición se mantenga durante los cinco años siguientes a la adquisición, salvo que el adquiriente muera en este plazo. En el supuesto de que el requisito de permanencia no se cumpla, deberá satisfacerse la parte del impuesto que se haya dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora correspondientes, por medio de una autoliquidación complementaria que se presentará en el plazo de un mes a contar desde la fecha en que se produzca el incumplimiento.

3\. Asimismo, deberán cumplirse, además, los siguientes requisitos:

a) Los herederos deberán cumplir el requisito de parentesco con el causante que exige el apartado 1 anterior.

b) El requisito de la convivencia con el causante durante los dos años anteriores a la adquisición para generar el derecho a la reducción solo será exigible a los parientes colaterales mayores de sesenta y cinco años.

c) La reducción afectará a cada causahabiente en la parte proporcional al valor de la vivienda habitual que se integre en su base imponible.

d) Si, como consecuencia de las disposiciones testamentarias, la adjudicación de la vivienda habitual se realizara a uno solo de los causahabientes, la reducción únicamente afectará a este.

e) Cuando como consecuencia de la transmisión por causa de muerte se desmiembre el dominio de la vivienda habitual, la reducción se practicará tanto respecto al nudo propietario como en cuanto al usufructuario, observando las siguientes reglas:

1.ª La reducción respecto al usufructuario se aplicará respecto al valor del usufructo sobre la vivienda habitual.

2.ª La reducción para el nudo propietario se aplicará respecto al valor de la nuda propiedad de la vivienda habitual. Para el cálculo del tipo medio efectivo de gravamen aplicable a la base liquidable del nudo propietario se tendrá en cuenta la reducción que correspondería a la transmisión del pleno dominio de dicha vivienda, según se establece en el artículo 51.2 del Reglamento del Impuesto sobre Sucesiones y Donaciones, aprobado por el Real Decreto 1629/1991, de 8 de noviembre.

3.ª Cuando se proceda a la consolidación del dominio por extinción del usufructo, se aplicará al nudo propietario la reducción practicada sobre el valor de la cuota usufructuaria.

f) Cuando la vivienda tenga el carácter de bien de copropiedad de los cónyuges, la reducción de la base imponible se entenderá referida a la mitad que forme parte del caudal hereditario. En caso de que el régimen económico matrimonial sea distinto al de separación de bienes, habrá que estar a las reglas que rigen dicho régimen para determinar la parte de la vivienda susceptible de reducción.

g) Para el cómputo del ajuar doméstico no se tomará en consideración la reducción a que se refiere el presente artículo.

h) Se entenderá por vivienda habitual la que se ajuste a la definición y requisitos establecidos en cada momento por la normativa reguladora del impuesto sobre la renta de las personas físicas.

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1307-1313`

###### Artículo 24. Reducción por seguros sobre la vida.

1\. Con independencia de las reducciones anteriores, se aplicará una reducción del 100 %, con un límite de 12.000 euros, a las cantidades percibidas por los beneficiarios de contratos de seguros sobre la vida, cuando su parentesco con el contratante fallecido sea de cónyuge, ascendiente o descendiente. En los seguros colectivos o contratados por las empresas a favor de sus empleados se estará al grado de parentesco entre el asegurado fallecido y el beneficiario.

2\. La reducción será única por cada sujeto pasivo cualquiera que fuese el número de contratos de seguros sobre la vida de los que sea beneficiario, y no será aplicable cuando este tenga derecho a la reducción establecida en la disposición transitoria cuarta de la Ley del Impuesto sobre Sucesiones y Donaciones.

3\. La misma reducción será en todo caso aplicable a los seguros sobre la vida que se devenguen en actos de terrorismo, así como de servicios prestados en misiones internacionales humanitarias o de paz de carácter público, y no estará sometida al límite cuantitativo establecido en el apartado 1 de este artículo, siendo extensible a todos los posibles beneficiarios, sin que sea de aplicación lo previsto en la disposición transitoria cuarta de la Ley del Impuesto sobre Sucesiones y Donaciones.

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:2361-2379`

###### Artículo 88. Obligación de presentar otros documentos en relación con las transmisiones por causa de muerte.

1\. En las transmisiones por causa de muerte, junto con la autoliquidación del impuesto, el sujeto pasivo deberá aportar los documentos que se indican a continuación:

a) Certificados de defunción del causante y del registro general de actos de última voluntad.

b) Una copia autorizada de las disposiciones testamentarias si las hay y, en su defecto, testimonio de la declaración de herederos. En el caso de sucesión intestada, si no está hecha la declaración judicial de herederos, se presentará una relación de los presuntos herederos con expresión de su parentesco con el causante.

c) Un ejemplar de los contratos de seguro concertados por el causante o del certificado expedido por la entidad aseguradora en el caso de seguro colectivo, aun cuando hayan sido objeto, con anterioridad, de liquidación parcial.

d) Justificación documental de las cargas, los gravámenes, las deudas y los gastos cuya deducción se solicite, de la edad de los causahabientes menores de 21 años y, en su caso, de los saldos de depósitos y cuentas en entidades financieras; del valor teórico de las participaciones en el capital de entidades jurídicas cuyos títulos no coticen en bolsa, y del título de adquisición por el causante de los bienes inmuebles incluidos en la sucesión.

e) Un certificado expedido por la entidad financiera correspondiente relativo a cada depósito o cuenta de que sea titular el causante, en el que constarán los movimientos efectuados dentro del año natural anterior a su muerte.

2\. Cuando el sujeto pasivo pertenezca a los grupos I o II del artículo 21 de este texto refundido únicamente deberá presentarse la documentación indicada en la letra b) del apartado 1 del presente artículo.

Reglamentariamente se podrán establecer otros supuestos en los que se podrá eximir a los sujetos pasivos de la presentación de esta documentación, o sustituirse por otra.

3\. Sin perjuicio de la obligación de presentar la citada documentación, la Administración podrá solicitar, en ejercicio de sus facultades de comprobación y en el decurso del correspondiente procedimiento de gestión o inspección, cualquier otra documentación que estime necesaria, de acuerdo con la normativa aplicable.

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:2391-2397`

###### Artículo 90. Plazos de presentación.

1\. En el caso de adquisiciones por causa de muerte, incluidas las de los beneficiarios de contratos de seguros sobre la vida, el plazo para la presentación de la autoliquidación será de seis meses que se contarán desde la fecha de la muerte del causante o desde aquella en que adquiera firmeza la declaración de fallecimiento.

El mismo plazo será aplicable para el caso de las consolidaciones de dominio que se produzcan por la muerte del usufructuario, aunque el desmembramiento del dominio se haya realizado por actos entre vivos.

2\. En los demás supuestos sujetos al impuesto sobre sucesiones y donaciones, el plazo de presentación será de un mes que se contará desde la fecha en que se cause el acto o contrato. No obstante, este plazo será de un mes y diez días naturales si la presentación y el pago de las autoliquidaciones se efectúan por vía telemática. Este plazo podrá ser modificado reglamentariamente.

## Cálculo

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

scope BalearicIslandsIsdInheritanceHome:
  label initial_acquisition
  definition habitual_home_reduction_exact equals
    if retained_or_death and
       (home_direct_relative_or_spouse or
        (collateral_relative and completed_age >= 65 and cohabitation_years >= 2))
    then Decimal.min of 270151.20, (positive of habitual_home_value)
    else 0.0

  exception initial_acquisition
  definition habitual_home_reduction_exact
  under condition usufruct_consolidation
  consequence equals positive of previous_usufruct_relief

  label ordinary_insurance
  definition life_insurance_reduction_exact equals
    (positive of exceptional_life_insurance)
    + (Decimal.min of 12000.0, (positive of eligible_life_insurance))

  exception ordinary_insurance
  definition life_insurance_reduction_exact
  under condition transitional_insurance_relief_applies
  consequence equals positive of exceptional_life_insurance

  definition habitual_home_reduction equals money of habitual_home_reduction_exact
  definition life_insurance_reduction equals money of life_insurance_reduction_exact
```
