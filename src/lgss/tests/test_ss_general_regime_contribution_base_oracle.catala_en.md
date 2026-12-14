> Using Ss_general_regime_contribution_base

# Tests (Oracle) — W4-SS-01 Base de cotización del Régimen General: remuneraciones computables, exclusiones y topes

Oracle ciego del ticket `W4-SS-01` (arts. 147 y 148 LGSS, con el art. 19.2 por remisión del
art. 148.3). Los valores esperados de este fichero están deducidos a mano del texto fijado, con la
aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del módulo
(`AGENTS.md` §5.2). Si un caso falla, el hallazgo es que el módulo o la spec están mal: se escala con
el cierre JSON, no se ajusta el caso.

Texto fijado: `sources/lgss_8_2015/2026/BOE-A-2015-11724.md` (BOE-A-2015-11724, commit
0ad8e3af910bb20bcf78c74380661288b1ebd12b) para los arts. 147, 148 y 19.2. La interfaz que se prueba
es la `catala-metadata` congelada en `docs/wave4_backlog/cotizaciones.json`, con huella
`5ac85c2e32155ba5e413e704b2821a0b3d96c118603c89af86dd8ed2f1ceec1d`.

Convenciones que fijan los valores esperados:

- **El tope máximo es un parámetro del llamador** (ADR 016 §1): el art. 148.1 lo remite a la Ley de
  Presupuestos Generales del Estado de cada año, que no está en `sources/`. Los casos lo fijan en
  **`$4,909.50`** y lo prueban en `u - $0.01`, `u` y `u + $0.01`. Ese importe se usa como vector de
  prueba, no como derecho aplicable.
- **El tope mínimo tiene dos ramas** (ADR 016 §4): con cuantía de la LPGE (`Present content x`) se
  aplica esa cuantía, y sin ella (`Absent`) la fórmula del art. 19.2, salario mínimo incrementado en
  un sexto, es decir `SMI × 7 / 6`. El factor se calcula en `decimal` y se convierte a céntimos una
  sola vez (ADR 003 §3.d).
- **El prorrateo del art. 147.1, párrafo segundo, divide por el literal 12** («los doce meses del
  año»): no recibe divisor del llamador y no se blinda (ADR 016 §6). Se suma primero y se divide
  después, con un único redondeo al céntimo alejándose de cero.
- **Suelo `$0` en toda deducción y en cada sumando por separado** (ADR 003 §4.1): un importe negativo
  aportado como concepto excluido cuenta `$0.00` y no incrementa la base.
- **La base de cotización no es única**: las horas extraordinarias salen de
  `monthly_computable_remuneration` por el art. 147.2.e) y se publican en `overtime_remuneration`
  para la cotización de AT y EP (ADR 016 §5). Un caso espera las dos magnitudes a la vez.
- **Los booleanos de tope se afirman solo donde el BOE decide**: en el importe exacto del tope
  (`u`) el resultado no cambia, así que el caso afirma el importe y no el booleano; el booleano se
  afirma en los tramos estrictamente por debajo y por encima, donde el tope sí modifica la base.

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 147 LGSS — `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:2531-2566`

```text
###### Artículo 147. Base de cotización.

1\. La base de cotización para todas las contingencias y situaciones amparadas por la acción protectora del Régimen General, incluidas las de accidente de trabajo y enfermedad profesional, estará constituida por la remuneración total, cualquiera que sea su forma o denominación, tanto en metálico como en especie, que con carácter mensual tenga derecho a percibir el trabajador o asimilado, o la que efectivamente perciba de ser esta superior, por razón del trabajo que realice por cuenta ajena.

Las percepciones de vencimiento superior al mensual se prorratearán a lo largo de los doce meses del año.

Las percepciones correspondientes a vacaciones anuales devengadas y no disfrutadas y que sean retribuidas a la finalización de la relación laboral serán objeto de liquidación y cotización complementaria a la del mes de la extinción del contrato. La liquidación y cotización complementaria comprenderán los días de duración de las vacaciones, aun cuando alcancen también el siguiente mes natural o se inicie una nueva relación laboral durante los mismos, sin prorrateo alguno y con aplicación, en su caso, del tope máximo de cotización correspondiente al mes o meses que resulten afectados.

No obstante lo establecido en el párrafo anterior, serán aplicables las normas generales de cotización en los términos que reglamentariamente se determinen cuando, mediante ley o en ejecución de la misma, se establezca que la remuneración del trabajador debe incluir, conjuntamente con el salario, la parte proporcional correspondiente a las vacaciones devengadas.

2\. Únicamente no se computarán en la base de cotización los siguientes conceptos:

a) Las asignaciones para gastos de locomoción del trabajador que se desplace fuera de su centro habitual de trabajo para realizar el mismo en lugar distinto, cuando utilice medios de transporte público, siempre que el importe de dichos gastos se justifique mediante factura o documento equivalente.

b) Las asignaciones para gastos de locomoción del trabajador que se desplace fuera de su centro habitual de trabajo para realizar el mismo en lugar distinto, no comprendidos en el apartado anterior, así como para gastos normales de manutención y estancia generados en municipio distinto del lugar del trabajo habitual del perceptor y del que constituya su residencia, en la cuantía y con el alcance previstos en la normativa estatal reguladora del Impuesto sobre la Renta de la Personas Físicas.

c) Las indemnizaciones por fallecimiento y las correspondientes a traslados, suspensiones y despidos.

Las indemnizaciones por fallecimiento y las correspondientes a traslados y suspensiones estarán exentas de cotización hasta la cuantía máxima prevista en norma sectorial o convenio colectivo aplicable.

Las indemnizaciones por despido o cese del trabajador estarán exentas en la cuantía establecida con carácter obligatorio en el texto refundido de la Ley del Estatuto de los Trabajadores, en su normativa de desarrollo o, en su caso, en la normativa reguladora de la ejecución de sentencias, sin que pueda considerarse como tal la establecida en virtud de convenio, pacto o contrato.

Cuando se extinga el contrato de trabajo con anterioridad al acto de conciliación, estarán exentas las indemnizaciones por despido que no excedan de la que hubiera correspondido en el caso de que este hubiera sido declarado improcedente, y no se trate de extinciones de mutuo acuerdo en el marco de planes o sistemas colectivos de bajas incentivadas.

Sin perjuicio de lo dispuesto en los párrafos anteriores, en los supuestos de despido o cese como consecuencia de despidos colectivos, tramitados de conformidad con lo dispuesto en el artículo 51 del texto refundido de la Ley del Estatuto de los Trabajadores, o producidos por las causas previstas en el artículo 52.c) del citado texto refundido, siempre que en ambos casos se deban a causas económicas, técnicas, organizativas, de producción o por fuerza mayor, quedará exenta la parte de indemnización percibida que no supere los límites establecidos con carácter obligatorio en el mencionado Estatuto para el despido improcedente.

d) Las prestaciones de la Seguridad Social, las mejoras de las prestaciones por incapacidad temporal concedidas por las empresas y las asignaciones destinadas por estas para satisfacer gastos de estudios dirigidos a la actualización, capacitación o reciclaje del personal a su servicio, cuando tales estudios vengan exigidos por el desarrollo de sus actividades o las características de los puestos de trabajo.

e) Las horas extraordinarias, salvo para la cotización por accidentes de trabajo y enfermedades profesionales de la Seguridad Social.

3\. Los empresarios deberán comunicar a la Tesorería General de la Seguridad Social en cada período de liquidación el importe de todos los conceptos retributivos abonados a sus trabajadores, con independencia de su inclusión o no en la base de cotización a la Seguridad Social y aunque resulten de aplicación bases únicas.

Las contribuciones empresariales satisfechas a los planes de pensiones, en su modalidad de sistema de empleo, en el marco del texto refundido de la Ley de Regulación de Planes y Fondos de Pensiones, aprobada por el Real Decreto Legislativo 1/2002, de 29 de noviembre, y a instrumentos de modalidad de empleo propios establecidos por la legislación de las Comunidades Autónomas con competencia exclusiva en materia de mutualidades no integradas en la Seguridad Social se deberán comunicar, respecto de cada trabajador, código de cuenta de cotización y período de liquidación a la Tesorería General de la Seguridad Social antes de solicitarse el cálculo de la liquidación de cuotas correspondiente.

4\. No obstante lo dispuesto en el apartado 2.e), el Ministerio de Empleo y Seguridad Social podrá establecer el cómputo de las horas extraordinarias, ya sea con carácter general, ya sea por sectores laborales en los que la prolongación de la jornada sea característica de su actividad.
```

### Artículo 148 LGSS — `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:2569-2577`

```text
###### Artículo 148. Topes máximo y mínimo de la base de cotización.

1\. El tope máximo de la base de cotización, único para todas las actividades, categorías profesionales y contingencias incluidas en este Régimen, será el establecido, para cada año, en la correspondiente Ley de Presupuestos Generales del Estado.

2\. El tope máximo de la base de cotización así establecido será aplicable igualmente en los casos de pluriempleo. A los efectos de esta ley se entenderá por pluriempleo la situación de quien trabaje en dos o más empresas distintas, en actividades que den lugar a su inclusión en el campo de aplicación de este Régimen General.

3\. La base de cotización tendrá como tope mínimo la cuantía establecida en el artículo 19.2.

4\. El Ministerio de Empleo y Seguridad Social adecuará, en función de los días y horas trabajados, los topes mínimos y las bases mínimas fijados para cada grupo de categorías profesionales, en relación con los supuestos en que, por disposición legal, se establezca expresamente la cotización por días o por horas.
```

### Artículo 19.2 LGSS (por remisión del art. 148.3) — `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:375`

```text
2\. Las bases de cotización a la Seguridad Social, en cada uno de sus regímenes, tendrán como tope máximo las cuantías fijadas para cada año por la correspondiente Ley de Presupuestos Generales del Estado y como tope mínimo las cuantías del salario mínimo interprofesional vigente en cada momento, incrementadas en un sexto, salvo disposición expresa en contrario.
```

## 2. `SsGeneralRegimeComputableRemuneration` — art. 147.1 y 147.2

Art. 147.1, párrafo primero: la base es la remuneración mensual a la que el trabajador «tenga
derecho a percibir ... o la que efectivamente perciba de ser esta superior», es decir el mayor de los
dos importes. Párrafo segundo: las percepciones de vencimiento superior al mensual se prorratean a lo
largo de los doce meses. Art. 147.2: solo los cinco conceptos de las letras a) a e) no se computan,
con las horas extraordinarias separadas para la cotización de AT y EP.

```catala
#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Monthly_Only:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Monthly_Only:
  # Sin percepciones no mensuales y sin conceptos excluidos no hay nada que restar ni que
  # prorratear: la remuneración mensual computable es la íntegra.
  definition result.entitled_monthly_remuneration equals $2,000.00
  definition result.actually_received_monthly_remuneration equals $2,000.00
  definition result.non_monthly_remunerations equals []
  definition result.excluded_remunerations equals []
  assertion result.monthly_computable_remuneration = $2,000.00
  assertion result.overtime_remuneration = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Actually_Received_Higher:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Actually_Received_Higher:
  # «o la que efectivamente perciba de ser esta superior»: 2.250 > 2.000, manda lo percibido.
  definition result.entitled_monthly_remuneration equals $2,000.00
  definition result.actually_received_monthly_remuneration equals $2,250.00
  definition result.non_monthly_remunerations equals []
  definition result.excluded_remunerations equals []
  assertion result.monthly_computable_remuneration = $2,250.00
  assertion result.overtime_remuneration = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Entitled_Higher:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Entitled_Higher:
  # Percibir menos de lo debido no rebaja la base: 2.000 > 1.800, manda el derecho.
  definition result.entitled_monthly_remuneration equals $2,000.00
  definition result.actually_received_monthly_remuneration equals $1,800.00
  definition result.non_monthly_remunerations equals []
  definition result.excluded_remunerations equals []
  assertion result.monthly_computable_remuneration = $2,000.00
  assertion result.overtime_remuneration = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Entitled_Equals_Received:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Entitled_Equals_Received:
  # Frontera $0 de la remuneración: con cero de derecho y cero percibido la base es $0.00.
  definition result.entitled_monthly_remuneration equals $0.00
  definition result.actually_received_monthly_remuneration equals $0.00
  definition result.non_monthly_remunerations equals []
  definition result.excluded_remunerations equals []
  assertion result.monthly_computable_remuneration = $0.00
  assertion result.overtime_remuneration = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_One_Cent:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_One_Cent:
  # Frontera $0.01: un solo céntimo de derecho y cero percibido deja la base en $0.01.
  definition result.entitled_monthly_remuneration equals $0.01
  definition result.actually_received_monthly_remuneration equals $0.00
  definition result.non_monthly_remunerations equals []
  definition result.excluded_remunerations equals []
  assertion result.monthly_computable_remuneration = $0.01
  assertion result.overtime_remuneration = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Prorated_Singleton_List:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Prorated_Singleton_List:
  # Art. 147.1, párrafo segundo: una paga anual de 12.000 entre los doce meses del año son
  # 12.000 / 12 = 1.000,00 al mes. 1.800 + 1.000 = 2.800,00.
  definition result.entitled_monthly_remuneration equals $1,800.00
  definition result.actually_received_monthly_remuneration equals $1,800.00
  definition result.non_monthly_remunerations equals [$12,000.00]
  definition result.excluded_remunerations equals []
  assertion result.monthly_computable_remuneration = $2,800.00
  assertion result.overtime_remuneration = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Prorated_Two_Perceptions:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Prorated_Two_Perceptions:
  # Dos pagas de 6.000: se suman y se dividen por los doce meses del año, (6.000 + 6.000) / 12 =
  # 1.000,00. 1.800 + 1.000 = 2.800,00.
  definition result.entitled_monthly_remuneration equals $1,800.00
  definition result.actually_received_monthly_remuneration equals $1,800.00
  definition result.non_monthly_remunerations equals [$6,000.00; $6,000.00]
  definition result.excluded_remunerations equals []
  assertion result.monthly_computable_remuneration = $2,800.00
  assertion result.overtime_remuneration = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Prorated_Rounding_Up:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Prorated_Rounding_Up:
  # Dos percepciones de 1,00: (1,00 + 1,00) / 12 = 0,16666... -> $0.17 al céntimo más próximo
  # (redondeo único de ADR 003 §3.d). Prorratear cada percepción por separado daría
  # 0,08 + 0,08 = 0,16 y perdería un céntimo: el precepto manda prorratear «las percepciones».
  definition result.entitled_monthly_remuneration equals $0.00
  definition result.actually_received_monthly_remuneration equals $0.00
  definition result.non_monthly_remunerations equals [$1.00; $1.00]
  definition result.excluded_remunerations equals []
  assertion result.monthly_computable_remuneration = $0.17
  assertion result.overtime_remuneration = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Prorated_Rounding_Down:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Prorated_Rounding_Down:
  # Una percepción de 1,00 entre doce meses: 1,00 / 12 = 0,08333... -> $0.08.
  definition result.entitled_monthly_remuneration equals $0.00
  definition result.actually_received_monthly_remuneration equals $0.00
  definition result.non_monthly_remunerations equals [$1.00]
  definition result.excluded_remunerations equals []
  assertion result.monthly_computable_remuneration = $0.08
  assertion result.overtime_remuneration = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Letter_B_C_And_D:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Letter_B_C_And_D:
  # Art. 147.2.b), c) y d): manutención y estancia 200, indemnización por traslado 100 y
  # prestaciones de la Seguridad Social 50. Suma de exclusiones 350: 2.000 - 350 = 1.650,00.
  definition result.entitled_monthly_remuneration equals $2,000.00
  definition result.actually_received_monthly_remuneration equals $2,000.00
  definition result.non_monthly_remunerations equals []
  definition result.excluded_remunerations equals [
    Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $200.00 -- exclusion_reason: TravelAndSubsistenceAllowances };
    Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $100.00 -- exclusion_reason: DeathTransferSuspensionAndDismissalCompensations };
    Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $50.00 -- exclusion_reason: SocialSecurityBenefitsAndTrainingAllowances }
  ]
  assertion result.monthly_computable_remuneration = $1,650.00
  assertion result.overtime_remuneration = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Overtime_Separated:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Overtime_Separated:
  # Art. 147.2.e): las horas extraordinarias no se computan en la base general, pero se publican
  # aparte para la cotización de AT y EP (ADR 016 §5). 2.000 - 250 = 1.750,00 y 250,00 aparte.
  definition result.entitled_monthly_remuneration equals $2,000.00
  definition result.actually_received_monthly_remuneration equals $2,000.00
  definition result.non_monthly_remunerations equals []
  definition result.excluded_remunerations equals [
    Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $250.00 -- exclusion_reason: Overtime }
  ]
  assertion result.monthly_computable_remuneration = $1,750.00
  assertion result.overtime_remuneration = $250.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_All_Five_Letters:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_All_Five_Letters:
  # Las cinco letras a la vez. Remuneración 2.100 (lo percibido supera lo debido) más una paga
  # anual de 3.600 prorrateada a 300: 2.400. Exclusiones a) 120 + b) 180 + c) 300 + d) 60 + e) 240
  # = 900. 2.400 - 900 = 1.500,00, y las horas extraordinarias 240,00 aparte.
  definition result.entitled_monthly_remuneration equals $2,000.00
  definition result.actually_received_monthly_remuneration equals $2,100.00
  definition result.non_monthly_remunerations equals [$3,600.00]
  definition result.excluded_remunerations equals [
    Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $120.00 -- exclusion_reason: TravelExpensesWithPublicTransport };
    Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $180.00 -- exclusion_reason: TravelAndSubsistenceAllowances };
    Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $300.00 -- exclusion_reason: DeathTransferSuspensionAndDismissalCompensations };
    Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $60.00 -- exclusion_reason: SocialSecurityBenefitsAndTrainingAllowances };
    Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $240.00 -- exclusion_reason: Overtime }
  ]
  assertion result.monthly_computable_remuneration = $1,500.00
  assertion result.overtime_remuneration = $240.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Exclusions_Floor_At_Zero:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Exclusions_Floor_At_Zero:
  # Las exclusiones no pueden dejar la base negativa (ADR 003 §4.1): 1.000 - 1.500 = -500 -> $0.00.
  # Las horas extraordinarias se publican íntegras aunque no quepan en la remuneración.
  definition result.entitled_monthly_remuneration equals $1,000.00
  definition result.actually_received_monthly_remuneration equals $1,000.00
  definition result.non_monthly_remunerations equals []
  definition result.excluded_remunerations equals [
    Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $1,500.00 -- exclusion_reason: Overtime }
  ]
  assertion result.monthly_computable_remuneration = $0.00
  assertion result.overtime_remuneration = $1,500.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Negative_Exclusion_Summand_Floor:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeComputableRemuneration

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Computable_Negative_Exclusion_Summand_Floor:
  # Importe negativo literal (clase negative_money): una corrección de -50,00 aportada como gasto
  # de locomoción cuenta $0.00 por el suelo en cada sumando (ADR 003 §4.1), no -50,00. La base es
  # 2.000 - (0 + 200) = 1.800,00 y no 2.000 - (200 - 50) = 1.850,00.
  definition result.entitled_monthly_remuneration equals $2,000.00
  definition result.actually_received_monthly_remuneration equals $2,000.00
  definition result.non_monthly_remunerations equals []
  definition result.excluded_remunerations equals [
    Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: -$50.00 -- exclusion_reason: TravelExpensesWithPublicTransport };
    Ss_general_regime_contribution_base.SsExcludedRemuneration { -- amount: $200.00 -- exclusion_reason: TravelAndSubsistenceAllowances }
  ]
  assertion result.monthly_computable_remuneration = $1,800.00
  assertion result.overtime_remuneration = $0.00
```

## 3. `SsGeneralRegimeMinimumContributionBase` — art. 148.3 con art. 19.2

Art. 148.3 remite el tope mínimo al art. 19.2, que lo fija en las cuantías del salario mínimo
interprofesional «incrementadas en un sexto, salvo disposición expresa en contrario». La rama se
decide por la presencia o ausencia de la cuantía de la LPGE (ADR 016 §4), no por comparación de
importes: un caso aporta una cuantía de la LPGE inferior a la fórmula y aun así prevalece.

```catala
#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Formula_Absent_Budget_Law:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Formula_Absent_Budget_Law:
  # Sin disposición expresa en contrario rige el art. 19.2: 1.323,00 x 7 / 6 = 9.261,00 / 6 =
  # 1.543,50 exactos.
  definition result.minimum_interprofessional_wage equals $1,323.00
  definition result.minimum_base_fixed_by_the_budget_law equals Absent
  assertion result.minimum_contribution_base = $1,543.50
  assertion result.budget_law_minimum_base_applies = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Budget_Law_Above_Formula:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Budget_Law_Above_Formula:
  # La cuantía de la LPGE (1.600,00) sustituye a la fórmula aunque sea mayor: la salvedad del
  # art. 19.2 no elige el importe más alto, sino que excluye la fórmula.
  definition result.minimum_interprofessional_wage equals $1,323.00
  definition result.minimum_base_fixed_by_the_budget_law equals Present content $1,600.00
  assertion result.minimum_contribution_base = $1,600.00
  assertion result.budget_law_minimum_base_applies = true

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Budget_Law_Below_Formula:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Budget_Law_Below_Formula:
  # Y aunque sea menor: 1.500,00 de la LPGE frente a 1.543,50 de la fórmula; manda la LPGE.
  definition result.minimum_interprofessional_wage equals $1,323.00
  definition result.minimum_base_fixed_by_the_budget_law equals Present content $1,500.00
  assertion result.minimum_contribution_base = $1,500.00
  assertion result.budget_law_minimum_base_applies = true

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Budget_Law_Equals_Formula:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Budget_Law_Equals_Formula:
  # La rama la decide la presencia del dato, no el importe: con la cuantía de la LPGE igual a la
  # fórmula (1.543,50) el resultado coincide y la bandera sigue siendo la de la LPGE.
  definition result.minimum_interprofessional_wage equals $1,323.00
  definition result.minimum_base_fixed_by_the_budget_law equals Present content $1,543.50
  assertion result.minimum_contribution_base = $1,543.50
  assertion result.budget_law_minimum_base_applies = true

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Sixth_Boundary_Below:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Sixth_Boundary_Below:
  # Frontera del sexto en u = $1,323.00, un céntimo por debajo:
  # 1.322,99 x 7 = 9.260,93; / 6 = 1.543,488333... -> $1,543.49.
  definition result.minimum_interprofessional_wage equals $1,322.99
  definition result.minimum_base_fixed_by_the_budget_law equals Absent
  assertion result.minimum_contribution_base = $1,543.49
  assertion result.budget_law_minimum_base_applies = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Sixth_Boundary_Above:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Sixth_Boundary_Above:
  # Frontera del sexto en u = $1,323.00, un céntimo por encima:
  # 1.323,01 x 7 = 9.261,07; / 6 = 1.543,511666... -> $1,543.51.
  definition result.minimum_interprofessional_wage equals $1,323.01
  definition result.minimum_base_fixed_by_the_budget_law equals Absent
  assertion result.minimum_contribution_base = $1,543.51
  assertion result.budget_law_minimum_base_applies = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Sixth_Rounding_Up:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Sixth_Rounding_Up:
  # Un sexto de 1.000,00: 1.000 x 7 / 6 = 1.166,666... -> $1,166.67 (un solo redondeo).
  definition result.minimum_interprofessional_wage equals $1,000.00
  definition result.minimum_base_fixed_by_the_budget_law equals Absent
  assertion result.minimum_contribution_base = $1,166.67
  assertion result.budget_law_minimum_base_applies = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Sixth_Exact:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Sixth_Exact:
  # Un sexto de 1.200,00 es exacto: 1.200 x 7 / 6 = 1.400,00, sin céntimos que redondear.
  definition result.minimum_interprofessional_wage equals $1,200.00
  definition result.minimum_base_fixed_by_the_budget_law equals Absent
  assertion result.minimum_contribution_base = $1,400.00
  assertion result.budget_law_minimum_base_applies = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Zero_Wage:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Zero_Wage:
  # Frontera $0: un salario de 0,00 incrementado en un sexto sigue siendo 0,00.
  definition result.minimum_interprofessional_wage equals $0.00
  definition result.minimum_base_fixed_by_the_budget_law equals Absent
  assertion result.minimum_contribution_base = $0.00
  assertion result.budget_law_minimum_base_applies = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_One_Cent_Wage:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_One_Cent_Wage:
  # Frontera $0.01: 0,01 x 7 = 0,07; / 6 = 0,011666... -> $0.01.
  definition result.minimum_interprofessional_wage equals $0.01
  definition result.minimum_base_fixed_by_the_budget_law equals Absent
  assertion result.minimum_contribution_base = $0.01
  assertion result.budget_law_minimum_base_applies = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Budget_Law_One_Cent:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeMinimumContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Minimum_Budget_Law_One_Cent:
  # La cuantía de la LPGE se aplica tal cual, también cuando es un solo céntimo.
  definition result.minimum_interprofessional_wage equals $1,323.00
  definition result.minimum_base_fixed_by_the_budget_law equals Present content $0.01
  assertion result.minimum_contribution_base = $0.01
  assertion result.budget_law_minimum_base_applies = true
```

## 4. `SsGeneralRegimeContributionBase` — art. 148.1, 148.2 y 148.3

Art. 148.3: la base tiene como tope mínimo la cuantía del art. 19.2. Art. 148.1: el tope máximo es
«único para todas las actividades, categorías profesionales y contingencias». Art. 148.2: ese mismo
tope se aplica «igualmente en los casos de pluriempleo». La base es la remuneración computable
elevada al tope mínimo y recortada al tope máximo. Los casos fijan el tope mínimo en `$1,543.50`
(fórmula del art. 19.2 para un salario de `$1,323.00`) y el máximo en `$4,909.50`, ambos parámetros
del llamador.

```catala
#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Within_Both_Caps:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Within_Both_Caps:
  # 1.543,50 < 2.000,00 < 4.909,50: no actúa ningún tope y la base es la remuneración.
  definition result.monthly_computable_remuneration equals $2,000.00
  definition result.minimum_contribution_base equals $1,543.50
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.contribution_base = $2,000.00
  assertion result.minimum_cap_applied = false
  assertion result.maximum_cap_applied = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Below_Minimum:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Below_Minimum:
  # Art. 148.3: 1.000,00 es menor que el tope mínimo 1.543,50 y la base sube al tope mínimo.
  definition result.monthly_computable_remuneration equals $1,000.00
  definition result.minimum_contribution_base equals $1,543.50
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.contribution_base = $1,543.50
  assertion result.minimum_cap_applied = true
  assertion result.maximum_cap_applied = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Minimum_Cap_Boundary_Below:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Minimum_Cap_Boundary_Below:
  # Frontera del tope mínimo en u = $1,543.50, un céntimo por debajo: el tope eleva la base.
  definition result.monthly_computable_remuneration equals $1,543.49
  definition result.minimum_contribution_base equals $1,543.50
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.contribution_base = $1,543.50
  assertion result.minimum_cap_applied = true
  assertion result.maximum_cap_applied = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Minimum_Cap_At_Boundary:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Minimum_Cap_At_Boundary:
  # Frontera del tope mínimo en u = $1,543.50: en el importe exacto la base es la misma con tope
  # o sin él, así que el caso afirma el importe y no la bandera.
  definition result.monthly_computable_remuneration equals $1,543.50
  definition result.minimum_contribution_base equals $1,543.50
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.contribution_base = $1,543.50

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Minimum_Cap_Boundary_Above:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Minimum_Cap_Boundary_Above:
  # Frontera del tope mínimo en u = $1,543.50, un céntimo por encima: ya no actúa.
  definition result.monthly_computable_remuneration equals $1,543.51
  definition result.minimum_contribution_base equals $1,543.50
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.contribution_base = $1,543.51
  assertion result.minimum_cap_applied = false
  assertion result.maximum_cap_applied = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Maximum_Cap_Boundary_Below:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Maximum_Cap_Boundary_Below:
  # Frontera del tope máximo en u = $4,909.50, un céntimo por debajo: la base pasa entera.
  definition result.monthly_computable_remuneration equals $4,909.49
  definition result.minimum_contribution_base equals $1,543.50
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.contribution_base = $4,909.49
  assertion result.minimum_cap_applied = false
  assertion result.maximum_cap_applied = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Maximum_Cap_At_Boundary:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Maximum_Cap_At_Boundary:
  # Frontera del tope máximo en u = $4,909.50: el importe es el mismo con tope o sin él.
  definition result.monthly_computable_remuneration equals $4,909.50
  definition result.minimum_contribution_base equals $1,543.50
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.contribution_base = $4,909.50

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Maximum_Cap_Boundary_Above:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Maximum_Cap_Boundary_Above:
  # Frontera del tope máximo en u = $4,909.50, un céntimo por encima: la base se recorta.
  definition result.monthly_computable_remuneration equals $4,909.51
  definition result.minimum_contribution_base equals $1,543.50
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.contribution_base = $4,909.50
  assertion result.minimum_cap_applied = false
  assertion result.maximum_cap_applied = true

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Pleiotropy_Top_Applies:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Pleiotropy_Top_Applies:
  # Art. 148.2: «será aplicable igualmente en los casos de pluriempleo». Base agregada de dos
  # empleos, 3.000,00 + 3.000,00 = 6.000,00, recortada al tope máximo único: 4.909,50.
  definition result.monthly_computable_remuneration equals $6,000.00
  definition result.minimum_contribution_base equals $1,543.50
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.contribution_base = $4,909.50
  assertion result.minimum_cap_applied = false
  assertion result.maximum_cap_applied = true

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Zero_Remuneration:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Zero_Remuneration:
  # Frontera $0 de la remuneración: sin remuneración computable la base es el tope mínimo.
  definition result.monthly_computable_remuneration equals $0.00
  definition result.minimum_contribution_base equals $1,543.50
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.contribution_base = $1,543.50
  assertion result.minimum_cap_applied = true
  assertion result.maximum_cap_applied = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_One_Cent_Remuneration:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_One_Cent_Remuneration:
  # Frontera $0.01 con el tope mínimo a cero: la base es el céntimo y no actúa ningún tope.
  definition result.monthly_computable_remuneration equals $0.01
  definition result.minimum_contribution_base equals $0.00
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.contribution_base = $0.01
  assertion result.minimum_cap_applied = false
  assertion result.maximum_cap_applied = false

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Zero_Caps_Zero_Base:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Zero_Caps_Zero_Base:
  # Frontera $0 por abajo: remuneración y tope mínimo a cero. La base es $0.00 y el caso no
  # afirma las banderas, porque en el empate el tope no cambia el resultado.
  definition result.monthly_computable_remuneration equals $0.00
  definition result.minimum_contribution_base equals $0.00
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.contribution_base = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Minimum_Equals_Maximum:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeContributionBase

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Base_Minimum_Equals_Maximum:
  # Los dos topes coinciden (1.543,50): la base queda en esa cuantía tanto por arriba como por
  # abajo de la remuneración computable.
  definition result.monthly_computable_remuneration equals $2,000.00
  definition result.minimum_contribution_base equals $1,543.50
  definition result.maximum_contribution_base equals $1,543.50
  assertion result.contribution_base = $1,543.50
  assertion result.maximum_cap_applied = true
```

## 5. `SsGeneralRegimeVacationSettlement` — art. 147.1, párrafos tercero y cuarto

Art. 147.1, párrafo tercero: las vacaciones devengadas y no disfrutadas retribuidas a la extinción
«serán objeto de liquidación y cotización complementaria», que comprende «los días de duración de las
vacaciones ... sin prorrateo alguno y con aplicación, en su caso, del tope máximo de cotización
correspondiente al mes o meses que resulten afectados». La liquidación es, por tanto, días por
retribución diaria, sin repartir entre meses, y con el tope máximo multiplicado por los meses
afectados. El tope máximo de cada mes se fija en `$4,909.50`, parámetro del llamador.

```catala
#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Below_Cap:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Below_Cap:
  # 15 días x 80,00 = 1.200,00, muy por debajo del tope de un mes (4.909,50): base 1.200,00.
  definition result.vacation_days equals 15
  definition result.daily_vacation_remuneration equals $80.00
  definition result.affected_months equals 1
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.complementary_settlement_base = $1,200.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Above_Cap_One_Month:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Above_Cap_One_Month:
  # 30 días x 200,00 = 6.000,00 frente al tope de un mes 4.909,50: la base se recorta al tope.
  definition result.vacation_days equals 30
  definition result.daily_vacation_remuneration equals $200.00
  definition result.affected_months equals 1
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.complementary_settlement_base = $4,909.50

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_No_Prorating_Two_Months:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_No_Prorating_Two_Months:
  # «sin prorrateo alguno»: 22 días x 100,00 = 2.200,00 se liquidan íntegros aunque los días
  # alcancen el mes siguiente; el tope de los dos meses afectados es 2 x 4.909,50 = 9.819,00 y no
  # recorta. Si el módulo prorratease la liquidación entre los dos meses daría 1.100,00.
  definition result.vacation_days equals 22
  definition result.daily_vacation_remuneration equals $100.00
  definition result.affected_months equals 2
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.complementary_settlement_base = $2,200.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Cap_At_Boundary:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Cap_At_Boundary:
  # La liquidación cae justo en el tope del mes: 10 días x 490,95 = 4.909,50 = tope de un mes.
  definition result.vacation_days equals 10
  definition result.daily_vacation_remuneration equals $490.95
  definition result.affected_months equals 1
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.complementary_settlement_base = $4,909.50

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Cap_Boundary_Below:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Cap_Boundary_Below:
  # Diez céntimos por debajo del tope: 10 días x 490,94 = 4.909,40; la liquidación pasa entera.
  # (Con días enteros y dos decimales de retribución diaria, diez céntimos es la malla más fina
  # por debajo del tope; el céntimo exacto no es alcanzable con estas dos entradas.)
  definition result.vacation_days equals 10
  definition result.daily_vacation_remuneration equals $490.94
  definition result.affected_months equals 1
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.complementary_settlement_base = $4,909.40

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Cap_Boundary_Above:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Cap_Boundary_Above:
  # Diez céntimos por encima del tope: 10 días x 490,96 = 4.909,60, recortados a 4.909,50.
  definition result.vacation_days equals 10
  definition result.daily_vacation_remuneration equals $490.96
  definition result.affected_months equals 1
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.complementary_settlement_base = $4,909.50

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Two_Months_Cap_At_Boundary:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Two_Months_Cap_At_Boundary:
  # El tope se multiplica por los meses afectados: 2 x 4.909,50 = 9.819,00. La liquidación
  # 90 días x 109,10 = 9.819,00 cae exactamente en él y no se recorta.
  definition result.vacation_days equals 90
  definition result.daily_vacation_remuneration equals $109.10
  definition result.affected_months equals 2
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.complementary_settlement_base = $9,819.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Two_Months_Cap_Above:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Two_Months_Cap_Above:
  # 90 días x 109,11 = 9.819,90 frente a 9.819,00 de tope de los dos meses: se recorta al tope
  # de los dos meses, no al de uno (4.909,50 sería un tope mal aplicado).
  definition result.vacation_days equals 90
  definition result.daily_vacation_remuneration equals $109.11
  definition result.affected_months equals 2
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.complementary_settlement_base = $9,819.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Zero_Days:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Zero_Days:
  # Frontera $0: sin días devengados no hay liquidación complementaria.
  definition result.vacation_days equals 0
  definition result.daily_vacation_remuneration equals $120.00
  definition result.affected_months equals 1
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.complementary_settlement_base = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Zero_Remuneration:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Zero_Remuneration:
  # Frontera $0: con retribución diaria nula la base es $0.00 sean cuales sean los días.
  definition result.vacation_days equals 15
  definition result.daily_vacation_remuneration equals $0.00
  definition result.affected_months equals 1
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.complementary_settlement_base = $0.00

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_One_Cent:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_One_Cent:
  # Frontera $0.01: un día a 0,01 deja una liquidación de $0.01.
  definition result.vacation_days equals 1
  definition result.daily_vacation_remuneration equals $0.01
  definition result.affected_months equals 1
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.complementary_settlement_base = $0.01

#[test]
declaration scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Negative_Daily_Remuneration:
  output result scope Ss_general_regime_contribution_base.SsGeneralRegimeVacationSettlement

scope Test_Oracle_Ss_General_Regime_Contribution_Base_Vacation_Negative_Daily_Remuneration:
  # Importe negativo literal (clase negative_money): una retribución diaria de -100,00 no puede
  # producir una liquidación negativa; el producto se acota en $0.00 (ADR 003 §4.1).
  definition result.vacation_days equals 10
  definition result.daily_vacation_remuneration equals -$100.00
  definition result.affected_months equals 1
  definition result.maximum_contribution_base equals $4,909.50
  assertion result.complementary_settlement_base = $0.00
```

## 6. Cobertura de fronteras y de clases de entrada

Todos los nombres de escenario de esta tabla llevan delante el prefijo
`Test_Oracle_Ss_General_Regime_Contribution_Base_`, que es el de este fichero y de ningún otro.

| Umbral del ticket | Dónde se prueba |
| :--- | :--- |
| `$0` | `Computable_Entitled_Equals_Received` y `Computable_One_Cent` ($0.00 y $0.01 de remuneración); `Minimum_Zero_Wage` y `Minimum_One_Cent_Wage` ($0.00 y $0.01 de salario, que dan $0.00 y $0.01 de tope mínimo); `Base_Zero_Remuneration` y `Base_One_Cent_Remuneration` ($0.00 y $0.01 de base frente al tope mínimo); `Base_Zero_Caps_Zero_Base` ($0.00 con los dos topes a cero); `Vacation_Zero_Days`, `Vacation_Zero_Remuneration` y `Vacation_One_Cent` |
| `12 meses` | `Computable_Prorated_Singleton_List` (12.000 / 12 = 1.000), `Computable_Prorated_Two_Perceptions` ((6.000 + 6.000) / 12 = 1.000), `Computable_Prorated_Rounding_Up` ((1,00 + 1,00) / 12 = 0,17) y `Computable_Prorated_Rounding_Down` (1,00 / 12 = 0,08); el caso `Computable_Monthly_Only` prueba que la percepción mensual no se prorratea |
| `un sexto` | `Minimum_Formula_Absent_Budget_Law` (1.543,50), `Minimum_Sixth_Boundary_Below` y `Minimum_Sixth_Boundary_Above` (salario en `u - $0.01` y `u + $0.01`, que dan 1.543,49 y 1.543,51), `Minimum_Sixth_Exact` (1.400,00) y `Minimum_Sixth_Rounding_Up` (1.166,67) |
| `tope máximo (parámetro del llamador)` | `Base_Maximum_Cap_Boundary_Below` / `Base_Maximum_Cap_At_Boundary` / `Base_Maximum_Cap_Boundary_Above` ($4,909.49, $4,909.50 y $4,909.51), `Base_Pleiotropy_Top_Applies` (pluriempleo, art. 148.2) y los cuatro casos `Vacation_Cap_*`, con el tope de uno y de dos meses |
| tope mínimo (art. 148.3) | `Base_Below_Minimum`, `Base_Minimum_Cap_Boundary_Below` / `Base_Minimum_Cap_At_Boundary` / `Base_Minimum_Cap_Boundary_Above` ($1,543.49, $1,543.50 y $1,543.51) y `Base_Minimum_Equals_Maximum` |
| el importe de la LPGE (rama de excepción del art. 19.2) | `Minimum_Budget_Law_Above_Formula` (1.600,00), `Minimum_Budget_Law_Below_Formula` (1.500,00), `Minimum_Budget_Law_Equals_Formula` (1.543,50) y `Minimum_Budget_Law_One_Cent` (0,01) |
| `negative_money` | `Computable_Negative_Exclusion_Summand_Floor` (-$50.00 en la lista de exclusiones) y `Vacation_Negative_Daily_Remuneration` (-$100.00 de retribución diaria) |
| `empty_and_singleton_list` | `Computable_Monthly_Only` y sus hermanos (`non_monthly_remunerations equals []` y `excluded_remunerations equals []`) frente a `Computable_Prorated_Singleton_List` (`[$12,000.00]`) y `Computable_Letter_B_C_And_D` (`excluded_remunerations` con tres elementos) |
