> Using Madrid_deferred_housing_deductions

# Tests (Coder) — W2-M-10 Deducción por adquisición de vivienda habitual en municipios en riesgo de despoblación y por adquisición de vivienda habitual por nacimiento o adopción de hijos (arts. 10 ter y 13)

Cubre los seis umbrales del ticket: el tope anual de **1.546,50 euros**, el porcentaje del **10 %**, la
edad de **35 años**, la población de **2.500 habitantes**, las **10 décimas partes** del prorrateo y los
**12 meses** del art. 13.2.a).

El tope de 1.546,50 euros es una cota de la deducción, no un importe que se pueda rebasar: el tercer
punto de frontera se prueba en el espacio de la entrada —el precio de adquisición que haría superar el
tope y que el tope absorbe— y el punto `u - 0,01` se prueba además en el de la salida. Con diez décimas
partes la deducción es el 1 % del precio, así que el tope se alcanza en un precio de 154.650,00 euros:
154.649,00 euros dan 1.546,49; 154.650,00 dan 1.546,50; y 154.651,00 darían 1.546,51 sin el tope. El
porcentaje del 10 % no es una cota contra la que se compare una base, sino el multiplicador del importe
legal, y se fija con el importe exacto que produce (1.000,00 euros sobre 100.000,00).

La edad se prueba en 34, 35 y 36 años —«menores de treinta y cinco años» es `taxpayer_age < 35`
(ADR 003 §1.1)— y la población en 2.499, 2.500 y 2.501 habitantes —«inferior a 2.500 habitantes» es
`municipality_population < 2500`—. Las diez décimas partes del prorrateo no son un umbral que se mueva:
el reparto es el del texto, `1 / 10`, y se fija con el importe que produce (100,00 euros sobre 10.000,00
de precio).

La clase de entrada `zero_divisor` del ticket —el divisor `tenth`— no tiene test aquí, y no por olvido:
la spec congelada declara `deduction_tenths` como `internal`, y en Catala 1.3.2 un `internal` no admite
definición del llamador (`catala interpret` responde «Invalid assignment to a subscope variable that is
not tagged as input or context»), de modo que un test no puede llevarlo a 0. El *scope* conserva la
guarda `Integer.max of (…, 1)` de la precondición «entero ≥ 1» y la duda se escala en el cierre del
ticket: con `context` en lugar de `internal` la clase sería alcanzable sin tocar nada más.

Los **12 meses** del art. 13.2.a) y los **tres años** del mismo párrafo no llevan tests de frontera:
son plazos sobre la fecha de nacimiento o adopción y la de adquisición, que la `catala-metadata`
congelada del ticket no recibe, de modo que el *scope* no los compara y el requisito queda en el
contrato del llamador (nota 10 del módulo). Tampoco lleva tests el importe `$0`: se prueba en el
precio de 0,00 y en el de 0,01 euros, que redondean a la misma deducción nula.

## 1. Art. 10 ter — frontera del tope anual de 1.546,50 euros

Con las diez décimas partes del art. 10 ter.1, párrafo segundo, la deducción anual es el 10 % del
precio dividido en diez partes: 1 % del precio, acotado a 1.546,50 euros.

```catala
#[test]
declaration scope Test_Art10Ter_Cap_Below_Threshold:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Cap_Below_Threshold:
  # Frontera `u - 0,01` del tope en el espacio de la salida: el 1 % de 154.649,00 euros es
  # 1.546,49 y no llega a la cota (único redondeo, ADR 003 §3.d.1).
  definition result.taxpayer_age equals 34
  definition result.acquisition_price equals $154,649.00
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,546.49

#[test]
declaration scope Test_Art10Ter_Cap_At_Threshold:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Cap_At_Threshold:
  # Frontera `u` del tope: el 1 % de 154.650,00 euros es exactamente 1.546,50 y la cota no muerde.
  definition result.taxpayer_age equals 34
  definition result.acquisition_price equals $154,650.00
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,546.50

#[test]
declaration scope Test_Art10Ter_Cap_Above_Threshold:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Cap_Above_Threshold:
  # Frontera `u + 0,01` del tope, en el espacio de la entrada: el 1 % de 154.651,00 euros serían
  # $1,546.51 sin la cota del párrafo segundo, y la deducción anual no puede superarlos.
  definition result.taxpayer_age equals 34
  definition result.acquisition_price equals $154,651.00
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,546.50

#[test]
declaration scope Test_Art10Ter_Cap_Absorbs_A_High_Price:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Cap_Absorbs_A_High_Price:
  # El tope es anual y recae sobre la décima parte, no sobre la deducción total (nota 3): un precio
  # de 400.000,00 euros daría 4.000,00 euros al año y la deducción se queda en 1.546,50. Leerlo como
  # un tope del total repartido daría 154,65 euros anuales.
  definition result.taxpayer_age equals 34
  definition result.acquisition_price equals $400,000.00
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,546.50
```

## 2. Art. 10 ter — el 10 % del precio de adquisición y el importe nulo

```catala
#[test]
declaration scope Test_Art10Ter_Ten_Percent_Of_The_Price:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Ten_Percent_Of_The_Price:
  # «el 10 por ciento del precio de adquisición de la vivienda adquirida» (art. 10 ter.1) repartido
  # en las diez décimas partes del párrafo segundo: 10 % de 100.000,00 = 10.000,00, que entre diez
  # ejercicios son 1.000,00 euros en el período de la adquisición y en cada uno de los nueve
  # siguientes.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 1200
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,000.00

#[test]
declaration scope Test_Art10Ter_Zero_Price:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Zero_Price:
  # Frontera `$0`: sin precio de adquisición no hay deducción.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $0.00
  definition result.municipality_population equals 1200
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0.00

#[test]
declaration scope Test_Art10Ter_One_Cent_Price:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_One_Cent_Price:
  # Frontera `$0,01`: el 1 % de un céntimo es 0,0001 y la deducción sigue siendo nula tras el único
  # redondeo al céntimo.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $0.01
  definition result.municipality_population equals 1200
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0.00

#[test]
declaration scope Test_Art10Ter_Price_With_Fraction_Of_Cent:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Price_With_Fraction_Of_Cent:
  # El 1 % de 10.000,05 euros es 100,0005: la cadena se redondea una sola vez al céntimo más próximo
  # (100,00), y no se trunca (ADR 003 §3.d.1 y §3.e).
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $10,000.05
  definition result.municipality_population equals 1200
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $100.00
```

## 3. Art. 10 ter — frontera de la edad de 35 años

```catala
#[test]
declaration scope Test_Art10Ter_Age_Below_Threshold:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Age_Below_Threshold:
  # Frontera `u - 1` de la edad: con 34 años cumplidos el contribuyente es «menor de treinta y cinco
  # años» y conserva la deducción.
  definition result.taxpayer_age equals 34
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,000.00

#[test]
declaration scope Test_Art10Ter_Age_At_Threshold:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Age_At_Threshold:
  # Frontera `u` de la edad: 35 años cumplidos no son «menores de treinta y cinco» (ADR 003 §1.1,
  # «menor de N años» es `completed_age < N`) y la deducción es nula.
  definition result.taxpayer_age equals 35
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0.00

#[test]
declaration scope Test_Art10Ter_Age_Above_Threshold:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Age_Above_Threshold:
  # Frontera `u + 1` de la edad: 36 años quedan fuera del supuesto del art. 10 ter.1.
  definition result.taxpayer_age equals 36
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0.00
```

## 4. Art. 10 ter — frontera de los 2.500 habitantes del municipio

```catala
#[test]
declaration scope Test_Art10Ter_Population_Below_Threshold:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Population_Below_Threshold:
  # Frontera `u - 1` de la población: 2.499 habitantes son «inferior a 2.500» y el municipio entra en
  # el supuesto del precepto.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,000.00

#[test]
declaration scope Test_Art10Ter_Population_At_Threshold:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Population_At_Threshold:
  # Frontera `u` de la población: 2.500 habitantes exactos no son «inferiores a 2.500» y el inmueble
  # deja de estar en un municipio en riesgo de despoblación (ADR 003 §1.1, «inferior a» es `<`).
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 2500
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0.00

#[test]
declaration scope Test_Art10Ter_Population_Above_Threshold:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Population_Above_Threshold:
  # Frontera `u + 1` de la población: 2.501 habitantes quedan fuera.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 2501
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0.00
```

## 5. Art. 10 ter — residencia y límite de base imponible del art. 18.2

```catala
#[test]
declaration scope Test_Art10Ter_Residence_Not_Maintained:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Residence_Not_Maintained:
  # Art. 10 ter.1: la deducción exige que el contribuyente «mantenga la residencia habitual en dicho
  # municipio y su vivienda durante el período impositivo en el que se produzca la adquisición y en
  # los 3 períodos impositivos siguientes». Sin ese mantenimiento no hay derecho (art. 10 ter.3).
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 1200
  definition result.residence_maintained equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0.00

#[test]
declaration scope Test_Art10Ter_Income_Limit_Not_Met:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Income_Limit_Not_Met:
  # Art. 18.2: el límite de base imponible —30.930 euros por cada miembro de la unidad familiar—
  # llega resuelto de `Madrid_deduction_limits.MadridDeductionsIncomeLimits` (W2-M-17). Superado el
  # límite, la deducción del art. 10 ter es nula.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 1200
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.depopulation_housing_acquisition_deduction = $0.00
```

## 6. Art. 10 ter — el divisor de las décimas partes

El reparto del art. 10 ter.1, párrafo segundo, es `1 / 10`: la deducción de cada ejercicio es la décima
parte del 10 % del precio.

```catala
#[test]
declaration scope Test_Art10Ter_Ten_Tenths_Divide_The_Total:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction

scope Test_Art10Ter_Ten_Tenths_Divide_The_Total:
  # «se prorrateará por décimas partes»: el 10 % de 10.000,00 euros son 1.000,00 de deducción total,
  # que repartidos en diez décimas partes dan 100,00 euros en el período de la adquisición y en cada
  # uno de los nueve siguientes.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $10,000.00
  definition result.municipality_population equals 1200
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $100.00
```

## 7. Art. 13 — el 10 % del precio, el reparto en décimas y el tope anual

```catala
#[test]
declaration scope Test_Art13_Ten_Percent_Of_The_Price:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction

scope Test_Art13_Ten_Percent_Of_The_Price:
  # «el 10 por ciento de su precio de adquisición» (art. 13.1) repartido en las diez décimas partes
  # del párrafo segundo: 10.000,00 euros de deducción total y 1.000,00 en el período de la adquisición
  # y en cada uno de los nueve siguientes.
  definition result.acquisition_price equals $100,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $1,000.00

#[test]
declaration scope Test_Art13_Cap_Below_Threshold:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction

scope Test_Art13_Cap_Below_Threshold:
  # Frontera `u - 0,01` del tope en el espacio de la salida: el 1 % de 154.649,00 euros son 1.546,49.
  definition result.acquisition_price equals $154,649.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $1,546.49

#[test]
declaration scope Test_Art13_Cap_At_Threshold:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction

scope Test_Art13_Cap_At_Threshold:
  # Frontera `u` del tope: el 1 % de 154.650,00 euros es exactamente 1.546,50 y la cota no muerde.
  definition result.acquisition_price equals $154,650.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $1,546.50

#[test]
declaration scope Test_Art13_Cap_Above_Threshold:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction

scope Test_Art13_Cap_Above_Threshold:
  # Frontera `u + 0,01` del tope, en el espacio de la entrada: el 1 % de 154.651,00 euros serían
  # $1,546.51 sin la cota del art. 13.1, párrafo segundo.
  definition result.acquisition_price equals $154,651.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $1,546.50

#[test]
declaration scope Test_Art13_Income_Limit_Not_Met:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction

scope Test_Art13_Income_Limit_Not_Met:
  # Art. 18.2: el art. 13 está entre las deducciones sometidas al límite de base imponible; superado,
  # la deducción es nula.
  definition result.acquisition_price equals $100,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.birth_or_adoption_housing_deduction = $0.00

#[test]
declaration scope Test_Art13_Zero_Price:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction

scope Test_Art13_Zero_Price:
  # Frontera `$0`: sin precio de adquisición no hay deducción.
  definition result.acquisition_price equals $0.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $0.00

#[test]
declaration scope Test_Art13_One_Cent_Price:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction

scope Test_Art13_One_Cent_Price:
  # Frontera `$0,01`: el 1 % de un céntimo es 0,0001 y la deducción sigue siendo nula tras el único
  # redondeo al céntimo.
  definition result.acquisition_price equals $0.01
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $0.00

#[test]
declaration scope Test_Art13_Ten_Tenths_Divide_The_Total:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction

scope Test_Art13_Ten_Tenths_Divide_The_Total:
  # Mismo reparto del art. 13.1, párrafo segundo: el 10 % de 10.000,00 euros son 1.000,00 de
  # deducción total, que repartidos en diez décimas partes dan 100,00 euros por ejercicio.
  definition result.acquisition_price equals $10,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $100.00
```
