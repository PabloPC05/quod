> Using Lsc_profit_sharing_remuneration

# Tests de frontera — `Lsc_profit_sharing_remuneration` (W4-LSC-06, arts. 218 y 219 LSC)

Cubre el porcentaje de participación del art. 218.1 y su tope del diez por ciento en la sociedad de
responsabilidad limitada (art. 218.2), el importe de la participación sobre los beneficios repartibles
de la limitada y sobre los beneficios líquidos de la anónima con las atenciones de las reservas legal
y estatutaria y el dividendo preferente del cuatro por ciento del valor nominal (art. 218.3), y la
retribución en acciones u opciones del art. 219 con el número máximo acordado por la junta general.

Umbrales del texto fijado en `sources/lsc_1_2010/2026/BOE-A-2010-10544.md`:

- `10 %` (art. 218.2, «en ningún caso podrá ser superior al diez por ciento»): se prueba en `9.99 %`,
  `10 %` y `10.01 %`, en el máximo estatutario y en el porcentaje que concreta la junta general.
- `4 %` (art. 218.3, «un dividendo del cuatro por ciento del valor nominal de las acciones o el tipo
  más alto que los estatutos hayan establecido»): se prueba en `3.99 %`, `4 %` y `4.01 %`.
- `$0` (art. 218.3 con beneficio líquido nulo tras cubrir las reservas y art. 219 con cero acciones
  asignadas en el ejercicio): se prueba en `$0.00` y en `$0.01`.

Además se cubre la clase de entrada `negative_money` del ticket, con beneficios repartibles negativos
en los dos tipos sociales.

Los casos del art. 219 miden el exceso **contra el máximo acordado en los dos regímenes**: la falta de
previsión estatutaria o de acuerdo de la junta se publica en `share_based_remuneration_applicable` y no
convierte en exceso nada de lo asignado dentro del máximo (ADR 030 §6.2). El suelo `$0` de la cadena del
art. 218.3 recae sobre la detracción y no sobre el remanente, que conserva su signo (ADR 030 §6.3).

## 1. Art. 218.1 y 218.2 — el porcentaje aplicable y el tope del diez por ciento

```catala
# S.L. con máximo estatutario del 9,99 %: por debajo del tope legal, el porcentaje se aplica tal cual.
#[test]
declaration scope Test_Profit_Sharing_Percentage_Llc_Statutory_999:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Profit_Sharing_Percentage_Llc_Statutory_999:
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 9.99%
  definition result.general_meeting_percentage equals 9.99%
  assertion result.percentage_applicable = 9.99%
  assertion result.statutory_maximum_exceeded = false
```

```catala
# S.L. en el límite: el diez por ciento es válido, no lo excede.
#[test]
declaration scope Test_Profit_Sharing_Percentage_Llc_Statutory_10:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Profit_Sharing_Percentage_Llc_Statutory_10:
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 10%
  definition result.general_meeting_percentage equals 10%
  assertion result.percentage_applicable = 10%
  assertion result.statutory_maximum_exceeded = false
```

```catala
# S.L. un céntimo de punto por encima: el máximo estatutario excede del tope legal y el porcentaje
# aplicable se queda en el diez por ciento.
#[test]
declaration scope Test_Profit_Sharing_Percentage_Llc_Statutory_1001:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Profit_Sharing_Percentage_Llc_Statutory_1001:
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 10.01%
  definition result.general_meeting_percentage equals 10.01%
  assertion result.percentage_applicable = 10%
  assertion result.statutory_maximum_exceeded = true
```

```catala
# S.L. con máximo estatutario del 12 % y acuerdo de la junta del 8 %: rige el acuerdo, que está
# dentro del máximo, y el exceso del máximo sobre el tope legal se publica igualmente.
#[test]
declaration scope Test_Profit_Sharing_Percentage_Llc_Meeting_Below_Statutory:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Profit_Sharing_Percentage_Llc_Meeting_Below_Statutory:
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 12%
  definition result.general_meeting_percentage equals 8%
  assertion result.percentage_applicable = 8%
  assertion result.statutory_maximum_exceeded = true
```

```catala
# Art. 218.1: el acuerdo de la junta por encima del máximo estatutario se reduce al máximo.
#[test]
declaration scope Test_Profit_Sharing_Percentage_Meeting_Above_Statutory:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Profit_Sharing_Percentage_Meeting_Above_Statutory:
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 9.99%
  definition result.general_meeting_percentage equals 10.01%
  assertion result.percentage_applicable = 9.99%
  assertion result.statutory_maximum_exceeded = false
```

```catala
# S.A. con máximo estatutario del 20 %: el tope del diez por ciento no rige fuera de la limitada.
#[test]
declaration scope Test_Profit_Sharing_Percentage_Sa_20:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Profit_Sharing_Percentage_Sa_20:
  definition result.is_limited_liability_company equals false
  definition result.statutory_maximum_percentage equals 20%
  definition result.general_meeting_percentage equals 20%
  assertion result.percentage_applicable = 20%
  assertion result.statutory_maximum_exceeded = false
```

```catala
# S.A. con acuerdo de la junta por encima del máximo: el aplicable es el máximo estatutario.
#[test]
declaration scope Test_Profit_Sharing_Percentage_Sa_Meeting_Above_Statutory:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Profit_Sharing_Percentage_Sa_Meeting_Above_Statutory:
  definition result.is_limited_liability_company equals false
  definition result.statutory_maximum_percentage equals 25%
  definition result.general_meeting_percentage equals 30%
  assertion result.percentage_applicable = 25%
  assertion result.statutory_maximum_exceeded = false
```

```catala
# Suelo del porcentaje: un máximo estatutario del cero por ciento no deja participación.
#[test]
declaration scope Test_Profit_Sharing_Percentage_Zero:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingPercentage

scope Test_Profit_Sharing_Percentage_Zero:
  definition result.is_limited_liability_company equals true
  definition result.statutory_maximum_percentage equals 0%
  definition result.general_meeting_percentage equals 0%
  assertion result.percentage_applicable = 0%
  assertion result.statutory_maximum_exceeded = false
```

## 2. Art. 218.3 — el dividendo preferente del cuatro por ciento del valor nominal

En todos los casos de esta sección el valor nominal de las acciones es `$1,000.00`, los beneficios
repartibles de partida son `$10,000.00`, no hay atenciones de reservas y el porcentaje aplicable es el
diez por ciento.

```catala
# Tipo estatutario del 3,99 %: el suelo legal del cuatro por ciento es el que se reconoce.
#[test]
declaration scope Test_Priority_Dividend_Statutory_Rate_399:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Priority_Dividend_Statutory_Rate_399:
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $10,000.00
  definition result.profit_for_the_year equals $10,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $1,000.00
  definition result.statutory_preferential_dividend_percentage equals 3.99%
  assertion result.priority_dividend_amount = $40.00
  assertion result.profit_sharing_amount = $996.00
```

```catala
# Tipo estatutario del 4 %: coincide con el legal, `$40.00` de dividendo y `$996.00` de participación.
#[test]
declaration scope Test_Priority_Dividend_Statutory_Rate_4:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Priority_Dividend_Statutory_Rate_4:
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $10,000.00
  definition result.profit_for_the_year equals $10,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $1,000.00
  definition result.statutory_preferential_dividend_percentage equals 4%
  assertion result.priority_dividend_amount = $40.00
  assertion result.profit_sharing_amount = $996.00
```

```catala
# Tipo estatutario del 4,01 %: es «el tipo más alto que los estatutos hayan establecido», `$40.10`.
#[test]
declaration scope Test_Priority_Dividend_Statutory_Rate_401:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Priority_Dividend_Statutory_Rate_401:
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $10,000.00
  definition result.profit_for_the_year equals $10,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $1,000.00
  definition result.statutory_preferential_dividend_percentage equals 4.01%
  assertion result.priority_dividend_amount = $40.10
  assertion result.profit_sharing_amount = $995.99
```

```catala
# Tipo estatutario del 6 %: el dividendo es el de los estatutos, `$60.00`.
#[test]
declaration scope Test_Priority_Dividend_Statutory_Rate_6:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Priority_Dividend_Statutory_Rate_6:
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $10,000.00
  definition result.profit_for_the_year equals $10,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $1,000.00
  definition result.statutory_preferential_dividend_percentage equals 6%
  assertion result.priority_dividend_amount = $60.00
  assertion result.profit_sharing_amount = $994.00
```

## 3. Art. 218.3 — las atenciones de las reservas legal y estatutaria

```catala
# Las dos atenciones se cubren antes de detraer la participación: `$5,000.00 − $1,000.00 − $500.00 −
# $400.00 = $3,100.00`, y el diez por ciento es `$310.00`.
#[test]
declaration scope Test_Profit_Sharing_Amount_Reserves_Covered:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Profit_Sharing_Amount_Reserves_Covered:
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $5,000.00
  definition result.profit_for_the_year equals $5,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $1,000.00
  definition result.statutory_reserve_endowment equals $500.00
  definition result.nominal_share_value equals $10,000.00
  definition result.statutory_preferential_dividend_percentage equals 4%
  assertion result.priority_dividend_amount = $400.00
  assertion result.profit_sharing_amount = $310.00
```

```catala
# Las atenciones agotan los beneficios líquidos y dejan el remanente negativo: no hay participación,
# con suelo en `$0.00` (ADR 003 §4.1), y el dividendo preferente se reconoce igual.
#[test]
declaration scope Test_Profit_Sharing_Amount_Reserves_Exhaust_Profit:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Profit_Sharing_Amount_Reserves_Exhaust_Profit:
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $1,000.00
  definition result.profit_for_the_year equals $1,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $600.00
  definition result.statutory_reserve_endowment equals $400.00
  definition result.nominal_share_value equals $1,000.00
  definition result.statutory_preferential_dividend_percentage equals 4%
  assertion result.priority_dividend_amount = $40.00
  assertion result.profit_sharing_amount = $0.00
```

## 4. Art. 218.2 — la base de la sociedad de responsabilidad limitada

```catala
# En la limitada la base son los beneficios repartibles del art. 218.2, sin atenciones previas de
# reservas ni dividendo preferente: el diez por ciento de `$10,000.00` es `$1,000.00`.
#[test]
declaration scope Test_Profit_Sharing_Amount_Llc_Base:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Profit_Sharing_Amount_Llc_Base:
  definition result.is_limited_liability_company equals true
  definition result.distributable_profit equals $10,000.00
  definition result.profit_for_the_year equals $10,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $2,000.00
  definition result.statutory_reserve_endowment equals $1,000.00
  definition result.nominal_share_value equals $1,000.00
  definition result.statutory_preferential_dividend_percentage equals 4%
  assertion result.priority_dividend_amount = $0.00
  assertion result.profit_sharing_amount = $1,000.00
```

## 5. Frontera del `$0` en el importe de la participación

```catala
# Beneficio repartible de `$0.00`: ni dividendo preferente ni participación.
#[test]
declaration scope Test_Profit_Sharing_Amount_Base_0:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Profit_Sharing_Amount_Base_0:
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $0.00
  definition result.profit_for_the_year equals $0.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $0.00
  definition result.statutory_preferential_dividend_percentage equals 4%
  assertion result.priority_dividend_amount = $0.00
  assertion result.profit_sharing_amount = $0.00
```

```catala
# Beneficio repartible de un céntimo: el diez por ciento es un décimo de céntimo y redondea a
# `$0.00`.
#[test]
declaration scope Test_Profit_Sharing_Amount_Base_0_01:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Profit_Sharing_Amount_Base_0_01:
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $0.01
  definition result.profit_for_the_year equals $0.01
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $0.00
  definition result.statutory_preferential_dividend_percentage equals 4%
  assertion result.priority_dividend_amount = $0.00
  assertion result.profit_sharing_amount = $0.00
```

```catala
# El suelo del `$0.00` también en la limitada, con un céntimo de beneficios repartibles.
#[test]
declaration scope Test_Profit_Sharing_Amount_Llc_Base_0_01:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Profit_Sharing_Amount_Llc_Base_0_01:
  definition result.is_limited_liability_company equals true
  definition result.distributable_profit equals $0.01
  definition result.profit_for_the_year equals $0.01
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $0.00
  definition result.statutory_preferential_dividend_percentage equals 4%
  assertion result.priority_dividend_amount = $0.00
  assertion result.profit_sharing_amount = $0.00
```

## 6. Clase de entrada `negative_money` — beneficios repartibles negativos

```catala
# Pérdidas de `-$5,000.00` en la anónima: el remanente del art. 218.3 es negativo y la participación
# se acota en `$0.00`; el importe negativo de entrada se conserva en la base (ADR 023 §2).
#[test]
declaration scope Test_Profit_Sharing_Amount_Negative_Profit_Sa:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Profit_Sharing_Amount_Negative_Profit_Sa:
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals -$5,000.00
  definition result.profit_for_the_year equals -$5,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $1,000.00
  definition result.statutory_preferential_dividend_percentage equals 4%
  assertion result.priority_dividend_amount = $40.00
  assertion result.profit_sharing_amount = $0.00
```

```catala
# Pérdidas de `-$5,000.00` en la limitada: el diez por ciento sería negativo y tampoco hay
# participación que detraer.
#[test]
declaration scope Test_Profit_Sharing_Amount_Negative_Profit_Llc:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Profit_Sharing_Amount_Negative_Profit_Llc:
  definition result.is_limited_liability_company equals true
  definition result.distributable_profit equals -$5,000.00
  definition result.profit_for_the_year equals -$5,000.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $1,000.00
  definition result.statutory_preferential_dividend_percentage equals 4%
  assertion result.priority_dividend_amount = $0.00
  assertion result.profit_sharing_amount = $0.00
```

## 7. Art. 219 — la retribución en acciones y su número máximo acordado

```catala
# Estatutos y acuerdo de la junta: el sistema es aplicable y las acciones asignadas coinciden
# exactamente con el máximo acordado, así que no hay exceso.
#[test]
declaration scope Test_Share_Based_Remuneration_At_Maximum:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Share_Based_Remuneration_At_Maximum:
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 1000
  assertion result.share_based_remuneration_applicable = true
  assertion result.shares_exceeding_agreement = 0
```

```catala
# Una acción por encima del máximo acordado: el exceso del art. 219.2 es de una acción.
#[test]
declaration scope Test_Share_Based_Remuneration_One_Above_Maximum:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Share_Based_Remuneration_One_Above_Maximum:
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 1001
  assertion result.share_based_remuneration_applicable = true
  assertion result.shares_exceeding_agreement = 1
```

```catala
# Una acción por debajo del máximo acordado: no hay exceso.
#[test]
declaration scope Test_Share_Based_Remuneration_One_Below_Maximum:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Share_Based_Remuneration_One_Below_Maximum:
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 999
  assertion result.share_based_remuneration_applicable = true
  assertion result.shares_exceeding_agreement = 0
```

```catala
# Cero acciones asignadas en el ejercicio con acuerdo: la frontera del `$0` del art. 219 no deja
# exceso.
#[test]
declaration scope Test_Share_Based_Remuneration_Zero_Assigned:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Share_Based_Remuneration_Zero_Assigned:
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 500
  definition result.shares_assigned_in_the_year equals 0
  assertion result.share_based_remuneration_applicable = true
  assertion result.shares_exceeding_agreement = 0
```

```catala
# Máximo acordado de cero acciones: cualquier acción asignada en el ejercicio lo excede.
#[test]
declaration scope Test_Share_Based_Remuneration_Zero_Maximum:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Share_Based_Remuneration_Zero_Maximum:
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 0
  definition result.shares_assigned_in_the_year equals 10
  assertion result.share_based_remuneration_applicable = true
  assertion result.shares_exceeding_agreement = 10
```

```catala
# Exceso sobre el máximo acordado en el régimen aplicable: 1.200 acciones asignadas contra un máximo
# de 1.000 son 200 de exceso (ADR 030 §6.2).
#[test]
declaration scope Test_Share_Based_Remuneration_Above_Maximum:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Share_Based_Remuneration_Above_Maximum:
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 1200
  assertion result.share_based_remuneration_applicable = true
  assertion result.shares_exceeding_agreement = 200
```

```catala
# Sin acuerdo de la junta el sistema no es aplicable, pero no hay exceso que contar: el exceso se mide
# siempre contra el máximo acordado y las 100 acciones asignadas no lo superan. El hecho se publica en
# `share_based_remuneration_applicable` (ADR 030 §6.2).
#[test]
declaration scope Test_Share_Based_Remuneration_No_Agreement:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Share_Based_Remuneration_No_Agreement:
  definition result.share_based_remuneration_set_in_bylaws equals true
  definition result.general_meeting_agreement equals false
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 100
  assertion result.share_based_remuneration_applicable = false
  assertion result.shares_exceeding_agreement = 0
```

```catala
# Sin previsión estatutaria tampoco es aplicable, y las 50 acciones asignadas contra un máximo acordado
# de 1.000 no exceden de él: cero excesos (ADR 030 §6.2).
#[test]
declaration scope Test_Share_Based_Remuneration_No_Bylaws:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Share_Based_Remuneration_No_Bylaws:
  definition result.share_based_remuneration_set_in_bylaws equals false
  definition result.general_meeting_agreement equals true
  definition result.maximum_shares_agreed equals 1000
  definition result.shares_assigned_in_the_year equals 50
  assertion result.share_based_remuneration_applicable = false
  assertion result.shares_exceeding_agreement = 0
```

```catala
# Sin acuerdo y sin acciones asignadas: cero excesos.
#[test]
declaration scope Test_Share_Based_Remuneration_No_Agreement_Zero_Assigned:
  output result scope Lsc_profit_sharing_remuneration.LscShareBasedDirectorRemuneration

scope Test_Share_Based_Remuneration_No_Agreement_Zero_Assigned:
  definition result.share_based_remuneration_set_in_bylaws equals false
  definition result.general_meeting_agreement equals false
  definition result.maximum_shares_agreed equals 0
  definition result.shares_assigned_in_the_year equals 0
  assertion result.share_based_remuneration_applicable = false
  assertion result.shares_exceeding_agreement = 0
```

```catala
# Art. 218.3: la base son los beneficios líquidos **del ejercicio**, no el máximo distribuible del
# art. 273.2. Con el ejercicio en $0,00 y $200.000,00 de reservas de libre disposición, el máximo
# distribuible es $200.000,00 y el diez por ciento de él serían $20.000,00; la participación es
# $0,00 porque el dividendo preferente ($100.000,00 × 4 % = $4.000,00) ya agota un beneficio que el
# ejercicio no ha generado (ADR 047).
#[test]
declaration scope Test_Profit_Sharing_Zero_Year_Profit_With_Free_Reserves:
  output result scope Lsc_profit_sharing_remuneration.LscDirectorProfitSharingAmount

scope Test_Profit_Sharing_Zero_Year_Profit_With_Free_Reserves:
  definition result.is_limited_liability_company equals false
  definition result.distributable_profit equals $200,000.00
  definition result.profit_for_the_year equals $0.00
  definition result.percentage_applicable equals 10%
  definition result.legal_reserve_endowment equals $0.00
  definition result.statutory_reserve_endowment equals $0.00
  definition result.nominal_share_value equals $100,000.00
  definition result.statutory_preferential_dividend_percentage equals 0%
  assertion result.priority_dividend_amount = $4,000.00
  assertion result.profit_sharing_amount = $0.00
```
