> Module Ip_insurance_and_market_assets

# W5-IP-11 — Valoración y reglas de los artículos IP 17, IP 18

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

###### Artículo 17. Seguros de vida y rentas temporales o vitalicias.

Uno. Los seguros de vida se computarán por su valor de rescate en el momento del devengo del Impuesto.

No obstante, en los supuestos en los que el tomador no tenga la facultad de ejercer el derecho de rescate total en la fecha de devengo del impuesto, el seguro se computará por el valor de la provisión matemática en la citada fecha en la base imponible del tomador.

Lo dispuesto en el párrafo anterior no se aplicará a los contratos de seguro temporales que únicamente incluyan prestaciones en caso de fallecimiento o invalidez u otras garantías complementarias de riesgo.

Dos. Las rentas temporales o vitalicias, constituidas como consecuencia de la entrega de un capital en dinero, bienes muebles o inmuebles, deberán computarse por su valor de capitalización en la fecha del devengo del Impuesto, aplicando las mismas reglas que para la constitución de pensiones se establecen en el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados.

No obstante, cuando se perciban rentas, temporales o vitalicias, procedentes de un seguro de vida, estas se computarán por el valor establecido en el apartado Uno de este artículo.

###### Artículo 18. Joyas, pieles de carácter suntuario y vehículos, embarcaciones y aeronaves.

Las joyas, pieles de carácter suntuario, automóviles, vehículos de dos o tres ruedas, cuya cilindrada sea igual o superior a 125 centímetros cúbicos, embarcaciones de recreo o de deportes náuticos, aviones, avionetas, veleros y demás aeronaves, se computarán por el valor de mercado en la fecha de devengo del Impuesto.

Los sujetos pasivos podrán utilizar, para determinar el valor de mercado, las tablas de valor ación de vehículos usados aprobadas por el Ministerio de Economía y Hacienda, a efectos del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados y del Impuesto sobre Sucesiones y Donaciones, que estuviesen vigentes en la fecha de devengo del Impuesto.

```catala-metadata
# Arts. 17 y 18 de la Ley 19/1991: seguros de vida (valor de rescate o provisión matemática) y rentas
# temporales o vitalicias (valor de capitalización), y valor de mercado de joyas, pieles, vehículos,
# embarcaciones y aeronaves con la opción de las tablas oficiales de vehículos usados.
declaration scope IpInsuranceAndAnnuitiesValue:
  # Art. 17.uno LIP: «Los seguros de vida se computarán por su valor de rescate en el momento del
  # devengo del Impuesto».
  input surrender_value content money
  # Art. 17.uno, párr. 2 LIP: «en los supuestos en los que el tomador no tenga la facultad de
  # ejercer el derecho de rescate total [...] el seguro se computará por el valor de la provisión
  # matemática en la citada fecha en la base imponible del tomador».
  input policyholder_can_exercise_full_surrender content boolean
  input mathematical_provision_value content money
  # Art. 17.uno, párr. 3 LIP: la regla anterior no se aplica a «los contratos de seguro temporales
  # que únicamente incluyan prestaciones en caso de fallecimiento o invalidez u otras garantías
  # complementarias de riesgo».
  input temporary_policy_only_death_or_disability content boolean
  # Art. 17.dos LIP: las rentas temporales o vitalicias, «por su valor de capitalización en la fecha
  # del devengo del Impuesto», con las reglas del Impuesto sobre Transmisiones Patrimoniales.
  input annuity_capitalization_value content money
  # Art. 17.dos, párr. 2 LIP: si la renta procede de un seguro de vida, «se computarán por el valor
  # establecido en el apartado Uno de este artículo».
  input annuity_comes_from_life_insurance content boolean
  output insurance_value content money
  output annuity_value content money

declaration scope IpMarketValuedMovables:
  # Art. 18, párr. 1 LIP: joyas, pieles de carácter suntuario, automóviles, vehículos de dos o tres
  # ruedas de 125 centímetros cúbicos o más, embarcaciones de recreo o de deportes náuticos,
  # aviones, avionetas, veleros y demás aeronaves, «por el valor de mercado en la fecha de devengo».
  input market_value content money
  # Art. 18, párr. 2 LIP: «Los sujetos pasivos podrán utilizar [...] las tablas de valoración de
  # vehículos usados aprobadas por el Ministerio de Economía y Hacienda [...] vigentes en la fecha
  # de devengo del Impuesto».
  input uses_official_used_vehicle_tables content boolean
  input official_table_value content money
  output movables_value content money
  output official_tables_applied content boolean
```

```catala
scope IpInsuranceAndAnnuitiesValue:
  # El art. 17.tres establece la excepción de los contratos temporales de riesgo.
  label ordinary_life_insurance_value_art_17_1
  definition insurance_value equals
    if policyholder_can_exercise_full_surrender
    then surrender_value
    else mathematical_provision_value
  exception ordinary_life_insurance_value_art_17_1
  definition insurance_value
  under condition temporary_policy_only_death_or_disability
  consequence equals $0.00

  definition annuity_value equals
    if annuity_comes_from_life_insurance
    then insurance_value
    else annuity_capitalization_value

scope IpMarketValuedMovables:
  definition official_tables_applied equals uses_official_used_vehicle_tables
  definition movables_value equals
    if uses_official_used_vehicle_tables
    then official_table_value
    else market_value
```
