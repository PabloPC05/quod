> Using Galicia_isd_donation_reduction_rules

# Tests de frontera — W5-ISD-GA-01. Art. 8.Uno y Dos: naturaleza propia, incompatibilidades y base de la reducción

El umbral en dinero del ticket es `$0`, el suelo del art. 8.Dos.2, y se prueba en `$0` y en `$0.01`:
el punto inferior sería un importe negativo, que no es una base de reducción, y se cubre aparte con
la clase de entrada `negative_money`. La frontera se lleva sobre la magnitud que el artículo acota
—el resultado de la resta del apartado Dos.2—, de modo que los casos fijan el valor del bien, las
cargas y gravámenes del art. 12 y la parte proporcional de las deudas del art. 17 para que la resta
dé exactamente `$0`, `$0.01` o un importe negativo.

La clase `negative_money` se cubre con el valor del bien negativo (`-$500`), el supuesto fuera de
dominio que el suelo del art. 8.Dos.2 tiene que absorber: el resultado negativo no es base de
reducción alguna.

Las dos condiciones del artículo 8 no son umbrales de importe y por eso no llevan `u ± 0,01`: la
solicitud del sujeto pasivo (apartado Dos.1, con remisión al art. 23) y la concurrencia de una
reducción estatal establecida en consideración a la naturaleza del bien (apartado Uno, el caso del
art. 20.6 de la Ley 29/1987) son hechos del llamador y se prueban en sus cuatro combinaciones.

Los importes esperados están calculados a mano desde el art. 8.Dos del Decreto Legislativo 1/2011,
sin ejecutar el módulo.

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Base_0_00:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Base_0_00:
  # u = $0 del suelo del art. 8.Dos.2: la resta da exactamente cero, así que la base es $0 y no
  # un importe negativo. La reducción está solicitada y no concurre ninguna reducción estatal de
  # las del apartado Uno.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $1,000.00
  definition result.charges_and_encumbrances_amount equals $1,000.00
  definition result.proportional_deductible_debts_amount equals $0
  assertion result.reduction_base = $0
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Base_0_01:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Base_0_01:
  # u + 0,01 del suelo de $0: un céntimo de base se reduce sin acotar, porque el suelo solo actúa
  # sobre el resultado negativo.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $1,000.01
  definition result.charges_and_encumbrances_amount equals $1,000.00
  definition result.proportional_deductible_debts_amount equals $0
  assertion result.reduction_base = $0.01
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Base_Negativa:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Base_Negativa:
  # Clase de entrada `negative_money`: valor del bien negativo, fuera de dominio. La resta da
  # -$500 y el suelo del art. 8.Dos.2 («sobre el resultado de deducir») la deja en $0.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals -$500.00
  definition result.charges_and_encumbrances_amount equals $0
  definition result.proportional_deductible_debts_amount equals $0
  assertion result.reduction_base = $0
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Resta_Negativa_Exacta:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Resta_Negativa_Exacta:
  # Las cargas del art. 12 y la parte proporcional de las deudas del art. 17 superan el valor del
  # bien en $200: el resultado de deducir es negativo y se acota en $0.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $500.00
  definition result.charges_and_encumbrances_amount equals $600.00
  definition result.proportional_deductible_debts_amount equals $100.00
  assertion result.reduction_base = $0
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Sin_Cargas_Ni_Deudas:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Sin_Cargas_Ni_Deudas:
  # El valor del bien sin cargas ni deudas deducibles: la base del art. 8.Dos.2 es el valor, sin
  # ninguna minoración que aplicar.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $250,000.00
  definition result.charges_and_encumbrances_amount equals $0
  definition result.proportional_deductible_debts_amount equals $0
  assertion result.reduction_base = $250,000.00
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Solo_Deudas_Prorrateadas:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Solo_Deudas_Prorrateadas:
  # Art. 8.Dos.2: el valor del bien menos las cargas y gravámenes del art. 12 y la parte
  # proporcional de las deudas deducibles del art. 17. El importe de las deudas llega ya
  # prorrateado por el llamador (nota 6 del módulo) y el módulo solo lo resta.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $80,000.00
  definition result.charges_and_encumbrances_amount equals $0
  definition result.proportional_deductible_debts_amount equals $30,000.00
  assertion result.reduction_base = $50,000.00
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Sin_Solicitud:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Sin_Solicitud:
  # Art. 8.Dos.1: «no se aplicarán de oficio, habiendo de solicitarse por el sujeto
  # pasivo/contribuyente». Sin solicitud no hay reducción autonómica disponible, aunque la base
  # del apartado Dos.2 se publica igual (nota 8 del módulo).
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals false
  definition result.asset_or_right_value equals $100,000.00
  definition result.charges_and_encumbrances_amount equals $0
  definition result.proportional_deductible_debts_amount equals $0
  assertion result.reduction_base = $100,000.00
  assertion result.regional_reductions_available = false
```

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Reduccion_Estatal_Naturaleza_Bien:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Reduccion_Estatal_Naturaleza_Bien:
  # Art. 8.Uno: las reducciones gallegas son incompatibles «con la aplicación de las reducciones
  # reguladas en la Ley 29/1987 [...] siempre que hubiesen sido establecidas en consideración a
  # la naturaleza del bien», que es el supuesto del art. 20.6 del ISD. Con la reducción
  # solicitada, la autonómica no está disponible.
  definition result.state_reduction_based_on_asset_nature equals true
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $100,000.00
  definition result.charges_and_encumbrances_amount equals $0
  definition result.proportional_deductible_debts_amount equals $0
  assertion result.reduction_base = $100,000.00
  assertion result.regional_reductions_available = false
```

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Sin_Solicitud_Y_Reduccion_Estatal:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Sin_Solicitud_Y_Reduccion_Estatal:
  # Las dos condiciones del artículo faltan a la vez: ni solicitud del apartado Dos.1 ni
  # compatibilidad con la reducción estatal del apartado Uno. La salida es la misma que con
  # cualquiera de las dos, sin conflicto entre reglas.
  definition result.state_reduction_based_on_asset_nature equals true
  definition result.reduction_requested_by_taxpayer equals false
  definition result.asset_or_right_value equals $100,000.00
  definition result.charges_and_encumbrances_amount equals $0
  definition result.proportional_deductible_debts_amount equals $0
  assertion result.reduction_base = $100,000.00
  assertion result.regional_reductions_available = false
```
