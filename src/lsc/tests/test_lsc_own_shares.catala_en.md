> Using Lsc_own_shares

# Tests de frontera — arts. 140, 146 y 148 LSC (W4-LSC-07)

Umbrales tomados del texto legal (los del backlog son orientativos) y, por cada umbral `u`, los puntos `u - 0.01`, `u` y `u + 0.01`; `$0` se prueba en `$0` y `$0.01`, más un importe negativo para fijar el signo:

| Umbral `u` | Precepto | Puntos probados |
| :--- | :--- | :--- |
| `$0` | art. 146.1.b): el patrimonio neto no puede quedar por debajo del capital social más las reservas indisponibles (la diferencia nula cumple) | `-$0.01` de diferencia (patrimonio neto `$119,999.99` frente a `$120,000.00`), `$0.00` y `$0.01` |
| `20 %` | art. 146.2: «no podrá ser superior al veinte por ciento» del capital social | nominal agregado `$19,999.99` (19,9999 %), `$20,000.00` (20 % exacto) y `$20,000.01` (20,0001 %) sobre un capital de `$100,000.00` |
| `5 años` | art. 146.1.a): la duración de la autorización «no podrá exceder de cinco años» | el día del acuerdo, el vencimiento exacto (`+ 5 años`), el día anterior y el día siguiente, más el 29 de febrero bisiesto y un fin de mes |

- **`$0` en el patrimonio neto.** La condición del art. 146.1.b) prohíbe que el patrimonio neto resulte *inferior* a la suma del capital y las reservas indisponibles, así que la igualdad la cumple: los tres casos de la tabla fijan la frontera en el céntimo.
- **`20 %` en `decimal` y con capital positivo.** La fracción se compone dividiendo por el capital social, no multiplicando `money` por un decimal (ADR 003 §3.a): los tres casos caen a un céntimo del umbral y `$20,000.00` da exactamente el veinte por ciento, que la condición admite porque el art. 146.2 solo prohíbe superarlo. La condición exige además un capital social positivo, de modo que un capital nulo no puede fabricar una fracción que permita la adquisición.
- **`5 años` con `Date.add_round_down`.** El vencimiento se redondea al último día del mes cuando el día equivalente no existe (ADR 003 §2.2 y ADR 001, art. 5.1 del Código Civil): el 29 de febrero de 2024 vence el 28 de febrero de 2029.
- **Clases de entrada.** `negative_money` (patrimonio neto negativo y reserva negativa), `zero_divisor` (capital social `$0.00`, con patrimonio neto negativo y con patrimonio neto positivo y nominal agregado muy superior al veinte por ciento de un capital nulo) y `boundary_dates` (`|2024-02-29|` y `|2026-01-31|`).

## 1. `LscLimitedLiabilityOwnSharesAcquisition` — art. 140

```catala
#[test]
declaration scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_a:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_a:
  # Art. 140.1.a): patrimonio adquirido a título universal, adquisición gratuita o adjudicación
  # judicial. El supuesto basta y los hechos de la letra d) son irrelevantes.
  definition result.acquisition_case equals UniversalPatrimonyGratuitousTitleOrJudicialAward
  definition result.authorised_by_general_meeting equals false
  definition result.charged_to_profits_or_freely_disposable_reserves equals false
  definition result.separated_excluded_or_restricted_shareholding equals false
  assertion result.acquisition_permitted = true
  assertion result.acquisition_null = false
```

```catala
#[test]
declaration scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_b:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_b:
  # Art. 140.1.b): participaciones propias adquiridas en ejecución de un acuerdo de reducción del
  # capital adoptado por la junta general.
  definition result.acquisition_case equals CapitalReductionAgreementExecution
  definition result.authorised_by_general_meeting equals false
  definition result.charged_to_profits_or_freely_disposable_reserves equals false
  definition result.separated_excluded_or_restricted_shareholding equals false
  assertion result.acquisition_permitted = true
  assertion result.acquisition_null = false
```

```catala
#[test]
declaration scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_c:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_c:
  # Art. 140.1.c): el caso previsto en el artículo 109.3.
  definition result.acquisition_case equals AcquisitionUnderArticle109_3
  definition result.authorised_by_general_meeting equals false
  definition result.charged_to_profits_or_freely_disposable_reserves equals false
  definition result.separated_excluded_or_restricted_shareholding equals false
  assertion result.acquisition_permitted = true
  assertion result.acquisition_null = false
```

```catala
#[test]
declaration scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_d_Requirements_Met:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_d_Requirements_Met:
  # Art. 140.1.d): autorización de la junta, cargo a beneficios o reservas de libre disposición y
  # participación de socio separado o excluido, restringida o adquirida mortis causa.
  definition result.acquisition_case equals AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves
  definition result.authorised_by_general_meeting equals true
  definition result.charged_to_profits_or_freely_disposable_reserves equals true
  definition result.separated_excluded_or_restricted_shareholding equals true
  assertion result.acquisition_permitted = true
  assertion result.acquisition_null = false
```

```catala
#[test]
declaration scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_d_Without_Meeting_Authorisation:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_d_Without_Meeting_Authorisation:
  # Art. 140.1.d) sin autorización de la junta: fuera del supuesto, la adquisición es nula de
  # pleno derecho (art. 140.2).
  definition result.acquisition_case equals AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves
  definition result.authorised_by_general_meeting equals false
  definition result.charged_to_profits_or_freely_disposable_reserves equals true
  definition result.separated_excluded_or_restricted_shareholding equals true
  assertion result.acquisition_permitted = false
  assertion result.acquisition_null = true
```

```catala
#[test]
declaration scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_d_Without_Free_Reserves:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_d_Without_Free_Reserves:
  # Art. 140.1.d) sin cargo a beneficios o reservas de libre disposición.
  definition result.acquisition_case equals AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves
  definition result.authorised_by_general_meeting equals true
  definition result.charged_to_profits_or_freely_disposable_reserves equals false
  definition result.separated_excluded_or_restricted_shareholding equals true
  assertion result.acquisition_permitted = false
  assertion result.acquisition_null = true
```

```catala
#[test]
declaration scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_d_Without_Qualifying_Shareholding:
  output result scope Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition

scope Test_LscLimitedLiabilityOwnSharesAcquisition_Art140_1_d_Without_Qualifying_Shareholding:
  # Art. 140.1.d) sobre participaciones que no son de socio separado o excluido, no están
  # afectadas por una cláusula restrictiva y no se adquirieron mortis causa.
  definition result.acquisition_case equals AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves
  definition result.authorised_by_general_meeting equals true
  definition result.charged_to_profits_or_freely_disposable_reserves equals true
  definition result.separated_excluded_or_restricted_shareholding equals false
  assertion result.acquisition_permitted = false
  assertion result.acquisition_null = true
```

## 2. `LscPublicLimitedOwnSharesLimit` — art. 146.1.b) y 146.2

Los cuatro casos de la frontera del patrimonio neto parten de un capital social de `$100,000.00` y unas reservas indisponibles de `$20,000.00`, de modo que el umbral del art. 146.1.b) es `$120,000.00`: lo que se mueve es el beneficio imputado al patrimonio neto, que el precepto manda minorar.

```catala
#[test]
declaration scope Test_LscPublicLimitedOwnSharesLimit_Net_Assets_Threshold_Zero:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_LscPublicLimitedOwnSharesLimit_Net_Assets_Threshold_Zero:
  # Art. 146.1.b): patrimonio neto de $200,000.00 menos $80,000.00 de beneficios imputados
  # directamente = $120,000.00, exactamente el capital social más las reservas indisponibles. La
  # diferencia es de $0.00 y la condición se cumple, porque el precepto solo prohíbe el resultado
  # inferior.
  definition result.equity_recognised_in_annual_accounts equals $200,000.00
  definition result.profit_directly_recognised_in_equity equals $80,000.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $100,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $20,000.00
  definition result.acquired_own_shares_nominal_value equals $20,000.00
  definition result.prior_own_shares_nominal_value equals $0.00
  definition result.group_own_shares_nominal_value equals $0.00
  assertion result.net_assets_for_acquisition = $120,000.00
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_nominal_limit = $20,000.00
  assertion result.own_shares_acquisition_permitted = true
```

```catala
#[test]
declaration scope Test_LscPublicLimitedOwnSharesLimit_Net_Assets_Threshold_Zero_Minus_One_Cent:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_LscPublicLimitedOwnSharesLimit_Net_Assets_Threshold_Zero_Minus_One_Cent:
  # Art. 146.1.b): un céntimo más de beneficios imputados al patrimonio neto deja el patrimonio
  # neto en $119,999.99, un céntimo por debajo de la suma del capital y las reservas
  # indisponibles. La condición no se cumple.
  definition result.equity_recognised_in_annual_accounts equals $200,000.00
  definition result.profit_directly_recognised_in_equity equals $80,000.01
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $100,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $20,000.00
  definition result.acquired_own_shares_nominal_value equals $20,000.00
  definition result.prior_own_shares_nominal_value equals $0.00
  definition result.group_own_shares_nominal_value equals $0.00
  assertion result.net_assets_for_acquisition = $119,999.99
  assertion result.net_assets_condition_met_for_acquisition = false
  assertion result.own_shares_acquisition_permitted = false
```

```catala
#[test]
declaration scope Test_LscPublicLimitedOwnSharesLimit_Net_Assets_Threshold_Zero_Plus_One_Cent:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_LscPublicLimitedOwnSharesLimit_Net_Assets_Threshold_Zero_Plus_One_Cent:
  # Art. 146.1.b): un céntimo menos de beneficios imputados deja el patrimonio neto en
  # $120,000.01 y la condición se cumple.
  definition result.equity_recognised_in_annual_accounts equals $200,000.00
  definition result.profit_directly_recognised_in_equity equals $79,999.99
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $100,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $20,000.00
  definition result.acquired_own_shares_nominal_value equals $20,000.00
  definition result.prior_own_shares_nominal_value equals $0.00
  definition result.group_own_shares_nominal_value equals $0.00
  assertion result.net_assets_for_acquisition = $120,000.01
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = true
```

```catala
#[test]
declaration scope Test_LscPublicLimitedOwnSharesLimit_Net_Assets_Art146_1_b_Second_Subparagraph:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_LscPublicLimitedOwnSharesLimit_Net_Assets_Art146_1_b_Second_Subparagraph:
  # Art. 146.1.b), párrafo segundo: a la minoración por beneficios imputados al patrimonio neto se
  # suman el capital social suscrito no exigido y el nominal y las primas de emisión registrados
  # como pasivo. $200,000.00 - $80,000.00 + $10,000.00 + $5,000.00 = $135,000.00.
  definition result.equity_recognised_in_annual_accounts equals $200,000.00
  definition result.profit_directly_recognised_in_equity equals $80,000.00
  definition result.uncalled_subscribed_capital equals $10,000.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $5,000.00
  definition result.share_capital equals $100,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $20,000.00
  definition result.acquired_own_shares_nominal_value equals $0.00
  definition result.prior_own_shares_nominal_value equals $0.00
  definition result.group_own_shares_nominal_value equals $0.00
  assertion result.net_assets_for_acquisition = $135,000.00
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = true
```

```catala
#[test]
declaration scope Test_LscPublicLimitedOwnSharesLimit_Twenty_Percent_Exact:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_LscPublicLimitedOwnSharesLimit_Twenty_Percent_Exact:
  # Art. 146.2: el nominal agregado es exactamente el veinte por ciento del capital social
  # ($20,000.00 sobre $100,000.00), que es el límite y no queda por encima de él. La comprobación
  # del patrimonio neto del art. 146.1.b) también se cumple.
  definition result.equity_recognised_in_annual_accounts equals $200,000.00
  definition result.profit_directly_recognised_in_equity equals $80,000.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $100,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $20,000.00
  definition result.acquired_own_shares_nominal_value equals $20,000.00
  definition result.prior_own_shares_nominal_value equals $0.00
  definition result.group_own_shares_nominal_value equals $0.00
  assertion result.own_shares_nominal_limit = $20,000.00
  assertion result.own_shares_acquisition_permitted = true
```

```catala
#[test]
declaration scope Test_LscPublicLimitedOwnSharesLimit_Twenty_Percent_Minus_One_Cent:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_LscPublicLimitedOwnSharesLimit_Twenty_Percent_Minus_One_Cent:
  # Art. 146.2: un céntimo por debajo del veinte por ciento del capital ($19,999.99, 19,9999 %).
  definition result.equity_recognised_in_annual_accounts equals $200,000.00
  definition result.profit_directly_recognised_in_equity equals $80,000.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $100,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $20,000.00
  definition result.acquired_own_shares_nominal_value equals $19,999.99
  definition result.prior_own_shares_nominal_value equals $0.00
  definition result.group_own_shares_nominal_value equals $0.00
  assertion result.own_shares_acquisition_permitted = true
```

```catala
#[test]
declaration scope Test_LscPublicLimitedOwnSharesLimit_Twenty_Percent_Plus_One_Cent:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_LscPublicLimitedOwnSharesLimit_Twenty_Percent_Plus_One_Cent:
  # Art. 146.2: un céntimo por encima del veinte por ciento del capital ($20,000.01, 20,0001 %) es
  # «superior al veinte por ciento» y la adquisición no cabe aunque el patrimonio neto lo permita.
  definition result.equity_recognised_in_annual_accounts equals $200,000.00
  definition result.profit_directly_recognised_in_equity equals $80,000.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $100,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $20,000.00
  definition result.acquired_own_shares_nominal_value equals $20,000.01
  definition result.prior_own_shares_nominal_value equals $0.00
  definition result.group_own_shares_nominal_value equals $0.00
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = false
```

```catala
#[test]
declaration scope Test_LscPublicLimitedOwnSharesLimit_Art146_2_Group_Nominal_Aggregate:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_LscPublicLimitedOwnSharesLimit_Art146_2_Group_Nominal_Aggregate:
  # Art. 146.2: el nominal agregado suma el de las acciones adquiridas, el de las que ya posee la
  # sociedad y sus filiales y el de la sociedad dominante y sus filiales: $10,000.00 + $5,000.00 +
  # $5,000.00 = $20,000.00, el veinte por ciento exacto del capital, y el límite publicado en
  # `money` lo confirma sin que el nominal quede por encima.
  definition result.equity_recognised_in_annual_accounts equals $200,000.00
  definition result.profit_directly_recognised_in_equity equals $80,000.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $100,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $20,000.00
  definition result.acquired_own_shares_nominal_value equals $10,000.00
  definition result.prior_own_shares_nominal_value equals $5,000.00
  definition result.group_own_shares_nominal_value equals $5,000.00
  assertion result.own_shares_acquisition_permitted = true
```

```catala
#[test]
declaration scope Test_LscPublicLimitedOwnSharesLimit_Zero_Share_Capital_And_Negative_Equity:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_LscPublicLimitedOwnSharesLimit_Zero_Share_Capital_And_Negative_Equity:
  # Divisor cero y patrimonio neto negativo. Con capital social de $0.00 no hay fracción que
  # calcular: la fracción informativa se entrega como 0.0 en lugar de dividir por cero
  # (ADR 003 §3.e.2) y la condición del art. 146.2 exige un capital positivo, así que ese 0.0 no
  # puede leerse como cumplimiento (ADR 003 §3.e.4). El patrimonio neto conserva su signo
  # (ADR 023 §2), de modo que -$5,000.00 queda por debajo del capital más las reservas
  # indisponibles ($0.00) y la adquisición no cabe. El límite del veinte por ciento de un capital
  # nulo es $0.00.
  definition result.equity_recognised_in_annual_accounts equals -$5,000.00
  definition result.profit_directly_recognised_in_equity equals $0.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $0.00
  definition result.legal_and_statutory_indisposable_reserves equals $0.00
  definition result.acquired_own_shares_nominal_value equals $10,000.00
  definition result.prior_own_shares_nominal_value equals $0.00
  definition result.group_own_shares_nominal_value equals $0.00
  assertion result.own_shares_nominal_limit = $0.00
  assertion result.net_assets_for_acquisition = -$5,000.00
  assertion result.net_assets_condition_met_for_acquisition = false
  assertion result.own_shares_acquisition_permitted = false
```

```catala
#[test]
declaration scope Test_LscPublicLimitedOwnSharesLimit_Zero_Capital_Does_Not_Authorise_Twenty_Percent:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_LscPublicLimitedOwnSharesLimit_Zero_Capital_Does_Not_Authorise_Twenty_Percent:
  # Art. 146.2: aísla la rama que el capital nulo no puede tapar. El patrimonio neto es positivo
  # ($1,000.00 frente a un capital más reservas de $0.00), así que la condición del art. 146.1.b)
  # se cumple; el veinte por ciento de un capital de $0.00 es $0.00 y un nominal agregado de
  # $10,000.00 lo supera, de modo que la adquisición no cabe. La condición exige un capital
  # positivo, de modo que la fracción inexistente que la spec obliga a entregar como 0.0 no puede
  # convertir este incumplimiento en permiso (ADR 003 §3.e.4 y §4.4).
  definition result.equity_recognised_in_annual_accounts equals $1,000.00
  definition result.profit_directly_recognised_in_equity equals $0.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $0.00
  definition result.legal_and_statutory_indisposable_reserves equals $0.00
  definition result.acquired_own_shares_nominal_value equals $10,000.00
  definition result.prior_own_shares_nominal_value equals $0.00
  definition result.group_own_shares_nominal_value equals $0.00
  assertion result.own_shares_nominal_limit = $0.00
  assertion result.net_assets_condition_met_for_acquisition = true
  assertion result.own_shares_acquisition_permitted = false
```

```catala
#[test]
declaration scope Test_LscPublicLimitedOwnSharesLimit_Net_Assets_Keeps_Sign:
  output result scope Lsc_own_shares.LscPublicLimitedOwnSharesLimit

scope Test_LscPublicLimitedOwnSharesLimit_Net_Assets_Keeps_Sign:
  # ADR 023 §2: el patrimonio neto es una base y no una deducción en cuota. Con patrimonio neto
  # contable negativo el importe se publica con su signo y no se acota en $0.00:
  # -$1,000.00 - $500.00 + $0.00 + $0.00 = -$1,500.00.
  definition result.equity_recognised_in_annual_accounts equals -$1,000.00
  definition result.profit_directly_recognised_in_equity equals $500.00
  definition result.uncalled_subscribed_capital equals $0.00
  definition result.nominal_and_share_premium_recorded_as_liability equals $0.00
  definition result.share_capital equals $100,000.00
  definition result.legal_and_statutory_indisposable_reserves equals $20,000.00
  definition result.acquired_own_shares_nominal_value equals $0.00
  definition result.prior_own_shares_nominal_value equals $0.00
  definition result.group_own_shares_nominal_value equals $0.00
  assertion result.net_assets_for_acquisition = -$1,500.00
  assertion result.net_assets_condition_met_for_acquisition = false
  assertion result.own_shares_acquisition_permitted = false
```

## 3. `LscOwnSharesAuthorisationDuration` — art. 146.1.a)

```catala
#[test]
declaration scope Test_LscOwnSharesAuthorisationDuration_Five_Years_Exact:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_LscOwnSharesAuthorisationDuration_Five_Years_Exact:
  # Art. 146.1.a): el acuerdo de 15 de enero de 2026 autoriza hasta el 15 de enero de 2031, y una
  # adquisición en ese último día está dentro del plazo.
  definition result.authorisation_date equals |2026-01-15|
  definition result.acquisition_date equals |2031-01-15|
  assertion result.authorisation_end_date = |2031-01-15|
  assertion result.acquisition_within_authorisation = true
```

```catala
#[test]
declaration scope Test_LscOwnSharesAuthorisationDuration_Five_Years_Minus_One_Day:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_LscOwnSharesAuthorisationDuration_Five_Years_Minus_One_Day:
  # Art. 146.1.a): el día anterior al vencimiento está dentro del plazo.
  definition result.authorisation_date equals |2026-01-15|
  definition result.acquisition_date equals |2031-01-14|
  assertion result.authorisation_end_date = |2031-01-15|
  assertion result.acquisition_within_authorisation = true
```

```catala
#[test]
declaration scope Test_LscOwnSharesAuthorisationDuration_Five_Years_Plus_One_Day:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_LscOwnSharesAuthorisationDuration_Five_Years_Plus_One_Day:
  # Art. 146.1.a): el día siguiente al vencimiento excede la duración máxima de cinco años.
  definition result.authorisation_date equals |2026-01-15|
  definition result.acquisition_date equals |2031-01-16|
  assertion result.authorisation_end_date = |2031-01-15|
  assertion result.acquisition_within_authorisation = false
```

```catala
#[test]
declaration scope Test_LscOwnSharesAuthorisationDuration_Acquisition_On_Authorisation_Date:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_LscOwnSharesAuthorisationDuration_Acquisition_On_Authorisation_Date:
  # Art. 146.1.a): la adquisición del mismo día del acuerdo está autorizada por él.
  definition result.authorisation_date equals |2026-01-15|
  definition result.acquisition_date equals |2026-01-15|
  assertion result.acquisition_within_authorisation = true
```

```catala
#[test]
declaration scope Test_LscOwnSharesAuthorisationDuration_Acquisition_Before_Authorisation:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_LscOwnSharesAuthorisationDuration_Acquisition_Before_Authorisation:
  # Art. 146.1.a): una adquisición anterior al acuerdo no está autorizada por la junta general.
  definition result.authorisation_date equals |2026-01-15|
  definition result.acquisition_date equals |2026-01-14|
  assertion result.acquisition_within_authorisation = false
```

```catala
#[test]
declaration scope Test_LscOwnSharesAuthorisationDuration_Leap_Day_Authorisation:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_LscOwnSharesAuthorisationDuration_Leap_Day_Authorisation:
  # Art. 146.1.a) con `Date.add_round_down` (ADR 003 §2.2 y ADR 001, art. 5.1 del Código Civil):
  # el 29 de febrero de 2024 vence el 28 de febrero de 2029, porque 2029 no es bisiesto.
  definition result.authorisation_date equals |2024-02-29|
  definition result.acquisition_date equals |2029-02-28|
  assertion result.authorisation_end_date = |2029-02-28|
  assertion result.acquisition_within_authorisation = true
```

```catala
#[test]
declaration scope Test_LscOwnSharesAuthorisationDuration_Leap_Day_Authorisation_Plus_One_Day:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_LscOwnSharesAuthorisationDuration_Leap_Day_Authorisation_Plus_One_Day:
  # El día siguiente al vencimiento redondeado del 29 de febrero de 2024 queda fuera del plazo.
  definition result.authorisation_date equals |2024-02-29|
  definition result.acquisition_date equals |2029-03-01|
  assertion result.authorisation_end_date = |2029-02-28|
  assertion result.acquisition_within_authorisation = false
```

```catala
#[test]
declaration scope Test_LscOwnSharesAuthorisationDuration_Month_End_Authorisation:
  output result scope Lsc_own_shares.LscOwnSharesAuthorisationDuration

scope Test_LscOwnSharesAuthorisationDuration_Month_End_Authorisation:
  # Fin de mes: el acuerdo de 31 de enero de 2026 vence el 31 de enero de 2031, que existe.
  definition result.authorisation_date equals |2026-01-31|
  definition result.acquisition_date equals |2031-01-31|
  assertion result.authorisation_end_date = |2031-01-31|
  assertion result.acquisition_within_authorisation = true
```

## 4. `LscOwnSharesIndisposableReserve` — art. 148.c)

```catala
#[test]
declaration scope Test_LscOwnSharesIndisposableReserve_Threshold_Zero:
  output result scope Lsc_own_shares.LscOwnSharesIndisposableReserve

scope Test_LscOwnSharesIndisposableReserve_Threshold_Zero:
  # Art. 148.c): con importe computado en el activo de $0.00 la reserva indisponible es $0.00.
  definition result.parent_shares_amount_in_assets equals $0.00
  definition result.shares_still_held equals true
  assertion result.indisposable_reserve_amount = $0.00
```

```catala
#[test]
declaration scope Test_LscOwnSharesIndisposableReserve_Threshold_Zero_Plus_One_Cent:
  output result scope Lsc_own_shares.LscOwnSharesIndisposableReserve

scope Test_LscOwnSharesIndisposableReserve_Threshold_Zero_Plus_One_Cent:
  # Art. 148.c): un céntimo computado en el activo dota la reserva en un céntimo.
  definition result.parent_shares_amount_in_assets equals $0.01
  definition result.shares_still_held equals true
  assertion result.indisposable_reserve_amount = $0.01
```

```catala
#[test]
declaration scope Test_LscOwnSharesIndisposableReserve_Shares_Held:
  output result scope Lsc_own_shares.LscOwnSharesIndisposableReserve

scope Test_LscOwnSharesIndisposableReserve_Shares_Held:
  # Art. 148.c): la reserva es «equivalente al importe … computado en el activo», sin producto ni
  # división que redondear.
  definition result.parent_shares_amount_in_assets equals $1,250.75
  definition result.shares_still_held equals true
  assertion result.indisposable_reserve_amount = $1,250.75
```

```catala
#[test]
declaration scope Test_LscOwnSharesIndisposableReserve_Shares_Sold:
  output result scope Lsc_own_shares.LscOwnSharesIndisposableReserve

scope Test_LscOwnSharesIndisposableReserve_Shares_Sold:
  # Art. 148.c), segundo inciso: la reserva se mantiene «en tanto las participaciones o acciones
  # no sean enajenadas»; enajenadas, no hay reserva que mantener.
  definition result.parent_shares_amount_in_assets equals $1,250.75
  definition result.shares_still_held equals false
  assertion result.indisposable_reserve_amount = $0.00
```

```catala
#[test]
declaration scope Test_LscOwnSharesIndisposableReserve_Negative_Amount_Keeps_Sign:
  output result scope Lsc_own_shares.LscOwnSharesIndisposableReserve

scope Test_LscOwnSharesIndisposableReserve_Negative_Amount_Keeps_Sign:
  # ADR 023 §2: la reserva se mide por el importe computado en el activo, que no es una deducción
  # en cuota y no se acota en $0.00; un importe negativo conserva su signo.
  definition result.parent_shares_amount_in_assets equals -$100.00
  definition result.shares_still_held equals true
  assertion result.indisposable_reserve_amount = -$100.00
```
