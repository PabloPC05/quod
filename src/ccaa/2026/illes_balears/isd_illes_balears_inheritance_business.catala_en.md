> Module Isd_illes_balears_inheritance_business

# W8-IB-06 · ISD 2026 · Illes Balears · Sucesiones · activos y participaciones

La entrada monetaria ya incorpora la exención y la cuota del derecho.
`alternative_relative` identifica al ascendiente o colateral hasta tercer grado.
Los dos controles de mantenimiento cubren el período de cinco años del art. 27.

```catala-metadata
declaration scope BalearicIslandsIsdInheritanceBusiness:
  input exempt_business_value content money
  input spouse_or_descendant content boolean
  input no_descendants content boolean
  input alternative_relative content boolean
  input cultural_scientific_or_sports content boolean
  input retained_or_death content boolean
  input value_preserved content boolean
  output family_business_reduction content money
  output family_business_reduction_exact content decimal
```

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1315-1323`

###### Artículo 25. Reducciones por adquisición de bienes y derechos afectos a actividades económicas.

1\. En los casos en que en la base imponible de una adquisición por causa de muerte que corresponda al cónyuge o a los descendientes del causante esté incluido el valor de una empresa individual o de un negocio profesional a los que sea aplicable la exención que regula el apartado ocho del artículo 4 de la Ley del impuesto sobre el patrimonio, o el valor de derechos de usufructo sobre la empresa o el negocio citados, o de derechos económicos derivados de la extinción de este usufructo, siempre que con motivo de la adquisición se consolide el pleno dominio en el cónyuge o en los descendientes, para obtener la base liquidable se aplicará a la imponible, con independencia de las reducciones que deban aplicarse de acuerdo con los artículos anteriores, una reducción del 95 % del citado valor.

2\. En los supuestos del apartado anterior, cuando no haya descendientes, la reducción será aplicable a las adquisiciones por ascendientes y colaterales, hasta el tercer grado, y con los mismos requisitos recogidos anteriormente. En todo caso, el cónyuge del causante tendrá derecho a la reducción del 95 %.

3\. De acuerdo con la Ley 3/2015, de 23 de marzo, por la que se regula el consumo cultural y el mecenazgo cultural, científico y de desarrollo tecnológico, y se establecen medidas tributarias, cuando se trate de bienes y derechos afectos a una empresa cultural, científica o de desarrollo tecnológico la reducción es del 99 %.

4\. De acuerdo con la Ley 6/2015, de 30 de marzo, por la que se regula el mecenazgo deportivo y se establecen medidas tributarias, cuando se trate de bienes y derechos afectos a una empresa deportiva la reducción es del 99%.

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1331-1339`

###### Artículo 26. Reducción por adquisición de participaciones sociales en entidades.

1\. En los casos en que en la base imponible de una adquisición por causa de muerte que corresponda al cónyuge o a los descendientes del causante esté incluido el valor de participaciones en entidades a las que sea aplicable la exención que regula el apartado ocho del artículo 4 de la Ley del impuesto sobre el patrimonio, o el valor de derechos de usufructo sobre las citadas participaciones, o perciban los derechos debidos a la finalización del usufructo en forma de participaciones en la empresa, el negocio o la entidad afectados, para obtener la base liquidable se aplicará a la imponible, con independencia de las reducciones que sean procedentes de acuerdo con los artículos anteriores, una reducción del 95 % del citado valor.

2\. En los supuestos del apartado anterior, cuando no haya descendientes, la reducción será aplicable a las adquisiciones por ascendientes y colaterales, hasta el tercer grado, y con los mismos requisitos recogidos anteriormente. En todo caso, el cónyuge del causante tendrá derecho a la reducción del 95 %.

3\. De acuerdo con la Ley 3/2015, de 23 de marzo, por la que se regula el consumo cultural y el mecenazgo cultural, científico y de desarrollo tecnológico, y se establecen medidas tributarias, cuando se trate de participaciones sociales de entidades culturales, científicas o de desarrollo tecnológico la reducción es del 99 %.

4\. De acuerdo con la Ley 6/2015, de 30 de marzo, por la que se regula el mecenazgo deportivo y se establecen medidas tributarias, cuando se trate de participaciones sociales en entidades deportivas la reducción es del 99%.

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1347-1353`

###### Artículo 27. Regla de mantenimiento de la adquisición.

1\. El disfrute definitivo de las reducciones que establecen los artículos 25 y 26 anteriores queda condicionado al mantenimiento de la adquisición durante los cinco años siguientes a la adquisición, excepto que el adquiriente muera durante este plazo.

2\. Asimismo, y durante el mismo plazo de cinco años, los beneficiarios de estas reducciones no podrán realizar actos de disposición ni operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

3\. De no cumplirse los requisitos anteriores, deberá pagarse la parte del impuesto que se haya dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora, mediante una autoliquidación complementaria que deberá presentarse en el plazo de un mes que se contará desde la fecha en que se produzca el incumplimiento.

## Cálculo

```catala
declaration eligible_business content decimal
  depends on amount content money, direct content boolean, substitute content boolean,
    retained content boolean, preserved content boolean
  equals
    if (direct or substitute) and retained and preserved
    then Decimal.max of 0.0, (decimal of amount)
    else 0.0

scope BalearicIslandsIsdInheritanceBusiness:
  label ordinary_business
  definition family_business_reduction_exact equals
    (eligible_business of exempt_business_value, spouse_or_descendant,
      (no_descendants and alternative_relative), retained_or_death, value_preserved) * 95%

  exception ordinary_business
  definition family_business_reduction_exact
  under condition cultural_scientific_or_sports
  consequence equals
    (eligible_business of exempt_business_value, spouse_or_descendant,
      (no_descendants and alternative_relative), retained_or_death, value_preserved) * 99%

  definition family_business_reduction equals money of family_business_reduction_exact
```
