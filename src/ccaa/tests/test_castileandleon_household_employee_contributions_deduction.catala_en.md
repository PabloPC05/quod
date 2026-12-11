> Using CastileAndLeon_household_employee_contributions_deduction
> Using Fiscal_types

# Tests de frontera — W2-CL-07. Deducción por cuotas a la Seguridad Social de personas empleadas del hogar (art. 5.2 del Decreto Legislativo 1/2013 de Castilla y León)

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`. El límite de renta del
art. 10.1 tiene dos umbrales según la modalidad: 18.900,00 euros en tributación individual (§1) y
31.500,00 en conjunta (§2), medidos sobre la base imponible total —general más ahorro— menos el
mínimo personal y familiar, con el mínimo como variable de ajuste para llegar al céntimo. El tope de
300 euros del art. 5.2 se prueba en §5: su frontera natural está en 2.000,00 euros de cuotas (el 15 %
son 300,00 exactos) y los casos son 1.999,99 —que por el redondeo único ya da 300,00 y no 299,99—,
2.000,00 exacto, 2.100,00 y 3.000,00, que el tope corta en 300,00. El 15 % (§4) se prueba donde el
céntimo se ve: 1.234,50 euros dan 185,175, que se redondea a 185,18 y no se trunca a 185,17 (ADR 003
§3.d).

El umbral de los cuatro años del art. 5.2 no se compara en el `scope`: «menor de 4 años, al que sea
de aplicación el mínimo por descendiente» llega ya calificado por el llamador, que lo mide con
`CompletedAge` a la fecha de devengo (ADR 003 §1.3 y §4.2). Se prueban las dos ramas del booleano en
§6, que son los dos lados que el módulo puede tomar. El 15 % tampoco es un importe con céntimos sino
el porcentaje que abre la deducción: se prueba con las cuotas que lo hacen exacto, con las que dejan
medio céntimo y con las que quedan por debajo del tope y por encima.

Los importes esperados están calculados a mano desde el art. 5.2 con los límites del art. 10: el
15 % de las cuotas satisfechas, repartidas por partes iguales entre los contribuyentes con derecho
(art. 10.3.a), con el tope de 300 euros aplicado al final (ADR 003 §3.b) y sin que el 15 % ni el
reparto se hagan sobre `money` (ADR 003 §3.c.1 y §3.d.1).

Las clases de entrada del ticket se cubren así: `negative_money` en §9 —cuotas negativas y base
general negativa, la primera acotada en `$0` y la segunda conservada para comparar (ADR 003 §4.1)— y
`zero_divisor` en §10, con `taxpayers_sharing_deduction` a 0, que el módulo blinda con `Integer.max`
antes de dividir (ADR 003 §4.4).

---


## 1. Frontera del límite de renta en tributación individual — 18.900,00 euros (art. 10.1)

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Individual_18899_99:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Individual_18899_99:
  # `u - 0,01`: la base imponible total (20.000,00 + 1.000,00) menos el mínimo de 2.100,01 da
  # 18.899,99 euros, por debajo del umbral, así que la deducción es el 15 % de las cuotas.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.state_personal_and_family_allowance equals $2,100.01
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Individual_18900:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Individual_18900:
  # `u`: 18.900,00 euros exactos. El art. 10.1 quita el derecho cuando la base «supere» el umbral,
  # de modo que el importe igual deducen (ADR 003 §1.1).
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Individual_18900_01:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Individual_18900_01:
  # `u + 0,01`: 18.900,01 euros superan el umbral y no hay deducción, aunque se cumplan el resto de
  # requisitos del art. 5.2.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.state_personal_and_family_allowance equals $2,099.99
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

## 2. Frontera del límite de renta en tributación conjunta — 31.500,00 euros (art. 10.1)

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Conjunta_31499_99:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Conjunta_31499_99:
  # `u - 0,01`: 32.000,00 de bases menos 500,01 de mínimo dan 31.499,99 euros, por debajo del umbral
  # de la tributación conjunta.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $500.01
  definition result.filing_mode equals Joint
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Conjunta_31500:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Conjunta_31500:
  # `u`: 31.500,00 euros exactos en conjunta, que sí deducen.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $500.00
  definition result.filing_mode equals Joint
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Conjunta_31500_01:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Conjunta_31500_01:
  # `u + 0,01`: 31.500,01 euros superan el umbral de la conjunta y la deducción es cero. El mismo
  # dato en individual (31.500,01 > 18.900,00) también sería cero: lo que se fija aquí es que la
  # conjunta NO usa el umbral de 18.900.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $499.99
  definition result.filing_mode equals Joint
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Conjunta_No_Usa_El_Individual:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Conjunta_No_Usa_El_Individual:
  # Los 31.500,00 euros exactos de base neta de mínimo en conjunta deducen (art. 10.1, segundo
  # inciso) y en individual no: el `scope` elige el umbral por `filing_mode` y no aplica los dos.
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $500.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

## 3. Base imponible negativa: el signo se conserva y el límite se cumple (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2CL07_Coder_Base_Negativa_Limite_Cumplido:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Base_Negativa_Limite_Cumplido:
  # Una base general negativa (arts. 48.a y 50.3 LIRPF) no se recorta para comparar con el umbral
  # del art. 10.1: -5.000,00 + 0,00 - 2.100,00 = -7.100,00 euros, muy por debajo de 18.900,00.
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

## 4. El 15 por 100 de las cuotas satisfechas (art. 5.2)

```catala
#[test]
declaration scope Test_W2CL07_Coder_Quince_Por_Ciento_Medio_Centimo:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Quince_Por_Ciento_Medio_Centimo:
  # El 15 % de 1.234,50 euros son 185,175: se redondea una sola vez a 185,18 y no se trunca a 185,17
  # (ADR 003 §3.d).
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,234.50
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $185.18
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Quince_Por_Ciento_Redondo:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Quince_Por_Ciento_Redondo:
  # El 15 % de 100,00 euros son 15,00, muy por debajo del tope de 300 euros: la deducción existe y
  # no la corta el límite del art. 5.2.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $100.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $15.00
```

## 5. Frontera del límite máximo de 300 euros (art. 5.2)

```catala
#[test]
declaration scope Test_W2CL07_Coder_Tope_1999_99:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Tope_1999_99:
  # `u - 0,01` de la frontera del tope: el 15 % de 1.999,99 euros son 299,9985, que por el redondeo
  # único al céntimo es 300,00 y no 299,99. Fija que el módulo redondea y no trunca.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,999.99
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Tope_2000:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Tope_2000:
  # `u` de la frontera del tope: 2.000,00 euros de cuotas dan 300,00 de deducción, exactamente el
  # límite máximo del art. 5.2.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Tope_2100:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Tope_2100:
  # `u + 0,01` amplio: 2.100,00 euros de cuotas dan 315,00 de 15 %, que el tope corta en 300,00.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $2,100.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Tope_3000:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Tope_3000:
  # Lejos del tope por arriba: 450,00 de 15 % sobre 3.000,00 euros siguen dando 300,00.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $3,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $300.00
```

## 6. El umbral de los cuatro años a la fecha de devengo (art. 5.2)

```catala
#[test]
declaration scope Test_W2CL07_Coder_Hijo_Menor_De_Cuatro_Si:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Hijo_Menor_De_Cuatro_Si:
  # El llamador acredita el hijo menor de cuatro años con derecho al mínimo por descendiente a la
  # fecha de devengo: se cumple el supuesto del art. 5.2.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Hijo_Menor_De_Cuatro_No:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Hijo_Menor_De_Cuatro_No:
  # Sin el hijo menor de cuatro años a la fecha de devengo —o sin derecho al mínimo por
  # descendiente— no hay deducción, aunque las cuotas y la base imponible estén muy por debajo de
  # todos los límites.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals false
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

## 7. Prorrateo entre los contribuyentes con derecho (art. 10.3.a)

```catala
#[test]
declaration scope Test_W2CL07_Coder_Prorrateo_Tres_Contribuyentes:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Prorrateo_Tres_Contribuyentes:
  # 1.001,00 euros de cuotas entre tres contribuyentes: la parte exacta de cada uno es 333,6666…
  # euros y el 15 % son 50,05. Con dos redondeos sobre `money` el resultado se apartaría del céntimo
  # (ADR 003 §3.c.1 y §3.d.1).
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,001.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.household_employee_contributions_deduction = $50.05
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Prorrateo_Dos_Contribuyentes:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Prorrateo_Dos_Contribuyentes:
  # 3.000,00 euros de cuotas entre dos contribuyentes: 1.500,00 de parte y 225,00 de deducción cada
  # uno, sin que el tope de 300 euros llegue a actuar.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $3,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_contributions_deduction = $225.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Prorrateo_Y_Tope:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Prorrateo_Y_Tope:
  # El reparto se aplica a las cantidades satisfechas y el tope de 300 euros va después (nota de
  # redondeo del backlog): 5.000,00 entre dos contribuyentes son 2.500,00 de parte y 375,00 de 15 %,
  # topados en 300,00 para cada uno.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $5,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_contributions_deduction = $300.00
```

## 8. Ayudas análogas de la Junta concedidas (art. 10.3.c)

```catala
#[test]
declaration scope Test_W2CL07_Coder_Ayudas_Analogas_Concedidas:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Ayudas_Analogas_Concedidas:
  # Se optó por las ayudas de análoga naturaleza de la Junta y se concedieron: no hay derecho, aunque
  # se cumplan el hijo menor de cuatro años y el límite de renta.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

## 9. Suelo en `$0` y céntimo inicial (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2CL07_Coder_Cuotas_Cero:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Cuotas_Cero:
  # Sin cuotas satisfechas no hay base de la deducción: el 15 % de $0 es $0.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $0.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Cuotas_Cero_Cero_Uno:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Cuotas_Cero_Cero_Uno:
  # Un céntimo de cuotas: el 15 % es 0,0015 euros y se redondea a 0,00.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $0.01
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Cuotas_Negativas:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Cuotas_Negativas:
  # Clase `negative_money`: unas cuotas satisfechas negativas son un dato fuera de dominio y una
  # deducción en cuota nunca es negativa (ADR 003 §4.1); el módulo la acota en $0.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals -$1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

## 10. Divisor cero en el reparto (clase `zero_divisor`, ADR 003 §4.4)

```catala
#[test]
declaration scope Test_W2CL07_Coder_Divisor_Cero:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Divisor_Cero:
  # Precondición del llamador: `taxpayers_sharing_deduction >= 1`. Un cero fuera de contrato no
  # llega al denominador porque el módulo lo acota con `Integer.max` en 1, de modo que las cuotas se
  # tratan como si un solo contribuyente tuviera derecho: el 15 % de 3.000,00 son 450,00, topados en
  # 300,00.
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $3,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.household_employee_contributions_deduction = $300.00
```

## 11. Caso de control: todos los requisitos cumplidos, sin tope

```catala
#[test]
declaration scope Test_W2CL07_Coder_Caso_De_Control:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Caso_De_Control:
  # Caso completo: individual, base imponible total menos el mínimo de 17.900,00 euros (por debajo de
  # 18.900,00), hijo menor de cuatro años, sin ayudas y un solo contribuyente con 840,00 euros de
  # cuotas. El 15 % son 126,00, muy por debajo de los 300,00 del tope.
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,100.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $840.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $126.00
```

## 11. Fronteras de los umbrales del art. 10.1 con la base en una sola casilla

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Individual_18900_Una_Base:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Individual_18900_Una_Base:
  # `u` del umbral individual con la base imponible total —general más ahorro— en una sola casilla y
  # el mínimo a cero: $18,900.00 exactos no «superan» el techo del art. 10.1 (ADR 003 §1.1) y la
  # deducción es el 15 % de 1.000,00 euros de cuotas, es decir 150,00.
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Individual_18900_01_Una_Base:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Individual_18900_01_Una_Base:
  # `u + 0,01` del umbral individual con la base en una sola casilla: $18,900.01 supera el techo del
  # art. 10.1 y no hay deducción.
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Conjunto_31500_Una_Base:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Conjunto_31500_Una_Base:
  # `u` del umbral de la tributación conjunta con la base en una sola casilla: $31,500.00 exactos no
  # superan el techo y la deducción se mantiene en el 15 % de 1.000,00 euros, 150,00.
  definition result.general_tax_base equals $31,500.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Conjunto_31500_01_Una_Base:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Conjunto_31500_01_Una_Base:
  # `u + 0,01` del umbral de la conjunta con la base en una sola casilla: $31,500.01 supera el techo
  # y la deducción es 0,00.
  definition result.general_tax_base equals $31,500.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Individual_18899_99_Una_Base:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Individual_18899_99_Una_Base:
  # `u - 0,01` del umbral individual con la base imponible total en una sola casilla y el mínimo a
  # cero: $18,899.99 está por debajo del techo del art. 10.1 y la deducción es el 15 % de 1.000,00
  # euros de cuotas, 150,00.
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CL07_Coder_Limite_Conjunto_31499_99_Una_Base:
  output result scope CastileAndLeon_household_employee_contributions_deduction.CastileAndLeonHouseholdEmployeeContributionsDeduction

scope Test_W2CL07_Coder_Limite_Conjunto_31499_99_Una_Base:
  # `u - 0,01` del umbral de la tributación conjunta con la base en una sola casilla y el mínimo a
  # cero: $31,499.99 está por debajo del techo del art. 10.1 y la deducción se mantiene en 150,00.
  definition result.general_tax_base equals $31,499.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.child_under_four_at_accrual_date equals true
  definition result.analogous_public_aid_received equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_contributions_deduction = $150.00
```
