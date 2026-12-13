> Using Lsc_minimum_capital

# Tests (Coder) — W4-LSC-01 Capital social mínimo y reglas del capital inferior a tres mil euros

Cubre los tres `scope`s del módulo: el mínimo legal de cada tipo social (art. 4.1 y 4.2), la
prohibición de la escritura con capital por debajo de ese mínimo y su excepción (art. 5), y las dos
reglas que se aplican a la sociedad de responsabilidad limitada mientras su capital no alcanza tres
mil euros —la reserva del veinte por ciento del beneficio y la responsabilidad solidaria de los
socios en la liquidación— (art. 4.1, párrafos tercero y cuarto).

Umbrales del backlog, con sus tres literales cada uno:

- **$0.** Un capital suscrito de `$0.00` queda por debajo del mínimo de un euro y un beneficio de
  `$0.00` no genera dotación alguna; con capital de `$0.00` la distancia al umbral es la cifra
  entera y con `$0.01` de beneficio el veinte por ciento redondea a `$0.00`.
- **$1.00.** Mínimo de la sociedad de responsabilidad limitada: `$0.99` queda por debajo, `$1.00`
  ya no y `$1.01` tampoco, que es la lectura estricta de «no podrá ser inferior a» y de «inferior
  al legalmente establecido».
- **$3,000.00.** Umbral del párrafo segundo del art. 4.1: con `$2,999.99` las reglas se aplican,
  con `$3,000.00` exactos ya no («no alcance») y con `$3,000.01` tampoco; la frontera se repite en
  las tres salidas del `scope` (reglas, dotación y responsabilidad de los socios).
- **$60,000.00.** Mínimo de la sociedad anónima: `$59,999.99` queda por debajo, `$60,000.00` ya no
  y `$60,000.01` tampoco.
- **20 %.** La dotación se prueba en el veinte por ciento exacto del beneficio, por debajo de la
  distancia al umbral, por encima de ella (donde la dotación se topa en la distancia) y con el
  redondeo de un céntimo: `$1,234.57` de beneficio dan `$246.91` y `$0.01` da `$0.00`.

Clases de entrada del ticket:

- **`negative_money`:** capital suscrito negativo (`-$1,000.00`), beneficio negativo
  (`-$2,000.00`) y capital social y reserva legal negativos (`-$500.00` y `-$100.00`).

## 1. Art. 4.1 y 4.2 — el mínimo legal de cada tipo social

La sociedad de responsabilidad limitada no puede constituirse por debajo de un euro y la anónima
por debajo de sesenta mil. La cifra la publica el `scope` sin margen: es el mínimo que el art. 5
compara después con el capital suscrito.

```catala

#[test]
declaration scope Test_Lsc_Minimum_Share_Capital_Sl_Un_Euro:
  output result scope Lsc_minimum_capital.LscMinimumShareCapital

scope Test_Lsc_Minimum_Share_Capital_Sl_Un_Euro:
  definition result.is_limited_liability_company equals true
  assertion result.minimum_share_capital = $1.00

#[test]
declaration scope Test_Lsc_Minimum_Share_Capital_Sa_Sesenta_Mil_Euros:
  output result scope Lsc_minimum_capital.LscMinimumShareCapital

scope Test_Lsc_Minimum_Share_Capital_Sa_Sesenta_Mil_Euros:
  definition result.is_limited_liability_company equals false
  assertion result.minimum_share_capital = $60,000.00

```

## 2. Art. 5 — la frontera del mínimo de un euro

Con el mínimo legal en `$1.00`, la escritura está prohibida en `$0.99` y por debajo, y no lo está en
el mínimo ni por encima de él. La excepción del cumplimiento de una ley se prueba en el mismo
supuesto con los dos valores.

```catala

#[test]
declaration scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Menos_Un_Centimo:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Menos_Un_Centimo:
  definition result.subscribed_capital equals $0.99
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = true

#[test]
declaration scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_En_El_Minimo:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_En_El_Minimo:
  definition result.subscribed_capital equals $1.00
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = false

#[test]
declaration scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Un_Centimo_Por_Encima:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Un_Centimo_Por_Encima:
  definition result.subscribed_capital equals $1.01
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = false

#[test]
declaration scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Capital_Cero:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Capital_Cero:
  definition result.subscribed_capital equals $0.00
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = true

#[test]
declaration scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Capital_Un_Centimo:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Capital_Un_Centimo:
  definition result.subscribed_capital equals $0.01
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = true

#[test]
declaration scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Capital_Negativo:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Capital_Negativo:
  definition result.subscribed_capital equals -$1,000.00
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = true

#[test]
declaration scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Por_Mandato_De_Una_Ley:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Por_Mandato_De_Una_Ley:
  definition result.subscribed_capital equals $0.99
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals true
  assertion result.capital_below_legal_minimum = false

#[test]
declaration scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Capital_Cero_Por_Mandato_De_Una_Ley:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_Lsc_Capital_Below_Legal_Minimum_Sl_Capital_Cero_Por_Mandato_De_Una_Ley:
  definition result.subscribed_capital equals $0.00
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals true
  assertion result.capital_below_legal_minimum = false

```

## 3. Art. 5 — la frontera del mínimo de sesenta mil euros

La sociedad anónima se prueba en el mismo punto de frontera de su propio mínimo legal.

```catala

#[test]
declaration scope Test_Lsc_Capital_Below_Legal_Minimum_Sa_Menos_Un_Centimo:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_Lsc_Capital_Below_Legal_Minimum_Sa_Menos_Un_Centimo:
  definition result.subscribed_capital equals $59,999.99
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = true

#[test]
declaration scope Test_Lsc_Capital_Below_Legal_Minimum_Sa_En_El_Minimo:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_Lsc_Capital_Below_Legal_Minimum_Sa_En_El_Minimo:
  definition result.subscribed_capital equals $60,000.00
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = false

#[test]
declaration scope Test_Lsc_Capital_Below_Legal_Minimum_Sa_Un_Centimo_Por_Encima:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_Lsc_Capital_Below_Legal_Minimum_Sa_Un_Centimo_Por_Encima:
  definition result.subscribed_capital equals $60,000.01
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = false

```

## 4. Art. 4.1, párrafo segundo — cuándo se aplican las reglas

La frontera del umbral se prueba en los tres literales y en los dos tipos sociales: en la anónima
las reglas no se aplican nunca, aunque su capital esté por debajo de tres mil euros. Las tres
salidas del `scope` acompañan a la condición.

```catala

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Sl_Menos_Un_Centimo:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Sl_Menos_Un_Centimo:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,999.99
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.01
  assertion result.partners_solidary_liability_amount = $0.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Sl_En_El_Umbral:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Sl_En_El_Umbral:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $3,000.00
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = false
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Sl_Un_Centimo_Por_Encima:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Sl_Un_Centimo_Por_Encima:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $3,000.01
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = false
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Sa_Menos_Un_Centimo:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Sa_Menos_Un_Centimo:
  definition result.is_limited_liability_company equals false
  definition result.share_capital equals $2,999.99
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = false
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.00

```

## 5. Art. 4.1, párrafo segundo — la reserva del veinte por ciento del beneficio

La dotación es el menor de los dos importes legales: el veinte por ciento del beneficio y lo que
falta para que reserva y capital lleguen a tres mil euros. Se prueba con el porcentaje por debajo
del tope, por encima de él, con el tope ya agotado y con la aritmética de un céntimo. La distancia
se toma con el signo del capital y del saldo de la reserva, así que con las dos cifras negativas
(`-$500.00` y `-$100.00`) crece hasta `$3,600.00` y es ella la que topa la dotación cuando el
veinte por ciento la supera (ADR 030 §1.3).

```catala

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Veinte_Por_Ciento_Exacto:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Veinte_Por_Ciento_Exacto:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $1,000.00
  definition result.profit_of_the_year equals $2,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $400.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Topada_Por_El_Umbral:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Topada_Por_El_Umbral:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $1,000.00
  definition result.profit_of_the_year equals $20,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $2,000.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Cuenta_La_Reserva_Dotada:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Cuenta_La_Reserva_Dotada:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $1,000.00
  definition result.profit_of_the_year equals $5,000.00
  definition result.legal_reserve_balance equals $1,500.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $500.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Tope_Agotado:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Tope_Agotado:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,500.00
  definition result.profit_of_the_year equals $5,000.00
  definition result.legal_reserve_balance equals $500.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Redondeo_De_Un_Centimo:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Redondeo_De_Un_Centimo:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $1,000.00
  definition result.profit_of_the_year equals $1,234.57
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $246.91

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Beneficio_Cero:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Beneficio_Cero:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $1,000.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Beneficio_Un_Centimo:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Beneficio_Un_Centimo:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $1,000.00
  definition result.profit_of_the_year equals $0.01
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Beneficio_Negativo:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Beneficio_Negativo:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $1,000.00
  definition result.profit_of_the_year equals -$2,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Capital_Y_Reserva_Negativos:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Capital_Y_Reserva_Negativos:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals -$500.00
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals -$100.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $200.00
  assertion result.partners_solidary_liability_amount = $0.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Distancia_Con_Signo:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Reserva_Distancia_Con_Signo:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals -$500.00
  definition result.profit_of_the_year equals $20,000.00
  definition result.legal_reserve_balance equals -$100.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $3,600.00

```

## 6. Art. 4.1, párrafo cuarto — la responsabilidad solidaria de los socios

La diferencia entre los tres mil euros y la cifra del capital suscrito solo nace en la liquidación
con patrimonio insuficiente y solo si las reglas del párrafo segundo se aplican. La resta es la del
texto, con el capital suscrito en su signo: un capital negativo agranda la diferencia en lugar de
quedar acotado antes de restar (ADR 030 §1.2).

```catala

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Responsabilidad_En_Liquidacion:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Responsabilidad_En_Liquidacion:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $1,000.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.partners_solidary_liability_amount = $2,000.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Responsabilidad_Patrimonio_Suficiente:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Responsabilidad_Patrimonio_Suficiente:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $1,000.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.partners_solidary_liability_amount = $0.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Responsabilidad_Sin_Reglas:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Responsabilidad_Sin_Reglas:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $3,000.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = false
  assertion result.partners_solidary_liability_amount = $0.00

#[test]
declaration scope Test_Lsc_Sub_Minimum_Capital_Rules_Responsabilidad_Capital_Negativo:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_Lsc_Sub_Minimum_Capital_Rules_Responsabilidad_Capital_Negativo:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals -$500.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.partners_solidary_liability_amount = $3,500.00

```
