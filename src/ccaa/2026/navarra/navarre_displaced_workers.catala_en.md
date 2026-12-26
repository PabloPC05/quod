> Module Navarre_displaced_workers

## Texto legal literal

###### Artículo 52 ter. Régimen especial para personas trabajadoras desplazadas.

1\. Las personas físicas que adquieran su residencia fiscal en Navarra como consecuencia de su desplazamiento a territorio español, podrán optar por tributar por el Impuesto sobre la Renta de no Residentes, manteniendo la condición de sujetos pasivos por el Impuesto sobre la Renta de las Personas Físicas, durante el periodo impositivo en que se efectúe el cambio de residencia y durante los cinco periodos impositivos siguientes, cuando cumplan las siguientes condiciones:

a) Que el desplazamiento a territorio español se produzca para el desempeño de trabajos especialmente cualificados, relacionados, directa y principalmente, con actividades de investigación y desarrollo, científicas, de organización, gerencia, de carácter técnico, financiero o comercial, o se trate de personal docente universitario de reconocido prestigio.

A efectos de este artículo, se considerarán actividades de investigación y desarrollo las definidas como tales en el artículo 61 de la Ley Foral 26/2016, de 28 de diciembre, del Impuesto sobre Sociedades.

b) Que no hayan sido residentes fiscales en España durante los cinco años anteriores a su desplazamiento a territorio español.

c) Que dicho desplazamiento se produzca como consecuencia de un contrato de trabajo. Se entenderá cumplida esta condición cuando se inicie una relación laboral, ordinaria o especial, o estatutaria con una persona empleadora en España, o cuando el desplazamiento sea ordenado por ésta y exista una carta de desplazamiento, y el sujeto pasivo no obtenga rentas que se calificarían como obtenidas mediante un establecimiento permanente situado en territorio español.

d) Que los trabajos se realicen efectivamente en España. Se entenderá cumplida esta condición aun cuando parte de los trabajos se presten en el extranjero, siempre que la suma de las retribuciones correspondientes a los citados trabajos, tengan o no la consideración de rentas obtenidas en territorio español de acuerdo con el artículo 13.1.c) del Texto Refundido de la Ley del Impuesto sobre la Renta de no Residentes, no exceda del 15 por 100 de todas las contraprestaciones del trabajo percibidas en cada año natural. Cuando en virtud de lo establecido en el contrato de trabajo el sujeto pasivo asuma funciones en otra empresa del grupo, en los términos establecidos en el artículo 42 del Código de Comercio, fuera del territorio español, el límite anterior se elevará al 30 por 100.

Cuando no pueda acreditarse la cuantía de las retribuciones específicas correspondientes a los trabajos realizados en el extranjero, para el cálculo de la retribución correspondiente a dichos trabajos deberán tomarse en consideración los días que efectivamente la persona trabajadora ha estado desplazada en el extranjero.

e) Que dichos trabajos se realicen para una empresa o entidad residente en España o para un establecimiento permanente situado en España de una entidad no residente en territorio español. Se entenderá cumplida esta condición cuando los servicios redunden en beneficio de una empresa o entidad residente en España o de un establecimiento permanente situado en España de una entidad no residente en territorio español. En el caso de que el desplazamiento se hubiera producido en el seno de un grupo de empresas, en los términos establecidos en el artículo 42 del Código de Comercio, y exclusivamente a estos efectos, será necesario que la persona trabajadora sea contratada por la empresa del grupo residente en España o que se produzca un desplazamiento a territorio español ordenado por la persona empleadora.

f) Que los rendimientos del trabajo que se deriven de dicha relación laboral no estén exentos de tributación por el Impuesto sobre la Renta de no Residentes.

2\. El cónyuge o pareja estable del sujeto pasivo a que se refiere el apartado 1 también podrá optar por tributar por el Impuesto sobre la Renta de no Residentes, manteniendo la condición de sujeto pasivo por el Impuesto sobre la Renta de las Personas Físicas, siempre que reúna los siguientes requisitos:

a) Que se desplace a territorio español con el sujeto pasivo a que se refiere el apartado 1 o en un momento posterior, siempre que no hubiera finalizado el primer período impositivo en el que a éste le resulte de aplicación el régimen especial.

b) Que adquiera su residencia fiscal en Navarra como consecuencia de su desplazamiento a territorio español.

c) Que no haya sido residente fiscal en España durante los cinco años anteriores a su desplazamiento a territorio español.

d) Que la suma de las bases imponibles correspondientes a cada renta en cada uno de los períodos impositivos en los que le resulte de aplicación este régimen especial sea inferior a la suma de bases imponibles del sujeto pasivo a que se refiere el apartado 1 en el mismo periodo impositivo.

El régimen especial resultará de aplicación durante los sucesivos períodos impositivos en los que, cumpliéndose tales requisitos, el mismo resulte también de aplicación al sujeto pasivo previsto en el apartado 1.

3\. El régimen previsto en esta disposición no resultará de aplicación a las personas trabajadoras que adquieran su residencia fiscal en Navarra como consecuencia de su desplazamiento a territorio español, si fueron desplazadas al extranjero por la entidad empleadora o por cualquiera de las sociedades situadas en España integradas en el grupo en el sentido del artículo 42 del Código de Comercio, en el plazo de los 10 años anteriores.

4\. Este régimen se aplicará de conformidad con los términos y con el procedimiento que establezca la persona titular del departamento competente en materia tributaria.

<small>Se añade por el art. 1.15 de la Ley Foral 36/2022, de 28 de diciembre. [Ref. BOE-A-2023-3349](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3349)</small>

```catala-metadata
declaration scope NavarreDisplacedWorkersRegime:
  # Art. 52 ter.1: opción durante el período del cambio de residencia y los cinco siguientes.
  input years_since_residence_change content integer
  input years_of_prior_residence_in_spain content integer
  input works_effectively_in_spain content boolean
  input employer_is_resident_in_spain content boolean
  # Art. 52 ter.1: presupuestos del empleo cualificado, contrato, beneficio y no exención.
  input work_is_specially_qualified content boolean
  input qualifying_employment_contract_or_displacement_letter content boolean
  input work_benefits_spanish_employer_or_permanent_establishment content boolean
  input employment_income_is_taxable_under_nonresident_income_tax content boolean
  # Art. 52 ter.2: desplazamiento conjunto/oportuno y bases acumuladas del régimen.
  input spouse_displacement_timing_qualifies content boolean
  input spouse_total_regime_taxable_bases content money
  input taxpayer_total_regime_taxable_bases content money
  input prior_employer_displacement_condition_is_satisfied content boolean
  # Art. 52 ter.1.d): retribuciones de trabajos en el extranjero que no excedan del 15 % (30 %
  # si asume funciones en otra empresa del grupo fuera de España).
  input foreign_work_compensation content money
  input total_employment_compensation content money
  input assumes_functions_in_group_entity_abroad content boolean
  # Art. 52 ter.2: régimen del cónyuge o pareja estable.
  input spouse_years_of_prior_residence_in_spain content integer
  internal foreign_work_limit content decimal
  output displaced_worker_regime_applies content boolean
  output spouse_regime_applies content boolean
```

```catala
scope NavarreDisplacedWorkersRegime:
  definition foreign_work_limit equals
    if assumes_functions_in_group_entity_abroad then 30% else 15%

  definition displaced_worker_regime_applies equals
    work_is_specially_qualified
    and qualifying_employment_contract_or_displacement_letter
    and work_benefits_spanish_employer_or_permanent_establishment
    and employment_income_is_taxable_under_nonresident_income_tax
    and years_of_prior_residence_in_spain < 5
    and years_since_residence_change <= 5
    and works_effectively_in_spain
    and employer_is_resident_in_spain
    and prior_employer_displacement_condition_is_satisfied
    and (decimal of foreign_work_compensation)
      <= foreign_work_limit * (decimal of total_employment_compensation)

  definition spouse_regime_applies equals
    spouse_displacement_timing_qualifies
    and years_of_prior_residence_in_spain < 5
    and years_since_residence_change <= 5
    and works_effectively_in_spain
    and employer_is_resident_in_spain
    and prior_employer_displacement_condition_is_satisfied
    and work_is_specially_qualified
    and qualifying_employment_contract_or_displacement_letter
    and work_benefits_spanish_employer_or_permanent_establishment
    and employment_income_is_taxable_under_nonresident_income_tax
    and (decimal of foreign_work_compensation)
      <= foreign_work_limit * (decimal of total_employment_compensation)
    and spouse_years_of_prior_residence_in_spain < 5
    and spouse_total_regime_taxable_bases < taxpayer_total_regime_taxable_bases
```
