> Module Bizkaia_double_taxation_and_dues_deductions
> Using Fiscal_types

# W2-BI-27 — Deducción por doble imposición internacional y por cuotas a sindicatos y partidos (arts. 92 y 93)

La `catala-metadata` congelada del Planner se reproduce sin cambios:

```catala-metadata
declaration scope BizkaiaDoubleTaxationDeduction:
  # Art. 92.1: la menor de las dos cantidades. Art. 92.2: el 50 % de la cuota íntegra de los
  # rendimientos de trabajo, alternativa e incompatible con el apartado 1.
  input foreign_income content money
  input tax_paid_abroad content money
  input general_average_tax_rate content optional of decimal
  input savings_average_tax_rate content optional of decimal
  input income_taxed_in_the_savings_base content boolean
  input employment_income_gross_tax content money
  input more_than_183_days_abroad content boolean
  input exclusive_functions_abroad content boolean
  input work_abroad_exemption_applied content boolean
  input total_gross_tax content money
  internal foreign_income_average_rate_limit content money
  output double_taxation_deduction content money

declaration scope BizkaiaUnionAndPartyDuesDeduction:
  # Art. 93: 20 % de las cuotas a sindicatos y 20 % de las cuotas y aportaciones a partidos, sin
  # incluir lo deducido como gasto en el art. 22.b).
  input union_dues_paid content money
  input party_dues_and_contributions_paid content money
  input included_in_informative_returns content boolean
  output union_and_party_dues_deduction content money
```

El texto legal siguiente se copia literalmente de `sources/ccaa/2026/bizkaia/NF-13-2013.md`, arts. 92 y 93.

## Artículo 92. Deducción por doble imposición internacional.

1. Cuando entre la renta del contribuyente figuren rendimientos o ganancias patrimoniales obtenidos y gravados en el extranjero, se deducirá la menor de las cantidades siguientes:

a) El importe efectivo de lo satisfecho en el extranjero por razón de un impuesto de naturaleza idéntica o análoga a este Impuesto o al Impuesto sobre la Renta de no Residentes sobre dichos rendimientos o ganancias patrimoniales.

b) El resultado de aplicar a la renta obtenida en el extranjero el tipo medio de gravamen general o del ahorro, en función de la parte de la base liquidable, general o del ahorro en que se haya integrado dicha renta.

2. Cuando entre las rentas del o de la contribuyente se incluyan rendimientos de trabajo derivados de la prestación de servicios con carácter permanente en el extranjero, el o la contribuyente podrá optar por practicar una deducción para evitar la doble imposición internacional, alternativa e incompatible con la regulada en el apartado anterior de este artículo, de un 50% de la parte de cuota íntegra correspondiente a los mencionados rendimientos de trabajo.

Para la aplicación de lo dispuesto en este apartado será preciso que el o la contribuyente permanezca más de ciento ochenta y tres días del periodo impositivo en el extranjero desempeñando las funciones correspondientes al contrato de trabajo del que deriven los rendimientos a que hace referencia el párrafo anterior, que en todo caso deben ser realizadas de manera exclusiva en el extranjero.

No resultará de aplicación lo dispuesto en este apartado cuando se aplique la exención prevista en el número 17 del artículo 9 de esta Norma Foral o el régimen de excesos excluidos de tributación previsto en el Reglamento del Impuesto sobre la Renta de las Personas Físicas.

La aplicación de lo dispuesto en este apartado tiene la consideración de opción que debe ejercitarse con la presentación de la autoliquidación a los efectos de lo dispuesto en el artículo 105 de esta Norma Foral, sin que pueda modificarse una vez finalizado el plazo voluntario de autoliquidación.

## Artículo 93. Deducción por cuotas satisfechas a los sindicatos de trabajadores y por cuotas y aportaciones a partidos políticos.

1. Los contribuyentes podrán aplicar una deducción del 20 por 100 de las cuotas satisfechas a sindicatos de trabajadores.

2. Asimismo, los contribuyentes podrán aplicar una deducción del 20 por 100 de las cuotas de afiliación y aportaciones a partidos políticos.

No formarán parte de la base de esta deducción las cantidades deducidas como gasto en los términos previstos en la letra b) del artículo 22 de la presente Norma Foral.

3. Únicamente podrán aplicar las deducciones previstas en los apartados anteriores aquellos contribuyentes incluidos en los modelos informativos a que se refieren las letras h) e i) del artículo 116 de esta Norma Foral.

## Modelado

```catala
scope BizkaiaDoubleTaxationDeduction:
  # Art. 92.1.b): el tipo medio correspondiente llega calculado del W2-BI-16. Si la cuota total
  # usada por el productor de ese tipo es cero, el tipo llega Absent; no se inventa un divisor.
  label foreign_income_average_rate_limit_art_92_1_b
  definition foreign_income_average_rate_limit equals
    match (if income_taxed_in_the_savings_base then savings_average_tax_rate
           else general_average_tax_rate) with pattern
    -- Absent: $0.00
    -- Present content average_rate:
      $1.00 * ((decimal of foreign_income) * average_rate)

  # Art. 92.1: menor entre el impuesto efectivamente satisfecho y el límite de la letra b).
  # total_gross_tax es parte de la interfaz congelada, pero el ADR 076 prohíbe usarlo para
  # reconstruir la cuota atribuible al trabajo del art. 92.2.
  label international_double_taxation_art_92_1
  definition double_taxation_deduction equals
    Money.max of $0.00,
      (Money.min of (Money.max of $0.00, tax_paid_abroad),
        foreign_income_average_rate_limit)

scope BizkaiaUnionAndPartyDuesDeduction:
  # Arts. 93.1 a 3: el porcentaje se aplica solo si consta la inclusión en los modelos del art.
  # 116.h) e i). La metadata no separa importes ya deducidos como gasto del art. 22.b); son una
  # precondición del llamador y no se vuelven a deducir aquí.
  label union_and_party_dues_art_93
  definition union_and_party_dues_deduction equals
    if included_in_informative_returns then
      $1.00 * (0.20 * ((decimal of (Money.max of $0.00, union_dues_paid))
        + (decimal of (Money.max of $0.00, party_dues_and_contributions_paid))))
    else $0.00
```

El 50 % de la opción del art. 92.2 y la elección del contribuyente no son representables con la metadata congelada: no existe entrada de opción, y `employment_income_gross_tax` no identifica inequívocamente una cuota atribuible ni se puede deducir de `total_gross_tax` (ADR 076). El scope calcula únicamente la regla del art. 92.1 y conserva la alternativa como límite de interfaz; el llamador debe resolver la opción y suministrar la cuota atribuible antes de que pueda formalizarse esa modalidad.
