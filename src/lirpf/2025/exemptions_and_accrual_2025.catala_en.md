> Module Exemptions_and_accrual_2025
> Using Fiscal_types

# W1-01 — Hecho imponible, rentas exentas y devengo/imputación temporal

- Fuentes: `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md` (LIRPF, arts. 6, 7 y 14) y `sources/lirpf_35_2006/2025/BOE-A-2007-6820.md` (RIRPF, arts. 1 y 6), fijados en `sources/MANIFEST.json`.
- Todo el texto en español de este módulo es copia literal del BOE: no se resume ni se parafrasea (`AGENTS.md` §1.1). Las explicaciones propias van como viñetas.
- Se transcriben solo los apartados que el módulo convierte en cálculo. La letra e) solo aporta su cuantía obligatoria, que entra como `input`; el art. 14.1.b) remite al Impuesto sobre Sociedades y el art. 7 del RIRPF desarrolla esa remisión, así que ambos quedan fuera de alcance.
- Las letras del art. 7 sin regla cuantitativa propia (a, b, c, f, g, h, i, j, k, l, m, n, ñ, o, q, s, t, v y z) entran por el `input` `other_article_7_exempt_income`, ya calificadas como exentas por su letra; u) y x) se modelan aparte en `LibertyAndDependencyExemptions2025`.
- Período impositivo y devengo (arts. 12 y 13 LIRPF) viven en `Fiscal_types.TaxPeriod`: aquí solo se consumen, nunca se redeclaran.
- `> Using` solo de `Fiscal_types`: los datos de otros tickets de la tanda entran como `input` con el nombre del glosario.
- Scopes: `SeveranceExemption` (art. 7.e y art. 1 RIRPF), `ForeignWorkExemption` (art. 7.p y art. 6 RIRPF), `GeneralExemptions` (art. 6 y art. 7.d, r, w e y), `LibertyAndDependencyExemptions2025` (art. 7.u y x) y `TemporalImputation` (art. 14). El último no figura en la lista del backlog: el art. 14 no tiene encaje en los otros tres y se modela aquí para no quedar fuera del ticket (ver informe de W1-01).
- Umbrales con test de frontera: `$0`, `$60,100.00`, `$180,000.00`, `3` y `1,5` veces el indicador público de renta de efectos múltiples y la fecha `|2025-12-31|`.

## 1. Hecho imponible (art. 6 LIRPF)

###### Artículo 6. Hecho imponible.

1\. Constituye el hecho imponible la obtención de renta por el contribuyente.

2\. Componen la renta del contribuyente:

a) Los rendimientos del trabajo.

b) Los rendimientos del capital.

c) Los rendimientos de las actividades económicas.

d) Las ganancias y pérdidas patrimoniales.

e) Las imputaciones de renta que se establezcan por ley.

3\. A efectos de la determinación de la base imponible y del cálculo del Impuesto, la renta se clasificará en general y del ahorro.

4\. No estará sujeta a este impuesto la renta que se encuentre sujeta al Impuesto sobre Sucesiones y Donaciones.

5\. Se presumirán retribuidas, salvo prueba en contrario, las prestaciones de bienes, derechos o servicios susceptibles de generar rendimientos del trabajo o del capital.

- Solo el apartado 4 se convierte en cálculo (no sujeción de la renta sujeta al Impuesto sobre Sucesiones y Donaciones). El apartado 5 enuncia presunciones `iuris tantum` y los apartados 1 a 3 delimitan el hecho imponible y su clasificación, que corresponde a `Tax_bases_integration` (W1-15).
- El cálculo vive en el scope `GeneralExemptions` (§ 2.3).

## 2. Rentas exentas (art. 7 LIRPF)

- Se transcriben la rúbrica, el chapeau y las letras d), e), p), r), w) e y); el desarrollo reglamentario de la letra e) va en § 2.1 y el de la letra p) en § 2.2.

###### Artículo 7. Rentas exentas.

Estarán exentas las siguientes rentas:

a) Las prestaciones públicas extraordinarias por actos de terrorismo y las pensiones derivadas de medallas y condecoraciones concedidas por actos de terrorismo.

b) Las ayudas de cualquier clase percibidas por los afectados por el virus de inmunodeficiencia humana, reguladas en el Real Decreto-Ley 9/1993, de 28 de mayo.

c) Las pensiones reconocidas en favor de aquellas personas que sufrieron lesiones o mutilaciones con ocasión o como consecuencia de la Guerra Civil, 1936/1939, ya sea por el régimen de clases pasivas del Estado o al amparo de la legislación especial dictada al efecto.

d) Las indemnizaciones como consecuencia de responsabilidad civil por daños personales, en la cuantía legal o judicialmente reconocida.

Asimismo, las indemnizaciones como consecuencia de responsabilidad civil por daños físicos o psíquicos, satisfechos por la entidad aseguradora del causante del daño no previstas en el párrafo anterior, cuando deriven de un acuerdo de mediación o de cualquier otro medio adecuado de solución de controversias legalmente establecido, siempre que en la obtención del acuerdo por ese medio haya intervenido un tercero neutral y el acuerdo se haya elevado a escritura pública, hasta la cuantía que resulte de aplicar, para el daño sufrido, el sistema para la valoración de los daños y perjuicios causados a las personas en accidentes de circulación, incorporado como anexo en el texto refundido de la Ley sobre responsabilidad civil y seguro en la circulación de vehículos a motor, aprobado por el Real Decreto Legislativo 8/2004, de 29 de octubre.

Igualmente estarán exentas las indemnizaciones por daños personales derivadas de contratos de seguro de accidentes, salvo aquellos cuyas primas hubieran podido reducir la base imponible o ser consideradas gasto deducible por aplicación de la regla 1.ª del apartado 2 del artículo 30 de esta ley, hasta la cuantía que resulte de aplicar, para el daño sufrido, el sistema para la valoración de los daños y perjuicios causados a las personas en accidentes de circulación, incorporado como anexo en el texto refundido de la Ley sobre responsabilidad civil y seguro en la circulación de vehículos a motor, aprobado por el Real Decreto Legislativo 8/2004, de 29 de octubre.

e) Las indemnizaciones por despido o cese del trabajador, en la cuantía establecida con carácter obligatorio en el texto refundido de la Ley del Estatuto de los Trabajadores, aprobado por el Real Decreto Legislativo 2/2015, de 23 de octubre, en su normativa de desarrollo o, en su caso, en la normativa reguladora de la ejecución de sentencias, sin que pueda considerarse como tal la establecida en virtud de convenio, pacto o contrato.

Sin perjuicio de lo dispuesto en el párrafo anterior, en los supuestos de despidos colectivos realizados, o cuando se extinga el contrato en el supuesto de la letra c) del artículo 52 del mismo texto, siempre que, en ambos casos, se deban a causas económicas, técnicas, organizativas, de producción o por fuerza mayor, quedará exenta la parte de indemnización percibida que no supere los límites establecidos con carácter obligatorio en el mencionado Estatuto para el despido improcedente.

No tendrán la consideración de indemnizaciones establecidas en virtud de convenio, pacto o contrato, las acordadas en el acto de conciliación ante el Servicio administrativo al que se refiere el artículo 63 de la Ley 36/2011, de 10 de octubre, reguladora de la jurisdicción social.

El importe de la indemnización exenta a que se refiere esta letra tendrá como límite la cantidad de 180.000 euros.

p) Los rendimientos del trabajo percibidos por trabajos efectivamente realizados en el extranjero, con los siguientes requisitos:

1.º Que dichos trabajos se realicen para una empresa o entidad no residente en España o un establecimiento permanente radicado en el extranjero en las condiciones que reglamentariamente se establezcan. En particular, cuando la entidad destinataria de los trabajos esté vinculada con la entidad empleadora del trabajador o con aquella en la que preste sus servicios, deberán cumplirse los requisitos previstos en el apartado 5 del artículo 16 del texto refundido de la Ley del Impuesto sobre Sociedades, aprobado por el Real Decreto Legislativo 4/2004, de 5 de marzo.

2.º Que en el territorio en que se realicen los trabajos se aplique un impuesto de naturaleza idéntica o análoga a la de este impuesto y no se trate de un país o territorio considerado como paraíso fiscal. Se considerará cumplido este requisito cuando el país o territorio en el que se realicen los trabajos tenga suscrito con España un convenio para evitar la doble imposición internacional que contenga cláusula de intercambio de información.

La exención se aplicará a las retribuciones devengadas durante los días de estancia en el extranjero, con el límite máximo de 60.100 euros anuales. Reglamentariamente podrá establecerse el procedimiento para calcular el importe diario exento.

Esta exención será incompatible, para los contribuyentes destinados en el extranjero, con el régimen de excesos excluidos de tributación previsto en el reglamento de este impuesto, cualquiera que sea su importe. El contribuyente podrá optar por la aplicación del régimen de excesos en sustitución de esta exención.

r) Las prestaciones percibidas por entierro o sepelio, con el límite del importe total de los gastos incurridos.

u) Las indemnizaciones previstas en la legislación del Estado y de las Comunidades Autónomas para compensar la privación de libertad en establecimientos penitenciarios como consecuencia de los supuestos contemplados en la Ley 46/1977, de 15 de octubre, de Amnistía.

w) Los rendimientos del trabajo derivados de las prestaciones obtenidas en forma de renta por las personas con discapacidad correspondientes a las aportaciones a las que se refiere el artículo 53 de esta Ley, hasta un importe máximo anual de tres veces el indicador público de renta de efectos múltiples.

Igualmente estarán exentos, con el mismo límite que el señalado en el párrafo anterior, los rendimientos del trabajo derivados de las aportaciones a patrimonios protegidos a que se refiere la disposición adicional decimoctava de esta Ley.

x) Las prestaciones económicas públicas vinculadas al servicio, para cuidados en el entorno familiar y de asistencia personalizada que se derivan de la Ley de promoción de la autonomía personal y atención a las personas en situación de dependencia.

y) La prestación de la Seguridad Social del Ingreso Mínimo Vital, las prestaciones económicas establecidas por las Comunidades Autónomas en concepto de renta mínima de inserción para garantizar recursos económicos de subsistencia a las personas que carezcan de ellos, así como las demás ayudas establecidas por estas o por entidades locales para atender, con arreglo a su normativa, a colectivos en riesgo de exclusión social, situaciones de emergencia social, necesidades habitacionales de personas sin recursos o necesidades de alimentación, escolarización y demás necesidades básicas de menores o personas con discapacidad cuando ellos y las personas a su cargo, carezcan de medios económicos suficientes, hasta un importe máximo anual conjunto de 1,5 veces el indicador público de rentas de efectos múltiples.

Asimismo, estarán exentas las ayudas concedidas a las víctimas de delitos violentos a que se refiere la Ley 35/1995, de 11 de diciembre, de ayudas y asistencia a las víctimas de delitos violentos y contra la libertad sexual, y las ayudas previstas en la Ley Orgánica 1/2004, de 28 de diciembre, de Medidas de Protección Integral contra la Violencia de Género, y demás ayudas públicas satisfechas a víctimas de violencia de género por tal condición.

### 2.1 Indemnizaciones por despido o cese del trabajador (art. 7.e y art. 1 RIRPF)

- Condición de disfrute de la exención de la letra e):

###### Artículo 1. Indemnizaciones por despido o cese del trabajador.

El disfrute de la exención prevista en el artículo 7.e) de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio quedará condicionado a la real efectiva desvinculación del trabajador con la empresa. Se presumirá, salvo prueba en contrario, que no se da dicha desvinculación cuando en los tres años siguientes al despido o cese el trabajador vuelva a prestar servicios a la misma empresa o a otra empresa vinculada a aquélla en los términos previstos en el artículo 18 de la Ley 27/2014, de 27 de noviembre, del Impuesto sobre Sociedades.

```catala-metadata
declaration scope SeveranceExemption2025:
  input severance_paid content money
  input mandatory_severance_amount content money
  input improper_dismissal_mandatory_amount content money
  input is_collective_or_objective_dismissal content boolean
  input resumed_service_with_same_or_linked_employer content boolean
  internal statutory_exempt_limit content money
  output severance_exemption_limit content money
  output exempt_severance_income content money
  output taxable_severance_income content money
```

```catala
scope SeveranceExemption2025:
  # Art. 7.e), párrafo primero: la cuantía establecida con carácter obligatorio,
  # no la de convenio, pacto o contrato.
  label article_7_e_mandatory_amount_rule
  definition statutory_exempt_limit equals mandatory_severance_amount

  # Art. 7.e), párrafo segundo: en despidos colectivos y en la extinción del
  # art. 52.c) del Estatuto de los Trabajadores por causas económicas, técnicas,
  # organizativas, de producción o fuerza mayor, rige el límite del despido
  # improcedente.
  label article_7_e_improper_dismissal_rule
  exception article_7_e_mandatory_amount_rule
  definition statutory_exempt_limit
  under condition is_collective_or_objective_dismissal
  consequence equals improper_dismissal_mandatory_amount

  # Art. 7.e), párrafo cuarto: límite de 180.000 euros.
  definition severance_exemption_limit equals
    Money.min of statutory_exempt_limit, $180,000.00

  label article_7_e_exemption_rule
  definition exempt_severance_income equals
    Money.min of severance_paid, severance_exemption_limit

  # Art. 1 RIRPF: la exención exige desvinculación real y efectiva.
  label regulation_article_1_effective_unlink_rule
  exception article_7_e_exemption_rule
  definition exempt_severance_income
  under condition resumed_service_with_same_or_linked_employer
  consequence equals $0

  definition taxable_severance_income equals
    severance_paid - exempt_severance_income
```

### 2.2 Rendimientos del trabajo realizados en el extranjero (art. 7.p y art. 6 RIRPF)

###### Artículo 6. Exención de los rendimientos percibidos por trabajos realizados en el extranjero.

1\. Estarán exentos del Impuesto, de acuerdo con lo previsto en el artículo 7.p) de la Ley del Impuesto, los rendimientos del trabajo percibidos por trabajos efectivamente realizados en el extranjero, cuando concurran los siguientes requisitos:

1.º Que dichos trabajos se realicen para una empresa o entidad no residente en España o un establecimiento permanente radicado en el extranjero. En particular, cuando la entidad destinataria de los trabajos esté vinculada con la entidad empleadora del trabajador o con aquella en la que preste sus servicios, se entenderán que los trabajos se han realizado para la entidad no residente cuando de acuerdo con lo previsto en el apartado 5 del artículo 16 del texto refundido de la Ley del Impuesto sobre Sociedades pueda considerarse que se ha prestado un servicio intragrupo a la entidad no residente porque el citado servicio produzca o pueda producir una ventaja o utilidad a la entidad destinataria.

2.º Que en el territorio en que se realicen los trabajos se aplique un impuesto de naturaleza idéntica o análoga a la de este Impuesto y no se trate de un país o territorio calificado reglamentariamente como paraíso fiscal. Se considerará cumplido este requisito cuando el país o territorio en el que se realicen los trabajos tenga suscrito con España un convenio para evitar la doble imposición internacional que contenga cláusula de intercambio de información.

2\. La exención tendrá un límite máximo de 60.100 euros anuales. Para el cálculo de la retribución correspondiente a los trabajos realizados en el extranjero, deberán tomarse en consideración los días que efectivamente el trabajador ha estado desplazado en el extranjero, así como las retribuciones específicas correspondientes a los servicios prestados en el extranjero.

Para el cálculo del importe de los rendimientos devengados cada día por los trabajos realizados en el extranjero, al margen de las retribuciones específicas correspondientes a los citados trabajos, se aplicará un criterio de reparto proporcional teniendo en cuenta el número total de días del año.

3\. Esta exención será incompatible, para los contribuyentes destinados en el extranjero, con el régimen de excesos excluidos de tributación previsto en el artículo 9.A.3.b) de este Reglamento, cualquiera que sea su importe. El contribuyente podrá optar por la aplicación del régimen de excesos en sustitución de esta exención.

- Precondición de quien llama: `days_in_year` es el número de días del año del período (365 o 366) y no puede ser `0`.

```catala-metadata
declaration scope ForeignWorkExemption2025:
  input annual_fixed_employment_income content money
  input specific_foreign_services_income content money
  input days_abroad content integer
  input days_in_year content integer
  input works_for_non_resident_entity content boolean
  input taxed_abroad_on_identical_or_analogous_tax content boolean
  input excess_regime_applies content boolean
  internal requirements_met content boolean
  internal requirements_not_met content boolean
  output prorated_foreign_income content money
  output foreign_work_income content money
  output foreign_work_exempt_income content money
  output foreign_work_taxable_income content money
```

```catala
scope ForeignWorkExemption2025:
  # Art. 6.2 RIRPF: reparto proporcional por días de estancia en el extranjero.
  definition prorated_foreign_income equals
    annual_fixed_employment_income *
      (decimal of days_abroad / decimal of days_in_year)

  definition foreign_work_income equals
    prorated_foreign_income + specific_foreign_services_income

  # Art. 7.p), párrafos primero y segundo: los dos requisitos de la exención.
  definition requirements_met equals
    works_for_non_resident_entity and taxed_abroad_on_identical_or_analogous_tax

  definition requirements_not_met equals not requirements_met

  # Art. 7.p), párrafo tercero, y art. 6.2 RIRPF: límite de 60.100 euros anuales.
  label article_7_p_exemption_rule
  definition foreign_work_exempt_income equals
    Money.min of foreign_work_income, $60,100.00

  label article_7_p_requirements_rule
  exception article_7_p_exemption_rule
  definition foreign_work_exempt_income
  under condition requirements_not_met
  consequence equals $0

  # Art. 7.p), párrafo cuarto: incompatible con el régimen de excesos.
  label article_7_p_excess_regime_incompatibility_rule
  exception article_7_p_requirements_rule
  definition foreign_work_exempt_income
  under condition excess_regime_applies
  consequence equals $0

  definition foreign_work_taxable_income equals
    foreign_work_income - foreign_work_exempt_income
```

### 2.3 Resto de rentas exentas (art. 6.4 y art. 7.d, r, w e y)

- El indicador público de renta de efectos múltiples de los apartados w) e y) entra como `input`: su importe no está en `sources/` y no se inventa.

```catala-metadata
declaration scope GeneralExemptions2025:
  input income_subject_to_inheritance_and_gift_tax content boolean
  input damages_recognised_income content money
  input damages_recognised_amount content money
  input mediated_damages_income content money
  input mediation_requirements_met content boolean
  input accident_insurance_damages_income content money
  input accident_insurance_premiums_deductible content boolean
  input damages_valuation_system_amount content money
  input burial_income content money
  input burial_expenses_incurred content money
  input protected_assets_income content money
  input minimum_income_support_income content money
  input public_income_indicator content money
  input other_article_7_exempt_income content money
  internal mediation_requirements_not_met content boolean
  internal exempt_legally_recognised_damages content money
  internal exempt_mediated_damages content money
  internal exempt_accident_insurance_damages content money
  output income_subject_to_irpf content boolean
  output exempt_damages_income content money
  output exempt_burial_income content money
  output exempt_protected_assets_income content money
  output exempt_minimum_income_support_income content money
  output general_exempt_income content money

declaration scope LibertyAndDependencyExemptions2025:
  input liberty_deprivation_compensation_income content money
  input dependency_care_public_benefits_income content money
  output exempt_liberty_deprivation_compensation_income content money
  output exempt_dependency_care_public_benefits_income content money
  output liberty_and_dependency_exempt_income content money
```

```catala
scope GeneralExemptions2025:
  # Art. 6.4: no sujeción de la renta sujeta al Impuesto sobre Sucesiones y
  # Donaciones.
  definition income_subject_to_irpf equals
    not income_subject_to_inheritance_and_gift_tax

  # Art. 7.d), párrafo primero: cuantía legal o judicialmente reconocida.
  label article_7_d_legal_or_judicial_amount_rule
  definition exempt_legally_recognised_damages equals
    Money.min of damages_recognised_income, damages_recognised_amount

  # Art. 7.d), párrafo segundo: acuerdo de mediación, hasta la valoración del
  # sistema para la valoración de daños y perjuicios.
  label article_7_d_mediation_rule
  definition exempt_mediated_damages equals
    Money.min of mediated_damages_income, damages_valuation_system_amount

  definition mediation_requirements_not_met equals not mediation_requirements_met

  # Sin tercero neutral ni acuerdo elevado a escritura pública no hay exención.
  label article_7_d_mediation_requirements_rule
  exception article_7_d_mediation_rule
  definition exempt_mediated_damages
  under condition mediation_requirements_not_met
  consequence equals $0

  # Art. 7.d), párrafo tercero: seguros de accidentes, hasta la misma valoración.
  label article_7_d_accident_insurance_rule
  definition exempt_accident_insurance_damages equals
    Money.min of accident_insurance_damages_income, damages_valuation_system_amount

  # Salvo que las primas hubieran podido reducir la base imponible o ser gasto
  # deducible.
  label article_7_d_accident_insurance_premiums_rule
  exception article_7_d_accident_insurance_rule
  definition exempt_accident_insurance_damages
  under condition accident_insurance_premiums_deductible
  consequence equals $0

  definition exempt_damages_income equals
    exempt_legally_recognised_damages + exempt_mediated_damages +
      exempt_accident_insurance_damages

  # Art. 7.r): límite del importe total de los gastos incurridos.
  definition exempt_burial_income equals
    Money.min of burial_income, burial_expenses_incurred

  # Art. 7.w): tres veces el indicador público de renta de efectos múltiples.
  definition exempt_protected_assets_income equals
    Money.min of protected_assets_income, (public_income_indicator * 3.0)

  # Art. 7.y): una vez y media ese mismo indicador.
  definition exempt_minimum_income_support_income equals
    Money.min of minimum_income_support_income, (public_income_indicator * 1.5)

  definition general_exempt_income equals
    exempt_damages_income + exempt_burial_income +
      exempt_protected_assets_income + exempt_minimum_income_support_income +
      other_article_7_exempt_income

scope LibertyAndDependencyExemptions2025:
  # Art. 7.u): indemnizaciones por privación de libertad.
  label article_7_u_liberty_deprivation_compensation_rule
  definition exempt_liberty_deprivation_compensation_income equals
    liberty_deprivation_compensation_income

  label article_7_u_nonnegative_floor_rule
  exception article_7_u_liberty_deprivation_compensation_rule
  definition exempt_liberty_deprivation_compensation_income
  under condition liberty_deprivation_compensation_income <= $0
  consequence equals $0

  # Art. 7.x): prestaciones públicas para cuidados y asistencia por dependencia.
  label article_7_x_dependency_care_public_benefits_rule
  definition exempt_dependency_care_public_benefits_income equals
    dependency_care_public_benefits_income

  label article_7_x_nonnegative_floor_rule
  exception article_7_x_dependency_care_public_benefits_rule
  definition exempt_dependency_care_public_benefits_income
  under condition dependency_care_public_benefits_income <= $0
  consequence equals $0

  definition liberty_and_dependency_exempt_income equals
    exempt_liberty_deprivation_compensation_income +
      exempt_dependency_care_public_benefits_income
```

## 3. Imputación temporal (art. 14 LIRPF)

###### Artículo 14. Imputación temporal.

1\. Regla general.

Los ingresos y gastos que determinan la renta a incluir en la base del impuesto se imputarán al período impositivo que corresponda, de acuerdo con los siguientes criterios:

a) Los rendimientos del trabajo y del capital se imputarán al período impositivo en que sean exigibles por su perceptor.

b) Los rendimientos de actividades económicas se imputarán conforme a lo dispuesto en la normativa reguladora del Impuesto sobre Sociedades, sin perjuicio de las especialidades que reglamentariamente puedan establecerse.

No obstante, las ayudas públicas para la primera instalación de jóvenes agricultores previstas en el Marco Nacional de Desarrollo Rural de España podrán imputarse por cuartas partes, en el período impositivo en el que se obtengan y en los tres siguientes.

c) Las ganancias y pérdidas patrimoniales se imputarán al período impositivo en que tenga lugar la alteración patrimonial.

2\. Reglas especiales.

a) Cuando no se hubiera satisfecho la totalidad o parte de una renta, por encontrarse pendiente de resolución judicial la determinación del derecho a su percepción o su cuantía, los importes no satisfechos se imputarán al período impositivo en que aquélla adquiera firmeza.

b) Cuando por circunstancias justificadas no imputables al contribuyente, los rendimientos derivados del trabajo se perciban en períodos impositivos distintos a aquéllos en que fueron exigibles, se imputarán a éstos, practicándose, en su caso, autoliquidación complementaria, sin sanción ni intereses de demora ni recargo alguno. Cuando concurran las circunstancias previstas en el párrafo a) anterior, los rendimientos se considerarán exigibles en el período impositivo en que la resolución judicial adquiera firmeza.

La autoliquidación se presentará en el plazo que media entre la fecha en que se perciban y el final del inmediato siguiente plazo de declaraciones por el impuesto.

c) Las ganancias patrimoniales derivadas de ayudas públicas se imputarán al período impositivo en que tenga lugar su cobro, sin perjuicio de las opciones previstas en las letras g), i), j) y l) de este apartado.

d) En el caso de operaciones a plazos o con precio aplazado, el contribuyente podrá optar por imputar proporcionalmente las rentas obtenidas en tales operaciones, a medida que se hagan exigibles los cobros correspondientes. Se considerarán operaciones a plazos o con precio aplazado aquellas cuyo precio se perciba, total o parcialmente, mediante pagos sucesivos, siempre que el período transcurrido entre la entrega o la puesta a disposición y el vencimiento del último plazo sea superior al año.

3\. En el supuesto de que el contribuyente pierda su condición por cambio de residencia, todas las rentas pendientes de imputación deberán integrarse en la base imponible correspondiente al último período impositivo que deba declararse por este impuesto, en las condiciones que se fijen reglamentariamente, practicándose, en su caso, autoliquidación complementaria, sin sanción ni intereses de demora ni recargo alguno.

Cuando el traslado de residencia se produzca a otro Estado miembro de la Unión Europea, el contribuyente podrá optar por imputar las rentas pendientes conforme a lo dispuesto en el párrafo anterior, o por presentar a medida en que se vayan obteniendo cada una de las rentas pendientes de imputación, una autoliquidación complementaria sin sanción, ni intereses de demora ni recargo alguno, correspondiente al último período que deba declararse por este Impuesto. La autoliquidación se presentará en el plazo de declaración del período impositivo en el que hubiera correspondido imputar dichas rentas en caso de no haberse producido la pérdida de la condición de contribuyente.

4\. En el caso de fallecimiento del contribuyente todas las rentas pendientes de imputación deberán integrarse en la base imponible del último período impositivo que deba declararse.

```catala-metadata
declaration scope TemporalImputation2025:
  input tax_year content integer
  input deceased_on content optional of date
  input employment_or_capital_income_due_date content date
  input is_capital_gain_or_loss content boolean
  input capital_gain_alteration_date content date
  input judicial_resolution_pending content boolean
  input judicial_resolution_final_date content date
  input public_aid_capital_gain content boolean
  input public_aid_collection_date content date
  input received_in_later_tax_period content boolean
  input loses_contributor_status content boolean
  input delivery_date content date
  input last_installment_due_date content date
  internal has_deceased content boolean
  output period scope Fiscal_types.TaxPeriod
  output imputation_date content date
  output imputed_tax_year content integer
  output imputation_within_tax_period content boolean
  output installment_price_deferral_exceeds_one_year content boolean
  output complementary_self_assessment_required content boolean
  output pending_income_imputed_to_final_period content boolean
```

```catala
scope TemporalImputation2025:
  # Devengo y período se consumen de Fiscal_types.TaxPeriod, no se redeclaran.
  definition period.tax_year equals tax_year
  definition period.deceased_on equals deceased_on

  definition has_deceased equals
    match deceased_on with pattern
    -- Absent: false
    -- Present content death_date: true

  # Art. 14.1.a): período en que la renta es exigible.
  label article_14_1_a_due_date_rule
  definition imputation_date equals employment_or_capital_income_due_date

  # Art. 14.1.c): período de la alteración patrimonial.
  label article_14_1_c_asset_alteration_rule
  exception article_14_1_a_due_date_rule
  definition imputation_date
  under condition is_capital_gain_or_loss
  consequence equals capital_gain_alteration_date

  # Art. 14.2.a): período en que la resolución judicial adquiere firmeza.
  label article_14_2_a_judicial_resolution_rule
  exception article_14_1_c_asset_alteration_rule
  definition imputation_date
  under condition judicial_resolution_pending
  consequence equals judicial_resolution_final_date

  # Art. 14.2.c): período del cobro de la ayuda pública.
  label article_14_2_c_public_aid_rule
  exception article_14_2_a_judicial_resolution_rule
  definition imputation_date
  under condition public_aid_capital_gain
  consequence equals public_aid_collection_date

  definition imputed_tax_year equals Date.get_year of imputation_date

  # Art. 14.2.d): precio en pagos sucesivos y más de un año entre la entrega y el
  # vencimiento del último plazo.
  definition installment_price_deferral_exceeds_one_year equals
    last_installment_due_date > (Date.add_round_down of delivery_date, 1 year)

  # Art. 14.2.b): autoliquidación complementaria por percepción posterior.
  definition complementary_self_assessment_required equals
    received_in_later_tax_period

  # Arts. 14.3 y 14.4: rentas pendientes de imputación al último período.
  definition pending_income_imputed_to_final_period equals
    loses_contributor_status or has_deceased

  definition imputation_within_tax_period equals
    imputation_date >= period.period_start and
      imputation_date <= period.period_end
```
