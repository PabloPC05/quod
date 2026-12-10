> Module Beckham_regime
> Using Fiscal_types
> Using Fiscal_math
> Using Differential_deductions

# Ley 35/2006 (LIRPF) — Artículo 93; Real Decreto 439/2007 (RIRPF) — Artículos 113 a 120. Régimen fiscal especial de los trabajadores desplazados

_El módulo formaliza el régimen especial del art. 93 LIRPF («Ley Beckham») y su desarrollo en los arts. 113 a 120 RIRPF en cuatro piezas: la opción y sus condiciones (`BeckhamEligibility`, art. 93.1 LIRPF y arts. 113.1, 113.2, 115 a 118 RIRPF), la extensión al cónyuge y a los hijos (`BeckhamFamilyMemberEligibility`, art. 93.3 LIRPF y arts. 113.3, 116.1.b) y 118.4 RIRPF), la deuda tributaria (`BeckhamTaxLiability`, art. 93.2 LIRPF y art. 114.1 y 114.2 RIRPF) y la retención sobre rendimientos del trabajo (`BeckhamEmploymentWithholding`, art. 93.2.f) LIRPF y art. 114.3 RIRPF)._

_Vigencia (`sources/README.md`): ni el art. 93 LIRPF ni los arts. 113 a 120 RIRPF figuran entre los preceptos con redacción de efectos 1 de enero de 2027 —esa lista alcanza a los arts. 24, 85 y 101 y a la disposición adicional 61.ª de la LIRPF y a los arts. 85, 109 y 110 y a la disposición transitoria 22.ª del RIRPF—, así que el texto copiado del fichero consolidado de `sources/lirpf_35_2006/2026/` es el vigente durante 2026. La última modificación del art. 93.2.e).2.º («Se modifica, con efectos desde el 1 de enero de 2025, el apartado 2.e).2º por la disposicion final 7.3 de la Ley 7/2024, de 20 de diciembre») ya está incorporada al cuerpo consolidado y sus efectos son anteriores al ejercicio._

_Redondeos: ninguna regla del BOE fija el redondeo de estas cuantías, de modo que rige el redondeo nativo de `money` de `src/core/fiscal_types.catala_en.md` §4 —cada producto y cada suma redondean a céntimos— con las consecuencias que describe `src/core/fiscal_math.catala_en.md` §4._

## 1. Tipos propios del módulo

_Ningún tipo de `Fiscal_types` describe el vínculo del familiar que puede optar ni el momento de su desplazamiento, y los dos hechos son alternativos en el texto: el art. 93.3 distingue cónyuge, hijos y progenitor sin vínculo matrimonial, y el art. 113.3 RIRPF distingue el desplazamiento anterior, simultáneo o posterior al del contribuyente principal. Se declaran como enumeraciones en vez de como estructuras porque los tres supuestos son excluyentes entre sí en cada contribuyente._

```catala-metadata
declaration enumeration BeckhamFamilyRelationship:
  -- Spouse
  -- Child
  -- ParentWithoutMarriageBond
```

```catala-metadata
declaration enumeration BeckhamDisplacementTiming:
  -- BeforeTaxpayer
  -- WithTaxpayer
  -- AfterTaxpayer
```

## 2. `BeckhamEligibility` — condiciones de la opción y duración del régimen

### 2.1. Artículo 93.1 LIRPF: condiciones de la opción

###### Artículo 93. Régimen fiscal especial aplicable a los trabajadores, profesionales, emprendedores e inversores desplazados a territorio español.

1\. Las personas físicas que adquieran su residencia fiscal en España como consecuencia de su desplazamiento a territorio español podrán optar por tributar por el Impuesto sobre la Renta de no Residentes, con las reglas especiales previstas en el apartado 2 de este artículo, manteniendo la condición de contribuyentes por el Impuesto sobre la Renta de las Personas Físicas, durante el período impositivo en que se efectúe el cambio de residencia y durante los cinco períodos impositivos siguientes, cuando, en los términos que se establezcan reglamentariamente, se cumplan las siguientes condiciones:

a) Que no hayan sido residentes en España durante los cinco períodos impositivos anteriores a aquél en el que se produzca su desplazamiento a territorio español.

b) Que el desplazamiento a territorio español se produzca, ya sea en el primer año de aplicación del régimen o en el año anterior, como consecuencia de alguna de las siguientes circunstancias:

1.º Como consecuencia de un contrato de trabajo, con excepción de la relación laboral especial de los deportistas profesionales regulada por el Real Decreto 1006/1985, de 26 de junio, por el que se regula la relación laboral especial de los deportistas profesionales.

Se entenderá cumplida esta condición cuando se inicie una relación laboral, ordinaria o especial distinta de la anteriormente indicada, o estatutaria con un empleador en España. Igualmente, se entenderá cumplida esta condición cuando el desplazamiento sea ordenado por el empleador y exista una carta de desplazamiento de este o cuando, sin ser ordenado por el empleador, la actividad laboral se preste a distancia, mediante el uso exclusivo de medios y sistemas informáticos, telemáticos y de telecomunicación. En particular, se entenderá cumplida esta circunstancia en el caso de trabajadores por cuenta ajena que cuenten con el visado para teletrabajo de carácter internacional previsto en la Ley 14/2013, de 27 de septiembre, de apoyo a los emprendedores y su internacionalización.

2.º Como consecuencia de la adquisición de la condición de administrador de una entidad. En caso de que la entidad tenga la consideración de entidad patrimonial en los términos previstos en el artículo 5, apartado 2, de la Ley del Impuesto sobre Sociedades, el administrador no podrá tener una participación en dicha entidad que determine su consideración como entidad vinculada en los términos previstos en el artículo 18 de la Ley 27/2014, de 27 de noviembre, del Impuesto sobre Sociedades.

3.º Como consecuencia de la realización en España de una actividad económica calificada como actividad emprendedora, de acuerdo con el procedimiento descrito en el artículo 70 de la Ley 14/2013, de 27 de septiembre, en los términos establecidos reglamentariamente.

4.º Como consecuencia de la realización en España de una actividad económica por parte de un profesional altamente cualificado que preste servicios a empresas emergentes en el sentido del artículo 3 de la Ley 28/2022, de 21 de diciembre, de fomento del ecosistema de empresas emergentes, o que lleve a cabo actividades de formación, investigación, desarrollo e innovación, percibiendo por ello una remuneración que represente en conjunto más del 40 % de la totalidad de los rendimientos empresariales, profesionales y del trabajo personal. Reglamentariamente se determinará la forma de acreditar la condición de profesional altamente cualificado, así como la determinación de los requisitos para calificar las actividades como de formación, investigación, desarrollo e innovación.

c) Que no obtenga rentas que se calificarían como obtenidas mediante un establecimiento permanente situado en territorio español, salvo en el supuesto previsto en la letra b).3.º y 4.º de este apartado.

_Los dos párrafos finales del apartado 1 (sujeción por obligación real en el Impuesto sobre el Patrimonio y habilitación al Ministerio para fijar el procedimiento de la opción) no contienen un cómputo y quedan fuera del alcance del módulo (§6)._

### 2.2. Artículos 113.1 y 113.2 RIRPF: condiciones reglamentarias y calificación de las actividades

###### Artículo 113. Ámbito de aplicación.

1\. Las personas físicas que adquieran su residencia fiscal en España como consecuencia de su desplazamiento a territorio español podrán optar por tributar por el Impuesto sobre la Renta de no Residentes, manteniendo la condición de contribuyentes por el Impuesto sobre la Renta de las Personas Físicas, cuando cumplan las condiciones previstas en el apartado 1 del artículo 93 de la Ley del Impuesto.

2\. A efectos de lo dispuesto en el artículo 93.1.b).3.º de la Ley del Impuesto, se calificará como actividad emprendedora aquella que sea innovadora y/o tenga especial interés económico para España y a tal efecto cuente con un informe favorable emitido por la Empresa Nacional de Innovación, SME (ENISA), en los términos establecidos en el artículo 70 de la Ley 14/2013, de 27 de septiembre, de apoyo a los emprendedores y su internacionalización, siendo necesario disponer de la autorización de residencia para actividad empresarial prevista en el artículo 69 de la Ley 14/2013, con carácter previo a su desplazamiento a territorio español. En el caso de ciudadanos de la Unión Europea y en el de aquellos extranjeros a los que les sea de aplicación el derecho de la Unión Europea por ser beneficiarios de los derechos de libre circulación y residencia deberán disponer de un informe favorable emitido por la Empresa Nacional de Innovación, SME (ENISA), calificando tal actividad como emprendedora, el cual será solicitado por el contribuyente a ENISA, a través de la Dirección General de Industria y de la Pequeña y Mediana Empresa, con carácter previo a su desplazamiento a territorio español. Este informe, de carácter preceptivo, será evacuado en el plazo de diez días hábiles desde que ENISA reciba la correspondiente solicitud.

Igualmente deberán disponer del informe señalado en el párrafo anterior los contribuyentes que hubieran optado por la aplicación de este régimen especial, si con posterioridad quieren iniciar una actividad económica que tenga carácter emprendedor distinta, en su caso, de aquella que motivó su desplazamiento a territorio español.

A efectos de lo dispuesto en el artículo 93.1.b).4.º de la Ley del Impuesto se entenderá como profesionales altamente cualificados a aquellos profesionales que cuenten con la titulación a la que se refiere el artículo 71 de la citada Ley 14/2013. En particular, se entenderá cumplida esta circunstancia cuando el contribuyente disponga de la autorización de residencia a que se refiere el citado artículo 71 de la Ley 14/2013, con carácter previo a su desplazamiento a territorio español.

Asimismo, a efectos de dicho precepto se considerará que se llevan a cabo actividades de formación, investigación, desarrollo e innovación cuando concurra alguno de los supuestos a que se refieren las letras a), b), c) y d) del apartado 1 del artículo 72 de la citada Ley 14/2013. En particular, se entenderá cumplida esta circunstancia cuando el contribuyente disponga de la autorización de residencia prevista en el citado artículo 72 de la Ley 14/2013, con carácter previo a su desplazamiento a territorio español.

Conforme a lo dispuesto en la letra c) del apartado 1 del artículo 93 de la Ley del Impuesto, durante los períodos impositivos de aplicación de este régimen especial, las únicas actividades económicas que podrán desarrollar los contribuyentes acogidos al mismo son la actividad económica de carácter emprendedor, la prestación de servicios a empresas emergentes o las actividades de formación, investigación, desarrollo e innovación previstas en los números 3.º y 4.º del artículo 93.1.b) de la Ley del Impuesto.

_El art. 113.2 RIRPF califica las circunstancias de las letras b).3.º y b).4.º del art. 93.1 LIRPF y, en su párrafo último, enumera las únicas actividades económicas que pueden desarrollarse durante el régimen. Esas dos calificaciones entran al *scope* ya resueltas —`entrepreneurial_activity_with_favourable_report` recoge el informe favorable de ENISA del primer párrafo y `highly_qualified_professional` y `training_research_development_innovation_activity` las dos ramas del art. 93.1.b).4.º— porque dependen de autorizaciones de la Ley 14/2013 y de la Ley 28/2022 que no están en `sources/`. La restricción de actividades del párrafo último se cumple con la propia calificación: solo las actividades de los números 3.º y 4.º habilitan la opción, así que no se añade una condición nueva._

### 2.3. Artículos 115 a 118 RIRPF: duración, ejercicio de la opción, renuncia y exclusión

_Art. 115 RIRPF — duración:_

###### Artículo 115. Duración.

Este régimen especial se aplicará durante el período impositivo en el que el contribuyente adquiera su residencia fiscal en España, y durante los cinco períodos impositivos siguientes, o, en el caso de contribuyentes a los que se refiere el apartado 3 del artículo 93 de la Ley del Impuesto, hasta el último periodo impositivo en que el mismo resulte aplicable al contribuyente a que se refiere el apartado 1 del artículo 93 de la Ley del Impuesto, sin perjuicio de lo establecido en los artículos 117 y 118 de este reglamento.

A estos efectos, se considerará como período impositivo en el que se adquiere la residencia el primer año natural en el que, una vez producido el desplazamiento, la permanencia en territorio español sea superior a 183 días.

_Art. 116.1.a) y 116.3 RIRPF — ejercicio de la opción y supuestos excluidos:_

###### Artículo 116. Ejercicio de la opción.

1\. El ejercicio de la opción de tributar por este régimen especial deberá realizarse mediante una comunicación individual de cada contribuyente dirigida a la Administración tributaria:

a) En el caso del contribuyente a que se refiere el apartado 1 del artículo 93 de la Ley del Impuesto, en el plazo máximo de seis meses desde la fecha de inicio de la actividad que conste en el alta en la Seguridad Social en España o en la documentación que le permita, en su caso, el mantenimiento de la legislación de Seguridad Social de origen o, en caso de que no fuera obligatoria el alta en la Seguridad Social, en el documento justificativo de la fecha de inicio de la actividad.

3\. No podrán ejercitar esta opción los contribuyentes que se hubieran acogido al procedimiento especial para determinar las retenciones o ingresos a cuenta sobre los rendimientos del trabajo previsto en el artículo 89.B) de este reglamento.

_Art. 117.4 RIRPF — renuncia al régimen:_

###### Artículo 117. Renuncia al régimen.

4\. Los contribuyentes que renuncien a este régimen especial no podrán volver a optar por su aplicación.

_Art. 118.5 RIRPF — exclusión del régimen:_

5\. Los contribuyentes excluidos de este régimen especial no podrán volver a optar por su aplicación.

_El art. 116.1.b) RIRPF (plazo de seis meses de los familiares) se modela en `BeckhamFamilyMemberEligibility` (§3). El art. 117.1 y 117.2 (meses de noviembre y diciembre anteriores al año en que surte efectos la renuncia y comunicación al retenedor) y el art. 118.1 a 118.4 en lo que se refiere al contribuyente del apartado 1 (efectos de la exclusión en el período del incumplimiento y comunicación en el plazo de un mes) son obligaciones formales y plazos de efectos que no alteran el resultado del cómputo: la renuncia y la exclusión entran al *scope* como el hecho ya producido (`previously_renounced_or_excluded`), y el incumplimiento de las condiciones se resuelve con las propias condiciones del apartado 1, que se evalúan período a período._

```catala-metadata
declaration scope BeckhamEligibility:
  input acquires_fiscal_residence_in_spain content boolean
  input resident_in_spain_in_previous_five_tax_periods content boolean
  input displacement_in_application_year_or_previous content boolean
  input employment_relationship_displacement content boolean
  input professional_athlete_special_relationship content boolean
  input entity_administrator_displacement content boolean
  input patrimonial_entity_related_participation content boolean
  input entrepreneurial_activity_with_favourable_report content boolean
  input highly_qualified_professional content boolean
  input training_research_development_innovation_activity content boolean
  input activity_remuneration content money
  input total_business_professional_and_employment_income content money
  input permanent_establishment_income content boolean
  input art_89_b_special_procedure_applied content boolean
  input previously_renounced_or_excluded content boolean
  input activity_start_date content date
  input option_communication_date content date
  input option_exercised content boolean
  input days_of_presence_in_spain_after_displacement content integer
  input periods_elapsed_since_residence_acquisition content integer
  internal employment_circumstance_met content boolean
  internal administrator_circumstance_met content boolean
  internal highly_qualified_remuneration_met content boolean
  internal highly_qualified_circumstance_met content boolean
  internal displacement_circumstance_met content boolean
  internal permanent_establishment_exclusion_met content boolean
  internal option_deadline content date
  internal option_exercised_within_deadline content boolean
  output presence_rule_art_115_2_met content boolean
  output regime_option_available content boolean
  output regime_applies_in_tax_period content boolean
```

```catala
scope BeckhamEligibility:
  # Art. 93.1.b).1.º: relación laboral, ordinaria o especial distinta de la de los
  # deportistas profesionales, o estatutaria, con un empleador en España. El
  # segundo párrafo del número 1.º —desplazamiento ordenado por el empleador con
  # carta de desplazamiento, trabajo a distancia y visado de teletrabajo— entra
  # dentro de `employment_relationship_displacement`: es el mismo supuesto del
  # ordinal, con la forma de acreditarlo.
  definition employment_circumstance_met equals
    employment_relationship_displacement and not professional_athlete_special_relationship

  # Art. 93.1.b).2.º: la condición de administrador no se cumple si la entidad es
  # patrimonial en el sentido del art. 5.2 de la Ley 27/2014 y la participación
  # determina su consideración como entidad vinculada del art. 18 de la misma Ley.
  definition administrator_circumstance_met equals
    entity_administrator_displacement and not patrimonial_entity_related_participation

  # Art. 93.1.b).4.º: la remuneración debe representar «más del 40 por ciento» de
  # la totalidad de los rendimientos empresariales, profesionales y del trabajo
  # personal. La comparación se hace en decimal y no con `money * 40%`, porque el
  # producto redondea a céntimos y desplaza el umbral
  # (docs/CATALA_1X_SPEC.md §6).
  definition highly_qualified_remuneration_met equals
    (decimal of activity_remuneration) > ((decimal of total_business_professional_and_employment_income) * 40%)

  # Art. 93.1.b).4.º con el art. 113.2 RIRPF: profesional altamente cualificado
  # del art. 71 de la Ley 14/2013, o actividades de formación, investigación,
  # desarrollo e innovación de los arts. 72.1 a) a d) de la misma Ley, más el
  # umbral de remuneración. El ordinal no exige un mínimo de rendimientos, solo el
  # porcentaje, así que no se añade ningún otro umbral.
  definition highly_qualified_circumstance_met equals
    (highly_qualified_professional or training_research_development_innovation_activity)
    and highly_qualified_remuneration_met

  # Art. 93.1.b): «como consecuencia de alguna de las siguientes circunstancias».
  # Son alternativas y pueden concurrir varias en el mismo desplazamiento, así
  # que se modelan como disyunción y no como una enumeración excluyente.
  definition displacement_circumstance_met equals
    employment_circumstance_met
    or administrator_circumstance_met
    or entrepreneurial_activity_with_favourable_report
    or highly_qualified_circumstance_met

  # Art. 93.1.c): obtener rentas de un establecimiento permanente impide la
  # opción, «salvo en el supuesto previsto en la letra b).3.º y 4.º». La excepción
  # exige que la circunstancia de esos dos ordinales esté efectivamente cumplida:
  # un profesional altamente cualificado que no alcanza el 40 por ciento no abre la
  # excepción.
  definition permanent_establishment_exclusion_met equals
    permanent_establishment_income
    and not (entrepreneurial_activity_with_favourable_report or highly_qualified_circumstance_met)

  # Art. 116.1.a) RIRPF: seis meses desde la fecha de inicio de la actividad que
  # conste en el alta en la Seguridad Social o en el documento justificativo. El
  # plazo se calcula con Date.add_round_down —último día del mes— para no caer en
  # una fecha inexistente, criterio del art. 5.1 del Código Civil.
  definition option_deadline equals Date.add_round_down of activity_start_date, 6 month

  definition option_exercised_within_deadline equals
    option_communication_date <= option_deadline

  # Art. 93.1: condiciones de la opción. La letra b) exige además que el
  # desplazamiento se produzca «ya sea en el primer año de aplicación del régimen o
  # en el año anterior», que es una condición temporal distinta de la circunstancia
  # que lo motiva. El plazo de ejercicio del art. 116.1.a) RIRPF entra como
  # condición temporal del propio ejercicio de la opción.
  label option_conditions_art_93_1
  definition regime_option_available equals
    acquires_fiscal_residence_in_spain
    and not resident_in_spain_in_previous_five_tax_periods
    and displacement_in_application_year_or_previous
    and displacement_circumstance_met
    and not permanent_establishment_exclusion_met
    and option_exercised_within_deadline

  # Art. 116.3 RIRPF: «No podrán ejercitar esta opción los contribuyentes que se
  # hubieran acogido al procedimiento especial para determinar las retenciones o
  # ingresos a cuenta sobre los rendimientos del trabajo previsto en el artículo
  # 89.B) de este reglamento».
  label no_option_after_art_89_b_special_procedure
  exception option_conditions_art_93_1
  definition regime_option_available
  under condition art_89_b_special_procedure_applied
  consequence equals false

  # Arts. 117.4 y 118.5 RIRPF: quien renunció o quedó excluido no puede volver a
  # optar. Se encadena como excepción de la anterior y no como condición negativa
  # de la regla base, de modo que los dos supuestos pueden concurrir sin Conflict.
  label no_option_after_renunciation_or_exclusion
  exception no_option_after_art_89_b_special_procedure
  definition regime_option_available
  under condition previously_renounced_or_excluded
  consequence equals false

  # Art. 93.1: el régimen es voluntario —«podrán optar»—, así que la aplicación
  # exige que la opción se haya ejercitado.
  label regime_application_art_93_1
  definition regime_applies_in_tax_period equals
    regime_option_available and option_exercised

  # Arts. 93.1 y 115: el régimen se aplica «durante el período impositivo en que se
  # efectúe el cambio de residencia y durante los cinco períodos impositivos
  # siguientes». `periods_elapsed_since_residence_acquisition` cuenta cero en el
  # período del cambio de residencia y cinco en el último período de los cinco
  # siguientes.
  label fifth_following_tax_period_limit_art_115
  exception regime_application_art_93_1
  definition regime_applies_in_tax_period
  under condition periods_elapsed_since_residence_acquisition > 5
  consequence equals false

  # Art. 115, párrafo segundo: el período impositivo de adquisición de la
  # residencia es el primer año natural en que, una vez producido el
  # desplazamiento, la permanencia en territorio español es superior a 183 días.
  # El *scope* expone el test de los 183 días y no el calendario: el cómputo de la
  # permanencia (art. 9.1 LIRPF y reglas de ausencias esporádicas) no es de este
  # ticket, y el art. 4.1 LIRPF admite otras circunstancias de adquisición de la
  # residencia, de modo que el resultado no se impone como condición de la opción.
  definition presence_rule_art_115_2_met equals
    days_of_presence_in_spain_after_displacement > 183
```

## 3. `BeckhamFamilyMemberEligibility` — cónyuge e hijos (art. 93.3 LIRPF y art. 113.3 RIRPF)

3\. También podrán optar por tributar por el Impuesto sobre la Renta de no Residentes, con las reglas especiales previstas en el apartado 2 de este artículo, manteniendo la condición de contribuyentes por el Impuesto sobre la Renta de las Personas Físicas, el cónyuge del contribuyente a que se refiere el apartado 1 anterior y sus hijos, menores de veinticinco años o cualquiera que sea su edad en caso de discapacidad, o en el supuesto de inexistencia de vínculo matrimonial, el progenitor de estos, siempre que se cumplan las siguientes condiciones:

a) Que se desplacen a territorio español con el contribuyente a que se refiere el apartado 1 anterior o en un momento posterior, siempre que no hubiera finalizado el primer período impositivo en el que a este le resulte de aplicación el régimen especial.

b) Que adquieran su residencia fiscal en España.

c) Que cumplan las condiciones a que se refieren las letras a) y c) del apartado 1 de este artículo.

d) Que la suma de las bases liquidables, a que se refiere la letra d) del apartado 2 de este artículo, de los contribuyentes en cada uno de los períodos impositivos en los que les resulte de aplicación este régimen especial, sea inferior a la base liquidable del contribuyente a que se refiere el apartado 1 anterior.

El régimen especial resultará de aplicación durante los sucesivos períodos impositivos en los que, cumpliéndose tales condiciones, el mismo resulte también de aplicación al contribuyente previsto en el apartado 1 anterior. Reglamentariamente se establecerán los términos y condiciones para la aplicación del presente régimen especial.

_Art. 113.3 RIRPF — ámbito de aplicación respecto de los contribuyentes del apartado 3 del art. 93 LIRPF:_

3\. También podrán optar por tributar por el Impuesto sobre la Renta de no Residentes, manteniendo la condición de contribuyentes por el Impuesto sobre la Renta de las Personas Físicas, las personas físicas que adquieran su residencia fiscal en España como consecuencia de su desplazamiento a territorio español cuando cumplan las condiciones previstas en el apartado 3 del artículo 93 de la Ley del Impuesto.

A estos efectos, tales contribuyentes se podrán desplazar a territorio español antes o después de que se desplace el contribuyente al que se refiere el apartado 1 anterior, siempre que, como consecuencia del referido desplazamiento, de ser anterior, estos no adquieran la residencia fiscal en España antes del primer período impositivo en el que a este le resulte de aplicación el régimen especial o, de ser posterior, no hubiera finalizado este último.

_Art. 116.1.b) RIRPF — plazo de ejercicio de la opción de los familiares:_

b) En el caso de los contribuyentes a los que se refiere el apartado 3 del artículo 93 de la Ley del Impuesto, en el plazo máximo de seis meses desde la fecha de su entrada en territorio español o en el plazo previsto en la letra a) anterior para el contribuyente a que se refiere el apartado 1 del artículo 93 de la Ley del Impuesto, si fuera mayor.

_Art. 118.4 RIRPF — exclusión de los contribuyentes del apartado 3:_

4\. Los contribuyentes a que se refiere el apartado 3 del artículo 93 de la Ley del Impuesto quedarán conjuntamente excluidos de la aplicación de este régimen cuando incumplan la condición prevista en la letra d) del apartado 3 de dicho artículo o cuando se produzca la renuncia o la exclusión del régimen especial del contribuyente previsto en el apartado 1 del artículo 93 de la Ley del Impuesto.

Asimismo, cuando alguno de los contribuyentes a los que se refiere dicho apartado 3 incumpla alguna de las demás condiciones previstas en el mismo apartado para la aplicación del régimen especial, o de los requisitos de vinculación, edad o situación de discapacidad exigidos para la opción, quedará individualmente excluido de dicho régimen, pudiendo continuar el resto con la aplicación del régimen especial.

En ambos casos, la exclusión surtirá efectos en el período impositivo en que se produzca el incumplimiento o surta sus efectos la renuncia o exclusión del contribuyente previsto en el apartado 1 del artículo 93 de la Ley del Impuesto.

No se entenderán incumplidos los requisitos para la aplicación del régimen especial por la extinción del vínculo matrimonial por causa de divorcio o nulidad del matrimonio.

_Art. 119.3 RIRPF, párrafo tercero — acreditación de la situación de discapacidad:_

3\. En la comunicación correspondiente a cada uno de los contribuyentes previstos en el apartado 3 del artículo 93 de la Ley del Impuesto, que opten por la aplicación del régimen especial, se hará constar, entre otros datos, la identificación del contribuyente solicitante, incluyendo su número de identificación fiscal, y la del contribuyente previsto en el apartado 1 de dicho artículo al que esté asociado, la identificación de la comunicación de la opción al régimen efectuada por este último, la clase de vinculación con el mismo, así como la fecha de entrada en territorio español.

La situación de discapacidad se entenderá acreditada cuando se haya solicitado el correspondiente certificado o resolución expedido por el Instituto de Migraciones y Servicios Sociales o el órgano competente de las Comunidades Autónomas al que se refiere el artículo 72 de este reglamento, aunque dicho certificado o resolución no se hubiera emitido en el momento de ejercitar la opción. No obstante, la aplicación del régimen especial regulado en este capítulo quedará condicionada al reconocimiento de la situación de discapacidad.

_El art. 118.4 RIRPF, párrafo primero, es la exclusión conjunta: la letra d) del art. 93.3 incumplida —o la renuncia o exclusión del contribuyente del apartado 1— excluye a todos los familiares a la vez; el párrafo segundo es la exclusión individual por las demás condiciones. Ambas llevan al mismo resultado por familiar, así que entran como una única condición `joint_exclusion_triggered`, que el llamador activa cuando concurre cualquiera de los dos supuestos; el párrafo cuarto —la extinción del vínculo matrimonial por divorcio o nulidad no incumple los requisitos— es una instrucción al llamador y no se codifica como condición._

```catala-metadata
declaration scope BeckhamFamilyMemberEligibility:
  input relationship content BeckhamFamilyRelationship
  input displacement_timing content BeckhamDisplacementTiming
  input acquires_fiscal_residence_in_spain content boolean
  input resident_in_spain_in_previous_five_tax_periods content boolean
  input permanent_establishment_income content boolean
  input birth_date content date
  input accrual_date content date
  input has_disability content boolean
  input spain_entry_date content date
  input taxpayer_activity_start_date content date
  input option_communication_date content date
  input option_exercised content boolean
  input taxpayer_first_regime_period_finished content boolean
  input residence_acquired_before_taxpayer_regime_start content boolean
  input family_taxable_bases_sum content money
  input taxpayer_taxable_base content money
  input taxpayer_regime_applies_in_tax_period content boolean
  input joint_exclusion_triggered content boolean
  member_completed_age scope Fiscal_types.CompletedAge
  internal child_age_condition_met content boolean
  internal relationship_condition_met content boolean
  internal displacement_condition_met content boolean
  internal taxable_bases_condition_met content boolean
  internal option_deadline content date
  internal option_exercised_within_deadline content boolean
  output family_regime_applies content boolean
```

```catala
scope BeckhamFamilyMemberEligibility:
  # Art. 93.3: «sus hijos, menores de veinticinco años o cualquiera que sea su edad
  # en caso de discapacidad». La edad se computa con Fiscal_types.CompletedAge a la
  # fecha de devengo (art. 61.3.ª LIRPF y ADR 002): «menor de veinticinco años» es
  # edad cumplida menor que 25. El cónyuge y el progenitor sin vínculo matrimonial
  # no tienen límite de edad.
  definition member_completed_age.birth_date equals birth_date
  definition member_completed_age.reference_date equals accrual_date

  definition child_age_condition_met equals
    member_completed_age.completed_age < 25 or has_disability

  definition relationship_condition_met equals
    match relationship with pattern
    -- Spouse: true
    -- Child: child_age_condition_met
    -- ParentWithoutMarriageBond: true

  # Art. 93.3.a) y art. 113.3 RIRPF: el familiar se desplaza con el contribuyente o
  # en un momento posterior, siempre que no hubiera finalizado el primer período
  # impositivo en que a este le resulta de aplicación el régimen; si se desplaza
  # antes, no puede adquirir la residencia fiscal antes de ese primer período. El
  # segundo párrafo del art. 113.3 añade que el desplazamiento anterior no impide la
  # opción: solo la adquisición anticipada de la residencia.
  definition displacement_condition_met equals
    match displacement_timing with pattern
    -- BeforeTaxpayer: not residence_acquired_before_taxpayer_regime_start
    -- WithTaxpayer: true
    -- AfterTaxpayer: not taxpayer_first_regime_period_finished

  # Art. 93.3.d): la suma de las bases liquidables del art. 93.2.d) de los
  # familiares debe ser «inferior» a la base liquidable del contribuyente del
  # apartado 1, en cada período impositivo.
  definition taxable_bases_condition_met equals
    family_taxable_bases_sum < taxpayer_taxable_base

  # Art. 116.1.b) RIRPF: seis meses desde la entrada en territorio español «o en el
  # plazo previsto en la letra a) anterior para el contribuyente a que se refiere el
  # apartado 1 del artículo 93 de la Ley del Impuesto, si fuera mayor».
  definition option_deadline equals
    let entry_deadline equals Date.add_round_down of spain_entry_date, 6 month in
    let taxpayer_deadline equals Date.add_round_down of taxpayer_activity_start_date, 6 month in
    if entry_deadline > taxpayer_deadline then entry_deadline else taxpayer_deadline

  definition option_exercised_within_deadline equals
    option_communication_date <= option_deadline

  # Art. 93.3: condiciones de las letras a) a d). La letra c) remite a las letras a)
  # y c) del apartado 1 —no haber sido residente en los cinco períodos anteriores y
  # no obtener rentas de un establecimiento permanente—, sin la salvedad de la letra
  # b).3.º y 4.º: la remisión no alcanza a la letra b).
  label family_conditions_art_93_3
  definition family_regime_applies equals
    relationship_condition_met
    and displacement_condition_met
    and acquires_fiscal_residence_in_spain
    and not resident_in_spain_in_previous_five_tax_periods
    and not permanent_establishment_income
    and taxable_bases_condition_met
    and option_exercised_within_deadline
    and option_exercised

  # Art. 115: el régimen del familiar se aplica «hasta el último periodo impositivo
  # en que el mismo resulte aplicable al contribuyente a que se refiere el apartado 1
  # del artículo 93», y el art. 93.3, párrafo último, lo confirma período a período.
  label family_regime_limit_art_115
  exception family_conditions_art_93_3
  definition family_regime_applies
  under condition not taxpayer_regime_applies_in_tax_period
  consequence equals false

  # Art. 118.4 RIRPF, párrafos primero y segundo: la exclusión conjunta por
  # incumplir la letra d) o por la renuncia o exclusión del contribuyente del
  # apartado 1 prevalece sobre el resultado de las condiciones del art. 93.3.
  label joint_exclusion_art_118_4
  exception family_regime_limit_art_115
  definition family_regime_applies
  under condition joint_exclusion_triggered
  consequence equals false
```

## 4. `BeckhamTaxLiability` — deuda tributaria del apartado 2 (art. 93.2 LIRPF y art. 114.1 y 114.2 RIRPF)

2\. La aplicación de este régimen especial implicará, en los términos que se establezcan reglamentariamente, la determinación de la deuda tributaria del Impuesto sobre la Renta de las Personas Físicas con arreglo a las normas establecidas en el texto refundido de la Ley del Impuesto sobre la Renta de no Residentes, aprobado por el Real Decreto Legislativo 5/2004, de 5 de marzo, para las rentas obtenidas sin mediación de establecimiento permanente con las siguientes especialidades:

a) No resultará de aplicación lo dispuesto en los artículos 5, 6, 8, 9, 10, 11 y 14 del capítulo I del citado texto refundido. No obstante, estarán exentos los rendimientos del trabajo en especie a los que se refiere la letra a) del artículo 14.1 del citado texto refundido.

b) La totalidad de los rendimientos de actividades económicas calificadas como una actividad emprendedora o de los rendimientos del trabajo obtenidos por el contribuyente durante la aplicación del régimen especial se entenderán obtenidos en territorio español.

c) A efectos de la liquidación del impuesto, se gravarán acumuladamente las rentas obtenidas por el contribuyente en territorio español durante el año natural, sin que sea posible compensación alguna entre aquellas.

d) La base liquidable estará formada por la totalidad de las rentas a que se refiere la letra c) anterior, distinguiéndose entre las rentas a que se refiere el artículo 25.1.f) del texto refundido de la Ley del Impuesto sobre la Renta de no Residentes, y el resto de rentas.

e) Para la determinación de la cuota íntegra:

1.º A la base liquidable, salvo la parte de la misma correspondiente a las rentas a que se refiere el artículo 25.1.f) del texto refundido de la Ley del Impuesto sobre la Renta de no Residentes, se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable – Euros | Tipo aplicable – Porcentaje |
| --- | --- |
| Hasta 600.000 euros. | 24 |
| Desde 600.000,01 euros en adelante. | 47 |

2.º A la parte de la base liquidable correspondiente a las rentas a que se refiere el artículo 25.1.f) del texto refundido de la Ley del Impuesto sobre la Renta de no Residentes, se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 19 |
| 6.000,00 | 1.140 | 44.000 | 21 |
| 50.000,00 | 10.380 | 150.000 | 23 |
| 200.000,00 | 44.880 | 100.000 | 27 |
| 300.000,00 | 71.880 | En adelante | 30 |

_Art. 114.1 y 114.2 RIRPF — contenido del régimen especial (encabezamiento y reglas del apartado 2):_

###### Artículo 114. Contenido del régimen especial de tributación por el Impuesto sobre la Renta de no Residentes.

1\. La aplicación de este régimen especial implicará la determinación de la deuda tributaria del Impuesto sobre la Renta de las Personas Físicas con arreglo a las normas establecidas en el texto refundido de la Ley del Impuesto sobre la Renta de no Residentes, aprobado por el Real Decreto Legislativo 5/2004, de 5 de marzo, para las rentas obtenidas sin mediación de establecimiento permanente con las especialidades previstas en el apartado 2 del artículo 93 de la Ley del Impuesto y en este artículo.

2\. En particular, se aplicarán las siguientes reglas:

a) A efectos de lo dispuesto en la letra b) apartado 2 del artículo 93 de la Ley del Impuesto, no se entenderán obtenidos durante la aplicación del régimen especial los rendimientos que deriven de una actividad desarrollada con anterioridad a la fecha de desplazamiento a territorio español o con posterioridad a la fecha de la comunicación prevista en el apartado 5 del artículo 119 de este reglamento, sin perjuicio de su tributación cuando los citados rendimientos se entiendan obtenidos en territorio español conforme a lo establecido en el texto refundido de la Ley del Impuesto sobre la Renta de no Residentes.

b) La cuota diferencial será el resultado de minorar la cuota íntegra del Impuesto en:

a') Las deducciones en la cuota a que se refiere el artículo 26 del texto refundido de la Ley del Impuesto sobre la Renta de no Residentes. A los efectos previstos en el párrafo b) del citado artículo 26, además de los pagos a cuenta a que se refiere el apartado 3 siguiente, también resultarán deducibles las cuotas satisfechas a cuenta del Impuesto sobre la Renta de no Residentes.

b') La deducción por doble imposición internacional a que se refiere el artículo 80 de la Ley del Impuesto aplicable a los rendimientos del trabajo y de actividades económicas calificadas como actividad emprendedora obtenidos en el extranjero, con el límite del 30 por ciento de la parte de la cuota íntegra correspondiente a la totalidad de dichos rendimientos obtenidos en ese período impositivo. A estos efectos, para calcular el tipo medio efectivo de gravamen deberá tenerse en cuenta la cuota íntegra y la base liquidable, excluida, en ambos casos, la parte de las mismas correspondiente a las rentas a las que se refiere el artículo 25.1.f) del texto refundido de la Ley del Impuesto sobre la Renta de no Residentes.

_La letra d) del art. 93.2 divide la base liquidable en dos partes —las rentas del art. 25.1.f) del texto refundido de la Ley del Impuesto sobre la Renta de no Residentes y «el resto de rentas»—, que se gravan con escalas distintas en la letra e). La letra c) prohíbe toda compensación entre rentas, de modo que las dos entradas del *scope* se reciben en positivo y sin compensarse entre sí: acumular no es compensar. La escala de la letra e).1.º tiene dos tramos —«Hasta 600.000 euros» al 24 por ciento y «Desde 600.000,01 euros en adelante» al 47 por ciento—, y la de la letra e).2.º es la tabla del ahorro de cinco tramos, ambas aplicadas con `Fiscal_math.ProgressiveScale`. La frontera entre «Hasta 600.000 euros» y «Desde 600.000,01 euros en adelante» se traduce al contrato del §2 de `Fiscal_math` sin ninguna regla añadida: el primer tramo empieza en `$0.00` con amplitud `$600,000.00` y el segundo empieza en `$600,000.00`, que con importes al céntimo es el 600.000,01 del BOE, porque no existe base liquidable entre `$600,000.00` y `$600,000.01`._

_Apartados no modelados: el art. 93.2.a) (in aplicación de los arts. 5, 6, 8, 9, 10, 11 y 14 del capítulo I del texto refundido y exención del art. 14.1.a)) y el art. 93.2.b) (localización en territorio español de los rendimientos) son reglas de sujeción y de localización que no alteran una cuantía; el art. 114.2.a) RIRPF (rendimientos derivados de una actividad anterior al desplazamiento o posterior a la comunicación del art. 119.5) delimita qué rentas entran en la base y se resuelve al clasificarlas, no dentro del *scope*._

```catala-metadata
declaration scope BeckhamTaxLiability:
  input savings_income_art_25_1_f content money
  input other_income content money
  input foreign_employment_and_entrepreneurial_income content money
  input foreign_tax_paid_on_that_income content money
  input deductions_against_gross_tax_art_26 content money
  internal other_income_scale content list of Fiscal_math.ScaleBracket
  internal savings_income_scale content list of Fiscal_math.ScaleBracket
  other_income_scale_applied scope Fiscal_math.ProgressiveScale
  savings_income_scale_applied scope Fiscal_math.ProgressiveScale
  international_double_taxation scope Differential_deductions.InternationalDoubleTaxation
  output taxable_base content money
  output other_income_gross_tax content money
  output savings_income_gross_tax content money
  output gross_tax content money
  output double_taxation_deduction_limit content money
  output international_double_taxation_deduction content money
  output final_tax_due content money
```

```catala
scope BeckhamTaxLiability:
  # Art. 93.2.e).1.º: escala aplicable a la base liquidable salvo la parte
  # correspondiente a las rentas del art. 25.1.f) del texto refundido de la Ley del
  # Impuesto sobre la Renta de no Residentes.
  definition other_income_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $600,000.00 -- applicable_rate: 24% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $600,000.00 -- bracket_width: Absent -- applicable_rate: 47% }
  ]

  # Art. 93.2.e).2.º: escala de la parte de la base liquidable correspondiente a las
  # rentas del art. 25.1.f), tramo a tramo tal como figura en el BOE.
  definition savings_income_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $6,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000.00 -- bracket_width: Present content $44,000.00 -- applicable_rate: 21% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 23% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $100,000.00 -- applicable_rate: 27% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 30% }
  ]

  # Art. 93.2.d): la base liquidable es la totalidad de las rentas del apartado 2.c),
  # sin compensación entre ellas y distinguiendo las dos partes que la letra e) grava
  # por separado.
  label taxable_base_art_93_2_d
  definition taxable_base equals savings_income_art_25_1_f + other_income

  # Art. 93.2.e).1.º: la escala sobre el resto de rentas.
  definition other_income_scale_applied.scale_brackets equals other_income_scale
  definition other_income_scale_applied.base_amount equals other_income
  definition other_income_gross_tax equals other_income_scale_applied.scale_gross_tax

  # Art. 93.2.e).2.º: la escala sobre la parte de las rentas del art. 25.1.f).
  definition savings_income_scale_applied.scale_brackets equals savings_income_scale
  definition savings_income_scale_applied.base_amount equals savings_income_art_25_1_f
  definition savings_income_gross_tax equals savings_income_scale_applied.scale_gross_tax

  # Art. 93.2.e): la cuota íntegra es la suma de las cuotas de las dos escalas.
  label gross_tax_art_93_2_e
  definition gross_tax equals other_income_gross_tax + savings_income_gross_tax

  # Art. 114.2.b) b') RIRPF: la deducción por doble imposición internacional del art.
  # 80 LIRPF se aplica a los rendimientos del trabajo y de actividades económicas
  # calificadas como actividad emprendedora obtenidos en el extranjero. El tipo medio
  # efectivo de gravamen se calcula «teniendo en cuenta la cuota íntegra y la base
  # liquidable, excluida, en ambos casos, la parte de las mismas correspondiente a las
  # rentas del art. 25.1.f)»: por eso se le pasa la cuota íntegra del resto de rentas
  # —no la cuota líquida que el art. 80.2 usa con carácter general, porque el
  # Reglamento manda partir de la cuota íntegra— y la base liquidable del resto de
  # rentas. En este régimen la cuota íntegra del tipo de renta es la cuota íntegra
  # total de la que se parte: la parte de las rentas del art. 25.1.f) queda fuera de
  # las dos, de modo que el reparto proporcional del art. 80.2 se resuelve en la
  # unidad. La parte de base liquidable gravada en el extranjero es la totalidad de
  # los rendimientos obtenidos fuera de España, que es lo que devuelve la proporción
  # del art. 80.1 b) cuando la base liquidable es la de esas mismas rentas.
  definition international_double_taxation.foreign_tax_paid equals foreign_tax_paid_on_that_income
  definition international_double_taxation.net_tax_liability equals other_income_gross_tax
  definition international_double_taxation.total_gross_tax equals other_income_gross_tax
  definition international_double_taxation.income_type_gross_tax equals other_income_gross_tax
  definition international_double_taxation.taxable_base equals other_income
  definition international_double_taxation.positive_income_components equals other_income
  definition international_double_taxation.foreign_income equals
    foreign_employment_and_entrepreneurial_income

  # Art. 114.2.b) b') RIRPF: la deducción tiene como límite «el 30 por ciento de la
  # parte de la cuota íntegra correspondiente a la totalidad de dichos rendimientos
  # obtenidos en ese período impositivo», que es el resultado de aplicar el tipo medio
  # efectivo a la base liquidable gravada en el extranjero.
  label double_taxation_deduction_limit_art_114_2_b
  definition double_taxation_deduction_limit equals
    international_double_taxation.effective_rate_limit * 30%

  # Art. 114.2.b) b') RIRPF: la menor de la deducción del art. 80 LIRPF y el límite
  # del 30 por ciento.
  label international_double_taxation_deduction_art_114_2_b
  definition international_double_taxation_deduction equals
    Money.min of (international_double_taxation.international_double_taxation_deduction), (double_taxation_deduction_limit)

  # Art. 114.2.b) RIRPF: la cuota diferencial es la cuota íntegra minorada en las
  # deducciones del art. 26 del texto refundido de la Ley del Impuesto sobre la Renta
  # de no Residentes —con los pagos a cuenta y las cuotas satisfechas a cuenta del
  # Impuesto sobre la Renta de no Residentes— y en la deducción por doble imposición
  # internacional. Del art. 26 solo se modela el importe total, que entra como
  # entrada; el precepto no está en `sources/`.
  label final_tax_due_art_114_2_b
  definition final_tax_due equals
    gross_tax - deductions_against_gross_tax_art_26 - international_double_taxation_deduction
```

## 5. `BeckhamEmploymentWithholding` — retención sobre rendimientos del trabajo (art. 93.2.f) LIRPF y art. 114.3 RIRPF)

f) Las retenciones e ingresos a cuenta en concepto de pagos a cuenta del impuesto se practicarán, en los términos que se establezcan reglamentariamente, de acuerdo con la normativa del Impuesto sobre la Renta de no Residentes.

No obstante, el porcentaje de retención o ingreso a cuenta sobre rendimientos del trabajo será el 24 por ciento. Cuando las retribuciones satisfechas por un mismo pagador de rendimientos del trabajo durante el año natural excedan de 600.000 euros, el porcentaje de retención aplicable al exceso será el 47 por ciento.

_Art. 114.3 RIRPF — retenciones e ingresos a cuenta del régimen especial:_

3\. Las retenciones e ingresos a cuenta en concepto de pagos a cuenta de este régimen especial se practicarán de acuerdo con lo establecido en la normativa del Impuesto sobre la Renta de no Residentes para rentas obtenidas sin mediación de establecimiento permanente. No obstante lo anterior, en el caso de rendimientos de actividades económicas solamente estarán sujetos a retención o ingresos a cuenta los rendimientos de actividades calificadas como profesionales.

El porcentaje de retención o ingreso a cuenta sobre rendimientos del trabajo será el 24 por ciento. No obstante, cuando las retribuciones satisfechas por un mismo pagador de rendimientos del trabajo durante el año natural excedan de 600.000 de euros, el porcentaje de retención aplicable al exceso será el 47 por ciento.

_El art. 93.2.f), párrafo segundo, y el art. 114.3, párrafo segundo, coinciden: el 24 por ciento sobre los rendimientos del trabajo y el 47 por ciento sobre el exceso de 600.000 euros de retribuciones satisfechas por un mismo pagador en el año natural. La estructura es la de una escala por tramos —tipo marginal sobre el exceso—, así que se aplica con `Fiscal_math.ProgressiveScale` sobre un único límite de `$600,000.00`. El resto del art. 114.3 (sujeción a retención de los rendimientos profesionales, obligados a retener del art. 76.2.a) e identificación del tipo en factura) y la remisión del art. 93.2.f) a la normativa de pagos a cuenta del Impuesto sobre la Renta de no Residentes son reglas de procedimiento que no alteran el importe retenido._

```catala-metadata
declaration scope BeckhamEmploymentWithholding:
  input employment_remunerations_from_single_payer content money
  internal withholding_scale content list of Fiscal_math.ScaleBracket
  withholding_scale_applied scope Fiscal_math.ProgressiveScale
  output ordinary_withholding_rate content decimal
  output excess_withholding_rate content decimal
  output excess_remunerations_threshold content money
  output employment_withholding_amount content money
```

```catala
scope BeckhamEmploymentWithholding:
  # Art. 93.2.f), párrafo segundo, y art. 114.3, párrafo segundo: el porcentaje de
  # retención sobre rendimientos del trabajo es el 24 por ciento.
  label ordinary_withholding_rate_art_93_2_f
  definition ordinary_withholding_rate equals 24%

  # Art. 93.2.f), párrafo segundo, y art. 114.3, párrafo segundo: cuando las
  # retribuciones de un mismo pagador durante el año natural exceden de 600.000
  # euros, el porcentaje aplicable al exceso es el 47 por ciento.
  label excess_withholding_rate_art_93_2_f
  definition excess_withholding_rate equals 47%

  label excess_remunerations_threshold_art_93_2_f
  definition excess_remunerations_threshold equals $600,000.00

  # La retención es 24 por ciento hasta el umbral y 47 por ciento sobre el exceso:
  # los mismos dos tramos que la escala del art. 93.2.e).1.º.
  definition withholding_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content excess_remunerations_threshold -- applicable_rate: ordinary_withholding_rate };
    Fiscal_math.ScaleBracket { -- bracket_floor: $600,000.00 -- bracket_width: Absent -- applicable_rate: excess_withholding_rate }
  ]

  definition withholding_scale_applied.scale_brackets equals withholding_scale
  definition withholding_scale_applied.base_amount equals employment_remunerations_from_single_payer
  definition employment_withholding_amount equals withholding_scale_applied.scale_gross_tax
```

## 6. Fuera de alcance

| Término del BOE | Motivo |
| :--- | :--- |
| Arts. 119 y 120 RIRPF (comunicaciones a la Administración tributaria, documentación acreditativa, documento acreditativo del art. 119.4 y certificado de residencia fiscal) | Son obligaciones formales y documentos acreditativos, sin cuantía. El art. 119.3, párrafo tercero, sobre acreditación de la discapacidad se recoge en el §3 como la condición `has_disability`. |
| Arts. 117.1, 117.2 y 117.3 y 118.1 a 118.3 RIRPF (plazos de la renuncia, comunicación al retenedor y efectos de la exclusión) | Plazos y comunicaciones que no alteran el resultado del cómputo: la renuncia y la exclusión entran como hecho ya producido y el incumplimiento se resuelve con las condiciones del art. 93.1, evaluadas período a período. |
| Art. 93.1, párrafos segundo y tercero, LIRPF (obligación real en el Impuesto sobre el Patrimonio y procedimiento de la opción) | No contienen un cómputo del Impuesto sobre la Renta de las Personas Físicas. |
| Art. 93.2.a) y b) LIRPF y art. 114.2.a) y 114.4 a 114.6 RIRPF (reglas de sujeción, localización de rentas, modelo especial de declaración, inmuebles y obligaciones formales del Reglamento del Impuesto sobre la Renta de no Residentes) | Delimitan qué rentas entran y cómo se declaran, no cuánto se ingresa; la clasificación se resuelve antes de llamar al *scope*. |
| arts. 25.1.f) y 26 del texto refundido de la Ley del Impuesto sobre la Renta de no Residentes | Esas normas no están en `sources/`: las rentas del art. 25.1.f) entran como importe y las deducciones del art. 26 como el total ya calculado. |
| Permanencia en territorio español del art. 9.1 LIRPF y reglas de ausencias esporádicas | El art. 115.2 RIRPF solo fija el período de adquisición; el cómputo de la permanencia no es de este ticket y el *scope* recibe los días ya computados. |
