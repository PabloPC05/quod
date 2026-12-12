> Module Lsc_profit_sharing_remuneration
> Using Fiscal_types

# W4-LSC-06 — Remuneración de los administradores mediante participación en beneficios y en acciones

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/lsc.json`, ticket `W4-LSC-06`; artículos: LSC 218, LSC 219). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `9f42eb13f494415d4b9d4d2b6dd9e6c34c777b88fc29f8ca6be83cc928f9609a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LscDirectorProfitSharingPercentage:
  # Art. 218.1 y 218.2: los estatutos determinan la participación o el porcentaje máximo; en la
  # sociedad de responsabilidad limitada el porcentaje máximo de participación en ningún caso
  # podrá ser superior al diez por ciento de los beneficios repartibles entre los socios.
  input is_limited_liability_company content boolean
  input statutory_maximum_percentage content decimal
  input general_meeting_percentage content decimal
  internal applicable_percentage content decimal
  output percentage_applicable content decimal
  output statutory_maximum_exceeded content boolean

declaration scope LscDirectorProfitSharingAmount:
  # Art. 218.2 y 218.3: la participación se detrae de los beneficios repartibles entre los socios
  # y, en la sociedad anónima, de los beneficios líquidos una vez cubiertas las atenciones de la
  # reserva legal y de la estatutaria y reconocido a los accionistas un dividendo del cuatro por
  # ciento del valor nominal de las acciones o el tipo más alto que los estatutos hayan
  # establecido.
  input is_limited_liability_company content boolean
  input distributable_profit content money
  input percentage_applicable content decimal
  input legal_reserve_endowment content money
  input statutory_reserve_endowment content money
  input nominal_share_value content money
  input statutory_preferential_dividend_percentage content decimal
  internal priority_dividend_percentage content decimal
  internal profit_available_for_sharing content money
  output priority_dividend_amount content money
  output profit_sharing_amount content money

declaration scope LscShareBasedDirectorRemuneration:
  # Art. 219: la entrega de acciones u opciones sobre acciones o la retribución referenciada al
  # valor de las acciones debe preverse expresamente en los estatutos y su aplicación requiere
  # acuerdo de la junta general, con el número máximo de acciones asignable en cada ejercicio.
  input share_based_remuneration_set_in_bylaws content boolean
  input general_meeting_agreement content boolean
  input maximum_shares_agreed content integer
  input shares_assigned_in_the_year content integer
  internal shares_exceeding_agreed_maximum content integer
  output share_based_remuneration_applicable content boolean
  output shares_exceeding_agreement content integer
```
