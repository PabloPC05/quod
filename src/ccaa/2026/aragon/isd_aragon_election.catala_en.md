> Module Isd_aragon_election

# W8-AR-01 · ISD 2026 · Aragón · Opción, afinidad y parejas

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1553-1559`

###### Artículo 133-4. Aplicación de beneficios fiscales.

1\. En el Impuesto sobre Sucesiones y Donaciones, la opción por la aplicación del régimen de reducciones estatal o el propio de la Comunidad Autónoma de Aragón deberá ejercerse, expresamente, en el período voluntario de declaración o autoliquidación del impuesto. No obstante, cuando su aplicación no dependa del cumplimiento por el contribuyente de cualquier requisito en un momento posterior al de devengo del impuesto y no se hubiera ejercitado la opción en dicho plazo, la reducción que hubiera de practicarse será, conforme al artículo 20 de la Ley del impuesto, la regulada por el Estado.

2\. A los efectos de la aplicación de beneficios fiscales en el Impuesto sobre Sucesiones y Donaciones, se entenderá que el parentesco por afinidad no se pierde por fallecimiento del cónyuge que sirve de nexo, salvo si hubiere segundas nupcias.

3\. De los beneficios fiscales de este texto refundido, a los pactos sucesorios de presente les serán aplicables los recogidos en la Sección 2.ª («Donaciones») de este Capítulo y Título.

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:2103-2111`

###### Disposición adicional primera. Equiparación de las uniones de parejas estables no casadas a la conyugalidad.

Las referencias que, en el Capítulo III del Título I de este texto refundido se efectúan a las personas en su recíproca condición de cónyuges se entenderán también realizadas a las personas que forman las parejas estables no casadas, siempre que se cumplan las siguientes condiciones respecto a dicha relación:

a) Que se encuentre inscrita con, al menos, cuatro años de antelación al devengo del impuesto correspondiente y se mantengan en dicho momento los requisitos exigidos para su inscripción en los correspondientes registros públicos que, a tal efecto, se encuentren constituidos en cualquier Estado miembro de la Unión Europea o perteneciente al Espacio Económico Europeo.

b) Que se encuentre anotada o mencionada en el Registro Civil competente, cuando así lo exija la legislación de cualquier Estado miembro de la Unión Europea o perteneciente al Espacio Económico Europeo.

c) Que no exista, entre las personas que la forman, relación de parentesco en línea recta por consanguinidad o adopción, ni como colaterales por consanguinidad o adopción hasta el segundo grado.


```catala-metadata
declaration scope AragonIsdElection:
  input accrual_date content date
  input registration_date content optional of date
  input registration_valid content boolean
  input civil_record_compliant content boolean
  input prohibited_kinship content boolean
  input connecting_spouse_deceased content boolean
  input remarried content boolean
  input present_succession_agreement content boolean
  input regional_choice_in_time content boolean
  input subsequent_condition content boolean
  input connecting_marriage content boolean
  output equivalent_spouse content boolean
  output affinity_preserved content boolean
  output donation_benefits content boolean
  output state_default content boolean
```

```catala
scope AragonIsdElection:
  definition equivalent_spouse equals
    match registration_date with pattern
    -- Absent: false
    -- Present content registered:
      (Date.add_round_down of registered, 4 year) <= accrual_date
      and registration_valid and civil_record_compliant and not prohibited_kinship

  label marriage
  definition affinity_preserved equals connecting_marriage
  exception marriage
  definition affinity_preserved
  under condition connecting_spouse_deceased and remarried
  consequence equals false

  definition donation_benefits equals present_succession_agreement
  definition state_default equals not regional_choice_in_time and not subsequent_condition
```
