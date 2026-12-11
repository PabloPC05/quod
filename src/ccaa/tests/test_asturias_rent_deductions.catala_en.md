> Using Asturias_rent_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AS-07. Arrendamiento de la vivienda habitual y gastos derivados del arrendamiento de viviendas

Los seis umbrales del ticket se prueban en sus puntos de frontera (`u - 0,01`, `u`, `u + 0,01`):

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$500.00` | art. 7.1, máximo del importe deducible | cantidades satisfechas por el arrendamiento, en el supuesto general | 499,99 € con 4.999,90 €; 500,00 € con 5.000,00 €; 500,00 € con 5.000,01 € (1,00001 € de producto que el tope recorta) y con 24.000,00 € |
| `$1,500.00` | arts. 7.2 y 7.3, límite de los supuestos incrementados | idem, con residencia en concejo en riesgo de despoblamiento y con la condición subjetiva del art. 7.3 | 1.499,99 € con 4.999,97 €; 1.500,00 € con 5.000,00 €; 1.500,00 € con 5.000,04 € (1.500,012 € de producto que el tope recorta) y con 10.000,00 € |
| `$500.00` | art. 14 quindecies, límite de deducción anual | gastos de conservación, formalización, seguros y certificados | 499,99 € con 499,99 €; 500,00 € con 500,00 €; 500,00 € con 500,01 € y con 10.000,00 € |
| `$35,000.00` | arts. 7.1, 7.2 y 7.3, base imponible en tributación individual | suma de las bases imponibles general y del ahorro | 600,00 € con 34.999,99 € y con 35.000,00 €; `$0.00` con 35.000,01 € |
| `$45,000.00` | arts. 7.1, 7.2 y 7.3, base imponible en tributación conjunta | idem | 600,00 € con 44.999,99 € y con 45.000,00 €; `$0.00` con 45.000,01 € |
| `10 %` | art. 7.1 | deducción con los hechos del art. 7.2 y 7.3 en falso | 100,00 € con 1.000,00 € de alquiler y 500,00 € como máximo |
| `30 %` | arts. 7.2 y 7.3 | deducción con el hecho del art. 7.2 en verdadero y con el del art. 7.3 en verdadero | 600,00 € con 2.000,00 € de alquiler y 1.500,00 € como máximo en los dos supuestos |

Las dos bases de las deducciones se prueban además en `$0` y en `$0.01`: el 10 % de un céntimo no llega
al céntimo de deducción y la salida queda en `$0.00`; el gasto de un céntimo del art. 14 quindecies sí
llega y devuelve `$0.01`.

Las dos clases de entrada del ticket se cubren así:

- `negative_money`: una cantidad satisfecha negativa por el arrendamiento y un gasto negativo del
  arrendador son datos fuera de dominio del llamador y las dos deducciones se acotan en `$0` (ADR 003
  §4.1, regla de las deducciones en cuota); una base imponible general negativa —supuesto legal de los
  arts. 48.a y 50.3 LIRPF— se conserva con su signo y el límite del art. 7 se cumple igual.
- `zero_divisor`: cero y un número negativo de contribuyentes con derecho, que es el divisor del
  prorrateo del art. 7.7. El divisor se acota a 1 con `Integer.max`, de modo que el módulo no divide por
  cero y la cuota queda en `[0, 1]` (ADR 003 §3.e.2 y §4.4).

Los importes esperados están calculados a mano desde los arts. 7 y 14 quindecies de la norma asturiana,
con una sola conversión a `money` por deducción (ADR 003 §3.c.1 y §3.d.1): art. 7,
`min(porcentaje × cantidades satisfechas; tope del supuesto) ÷ contribuyentes con derecho`, con
`10 %` y `500,00` en el supuesto general, `30 %` y `1.500,00` en los dos supuestos incrementados y `$0`
si la suma de las bases imponibles supera 35.000,00 (individual) o 45.000,00 (conjunta); art. 14
quindecies, `min(gastos; 500,00)` si el arrendamiento se retribuye a precios con sostenibilidad social y
`$0` en otro caso, sin prorrateo.


## 1. Artículo 7.1 — el 10 por 100 y el máximo de 500 euros

```catala
#[test]
declaration scope Test_W2AS07_Maximo_500_Frontera_Inferior:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Maximo_500_Frontera_Inferior:
  # Frontera `u - 0,01` del máximo del art. 7.1: 10 % de 4.999,90 = 499,99 euros, un céntimo por
  # debajo del tope. Bases imponibles dentro del límite individual y hechos del art. 7.2 y 7.3 en
  # falso, así que se aplica el supuesto general (10 %, 500,00).
  definition result.rent_paid equals $4,999.90
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $499.99

#[test]
declaration scope Test_W2AS07_Maximo_500_En_El_Umbral:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Maximo_500_En_El_Umbral:
  # Frontera `u`: 10 % de 5.000,00 = 500,00 euros, exactamente el máximo del art. 7.1.
  definition result.rent_paid equals $5,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $500.00

#[test]
declaration scope Test_W2AS07_Maximo_500_Frontera_Superior:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Maximo_500_Frontera_Superior:
  # Frontera `u + 0,01` del tope: el 10 % de 5.000,01 es 500,001 euros y el máximo del art. 7.1 lo
  # deja en 500,00. El importe deducible no supera nunca el tope.
  definition result.rent_paid equals $5,000.01
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $500.00

#[test]
declaration scope Test_W2AS07_Maximo_500_Con_Alquiler_Muy_Por_Encima:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Maximo_500_Con_Alquiler_Muy_Por_Encima:
  # Comprobación de cierre del art. 7.1: con 24.000,00 euros de alquiler el 10 % sería 2.400,00 y el
  # tope deja la deducción en 500,00 euros, tanto en individual como en conjunta (el Manual práctico
  # de Renta 2025 precisa que el límite es el mismo en las dos modalidades).
  definition result.rent_paid equals $24,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $500.00

#[test]
declaration scope Test_W2AS07_Porcentaje_Diez_Por_Ciento:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Porcentaje_Diez_Por_Ciento:
  # Umbral `10 %` del art. 7.1: 1.000,00 euros de alquiler dan 100,00 euros de deducción. El mismo
  # alquiler daría 300,00 con el 30 % de los arts. 7.2 y 7.3, así que el caso discrimina los dos
  # porcentajes.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $100.00

#[test]
declaration scope Test_W2AS07_Base_Cero:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Base_Cero:
  # Base de la deducción en `$0`: sin cantidades satisfechas no hay deducción, aunque la base
  # imponible esté muy por debajo del límite.
  definition result.rent_paid equals $0.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00

#[test]
declaration scope Test_W2AS07_Base_Un_Centimo:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Base_Un_Centimo:
  # Base de la deducción en `$0.01`: el 10 % de un céntimo es 0,001 euros y no llega al céntimo de
  # deducción.
  definition result.rent_paid equals $0.01
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00
```

## 2. Artículos 7.2 y 7.3 — el 30 por 100 y el límite de 1.500 euros

```catala
#[test]
declaration scope Test_W2AS07_Concejo_En_Riesgo_Porcentaje_Treinta:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Concejo_En_Riesgo_Porcentaje_Treinta:
  # Umbral `30 %` del art. 7.2: con residencia en concejo en riesgo de despoblamiento o en crisis
  # demográfica, 2.000,00 euros de alquiler dan 600,00 euros. Con el supuesto general serían 200,00.
  definition result.rent_paid equals $2,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $600.00

#[test]
declaration scope Test_W2AS07_Concejo_En_Riesgo_Limite_En_El_Umbral:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Concejo_En_Riesgo_Limite_En_El_Umbral:
  # Frontera `u` del límite del art. 7.2: 30 % de 5.000,00 = 1.500,00 euros, exactamente el límite.
  definition result.rent_paid equals $5,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,500.00

#[test]
declaration scope Test_W2AS07_Concejo_En_Riesgo_Limite_Frontera_Inferior:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Concejo_En_Riesgo_Limite_Frontera_Inferior:
  # Frontera `u - 0,01` del límite de 1.500,00: 30 % de 4.999,97 = 1.499,991, que redondea a
  # 1.499,99 euros; el límite todavía no actúa.
  definition result.rent_paid equals $4,999.97
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,499.99

#[test]
declaration scope Test_W2AS07_Concejo_En_Riesgo_Limite_Frontera_Superior:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Concejo_En_Riesgo_Limite_Frontera_Superior:
  # Frontera `u + 0,01` del límite: el 30 % de 5.000,04 es 1.500,012 euros y el límite del art. 7.2
  # lo deja en 1.500,00.
  definition result.rent_paid equals $5,000.04
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction < $1,500.01
  assertion result.rent_deduction = $1,500.00

#[test]
declaration scope Test_W2AS07_Concejo_En_Riesgo_Limite_Con_Alquiler_Alto:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Concejo_En_Riesgo_Limite_Con_Alquiler_Alto:
  # El límite de 1.500 euros del art. 7.2 no se supera ni con 10.000,00 euros de alquiler (el 30 %
  # sería 3.000,00).
  definition result.rent_paid equals $10,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,500.00

#[test]
declaration scope Test_W2AS07_Condicion_Subjetiva_Porcentaje_Treinta:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Condicion_Subjetiva_Porcentaje_Treinta:
  # Art. 7.3: la condición subjetiva —joven de hasta 35 años, familia numerosa, familia monoparental
  # o mujer víctima de violencia de género— da también el 30 % con 1.500,00 de límite, cualquiera que
  # sea la ubicación del inmueble.
  definition result.rent_paid equals $2,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $600.00

#[test]
declaration scope Test_W2AS07_Condicion_Subjetiva_Limite_Frontera_Inferior:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Condicion_Subjetiva_Limite_Frontera_Inferior:
  # Frontera `u - 0,01` del límite de 1.500,00 en el supuesto del art. 7.3.
  definition result.rent_paid equals $4,999.97
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,499.99

#[test]
declaration scope Test_W2AS07_Condicion_Subjetiva_Limite_En_El_Umbral:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Condicion_Subjetiva_Limite_En_El_Umbral:
  # Frontera `u` del límite de 1.500,00 en el supuesto del art. 7.3.
  definition result.rent_paid equals $5,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,500.00

#[test]
declaration scope Test_W2AS07_Condicion_Subjetiva_Limite_Frontera_Superior:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Condicion_Subjetiva_Limite_Frontera_Superior:
  # Frontera `u + 0,01` del límite en el supuesto del art. 7.3: 7.000,00 euros de alquiler darían
  # 2.100,00 y el límite los deja en 1.500,00.
  definition result.rent_paid equals $7,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,500.00

#[test]
declaration scope Test_W2AS07_Dos_Supuestos_Incrementados_A_La_Vez:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Dos_Supuestos_Incrementados_A_La_Vez:
  # Los supuestos de los apartados 2 y 3 pueden concurrir —un joven que vive en un concejo en riesgo
  # de despoblamiento—. Las dos excepciones están encadenadas, no son hermanas (ADR 003 §4.3), así
  # que no hay `Conflict` y el importe es el mismo: 30 % con 1.500,00 de límite.
  definition result.rent_paid equals $5,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,500.00
```

## 3. Base imponible: 35.000,00 euros en individual y 45.000,00 en conjunta

```catala
#[test]
declaration scope Test_W2AS07_Base_Individual_Frontera_Inferior:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Base_Individual_Frontera_Inferior:
  # Frontera `u - 0,01` del límite individual: 34.999,99 euros de suma de las bases imponibles dan
  # derecho a la deducción.
  definition result.rent_paid equals $2,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $600.00

#[test]
declaration scope Test_W2AS07_Base_Individual_En_El_Umbral:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Base_Individual_En_El_Umbral:
  # Frontera `u` del límite individual: «no exceda de 35.000 euros» es `<=` (ADR 003 §1.1), así que
  # 35.000,00 euros exactos dan derecho a la deducción.
  definition result.rent_paid equals $2,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $600.00

#[test]
declaration scope Test_W2AS07_Base_Individual_Frontera_Superior:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Base_Individual_Frontera_Superior:
  # Frontera `u + 0,01` del límite individual: con 35.000,01 euros de base imponible no hay derecho,
  # aunque el hecho del art. 7.2 sea verdadero.
  definition result.rent_paid equals $2,000.00
  definition result.residence_in_depopulation_risk_council equals true
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $35,000.01 - $35,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00

#[test]
declaration scope Test_W2AS07_Base_Individual_La_Suma_Es_La_Que_Cuenta:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Base_Individual_La_Suma_Es_La_Que_Cuenta:
  # La base imponible es la suma de la general y del ahorro: 30.000,00 + 5.000,01 = 35.000,01 euros
  # superan el límite individual y la deducción queda en `$0.00`, mientras que 30.000,00 + 5.000,00
  # lo cumple justo (caso siguiente).
  definition result.rent_paid equals $2,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00

#[test]
declaration scope Test_W2AS07_Base_Individual_Suma_Justa:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Base_Individual_Suma_Justa:
  # Suma de las dos bases exactamente en el límite individual: 30.000,00 + 5.000,00 = 35.000,00 euros,
  # que dan derecho.
  definition result.rent_paid equals $2,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $600.00

#[test]
declaration scope Test_W2AS07_Base_Conjunta_Frontera_Inferior:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Base_Conjunta_Frontera_Inferior:
  # Frontera `u - 0,01` del límite conjunto: 44.999,99 euros de base imponible dan derecho con el
  # supuesto general (10 %, 500,00) porque el caso concreto está por debajo del tope: 200,00 euros.
  definition result.rent_paid equals $2,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $200.00

#[test]
declaration scope Test_W2AS07_Base_Conjunta_En_El_Umbral:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Base_Conjunta_En_El_Umbral:
  # Frontera `u` del límite conjunto: 45.000,00 euros exactos dan derecho a la deducción.
  definition result.rent_paid equals $2,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $600.00

#[test]
declaration scope Test_W2AS07_Base_Conjunta_Frontera_Superior:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Base_Conjunta_Frontera_Superior:
  # Frontera `u + 0,01` del límite conjunto: con 45.000,01 euros de base imponible no hay derecho.
  definition result.rent_paid equals $2,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $45,000.01 - $45,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00

#[test]
declaration scope Test_W2AS07_Base_Conjunta_Individual_No_Sirve:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Base_Conjunta_Individual_No_Sirve:
  # El límite que se aplica es el de la modalidad: 40.000,00 euros de base imponible con declaración
  # individual superan el límite de 35.000,00 y no dan deducción, aunque con declaración conjunta la
  # misma base estaría por debajo de 45.000,00.
  definition result.rent_paid equals $2,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00
```

## 4. Artículo 7.7 — prorrateo por partes iguales

```catala
#[test]
declaration scope Test_W2AS07_Prorrateo_Tres_Contribuyentes_Supuesto_General:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Prorrateo_Tres_Contribuyentes_Supuesto_General:
  # Art. 7.7: el importe máximo se prorratea por partes iguales. Con tres contribuyentes con derecho y
  # el tope del art. 7.1 ya aplicado (500,00), cada uno deduce 500,00 ÷ 3 = 166,6666…, que redondea a
  # 166,67 euros con una sola conversión a `money` (ADR 003 §3.d.1).
  definition result.rent_paid equals $5,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.rent_deduction = $166.67

#[test]
declaration scope Test_W2AS07_Prorrateo_Tres_Contribuyentes_Limite_Incrementado:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Prorrateo_Tres_Contribuyentes_Limite_Incrementado:
  # El límite de 1.500,00 del art. 7.3 repartido entre tres contribuyentes da 500,00 euros a cada uno,
  # que es el máximo del supuesto general: el prorrateo es del importe ya acotado, no del alquiler.
  definition result.rent_paid equals $5,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.rent_deduction = $500.00

#[test]
declaration scope Test_W2AS07_Prorrateo_Dos_Contribuyentes:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Prorrateo_Dos_Contribuyentes:
  # Dos contribuyentes con derecho y 3.000,00 euros de alquiler: 10 % = 300,00, repartido en dos
  # partes iguales de 150,00 euros.
  definition result.rent_paid equals $3,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.rent_deduction = $150.00

#[test]
declaration scope Test_W2AS07_Un_Solo_Contribuyente_No_Prorratea:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Un_Solo_Contribuyente_No_Prorratea:
  # Con un único contribuyente con derecho la cuota es 1: la deducción no se divide.
  definition result.rent_paid equals $4,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $1,200.00

#[test]
declaration scope Test_W2AS07_Cero_Contribuyentes_No_Divide_Por_Cero:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Cero_Contribuyentes_No_Divide_Por_Cero:
  # `zero_divisor`: cero contribuyentes con derecho es un dato fuera de contrato del llamador. El
  # divisor se acota a 1 con `Integer.max` (ADR 003 §3.e.2 y §4.4), así que el módulo no divide por
  # cero y la deducción no se multiplica por encima de su tope: 500,00 euros.
  definition result.rent_paid equals $5,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.rent_deduction = $500.00

#[test]
declaration scope Test_W2AS07_Contribuyentes_Negativos_No_Dividen_Por_Cero:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Contribuyentes_Negativos_No_Dividen_Por_Cero:
  # `zero_divisor` en el otro extremo: un número negativo de contribuyentes también se acota a 1 y la
  # deducción se queda en el tope de 500,00 euros en lugar de salir negativa.
  definition result.rent_paid equals $5,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.rent_deduction = $500.00
```

## 5. Importes negativos y base imponible negativa

```catala
#[test]
declaration scope Test_W2AS07_Alquiler_Negativo:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Alquiler_Negativo:
  # `negative_money`: una cantidad satisfecha negativa por el arrendamiento es un dato fuera de
  # dominio del llamador y la deducción se acota en `$0` (ADR 003 §4.1, regla de las deducciones en
  # cuota).
  definition result.rent_paid equals -$1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $0.00

#[test]
declaration scope Test_W2AS07_Base_Imponible_Negativa:
  output result scope Asturias_rent_deductions.AsturiasRentDeduction

scope Test_W2AS07_Base_Imponible_Negativa:
  # Una base imponible general negativa es un supuesto legal (arts. 48.a y 50.3 LIRPF) y se conserva
  # con su signo: la suma de las bases baja, el límite del art. 7 se cumple y la deducción se calcula
  # normalmente.
  definition result.rent_paid equals $1,000.00
  definition result.residence_in_depopulation_risk_council equals false
  definition result.enhanced_rate_condition_met equals false
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.rent_deduction = $100.00
```

## 6. Artículo 14 quindecies — gastos del arrendador con precio con sostenibilidad social

```catala
#[test]
declaration scope Test_W2AS07_Gastos_Limite_Frontera_Inferior:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction

scope Test_W2AS07_Gastos_Limite_Frontera_Inferior:
  # Frontera `u - 0,01` del límite de 500 euros anuales del art. 14 quindecies: 499,99 euros de
  # gastos se deducen enteros.
  definition result.eligible_lease_expenses equals $499.99
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $499.99

#[test]
declaration scope Test_W2AS07_Gastos_Limite_En_El_Umbral:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction

scope Test_W2AS07_Gastos_Limite_En_El_Umbral:
  # Frontera `u`: 500,00 euros de gastos, exactamente el límite de deducción anual.
  definition result.eligible_lease_expenses equals $500.00
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $500.00

#[test]
declaration scope Test_W2AS07_Gastos_Limite_Frontera_Superior:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction

scope Test_W2AS07_Gastos_Limite_Frontera_Superior:
  # Frontera `u + 0,01`: 500,01 euros de gastos y el límite deja la deducción en 500,00 euros.
  definition result.eligible_lease_expenses equals $500.01
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $500.00

#[test]
declaration scope Test_W2AS07_Gastos_Muy_Por_Encima_Del_Limite:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction

scope Test_W2AS07_Gastos_Muy_Por_Encima_Del_Limite:
  # El límite de 500 euros es global e independiente del número de inmuebles arrendados (Manual
  # práctico de Renta 2025): 24.000,00 euros de gastos de varios inmuebles se deducen solo hasta
  # 500,00 euros.
  definition result.eligible_lease_expenses equals $24,000.00
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $500.00

#[test]
declaration scope Test_W2AS07_Gastos_Cero:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction

scope Test_W2AS07_Gastos_Cero:
  # Base de la deducción en `$0`: sin gastos no hay deducción.
  definition result.eligible_lease_expenses equals $0.00
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $0.00

#[test]
declaration scope Test_W2AS07_Gastos_Un_Centimo:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction

scope Test_W2AS07_Gastos_Un_Centimo:
  # Base de la deducción en `$0.01`: el art. 14 quindecies deduce el importe de los gastos y un
  # céntimo no llega al tope, así que se deduce entero.
  definition result.eligible_lease_expenses equals $0.01
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $0.01

#[test]
declaration scope Test_W2AS07_Gastos_Sin_Precio_Con_Sostenibilidad_Social:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction

scope Test_W2AS07_Gastos_Sin_Precio_Con_Sostenibilidad_Social:
  # Sin arrendamiento retribuido a precios con sostenibilidad social no hay deducción: la condición
  # del art. 14 quindecies es un requisito y no una regla de importe.
  definition result.eligible_lease_expenses equals $300.00
  definition result.social_sustainability_price_lease equals false
  assertion result.lease_management_expenses_deduction = $0.00

#[test]
declaration scope Test_W2AS07_Gastos_Sin_Condicion_En_El_Limite:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction

scope Test_W2AS07_Gastos_Sin_Condicion_En_El_Limite:
  # La falta del requisito se prueba también con los gastos justo en el límite: la deducción es `$0`
  # y no 500,00 euros.
  definition result.eligible_lease_expenses equals $500.00
  definition result.social_sustainability_price_lease equals false
  assertion result.lease_management_expenses_deduction = $0.00

#[test]
declaration scope Test_W2AS07_Gastos_Negativos:
  output result scope Asturias_rent_deductions.AsturiasLeaseManagementExpensesDeduction

scope Test_W2AS07_Gastos_Negativos:
  # `negative_money`: un gasto negativo es un dato fuera de dominio del llamador y la deducción se
  # acota en `$0` (ADR 003 §4.1, regla de las deducciones en cuota).
  definition result.eligible_lease_expenses equals -$750.00
  definition result.social_sustainability_price_lease equals true
  assertion result.lease_management_expenses_deduction = $0.00
```
