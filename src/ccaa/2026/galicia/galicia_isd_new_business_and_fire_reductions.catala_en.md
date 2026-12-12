> Module Galicia_isd_new_business_and_fire_reductions

# W5-ISD-GA-04 — Reducción gallega del 95 % con límite por creación de empresa y del 100 % por los incendios forestales de 2025

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones.json`, ticket `W5-ISD-GA-04`; artículos: Galicia 8). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `3ea161ace76ae3d8ae296fef0cc80c3ca4cda0b115d2d748a04b0722292d72a5`) al implementar el bloque `catala`.

```catala-metadata
# Art. 8, apartados Ocho y Diez, del Decreto Legislativo 1/2011 (Galicia): reducción del 95 %
# con límite por la creación de empresa y reducción del 100 % por los incendios forestales de
# 2025 (apartado añadido por el art. 4 de la Ley 5/2025, con efectos desde el 28 de julio de
# 2025).
declaration scope GaliciaIsdNewBusinessReduction:
  # Art. 8.Ocho.1: «se establece una reducción del 95 % de la base imponible del impuesto sobre
  # sucesiones y donaciones, con un límite de 118.750 euros. En caso de que la persona que
  # recibe la donación acredite un grado de discapacidad igual o superior al 33 %, el límite
  # será de 237.500 euros».
  input donation_amount content money
  input donee_disability_degree_at_least_33 content boolean
  # Art. 8.Ocho.1, párrafo segundo: «Este límite es único y se aplica tanto en el caso de una
  # sola donación como en el caso de donaciones sucesivas».
  input previous_donations_to_same_donee_amount content money
  # Art. 8.Ocho.2.a): base imponible total menos mínimo personal y familiar del donatario
  # (30.000 euros) y patrimonio neto (250.000 euros, excluida la vivienda habitual).
  input donee_income_tax_base_minus_allowance content money
  input donee_net_wealth_excluding_habitual_home content money
  # Art. 8.Ocho.2.b): aceptación en escritura pública con la voluntad del destino.
  input acceptance_formalized_in_public_deed_with_purpose content boolean
  # Art. 8.Ocho.2.c): constitución o adquisición en el plazo de seis meses desde la donación.
  input business_constituted_or_acquired_within_six_months content boolean
  # Art. 8.Ocho.2.d) y e): centro de gestión o domicilio fiscal en Galicia, mantenido cuatro
  # años, con contrato laboral a jornada completa.
  input management_centre_or_tax_domicile_in_galicia content boolean
  input management_centre_kept_four_years content boolean
  input employment_contract_maintained_four_years content boolean
  # Art. 8.Ocho.2.f): mantenimiento de la actividad y del nivel de inversión.
  input activity_and_investment_level_maintained content boolean
  internal statutory_limit content money
  internal donations_within_statutory_limit content boolean
  output new_business_reduction_applies content boolean
  output new_business_reduction content money

declaration scope GaliciaIsdWildfireRepairReduction:
  # Art. 8.Diez: «Se establece una reducción del 100 % para las donaciones y demás negocios
  # jurídicos a título gratuito inter vivos, de bienes y derechos destinados a reparar o
  # reponer bienes dañados directamente por los incendios forestales [...] acaecidos en Galicia
  # en 2025», aplicable a las donaciones «realizados entre el 28 de julio de 2025 y el 30 de
  # junio de 2026, ambos inclusive».
  input donation_date content date
  input donated_amount content money
  # Art. 8.Diez.a): «La base máxima de la reducción para el contribuyente, haya habido una o
  # varias donaciones, de uno o varios donadores, no podrá exceder los 250.000 euros».
  input previous_reductions_to_same_taxpayer_amount content money
  # Art. 8.Diez.b): «El patrimonio previo del contribuyente no podrá exceder los 402.678,11
  # euros, computado conforme a lo establecido en la Ley 19/1991».
  input donee_previous_wealth content money
  # Art. 8.Diez.c): la reducción por bien no supera el daño sufrido menos ayudas y seguros.
  input suffered_damage_amount content money
  input public_aid_and_insurance_received content money
  # Art. 8.Diez.f) y g): documento público y destino a la reparación en doce meses.
  input acquisition_formalized_in_public_deed content boolean
  input goods_destined_to_repair_within_twelve_months content boolean
  internal donation_within_eligibility_dates content boolean
  internal damage_not_covered_amount content money
  internal reduction_limit content money
  output wildfire_repair_reduction_applies content boolean
  output wildfire_repair_reduction content money
```
