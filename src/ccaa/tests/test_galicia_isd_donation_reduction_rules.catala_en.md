> Using Galicia_isd_donation_reduction_rules

# Tests de frontera — W5-ISD-GA-01. Art. 8.Uno y Dos: naturaleza propia, incompatibilidades y base de la reducción

El umbral en dinero del ticket es `$0`, el punto en que la resta del art. 8.Dos.2 deja de ser
positiva, y se prueba en `$0` y en `$0.01`. El lado negativo de esa frontera no se acota: el
precepto ordena deducir y no declara que el resultado no pueda ser negativo, y el art. 9.1.b) de la
Ley 29/1987, que ordena la misma resta, tampoco lo declara (ADR 012 §5.6 y ADR 031 §1 y §5.1), así
que los casos fijan el valor del bien, las cargas y gravámenes del art. 12 y la parte proporcional
de las deudas del art. 17 para que la resta dé exactamente `$0`, `$0.01` o el importe negativo
esperado, céntimo a céntimo.

La clase `negative_money` se cubre con el valor del bien negativo (`-$500`), que se propaga a la
base con su signo: es un dato fuera de dominio del llamador y el *scope* no lo corrige (ADR 023 §2
y ADR 031 §5.2). Con el mismo criterio, una carga o una deuda negativa suma: deducir un importe
negativo es sumarlo, y la base sube.

Las dos condiciones del artículo 8 no son umbrales de importe y por eso no llevan `u ± 0,01`: la
solicitud del sujeto pasivo (apartado Dos.1, con remisión al art. 23) y la concurrencia de una
reducción estatal establecida en consideración a la naturaleza del bien (apartado Uno, los casos del
art. 20.6 de la Ley 29/1987 y de las leyes especiales) son hechos del llamador y se prueban en sus
cuatro combinaciones.

Los importes esperados están calculados a mano desde el art. 8.Dos del Decreto Legislativo 1/2011,
sin ejecutar el módulo.

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Base_0_00:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Base_0_00:
  # u = $0 del umbral de la base del art. 8.Dos.2: la resta da exactamente cero, así que la base
  # es $0. La reducción está solicitada y no concurre ninguna reducción estatal de las del
  # apartado Uno.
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
  # u + 0,01 del umbral de $0: un céntimo de base se publica tal cual, sin redondeo ni acotación
  # alguna, porque la resta es directa sobre importes legales en `money`.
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
  # -$500 y se publica con su signo; el art. 8.Dos.2 no la acota en `$0` (ADR 031 §5.1).
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals -$500.00
  definition result.charges_and_encumbrances_amount equals $0
  definition result.proportional_deductible_debts_amount equals $0
  assertion result.reduction_base = -$500.00
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Resta_Negativa_Exacta:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Resta_Negativa_Exacta:
  # Las cargas del art. 12 y la parte proporcional de las deudas del art. 17 superan el valor del
  # bien en $200: el resultado de deducir es -$200 y se publica sin acotar (ADR 012 §5.6 y ADR 031
  # §5.1). Acotarlo en $0 escondería que las minoraciones superan el valor del bien.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $500.00
  definition result.charges_and_encumbrances_amount equals $600.00
  definition result.proportional_deductible_debts_amount equals $100.00
  assertion result.reduction_base = -$200.00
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
declaration scope Test_W5ISDGA01_Coder_Carga_Negativa_Suma:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Carga_Negativa_Suma:
  # Una carga del art. 12 negativa es un dato fuera de dominio del llamador: deducirla suma y la
  # base sube a $10,500.00. El *scope* no la acota ni la corrige (ADR 023 §2 y ADR 031 §5.2).
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $10,000.00
  definition result.charges_and_encumbrances_amount equals -$500.00
  definition result.proportional_deductible_debts_amount equals $0
  assertion result.reduction_base = $10,500.00
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Deuda_Negativa_Suma:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Deuda_Negativa_Suma:
  # La misma regla sobre la parte proporcional de las deudas del art. 17: un importe negativo se
  # deduce con su signo y la base sube a $12,000.00 (ADR 031 §5.2).
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $10,000.00
  definition result.charges_and_encumbrances_amount equals $0
  definition result.proportional_deductible_debts_amount equals -$2,000.00
  assertion result.reduction_base = $12,000.00
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_W5ISDGA01_Coder_Sin_Solicitud:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_W5ISDGA01_Coder_Sin_Solicitud:
  # Art. 8.Dos.1: «no se aplicarán de oficio, habiendo de solicitarse por el sujeto
  # pasivo/contribuyente». Sin solicitud no hay reducción autonómica disponible, aunque la base
  # del apartado Dos.2 se publica igual (nota 9 del módulo).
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
