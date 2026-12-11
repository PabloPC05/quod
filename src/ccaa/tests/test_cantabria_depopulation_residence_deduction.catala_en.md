> Using Cantabria_depopulation_residence_deduction

# Tests de frontera — W2-CB-15. Deducción por residencia habitual en un municipio afectado por
# riesgo de despoblamiento (art. 2.11.5)

El art. 2.11.5 tiene tres fronteras: el porcentaje del 20 %, el tope de 500 euros por contribuyente
y la edad menor de cuarenta años a la fecha de devengo.

El porcentaje se prueba a través del importe resultante, porque el texto no fija un umbral en euros
sino una proporción de la cuota íntegra autonómica: con una cuota de 2.499,95 euros el 20 % son
499,99 y con 2.500,05 euros son 500,01, de modo que los dos lados del tope quedan anclados en su
propio céntimo, y el tope exacto en 2.500,00 euros. El tope de 500 euros se prueba en 499,99, 500,00
y 500,01 euros de deducción, y el suelo en 0,00 y 0,01 euros. La frontera de los cuarenta años no
tiene céntimo posible porque la edad es un entero de años cumplidos: se prueba con la fecha de
devengo en el día del cuadragésimo aniversario, el día anterior y el día siguiente.

El importe esperado de cada caso está calculado a mano desde el texto legal, sin ejecutar el módulo:
el 20 % de la cuota íntegra autonómica, acotado a 500 euros, repetido por cada contribuyente con
derecho. La cadena se compone en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1), de
modo que el céntimo de los casos de frontera es el del producto exacto.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con la cuota íntegra
autonómica negativa y el contador de contribuyentes negativo, que el suelo en `$0` y el
`Integer.max of (…, 0)` llevan a 0,00 (ADR 003 §4.1 y §4.4); y `boundary_dates`, con el 29 de
febrero bisiesto de 1988 y con las fechas de fin de mes 2026-02-28 y 2026-12-31, que es donde
`Fiscal_types.CompletedAge` recorta el aniversario (ADR 003 §2.2).

## Tope por contribuyente y fronteras del 20 %

```catala
#[test]
declaration scope Test_W2CB15_Tope_Exacto_Un_Contribuyente:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Tope_Exacto_Un_Contribuyente:
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  # Frontera del tope en su valor exacto: el 20 % de 2.500,00 euros son 500,00, justo el límite
  # legal, y la deducción es el tope entero.
  assertion result.depopulation_residence_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2CB15_Tope_Por_Debajo_Un_Centimo:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Tope_Por_Debajo_Un_Centimo:
  definition result.regional_gross_tax equals $2,499.95
  definition result.taxpayer_birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  # Un céntimo por debajo del tope: el 20 % de 2.499,95 euros son 499,99 y no hay nada que acotar.
  assertion result.depopulation_residence_deduction = $499.99
```
```catala
#[test]
declaration scope Test_W2CB15_Tope_Por_Encima_Un_Centimo:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Tope_Por_Encima_Un_Centimo:
  definition result.regional_gross_tax equals $2,500.05
  definition result.taxpayer_birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  # Un céntimo por encima del tope: el 20 % serían 500,01 y la deducción se queda en 500,00.
  assertion result.depopulation_residence_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2CB15_Suelo_Cuota_Cero:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Suelo_Cuota_Cero:
  definition result.regional_gross_tax equals $0.00
  definition result.taxpayer_birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  # Suelo en $0: sin cuota íntegra autonómica no hay base sobre la que aplicar el 20 %.
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB15_Suelo_Cuota_Un_Centimo:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Suelo_Cuota_Un_Centimo:
  definition result.regional_gross_tax equals $0.05
  definition result.taxpayer_birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  # Un céntimo por encima del suelo: el 20 % de 0,05 euros es 0,01 y es la deducción mínima.
  assertion result.depopulation_residence_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2CB15_Cuota_Negativa:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Cuota_Negativa:
  definition result.regional_gross_tax equals -$1,000.00
  definition result.taxpayer_birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  # Clase `negative_money`: una cuota íntegra autonómica negativa está fuera de dominio y el suelo
  # en `$0` (ADR 003 §4.1) deja la deducción en 0,00 en lugar de restar de la cuota.
  assertion result.depopulation_residence_deduction = $0.00
```

## Repetición por contribuyente en tributación conjunta

```catala
#[test]
declaration scope Test_W2CB15_Dos_Contribuyentes_Tope_Entero:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Dos_Contribuyentes_Tope_Entero:
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 2
  # Párrafo segundo del art. 2.11.5: el tope de 500 euros «es aplicable por cada uno de los
  # contribuyentes que cumpla los requisitos», así que dos declarantes con derecho son 1.000,00.
  assertion result.depopulation_residence_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2CB15_Tres_Contribuyentes_Sin_Tope:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Tres_Contribuyentes_Sin_Tope:
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 3
  # El tope se aplica por contribuyente antes de multiplicar: el 20 % de 1.000,00 euros es 200,00
  # por declarante y tres declarantes con derecho son 600,00, sin volver a acotar el total.
  assertion result.depopulation_residence_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2CB15_Cero_Contribuyentes:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Cero_Contribuyentes:
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 0
  # Ningún contribuyente con derecho: la cuantía del párrafo segundo no se repite y es 0,00.
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB15_Contribuyentes_Negativos:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Contribuyentes_Negativos:
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals -1
  # Clase `negative_money` en el contador de titulares: un número negativo de contribuyentes está
  # fuera de dominio y se acota con `Integer.max of (…, 0)` (ADR 003 §4.1), sin invertir el signo.
  assertion result.depopulation_residence_deduction = $0.00
```

## Frontera de los cuarenta años y fechas de frontera

```catala
#[test]
declaration scope Test_W2CB15_Edad_Vispera_De_Los_Cuarenta:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Edad_Vispera_De_Los_Cuarenta:
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-06-14|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  # 39 años cumplidos el día anterior al cuadragésimo aniversario: la edad es 39, menor de 40, y la
  # deducción entra con el tope entero.
  assertion result.depopulation_residence_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2CB15_Edad_Cuarenta_Exactos:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Edad_Cuarenta_Exactos:
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1986-06-15|
  definition result.accrual_date equals |2026-06-15|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  # Frontera en su valor exacto: el día del cuadragésimo aniversario la edad cumplida es 40 y
  # «menor de 40 años» es `< 40` (ADR 002), así que ya no hay derecho a la deducción.
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB15_Edad_Pasados_Los_Cuarenta:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Edad_Pasados_Los_Cuarenta:
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1986-01-31|
  definition result.accrual_date equals |2026-01-31|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  # Un año después del cuadragésimo aniversario, en fecha de fin de mes: la edad es 41 y la
  # deducción es 0,00. La fecha |2026-01-31| cubre además la clase `boundary_dates`.
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB15_Nacido_En_Ano_Bisiesto:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Nacido_En_Ano_Bisiesto:
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 1
  # Clase `boundary_dates`: el 29 de febrero de 1988 y un devengo en 2026-02-28 (fin de mes, año no
  # bisiesto). El aniversario se recorta al 28 de febrero (ADR 003 §2.2), la edad es ya 38 cumplidos
  # y la deducción entra con el tope entero.
  assertion result.depopulation_residence_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2CB15_Edad_Fuera_De_Rango_Con_Tres_Contribuyentes:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Edad_Fuera_De_Rango_Con_Tres_Contribuyentes:
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1950-02-28|
  definition result.accrual_date equals |2026-02-28|
  definition result.resided_whole_year_in_depopulation_municipality equals true
  definition result.qualifying_contributors equals 3
  # Sin el requisito de edad no hay derecho aunque la residencia y el número de contribuyentes
  # acompañen: la excepción del art. 2.11.5 deja la deducción en 0,00 y no se repite por titular.
  assertion result.depopulation_residence_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB15_Sin_Residencia_Todo_El_Ano:
  output result scope Cantabria_depopulation_residence_deduction.CantabriaDepopulationResidenceDeduction
scope Test_W2CB15_Sin_Residencia_Todo_El_Ano:
  definition result.regional_gross_tax equals $2,500.00
  definition result.taxpayer_birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.resided_whole_year_in_depopulation_municipality equals false
  definition result.qualifying_contributors equals 2
  # La residencia «durante todo el año natural» no se acredita y la excepción del art. 2.11.5 deja
  # la deducción en 0,00, sin que el número de contribuyentes la reabra.
  assertion result.depopulation_residence_deduction = $0.00
```
