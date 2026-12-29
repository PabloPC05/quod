> Module Isd_la_rioja_donation_choice

# W8-LR-06 · ISD 2026 · La Rioja · Donaciones · elección y recuperación estatal

## `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:971-973`

###### Artículo 38. Reducciones en las adquisiciones inter vivos.

Para el cálculo de la base liquidable resultarán aplicables las reducciones recogidas en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, con las especialidades que se establecen en el artículo siguiente.

## `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:1057-1063`

###### Artículo 40. Incompatibilidad entre reducciones.

Las reducciones previstas anteriormente serán incompatibles, para una misma adquisición, con la aplicación de las reducciones previstas en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, así como en el título I de la Ley 19/1995, de 4 de julio, de Modernización de las Explotaciones Agrarias.

El incumplimiento de los requisitos para el disfrute de las reducciones propias de la Comunidad Autónoma de La Rioja no impedirá la aplicación de las reducciones estatales, siempre que se cumplan las condiciones establecidas en la legislación estatal para su disfrute.

En caso de incumplirse alguno de los requisitos regulados en el artículo 20.6.b) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, y 9 de la Ley 19/1995, de 4 de julio, de Modernización de las Explotaciones Agrarias, el adquirente beneficiario de esta reducción deberá comunicar tal circunstancia a la dirección general competente en materia de tributos de la Comunidad Autónoma de La Rioja, dentro del plazo de treinta días hábiles desde la fecha en que se produzca el incumplimiento, y pagar la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los correspondientes intereses de demora.

## Contrato de cálculo · ADR 083

Cada opción corresponde a una porción del bien. Las opciones autonómica y agraria tienen la misma prioridad. Elegir ambas provoca un `Conflict` incluso si fallan los requisitos autonómicos. Si solo se elige la autonómica y falla, se recupera el importe estatal acreditado. El expediente controla la comunicación en treinta días hábiles.

Remisiones de entrada del expediente · `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:975-1047`.

```catala-metadata
declaration scope IsdLaRiojaDonationChoice:
  input regional_selected content boolean
  input regional_requirements_met content boolean
  input regional_amount content money
  input eligible_state_amount content money
  input agrarian_relief_selected content boolean
  input agrarian_amount content money
  output selection_valid content boolean
  output selected_reduction content money
```

```catala
scope IsdLaRiojaDonationChoice:
  assertion regional_amount >= $0 and eligible_state_amount >= $0 and agrarian_amount >= $0
  definition selection_valid equals not (regional_selected and agrarian_relief_selected)

  label state_fallback
  definition selected_reduction equals eligible_state_amount
  exception state_fallback
  definition selected_reduction under condition regional_selected
  consequence equals if regional_requirements_met then regional_amount else eligible_state_amount
  exception state_fallback
  definition selected_reduction under condition agrarian_relief_selected
  consequence equals agrarian_amount
```
