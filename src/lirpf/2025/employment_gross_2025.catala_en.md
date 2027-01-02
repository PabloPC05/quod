> Module Employment_gross_2025
> Using Fiscal_types

# Ley 35/2006 (LIRPF) — Artículos 17, 18, 42 y 43; RIRPF (RD 439/2007) — Artículos 9, 12, 43, 45, 46 y 48

Rendimientos íntegros del trabajo: calificación (art. 17 LIRPF), reducciones por irregularidad (art. 18 LIRPF y art. 12 RIRPF) y valoración de las retribuciones en especie (arts. 42 y 43 LIRPF, con los preceptos del RIRPF que los cuantifican).

Texto legal copiado literalmente de `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md` (LIRPF) y `sources/lirpf_35_2006/2025/BOE-A-2007-6820.md` (RIRPF), fijados en `sources/MANIFEST.json`. Solo se transcriben los párrafos que el modelo usa; los preceptos que no se modelan no se citan. Las elisiones están marcadas en cursiva y no alteran ningún texto transcrito.

Tres *scopes*, uno por bloque normativo:

| *Scope* | Preceptos | Magnitud |
| :--- | :--- | :--- |
| `GrossEmploymentIncome` | art. 17 LIRPF (y RIRPF 9 por remisión) | rendimiento íntegro del trabajo |
| `IrregularWorkReduction` | art. 18 LIRPF, art. 12 RIRPF | reducción del 30 % |
| `InKindValuation` | arts. 42 y 43 LIRPF; arts. 43, 45, 46 y 48 RIRPF | renta en especie computable |

Los identificadores nuevos se proponen en `docs/glossary_proposals/W1-02.md`. Las decisiones de modelado, las elisiones y las dudas abiertas están al final.

## 1. Artículo 17 LIRPF — Rendimientos íntegros del trabajo (`GrossEmploymentIncome`)

### Artículo 17. Rendimientos íntegros del trabajo.

1\. Se considerarán rendimientos íntegros del trabajo todas las contraprestaciones o utilidades, cualquiera que sea su denominación o naturaleza, dinerarias o en especie, que deriven, directa o indirectamente, del trabajo personal o de la relación laboral o estatutaria y no tengan el carácter de rendimientos de actividades económicas.

Se incluirán, en particular:

a) Los sueldos y salarios.

b) Las prestaciones por desempleo.

c) Las remuneraciones en concepto de gastos de representación.

d) Las dietas y asignaciones para gastos de viaje, excepto los de locomoción y los normales de manutención y estancia en establecimientos de hostelería con los límites que reglamentariamente se establezcan.

e) Las contribuciones o aportaciones satisfechas por los promotores de planes de pensiones previstos en el texto refundido de la Ley de regulación de los planes y fondos de pensiones, aprobado por el Real Decreto Legislativo 1/2002, de 29 de noviembre, o por las empresas promotoras previstas en la Directiva 2003/41/CE del Parlamento Europeo y del Consejo, de 3 de junio de 2003, relativa a las actividades y la supervisión de fondos de pensiones de empleo.

f) Las contribuciones o aportaciones satisfechas por los empresarios para hacer frente a los compromisos por pensiones en los términos previstos por la disposición adicional primera del texto refundido de la Ley de regulación de los planes y fondos de pensiones, y en su normativa de desarrollo, cuando aquellas sean imputadas a las personas a quienes se vinculen las prestaciones. Esta imputación fiscal tendrá carácter voluntario en los contratos de seguro colectivo distintos de los planes de previsión social empresarial, debiendo mantenerse la decisión que se adopte respecto del resto de primas que se satisfagan hasta la extinción del contrato de seguro. No obstante, la imputación fiscal tendrá carácter obligatorio en los contratos de seguro de riesgo. Cuando los contratos de seguro cubran conjuntamente las contingencias de jubilación y de fallecimiento o incapacidad, será obligatoria la imputación fiscal de la parte de las primas satisfechas que corresponda al capital en riesgo por fallecimiento o incapacidad, siempre que el importe de dicha parte exceda de 50 euros anuales. A estos efectos se considera capital en riesgo la diferencia entre el capital asegurado para fallecimiento o incapacidad y la provisión matemática.

No obstante lo previsto en el párrafo anterior, en todo caso, la imputación fiscal de primas de los contratos de seguro antes señalados será obligatoria por el importe que exceda de 100.000 euros anuales por contribuyente y respecto del mismo empresario, salvo en los seguros colectivos contratados a consecuencia de despidos colectivos realizados de conformidad con lo dispuesto en el artículo 51 del Estatuto de los Trabajadores.

2\. En todo caso, tendrán la consideración de rendimientos del trabajo:

a) Las siguientes prestaciones:

1.ª Las pensiones y haberes pasivos percibidos de los regímenes públicos de la Seguridad Social y clases pasivas y demás prestaciones públicas por situaciones de incapacidad, jubilación, accidente, enfermedad, viudedad, o similares, sin perjuicio de lo dispuesto en el artículo 7 de esta Ley.

2.ª Las prestaciones percibidas por los beneficiarios de mutualidades generales obligatorias de funcionarios, colegios de huérfanos y otras entidades similares.

*Elisión editorial: del apartado 2 se transcriben solo la letra a) con sus párrafos 1.ª y 2.ª, y las letras c), d) y e), que son las que el modelo necesita identificar.*

c) Los rendimientos derivados de impartir cursos, conferencias, coloquios, seminarios y similares.

d) Los rendimientos derivados de la elaboración de obras literarias, artísticas o científicas, siempre que se ceda el derecho a su explotación.

e) Las retribuciones de los administradores y miembros de los Consejos de Administración, de las Juntas que hagan sus veces y demás miembros de otros órganos representativos.

3\. No obstante, cuando los rendimientos a que se refieren los párrafos c) y d) del apartado anterior y los derivados de la relación laboral especial de los artistas en espectáculos públicos y de la relación laboral especial de las personas que intervengan en operaciones mercantiles por cuenta de uno o más empresarios sin asumir el riesgo y ventura de aquéllas supongan la ordenación por cuenta propia de medios de producción y de recursos humanos o de uno de ambos, con la finalidad de intervenir en la producción o distribución de bienes o servicios, se calificarán como rendimientos de actividades económicas.

El apartado 1 califica como rendimiento del trabajo toda contraprestación o utilidad, dineraria o en especie, y el apartado 3 reenvía a rendimientos de actividades económicas los supuestos que ordenan por cuenta propia medios de producción o recursos humanos. El *scope* suma la parte dineraria (incluido el exceso de dietas que el art. 17.1.d) no exceptúa) y la renta en especie, que entra ya valorada y depurada de exenciones: es la salida `InKindValuation.taxable_in_kind_income`, que la integración de la tanda siguiente conecta. Aquí no se invoca ese *scope* porque un subscope obliga a quien lo llama a definir todas sus entradas, y eso replicaría en este *scope* las 25 entradas de valoración.

El art. 17.1.d) exceptúa los gastos de locomoción y los normales de manutención y estancia «con los límites que reglamentariamente se establezcan»; esos límites, y la regla de que solo el exceso está sujeto a gravamen, son el RIRPF 9:

### Artículo 9 RIRPF. Dietas y asignaciones para gastos de locomoción y gastos normales de manutención y estancia.

1\. A efectos de lo previsto en el artículo 17.1.d) de la Ley del Impuesto, quedarán exceptuadas de gravamen las asignaciones para gastos de locomoción y gastos normales de manutención y estancia en establecimientos de hostelería que cumplan los requisitos y límites señalados en este artículo.

*Elisión editorial: se transcriben los apartados 1, 5 y 6 de las reglas generales. Los apartados 2, 3 y 4 fijan las cuantías por kilómetro y por día que este *scope* recibe ya aplicadas.*

5\. Las cuantías exceptuadas de gravamen en este artículo serán susceptibles de revisión por el Ministro de Economía y Hacienda, en la proporción en que se revisen las dietas de los funcionarios públicos.

6\. Las asignaciones para gastos de locomoción, manutención y estancia que excedan de los límites previstos en este artículo estarán sujetas a gravamen.

El exceso se recibe como entrada ya calculada (`taxable_travel_and_subsistence_allowances`): las cuantías diarias y el precio del kilómetro del RIRPF 9.A.2 y 9.A.3 no se modelan aquí porque el apartado 5 del artículo las declara revisables por el Ministro y su cálculo queda fuera de este módulo.

```catala-metadata
declaration scope GrossEmploymentIncome2025:
  input monetary_compensations content money
  input taxable_travel_and_subsistence_allowances content money
  input reclassified_as_business_income content boolean
  input in_kind_income content money
  internal total_compensations content money
  output gross_employment_income content money
```

```catala
scope GrossEmploymentIncome2025:
  # Parte dineraria: retribuciones y el exceso de dietas que el art. 17.1.d) no exceptúa.
  definition total_compensations equals
    monetary_compensations + taxable_travel_and_subsistence_allowances

  label gross_income_qualification_art_17_1
  definition gross_employment_income equals
    total_compensations + in_kind_income

  # Art. 17.3: lo que ordena por cuenta propia medios de producción o recursos humanos
  # es rendimiento de actividades económicas, no rendimiento del trabajo.
  label business_income_reclassification_art_17_3
  exception gross_income_qualification_art_17_1
  definition gross_employment_income
  under condition reclassified_as_business_income
  consequence equals $0
```

## 2. Artículo 18 LIRPF y artículo 12 RIRPF — Reducciones por irregularidad (`IrregularWorkReduction`)

### Artículo 18. Porcentajes de reducción aplicables a determinados rendimientos del trabajo.

1\. Como regla general, los rendimientos íntegros se computarán en su totalidad, salvo que les resulte de aplicación alguno de los porcentajes de reducción a los que se refieren los apartados siguientes. Dichos porcentajes no resultarán de aplicación cuando la prestación se perciba en forma de renta.

2\. El 30 por ciento de reducción, en el caso de rendimientos íntegros distintos de los previstos en el artículo 17.2. a) de esta Ley que tengan un período de generación superior a dos años, así como aquellos que se califiquen reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo, cuando, en ambos casos, sin perjuicio de lo dispuesto en el párrafo siguiente, se imputen en un único período impositivo.

Tratándose de rendimientos derivados de la extinción de una relación laboral, común o especial, se considerará como período de generación el número de años de servicio del trabajador. En caso de que estos rendimientos se cobren de forma fraccionada, el cómputo del período de generación deberá tener en cuenta el número de años de fraccionamiento, en los términos que reglamentariamente se establezcan. Estos rendimientos no se tendrán en cuenta a efectos de lo establecido en el párrafo siguiente.

No obstante, esta reducción no resultará de aplicación a los rendimientos que tengan un período de generación superior a dos años cuando, en el plazo de los cinco períodos impositivos anteriores a aquél en el que resulten exigibles, el contribuyente hubiera obtenido otros rendimientos con período de generación superior a dos años, a los que hubiera aplicado la reducción prevista en este apartado.

La cuantía del rendimiento íntegro a que se refiere este apartado sobre la que se aplicará la citada reducción no podrá superar el importe de 300.000 euros anuales.

Sin perjuicio del límite previsto en el párrafo anterior, en el caso de rendimientos del trabajo cuya cuantía esté comprendida entre 700.000,01 euros y 1.000.000 de euros y deriven de la extinción de la relación laboral, común o especial, o de la relación mercantil a que se refiere el artículo 17.2 e) de esta Ley, o de ambas, la cuantía del rendimiento sobre la que se aplicará la reducción no podrá superar el importe que resulte de minorar 300.000 euros en la diferencia entre la cuantía del rendimiento y 700.000 euros.

Cuando la cuantía de tales rendimientos fuera igual o superior a 1.000.000 de euros, la cuantía de los rendimientos sobre la que se aplicará la reducción del 30 por ciento será cero.

A estos efectos, la cuantía total del rendimiento del trabajo a computar vendrá determinada por la suma aritmética de los rendimientos del trabajo anteriormente indicados procedentes de la propia empresa o de otras empresas del grupo de sociedades en las que concurran las circunstancias previstas en el artículo 42 del Código de Comercio, con independencia del período impositivo al que se impute cada rendimiento.

3\. El 30 por ciento de reducción, en el caso de las prestaciones establecidas en el artículo 17.2.a) 1.ª y 2.ª de esta Ley que se perciban en forma de capital, siempre que hayan transcurrido más de dos años desde la primera aportación.

El plazo de dos años no resultará exigible en el caso de prestaciones por invalidez.

4\. Las reducciones previstas en este artículo no se aplicarán a las contribuciones empresariales imputadas que reduzcan la base imponible, de acuerdo con lo dispuesto en los artículos 51, 53 y en la disposición adicional undécima de esta Ley.

### Artículo 12 RIRPF. Aplicación de la reducción del 30 por ciento a determinados rendimientos del trabajo.

1\. Se consideran rendimientos del trabajo obtenidos de forma notoriamente irregular en el tiempo, exclusivamente, los siguientes:

a) Las cantidades satisfechas por la empresa a los empleados con motivo del traslado a otro centro de trabajo que excedan de los importes previstos en el artículo 9 de este Reglamento.

b) Las indemnizaciones derivadas de los regímenes públicos de Seguridad Social o Clases Pasivas, así como las prestaciones satisfechas por colegios de huérfanos e instituciones similares, en los supuestos de lesiones no invalidantes.

c) Las prestaciones satisfechas por lesiones no invalidantes o incapacidad permanente, en cualquiera de sus grados, por empresas y por entes públicos.

d) Las prestaciones por fallecimiento, y los gastos por sepelio o entierro que excedan del límite exento de acuerdo con el artículo 7.r) de la Ley del Impuesto, de trabajadores o funcionarios, tanto las de carácter público como las satisfechas por colegios de huérfanos e instituciones similares, empresas y por entes públicos.

e) Las cantidades satisfechas en compensación o reparación de complementos salariales, pensiones o anualidades de duración indefinida o por la modificación de las condiciones de trabajo.

f) Cantidades satisfechas por la empresa a los trabajadores por la resolución de mutuo acuerdo de la relación laboral.

g) Premios literarios, artísticos o científicos que no gocen de exención en este Impuesto. No se consideran premios, a estos efectos, las contraprestaciones económicas derivadas de la cesión de derechos de propiedad intelectual o industrial o que sustituyan a éstas.

Respecto de los citados rendimientos, la reducción prevista en el artículo 18.2 de la Ley del Impuesto únicamente será de aplicación cuando se imputen en único período impositivo.

2\. Tratándose de rendimientos del trabajo procedentes de indemnizaciones por extinción de la relación laboral con un período de generación superior a dos años que se perciban de forma fraccionada, o de rendimientos distintos de los anteriores a los que se refiere la disposición transitoria vigesimoquinta de la Ley del Impuesto, sólo será aplicable la reducción del 30 por ciento prevista en el artículo 18.2 de la Ley del Impuesto, en caso de que el cociente resultante de dividir el número de años de generación, computados de fecha a fecha, entre el número de períodos impositivos de fraccionamiento, sea superior a dos.

El *scope* devuelve la reducción en euros, no el porcentaje. `gross_amount` es la cuantía total del rendimiento a computar del último párrafo del apartado 2 (suma aritmética de los rendimientos procedentes de la propia empresa o de otras del grupo). Para los rendimientos derivados de la extinción de la relación laboral, quien llama debe fijar `generation_period_over_two_years` con el número de años de servicio (párrafo 2.º del apartado 2) y, si se cobran de forma fraccionada, con el cociente del art. 12.2 del RIRPF.

```catala-metadata
declaration scope IrregularWorkReduction2025:
  input gross_amount content money
  input generation_period_over_two_years content boolean
  input notoriously_irregular_in_time content boolean
  input imputed_in_single_tax_period content boolean
  input paid_as_income_stream content boolean
  input article_17_2_a_benefit content boolean
  input reduction_applied_in_previous_five_tax_periods content boolean
  input derives_from_termination_of_employment_or_mercantile_relationship content boolean
  input is_article_17_2_a_1_or_2_benefit content boolean
  input received_in_capital_form content boolean
  input more_than_two_years_since_first_contribution content boolean
  input invalidity_benefit content boolean
  input employer_contributions_imputed_reducing_tax_base content boolean
  internal generation_period_allows_reduction content boolean
  internal qualifies_as_irregular_income content boolean
  internal eligible_irregular_income_art_18_2 content boolean
  internal eligible_capital_benefit_art_18_3 content boolean
  internal reduction_base_cap content money
  output irregular_work_reduction content money
```

```catala
scope IrregularWorkReduction2025:
  # Art. 18.2, párrafo 3.º: la reducción no vuelve a aplicarse a rendimientos con período
  # de generación superior a dos años si ya se aplicó en los cinco períodos anteriores.
  definition generation_period_allows_reduction equals
    generation_period_over_two_years and not reduction_applied_in_previous_five_tax_periods

  # Art. 18.2, párrafo 1.º (vía de los dos años) y art. 12.1 RIRPF (vía de los rendimientos
  # notoriamente irregulares en el tiempo, que no sufre la exclusión del párrafo 3.º).
  definition qualifies_as_irregular_income equals
    generation_period_allows_reduction or notoriously_irregular_in_time

  definition eligible_irregular_income_art_18_2 equals
    qualifies_as_irregular_income
    and not article_17_2_a_benefit
    and not paid_as_income_stream
    and imputed_in_single_tax_period

  definition eligible_capital_benefit_art_18_3 equals
    is_article_17_2_a_1_or_2_benefit
    and received_in_capital_form
    and not paid_as_income_stream
    and (more_than_two_years_since_first_contribution or invalidity_benefit)

  # Art. 18.2, párrafo 4.º: la cuantía sobre la que se aplica la reducción no puede superar
  # 300.000 euros anuales.
  label general_reduction_cap_art_18_2
  definition reduction_base_cap equals
    Money.min of gross_amount, $300,000

  # Art. 18.2, párrafo 5.º: entre 700.000,01 y 1.000.000 de euros, y solo para rendimientos
  # derivados de la extinción de la relación laboral o mercantil, el límite se minora en la
  # diferencia entre la cuantía del rendimiento y 700.000 euros.
  label termination_income_partial_cap_art_18_2
  exception general_reduction_cap_art_18_2
  definition reduction_base_cap
  under condition derives_from_termination_of_employment_or_mercantile_relationship and gross_amount > $700,000 and gross_amount < $1,000,000
  consequence equals
    Money.min of $300,000,
      money of (300000.0 - ((decimal of gross_amount) - 700000.0))

  # Art. 18.2, párrafo 6.º: con 1.000.000 de euros o más, la cuantía sobre la que se aplica
  # la reducción es cero.
  label termination_income_no_cap_art_18_2
  exception termination_income_partial_cap_art_18_2
  definition reduction_base_cap
  under condition derives_from_termination_of_employment_or_mercantile_relationship and gross_amount >= $1,000,000
  consequence equals $0

  # Art. 18.1: como regla general los rendimientos íntegros se computan en su totalidad.
  label gross_income_computed_in_full_art_18_1
  definition irregular_work_reduction equals $0

  # Art. 18.2: el 30 por ciento sobre la cuantía limitada.
  label thirty_percent_irregular_reduction_art_18_2
  exception gross_income_computed_in_full_art_18_1
  definition irregular_work_reduction
  under condition eligible_irregular_income_art_18_2
  consequence equals reduction_base_cap * 30%

  # Art. 18.3: el 30 por ciento de las prestaciones del art. 17.2.a) 1.ª y 2.ª percibidas en
  # forma de capital. El apartado 3 no fija límite propio: el de 300.000 euros se anuda en el
  # apartado 2 a "la cuantía del rendimiento íntegro a que se refiere este apartado".
  label thirty_percent_capital_benefit_reduction_art_18_3
  exception thirty_percent_irregular_reduction_art_18_2
  definition irregular_work_reduction
  under condition eligible_capital_benefit_art_18_3
  consequence equals gross_amount * 30%

  # Art. 18.4: las reducciones no alcanzan a las contribuciones empresariales imputadas que
  # reducen la base imponible (arts. 51, 53 y DA 11.ª LIRPF).
  label employer_contributions_excluded_art_18_4
  exception thirty_percent_capital_benefit_reduction_art_18_3
  definition irregular_work_reduction
  under condition employer_contributions_imputed_reducing_tax_base
  consequence equals $0
```

## 3. Artículos 42 y 43 LIRPF — Rentas en especie (`InKindValuation`)

### Artículo 42. Rentas en especie.

1\. Constituyen rentas en especie la utilización, consumo u obtención, para fines particulares, de bienes, derechos o servicios de forma gratuita o por precio inferior al normal de mercado, aun cuando no supongan un gasto real para quien las conceda.

Cuando el pagador de las rentas entregue al contribuyente importes en metálico para que éste adquiera los bienes, derechos o servicios, la renta tendrá la consideración de dineraria.

2\. No tendrán la consideración de rendimientos del trabajo en especie:

a) Las cantidades destinadas a la actualización, capacitación o reciclaje del personal empleado, cuando vengan exigidos por el desarrollo de sus actividades o las características de los puestos de trabajo.

b) Las primas o cuotas satisfechas por la empresa en virtud de contrato de seguro de accidente laboral o de responsabilidad civil del trabajador.

3\. Estarán exentos los siguientes rendimientos del trabajo en especie:

a) Las entregas a empleados de productos a precios rebajados que se realicen en cantinas o comedores de empresa o economatos de carácter social. Tendrán la consideración de entrega de productos a precios rebajados que se realicen en comedores de empresa las fórmulas indirectas de prestación del servicio cuya cuantía no supere la cantidad que reglamentariamente se determine, con independencia de que el servicio se preste en el propio local del establecimiento de hostelería o fuera de éste, previa recogida por el empleado o mediante su entrega en su centro de trabajo o en el lugar elegido por aquel para desarrollar su trabajo en los días en que este se realice a distancia o mediante teletrabajo.

c) Las primas o cuotas satisfechas a entidades aseguradoras para la cobertura de enfermedad, cuando se cumplan los siguientes requisitos y límites:

1.º Que la cobertura de enfermedad alcance al propio trabajador, pudiendo también alcanzar a su cónyuge y descendientes.

2.º Que las primas o cuotas satisfechas no excedan de 500 euros anuales por cada una de las personas señaladas en el párrafo anterior o de 1.500 euros para cada una de ellas con discapacidad. El exceso sobre dicha cuantía constituirá retribución en especie.

e) Las cantidades satisfechas a las entidades encargadas de prestar el servicio público de transporte colectivo de viajeros con la finalidad de favorecer el desplazamiento de los empleados entre su lugar de residencia y el centro de trabajo, con el límite de 1.500 euros anuales para cada trabajador. También tendrán la consideración de cantidades satisfechas a las entidades encargadas de prestar el citado servicio público, las fórmulas indirectas de pago que cumplan las condiciones que se establezcan reglamentariamente.

f) En los términos que reglamentariamente se establezcan, la entrega a los trabajadores en activo, de forma gratuita o por precio inferior al normal de mercado, de acciones o participaciones de la propia empresa o de otras empresas del grupo de sociedades, en la parte que no exceda, para el conjunto de las entregadas a cada trabajador, de 12.000 euros anuales, siempre que la oferta se realice en las mismas condiciones para todos los trabajadores de la empresa, grupo o subgrupos de empresa.

La exención prevista en el párrafo anterior será de 50.000 euros anuales en el caso de entrega de acciones o participaciones concedidas a los trabajadores de una empresa emergente a las que se refiere la Ley 28/2022, de 21 de diciembre, de fomento del ecosistema de las empresas emergentes. En este supuesto, no será necesario que la oferta se realice en las condiciones señaladas en el párrafo anterior, debiendo efectuarse la misma dentro de la política retributiva general de la empresa y contribuir a la participación de los trabajadores en esta última. En el caso de que la entrega de acciones o participaciones sociales a que se refiere este párrafo derive del ejercicio de opciones de compra sobre acciones o participaciones previamente concedidas a los trabajadores por la empresa emergente, los requisitos para la consideración como empresa emergente deberán cumplirse en el momento de la concesión de la opción.

*Elisión editorial: del apartado 3 se transcriben las letras a), c), e) y f), que son las únicas cuantificadas en el RIRPF dentro del ámbito de este ticket.*

### Artículo 43. Valoración de las rentas en especie.

1\. Con carácter general, las rentas en especie se valorarán por su valor normal en el mercado, con las siguientes especialidades:

1.º Los siguientes rendimientos del trabajo en especie se valorarán de acuerdo con las siguientes normas de valoración:

a) En el caso de utilización de una vivienda que sea propiedad del pagador, el 10 por ciento del valor catastral.

En el caso de inmuebles localizados en municipios en los que los valores catastrales hayan sido revisados o modificados, o determinados mediante un procedimiento de valoración colectiva de carácter general, de conformidad con la normativa catastral, y hayan entrado en vigor en el período impositivo o en el plazo de los diez períodos impositivos anteriores, el 5 por ciento del valor catastral.

Si a la fecha de devengo del impuesto los inmuebles carecieran de valor catastral o éste no hubiera sido notificado al titular, el porcentaje será del 5 por ciento y se aplicará sobre el 50 por ciento del mayor de los siguientes valores: el comprobado por la Administración a efectos de otros tributos o el precio, contraprestación o valor de la adquisición.

La valoración resultante no podrá exceder del 10 por ciento de las restantes contraprestaciones del trabajo.

b) En el caso de la utilización o entrega de vehículos automóviles:

En el supuesto de entrega, el coste de adquisición para el pagador, incluidos los tributos que graven la operación.

En el supuesto de uso, el 20 por ciento anual del coste a que se refiere el párrafo anterior. En caso de que el vehículo no sea propiedad del pagador, dicho porcentaje se aplicará sobre el valor de mercado que correspondería al vehículo si fuese nuevo.

La valoración resultante de lo previsto en el párrafo anterior se podrá reducir hasta en un 30 por ciento cuando se trate de vehículos considerados eficientes energéticamente, en los términos y condiciones que se determinen reglamentariamente.

En el supuesto de uso y posterior entrega, la valoración de esta última se efectuará teniendo en cuenta la valoración resultante del uso anterior.

c) En los préstamos con tipos de interés inferiores al legal del dinero, la diferencia entre el interés pagado y el interés legal del dinero vigente en el período.

d) Por el coste para el pagador, incluidos los tributos que graven la operación, las siguientes rentas:

Las prestaciones en concepto de manutención, hospedaje, viajes y similares.

Las primas o cuotas satisfechas en virtud de contrato de seguro u otro similar, sin perjuicio de lo previsto en los párrafos e) y f) del apartado 2 del artículo anterior.

Las cantidades destinadas a satisfacer gastos de estudios y manutención del contribuyente o de otras personas ligadas al mismo por vínculo de parentesco, incluidos los afines, hasta el cuarto grado inclusive, sin perjuicio de lo previsto en el apartado 2 del artículo anterior.

La utilización de una vivienda que no sea propiedad del pagador. La valoración resultante no podrá ser inferior a la que hubiera correspondido de haber aplicado lo dispuesto en la letra a) del número 1.º de este apartado.

e) Por su importe, las contribuciones satisfechas por los promotores de planes de pensiones y las contribuciones satisfechas por las empresas promotoras reguladas en la Directiva 2003/41/CE del Parlamento Europeo y del Consejo, de 3 de junio de 2003, relativa a las actividades y la supervisión de fondos de pensiones de empleo, así como las cantidades satisfechas por empresarios para hacer frente a los compromisos por pensiones en los términos previstos por la disposición adicional primera del texto refundido de la Ley de Regulación de los Planes y Fondos de Pensiones y su normativa de desarrollo. Igualmente por su importe, las cantidades satisfechas por empresarios a los seguros de dependencia.

f) No obstante lo previsto en los párrafos anteriores, cuando el rendimiento de trabajo en especie sea satisfecho por empresas que tengan como actividad habitual la realización de las actividades que dan lugar al mismo, la valoración no podrá ser inferior al precio ofertado al público del bien, derecho o servicio de que se trate.

Se considerará precio ofertado al público el previsto en el artículo 60 del texto refundido de la Ley General para la Defensa de los Consumidores y Usuarios y otras leyes complementarias, aprobado por el Real Decreto Legislativo 1/2007, de 16 de noviembre, deduciendo los descuentos ordinarios o comunes. Se considerarán ordinarios o comunes los descuentos que sean ofertados a otros colectivos de similares características a los trabajadores de la empresa, así como los descuentos promocionales que tengan carácter general y se encuentren en vigor en el momento de satisfacer la retribución en especie o que, en otro caso, no excedan del 15 por ciento ni de 1.000 euros anuales.

En el caso de cesión del uso de vehículos considerados eficientes energéticamente, la valoración resultante se podrá reducir hasta en un 30 por ciento, en los términos y condiciones que se determinen reglamentariamente.

2\. En los casos de rentas en especie, su valoración se realizará según las normas contenidas en esta Ley. A dicho valor se adicionará el ingreso a cuenta, salvo que su importe hubiera sido repercutido al perceptor de la renta.

*Elisión editorial: no se transcribe la letra g) del número 1.º (acciones de empresa emergente valoradas por la última ampliación de capital) ni el número 2.º (ganancias patrimoniales en especie, que se valoran por los arts. 34 y 37), fuera del alcance de este ticket.*

### Artículo 45 RIRPF. Rendimientos del trabajo exentos por gastos por comedores de empresa.

1\. A efectos de lo previsto en el artículo 42.3.a) de la Ley del Impuesto, tendrán la consideración de entrega de productos a precios rebajados que se realicen en comedores de empresa las fórmulas directas e indirectas de prestación del servicio, admitidas por la legislación laboral, en las que concurran los siguientes requisitos:

1.º Que la prestación del servicio tenga lugar durante días hábiles para el empleado o trabajador.

2.º Que la prestación del servicio no tenga lugar durante los días que el empleado o trabajador devengue dietas por manutención exceptuadas de gravamen de acuerdo al artículo 9 de este Reglamento.

2\. Cuando la prestación del servicio se realice a través de fórmulas indirectas, tendrán que cumplirse, además de los requisitos exigidos en el número anterior, los siguientes:

1.º La cuantía de las fórmulas indirectas no podrá superar 11 euros diarios. Si la cuantía diaria fuese superior, existirá retribución en especie por el exceso.

### Artículo 46 RIRPF. Rendimientos del trabajo exentos por gastos por seguros de enfermedad.

Estarán exentos los rendimientos del trabajo en especie, de acuerdo con lo previsto en el artículo 42.3.c) de la Ley del Impuesto, correspondientes a las primas o cuotas satisfechas por las empresas a entidades aseguradoras para la cobertura de enfermedad, cuando se cumplan los siguientes requisitos y límites:

1\. Que la cobertura de enfermedad alcance al propio trabajador, pudiendo además alcanzar a su cónyuge y descendientes.

2\. Que las primas o cuotas satisfechas no excedan de 500 euros anuales por cada una de las personas señaladas en el apartado anterior o de 1.500 euros para cada una de ellas con discapacidad. El exceso sobre dichas cuantías constituirá retribución en especie.

### Artículo 43 RIRPF. Entrega de acciones a trabajadores.

1\. Estarán exentos los rendimientos del trabajo en especie previstos en el artículo 42.3.f) de la Ley del Impuesto correspondientes a la entrega de acciones o participaciones a los trabajadores en activo en los siguientes supuestos:

2\. La aplicación de lo previsto en el apartado anterior exigirá el cumplimiento de los siguientes requisitos:

1.º Que la oferta se realice en las mismas condiciones para todos los trabajadores de la empresa y contribuya a la participación de estos en la empresa. En el caso de grupos o subgrupos de sociedades, el citado requisito deberá cumplirse en la sociedad a la que preste servicios el trabajador al que le entreguen las acciones.

2.º Que cada uno de los trabajadores, conjuntamente con sus cónyuges o familiares hasta el segundo grado, no tengan una participación, directa o indirecta, en la sociedad en la que prestan sus servicios o en cualquier otra del grupo, superior al 5 por ciento.

*El requisito 3.º del artículo 43.2 del RIRPF (mantener los títulos tres años) no se modela: su incumplimiento genera una autoliquidación complementaria posterior y no condiciona el importe exento en el momento de la entrega.*

### Artículo 48 RIRPF. Precio ofertado.

A efectos de lo previsto en el artículo 43.1.1.º f) de la Ley del Impuesto se considerará precio ofertado al público, en las retribuciones en especie satisfechas por empresas que tienen como actividad habitual la realización de las actividades que dan lugar al mismo, el previsto en el artículo 13 de la Ley 26/1984, de 19 de julio, General para la Defensa de los Consumidores y Usuarios, deduciendo los descuentos ordinarios o comunes. Se considerarán ordinarios o comunes:

Los descuentos que sean ofertados a otros colectivos de similares características a los trabajadores de la empresa;

los descuentos promocionales que tengan carácter general y se encuentren en vigor en el momento de satisfacer la retribución en especie;

cualquier otro distinto a los anteriores siempre que no excedan del 15 por ciento ni de 1.000 euros anuales.

```catala-metadata
declaration enumeration InKindEmploymentIncomeClass2025:
  -- PayerOwnedHousing
  -- RentedHousing
  -- VehicleDelivery
  -- VehicleUse
  -- SubsidisedLoan
  -- PayerCost
  -- CompanyCanteen
  -- HealthInsurance
  -- PublicTransportCard
  -- CompanyShares
  -- TrainingNotInKind
  -- AccidentInsuranceNotInKind

declaration scope InKindValuation2025:
  input income_class content InKindEmploymentIncomeClass2025
  input amount_satisfied_by_payer content money
  input payer_is_usual_provider content boolean
  input public_offer_price content money
  input catastral_value content money
  input catastral_value_available content boolean
  input catastral_value_revised_last_ten_years content boolean
  input administration_checked_value content money
  input acquisition_value content money
  input remaining_employment_compensations content money
  input vehicle_acquisition_cost content money
  input vehicle_owned_by_payer content boolean
  input vehicle_market_value_as_new content money
  input vehicle_valuation_reduction_rate content decimal
  # Art. 42.1: cuota (0 a 1) de disponibilidad del vehículo para fines particulares.
  input vehicle_private_use_share content decimal
  input interest_paid content money
  input legal_interest_amount content money
  input meal_allowance_days content integer
  input insured_persons content integer
  input insured_disabled_persons content integer
  input company_is_emerging_startup content boolean
  input offer_extended_to_all_employees content boolean
  input owns_over_five_percent_of_company content boolean
  input payer_delivers_cash_to_acquire_the_goods content boolean
  input withholding_on_account content money
  input withholding_repercutido_to_recipient content boolean
  internal catastral_value_percentage content decimal
  internal catastral_base_amount content decimal
  internal housing_valuation content money
  internal vehicle_use_base content money
  internal vehicle_valuation content money
  internal health_insurance_exempt_limit content money
  internal company_shares_exempt_limit content money
  internal statutory_exempt_amount content money
  output gross_value content money
  output valuation_amount content money
  output exempt_amount content money
  output taxable_in_kind_income content money
```

```catala
scope InKindValuation2025:
  # Art. 43.1.1.º a): 10 por ciento del valor catastral; 5 por ciento si los valores
  # catastrales se revisaron en el período o en los diez anteriores; sin valor catastral,
  # 5 por ciento sobre el 50 por ciento del mayor valor comprobado o de adquisición.
  definition catastral_value_percentage equals
    if catastral_value_available and not catastral_value_revised_last_ten_years then 10%
    else 5%

  definition catastral_base_amount equals
    if catastral_value_available then decimal of catastral_value
    else (Decimal.max of (decimal of administration_checked_value),
      (decimal of acquisition_value)) * 50%

  # Art. 43.1.1.º a), párrafo 4.º: la valoración no puede exceder del 10 por ciento de las
  # restantes contraprestaciones del trabajo.
  label housing_valuation_art_43_1_1_a
  definition housing_valuation equals
    money of (Decimal.min of
      (catastral_base_amount * catastral_value_percentage),
      ((decimal of remaining_employment_compensations) * 10%))

  # Art. 43.1.1.º b): en el uso, el 20 por ciento anual del coste de adquisición, o de su
  # valor de mercado como nuevo si el vehículo no es del pagador; la valoración se puede
  # reducir hasta en un 30 por ciento (art. 48 bis RIRPF, fuera del alcance del ticket: el
  # porcentaje entra como entrada y se acota al máximo legal). Art. 42.1: solo es renta en
  # especie la utilización «para fines particulares», así que la valoración anual se
  # multiplica por la cuota de disponibilidad particular (ADR 089).
  definition vehicle_use_base equals
    if vehicle_owned_by_payer then vehicle_acquisition_cost
    else vehicle_market_value_as_new

  label vehicle_valuation_art_43_1_1_b
  definition vehicle_valuation equals
    money of ((decimal of vehicle_use_base) * 20%
      * (1.0 - (Decimal.min of vehicle_valuation_reduction_rate, 30%))
      * vehicle_private_use_share)

  # Art. 43.1.1.º: valoración de cada clase de renta en especie. Las letras d) y e) se
  # agrupan en "por el coste o el importe satisfecho por el pagador".
  definition gross_value equals
    match income_class with pattern
    -- PayerOwnedHousing: housing_valuation
    -- RentedHousing: Money.max of amount_satisfied_by_payer, housing_valuation
    -- VehicleDelivery: vehicle_acquisition_cost
    -- VehicleUse: vehicle_valuation
    -- SubsidisedLoan: legal_interest_amount - interest_paid
    -- PayerCost: amount_satisfied_by_payer
    -- CompanyCanteen: amount_satisfied_by_payer
    -- HealthInsurance: amount_satisfied_by_payer
    -- PublicTransportCard: amount_satisfied_by_payer
    -- CompanyShares: amount_satisfied_by_payer
    -- TrainingNotInKind: $0
    -- AccidentInsuranceNotInKind: $0

  # Art. 43.1.1.º f) y art. 48 RIRPF: si el pagador tiene como actividad habitual la propia
  # actividad que genera la renta, la valoración no puede ser inferior al precio ofertado al
  # público (ya neto de los descuentos ordinarios del art. 48).
  label price_offered_to_public_floor_art_43_1_1_f
  definition valuation_amount equals
    if payer_is_usual_provider then Money.max of gross_value, public_offer_price
    else gross_value

  # Arts. 42.2 y 42.3: la renta en especie que la ley excluye o declara exenta no entra en
  # la base; solo tributa el exceso sobre el límite cuando la ley lo fija.
  label in_kind_income_fully_taxable_art_42_1
  definition statutory_exempt_amount equals $0

  # Art. 42.3.a) y art. 45.2.1.º RIRPF: la fórmula indirecta de comedor de empresa no puede
  # superar 11 euros diarios; hay retribución en especie por el exceso.
  label company_canteen_exemption_art_42_3_a
  exception in_kind_income_fully_taxable_art_42_1
  definition statutory_exempt_amount
  under condition income_class = CompanyCanteen
  consequence equals
    Money.min of amount_satisfied_by_payer, ($11 * (decimal of meal_allowance_days))

  definition health_insurance_exempt_limit equals
    money of (
      (500.0 * (decimal of (insured_persons - insured_disabled_persons)))
      + (1500.0 * (decimal of insured_disabled_persons)))

  # Art. 42.3.c) y art. 46 RIRPF: 500 euros anuales por persona cubierta y 1.500 euros por
  # cada una con discapacidad.
  label health_insurance_exemption_art_42_3_c
  exception company_canteen_exemption_art_42_3_a
  definition statutory_exempt_amount
  under condition income_class = HealthInsurance
  consequence equals
    Money.min of amount_satisfied_by_payer, health_insurance_exempt_limit

  # Art. 42.3.e): transporte colectivo de viajeros, con el límite de 1.500 euros anuales.
  label public_transport_exemption_art_42_3_e
  exception health_insurance_exemption_art_42_3_c
  definition statutory_exempt_amount
  under condition income_class = PublicTransportCard
  consequence equals
    Money.min of amount_satisfied_by_payer, $1,500

  definition company_shares_exempt_limit equals
    if company_is_emerging_startup then $50,000 else $12,000

  # Art. 42.3.f) y art. 43.2.1.º y 2.º RIRPF: 12.000 euros anuales (50.000 si la empresa es
  # emergente), con oferta en las mismas condiciones para todos los trabajadores y sin que el
  # trabajador y sus allegados superen el 5 por ciento del capital.
  label company_shares_exemption_art_42_3_f
  exception public_transport_exemption_art_42_3_e
  definition statutory_exempt_amount
  under condition income_class = CompanyShares and (company_is_emerging_startup or offer_extended_to_all_employees)
  consequence equals
    Money.min of amount_satisfied_by_payer, company_shares_exempt_limit

  # Art. 43.2.2.º RIRPF: la exención no se aplica si el trabajador y sus allegados
  # superan el cinco por ciento de participación en la sociedad.
  label company_shares_ownership_exclusion_art_43_2_2
  exception company_shares_exemption_art_42_3_f
  definition statutory_exempt_amount
  under condition income_class = CompanyShares and owns_over_five_percent_of_company
  consequence equals $0

  definition exempt_amount equals statutory_exempt_amount

  # Art. 43.2: al valor se adiciona el ingreso a cuenta, salvo que se haya repercutido.
  label in_kind_income_with_withholding_art_43_2
  definition taxable_in_kind_income equals
    money of (
      ((Decimal.max of 0.0,
        (decimal of valuation_amount)) - (decimal of exempt_amount))
      + (if withholding_repercutido_to_recipient then 0.0
         else decimal of withholding_on_account))

  # Art. 42.1, párrafo 2.º: si el pagador entrega metálico para adquirir los bienes, la renta
  # es dineraria y no hay renta en especie que valorar.
  label monetary_income_when_cash_delivered_art_42_1
  exception in_kind_income_with_withholding_art_43_2
  definition taxable_in_kind_income
  under condition payer_delivers_cash_to_acquire_the_goods
  consequence equals $0

  # Art. 42.2: los estudios de capacitación o reciclaje y las primas de seguro de accidente
  # laboral o de responsabilidad civil no son rendimientos del trabajo en especie, así que
  # no admiten valoración ni ingreso a cuenta.
  label not_in_kind_income_art_42_2
  exception monetary_income_when_cash_delivered_art_42_1
  definition taxable_in_kind_income
  under condition income_class = TrainingNotInKind or income_class = AccidentInsuranceNotInKind
  consequence equals $0
```

## 4. Decisiones de modelado y dudas abiertas

1. **Alcance.** Se modela lo que los tres *scopes* necesitan. Quedan fuera: los importes
   diarios y por kilómetro del RIRPF 9 (art. 17.1.d), el 5 por ciento y los tres años del
   art. 43.2 RIRPF, la letra g) del art. 43.1.1.º, el art. 47 RIRPF y el art. 48 bis RIRPF.
   El porcentaje de reducción del vehículo eficiente entra como entrada, acotada al 30 por
   ciento que permite el art. 43.1.1.º b).
2. **Contribuciones empresariales imputadas (art. 18.4).** Se modelan como exclusión total
   de la reducción para la renta que consista en esas contribuciones, no como minoración
   parcial del importe: el art. 18.4 excluye las contribuciones, no la parte ordinaria de
   un rendimiento mixto, que se resuelve llamando al *scope* por componentes.
3. **Art. 18.3 sin límite de 300.000 euros.** El límite del párrafo 4.º se anuda en el
   apartado 2 a «la cuantía del rendimiento íntegro a que se refiere este apartado»; el
   apartado 3 no lo repite, así que la prestación en forma de capital no se acota. Es una
   duda abierta: el criterio administrativo puede extender el límite.
4. **Ingreso a cuenta (art. 43.2).** Se adiciona después de aplicar la exención, porque los
   límites del art. 42.3 se refieren a las cuantías satisfechas por el pagador.
5. **Rendimientos mixtos.** Las exenciones del art. 42.3 se aplican por clase de renta; un
   mismo trabajador con varias rentas en especie llama al *scope* una vez por renta.
6. **Uso mixto del vehículo (ADR 089).** `vehicle_private_use_share` es la parte de la
   disponibilidad del vehículo para fines particulares, entre 0 y 1; la aporta quien llama y
   vale 1 si la cesión es íntegramente particular. El art. 43.1.1.º b) dice «20 por ciento
   anual» y el texto fijado no contiene regla de prorrateo por días, así que no se modela
   ninguna.
7. **Art. 42.3.f), párrafo 2.º.** Se modela solo el límite de 50.000 euros de la empresa
   emergente; el resto de sus requisitos (política retributiva general, momento de la
   concesión de la opción) son hechos que aporta quien llama.

---

Texto consolidado del BOE de carácter meramente informativo, reutilizado conforme a la
Resolución de 27 de junio de 2024; atribución: Agencia Estatal Boletín Oficial del Estado
(https://www.boe.es).
