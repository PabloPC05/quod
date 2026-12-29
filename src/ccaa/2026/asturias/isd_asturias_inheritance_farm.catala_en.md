> Module Isd_asturias_inheritance_farm

```catala-metadata
declaration scope IsdAsturiasInheritanceFarm:
  input spouse_or_direct_relative content boolean
  input collateral_by_blood content boolean
  input collateral_degree content integer
  input farm_value content money
  input farm_in_asturias content boolean
  input whole_farm content boolean
  input deceased_or_spouse_farmer content boolean
  input recipient_or_spouse_professional_holder content boolean
  input activity_start content date
  input accrual_date content date
  input domicile_kept_five_years content boolean
  input retention_without_impairment content boolean
  output farm_reduction content money
```

###### Artículo 18 bis. Reducción de la base imponible por la adquisición mortis causa de explotaciones agrarias y de elementos afectos a las mismas.

1\. Cuando en la base imponible de una adquisición *mortis causa* esté incluido el valor de explotaciones agrarias o de elementos afectos a explotaciones agrarias situadas en el Principado de Asturias, así como de los derechos de usufructo sobre las mismas, para obtener la base liquidable se aplicará en la base imponible una reducción propia del 99 por ciento del mencionado valor, siempre que concurran las siguientes circunstancias:

a) Que, tratándose de explotaciones agrarias, en la fecha de devengo el causante o su cónyuge tengan la condición de agricultores profesionales.

b) Que, en el supuesto de elementos afectos a explotaciones agrarias, en la fecha de devengo las personas adquirentes o sus cónyuges tengan la condición de agricultores profesionales y sean titulares de una explotación agraria a la cual estén afectos los elementos que se transmiten.

c) Que el domicilio fiscal de la explotación radique en el territorio del Principado de Asturias y la explotación agraria viniese realizando, efectivamente, actividades agrarias durante un período superior a los dos años anteriores a la fecha de devengo del impuesto.

d) Que la adquisición corresponda al cónyuge, descendientes o adoptados, ascendientes o adoptantes y colaterales, por consanguinidad, hasta el tercer grado de la persona fallecida.

e) Que el adquirente mantenga en su patrimonio la adquisición durante los cinco años siguientes a la fecha de devengo del impuesto, salvo que fallezca dentro de este plazo. El adquirente no podrá realizar durante el citado plazo actos de disposición ni operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

f) Que se mantenga el domicilio fiscal de la explotación en el territorio del Principado de Asturias durante los cinco años siguientes a la fecha de devengo del impuesto.

2\. A los efectos de la presente reducción, los términos de «explotación agraria» y «agricultor profesional» son los definidos en la Ley 19/1995, de 4 de julio, de Modernización de las Explotaciones Agrarias.

3\. En caso de incumplimiento de los requisitos anteriores, el adquirente beneficiario de esta reducción deberá comunicar tal circunstancia a la oficina liquidadora competente, dentro del plazo de treinta días hábiles desde la fecha en que se produzca el incumplimiento, y pagar la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los correspondientes intereses de demora.

```catala
scope IsdAsturiasInheritanceFarm:
  assertion farm_value >= $0
  assertion collateral_degree >= 0
  assertion not (spouse_or_direct_relative and collateral_by_blood)
  assertion not collateral_by_blood or collateral_degree >= 2
  assertion activity_start <= accrual_date

  definition farm_reduction equals
    if farm_in_asturias and domicile_kept_five_years and retention_without_impairment
       and (spouse_or_direct_relative or (collateral_by_blood and collateral_degree <= 3))
       and accrual_date > (Date.add_round_down of activity_start, 2 year)
       and (if whole_farm then deceased_or_spouse_farmer
            else recipient_or_spouse_professional_holder)
    then money of ((decimal of farm_value) * 99%)
    else $0
```
