> Module Galicia_isd_home_and_family_business_reductions

# W5-ISD-GA-02 — Reducciones gallegas del 95 % por dinero donado para la primera vivienda habitual y del 99 % por empresa familiar

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones.json`, ticket `W5-ISD-GA-02`; artículos: Galicia 8). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `9e9780436ef27de17ce561faa3efbc3899379699d8e0ebbb15e2ac5ad2d81206`) al implementar el bloque `catala`.

```catala-metadata
# Art. 8, apartados Tres y Cuatro, del Decreto Legislativo 1/2011 (Galicia): reducción del 95 %
# por dinero donado para la primera vivienda habitual y del 99 % por empresa familiar.
declaration scope GaliciaIsdFirstHomeDonationReduction:
  # Art. 8.Tres: «En las donaciones a hijos y descendientes de dinero destinado a la adquisición
  # de su vivienda habitual se aplicará una reducción del 95% de la base imponible del impuesto,
  # siempre que se cumplan los siguientes requisitos».
  input donation_amount content money
  # Art. 8.Tres.b): «El importe de la donación no podrá sobrepasar los 60.000 euros. Este límite
  # es único y se aplica tanto en el caso de una sola donación como en el caso de donaciones
  # sucesivas [...] En caso de que el importe de la donación o donaciones [...] sobrepasase esta
  # cantidad, no habrá derecho a reducción alguna».
  input previous_donations_to_same_donee_amount content money
  # Art. 8.Tres.a): «La persona donataria deberá ser menor de 35 años o mujer víctima de
  # violencia de género. En el primer caso debe tratarse de la adquisición de su primera
  # vivienda habitual. En el segundo, no debe ser titular de otra vivienda».
  input donee_completed_age content integer
  input donee_is_gender_violence_victim content boolean
  input home_is_donee_first_habitational_home content boolean
  input donee_owns_another_home content boolean
  # Art. 8.Tres.c): «La suma de la base imponible total menos el mínimo personal y familiar a
  # efectos del IRPF del donatario [...] no podrá ser superior a 30.000 euros».
  input donee_income_tax_base_minus_allowance content money
  # Art. 8.Tres.d): escritura pública con la voluntad de destinar el dinero y declaración
  # simultánea a la donación.
  input donation_formalized_in_public_deed content boolean
  input purpose_declaration_simultaneous_with_donation content boolean
  # Art. 8.Tres.e): «deberá adquirir una vivienda ubicada en Galicia en los seis meses
  # siguientes a la donación. En caso de haber varias donaciones, el plazo se computará desde
  # la fecha de la primera donación». El plazo se modela con `Date.add_round_down` (ADR 003
  # §2.1 y §2.2).
  input first_donation_date content date
  input home_acquisition_date content optional of date
  input home_located_in_galicia content boolean
  input donation_paid_pending_price_or_third_party_financing content boolean
  internal qualifying_donee content boolean
  internal donations_within_limit content boolean
  internal donee_income_within_limit content boolean
  internal acquisition_deadline content date
  internal home_acquired_within_deadline content boolean
  output first_home_donation_reduction_applies content boolean
  output first_home_donation_reduction content money

declaration scope GaliciaIsdFamilyBusinessReduction:
  # Art. 8.Cuatro: «se aplicará una reducción en la base imponible, para determinar la base
  # liquidable, del 99 % del valor de adquisición».
  input donated_business_acquisition_value content money
  input donor_completed_age content integer
  input donor_permanent_absolute_or_greater_disability content boolean
  # Art. 8.Cuatro.b): dejar de ejercer y percibir remuneraciones «en el plazo de un año desde el
  # momento de la transmisión».
  input donor_ceased_director_functions_within_one_year content boolean
  # Art. 8.Cuatro.c): centro principal de gestión o domicilio fiscal en Galicia, mantenido
  # durante los cinco años siguientes al devengo.
  input management_centre_or_tax_domicile_in_galicia content boolean
  input management_centre_kept_five_years content boolean
  # Art. 8.Cuatro.d): aplicación de la exención del número 8 del art. 4 de la Ley 19/1991.
  input assets_covered_by_wealth_tax_business_exemption content boolean
  # Art. 8.Cuatro.e) y f): parentesco admitido y mantenimiento de lo adquirido cinco años.
  input donee_relationship_within_allowed_degrees content boolean
  input donee_keeps_assets_and_exemption_five_years content boolean
  # Art. 8.Cuatro.g): actividad ejercida durante un período superior a los dos años anteriores.
  input business_activity_period_over_two_years content boolean
  output family_business_reduction_applies content boolean
  output family_business_reduction content money
```
