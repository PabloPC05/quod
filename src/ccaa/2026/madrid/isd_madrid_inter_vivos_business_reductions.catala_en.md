> Module Isd_madrid_inter_vivos_business_reductions
> Using Isd_state_tariff_and_tax

# W5-ISD-MD-03 — Reducciones propias madrileñas del 99 % en la donación de empresa, negocio profesional y participaciones en entidades

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones_madrid.json`, ticket `W5-ISD-MD-03`; artículos: Madrid 22.Tres, Madrid 22.Cuatro). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ecfa9b0d988fc98021cd2213d99304c43de04b1ea5bd570a7cf3c03967ccf7d6`) al implementar el bloque `catala`.

```catala-metadata
# Art. 22, apartados Tres y Cuatro, del Decreto Legislativo 1/2010 (Madrid): reducciones propias
# del 99 por cien en las adquisiciones gratuitas «inter vivos» de empresa individual o negocio
# profesional y de participaciones en entidades. Son reducciones propias del art. 48.1.a) de la
# Ley 22/2009 e incompatibles con la reducción del art. 20.6 de la Ley 29/1987, que la capa estatal
# calcula por su cuenta: la incompatibilidad se resuelve con la opción del llamador y no sumando
# las dos.
declaration scope IsdMadridInterVivosBusinessReduction:
  # Art. 22.Tres.3: «la reducción se aplicará sobre el valor neto de los bienes y derechos de las
  # personas físicas necesarios para el desarrollo de su actividad, calculado conforme al
  # artículo 11 de la Ley 19/1991». El valor neto lo aporta el llamador ya calculado.
  input business_net_value content money
  # Art. 22.Tres.1.a): grupos I, II y III del art. 20.2.a), «o sea colateral de cuarto grado por
  # consanguinidad o afinidad del donante».
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input donee_is_fourth_degree_collateral_by_consanguinity_or_affinity content boolean
  # Art. 22.Tres.1.b): el donante ejerció la actividad «de forma habitual, personal y directa» y
  # percibió rendimientos que «representen más del 50 por 100 de los rendimientos del trabajo y de
  # actividades económicas»; si el donante está en incapacidad permanente absoluta o gran
  # invalidez, los requisitos de la letra b) los cumple cualquiera de las personas de la letra a).
  input donor_exercised_activity_habitually_personally_and_directly content boolean
  input donor_activity_income_exceeds_half_of_labour_and_economic_income content boolean
  input donor_permanent_absolute_or_greater_disability content boolean
  input requirements_met_by_person_in_letter_a content boolean
  # Art. 22.Tres.1.c): el donatario mantiene los bienes y derechos adquiridos durante los cinco
  # años siguientes, con su afectación a una actividad económica.
  input donee_keeps_assets_and_affectation_five_years content boolean
  # Art. 22.Tres.2: para los adquirentes del grupo IV distintos de los colaterales de cuarto grado,
  # contrato laboral vigente con una antigüedad mínima de diez años y cuatro años ininterrumpidos
  # de funciones de dirección.
  input donee_has_labour_contract_with_ten_years_seniority content boolean
  input donee_exercised_director_functions_four_years content boolean
  # Art. 22.Tres.4: «la opción por la reducción propia prevista en este apartado deberá efectuarse
  # dentro del plazo de presentación de la autoliquidación correspondiente a la donación»; sin
  # opción no hay reducción, porque la del art. 20.6 de la Ley 29/1987 es la alternativa.
  input taxpayer_opted_for_regional_reduction content boolean
  internal eligible_donee content boolean
  internal requirements_met content boolean
  output business_reduction_applies content boolean
  output business_reduction content money

declaration scope IsdMadridInterVivosShareholdingReduction:
  # Art. 22.Cuatro.3: «el importe de la reducción solo alcanzará al valor de las participaciones,
  # en la parte que corresponda a la proporción existente entre los activos necesarios para el
  # ejercicio de la actividad empresarial o profesional, minorados en el importe de las deudas
  # derivadas de la misma, y el valor del patrimonio neto de la entidad», con la extensión del
  # párrafo segundo a la tesorería y a los activos representativos de fondos propios y de cesión
  # de capitales. La parte computable del valor de las participaciones llega ya calculada.
  input shares_value_affected_to_business_activity content money
  # Art. 22.Cuatro.1.a) y 22.Cuatro.2: los mismos grupos que en el apartado Tres, con el contrato
  # laboral de diez años y las cuatro anualidades de dirección para el resto del grupo IV.
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input donee_is_fourth_degree_collateral_by_consanguinity_or_affinity content boolean
  input donee_has_labour_contract_with_ten_years_seniority content boolean
  input donee_exercised_director_functions_four_years content boolean
  # Art. 22.Cuatro.1.b): participación del donante en el capital de al menos el 5 por 100
  # computado de forma individual, o del 20 por 100 con el grupo de parentesco.
  input donor_participation_at_least_five_percent_or_twenty_percent_with_family_group content boolean
  # Art. 22.Cuatro.1.c): el donante o una persona del grupo de parentesco ejerce funciones de
  # dirección con retribuciones que representan más del 50 por 100 de los rendimientos del trabajo
  # y de actividades económicas.
  input donor_or_family_member_exercises_director_functions_with_majority_income content boolean
  # Art. 22.Cuatro.1.d): la entidad no tiene por actividad principal la gestión de un patrimonio
  # mobiliario o inmobiliario conforme al art. 4.Ocho.Dos.a) de la Ley 19/1991.
  input entity_main_activity_is_not_asset_management content boolean
  # Art. 22.Cuatro.1.e): el donatario mantiene las participaciones durante los cinco años
  # siguientes, se conserva el carácter económico de la actividad y no se realizan actos de
  # disposición u operaciones societarias que minoren sustancialmente el valor de la adquisición.
  input donee_keeps_shares_five_years_and_entity_keeps_economic_activity content boolean
  input no_disposals_reducing_acquired_value_substantially content boolean
  # Art. 22.Cuatro.4: opción por la reducción propia frente a la del art. 20.6 de la Ley 29/1987.
  input taxpayer_opted_for_regional_reduction content boolean
  internal eligible_donee content boolean
  internal requirements_met content boolean
  output shareholding_reduction_applies content boolean
  output shareholding_reduction content money
```
