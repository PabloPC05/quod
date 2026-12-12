> Module Galicia_isd_agrarian_and_forest_reductions

# W5-ISD-GA-03 — Reducciones gallegas del 99 % por explotaciones agrarias, fincas forestales en gestión conjunta y fincas rústicas

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones.json`, ticket `W5-ISD-GA-03`; artículos: Galicia 8). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d474e020047346e008a940edf8c8648fa0733aec6cac3d8578d55fc42559b7c2`) al implementar el bloque `catala`.

```catala-metadata
# Art. 8, apartados Cinco, Siete y Nueve, del Decreto Legislativo 1/2011 (Galicia): las tres
# reducciones del 99 % sobre bienes inmuebles rústicos o forestales donados.
declaration scope GaliciaIsdAgrarianExploitationReduction:
  # Art. 8.Cinco: «se aplicará una reducción en la base imponible, para determinar la base
  # liquidable, del 99 % del valor de adquisición».
  input donated_agrarian_exploitation_value content money
  input donor_completed_age content integer
  input donor_permanent_absolute_or_greater_disability content boolean
  # Art. 8.Cinco.b): el donante tiene la condición de agricultor profesional y la pierde como
  # consecuencia de la donación.
  input donor_was_professional_farmer_and_lost_condition content boolean
  # Art. 8.Cinco.c): parentesco admitido (cónyuge, descendientes o adoptados, ascendientes o
  # adoptantes y colaterales hasta el cuarto grado).
  input donee_relationship_within_allowed_degrees content boolean
  # Art. 8.Cinco.d): mantener la explotación y la condición de agricultor profesional cinco
  # años.
  input donee_keeps_exploitation_and_farmer_condition_five_years content boolean
  # Art. 8.Cinco.e): actividad agraria efectiva durante un período superior a los dos años
  # anteriores a la explotación.
  input exploitation_activity_over_two_years content boolean
  output agrarian_exploitation_reduction_applies content boolean
  output agrarian_exploitation_reduction content money

declaration scope GaliciaIsdForestLandReduction:
  # Art. 8.Siete: «se practicará una reducción del 99% del valor de dichas fincas siempre que se
  # mantenga la propiedad por el plazo, contenido en los estatutos sociales, que reste para el
  # cumplimiento del compromiso de la agrupación de permanencia obligatoria en la gestión
  # conjunta de las parcelas».
  input forest_plots_value content money
  input plots_in_forest_owners_joint_management_association content boolean
  # Art. 8.Siete, párrafo segundo: justificantes de la consellería competente en materia de
  # medio rural.
  input association_certificate_provided content boolean
  input ownership_kept_for_remaining_commitment_term content boolean
  output forest_land_reduction_applies content boolean
  output forest_land_reduction content money

declaration scope GaliciaIsdRuralLandReduction:
  # Art. 8.Nueve: «se practicará una reducción del 99 % del mencionado valor cuando concurran
  # las siguientes circunstancias».
  input rural_plots_value content money
  input donee_relationship_within_allowed_degrees content boolean
  input acquisition_formalized_in_public_deed content boolean
  input plots_not_abandoned_or_abandonment_reverted_within_one_year content boolean
  input plots_kept_out_of_abandonment_five_years content boolean
  # Art. 8.Nueve, párrafo quinto: la reducción no alcanza a la construcción no afecta a una
  # explotación agraria en funcionamiento ni al suelo sobre el que se asienta, salvo que se
  # incorporen a los instrumentos de gestión conjunta de la Ley 11/2021.
  input construction_on_rural_land_value content money
  input construction_affect_to_operating_exploitation content boolean
  input construction_incorporated_to_land_management_instruments content boolean
  internal reduction_eligible_value content money
  output rural_land_reduction_applies content boolean
  output rural_land_reduction content money
```
