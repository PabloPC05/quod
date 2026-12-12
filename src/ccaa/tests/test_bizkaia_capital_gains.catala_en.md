> Using Bizkaia_capital_gains

# Tests de frontera — W2-BI-09. Ganancias y pérdidas patrimoniales: norma general y transmisiones onerosas y lucrativas (arts. 44, 45 y 46)

El ticket no declara umbrales en dinero (`boundary_thresholds` vacío): los tres artículos no fijan
ninguna cuantía, solo la composición del valor de adquisición (art. 45.1), la actualización por
coeficientes (art. 45.2), la prevalencia del valor normal de mercado (art. 45.3) y la sustitución
del importe real por el valor del Impuesto sobre Sucesiones y Donaciones (art. 46). Por eso no hay
puntos `u-0.01`, `u` y `u+0.01`, y el céntimo se prueba donde sí se decide: en la conversión única
de la cadena a `money`, con un coeficiente que deja media milésima de euro.

Los importes esperados están calculados a mano desde el texto de la norma, sin ejecutar el módulo:

- valor de adquisición = (importe real + inversiones y mejoras + gastos y tributos) × coeficiente
  de adquisición − amortizaciones × coeficiente de las amortizaciones (arts. 45.1 y 45.2);
- valor de transmisión = mayor entre el importe real de la enajenación y el valor normal de mercado,
  menos los gastos y tributos del transmitente (art. 45.3);
- ganancia o pérdida = valor de transmisión − valor de adquisición (art. 44.1.a).

La clase de entrada del ticket, `negative_money`, se cubre con la pérdida patrimonial del caso del
art. 44.1.a —que conserva el signo porque la compensan los arts. 43 y 65 (ADR 003 §4.1)—, con los
gastos de transmisión que superan el valor de enajenación, con la amortización que supera los
importes de adquisición y con un importe real de adquisición negativo: los cuatro son datos fuera
de dominio del llamador (ADR 003 §4.4) y el *scope* los deja ver en la salida en lugar de acotarlos
en `$0`, que es lo que la ley solo manda en las deducciones.

## Coeficientes de actualización neutros (art. 45.2)

```catala
#[test]
declaration scope Test_W2BI09_Coeficientes_Neutros:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_W2BI09_Coeficientes_Neutros:
  definition result.real_acquisition_amount equals $100,000.00
  definition result.acquisition_expenses_and_taxes equals $2,000.00
  definition result.improvements_and_investments equals $10,000.00
  definition result.accumulated_depreciation equals $20,000.00
  definition result.real_transmission_amount equals $150,000.00
  definition result.transmission_expenses_and_taxes equals $5,000.00
  definition result.normal_market_value equals $100,000.00
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0
  # Art. 45.1: (100.000,00 + 10.000,00 + 2.000,00) - 20.000,00 = 92.000,00.
  assertion result.acquisition_value = $92,000.00
  # Art. 45.3: el importe real de 150.000,00 supera el normal de mercado y se le deducen 5.000,00.
  assertion result.transmission_value = $145,000.00
  # Art. 44.1.a): 145.000,00 - 92.000,00.
  assertion result.capital_gain_or_loss = $53,000.00
```

## Actualización por los coeficientes del art. 45.2

```catala
#[test]
declaration scope Test_W2BI09_Actualizacion_Por_Coeficientes:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_W2BI09_Actualizacion_Por_Coeficientes:
  definition result.real_acquisition_amount equals $100,000.00
  definition result.acquisition_expenses_and_taxes equals $2,000.00
  definition result.improvements_and_investments equals $10,000.00
  definition result.accumulated_depreciation equals $20,000.00
  definition result.real_transmission_amount equals $180,000.00
  definition result.transmission_expenses_and_taxes equals $3,000.00
  definition result.normal_market_value equals $170,000.00
  definition result.updating_coefficient_for_acquisition equals 1.2
  definition result.updating_coefficient_for_depreciation equals 1.1
  definition result.lucrative_acquisition_value equals $0
  # Art. 45.2.a): 112.000,00 × 1,2 = 134.400,00; art. 45.2.b): 20.000,00 × 1,1 = 22.000,00; resta
  # 112.400,00.
  assertion result.acquisition_value = $112,400.00
  # Art. 45.3: 180.000,00 - 3.000,00.
  assertion result.transmission_value = $177,000.00
  # Art. 44.1.a): 177.000,00 - 112.400,00.
  assertion result.capital_gain_or_loss = $64,600.00
```

## Prevalencia del valor normal de mercado (art. 45.3, párrafo segundo)

```catala
#[test]
declaration scope Test_W2BI09_Prevalece_El_Valor_De_Mercado:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_W2BI09_Prevalece_El_Valor_De_Mercado:
  definition result.real_acquisition_amount equals $80,000.00
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.improvements_and_investments equals $0
  definition result.accumulated_depreciation equals $0
  definition result.real_transmission_amount equals $100,000.00
  definition result.transmission_expenses_and_taxes equals $2,000.00
  definition result.normal_market_value equals $150,000.00
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0
  assertion result.acquisition_value = $80,000.00
  # Art. 45.3, párrafo segundo: el importe satisfecho (100.000,00) es inferior al normal de mercado
  # (150.000,00), que prevalece; menos los 2.000,00 de gastos del transmitente.
  assertion result.transmission_value = $148,000.00
  assertion result.capital_gain_or_loss = $68,000.00
```

## Adquisición a título lucrativo (art. 46)

```catala
#[test]
declaration scope Test_W2BI09_Adquisicion_Lucrativa_Valor_ISD:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_W2BI09_Adquisicion_Lucrativa_Valor_ISD:
  definition result.real_acquisition_amount equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.improvements_and_investments equals $0
  definition result.accumulated_depreciation equals $0
  definition result.real_transmission_amount equals $300,000.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.normal_market_value equals $250,000.00
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  # Art. 46: el importe real de la adquisición es el valor del Impuesto sobre Sucesiones y
  # Donaciones, que el llamador entrega ya calculado; el precio del art. 45.1.a) va a cero.
  definition result.lucrative_acquisition_value equals $250,000.00
  assertion result.acquisition_value = $250,000.00
  assertion result.transmission_value = $300,000.00
  assertion result.capital_gain_or_loss = $50,000.00
```

## Pérdida patrimonial: el signo se conserva (art. 44.1.a)

```catala
#[test]
declaration scope Test_W2BI09_Perdida_Conserva_El_Signo:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_W2BI09_Perdida_Conserva_El_Signo:
  definition result.real_acquisition_amount equals $80,000.00
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.improvements_and_investments equals $0
  definition result.accumulated_depreciation equals $0
  definition result.real_transmission_amount equals $50,000.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.normal_market_value equals $40,000.00
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0
  assertion result.acquisition_value = $80,000.00
  assertion result.transmission_value = $50,000.00
  # Art. 44.1.a): 50.000,00 - 80.000,00; la pérdida no se acota en $0 (ADR 003 §4.1).
  assertion result.capital_gain_or_loss = -$30,000.00
```

## Los demás supuestos del art. 44.1.b)

```catala
#[test]
declaration scope Test_W2BI09_Demas_Supuestos_Valor_De_Mercado:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_W2BI09_Demas_Supuestos_Valor_De_Mercado:
  definition result.real_acquisition_amount equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.improvements_and_investments equals $0
  definition result.accumulated_depreciation equals $0
  definition result.real_transmission_amount equals $0
  definition result.transmission_expenses_and_taxes equals $0
  definition result.normal_market_value equals $12,000.00
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0
  # Art. 44.1.b): sin importes de adquisición ni de enajenación, el importe es el valor de mercado
  # de los elementos patrimoniales (nota 8 del módulo).
  assertion result.acquisition_value = $0.00
  assertion result.transmission_value = $12,000.00
  assertion result.capital_gain_or_loss = $12,000.00
```

## Importes de cero euros y de un céntimo

```catala
#[test]
declaration scope Test_W2BI09_Importes_Cero:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_W2BI09_Importes_Cero:
  definition result.real_acquisition_amount equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.improvements_and_investments equals $0
  definition result.accumulated_depreciation equals $0
  definition result.real_transmission_amount equals $0
  definition result.transmission_expenses_and_taxes equals $0
  definition result.normal_market_value equals $0
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0
  assertion result.acquisition_value = $0.00
  assertion result.transmission_value = $0.00
  assertion result.capital_gain_or_loss = $0.00
```

```catala
#[test]
declaration scope Test_W2BI09_Importe_Un_Centimo:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_W2BI09_Importe_Un_Centimo:
  definition result.real_acquisition_amount equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.improvements_and_investments equals $0
  definition result.accumulated_depreciation equals $0
  definition result.real_transmission_amount equals $0.01
  definition result.transmission_expenses_and_taxes equals $0
  definition result.normal_market_value equals $0
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0
  # El céntimo de la enajenación llega íntegro a la ganancia: no hay redondeo intermedio.
  assertion result.transmission_value = $0.01
  assertion result.capital_gain_or_loss = $0.01
```

## Un solo redondeo en la actualización (ADR 003 §3.d.1)

```catala
#[test]
declaration scope Test_W2BI09_Redondeo_Unico_De_La_Actualizacion:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_W2BI09_Redondeo_Unico_De_La_Actualizacion:
  definition result.real_acquisition_amount equals $1,000.00
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.improvements_and_investments equals $0
  definition result.accumulated_depreciation equals $0
  definition result.real_transmission_amount equals $2,000.00
  definition result.transmission_expenses_and_taxes equals $0
  definition result.normal_market_value equals $2,000.00
  # 1.000,00 × 1,000005 = 1.000,00500: el céntimo se decide en la única conversión a `money`, que
  # redondea alejándose de cero (fiscal_types §4 y ADR 003 §3.d.1).
  definition result.updating_coefficient_for_acquisition equals 1.000005
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0
  assertion result.acquisition_value = $1,000.01
  assertion result.transmission_value = $2,000.00
  # Art. 44.1.a): 2.000,00 - 1.000,01.
  assertion result.capital_gain_or_loss = $999.99
```

## Entradas fuera de dominio: el valor no se acota en `$0` (ADR 003 §4.1 y §4.4)

```catala
#[test]
declaration scope Test_W2BI09_Gastos_De_Transmision_Mayores_Que_El_Valor:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_W2BI09_Gastos_De_Transmision_Mayores_Que_El_Valor:
  definition result.real_acquisition_amount equals $0
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.improvements_and_investments equals $0
  definition result.accumulated_depreciation equals $0
  definition result.real_transmission_amount equals $1,000.00
  definition result.transmission_expenses_and_taxes equals $2,000.00
  definition result.normal_market_value equals $1,000.00
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0
  # Art. 45.3, párrafo primero: los gastos del transmitente superan el importe de la enajenación y
  # el valor de transmisión queda negativo; la ley no lo acota y el *scope* no lo enmascara.
  assertion result.transmission_value = -$1,000.00
  assertion result.capital_gain_or_loss = -$1,000.00
```

```catala
#[test]
declaration scope Test_W2BI09_Amortizacion_Mayor_Que_El_Valor_De_Adquisicion:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_W2BI09_Amortizacion_Mayor_Que_El_Valor_De_Adquisicion:
  definition result.real_acquisition_amount equals $50,000.00
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.improvements_and_investments equals $0
  # El art. 45.1, párrafo segundo minora el valor en las amortizaciones, también en la mínima; una
  # amortización superior al importe real es un dato fuera de dominio del llamador y deja el valor
  # de adquisición negativo (ADR 003 §4.4).
  definition result.accumulated_depreciation equals $60,000.00
  definition result.real_transmission_amount equals $0
  definition result.transmission_expenses_and_taxes equals $0
  definition result.normal_market_value equals $0
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0
  assertion result.acquisition_value = -$10,000.00
  # Art. 44.1.a): 0,00 - (-10.000,00).
  assertion result.capital_gain_or_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_W2BI09_Importe_Real_De_Adquisicion_Negativo:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_W2BI09_Importe_Real_De_Adquisicion_Negativo:
  definition result.real_acquisition_amount equals -$1,000.00
  definition result.acquisition_expenses_and_taxes equals $0
  definition result.improvements_and_investments equals $0
  definition result.accumulated_depreciation equals $0
  definition result.real_transmission_amount equals $0
  definition result.transmission_expenses_and_taxes equals $0
  definition result.normal_market_value equals $0
  definition result.updating_coefficient_for_acquisition equals 1.0
  definition result.updating_coefficient_for_depreciation equals 1.0
  definition result.lucrative_acquisition_value equals $0
  assertion result.acquisition_value = -$1,000.00
  assertion result.capital_gain_or_loss = $1,000.00
```
