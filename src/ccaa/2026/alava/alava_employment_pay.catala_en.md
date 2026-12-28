> Module Alava_employment_pay

```catala-metadata
declaration structure AlavaHousingMonth:
  data month_since_first_payment content integer
  data employer_rent content money
  data reference_rent_limit_met content boolean
  data employer_owns_home content boolean

declaration scope AlavaEmploymentPay:
  # Art. 17.2. Importes por régimen ya separados por entrega y finalidad, antes de topes.
  input ordinary_cash_pay content money
  input telework_reimbursement content money
  input collective_agreement_limit content money
  input market_value_of_telework_expenses content money
  input other_taxable_benefits content money
  input public_transport_under_agreement content money
  input loan_interest_benefit content money
  input qualifying_loan_interest_benefit content money
  input shares_under_g content money
  input shares_under_k content money
  input housing_months content list of AlavaHousingMonth
  output cash_employment_income content money
  output taxable_benefits_in_kind content money
  output excluded_shares_under_g content money
  output excluded_shares_under_k content money
  output ordinary_employment_income content money
```

## NF-33-2013 · 489-555

Artículo 15. Concepto de rendimientos del trabajo.

Se considerarán rendimientos del trabajo todas las contraprestaciones o utilidades, cualquiera que sea su denominación o naturaleza, dinerarias o en especie, que deriven directa o indirectamente del trabajo personal o de la relación laboral o estatutaria del contribuyente y no tengan el carácter de rendimientos de actividades económicas.

Constituyen retribuciones en especie la utilización, consumo u obtención, para fines particulares, de bienes, derechos o servicios de forma gratuita o por precio inferior al normal de mercado, aun cuando no supongan un gasto real para quien las conceda.

Cuando el pagador de las rentas entregue al contribuyente importes en metálico para que éste adquiera los bienes, derechos o servicios, la renta tendrá la consideración de dineraria.

Artículo 16. Rendimientos de trabajo de naturaleza dineraria.

Se considerarán rendimientos del trabajo de naturaleza dineraria, entre otros, los siguientes:

a) Los sueldos y salarios.

b) Las prestaciones por desempleo y por cese de actividad de los trabajadores autónomos.

c) Las remuneraciones en concepto de gastos de representación.

d) Las dietas y asignaciones para gastos de viaje, excepto los de locomoción y los normales de manutención y estancia en establecimientos de hostelería con los límites que reglamentariamente se establezcan.

e) Los premios e indemnizaciones derivados de una relación de las enumeradas en el artículo anterior.

f) (35) Las cantidades puestas a disposición de la persona trabajadora en concepto de compensación por los gastos soportados por esta como consecuencia de su trabajo desarrollado en la modalidad de teletrabajo, excepto aquellas que no excedan de las sumas establecidas en cada momento por Convenio Colectivo hasta el límite del valor de mercado de los citados gastos.

Artículo 17. Rendimientos de trabajo en especie.

1. Se considerarán rendimientos del trabajo en especie, entre otros, los siguientes:

a) (20) Las contribuciones o aportaciones satisfechas por los socios protectores de las entidades de previsión social voluntaria, por los promotores de planes de pensiones previstos en el texto refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por el Real Decreto Legislativo 1/2002, de 29 de noviembre, o por las empresas promotoras previstas en la Directiva (UE) 2016/2341 del Parlamento Europeo y del Consejo, de 14 de diciembre de 2016, relativa a las actividades y la supervisión de los fondos de pensiones de empleo.

b) Las contribuciones o aportaciones satisfechas por los empresarios para hacer frente a los compromisos por pensiones, en los términos previstos en la Disposición Adicional Primera del texto refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por el Real Decreto Legislativo 1/2002, de 29 de noviembre, y en su normativa de desarrollo, cuando aquéllas sean imputadas a las personas a quienes se vinculen las prestaciones. Esta imputación fiscal tendrá carácter voluntario en los contratos de seguro colectivo distintos de los planes de previsión social empresarial, debiendo mantenerse la decisión que se adopte respecto del resto de primas que se satisfagan hasta la extinción del contrato de seguro. No obstante, la imputación fiscal tendrá carácter obligatorio en los contratos de seguro de riesgo, sin perjuicio de lo dispuesto en la letra f) del apartado siguiente. En ningún caso la imputación fiscal tendrá carácter obligatorio en los contratos de seguros en los que se cubran conjuntamente las contingencias de jubilación y de fallecimiento o incapacidad.

c) La utilización de vivienda por razón de cargo o por la condición de empleado público o privado.

d) La utilización o entrega de vehículos automóviles.

e) La concesión de préstamos con tipos de interés inferiores al legal del dinero.

f) Las prestaciones en concepto de manutención, hospedaje, viajes de turismo y similares.

g) Las primas o cuotas satisfechas por la empresa en virtud de contrato de seguro u otro similar, salvo lo dispuesto en las letras e) y f) del apartado siguiente.

h) Las cantidades destinadas a satisfacer gastos de estudios y manutención del contribuyente, su cónyuge o pareja de hecho, o de otras personas ligadas al mismo por vínculos de parentesco, incluidos los afines o los que resulten de la constitución de la pareja de hecho.

2. No obstante lo dispuesto en el apartado anterior, no tendrán la consideración de rendimiento de trabajo en especie:

a) Las entregas a empleados de productos a precios rebajados que se realicen en cantinas o comedores de empresa o economatos de carácter social. Tendrán la consideración de entregas de productos a precios rebajados que se realicen en comedores de empresa, las fórmulas indirectas de prestación del servicio cuya cuantía no supere la cantidad que reglamentariamente se determine.

b) La utilización de bienes destinados a los servicios sociales y culturales del personal empleado. Tendrán esta consideración, entre otros, los espacios y locales, debidamente homologados por la Administración pública competente, destinados por las empresas o empleadores a prestar el servicio de primer ciclo de educación infantil a los hijos de sus trabajadores, así como la contratación de este servicio con terceros debidamente autorizados o las fórmulas indirectas de prestación del mismo cuya cuantía no supere la cantidad que reglamentariamente se determine.

c) Las cantidades destinadas a la actualización, capacitación o reciclaje del personal empleado, cuando vengan exigidos por el desarrollo de sus actividades o las características de los puestos de trabajo.

d) Las cantidades destinadas para habituar al personal empleado en la utilización de nuevas tecnologías, en los términos que se determinen reglamentariamente.

e) Las primas o cuotas satisfechas por la empresa en virtud de contrato de seguro de accidente laboral o de responsabilidad civil del trabajador.

f) Las primas correspondientes a los contratos de seguro colectivo temporal de riesgo puro para el caso de muerte o invalidez, hasta el límite que reglamentariamente se establezca.

g) (5) (29) La diferencia positiva entre el valor normal del mercado y el valor de adquisición de acciones y participaciones por parte de las personas trabajadoras, cuando la adquisición atribuya a las personas adquirentes el derecho a aplicar la deducción prevista en el artículo 89 de esta norma foral o la deducción prevista en el artículo 89 bis de esta norma foral, así como la diferencia positiva entre el valor normal de mercado y el valor de adquisición de empresas o de acciones y participaciones en entidades por parte de las personas trabajadoras, cuando se cumplan los requisitos exigidos en la letra d) del apartado 2 del artículo 41 de esta norma foral.

En caso de incumplimiento, en cualquier día del plazo de cinco años siguientes desde la adquisición de la empresa o de las acciones y participaciones de las condiciones exigidas en el citado artículo 41.2 d) o en el citado artículo 89 o en el citado artículo 89 bis, la o el contribuyente procederá a regularizar su situación tributaria en la autoliquidación correspondiente al ejercicio en que tal incumplimiento se produzca. La regularización deberá incluir, asimismo, los intereses de demora correspondientes.

h) (12) Las cantidades satisfechas, siempre que exista este compromiso en el respectivo convenio colectivo o acuerdo social, a las entidades encargadas de prestar el servicio de transporte colectivo de viajeros con la finalidad de favorecer el desplazamiento de los empleados y empleadas entre su lugar de residencia y el centro de trabajo, con el límite de 1.500 euros anuales para cada persona trabajadora. También tendrán la consideración de cantidades satisfechas a las entidades encargadas de prestar el citado servicio público, las fórmulas indirectas de pago que cumplan las condiciones que se establezcan reglamentariamente.

En el supuesto a que se refiere el párrafo anterior, tampoco se considerará retribución de trabajo en especie cuando el servicio de transporte de los empleados y empleadas se realice por la parte empleadora con medios propios.

i) (22) Utilización de bicicletas urbanas propiedad de la persona empleadora para desplazamientos de las personas trabajadoras de la entidad desde el lugar de su residencia habitual hasta el lugar de trabajo o viceversa. A estos efectos, se incluyen las bicicletas de pedaleo asistido por motor eléctrico de acuerdo con la definición de las mismas contenida en el Reglamento (UE) 168/2013 del Parlamento y del Consejo, de 15 de enero de 2013.

## NF-28-2026 · 131-131

Tercero. Con efectos desde el 1 de enero de 2026, se introducen las siguientes modificaciones en la Norma Foral 33/2013, de 27 de noviembre, del Impuesto sobre la Renta de las Personas Físicas:

## NF-28-2026 · 183-208

Siete. Se añaden las letras j), k) y l) al apartado 2 del artículo 17, con la siguiente redacción:

“j) La diferencia entre el interés pagado y el interés legal del dinero vigente en el periodo impositivo, en el supuesto de concesión de préstamos a que se refiere la letra e) del apartado 1 de este artículo, cuando se destinen a alguna de las siguientes finalidades:

a’) Financiar la suscripción o adquisición, por parte de la persona trabajadora, de acciones o participaciones representativas del capital o de los fondos propios de la entidad en la que presta sus servicios laborales o de cualquier otra entidad del grupo de sociedades al que aquella pertenezca, en el sentido del artículo 42 del Código de Comercio.

b’) Financiar la aportación obligatoria inicial para adquirir la condición de persona socia a que se refiere el apartado 1 del artículo 61 de la Ley 11/2019, de 20 de diciembre, de Cooperativas de Euskadi.

c’) Financiar la adquisición, por parte de la persona trabajadora, de su vivienda habitual, conforme al concepto de adquisición previsto en el artículo 87 de esta Norma Foral.

k) La entrega a las personas trabajadoras en activo, de forma gratuita o por precio inferior al normal de mercado, de acciones o participaciones de la propia empresa o de otras empresas del grupo de sociedades en el sentido del artículo 42 del Código de Comercio, en la parte que no exceda, para el conjunto de las entregadas a cada persona trabajadora, de 12.000 euros anuales, en las condiciones que reglamentariamente se establezcan. Cuando las acciones o participaciones correspondan a entidades que no tengan la consideración de microempresa, pequeña o mediana empresa, en los términos establecidos en el artículo 13 de la Norma Foral del Impuesto sobre Sociedades, lo dispuesto en esta letra será de aplicación únicamente hasta el momento en el que la participación de las personas trabajadoras en la entidad tenga como consecuencia la presunción de que estas ostenten, directa o indirectamente, el control de la entidad, de acuerdo con los criterios establecidos en el artículo 42 del Código de Comercio.

La aplicación de lo dispuesto en esta letra y en las letras a’) y b’) de la letra j) anterior estará condicionada al mantenimiento de las acciones o participaciones durante un periodo mínimo de 3 años desde el momento de su suscripción o adquisición, salvo que la persona trabajadora adquirente falleciera dentro de este plazo, fuese despedida de la entidad o esta se liquidara como consecuencia de un procedimiento concursal.

| www.araba.eus | 2026-03706 |
| D.L.: VI-1/1958 ISSN: 2254-8432 | 7/77 |

BOLETÍN OFICIAL DEL TERRITORIO HISTÓRICO DE ÁLAVA martes, 22 de diciembre de 2026 • Núm. 148

En caso de incumplimiento de este plazo, se procederá a la regularización de la situación tributaria en la autoliquidación correspondiente al periodo impositivo en que tal incumplimiento se produzca, junto con los intereses de demora correspondientes.

Cuando una misma entrega de acciones o participaciones reúna los requisitos establecidos en esta letra y en la letra g) de este apartado, la persona contribuyente podrá optar por la aplicación de uno de los dos regímenes, sin que resulte posible su aplicación conjunta a una misma entrega.

l) Las cantidades satisfechas por la utilización de una vivienda en los supuestos a que se refiere la letra c) del apartado 1 de este artículo, que no sea propiedad de la entidad empleadora, hasta un importe máximo de 300,00 euros mensuales y durante un periodo máximo de 24 meses consecutivos, contados desde el primer mes en que la entidad empleadora satisfaga cantidades por dicha utilización.

En el caso de que la parte arrendadora haya limitado la renta de alquiler a los importes que se correspondan con los índices de referencia o precios de intermediación pública, el importe máximo mensual previsto en el párrafo anterior será de 700 euros.”

## W2-VI-01 · Retribuciones dinerarias y en especie

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration scope AlavaHousingBenefit:
  input housing_month content AlavaHousingMonth
  internal monthly_limit content decimal
  output taxable_amount content decimal

scope AlavaHousingBenefit:
  label standard_rent
  definition monthly_limit equals 300.0
  exception standard_rent
  definition monthly_limit
  under condition housing_month.reference_rent_limit_met
  consequence equals 700.0

  label full_rent
  definition taxable_amount equals positive of housing_month.employer_rent
  exception full_rent
  definition taxable_amount
  under condition housing_month.employer_owns_home = false
    and housing_month.month_since_first_payment >= 1
    and housing_month.month_since_first_payment <= 24
  consequence equals Decimal.max of 0.0, ((positive of housing_month.employer_rent) - monthly_limit)

scope AlavaEmploymentPay:
  definition cash_employment_income equals
    let exempt_amount equals Decimal.min of
      (positive of collective_agreement_limit), (positive of market_value_of_telework_expenses) in
    $1 * ((positive of ordinary_cash_pay)
      + (Decimal.max of 0.0, ((positive of telework_reimbursement) - exempt_amount)))

  definition excluded_shares_under_g equals Money.max of $0, shares_under_g
  definition excluded_shares_under_k equals
    Money.min of $12,000, (Money.max of $0, shares_under_k)

  definition taxable_benefits_in_kind equals
    let housing equals Decimal.sum of (map each m among housing_months to
      (output of AlavaHousingBenefit with { -- housing_month: m }).taxable_amount) in
    let transport equals Decimal.max of 0.0,
      ((positive of public_transport_under_agreement) - 1500.0) in
    let interest equals Decimal.max of 0.0,
      ((positive of loan_interest_benefit) - (positive of qualifying_loan_interest_benefit)) in
    $1 * ((positive of other_taxable_benefits) + transport + interest + housing
      + (positive of shares_under_k) - (decimal of excluded_shares_under_k))

  definition ordinary_employment_income equals
    cash_employment_income + taxable_benefits_in_kind
```
