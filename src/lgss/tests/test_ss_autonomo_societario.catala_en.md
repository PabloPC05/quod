> Using Ss_autonomo_societario

# Tests de frontera — `Ss_autonomo_societario` (W4-SS-07)

_Arts. 305.2.b), 305.2.e), 308.1.a) regla 4.ª y 308.1.c) regla 1.ª, párrafo quinto LGSS. Cada umbral del texto legal se prueba en `u - 0.01`, `u` y `u + 0.01`: la mitad del capital (50 por ciento), la tercera parte, la cuarta parte (25 por ciento), el 33 por ciento y el 25 por ciento del art. 308.1.c) —que son números distintos de los del art. 305.2.b), ADR 016 §8— y los noventa días de alta (89, 90 y 91). Los importes se prueban en `$0` y en `$0.01`._

_La participación se entrega como fracción en `[0, 1]` (el 50 por ciento es `0.50` y el 33,33 por ciento es `0.3333`; ADR 003 §3.e.2), de modo que la frontera de la cuarta parte se prueba en `0.24`, `0.25` y `0.26` y la de la mitad en `0.49`, `0.50` y `0.51`._

_La tercera parte no es un porcentaje: el art. 305.2.b), presunción 2.º, escribe «igual o superior a la tercera parte del mismo» y 1/3 = 0,3333… no tiene expansión decimal finita, así que el módulo compara `capital_share * 3.0 >= 100%` (ADR 036 §1.1). Su frontera se prueba en `0.3233` (por debajo), `0.3333` —el 33,33 por ciento, que **no** alcanza el tercio— y `0.3334`, el primer valor decimal que sí lo alcanza; un módulo que hubiera materializado `33.33%` daría `true` también en `0.3333`._

_La prueba en contrario de las presunciones 1.º a 3.º entra como `presumptions_rebutted` (ADR 036 §1.3): todos los escenarios del control la definen en `false` salvo los cinco que la fijan en `true`, y la mitad del capital sigue comprendida aunque la presunción esté destruida. La clase de entrada `negative_money` se fija con los casos negativos de la sección 2 y los dos de la sección 3._

## 1. Control efectivo del socio de sociedad de capital (`SsCorporateAutonomoControlTest`)

_Art. 305.2.b): la mitad del capital, la tercera parte, la cuarta parte con funciones de dirección y gerencia, la presunción familiar y la prueba de la Administración._

```catala
#[test]
declaration scope Test_SsAutonomoSocietario_Half_Below_Still_Included_By_Third_Part:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Half_At:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Half_Above:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Third_Below:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Third_At:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Third_Above:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Third_First_Value_Above_Truncation:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Thirty_Three_Percent_Is_Not_A_Third:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Quarter_Below_With_Functions:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Quarter_At_With_Functions:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Quarter_Above_With_Functions:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Quarter_At_Without_Functions:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Family_Presumption_Alone:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Administration_Proof_Alone:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_No_Control_At_All:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Zero_Capital_Share_With_Functions:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Whole_Capital:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Third_Rebutted_Excludes:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Family_Rebutted_Excludes:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Quarter_Rebutted_Excludes:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Half_Rebutted_Still_Included:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

#[test]
declaration scope Test_SsAutonomoSocietario_Rebutted_Administration_Proof_Restores:
  output control scope Ss_autonomo_societario.SsCorporateAutonomoControlTest

```

```catala
scope Test_SsAutonomoSocietario_Half_Below_Still_Included_By_Third_Part:
  # 50 % − 0,01: el 49 % está por debajo de la mitad del capital, pero ya supera la
  # tercera parte, de modo que la presunción 2.º lo comprende. La mitad del párrafo
  # segundo no se puede aislar con un caso: el tercio la subsume, y la frontera que
  # decide de verdad el encuadramiento es la de la tercera parte (cuenta 4).
  definition control.capital_share equals 0.49
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = true

scope Test_SsAutonomoSocietario_Half_At:
  # 50 %: «al menos, la mitad del capital social» basta por sí solo
  # (art. 305.2.b), párrafo segundo).
  definition control.capital_share equals 0.50
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = true

scope Test_SsAutonomoSocietario_Half_Above:
  # 50 % + 0,01.
  definition control.capital_share equals 0.51
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = true

scope Test_SsAutonomoSocietario_Third_Below:
  # Tercera parte − 0,01 (32,33 %): sin llegar a la tercera parte no se presume el control.
  definition control.capital_share equals 0.3233
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = false

scope Test_SsAutonomoSocietario_Third_At:
  # 33,33 por ciento: no es la tercera parte. 1/3 = 0,3333… y 0,3333 queda por
  # debajo, de modo que la presunción 2.º del art. 305.2.b) no concurre; el socio
  # de tres socios iguales no entra por esta presunción (ADR 036 §1.1).
  definition control.capital_share equals 0.3333
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = false

scope Test_SsAutonomoSocietario_Third_First_Value_Above_Truncation:
  # 0,3334: el primer valor decimal que alcanza el tercio exacto, y el que separa
  # `capital_share * 3.0 >= 100%` de un módulo que hubiera materializado `33.33%`
  # (que daría `true` ya en 0,3333). Suma 0,0001 sobre la cuenta anterior.
  definition control.capital_share equals 0.3334
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = true

scope Test_SsAutonomoSocietario_Third_Above:
  # Tercera parte + 0,01 (34,33 %).
  definition control.capital_share equals 0.3433
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = true

scope Test_SsAutonomoSocietario_Thirty_Three_Percent_Is_Not_A_Third:
  # El 33 por ciento del art. 308.1.c) no es la tercera parte del art. 305.2.b)
  # (ADR 016 §8 y ADR 036 §1.1): 33,00 % no presume el control. El mismo socio sí
  # computa sus rendimientos en la sección 2.
  definition control.capital_share equals 0.33
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = false

scope Test_SsAutonomoSocietario_Quarter_Below_With_Functions:
  # Cuarta parte − 0,01 con funciones de dirección y gerencia (24 %).
  definition control.capital_share equals 0.24
  definition control.performs_direction_and_management_functions equals true
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = false

scope Test_SsAutonomoSocietario_Quarter_At_With_Functions:
  # Cuarta parte (25 %) con funciones de dirección y gerencia: presunción 3.º.
  definition control.capital_share equals 0.25
  definition control.performs_direction_and_management_functions equals true
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = true

scope Test_SsAutonomoSocietario_Quarter_Above_With_Functions:
  # Cuarta parte + 0,01 con funciones (26 %).
  definition control.capital_share equals 0.26
  definition control.performs_direction_and_management_functions equals true
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = true

scope Test_SsAutonomoSocietario_Quarter_At_Without_Functions:
  # La cuarta parte sin funciones de dirección y gerencia no presume el control:
  # la presunción 3.º exige la condición.
  definition control.capital_share equals 0.25
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = false

scope Test_SsAutonomoSocietario_Family_Presumption_Alone:
  # Presunción 1.º: basta que la mitad del capital esté distribuido entre socios
  # convivientes unidos por vínculo conyugal o de parentesco hasta el segundo grado,
  # sea cual sea la participación del trabajador.
  definition control.capital_share equals 0.05
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals true
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = true

scope Test_SsAutonomoSocietario_Administration_Proof_Alone:
  # Párrafo final del art. 305.2.b): la Administración demuestra el control por
  # cualquier medio de prueba.
  definition control.capital_share equals 0.05
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals true
  assertion control.compulsorily_included_in_reta = true

scope Test_SsAutonomoSocietario_No_Control_At_All:
  # Ninguna de las cuatro reglas concurre.
  definition control.capital_share equals 0.05
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = false

scope Test_SsAutonomoSocietario_Zero_Capital_Share_With_Functions:
  # Frontera inferior de la participación (0 %) con funciones: sin capital no hay
  # tampoco control por la cuarta parte.
  definition control.capital_share equals 0.00
  definition control.performs_direction_and_management_functions equals true
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = false

scope Test_SsAutonomoSocietario_Whole_Capital:
  # Frontera superior de la participación (100 %).
  definition control.capital_share equals 1.00
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals false
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = true

scope Test_SsAutonomoSocietario_Third_Rebutted_Excludes:
  # 34 % con la presunción 2.º destruida por prueba en contrario: «se presumirá,
  # salvo prueba en contrario». Es el supuesto real que convierte la presunción en
  # iuris tantum y no en iuris et de iure (ADR 036 §1.3).
  definition control.capital_share equals 0.34
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals true
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = false

scope Test_SsAutonomoSocietario_Family_Rebutted_Excludes:
  # Presunción 1.º destruida: la mitad del capital distribuida entre convivientes y
  # parientes deja de presumir el control.
  definition control.capital_share equals 0.05
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals true
  definition control.presumptions_rebutted equals true
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = false

scope Test_SsAutonomoSocietario_Quarter_Rebutted_Excludes:
  # Presunción 3.º destruida: la cuarta parte con funciones de dirección y gerencia
  # tampoco comprende al socio por sí sola.
  definition control.capital_share equals 0.25
  definition control.performs_direction_and_management_functions equals true
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals true
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = false

scope Test_SsAutonomoSocietario_Half_Rebutted_Still_Included:
  # La mitad del capital no es presunción: el párrafo segundo la declara «en todo
  # caso», de modo que la prueba en contrario no la alcanza (ADR 036 §1.3).
  definition control.capital_share equals 0.50
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals true
  definition control.administration_proves_effective_control equals false
  assertion control.compulsorily_included_in_reta = true

scope Test_SsAutonomoSocietario_Rebutted_Administration_Proof_Restores:
  # Presunciones destruidas y Administración que prueba el control «por cualquier
  # medio de prueba»: el párrafo final opera «en los supuestos en que no concurran
  # las circunstancias anteriores» y el socio vuelve a estar comprendido.
  definition control.capital_share equals 0.05
  definition control.performs_direction_and_management_functions equals false
  definition control.family_holds_at_least_half_of_the_capital equals false
  definition control.presumptions_rebutted equals true
  definition control.administration_proves_effective_control equals true
  assertion control.compulsorily_included_in_reta = true

```

## 2. Rendimientos computables del socio (`SsCorporateAutonomoComputableIncome`)

_Art. 308.1.c) regla 1.ª, párrafo quinto: el 33 por ciento del capital y el 25 por ciento con la condición de administrador, que son umbrales distintos de los del art. 305.2.b) (ADR 016 §8). Los dos sumandos son «la totalidad de los rendimientos íntegros» y se acumulan con su signo, sin suelo `$0` por sumando (ADR 036 §1.5); las cuatro cuentas negativas fijan la clase de entrada `negative_money`._

```catala
#[test]
declaration scope Test_SsAutonomoSocietario_Thirty_Three_Below:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Thirty_Three_At:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Thirty_Three_Above:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Twenty_Five_Below_As_Director:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Twenty_Five_At_As_Director:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Twenty_Five_Above_As_Director:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Twenty_Five_At_Not_Director:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Thirty_Three_At_As_Director:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Negative_Equity_Distribution:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Negative_Work_Income:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Negative_Both:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Negative_And_Positive_Cancel:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Zero_Amounts:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_First_Cent:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Work_Income_Only:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Below_Threshold_With_Amounts:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

#[test]
declaration scope Test_SsAutonomoSocietario_Zero_Capital_Share_With_Amounts:
  output income scope Ss_autonomo_societario.SsCorporateAutonomoComputableIncome

```

```catala
scope Test_SsAutonomoSocietario_Thirty_Three_Below:
  # 33 % − 0,01 sin ser administrador: no se computa ningún rendimiento de la entidad.
  definition income.capital_share equals 0.32
  definition income.is_director equals false
  definition income.equity_profit_distributions equals $1,000.00
  definition income.work_income_from_the_entity equals $500.00
  assertion income.computable_income = $0.00

scope Test_SsAutonomoSocietario_Thirty_Three_At:
  # 33 %: «una participación igual o superior al 33 % del capital social».
  definition income.capital_share equals 0.33
  definition income.is_director equals false
  definition income.equity_profit_distributions equals $1,000.00
  definition income.work_income_from_the_entity equals $500.00
  assertion income.computable_income = $1,500.00

scope Test_SsAutonomoSocietario_Thirty_Three_Above:
  # 33 % + 0,01.
  definition income.capital_share equals 0.34
  definition income.is_director equals false
  definition income.equity_profit_distributions equals $1,000.00
  definition income.work_income_from_the_entity equals $500.00
  assertion income.computable_income = $1,500.00

scope Test_SsAutonomoSocietario_Twenty_Five_Below_As_Director:
  # 25 % − 0,01 con la condición de administrador.
  definition income.capital_share equals 0.24
  definition income.is_director equals true
  definition income.equity_profit_distributions equals $1,000.00
  definition income.work_income_from_the_entity equals $500.00
  assertion income.computable_income = $0.00

scope Test_SsAutonomoSocietario_Twenty_Five_At_As_Director:
  # 25 % con la condición de administrador: «teniendo la condición de administrador,
  # una participación igual o superior al 25 %».
  definition income.capital_share equals 0.25
  definition income.is_director equals true
  definition income.equity_profit_distributions equals $1,000.00
  definition income.work_income_from_the_entity equals $500.00
  assertion income.computable_income = $1,500.00

scope Test_SsAutonomoSocietario_Twenty_Five_Above_As_Director:
  # 25 % + 0,01 con la condición de administrador.
  definition income.capital_share equals 0.26
  definition income.is_director equals true
  definition income.equity_profit_distributions equals $1,000.00
  definition income.work_income_from_the_entity equals $500.00
  assertion income.computable_income = $1,500.00

scope Test_SsAutonomoSocietario_Twenty_Five_At_Not_Director:
  # El 25 % solo basta con la condición de administrador.
  definition income.capital_share equals 0.25
  definition income.is_director equals false
  definition income.equity_profit_distributions equals $1,000.00
  definition income.work_income_from_the_entity equals $500.00
  assertion income.computable_income = $0.00

scope Test_SsAutonomoSocietario_Thirty_Three_At_As_Director:
  # El 33 % alcanza el umbral con independencia de la condición de administrador.
  definition income.capital_share equals 0.33
  definition income.is_director equals true
  definition income.equity_profit_distributions equals $1,000.00
  definition income.work_income_from_the_entity equals $500.00
  assertion income.computable_income = $1,500.00

scope Test_SsAutonomoSocietario_Negative_Equity_Distribution:
  # Clase de entrada negative_money: un rendimiento negativo de la participación
  # existe —la entidad puede repartir con cargo a reservas o devolver aportaciones—
  # y el párrafo quinto (:5663) no lo excluye. La suma es algebraica y conserva el
  # signo del sumando: −$1.000,00 + $500,00 = −$500,00 (ADR 036 §1.5).
  definition income.capital_share equals 0.50
  definition income.is_director equals false
  definition income.equity_profit_distributions equals -$1,000.00
  definition income.work_income_from_the_entity equals $500.00
  assertion income.computable_income = -$500.00

scope Test_SsAutonomoSocietario_Negative_Work_Income:
  # Clase de entrada negative_money en el otro sumando: $1.000,00 − $250,00 =
  # $750,00. Tampoco aquí hay suelo por sumando (ADR 036 §1.5).
  definition income.capital_share equals 0.50
  definition income.is_director equals false
  definition income.equity_profit_distributions equals $1,000.00
  definition income.work_income_from_the_entity equals -$250.00
  assertion income.computable_income = $750.00

scope Test_SsAutonomoSocietario_Negative_Both:
  # Los dos sumandos negativos: −$500,00 − $100,00 = −$600,00. El precepto no
  # contiene cláusula de no negatividad y el módulo no acota el resultado (ADR 036
  # §1.5), a diferencia de la base del grupo 7, que sí acota un dato fuera de
  # dominio (§1.6).
  definition income.capital_share equals 0.50
  definition income.is_director equals false
  definition income.equity_profit_distributions equals -$500.00
  definition income.work_income_from_the_entity equals -$100.00
  assertion income.computable_income = -$600.00

scope Test_SsAutonomoSocietario_Negative_And_Positive_Cancel:
  # Sumandos de signo contrario que se anulan: −$1.000,00 + $1.000,00 = $0,00.
  # El cero sale de la suma, no de un suelo sobre ninguno de los sumandos.
  definition income.capital_share equals 0.50
  definition income.is_director equals false
  definition income.equity_profit_distributions equals -$1,000.00
  definition income.work_income_from_the_entity equals $1,000.00
  assertion income.computable_income = $0.00

scope Test_SsAutonomoSocietario_Zero_Amounts:
  # Los dos sumandos en $0.
  definition income.capital_share equals 0.50
  definition income.is_director equals false
  definition income.equity_profit_distributions equals $0.00
  definition income.work_income_from_the_entity equals $0.00
  assertion income.computable_income = $0.00

scope Test_SsAutonomoSocietario_First_Cent:
  # Los dos sumandos en $0 y $0.01: el primer céntimo no se pierde.
  definition income.capital_share equals 0.50
  definition income.is_director equals false
  definition income.equity_profit_distributions equals $0.01
  definition income.work_income_from_the_entity equals $0.00
  assertion income.computable_income = $0.01

scope Test_SsAutonomoSocietario_Work_Income_Only:
  # Sin rendimientos de la participación, el cómputo es la totalidad de los
  # rendimientos de trabajo de la entidad.
  definition income.capital_share equals 0.50
  definition income.is_director equals false
  definition income.equity_profit_distributions equals $0.00
  definition income.work_income_from_the_entity equals $2,000.00
  assertion income.computable_income = $2,000.00

scope Test_SsAutonomoSocietario_Below_Threshold_With_Amounts:
  # Por debajo de los dos umbrales y sin ser administrador no se computa nada,
  # ni siquiera los rendimientos de trabajo: «en dichas entidades» (duda 1).
  definition income.capital_share equals 0.10
  definition income.is_director equals false
  definition income.equity_profit_distributions equals $5,000.00
  definition income.work_income_from_the_entity equals $5,000.00
  assertion income.computable_income = $0.00

scope Test_SsAutonomoSocietario_Zero_Capital_Share_With_Amounts:
  # Frontera inferior de la participación (0 %) con la condición de administrador:
  # sin participación no se alcanza el 25 por ciento.
  definition income.capital_share equals 0.00
  definition income.is_director equals true
  definition income.equity_profit_distributions equals $5,000.00
  definition income.work_income_from_the_entity equals $5,000.00
  assertion income.computable_income = $0.00

```

## 3. Base mínima de cotización del grupo 7 (`SsCorporateAutonomoContributionFloor`)

_Art. 308.1.a) regla 4.ª: la base mínima del grupo 7 del Régimen General con el requisito de noventa días en alta en el período a regularizar, y la base definitiva elevada a esa cota. La base de ejemplo del grupo 7 es `$1,323.00`. Las cuentas 12 y 13 fijan la clase de entrada `negative_money`._

```catala
#[test]
declaration scope Test_SsAutonomoSocietario_Days_Eighty_Nine:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Days_Ninety:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Days_Ninety_One:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Days_Zero:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Chosen_One_Cent_Below_Minimum:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Chosen_At_Minimum:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Chosen_One_Cent_Above_Minimum:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Chosen_Below_Minimum_Without_Ninety_Days:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Zero_Minimum_Base_Zero_Chosen:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Zero_Minimum_Base_First_Cent_Chosen:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_First_Cent_Minimum_Base_Zero_Chosen:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Negative_Days:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Negative_Chosen_Without_Ninety_Days:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Negative_Chosen_With_Ninety_Days:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

#[test]
declaration scope Test_SsAutonomoSocietario_Negative_Group_Seven_Minimum:
  output floor scope Ss_autonomo_societario.SsCorporateAutonomoContributionFloor

```

```catala
scope Test_SsAutonomoSocietario_Days_Eighty_Nine:
  # 90 días − 1: sin los noventa días en alta no hay base mínima del grupo 7 que
  # aplicar y la base elegida no se eleva.
  definition floor.general_regime_group_7_minimum_base equals $1,323.00
  definition floor.days_registered_in_special_regime equals 89
  definition floor.chosen_contribution_base equals $1,500.00
  assertion floor.minimum_contribution_base = Absent
  assertion floor.definitive_base_status = Group7MinimumNotApplicableInsufficientDays
  assertion floor.definitive_base = Present content $1,500.00

scope Test_SsAutonomoSocietario_Days_Ninety:
  # 90 días: basta con haber figurado noventa días en alta en el período a regularizar.
  definition floor.general_regime_group_7_minimum_base equals $1,323.00
  definition floor.days_registered_in_special_regime equals 90
  definition floor.chosen_contribution_base equals $1,500.00
  assertion floor.minimum_contribution_base = Present content $1,323.00
  assertion floor.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion floor.definitive_base = Present content $1,500.00

scope Test_SsAutonomoSocietario_Days_Ninety_One:
  # 90 días + 1.
  definition floor.general_regime_group_7_minimum_base equals $1,323.00
  definition floor.days_registered_in_special_regime equals 91
  definition floor.chosen_contribution_base equals $1,500.00
  assertion floor.minimum_contribution_base = Present content $1,323.00
  assertion floor.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion floor.definitive_base = Present content $1,500.00

scope Test_SsAutonomoSocietario_Days_Zero:
  # Frontera inferior de los días de alta.
  definition floor.general_regime_group_7_minimum_base equals $1,323.00
  definition floor.days_registered_in_special_regime equals 0
  definition floor.chosen_contribution_base equals $1,500.00
  assertion floor.minimum_contribution_base = Absent
  assertion floor.definitive_base_status = Group7MinimumNotApplicableInsufficientDays
  assertion floor.definitive_base = Present content $1,500.00

scope Test_SsAutonomoSocietario_Chosen_One_Cent_Below_Minimum:
  # Base mínima − 0,01: la base definitiva no puede ser inferior a la base mínima.
  definition floor.general_regime_group_7_minimum_base equals $1,323.00
  definition floor.days_registered_in_special_regime equals 90
  definition floor.chosen_contribution_base equals $1,322.99
  assertion floor.minimum_contribution_base = Present content $1,323.00
  assertion floor.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion floor.definitive_base = Present content $1,323.00

scope Test_SsAutonomoSocietario_Chosen_At_Minimum:
  # Base elegida igual a la base mínima del grupo 7.
  definition floor.general_regime_group_7_minimum_base equals $1,323.00
  definition floor.days_registered_in_special_regime equals 90
  definition floor.chosen_contribution_base equals $1,323.00
  assertion floor.minimum_contribution_base = Present content $1,323.00
  assertion floor.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion floor.definitive_base = Present content $1,323.00

scope Test_SsAutonomoSocietario_Chosen_One_Cent_Above_Minimum:
  # Base mínima + 0,01: la cota no toca una base elegida por encima.
  definition floor.general_regime_group_7_minimum_base equals $1,323.00
  definition floor.days_registered_in_special_regime equals 90
  definition floor.chosen_contribution_base equals $1,323.01
  assertion floor.minimum_contribution_base = Present content $1,323.00
  assertion floor.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion floor.definitive_base = Present content $1,323.01

scope Test_SsAutonomoSocietario_Chosen_Below_Minimum_Without_Ninety_Days:
  # Sin los noventa días la cota no existe aunque la base elegida quede por debajo
  # de la base del grupo 7.
  definition floor.general_regime_group_7_minimum_base equals $1,323.00
  definition floor.days_registered_in_special_regime equals 89
  definition floor.chosen_contribution_base equals $1,000.00
  assertion floor.minimum_contribution_base = Absent
  assertion floor.definitive_base_status = Group7MinimumNotApplicableInsufficientDays
  assertion floor.definitive_base = Present content $1,000.00

scope Test_SsAutonomoSocietario_Zero_Minimum_Base_Zero_Chosen:
  # Los dos importes en $0.
  definition floor.general_regime_group_7_minimum_base equals $0.00
  definition floor.days_registered_in_special_regime equals 90
  definition floor.chosen_contribution_base equals $0.00
  assertion floor.minimum_contribution_base = Absent
  assertion floor.definitive_base_status = Group7MinimumOutOfDomain
  assertion floor.definitive_base = Absent

scope Test_SsAutonomoSocietario_Zero_Minimum_Base_First_Cent_Chosen:
  # Base del grupo 7 en $0 y base elegida en $0.01.
  definition floor.general_regime_group_7_minimum_base equals $0.00
  definition floor.days_registered_in_special_regime equals 90
  definition floor.chosen_contribution_base equals $0.01
  assertion floor.minimum_contribution_base = Absent
  assertion floor.definitive_base_status = Group7MinimumOutOfDomain
  assertion floor.definitive_base = Absent

scope Test_SsAutonomoSocietario_First_Cent_Minimum_Base_Zero_Chosen:
  # Base del grupo 7 en $0.01 y base elegida en $0.
  definition floor.general_regime_group_7_minimum_base equals $0.01
  definition floor.days_registered_in_special_regime equals 90
  definition floor.chosen_contribution_base equals $0.00
  assertion floor.minimum_contribution_base = Present content $0.01
  assertion floor.definitive_base_status = BaseDeterminedWithGroup7Minimum
  assertion floor.definitive_base = Present content $0.01

scope Test_SsAutonomoSocietario_Negative_Group_Seven_Minimum:
  # Clase de entrada negative_money en la propia base mínima del grupo 7: la Ley de
  # Presupuestos no puede fijarla negativa, así que es un dato fuera de dominio. No se
  # acota en $0.00 ni se convierte en «sin cota»: el estado es Group7MinimumOutOfDomain
  # y las dos cuantías quedan Absent (ADR 052).
  definition floor.general_regime_group_7_minimum_base equals -$1,323.00
  definition floor.days_registered_in_special_regime equals 90
  definition floor.chosen_contribution_base equals $1,500.00
  assertion floor.minimum_contribution_base = Absent
  assertion floor.definitive_base_status = Group7MinimumOutOfDomain
  assertion floor.definitive_base = Absent

scope Test_SsAutonomoSocietario_Negative_Days:
  # Clase de entrada negative_money en los días en alta: un número negativo de días no es un
  # requisito incumplido sino un dato fuera de dominio (ADR 052). No se publica la base elegida
  # como si el requisito se hubiera evaluado: DaysOutOfDomain y las dos cuantías Absent.
  definition floor.general_regime_group_7_minimum_base equals $1,323.00
  definition floor.days_registered_in_special_regime equals -1
  definition floor.chosen_contribution_base equals $1,500.00
  assertion floor.minimum_contribution_base = Absent
  assertion floor.definitive_base_status = DaysOutOfDomain
  assertion floor.definitive_base = Absent

scope Test_SsAutonomoSocietario_Negative_Chosen_Without_Ninety_Days:
  # Clase de entrada negative_money sin cota aplicable: una base elegida negativa no
  # es una base (ADR 046). No se publica ni el $0.00 que nadie eligió ni importe alguno.
  definition floor.general_regime_group_7_minimum_base equals $1,323.00
  definition floor.days_registered_in_special_regime equals 30
  definition floor.chosen_contribution_base equals -$1,234.56
  assertion floor.minimum_contribution_base = Absent
  assertion floor.definitive_base_status = ChosenBaseOutOfDomain
  assertion floor.definitive_base = Absent

scope Test_SsAutonomoSocietario_Negative_Chosen_With_Ninety_Days:
  # Clase de entrada negative_money con cota aplicable: la cota NO eleva una base
  # negativa. Elevarla publicaría la cotización válida de un dato inválido, así que la
  # base queda fuera de dominio también aquí (ADR 046) y la cota se publica igual.
  definition floor.general_regime_group_7_minimum_base equals $1,323.00
  definition floor.days_registered_in_special_regime equals 90
  definition floor.chosen_contribution_base equals -$1,234.56
  assertion floor.minimum_contribution_base = Present content $1,323.00
  assertion floor.definitive_base_status = ChosenBaseOutOfDomain
  assertion floor.definitive_base = Absent

```
