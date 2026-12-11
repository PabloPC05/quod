> Using Cantabria_household_employee_deduction

# Tests de frontera — W2-CB-08. Deducción por ayuda doméstica (art. 2.14)

Los umbrales en dinero se prueban en `u-0.01`, `u` y `u+0.01`: el tope de 300 euros —que en
cotización satisfecha equivale a 1.500,00 euros, porque el 20 % de 1.500,00 son exactamente 300,00—
y la base de la deducción en `$0` y `$0.01`. El 20 % del tipo no es un umbral monetario sino el tipo
aplicable, y se fija en su valor exacto con una base que deje céntimos de fracción.

Los umbrales de edad y de grado de discapacidad del precepto —setenta y cinco años en la letra b) y
65 % en la letra c)— no llegan al `scope` como datos numéricos: la `catala-metadata` congelada
resume los tres supuestos del artículo y la afiliación en el Sistema Especial en un único hecho
acreditado, `requirements_met`, que el llamador entrega ya depurado. Se prueban, por tanto, en sus
dos valores —el hecho cumplido y el hecho no cumplido—, que es la única frontera que el contrato
expone; el cómputo de la edad y la medición del grado son de la capa que construye el hecho.

Los importes esperados están calculados a mano desde el texto del art. 2.14, sin ejecutar el módulo.
La cadena es `min(20 % × cotización; 300,00) × fracción de reparto`, con la fracción acotada en
`[0, 1]`, el suelo en cero y una sola conversión a `money` (ADR 003 §3.d.1 y §4.1). El reparto se
aplica sobre el importe **ya acotado**, que es la lectura que fija el Manual 2025: «se prorrateará
por mitades la suma de los pagos realizados por ambos y el límite de 300 euros anuales».

La clase de entrada del ticket, `negative_money`, se cubre con cotizaciones negativas que dejan la
deducción en `$0` —incluido el caso en que el producto negativo se redondearía a `$0.00` sin llegar
a necesitar el suelo— y con una fracción de reparto negativa (ADR 003 §4.1 y §4.4).

## Tope de 300 euros y tipo del 20 %

```catala
#[test]
declaration scope Test_W2CB08_Base_Cero:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Base_Cero:
  definition result.household_employee_social_security_contributions equals $0
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # Cotización en `$0`: el 20 % es 0 y no hay deducción que acotar.
  assertion result.household_employee_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB08_Base_Un_Centimo:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Base_Un_Centimo:
  definition result.household_employee_social_security_contributions equals $0.01
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # El 20 % de 0,01 son 0,002 euros: la conversión única a `money` da 0,00 (ADR 003 §3.d.1).
  assertion result.household_employee_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB08_Tipo_Veinte_Por_Ciento:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Tipo_Veinte_Por_Ciento:
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # 20 % de 1.000,00 = 200,00, por debajo del tope de 300 euros.
  assertion result.household_employee_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2CB08_Redondeo_Al_Centimo_Baja:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Redondeo_Al_Centimo_Baja:
  definition result.household_employee_social_security_contributions equals $1,234.56
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # 20 % de 1.234,56 = 246,912: un solo redondeo al final da 246,91 (ADR 003 §3.d.1).
  assertion result.household_employee_deduction = $246.91
```
```catala
#[test]
declaration scope Test_W2CB08_Redondeo_Al_Centimo_Alza:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Redondeo_Al_Centimo_Alza:
  definition result.household_employee_social_security_contributions equals $1,234.59
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # 20 % de 1.234,59 = 246,918: el redondeo único al céntimo más próximo da 246,92 (ADR 003 §3.d.1).
  assertion result.household_employee_deduction = $246.92
```
```catala
#[test]
declaration scope Test_W2CB08_Tope_Menos_Un_Centimo:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Tope_Menos_Un_Centimo:
  definition result.household_employee_social_security_contributions equals $1,499.99
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # 20 % de 1.499,99 = 299,998: el redondeo único al céntimo más próximo da 300,00, que es el tope.
  assertion result.household_employee_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB08_Tope_Exacto:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Tope_Exacto:
  definition result.household_employee_social_security_contributions equals $1,500.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # 20 % de 1.500,00 = 300,00: justo en el límite del art. 2.14 y no lo supera.
  assertion result.household_employee_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB08_Tope_Mas_Un_Centimo:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Tope_Mas_Un_Centimo:
  definition result.household_employee_social_security_contributions equals $1,500.01
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # 20 % de 1.500,01 = 300,002: lo acota el tope de 300 euros.
  assertion result.household_employee_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB08_Tope_No_Vinculante:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Tope_No_Vinculante:
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # 20 % de 2.000,00 = 400,00, muy por encima del límite: la deducción se queda en 300,00.
  assertion result.household_employee_deduction = $300.00
```

## Reparto entre los cónyuges-empleadores

```catala
#[test]
declaration scope Test_W2CB08_Reparto_Mitad:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Reparto_Mitad:
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.5
  # Un solo empleado del hogar y los dos cónyuges empleadores: 200,00 se reparten por mitades.
  assertion result.household_employee_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CB08_Reparto_Mitad_Sobre_Tope:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Reparto_Mitad_Sobre_Tope:
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.5
  # El tope de 300 euros se aplica antes de repartir: 300,00 × 0,5 = 150,00. Si se repartiera antes
  # de acotar, 400,00 × 0,5 = 200,00 serían 200,00, que es el caso que el Manual 2025 descarta.
  assertion result.household_employee_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2CB08_Reparto_Fraccion_Tercera:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Reparto_Fraccion_Tercera:
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.333
  # 200,00 × 0,333 = 66,60 exactos: el reparto no introduce fracción de céntimo.
  assertion result.household_employee_deduction = $66.60
```
```catala
#[test]
declaration scope Test_W2CB08_Reparto_Cero:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Reparto_Cero:
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.0
  # Una fracción de reparto nula deja la deducción en `$0`: el límite inferior de `[0, 1]`.
  assertion result.household_employee_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB08_Reparto_Uno:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Reparto_Uno:
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # Un solo cónyuge empleador: la fracción es 1 y no minora nada (límite superior de `[0, 1]`).
  assertion result.household_employee_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2CB08_Reparto_Fuera_De_Rango_Alto:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Reparto_Fuera_De_Rango_Alto:
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.5
  # Fracción fuera de dominio por arriba: se acota en 1 y la deducción no se infla (ADR 003 §3.e.2).
  assertion result.household_employee_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2CB08_Reparto_Fuera_De_Rango_Bajo:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Reparto_Fuera_De_Rango_Bajo:
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals -0.5
  # Fracción fuera de dominio por abajo: se acota en 0 y la deducción queda en `$0` (ADR 003 §3.e.2).
  assertion result.household_employee_deduction = $0.00
```

## Requisitos del artículo 2.14

```catala
#[test]
declaration scope Test_W2CB08_Requisitos_No_Cumplidos:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Requisitos_No_Cumplidos:
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals false
  definition result.prorated_share equals 1.0
  # Sin ninguno de los tres supuestos de las letras a) a c) o sin la afiliación en Cantabria al
  # Sistema Especial no hay derecho: la cotización, aunque sea elevada, no genera deducción.
  assertion result.household_employee_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB08_Requisitos_Cumplidos:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Requisitos_Cumplidos:
  definition result.household_employee_social_security_contributions equals $1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # El hecho acreditado —cualquiera de las letras a), b) o c) más la afiliación— abre el derecho a la
  # deducción; los tres supuestos son disyuntivos y no se acumulan.
  assertion result.household_employee_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2CB08_Requisitos_No_Cumplidos_Sobre_Tope:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Requisitos_No_Cumplidos_Sobre_Tope:
  definition result.household_employee_social_security_contributions equals $2,000.00
  definition result.requirements_met equals false
  definition result.prorated_share equals 1.0
  # Sin derecho tampoco se llega al tope: el incumplimiento anula la deducción completa.
  assertion result.household_employee_deduction = $0.00
```

## Cotización negativa (`negative_money`)

```catala
#[test]
declaration scope Test_W2CB08_Cotizacion_Negativa:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Cotizacion_Negativa:
  definition result.household_employee_social_security_contributions equals -$1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # Cotización negativa, dato fuera de dominio del llamador: el suelo en cero impide una deducción
  # negativa (ADR 003 §4.1).
  assertion result.household_employee_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB08_Cotizacion_Negativa_Un_Centimo:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Cotizacion_Negativa_Un_Centimo:
  definition result.household_employee_social_security_contributions equals -$0.01
  definition result.requirements_met equals true
  definition result.prorated_share equals 1.0
  # −0,002 euros redondearía a −0,00, que es cero: la deducción no llega a ser negativa.
  assertion result.household_employee_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB08_Cotizacion_Negativa_Reparto_Mitad:
  output result scope Cantabria_household_employee_deduction.CantabriaHouseholdEmployeeDeduction
scope Test_W2CB08_Cotizacion_Negativa_Reparto_Mitad:
  definition result.household_employee_social_security_contributions equals -$1,000.00
  definition result.requirements_met equals true
  definition result.prorated_share equals 0.5
  # El suelo se aplica a la cadena completa, después del reparto: −200,00 × 0,5 = −100,00 → `$0.00`.
  assertion result.household_employee_deduction = $0.00
```
