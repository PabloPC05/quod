> Using Bizkaia_business_investment_deductions

# Tests (Oracle) — W2-BI-24 Participación de los trabajadores, inversión en pymes y Fondos Europeos (arts. 89, 90 y 90 bis)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada no reproducen la Norma Foral, y se escala con el cierre JSON del
ticket.

Texto fijado: `sources/ccaa/2026/bizkaia/NF-13-2013.md` (texto derivado del PDF oficial
`sources/ccaa/2026/bizkaia/NF-13-2013_consolidada_2026-01-01.pdf`, SHA-256 `2b7cc6bf5473…`,
consolidado a 2026-01-01; ADR 008), **artículos 89, 90 y 90 bis** completos (líneas 2554-2580,
2582-2630 y 2632-2650). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/bizkaia.json`, con huella
`9e363cfe5223d26f3d8e46cabbfc2fbef4aa29207c1c66fad40e082e48753dfd`.

## 0. Texto del artículo (cita literal)

###### Artículo 89. Deducción por participación de los trabajadores en la empresa.

```text
1. Las personas contribuyentes podrán aplicar una deducción del 10 por 100, con un límite anual máximo de 1.200 euros y del 15 por 100, con el límite de 1.800 euros si son mujeres, de las cantidades satisfechas en metálico en el período impositivo destinadas a la adquisición o suscripción de acciones o participaciones en la entidad o en cualquiera del grupo de sociedades, en la que prestan sus servicios como personas trabajadoras.

3. Asimismo, las personas contribuyentes podrán aplicar una deducción del 10 por 100, con un límite anual máximo de 6.000 euros y del 15 por 100, con un límite de 9.000 euros si son mujeres, de las cantidades satisfechas en metálico en el período impositivo, provenientes de préstamos de Fondos constituidos por las Administraciones Públicas vascas, que se destinen a la adquisición o suscripción de acciones o participaciones en la entidad o en cualquiera del grupo de sociedades, en la que prestan sus servicios como personas trabajadoras.

Los valores objeto de adquisición o suscripción no deben estar admitidos a negociación en ninguno de los mercados regulados y las entidades a las que pertenezcan deben tener la consideración de micro, pequeña o mediana empresa, según lo previsto en la Norma Foral del Impuesto sobre Sociedades.

Reglamentariamente se podrán establecer requisitos adicionales para la aplicación de la deducción contemplada en este apartado.
```

###### Artículo 90. Deducción por inversión en microempresas, pequeñas o medianas empresas de nueva o reciente creación, innovadoras o vinculadas con la economía plateada.

```text
1. Las personas contribuyentes podrán aplicar una deducción del 25 por 100 y del 30 por 100 si son mujeres, de las cantidades satisfechas por la suscripción o adquisición de acciones o participaciones en empresas que tengan la consideración de microempresa, pequeña o mediana empresa conforme a lo dispuesto en el artículo 13 de la Norma Foral del Impuesto sobre Sociedades, pudiendo, además de la aportación temporal al capital, aportar sus conocimientos empresariales o profesionales adecuados para el desarrollo de la entidad en la que invierten, en los términos que establezca el acuerdo de inversión entre el o la contribuyente y la entidad.

2. La deducción establecida en el apartado anterior será del 35 por 100 y del 40 por 100 para las mujeres, de las cantidades satisfechas, cuando se trate de la suscripción o adquisición de acciones o participaciones de empresas innovadoras o de aquellas cuyo objeto social se encuentre directamente vinculado con la economía plateada, que tengan la consideración de microempresa, pequeña o mediana empresa conforme a lo dispuesto en el artículo 13 de la Norma Foral del Impuesto sobre Sociedades.

3. La base de la deducción a que se refieren los apartados anteriores de este artículo estará formada por el valor de adquisición de las acciones o participaciones adquiridas o suscritas dentro del período impositivo, sin que puedan formar parte de la misma el valor de adquisición de las acciones o participaciones que impliquen una participación en el capital de la entidad superior al 25 por 100, tomando en consideración la totalidad de las acciones o participaciones poseídas por el o la contribuyente y las personas o entidades vinculadas con el mismo en los términos previstos en el artículo 42.3 de la Norma Foral del Impuesto sobre Sociedades.

7. La cantidad máxima deducible en el período impositivo no podrá superar el 20 por 100 de la base liquidable correspondiente al o a la contribuyente, sin que los mismos fondos puedan dar derecho a deducción en más de una persona o entidad.
```

###### Artículo 90 bis. Deducción por inversión en Fondos Europeos para el impulso de la innovación.

```text
1. Los y las contribuyentes podrán aplicar una deducción del 15 por ciento de las cantidades satisfechas en el período impositivo, destinadas a la adquisición de participaciones de Fondos europeos para el impulso a la innovación que cumplan los requisitos previstos en el artículo 4 de la Norma Foral 02/2018, de 21 de marzo.

2. La deducción a que se refiere el apartado anterior no podrá superar la cantidad de 750 euros anuales.
```

## 1. La regla de cálculo que se deduce de cada artículo

Las tres deducciones son un porcentaje de un importe satisfecho, con un tope anual y con un tipo
distinto para las mujeres. La cadena se hace en `decimal` y se convierte a `money` una sola vez, al
final (ADR 003 §3.d: la AEAT arrastra la cadena exacta y redondea en el último paso al céntimo más
próximo, **mitad al alza**; no trunca), y el resultado se acota en `$0` (ADR 003 §4.1).

| Scope | Tipo | Tope anual | Base |
| :--- | :--- | :--- | :--- |
| `BizkaiaWorkerParticipationDeduction` (art. 89.1) | 10 % — 15 % mujer | 1.200,00 — 1.800,00 mujer | `cash_paid_for_shares` sin `financed_by_basque_public_funds` |
| `BizkaiaWorkerParticipationDeduction` (art. 89.3) | 10 % — 15 % mujer | 6.000,00 — 9.000,00 mujer | `cash_paid_for_shares` con `financed_by_basque_public_funds` |
| `BizkaiaNewCompanyInvestmentDeduction` (art. 90.1) | 25 % — 30 % mujer | sin tope en el scope (art. 90.7: 20 % de la base liquidable, fuera de la metadata) | `acquisition_value_of_shares` − `shares_over_25_percent_of_capital`, acotada en 0 |
| `BizkaiaNewCompanyInvestmentDeduction` (art. 90.2) | 35 % — 40 % mujer | idem | idem, con `innovative_or_silver_economy_company` |
| `BizkaiaEuropeanFundsDeduction` (art. 90 bis) | 15 % | 750,00 | `amounts_paid_for_fund_units` |

D = max(0, min(tipo × base, tope)), con el tipo y el tope elegidos por `taxpayer_is_woman` (art. 89.1,
89.3, 90.1 y 90.2: «y del 15 por 100 … si son mujeres», «y del 30 por 100 si son mujeres», «y del 40
por 100 para las mujeres») y por `financed_by_basque_public_funds` (art. 89.3, una base distinta con
sus propios topes, no una suma). Un tope de 1.200,00 euros se alcanza con 12.000,00 de base al 10 %
(12.000,00 × 0,10 = 1.200,00), uno de 1.800,00 con 12.000,00 al 15 %, uno de 6.000,00 con 60.000,00 al
10 %, uno de 9.000,00 con 60.000,00 al 15 % y uno de 750,00 con 5.000,00 al 15 %: ahí están las tres
posiciones de cada frontera.

## 2. Art. 89.1 — recursos propios: 10 % / 1.200,00 y 15 % / 1.800,00 para mujeres

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Zero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Zero:
  # Art. 89.1 sin cantidades satisfechas: 0,00 x 10 % = 0,00 y el tope de 1.200,00 no interviene.
  definition result.cash_paid_for_shares equals $0.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_One_Cent:
  # El centimo inferior: 0,01 x 10 % = 0,001, que redondeado al centimo mas proximo es 0,00 (el
  # 0,001 no llega al medio centimo). No hay tope en juego.
  definition result.cash_paid_for_shares equals $0.01
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Intermediate:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Intermediate:
  # Caso de control del 10 por 100: 366,67 x 0,10 = 36,667 -> 36,67 al centimo mas proximo.
  definition result.cash_paid_for_shares equals $366.67
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $36.67
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Rounding_Half_Up:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Rounding_Half_Up:
  # Discriminador del redondeo unico (ADR 003 §3.d): 10.000,05 x 0,10 = 1.000,005 exacto, que es un
  # medio centimo justo. Mitad al alza da 1.000,01; el truncamiento daria 1.000,00.
  definition result.cash_paid_for_shares equals $10,000.05
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $1,000.01
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Under_Cap_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Under_Cap_One_Cent:
  # Frontera inferior del tope de 1.200,00: 11.999,90 x 0,10 = 1.199,99, un centimo por debajo del
  # limite legal, que por tanto no interviene.
  definition result.cash_paid_for_shares equals $11,999.90
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $1,199.99
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Cap_Exact:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Cap_Exact:
  # El tope en su punto exacto: 12.000,00 x 0,10 = 1.200,00, igual al limite anual maximo del art.
  # 89.1. El limite se alcanza pero no se supera.
  definition result.cash_paid_for_shares equals $12,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Over_Cap_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Over_Cap_One_Cent:
  # Frontera superior: 12.000,10 x 0,10 = 1.200,01, que el tope del art. 89.1 recorta a 1.200,00.
  definition result.cash_paid_for_shares equals $12,000.10
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Far_Over_Cap:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Far_Over_Cap:
  # 15.000,00 x 0,10 = 1.500,00 -> tope 1.200,00. El tope es anual y absoluto, no proporcional.
  definition result.cash_paid_for_shares equals $15,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Control:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Control:
  # Caso de control por debajo del tope: 10.000,00 x 0,10 = 1.000,00.
  definition result.cash_paid_for_shares equals $10,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Small_Above_Thousand_Two_Hundred:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Small_Above_Thousand_Two_Hundred:
  # Base pequena, cien veces menor que el punto en que el tope muerde: 1.200,01 x 0,10 = 120,001
  # -> 120,00. El limite de 1.200,00 no tiene nada que ver con el importe satisfecho.
  definition result.cash_paid_for_shares equals $1,200.01
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Just_Below_Cap_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Just_Below_Cap_Literal:
  # Importe satisfecho por debajo del limite y uno por encima, con el mismo resultado por el 10 por
  # 100: 1.199,99 x 0,10 = 119,999 -> 120,00 (redondeo mitad al alza sobre el producto exacto).
  definition result.cash_paid_for_shares equals $1,199.99
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Zero_Thousand_Eight_Hundred_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Zero_Thousand_Eight_Hundred_Literal:
  # Base de 1.800,00 con el tipo del 10 por 100: 180,00. El limite de 1.800,00 es solo de las
  # mujeres (art. 89.1), asi que aqui no se aplica.
  definition result.cash_paid_for_shares equals $1,800.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Six_Thousand_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Six_Thousand_Literal:
  # 6.000,00 x 0,10 = 600,00: los topes de 6.000,00 y 9.000,00 son del apartado 3 (prestamos de
  # Fondos de las Administraciones Publicas vascas) y no alcanzan a las cantidades propias.
  definition result.cash_paid_for_shares equals $6,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Six_Thousand_One_Cent_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Six_Thousand_One_Cent_Literal:
  # 6.000,01 x 0,10 = 600,001 -> 600,00.
  definition result.cash_paid_for_shares equals $6,000.01
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Nine_Thousand_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Nine_Thousand_Literal:
  # 9.000,00 x 0,10 = 900,00, con el tipo de las personas no mujeres del apartado 1.
  definition result.cash_paid_for_shares equals $9,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Nine_Thousand_One_Cent_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Nine_Thousand_One_Cent_Literal:
  # 9.000,01 x 0,10 = 900,001 -> 900,00.
  definition result.cash_paid_for_shares equals $9,000.01
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Seven_Fifty_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Seven_Fifty_Literal:
  # 750,00 x 0,10 = 75,00: el limite de 750,00 es del art. 90 bis y no tiene nada que ver con el
  # art. 89.1, que topa en 1.200,00.
  definition result.cash_paid_for_shares equals $750.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Seven_Fifty_One_Cent_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Own_Seven_Fifty_One_Cent_Literal:
  # 750,01 x 0,10 = 75,001 -> 75,00.
  definition result.cash_paid_for_shares equals $750.01
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $75.00
```

## 3. Art. 89.1 — el tipo y el tope de las mujeres: 15 % con 1.800,00

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Zero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Zero:
  # 0,00 x 15 % = 0,00 y el tope de 1.800,00 no interviene.
  definition result.cash_paid_for_shares equals $0.00
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Control:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Control:
  # El mismo importe que el caso de control del 10 por 100, con el 15 por 100 del art. 89.1:
  # 10.000,00 x 0,15 = 1.500,00, por debajo del tope de 1.800,00.
  definition result.cash_paid_for_shares equals $10,000.00
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Rounding_Half_Up:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Rounding_Half_Up:
  # 10.000,10 x 0,15 = 1.500,015 exacto: medio centimo al alza -> 1.500,02. El truncamiento daria
  # 1.500,01.
  definition result.cash_paid_for_shares equals $10,000.10
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $1,500.02
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Under_Cap_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Under_Cap_One_Cent:
  # Frontera inferior del tope de 1.800,00 al 15 por 100: 11.999,93 x 0,15 = 1.799,9895 ->
  # 1.799,99, un centimo por debajo del limite.
  definition result.cash_paid_for_shares equals $11,999.93
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $1,799.99
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Cap_Exact:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Cap_Exact:
  # El tope de 1.800,00 en su punto exacto: 12.000,00 x 0,15 = 1.800,00.
  definition result.cash_paid_for_shares equals $12,000.00
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Over_Cap_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Over_Cap_One_Cent:
  # Frontera superior: 12.000,07 x 0,15 = 1.800,0105 -> 1.800,01, que el tope recorta a 1.800,00.
  definition result.cash_paid_for_shares equals $12,000.07
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Far_Over_Cap:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Far_Over_Cap:
  # 20.000,00 x 0,15 = 3.000,00 -> tope 1.800,00.
  definition result.cash_paid_for_shares equals $20,000.00
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Small_Base:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Woman_Small_Base:
  # 1.800,01 x 0,15 = 270,0015 -> 270,00: el importe satisfecho igual al tope no agota el tope,
  # que se mide sobre la deduccion y no sobre la base.
  definition result.cash_paid_for_shares equals $1,800.01
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $270.00
```

## 4. Art. 89.3 — préstamos de Fondos de las Administraciones Públicas vascas: 10 % / 6.000,00 y 15 % / 9.000,00

El apartado 3 es una base distinta con sus propios topes; no se suma a la del apartado 1.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Zero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Zero:
  # 0,00 x 10 % = 0,00 con el tope de 6.000,00 del art. 89.3.
  definition result.cash_paid_for_shares equals $0.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Rounding_Half_Up:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Rounding_Half_Up:
  # 50.000,05 x 0,10 = 5.000,005 exacto: medio centimo al alza -> 5.000,01, por debajo del tope.
  definition result.cash_paid_for_shares equals $50,000.05
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $5,000.01
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Small_Base:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Small_Base:
  # 6.000,01 x 0,10 = 600,001 -> 600,00: con el apartado 3 el tope no muerde hasta 60.000,00, diez
  # veces mas que en el apartado 1.
  definition result.cash_paid_for_shares equals $6,000.01
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Under_Cap_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Under_Cap_One_Cent:
  # Frontera inferior del tope de 6.000,00: 59.999,90 x 0,10 = 5.999,99.
  definition result.cash_paid_for_shares equals $59,999.90
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $5,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Cap_Exact:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Cap_Exact:
  # El tope de 6.000,00 en su punto exacto: 60.000,00 x 0,10 = 6.000,00.
  definition result.cash_paid_for_shares equals $60,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Over_Cap_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Over_Cap_One_Cent:
  # Frontera superior: 60.000,10 x 0,10 = 6.000,01, recortado a 6.000,00 por el tope del art. 89.3.
  definition result.cash_paid_for_shares equals $60,000.10
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Far_Over_Cap:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Far_Over_Cap:
  # 100.000,00 x 0,10 = 10.000,00 -> tope 6.000,00.
  definition result.cash_paid_for_shares equals $100,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Six_Thousand_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Six_Thousand_Literal:
  # Mismo importe que en el apartado 1, ahora con la financiacion publica: 6.000,00 x 0,10 = 600,00
  # igual que antes; los dos apartados solo se distinguen cuando el tope muerde.
  definition result.cash_paid_for_shares equals $6,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Zero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Zero:
  # 0,00 x 15 % = 0,00 con el tope de 9.000,00 del art. 89.3 para las mujeres.
  definition result.cash_paid_for_shares equals $0.00
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Control:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Control:
  # 40.000,00 x 0,15 = 6.000,00, por debajo del tope de 9.000,00.
  definition result.cash_paid_for_shares equals $40,000.00
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Small_Base:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Small_Base:
  # 9.000,01 x 0,15 = 1.350,0015 -> 1.350,00.
  definition result.cash_paid_for_shares equals $9,000.01
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Under_Cap_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Under_Cap_One_Cent:
  # Frontera inferior del tope de 9.000,00 al 15 por 100: 59.999,93 x 0,15 = 8.999,9895 ->
  # 8.999,99.
  definition result.cash_paid_for_shares equals $59,999.93
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $8,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Cap_Exact:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Cap_Exact:
  # El tope de 9.000,00 en su punto exacto: 60.000,00 x 0,15 = 9.000,00.
  definition result.cash_paid_for_shares equals $60,000.00
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Over_Cap_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Over_Cap_One_Cent:
  # Frontera superior: 60.000,07 x 0,15 = 9.000,0105 -> 9.000,01, recortado a 9.000,00.
  definition result.cash_paid_for_shares equals $60,000.07
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Far_Over_Cap:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Public_Funds_Woman_Far_Over_Cap:
  # 120.000,00 x 0,15 = 18.000,00 -> tope 9.000,00: el tope de las mujeres duplica el general, no
  # lo suma.
  definition result.cash_paid_for_shares equals $120,000.00
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $9,000.00
```

## 5. Art. 90.1 y 90.2 — inversión en pymes: 25 % / 30 %, y 35 % / 40 % si son innovadoras o de economía plateada

Regla: base = `acquisition_value_of_shares` − `shares_over_25_percent_of_capital`, acotada en 0 (art.
90.3 excluye de la base el valor de adquisición de las participaciones que impliquen más del 25 % del
capital); el tipo lo eligen `taxpayer_is_woman` y `innovative_or_silver_economy_company`. El tope del
20 % de la base liquidable (art. 90.7) no llega a la metadata congelada: es un límite de cuota, no de
esta deducción, y va en `global_caps`.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Zero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Zero:
  # Art. 90.1 y 90.3 sin inversion: base 0,00 - 0,00 = 0,00 y 0,00 x 25 % = 0,00.
  definition result.acquisition_value_of_shares equals $0.00
  definition result.shares_over_25_percent_of_capital equals $0.00
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_One_Cent:
  # 0,01 x 25 % = 0,0025 -> 0,00 al centimo mas proximo.
  definition result.acquisition_value_of_shares equals $0.01
  definition result.shares_over_25_percent_of_capital equals $0.00
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Twenty_Five:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Twenty_Five:
  # Caso de control del 25 por 100 (art. 90.1): base 10.000,00, 10.000,00 x 0,25 = 2.500,00.
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.shares_over_25_percent_of_capital equals $0.00
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $2,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Twenty_Five_Half_Up:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Twenty_Five_Half_Up:
  # 10.000,02 x 0,25 = 2.500,005 exacto: medio centimo al alza -> 2.500,01.
  definition result.acquisition_value_of_shares equals $10,000.02
  definition result.shares_over_25_percent_of_capital equals $0.00
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $2,500.01
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Thirty:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Thirty:
  # El 30 por 100 de las mujeres (art. 90.1): 10.000,00 x 0,30 = 3.000,00.
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.shares_over_25_percent_of_capital equals $0.00
  definition result.taxpayer_is_woman equals true
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Thirty_With_Exclusion:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Thirty_With_Exclusion:
  # Art. 90.3 antes del tipo: 10.000,00 - 1.666,65 = 8.333,35 de base; 8.333,35 x 0,30 = 2.500,005
  # -> 2.500,01 (medio centimo al alza).
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.shares_over_25_percent_of_capital equals $1,666.65
  definition result.taxpayer_is_woman equals true
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $2,500.01
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Thirty_Five:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Thirty_Five:
  # El 35 por 100 de las innovadoras (art. 90.2): 10.000,00 x 0,35 = 3.500,00.
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.shares_over_25_percent_of_capital equals $0.00
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals true
  assertion result.new_company_investment_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Thirty_Five_Half_Up:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Thirty_Five_Half_Up:
  # Base 10.000,00 - 2.857,10 = 7.142,90; 7.142,90 x 0,35 = 2.500,015 -> 2.500,02.
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.shares_over_25_percent_of_capital equals $2,857.10
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals true
  assertion result.new_company_investment_deduction = $2,500.02
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Forty:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Forty:
  # El 40 por 100 de las mujeres en innovadoras (art. 90.2): 10.000,00 x 0,40 = 4.000,00.
  definition result.acquisition_value_of_shares equals $10,000.00
  definition result.shares_over_25_percent_of_capital equals $0.00
  definition result.taxpayer_is_woman equals true
  definition result.innovative_or_silver_economy_company equals true
  assertion result.new_company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Forty_Large:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Forty_Large:
  # 20.000,00 x 0,40 = 8.000,00: el scope no aplica el tope del art. 90.7 (20 por 100 de la base
  # liquidable), que no esta en la metadata congelada.
  definition result.acquisition_value_of_shares equals $20,000.00
  definition result.shares_over_25_percent_of_capital equals $0.00
  definition result.taxpayer_is_woman equals true
  definition result.innovative_or_silver_economy_company equals true
  assertion result.new_company_investment_deduction = $8,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Forty_Small_Base:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Forty_Small_Base:
  # 6.250,03 x 0,40 = 2.500,012 -> 2.500,01.
  definition result.acquisition_value_of_shares equals $6,250.03
  definition result.shares_over_25_percent_of_capital equals $0.00
  definition result.taxpayer_is_woman equals true
  definition result.innovative_or_silver_economy_company equals true
  assertion result.new_company_investment_deduction = $2,500.01
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Exclusion_Collapses_Base:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Exclusion_Collapses_Base:
  # Art. 90.3 con toda la inversion por encima del 25 por 100 del capital: base 100.000,00 -
  # 100.000,00 = 0,00 y la deduccion es 0,00 aunque se hayan satisfecho 100.000,00.
  definition result.acquisition_value_of_shares equals $100,000.00
  definition result.shares_over_25_percent_of_capital equals $100,000.00
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Exclusion_Leaves_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Exclusion_Leaves_One_Cent:
  # Un centimo de base despues de la exclusion: 100.000,00 - 99.999,99 = 0,01; 0,01 x 0,25 = 0,0025
  # -> 0,00. La exclusion no deja deduccion residual por debajo del medio centimo.
  definition result.acquisition_value_of_shares equals $100,000.00
  definition result.shares_over_25_percent_of_capital equals $99,999.99
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Exclusion_Above_Acquisition:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Exclusion_Above_Acquisition:
  # Base negativa: 100.000,00 - 100.000,01 = -0,01. El suelo en $0 (ADR 003 §4.1) la deja en 0,00
  # y no devuelve una deduccion negativa.
  definition result.acquisition_value_of_shares equals $100,000.00
  definition result.shares_over_25_percent_of_capital equals $100,000.01
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Exclusion_Partial:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Exclusion_Partial:
  # Art. 90.3 con exclusion parcial y el tipo general: 50.000,00 - 20.000,00 = 30.000,00 de base;
  # 30.000,00 x 0,25 = 7.500,00.
  definition result.acquisition_value_of_shares equals $50,000.00
  definition result.shares_over_25_percent_of_capital equals $20,000.00
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Exclusion_Partial_Forty:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Exclusion_Partial_Forty:
  # La misma base de 30.000,00 con el 40 por 100: 30.000,00 x 0,40 = 12.000,00.
  definition result.acquisition_value_of_shares equals $50,000.00
  definition result.shares_over_25_percent_of_capital equals $20,000.00
  definition result.taxpayer_is_woman equals true
  definition result.innovative_or_silver_economy_company equals true
  assertion result.new_company_investment_deduction = $12,000.00
```

## 6. Art. 90 bis — Fondos Europeos para el impulso de la innovación: 15 % con 750,00 anuales

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Zero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Zero:
  # Art. 90 bis.1 sin cantidades satisfechas: 0,00 x 15 % = 0,00 y el tope de 750,00 no interviene.
  definition result.amounts_paid_for_fund_units equals $0.00
  assertion result.european_funds_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_One_Cent:
  # 0,01 x 0,15 = 0,0015 -> 0,00.
  definition result.amounts_paid_for_fund_units equals $0.01
  assertion result.european_funds_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Small:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Small:
  # 749,99 x 0,15 = 112,4985 -> 112,50 al centimo mas proximo.
  definition result.amounts_paid_for_fund_units equals $749.99
  assertion result.european_funds_deduction = $112.50
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Seven_Fifty_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Seven_Fifty_Literal:
  # 750,00 x 0,15 = 112,50: el tope de 750,00 es sobre la deduccion, no sobre la base.
  definition result.amounts_paid_for_fund_units equals $750.00
  assertion result.european_funds_deduction = $112.50
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Seven_Fifty_One_Cent_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Seven_Fifty_One_Cent_Literal:
  # 750,01 x 0,15 = 112,5015 -> 112,50.
  definition result.amounts_paid_for_fund_units equals $750.01
  assertion result.european_funds_deduction = $112.50
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Twelve_Hundred_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Twelve_Hundred_Literal:
  # 1.200,00 x 0,15 = 180,00: los topes de 1.200,00 y 1.800,00 son del art. 89 y no alcanzan a los
  # Fondos Europeos, que topan en 750,00.
  definition result.amounts_paid_for_fund_units equals $1,200.00
  assertion result.european_funds_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Rounding_Half_Up:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Rounding_Half_Up:
  # 1.000,10 x 0,15 = 150,015 exacto: medio centimo al alza -> 150,02; el truncamiento daria
  # 150,01.
  definition result.amounts_paid_for_fund_units equals $1,000.10
  assertion result.european_funds_deduction = $150.02
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Under_Cap_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Under_Cap_One_Cent:
  # Frontera inferior del tope de 750,00: 4.999,93 x 0,15 = 749,9895 -> 749,99, un centimo por
  # debajo del limite.
  definition result.amounts_paid_for_fund_units equals $4,999.93
  assertion result.european_funds_deduction = $749.99
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Cap_Exact:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Cap_Exact:
  # El tope de 750,00 en su punto exacto: 5.000,00 x 0,15 = 750,00, «no podra superar la cantidad
  # de 750 euros anuales» (art. 90 bis.2), que admite el igual.
  definition result.amounts_paid_for_fund_units equals $5,000.00
  assertion result.european_funds_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Over_Cap_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Over_Cap_One_Cent:
  # Frontera superior: 5.000,07 x 0,15 = 750,0105 -> 750,01, recortado a 750,00 por el art. 90
  # bis.2.
  definition result.amounts_paid_for_fund_units equals $5,000.07
  assertion result.european_funds_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Far_Over_Cap:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Far_Over_Cap:
  # 10.000,00 x 0,15 = 1.500,00 -> tope 750,00.
  definition result.amounts_paid_for_fund_units equals $10,000.00
  assertion result.european_funds_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Six_Thousand_Literal:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Six_Thousand_Literal:
  # 6.000,00 x 0,15 = 900,00 -> tope 750,00; el tope de 6.000,00 del art. 89.3 no aplica aqui.
  definition result.amounts_paid_for_fund_units equals $6,000.00
  assertion result.european_funds_deduction = $750.00
```

## 7. Clase `negative_money`: un importe negativo literal no produce una deducción negativa

Las tres deducciones se acotan en `$0` (ADR 003 §4.1: solo se acota donde la ley lo dice, y el art.
89, el art. 90 y el art. 90 bis hablan de una deducción que se aplica sobre cantidades satisfechas, de
modo que una base negativa es dato fuera de dominio del llamador). Los casos fijan el suelo con el
importe negativo literal de cada scope.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Negative:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Negative:
  # -1.000,00 x 0,10 = -100,00 -> suelo en 0,00, nunca -$0.00.
  definition result.cash_paid_for_shares equals -$1,000.00
  definition result.taxpayer_is_woman equals false
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Negative_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Negative_One_Cent:
  # -0,01 x 0,15 = -0,0015 -> 0,00 por el suelo.
  definition result.cash_paid_for_shares equals -$0.01
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals true
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_Participation_Negative_Large_Woman:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction
scope Test_Oracle_Bizkaia_W2BI24_Participation_Negative_Large_Woman:
  # -25.000,00 x 0,15 = -3.750,00 -> 0,00 por el suelo.
  definition result.cash_paid_for_shares equals -$25,000.00
  definition result.taxpayer_is_woman equals true
  definition result.financed_by_basque_public_funds equals false
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Negative:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Negative:
  # Base -5.000,00 - 0,00 = -5.000,00; -5.000,00 x 0,25 = -1.250,00 -> 0,00.
  definition result.acquisition_value_of_shares equals -$5,000.00
  definition result.shares_over_25_percent_of_capital equals $0.00
  definition result.taxpayer_is_woman equals false
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Negative_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Negative_One_Cent:
  # -0,01 x 0,40 = -0,004 -> 0,00 por el suelo.
  definition result.acquisition_value_of_shares equals -$0.01
  definition result.shares_over_25_percent_of_capital equals $0.00
  definition result.taxpayer_is_woman equals true
  definition result.innovative_or_silver_economy_company equals true
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_New_Company_Negative_Woman:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_Oracle_Bizkaia_W2BI24_New_Company_Negative_Woman:
  # -1.000,00 x 0,30 = -300,00 -> 0,00.
  definition result.acquisition_value_of_shares equals -$1,000.00
  definition result.shares_over_25_percent_of_capital equals $0.00
  definition result.taxpayer_is_woman equals true
  definition result.innovative_or_silver_economy_company equals false
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Negative:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Negative:
  # -1.000,00 x 0,15 = -150,00 -> 0,00 por el suelo.
  definition result.amounts_paid_for_fund_units equals -$1,000.00
  assertion result.european_funds_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Negative_One_Cent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction
scope Test_Oracle_Bizkaia_W2BI24_European_Funds_Negative_One_Cent:
  # -0,01 x 0,15 = -0,0015 -> 0,00 por el suelo.
  definition result.amounts_paid_for_fund_units equals -$0.01
  assertion result.european_funds_deduction = $0.00
```

## 8. Lo que este fichero no puede probar con la metadata congelada

- **Requisitos del art. 89.2 y del art. 90.4 a 90.6** (valores no admitidos a negociación, tamaño de
  empresa, oferta a todos los trabajadores, 5 % de participación familiar, permanencia de cinco años,
  forma societaria, certificación de la entidad): son hechos que el llamador acredita. La spec
  congelada no recibe ningún booleano de requisitos y este fichero no puede probar sus fronteras. Es
  una limitación de cobertura, no un fallo del módulo.
- **Art. 90.7, tope del 20 por 100 de la base liquidable** y **art. 90.3, participación superior al 25
  por 100 del capital**: el 20 por 100 no llega a la metadata (va en `global_caps`) y el 25 por 100
  llega ya convertido en el importe a excluir (`shares_over_25_percent_of_capital`), de modo que la
  frontera del porcentaje de capital no es observable desde el scope; aquí se prueban sus
  consecuencias en dinero (base 0, base de un céntimo y exclusión mayor que la inversión).
- **Art. 89.4, 90.9 y 90 bis.5**: la opción se ejercita con la presentación de la declaración y el
  llamador entrega `$0` en la deducción que no se ejercite; no hay `label` ni `exception` que probar
  en este ticket.
