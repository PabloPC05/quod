> Using CastileAndLeon_entrepreneurship_deduction

# Tests (Coder) — W2-CL-11 Deducción para el fomento del emprendimiento: inversión en acciones y participaciones

Los umbrales del ticket son el 0,5 % y el 45 % del capital (art. 8.2), la permanencia de tres años
(art. 8.2) y el tipo del 20 % (art. 8.1). Los dos porcentajes llegan como fracción en `[0, 1]` (ADR
003 §3.e.2), de modo que su frontera se prueba a un punto básico de distancia —0,49 %, 0,5 %, 0,51 %
y 44,99 %, 45 %, 45,01 %—, y la horquilla es **cerrada por los dos extremos** porque el precepto dice
«importe mínimo … y máximo …» (ADR 003 §1.1 y §1.2). La permanencia es un número entero de años, así
que su frontera se prueba en 2, 3 y 4 (ADR 003 §1.2, punto 4: los rangos de enteros son cerrados y no
hay hueco entre ellos). El 20 % es un tipo legal fijo: se prueba aplicado sobre una base pequeña, y en
los dos extremos monetarios del ticket, `$0` y `$0.01`.

Los importes esperados están calculados a mano desde el texto legal, sin ejecutar el módulo:

- La inversión máxima computable del art. 8.3 es 100.000 × personas/año + 50.000 × contratos con
  autónomos dependientes + 50.000 × altas de familiares colaboradores; la base de la deducción es la
  menor de esa cifra y la cantidad invertida.
- La deducción es el 20 % de esa base (art. 8.1) con un tope de 10.000 euros (art. 8.2), de modo que
  el tope empieza a morder cuando la base pasa de 50.000 euros.
- Sin certificación de la entidad (art. 8.5), sin los requisitos de la sociedad de aportación (art.
  8.4) o sin creación de empleo (art. 8.3) no hay deducción.

Clases de entrada del ticket: la única declarada es `negative_money`, que se cubre con la cantidad
invertida negativa y con los incrementos negativos de plantilla y de contratos —cada sumando del art.
8.3 se acota en cero por separado (ADR 003 §4.1), de modo que un dato negativo no minora la base—. No
hay divisores en este módulo y ninguna entrada es una lista ni una fecha, así que `zero_divisor`,
`empty_and_singleton_list` y `boundary_dates` no aplican.

```catala
#[test]
declaration scope Test_W2CL11_Coder_01_Sin_Certificacion_De_La_Entidad:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_01_Sin_Certificacion_De_La_Entidad:
  # Art. 8.5: «Para la práctica de la deducción regulada en este artículo será necesario obtener una
  # certificación expedida por la entidad cuyas acciones o participaciones se hayan adquirido». Con
  # todos los demás requisitos cumplidos y sin certificación, la deducción es 0,00.
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals false
  assertion result.entrepreneurship_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_02_Sociedad_De_Aportacion_Sin_Requisitos:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_02_Sociedad_De_Aportacion_Sin_Requisitos:
  # Art. 8.4: la deducción se extiende a las sociedades cuyo único objeto social sea la aportación de
  # capital «siempre que se cumplan las siguientes condiciones». El llamador acredita que no se
  # cumplen y la deducción es 0,00 aunque el resto de los requisitos concurra.
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals false
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_03_Participacion_Bajo_El_Minimo:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_03_Participacion_Bajo_El_Minimo:
  # Art. 8.2: «por importe mínimo del 0,5 % … del capital»; el 0,49 % queda por debajo y no da derecho
  # a la deducción.
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.0049
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_04_Participacion_En_El_Minimo:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_04_Participacion_En_El_Minimo:
  # Art. 8.2: el 0,5 % exacto entra en la horquilla. Base: mínimo entre 10.000,00 invertidos y
  # 100.000 × 1,0 persona/año = 100.000,00, es decir 10.000,00; el 20 % son 2.000,00 y no llegan al
  # tope de 10.000.
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.005
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_05_Participacion_Sobre_El_Minimo:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_05_Participacion_Sobre_El_Minimo:
  # Art. 8.2: el 0,51 % supera el mínimo y da derecho a la misma deducción de 2.000,00.
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.0051
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_06_Participacion_Bajo_El_Maximo:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_06_Participacion_Bajo_El_Maximo:
  # Art. 8.2: el 44,99 % sigue dentro de la horquilla.
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.4499
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_07_Participacion_En_El_Maximo:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_07_Participacion_En_El_Maximo:
  # Art. 8.2: «y máximo del 45 % del capital»; el 45 % exacto entra (ADR 003 §1.1 y §1.2).
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.45
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_08_Participacion_Sobre_El_Maximo:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_08_Participacion_Sobre_El_Maximo:
  # Art. 8.2: el 45,01 % supera el máximo y no da derecho a la deducción.
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.4501
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_09_Permanencia_Dos_Anios:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_09_Permanencia_Dos_Anios:
  # Art. 8.2: «que se mantengan en el patrimonio del adquirente al menos tres años»; con dos años no
  # hay derecho.
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 2
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_10_Permanencia_Tres_Anios:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_10_Permanencia_Tres_Anios:
  # Art. 8.2: «al menos tres años» es `>= 3`, de modo que el tercer año entra y la deducción es
  # 2.000,00.
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_11_Permanencia_Cuatro_Anios:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_11_Permanencia_Cuatro_Anios:
  # Art. 8.2: por encima del umbral la permanencia no cambia el importe de la deducción.
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 4
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_12_Tipo_Del_Veinte_Por_Ciento:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_12_Tipo_Del_Veinte_Por_Ciento:
  # Art. 8.1: «podrán deducirse el 20% de las cantidades invertidas». Con 1.000,00 invertidos —muy por
  # debajo del máximo computable del art. 8.3— la deducción son 200,00.
  definition result.investment_amount equals $1,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_13_Inversion_Cero:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_13_Inversion_Cero:
  # Suelo del ticket en `$0`: sin cantidad invertida no hay base y la deducción es 0,00, aunque el
  # resto de los requisitos y la creación de empleo concurran (ADR 003 §4.1).
  definition result.investment_amount equals $0.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_14_Inversion_De_Un_Centimo:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_14_Inversion_De_Un_Centimo:
  # Suelo del ticket en el céntimo: 20 % de 0,01 son 0,002 y el único redondeo de la cadena los lleva
  # a 0,00 (ADR 003 §3.d.1).
  definition result.investment_amount equals $0.01
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_15_Redondeo_Hacia_Arriba:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_15_Redondeo_Hacia_Arriba:
  # Art. 8.1: 20 % de 1.000,03 = 200,006; el redondeo único al céntimo da 200,01 (ADR 003 §3.d.1).
  definition result.investment_amount equals $1,000.03
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $200.01
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_16_Redondeo_Hacia_Abajo:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_16_Redondeo_Hacia_Abajo:
  # Art. 8.1: 20 % de 1.000,01 = 200,002; el redondeo único al céntimo da 200,00.
  definition result.investment_amount equals $1,000.01
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_17_Tope_En_El_Maximo:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_17_Tope_En_El_Maximo:
  # Art. 8.2: «El importe máximo de la deducción será de 10.000 euros». Base de 50.000,00 —el máximo
  # computable son 200.000 por 2,0 personas/año— y 20 % = 10.000,00, justo el tope.
  definition result.investment_amount equals $50,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 2.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_18_Tope_Superado:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_18_Tope_Superado:
  # Art. 8.2: con 60.000,00 de base el 20 % serían 12.000,00 y el tope los reduce a 10.000,00 con
  # `Money.min` sobre dos importes en céntimos (ADR 003 §3.b).
  definition result.investment_amount equals $60,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 2.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_19_Maximo_Computable_Por_Personas_Anio:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_19_Maximo_Computable_Por_Personas_Anio:
  # Art. 8.3: «100.000 euros por cada incremento de una persona/año en la plantilla». Con 0,2
  # personas/año el máximo computable son 20.000,00, muy por debajo de los 200.000,00 invertidos: la
  # base son 20.000,00 y la deducción 4.000,00.
  definition result.investment_amount equals $200,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.2
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_20_Maximo_Computable_Por_Contratos:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_20_Maximo_Computable_Por_Contratos:
  # Art. 8.3: «50.000 euros por cada contrato con trabajadores autónomos económicamente
  # dependientes». Sin incremento de plantilla y con un contrato, la base son 50.000,00 y el 20 %
  # llega justo al tope de 10.000,00.
  definition result.investment_amount equals $200,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.0
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_21_Maximo_Computable_Por_Altas:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_21_Maximo_Computable_Por_Altas:
  # Art. 8.3: «50.000 euros por cada alta de trabajadores por cuenta propia que tengan el carácter de
  # familiares colaboradores». Con una sola alta y sin plantilla ni contratos, la base son 50.000,00.
  definition result.investment_amount equals $200,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 1
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_22_Maximo_Computable_Solo_Plantilla:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_22_Maximo_Computable_Solo_Plantilla:
  # Art. 8.3: con 0,05 personas/año el máximo computable son 5.000,00 y la base de una inversión de
  # 30.000,00 se queda en 5.000,00: 20 % = 1.000,00.
  definition result.investment_amount equals $30,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.05
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_23_Suma_De_Plantilla_Y_Alta:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_23_Suma_De_Plantilla_Y_Alta:
  # Art. 8.3: los sumandos se acumulan —«y/o»—. 5.000,00 por la plantilla más 50.000,00 por el alta
  # dan 55.000,00 de máximo computable, de modo que los 30.000,00 invertidos son íntegramente
  # computables: 20 % = 6.000,00.
  definition result.investment_amount equals $30,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.05
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 1
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_24_Suma_De_Plantilla_Y_Contrato:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_24_Suma_De_Plantilla_Y_Contrato:
  # Art. 8.3: 5.000,00 de plantilla más 50.000,00 de un contrato con autónomo dependiente dan
  # 55.000,00 computables, de modo que los 30.000,00 invertidos se deducen al 20 % = 6.000,00.
  definition result.investment_amount equals $30,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.05
  definition result.dependent_self_employed_contracts equals 1
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_25_Sin_Creacion_De_Empleo:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_25_Sin_Creacion_De_Empleo:
  # Art. 8.3: «La aplicación de esta deducción requerirá que las sociedades … incrementen …». Sin
  # ninguno de los tres incrementos no hay derecho, aunque la inversión esté acreditada.
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 0.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_26_Inversion_Negativa:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_26_Inversion_Negativa:
  # Clase `negative_money`: una cantidad invertida negativa es un dato fuera de dominio del llamador
  # (ADR 003 §4.4). La base se acota en `$0` y la deducción en cuota nunca es negativa (ADR 003 §4.1).
  definition result.investment_amount equals -$1,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_27_Contratos_Negativos:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_27_Contratos_Negativos:
  # Clase `negative_money`: un número negativo de contratos no es un «incremento» del art. 8.3 y su
  # sumando se acota en cero por separado, de modo que no minora los 100.000,00 de la plantilla: la
  # base siguen siendo los 10.000,00 invertidos y la deducción 2.000,00 (ADR 003 §4.1).
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals 1.0
  definition result.dependent_self_employed_contracts equals -3
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2CL11_Coder_28_Plantilla_Negativa:
  output result scope CastileAndLeon_entrepreneurship_deduction.CastileAndLeonEntrepreneurshipDeduction
scope Test_W2CL11_Coder_28_Plantilla_Negativa:
  # Clase `negative_money`: con la plantilla reducida en media persona/año y sin contratos ni altas,
  # el máximo computable es 0,00 —cada sumando se acota en cero (ADR 003 §4.1)— y no hay creación de
  # empleo en el sentido del art. 8.3, así que la deducción es 0,00.
  definition result.investment_amount equals $10,000.00
  definition result.acquired_capital_percentage equals 0.05
  definition result.holding_period_years equals 3
  definition result.payroll_increment_person_years equals -0.5
  definition result.dependent_self_employed_contracts equals 0
  definition result.family_collaborator_registrations equals 0
  definition result.holding_company_requirements_met equals true
  definition result.entity_certificate_provided equals true
  assertion result.entrepreneurship_deduction = $0.00
```
