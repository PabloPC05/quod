> Using Bizkaia_capital_gains

# Tests (Oracle) — W2-BI-09 Ganancias y pérdidas patrimoniales: norma general y transmisiones onerosas y lucrativas (arts. 44, 45 y 46)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo o
la `catala-metadata` congelada no reproducen la Norma Foral, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/bizkaia/NF-13-2013.md` (texto derivado del PDF oficial
`sources/ccaa/2026/bizkaia/NF-13-2013_consolidada_2026-01-01.pdf`, SHA-256 `2b7cc6bf5473…`,
consolidado a 2026-01-01; ADR 008), **artículos 44, 45 y 46** completos (líneas 1263-1299). La interfaz
que se prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/bizkaia.json`, con
huella `994dcaf9f14b1a0f75c7b7d22d374fed86fa95ce3c78fb665263e0c24f1c0de2`.

## 0. Texto del artículo (cita literal)

###### Artículo 44. Importe de las ganancias o pérdidas patrimoniales. Norma general.

1. El importe de las ganancias o pérdidas patrimoniales será:

a) En el supuesto de transmisión onerosa o lucrativa, la diferencia entre los valores de adquisición, actualizado cuando proceda de conformidad con lo dispuesto en el artículo siguiente, y transmisión de los elementos patrimoniales.

b) En los demás supuestos, el valor de mercado de los elementos patrimoniales o partes proporcionales, en su caso.

2. Si se hubiesen efectuado mejoras en los elementos patrimoniales transmitidos, se distinguirá la parte del valor de enajenación que corresponda a cada componente del mismo.

###### Artículo 45. Transmisiones a título oneroso.

1. El valor de adquisición estará formado por la suma de:

a) El importe real por el que dicha adquisición se hubiere efectuado.

b) El coste de las inversiones y mejoras efectuadas en los bienes adquiridos y los gastos y tributos inherentes a la adquisición, excluidos los intereses, que hubieran sido satisfechos por el adquirente.

Este valor se minorará, cuando proceda, en el importe de las amortizaciones reglamentariamente practicadas, computándose, en todo caso, la amortización mínima.

2. El valor de adquisición a que se refiere el apartado anterior se actualizará mediante la aplicación de los coeficientes que se aprueben reglamentariamente, atendiendo principalmente a la evolución del índice de precios del consumo producido desde la fecha de adquisición de los elementos patrimoniales y de la estimada para el ejercicio de su transmisión. Los coeficientes se aplicarán de la siguiente manera:

a) Sobre los importes a que se refieren las letras a) y b) del apartado anterior, atendiendo al año en que se hayan satisfecho.

b) Sobre las amortizaciones, atendiendo al año al que correspondan.

3. El valor de transmisión será el importe real por el que la enajenación se hubiese efectuado. De este valor se deducirán los gastos y tributos a que se refiere la letra b) del apartado 1 anterior en cuanto resulten satisfechos por el transmitente.

Por importe real del valor de enajenación se tomará el efectivamente satisfecho, siempre que no resulte inferior al normal de mercado, en cuyo caso prevalecerá éste.

###### Artículo 46. Transmisiones a título lucrativo.

Cuando la adquisición o la transmisión hubiere sido a título lucrativo se aplicarán las reglas del artículo anterior, tomando por importe real de los valores respectivos aquellos que resulten de la aplicación de las normas del Impuesto sobre Sucesiones y Donaciones.

En las adquisiciones lucrativas por título sucesorio con eficacia de presente a que se refiere la letra b) del apartado 2 del artículo 41 de esta Norma Foral, se tomará como valor de adquisición de los bienes a efectos de futuras transmisiones el que tuvieran en el momento de la entrega de los bienes por parte del donante al donatario, excepto que el donatario transmita los mismos bienes antes de que se produzca el fallecimiento del donante, en cuyo caso el donatario se subrogará, respecto de los valores y fechas de adquisición de dichos bienes, en la posición del donante, conservando los que tuviera éste con anterioridad al pacto sucesorio con eficacia de presente.

En las adquisiciones a que se refieren las letras c), d) y f) del apartado 2 del artículo 41 de esta Norma Foral, que sean lucrativas, el donatario se subrogará, respecto de los valores y fechas de adquisición de dichos bienes, en la posición del donante.

## 1. Reglas de traducción aplicadas

| Frase del texto fijado | Operación que se prueba | Respaldo |
| :--- | :--- | :--- |
| art. 45.1, primer párrafo, letras a) y b): «estará formado por la suma de: a) El importe real … b) El coste de las inversiones y mejoras … y los gastos y tributos inherentes a la adquisición» | `real_acquisition_amount + lucrative_acquisition_value + acquisition_expenses_and_taxes + improvements_and_investments`, en `money` (suma exacta de importes legales) | literal del art. 45.1; ADR 003 §3.b |
| art. 45.1, segundo párrafo: «Este valor se minorará … en el importe de las amortizaciones … computándose, en todo caso, la amortización mínima» | se resta `accumulated_depreciation`; el importe del llamador ya incorpora la amortización mínima | literal del art. 45.1 |
| art. 45.1.b): «excluidos los intereses» | los intereses no tienen entrada propia: el llamador los deja fuera de `acquisition_expenses_and_taxes` | literal del art. 45.1.b) |
| art. 45.2.a): «Sobre los importes a que se refieren las letras a) y b) del apartado anterior, atendiendo al año en que se hayan satisfecho» | `(importes de 45.1.a y 45.1.b) × updating_coefficient_for_acquisition` | literal del art. 45.2.a) |
| art. 45.2.b): «Sobre las amortizaciones, atendiendo al año al que correspondan» | `accumulated_depreciation × updating_coefficient_for_depreciation`, que se **resta** | literal del art. 45.2.b) |
| art. 45.2, primer párrafo: «El valor de adquisición … se actualizará» | la actualización forma parte del valor publicado: `acquisition_value` es el valor ya actualizado | literal del art. 45.2 |
| redondeo de la actualización | toda la cadena (productos y resta de coeficientes) en `decimal` y **una sola** conversión a `money` al final | ADR 003 §3.d.1 y §3.c.3 |
| art. 45.3, primer párrafo: «El valor de transmisión será el importe real … De este valor se deducirán los gastos y tributos» | `transmission_value = (importe real de enajenación) − transmission_expenses_and_taxes` | literal del art. 45.3 |
| art. 45.3, segundo párrafo: «siempre que no resulte inferior al normal de mercado, en cuyo caso prevalecerá éste» | el importe real de enajenación se sustituye por `normal_market_value` cuando es menor: `Money.max of (real_transmission_amount, normal_market_value)` | literal del art. 45.3; ADR 003 §3.b |
| art. 46, primer párrafo: «se aplicarán las reglas del artículo anterior, tomando por importe real de los valores respectivos aquellos que resulten … del Impuesto sobre Sucesiones y Donaciones» | el valor del ISyD entra por `lucrative_acquisition_value` y se trata como importe real de adquisición; el resto del art. 45 se aplica igual, actualización incluida | literal del art. 46 |
| art. 44.1.a): «la diferencia entre los valores de adquisición … y transmisión» | `capital_gain_or_loss = transmission_value − acquisition_value` | literal del art. 44.1.a) |
| signo del resultado | no se acota en `$0`: una pérdida patrimonial es un importe negativo que el art. 43 compensa después | ADR 003 §4.1; nota del backlog |

La fórmula que se prueba es, por tanto:

```
gross_acquisition  = real_acquisition_amount + lucrative_acquisition_value
                   + acquisition_expenses_and_taxes + improvements_and_investments     (money, exacto)
acquisition_value  = money( decimal(gross_acquisition) × updating_coefficient_for_acquisition
                            − decimal(accumulated_depreciation) × updating_coefficient_for_depreciation )
transmission_value = money( Money.max of (real_transmission_amount, normal_market_value)
                            − transmission_expenses_and_taxes )
capital_gain_or_loss = transmission_value − acquisition_value                          (money, exacto)
```

### 1.1 Contrato del llamador que fijan los casos

La `catala-metadata` congelada recibe el valor del Impuesto sobre Sucesiones y Donaciones por un canal
propio (`lucrative_acquisition_value`) y el importe real oneroso por otro (`real_acquisition_amount`),
sin ninguna entrada que declare si la adquisición o la transmisión fueron onerosas o lucrativas. El
art. 46 es condicional («Cuando la adquisición o la transmisión hubiere sido a título lucrativo»), así
que el título lo resuelve el llamador y **cada caso de este fichero entrega cero en el canal que no
procede**: `lucrative_acquisition_value = $0.00` en los onerosos y `real_acquisition_amount = $0.00` en
los lucrativos. Con esa convención, la suma del §1 y una sustitución condicional («si el valor lucrativo
es positivo, es él el importe real») publican el mismo resultado en todos los casos, y la diferencia
queda documentada como duda en §6.1.

## 2. Cuentas a mano (una línea por caso)

Coeficientes `1.00` / `1.00` salvo donde la columna lo diga: es el caso en que el art. 45.2 no altera
nada y los dos usos de la expresión «valor de adquisición» (antes y después de actualizar) coinciden, de
modo que esos casos no discriminan esa lectura.

| Caso | A adq. | ISyD | Gastos | Mejoras | Amort. | C.adq | C.amort | Real enaj. | Gastos enaj. | Mercado | Valor adq. | Valor trans. | Ganancia/pérdida |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Art_44_1_a_Zero | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 0,00 | 0,00 | 0,00 | $0.00 | $0.00 | $0.00 |
| Acquisition_One_Cent | 0,01 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 0,02 | 0,00 | 0,00 | $0.01 | $0.02 | $0.01 |
| Onerous_Simple | 100.000,00 | 0,00 | 2.000,00 | 0,00 | 0,00 | 1,00 | 1,00 | 150.000,00 | 1.500,00 | 0,00 | $102,000.00 | $148,500.00 | $46,500.00 |
| Expenses_And_Improvements | 50.000,00 | 0,00 | 1.000,00 | 20.000,00 | 5.000,00 | 1,00 | 1,00 | 90.000,00 | 0,00 | 0,00 | $66,000.00 | $90,000.00 | $24,000.00 |
| Depreciation_Equals_Gross | 30.000,00 | 0,00 | 0,00 | 0,00 | 30.000,00 | 1,00 | 1,00 | 10.000,00 | 0,00 | 0,00 | $0.00 | $10,000.00 | $10,000.00 |
| Depreciation_Above_Gross | 10.000,00 | 0,00 | 0,00 | 0,00 | 12.000,00 | 1,00 | 1,00 | 5.000,00 | 0,00 | 0,00 | −$2,000.00 | $5,000.00 | $7,000.00 |
| Transmission_One_Cent | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 0,01 | 0,00 | 0,00 | $0.00 | $0.01 | $0.01 |
| Expenses_One_Cent | 1.000,01 | 0,00 | 0,01 | 0,00 | 0,00 | 1,00 | 1,00 | 1.000,02 | 0,00 | 0,00 | $1,000.02 | $1,000.02 | $0.00 |
| Update_Both_Coefficients | 100.000,00 | 0,00 | 0,00 | 0,00 | 20.000,00 | 1,10 | 1,05 | 150.000,00 | 0,00 | 0,00 | $89,000.00 | $150,000.00 | $61,000.00 |
| Update_Single_Rounding | 250.000,50 | 0,00 | 0,00 | 0,00 | 40.000,20 | 1,0100 | 1,0100 | 0,00 | 0,00 | 0,00 | $212,100.30 | $0.00 | −$212,100.30 |
| Update_Coefficient_Zero | 10.000,00 | 0,00 | 0,00 | 0,00 | 2.000,00 | 0,00 | 1,05 | 0,00 | 0,00 | 0,00 | −$2,100.00 | $0.00 | $2,100.00 |
| Update_Coefficient_Below_One | 100.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,95 | 1,00 | 90.000,00 | 0,00 | 0,00 | $95,000.00 | $90,000.00 | −$5,000.00 |
| Market_Below_Real | 80.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 100.000,00 | 2.000,00 | 90.000,00 | $80,000.00 | $98,000.00 | $18,000.00 |
| Market_Equal_Real | 80.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 100.000,00 | 2.000,00 | 100.000,00 | $80,000.00 | $98,000.00 | $18,000.00 |
| Market_Above_Real | 80.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 100.000,00 | 2.000,00 | 120.000,00 | $80,000.00 | $118,000.00 | $38,000.00 |
| Market_Above_Real_One_Cent | 80.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 100.000,00 | 2.000,00 | 100.000,01 | $80,000.00 | $98,000.01 | $18,000.01 |
| Market_Below_Real_One_Cent | 80.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 100.000,01 | 2.000,00 | 100.000,00 | $80,000.00 | $98,000.01 | $18,000.01 |
| Market_Only_Real_Zero | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 0,00 | 1.000,00 | 250.000,55 | $0.00 | $249,000.55 | $249,000.55 |
| Loss_Rescued_By_Market | 100.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 50.000,00 | 0,00 | 120.000,00 | $100,000.00 | $120,000.00 | $20,000.00 |
| Lucrative_Acquisition | 0,00 | 200.000,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 250.000,00 | 0,00 | 0,00 | $200,000.00 | $250,000.00 | $50,000.00 |
| Lucrative_Acquisition_Expenses_Improvements | 0,00 | 200.000,00 | 3.000,00 | 7.000,00 | 0,00 | 1,00 | 1,00 | 300.000,00 | 0,00 | 0,00 | $210,000.00 | $300,000.00 | $90,000.00 |
| Lucrative_Acquisition_Updated | 0,00 | 200.000,00 | 0,00 | 0,00 | 0,00 | 1,10 | 1,00 | 250.000,00 | 0,00 | 0,00 | $220,000.00 | $250,000.00 | $30,000.00 |
| Lucrative_Acquisition_Depreciated | 0,00 | 200.000,00 | 0,00 | 0,00 | 50.000,00 | 1,00 | 1,00 | 250.000,00 | 0,00 | 0,00 | $150,000.00 | $250,000.00 | $100,000.00 |
| Lucrative_Transmission | 0,00 | 100.000,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 180.000,00 | 0,00 | 0,00 | $100,000.00 | $180,000.00 | $80,000.00 |
| Negative_Acquisition | −1.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 0,00 | 0,00 | 0,00 | −$1,000.00 | $0.00 | $1,000.00 |
| Negative_Expenses | 5.000,00 | 0,00 | −250,00 | 0,00 | 0,00 | 1,00 | 1,00 | 5.000,00 | 0,00 | 0,00 | $4,750.00 | $5,000.00 | $250.00 |
| Negative_Improvements | 5.000,00 | 0,00 | 0,00 | −1.000,00 | 0,00 | 1,00 | 1,00 | 5.000,00 | 0,00 | 0,00 | $4,000.00 | $5,000.00 | $1,000.00 |
| Negative_Depreciation | 5.000,00 | 0,00 | 0,00 | 0,00 | −200,00 | 1,00 | 1,00 | 5.000,00 | 0,00 | 0,00 | $5,200.00 | $5,000.00 | −$200.00 |
| Negative_Transmission_Expenses | 5.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 10.000,00 | −500,00 | 0,00 | $5,000.00 | $10,500.00 | $5,500.00 |
| Gain_Exactly_Zero | 100.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 100.000,00 | 0,00 | 0,00 | $100,000.00 | $100,000.00 | $0.00 |
| Gain_One_Cent_Positive | 100.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 100.000,01 | 0,00 | 0,00 | $100,000.00 | $100,000.01 | $0.01 |
| Gain_One_Cent_Negative | 100.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1,00 | 1,00 | 99.999,99 | 0,00 | 0,00 | $100,000.00 | $99,999.99 | −$0.01 |

Las tres cuentas que no son sumas ni restas exactas, escritas enteras:

1. **Update_Both_Coefficients** (art. 45.2 con los dos coeficientes distintos): 100.000,00 × 1,10 =
   110.000,00; 20.000,00 × 1,05 = 21.000,00; 110.000,00 − 21.000,00 = **89.000,00**. No hay fracción de
   céntimo: este caso fija **qué** se actualiza con cada coeficiente, no cómo se redondea.
2. **Update_Single_Rounding** (ADR 003 §3.d): 250.000,50 × 1,0100 = 252.500,505; 40.000,20 × 1,0100 =
   40.400,202; 252.500,505 − 40.400,202 = **212.100,303** → una sola conversión a `money`:
   **$212,100.30**. Redondeando por operación (prohibido, ADR 003 §3.c.3) saldría 252.500,51 − 40.400,20
   = 212.100,31: el caso discrimina las dos cadenas por un céntimo.
3. **Update_Coefficient_Zero**: 10.000,00 × 0,00 = 0,00; 2.000,00 × 1,05 = 2.100,00; 0,00 − 2.100,00 =
   **−2.100,00**. El art. 45.2.b) resta la amortización actualizada aunque el importe actualizado de
   adquisición sea cero, y el texto no acota el resultado en cero (§6.3).

## 3. Prelación que el texto impone

Los arts. 44 a 46 no traen `label` ni `exception`: no hay supuestos excluyentes que resolver, sino sumas
y sustituciones. Lo que el texto hace prevalecer, y el caso que lo prueba:

1. **El art. 45.3, segundo párrafo, prevalece sobre el importe efectivamente satisfecho** cuando éste es
   inferior al normal de mercado: «en cuyo caso prevalecerá éste». `Market_Above_Real` publica 118.000,00
   = 120.000,00 − 2.000,00 y no 98.000,00 = 100.000,00 − 2.000,00. `Market_Equal_Real` prueba que la
   igualdad no activa la sustitución: el texto dice «inferior», no «igual o inferior».
2. **El art. 46 prevalece sobre el art. 45 en el valor, no en la regla**: en la adquisición lucrativa el
   importe real es el del Impuesto sobre Sucesiones y Donaciones y el resto del art. 45 se aplica sin
   cambios (gastos, mejoras, amortizaciones y actualización). `Lucrative_Acquisition`,
   `Lucrative_Acquisition_Expenses_Improvements`, `Lucrative_Acquisition_Updated` y
   `Lucrative_Acquisition_Depreciated` recorren las cuatro piezas, una por caso.
3. **El art. 45.1, segundo párrafo, prevalece sobre el valor de adquisición bruto**: las amortizaciones
   se restan «en todo caso», también cuando dejan el valor en cero (`Depreciation_Equals_Gross`) o por
   debajo (`Depreciation_Above_Gross`).
4. **El art. 45.1.b) excluye los intereses**: no hay entrada de intereses y el llamador los deja fuera de
   `acquisition_expenses_and_taxes`; ninguna resta de este fichero los introduce (§6.4).
5. **El art. 44.1.b) no se prueba aquí**: es «los demás supuestos», sin transmisión, y la
   `catala-metadata` congelada no tiene entrada que separe el art. 44.1.a) del 44.1.b) ni salida de valor
   de mercado pura (§6.5).

## 4. Fronteras y clases de entrada cubiertas

El ticket no declara `boundary_thresholds` (`docs/wave2_backlog/bizkaia.json`: `"boundary_thresholds":
[]`): los arts. 44, 45 y 46 no tienen ningún umbral en euros, ninguna edad y ningún porcentaje. Las
fronteras que sí existen son el **cero** de los importes del art. 45.1 y la **comparación entre el
importe real y el valor normal de mercado** del art. 45.3, que es el único umbral del precepto y lo fija
el llamador con sus dos importes.

| Frontera | `u − 0,01` | `u` | `u + 0,01` | `0` |
| :--- | :--- | :--- | :--- | :--- |
| Sustitución del art. 45.3 (real frente a mercado), con mercado 100.000,00 y gastos 2.000,00 | real 100.000,01 → `Market_Below_Real_One_Cent`: el real supera al mercado por un céntimo y prevalece el real | real 100.000,00 con mercado 100.000,00 → `Market_Equal_Real`: la igualdad no sustituye | real 100.000,00 con mercado 100.000,01 → `Market_Above_Real_One_Cent`: el mercado supera al real por un céntimo y prevalece el mercado | real 0,00 con mercado 250.000,55 → `Market_Only_Real_Zero`; real 0,01 → `Transmission_One_Cent` |
| Cero del valor de adquisición (art. 45.1) | gastos 0,00 y amortización 0,00 → `Art_44_1_a_Zero` | importe real 1.000,01 con gastos 0,01 → `Expenses_One_Cent` | amortización igual al bruto, valor 0,00 exacto → `Depreciation_Equals_Gross` | importe real 0,01 → `Acquisition_One_Cent` |
| Signo de la ganancia o pérdida (art. 44.1.a) | real de enajenación 99.999,99 → `Gain_One_Cent_Negative` (−$0.01) | real igual al valor de adquisición → `Gain_Exactly_Zero` ($0.00) | real de enajenación 100.000,01 → `Gain_One_Cent_Positive` ($0.01) | el cero es aquí el punto `u`, ya cubierto |

Los dos céntimos que rodean la sustitución del art. 45.3 son `Market_Below_Real_One_Cent` (el real un
céntimo por encima del mercado: prevalece el real) y `Market_Above_Real_One_Cent` (el mercado un céntimo
por encima del real: prevalece el mercado). Los dos publican 98.000,01 y aun así son casos distintos: el
segundo sustituye 100.000,00 por 100.000,01 y el primero deja el real 100.000,01, de modo que un módulo
que invierta el sentido de la comparación publica 98.000,00 en el primero.

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` (la única declarada por el ticket) | cinco importes negativos literales: `-$1,000.00` en `real_acquisition_amount`, `-$250.00` en `acquisition_expenses_and_taxes`, `-$1,000.00` en `improvements_and_investments`, `-$200.00` en `accumulated_depreciation` y `-$500.00` en `transmission_expenses_and_taxes` (§5.5), más los resultados con signo negativo: `-$2,000.00`, `-$2,100.00`, `-$212,100.30`, `-$5,000.00`, `-$200.00` y `-$0.01` |
| `zero_divisor` (no declarada) | no aplica: el ticket no declara `zero_divisor_fields` y ningún `input` del módulo es una base, un divisor, un denominador, unos cotitulares, unos meses ni unos días. Los arts. 44 a 46 no dividen: los coeficientes del art. 45.2 se **multiplican** |
| `empty_and_singleton_list` (no declarada) | no aplica: ningún `input` del módulo es una lista |
| `boundary_dates` (no declarada) | no aplica: ningún `input` del módulo es una fecha. «desde la fecha de adquisición» (art. 45.2) y «el año en que se hayan satisfecho» los resuelve el llamador al elegir el coeficiente |

## 5. Casos

### 5.1 Art. 44.1.a) y art. 45.1: composición del valor de adquisición

Coeficientes `1.00` en todos: el art. 45.2 no altera nada y el valor publicado es el del art. 45.1.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Art_44_1_a_Zero:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Art_44_1_a_Zero:
  # Art. 45.1 sin ningun componente y art. 45.3 sin importe real ni mercado: valor de adquisicion
  # 0,00, valor de transmision 0,00 y ganancia 0,00. Ningun suelo interviene: es el cero exacto.
  definition result.real_acquisition_amount equals $0.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $0.00
  assertion result.transmission_value = $0.00
  assertion result.capital_gain_or_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Acquisition_One_Cent:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Acquisition_One_Cent:
  # El centimo inferior del art. 45.1.a): valor de adquisicion 0,01. Real de enajenacion 0,02 (art.
  # 45.3) -> valor de transmision 0,02 y ganancia 0,02 - 0,01 = 0,01. Ninguna operacion redondea.
  definition result.real_acquisition_amount equals $0.01
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $0.02
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $0.01
  assertion result.transmission_value = $0.02
  assertion result.capital_gain_or_loss = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Onerous_Simple:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Onerous_Simple:
  # Caso de control oneroso. Art. 45.1: 100.000,00 + 2.000,00 de gastos = 102.000,00, sin
  # amortizaciones. Art. 45.3: 150.000,00 - 1.500,00 = 148.500,00 (mercado 0,00, no sustituye).
  # Art. 44.1.a): 148.500,00 - 102.000,00 = 46.500,00.
  definition result.real_acquisition_amount equals $100,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $2,000.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $150,000.00
  definition result.transmission_expenses_and_taxes equals $1,500.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $102,000.00
  assertion result.transmission_value = $148,500.00
  assertion result.capital_gain_or_loss = $46,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Expenses_And_Improvements:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Expenses_And_Improvements:
  # Art. 45.1.b) con las dos piezas y el segundo parrafo con la amortizacion, en una sola suma:
  # 50.000,00 + 1.000,00 de gastos + 20.000,00 de mejoras - 5.000,00 de amortizacion = 66.000,00.
  # Art. 45.3 sin gastos: 90.000,00. Ganancia 90.000,00 - 66.000,00 = 24.000,00.
  definition result.real_acquisition_amount equals $50,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $1,000.00
  definition result.improvements_and_investments equals $20,000.00
  definition result.accumulated_depreciation equals $5,000.00
  definition result.real_transmission_amount equals $90,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $66,000.00
  assertion result.transmission_value = $90,000.00
  assertion result.capital_gain_or_loss = $24,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Depreciation_Equals_Gross:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Depreciation_Equals_Gross:
  # Art. 45.1, segundo parrafo: la amortizacion minora «en todo caso», tambien si deja el valor de
  # adquisicion en cero. 30.000,00 - 30.000,00 = 0,00. Transmision 10.000,00 -> ganancia 10.000,00.
  definition result.real_acquisition_amount equals $30,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $30,000.00
  definition result.real_transmission_amount equals $10,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $0.00
  assertion result.transmission_value = $10,000.00
  assertion result.capital_gain_or_loss = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Depreciation_Above_Gross:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Depreciation_Above_Gross:
  # Amortizacion por encima del valor de adquisicion bruto: 10.000,00 - 12.000,00 = -2.000,00. Los
  # arts. 44 y 45 no acotan el valor de adquisicion en cero (ADR 003 §4.1: solo se acota donde la ley
  # lo dice, y aqui no lo dice). Transmision 5.000,00 -> ganancia 7.000,00.
  definition result.real_acquisition_amount equals $10,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $12,000.00
  definition result.real_transmission_amount equals $5,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = -$2,000.00
  assertion result.transmission_value = $5,000.00
  assertion result.capital_gain_or_loss = $7,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Transmission_One_Cent:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Transmission_One_Cent:
  # El centimo inferior del art. 45.3: importe real 0,01 sin gastos -> valor de transmision 0,01
  # frente a un valor de adquisicion 0,00. Ganancia 0,01.
  definition result.real_acquisition_amount equals $0.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $0.01
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $0.00
  assertion result.transmission_value = $0.01
  assertion result.capital_gain_or_loss = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Expenses_One_Cent:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Expenses_One_Cent:
  # Los dos importes al centimo: valor de adquisicion 1.000,01 + 0,01 = 1.000,02 y valor de
  # transmision 1.000,02. La ganancia es exactamente 0,00 y no -0,00: el signo no se inventa.
  definition result.real_acquisition_amount equals $1,000.01
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.01
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $1,000.02
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $1,000.02
  assertion result.transmission_value = $1,000.02
  assertion result.capital_gain_or_loss = $0.00
```

### 5.2 Art. 45.2: actualización del valor de adquisición con los dos coeficientes

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Update_Both_Coefficients:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Update_Both_Coefficients:
  # Art. 45.2.a) sobre el importe real: 100.000,00 x 1,10 = 110.000,00. Art. 45.2.b) sobre la
  # amortizacion, que se resta: 20.000,00 x 1,05 = 21.000,00. Valor de adquisicion actualizado
  # 110.000,00 - 21.000,00 = 89.000,00. Transmision 150.000,00 -> ganancia 61.000,00.
  definition result.real_acquisition_amount equals $100,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $20,000.00
  definition result.real_transmission_amount equals $150,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.10
  definition result.updating_coefficient_for_depreciation equals 1.05
  assertion result.acquisition_value = $89,000.00
  assertion result.transmission_value = $150,000.00
  assertion result.capital_gain_or_loss = $61,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Update_Single_Rounding:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Update_Single_Rounding:
  # ADR 003 §3.d: la cadena va en decimal y se convierte a money una sola vez.
  # 250.000,50 x 1,0100 = 252.500,505; 40.000,20 x 1,0100 = 40.400,202;
  # 252.500,505 - 40.400,202 = 212.100,303 -> $212,100.30 (un solo redondeo, mitad al alza).
  # Redondeando cada producto por separado saldria 252.500,51 - 40.400,20 = 212.100,31 y el caso
  # quedaria en rojo. Sin transmision: ganancia -212.100,30.
  definition result.real_acquisition_amount equals $250,000.50
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $40,000.20
  definition result.real_transmission_amount equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.0100
  definition result.updating_coefficient_for_depreciation equals 1.0100
  assertion result.acquisition_value = $212,100.30
  assertion result.transmission_value = $0.00
  assertion result.capital_gain_or_loss = -$212,100.30
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Update_Coefficient_Zero:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Update_Coefficient_Zero:
  # Coeficiente de actualizacion de adquisicion a cero (fuera del dominio del art. 45.2, cuyos
  # coeficientes son mayores o iguales que 1): 10.000,00 x 0,00 = 0,00; la amortizacion actualizada
  # sigue restándose, 2.000,00 x 1,05 = 2.100,00 -> valor de adquisicion -2.100,00. Ganancia 2.100,00.
  definition result.real_acquisition_amount equals $10,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $2,000.00
  definition result.real_transmission_amount equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 0.00
  definition result.updating_coefficient_for_depreciation equals 1.05
  assertion result.acquisition_value = -$2,100.00
  assertion result.transmission_value = $0.00
  assertion result.capital_gain_or_loss = $2,100.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Update_Coefficient_Below_One:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Update_Coefficient_Below_One:
  # Coeficiente menor que 1 (fuera de dominio por la razon del indice de precios del art. 45.2): el
  # modulo no lo acota ni lo invierte. 100.000,00 x 0,95 = 95.000,00; transmision 90.000,00 ->
  # perdida patrimonial -5.000,00, que se conserva con signo (ADR 003 §4.1).
  definition result.real_acquisition_amount equals $100,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $90,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 0.95
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $95,000.00
  assertion result.transmission_value = $90,000.00
  assertion result.capital_gain_or_loss = -$5,000.00
```

### 5.3 Art. 45.3: prelación del valor normal de mercado

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Market_Below_Real:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Market_Below_Real:
  # Art. 45.3, segundo parrafo: el efectivamente satisfecho (100.000,00) no es inferior al normal de
  # mercado (90.000,00), asi que no hay sustitucion. 100.000,00 - 2.000,00 = 98.000,00.
  definition result.real_acquisition_amount equals $80,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $100,000.00
  definition result.transmission_expenses_and_taxes equals $2,000.00
  definition result.normal_market_value equals $90,000.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $80,000.00
  assertion result.transmission_value = $98,000.00
  assertion result.capital_gain_or_loss = $18,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Market_Equal_Real:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Market_Equal_Real:
  # La frontera exacta: el texto dice «inferior», no «igual o inferior», de modo que en la igualdad
  # se toma el importe real. Los dos valen 100.000,00 y el resultado es el mismo: 98.000,00.
  definition result.real_acquisition_amount equals $80,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $100,000.00
  definition result.transmission_expenses_and_taxes equals $2,000.00
  definition result.normal_market_value equals $100,000.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $80,000.00
  assertion result.transmission_value = $98,000.00
  assertion result.capital_gain_or_loss = $18,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Market_Above_Real:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Market_Above_Real:
  # «en cuyo caso prevalecera este»: 100.000,00 < 120.000,00, luego el importe real pasa a ser
  # 120.000,00 y los gastos se deducen de ese importe ya sustituido: 120.000,00 - 2.000,00 =
  # 118.000,00. Ganancia 118.000,00 - 80.000,00 = 38.000,00 (y no 18.000,00).
  definition result.real_acquisition_amount equals $80,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $100,000.00
  definition result.transmission_expenses_and_taxes equals $2,000.00
  definition result.normal_market_value equals $120,000.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $80,000.00
  assertion result.transmission_value = $118,000.00
  assertion result.capital_gain_or_loss = $38,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Market_Above_Real_One_Cent:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Market_Above_Real_One_Cent:
  # El mercado supera al real por un centimo: 100.000,01 - 2.000,00 = 98.000,01. Un modulo que
  # invierta la comparacion publica 98.000,00 y este caso lo delata.
  definition result.real_acquisition_amount equals $80,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $100,000.00
  definition result.transmission_expenses_and_taxes equals $2,000.00
  definition result.normal_market_value equals $100,000.01
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $80,000.00
  assertion result.transmission_value = $98,000.01
  assertion result.capital_gain_or_loss = $18,000.01
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Market_Below_Real_One_Cent:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Market_Below_Real_One_Cent:
  # El real supera al mercado por un centimo: no hay sustitucion y la transmision es
  # 100.000,01 - 2.000,00 = 98.000,01. Mismo importe que el caso anterior y decision contraria.
  definition result.real_acquisition_amount equals $80,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $100,000.01
  definition result.transmission_expenses_and_taxes equals $2,000.00
  definition result.normal_market_value equals $100,000.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $80,000.00
  assertion result.transmission_value = $98,000.01
  assertion result.capital_gain_or_loss = $18,000.01
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Market_Only_Real_Zero:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Market_Only_Real_Zero:
  # Importe real cero y mercado 250.000,55: prevalece el mercado. 250.000,55 - 1.000,00 =
  # 249.000,55, y con valor de adquisicion cero la ganancia coincide con el valor de transmision.
  definition result.real_acquisition_amount equals $0.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $0.00
  definition result.transmission_expenses_and_taxes equals $1,000.00
  definition result.normal_market_value equals $250,000.55
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $0.00
  assertion result.transmission_value = $249,000.55
  assertion result.capital_gain_or_loss = $249,000.55
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Loss_Rescued_By_Market:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Loss_Rescued_By_Market:
  # El art. 45.3 convierte en ganancia lo que sin el seria una perdida: un real de 50.000,00 frente
  # a un valor de adquisicion de 100.000,00 daria -50.000,00, pero el mercado es 120.000,00 y
  # prevalece. Ganancia 120.000,00 - 100.000,00 = 20.000,00.
  definition result.real_acquisition_amount equals $100,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $50,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $120,000.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $100,000.00
  assertion result.transmission_value = $120,000.00
  assertion result.capital_gain_or_loss = $20,000.00
```

### 5.4 Art. 46: adquisiciones y transmisiones a título lucrativo

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Lucrative_Acquisition:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Lucrative_Acquisition:
  # Art. 46: el importe real de adquisicion es el del Impuesto sobre Sucesiones y Donaciones.
  # 200.000,00 sin gastos -> valor de adquisicion 200.000,00. Enajenacion 250.000,00 sin gastos ->
  # ganancia 50.000,00. El canal oneroso va a cero (§1.1).
  definition result.real_acquisition_amount equals $0.00
  definition result.lucrative_acquisition_value equals $200,000.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $250,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $200,000.00
  assertion result.transmission_value = $250,000.00
  assertion result.capital_gain_or_loss = $50,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Lucrative_Acquisition_Expenses_Improvements:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Lucrative_Acquisition_Expenses_Improvements:
  # Art. 46 remite a «las reglas del articulo anterior»: sobre el valor del ISyD se suman los gastos
  # y las mejoras del art. 45.1.b). 200.000,00 + 3.000,00 + 7.000,00 = 210.000,00. Transmision
  # 300.000,00 -> ganancia 90.000,00.
  definition result.real_acquisition_amount equals $0.00
  definition result.lucrative_acquisition_value equals $200,000.00
  definition result.acquisition_expenses_and_taxes equals $3,000.00
  definition result.improvements_and_investments equals $7,000.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $300,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $210,000.00
  assertion result.transmission_value = $300,000.00
  assertion result.capital_gain_or_loss = $90,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Lucrative_Acquisition_Updated:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Lucrative_Acquisition_Updated:
  # El art. 46 aplica «las reglas del articulo anterior», y el art. 45.2 actualiza el valor de
  # adquisicion: 200.000,00 x 1,10 = 220.000,00. Transmision 250.000,00 -> ganancia 30.000,00.
  definition result.real_acquisition_amount equals $0.00
  definition result.lucrative_acquisition_value equals $200,000.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $250,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.10
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $220,000.00
  assertion result.transmission_value = $250,000.00
  assertion result.capital_gain_or_loss = $30,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Lucrative_Acquisition_Depreciated:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Lucrative_Acquisition_Depreciated:
  # Art. 46 con la amortizacion del art. 45.1: 200.000,00 - 50.000,00 = 150.000,00. Transmision
  # 250.000,00 -> ganancia 100.000,00.
  definition result.real_acquisition_amount equals $0.00
  definition result.lucrative_acquisition_value equals $200,000.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $50,000.00
  definition result.real_transmission_amount equals $250,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $150,000.00
  assertion result.transmission_value = $250,000.00
  assertion result.capital_gain_or_loss = $100,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Lucrative_Transmission:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Lucrative_Transmission:
  # Art. 46, primera frase: «Cuando la adquisicion o la transmision hubiere sido a titulo
  # lucrativo». Aqui la lucrativa es la adquisicion (100.000,00 del ISyD) y la enajenacion aporta
  # 180.000,00 por el canal del art. 45.3, que es tambien por donde entra el valor del ISyD cuando
  # la lucrativa es la transmision. Ganancia 180.000,00 - 100.000,00 = 80.000,00.
  definition result.real_acquisition_amount equals $0.00
  definition result.lucrative_acquisition_value equals $100,000.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $180,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $100,000.00
  assertion result.transmission_value = $180,000.00
  assertion result.capital_gain_or_loss = $80,000.00
```

### 5.5 Clase `negative_money`: importes negativos literales

Ninguno de estos supuestos está en el dominio del llamador y la Norma Foral no los regula: prueban que
el módulo no inventa suelos donde la ley no los pone (ADR 003 §4.1) y que el álgebra del art. 45 se
sostiene con signo.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Negative_Acquisition:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Negative_Acquisition:
  # negative_money: importe real de adquisicion -1.000,00, sin gastos ni amortizacion -> valor de
  # adquisicion -1.000,00, sin suelo. Real de enajenacion 0,00 -> ganancia 0,00 - (-1.000,00) =
  # 1.000,00.
  definition result.real_acquisition_amount equals -$1,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $0.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = -$1,000.00
  assertion result.transmission_value = $0.00
  assertion result.capital_gain_or_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Negative_Expenses:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Negative_Expenses:
  # negative_money: gastos de adquisicion -250,00 (art. 45.1.b)). 5.000,00 + (-250,00) = 4.750,00.
  # Transmision 5.000,00 -> ganancia 250,00.
  definition result.real_acquisition_amount equals $5,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals -$250.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $5,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $4,750.00
  assertion result.transmission_value = $5,000.00
  assertion result.capital_gain_or_loss = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Negative_Improvements:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Negative_Improvements:
  # negative_money: mejoras -1.000,00 (art. 45.1.b)). 5.000,00 - 1.000,00 = 4.000,00. Transmision
  # 5.000,00 -> ganancia 1.000,00.
  definition result.real_acquisition_amount equals $5,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals -$1,000.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $5,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $4,000.00
  assertion result.transmission_value = $5,000.00
  assertion result.capital_gain_or_loss = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Negative_Depreciation:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Negative_Depreciation:
  # negative_money: amortizacion -200,00. El art. 45.1 la minora, y minorar un numero negativo lo
  # sube: 5.000,00 - (-200,00) = 5.200,00. Transmision 5.000,00 -> perdida -200,00, con signo.
  definition result.real_acquisition_amount equals $5,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals -$200.00
  definition result.real_transmission_amount equals $5,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $5,200.00
  assertion result.transmission_value = $5,000.00
  assertion result.capital_gain_or_loss = -$200.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Negative_Transmission_Expenses:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Negative_Transmission_Expenses:
  # negative_money: gastos de enajenacion -500,00 (art. 45.3). Se deducen del importe real, asi que
  # restar -500,00 suma: 10.000,00 - (-500,00) = 10.500,00. Ganancia 10.500,00 - 5.000,00 = 5.500,00.
  definition result.real_acquisition_amount equals $5,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $10,000.00
  definition result.transmission_expenses_and_taxes equals -$500.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $5,000.00
  assertion result.transmission_value = $10,500.00
  assertion result.capital_gain_or_loss = $5,500.00
```

### 5.6 Frontera del signo del art. 44.1.a): cero, un céntimo arriba y un céntimo abajo

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Gain_Exactly_Zero:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Gain_Exactly_Zero:
  # Frontera u: valor de transmision igual al de adquisicion. 100.000,00 - 100.000,00 = 0,00. Ni
  # ganancia ni perdida, y no -0,00.
  definition result.real_acquisition_amount equals $100,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $100,000.00
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $100,000.00
  assertion result.transmission_value = $100,000.00
  assertion result.capital_gain_or_loss = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Gain_One_Cent_Positive:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Gain_One_Cent_Positive:
  # Frontera u + 0,01: 100.000,01 - 100.000,00 = 0,01. La ganancia mas pequena posible.
  definition result.real_acquisition_amount equals $100,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $100,000.01
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $100,000.00
  assertion result.transmission_value = $100,000.01
  assertion result.capital_gain_or_loss = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI09_Gain_One_Cent_Negative:
  output result scope Bizkaia_capital_gains.BizkaiaCapitalGainOrLoss
scope Test_Oracle_Bizkaia_W2BI09_Gain_One_Cent_Negative:
  # Frontera u - 0,01: 99.999,99 - 100.000,00 = -0,01. La perdida mas pequena posible y la prueba
  # de que el art. 44.1.a) no acota el resultado en cero (ADR 003 §4.1); el art. 43 la compensa
  # despues, fuera de este modulo.
  definition result.real_acquisition_amount equals $100,000.00
  definition result.lucrative_acquisition_value equals $0.00
  definition result.acquisition_expenses_and_taxes equals $0.00
  definition result.improvements_and_investments equals $0.00
  definition result.accumulated_depreciation equals $0.00
  definition result.real_transmission_amount equals $99,999.99
  definition result.transmission_expenses_and_taxes equals $0.00
  definition result.normal_market_value equals $0.00
  definition result.updating_coefficient_for_acquisition equals 1.00
  definition result.updating_coefficient_for_depreciation equals 1.00
  assertion result.acquisition_value = $100,000.00
  assertion result.transmission_value = $99,999.99
  assertion result.capital_gain_or_loss = -$0.01
```

## 6. Dudas abiertas (van al cierre JSON del ticket)

### 6.1 Cómo distingue el módulo la transmisión onerosa de la lucrativa (art. 46)

El art. 46 es condicional: «Cuando la adquisición o la transmisión hubiere sido a título lucrativo». La
`catala-metadata` congelada no tiene ninguna entrada que declare el título y, a la vez, recibe dos canales
de importe real (`real_acquisition_amount` y `lucrative_acquisition_value`). Este fichero adopta el
contrato del §1.1 —el llamador entrega cero en el canal que no procede—, que es el único con el que la
suma de los dos canales reproduce el artículo tanto si el módulo suma como si sustituye el valor real por
el lucrativo cuando éste es positivo. Falta que el Planner o un ADR fijen la convención por escrito,
porque un llamador que envíe los dos importes a la vez obtendría un valor de adquisición distinto según la
lectura (`severity: media`, `needs_adr: false`).

### 6.2 Un solo coeficiente de actualización por cada lado del art. 45.2

El art. 45.2.a) manda aplicar el coeficiente «atendiendo al año en que se hayan satisfecho» los importes
de las letras a) y b) del art. 45.1, y el 45.2.b) «atendiendo al año al que correspondan» las
amortizaciones. La `catala-metadata` congelada tiene un único `updating_coefficient_for_acquisition` y un
único `updating_coefficient_for_depreciation`, de modo que el módulo solo puede representar el caso en que
el importe real, los gastos y las mejoras se satisficieron en el mismo año: un inmueble adquirido en un
ejercicio y mejorado en otro exige dos coeficientes sobre el lado de la adquisición y hoy no hay dónde
ponerlos. Los casos de este fichero no lo fuerzan, porque todos usan importes de un solo año
(`severity: media`, `needs_adr: true`).

### 6.3 El valor de adquisición puede ser negativo y el texto no lo acota

El art. 45.1 minora el valor de adquisición en las amortizaciones «reglamentariamente practicadas» sin
decir que el resultado no pueda ser negativo, y el art. 45.2.b) resta la amortización actualizada aunque el
importe actualizado de adquisición sea cero. Los casos `Depreciation_Above_Gross` (−$2,000.00),
`Update_Coefficient_Zero` (−$2,100.00) y `Update_Single_Rounding` (−$212,100.30) publican un valor de
adquisición negativo porque ADR 003 §4.1 conserva el signo donde la ley no lo acota. Si la práctica foral
acotara ese valor en cero, la ganancia cambiaría en esos tres casos y haría falta un ADR que lo diga
(`severity: media`, `needs_adr: false`).

### 6.4 Los intereses no tienen entrada y la amortización mínima tampoco

El art. 45.1.b) excluye los intereses y el segundo párrafo computa «en todo caso» la amortización mínima.
La interfaz congelada recibe `acquisition_expenses_and_taxes` y `accumulated_depreciation` ya resueltos,
así que el módulo no puede comprobar ninguna de las dos cosas: el llamador debe haber dejado fuera los
intereses y haber computado la amortización mínima cuando la practicada fuera menor. Este fichero no puede
probarlo y lo deja como contrato del llamador (`severity: baja`, `needs_adr: false`).

### 6.5 El art. 44.1.b) y el art. 44.2 no tienen consecuencia numérica en este `scope`

El art. 44.1.b) («en los demás supuestos, el valor de mercado») no se puede seleccionar: la
`catala-metadata` no recibe el supuesto y su `normal_market_value` solo opera como límite del art. 45.3. El
art. 44.2 («se distinguirá la parte del valor de enajenación que corresponda a cada componente») exige
desglosar el valor de enajenación entre el elemento y sus mejoras, y la interfaz entrega un único
`real_transmission_amount`. Ninguna de las dos omisiones cambia las tres salidas mientras el llamador envíe
el total ya sumado, pero el desglose del art. 44.2 sí condiciona el del art. 45.2.a) cuando las mejoras
tienen año propio (§6.2) (`severity: baja`, `needs_adr: false`).

### 6.6 La subrogación de los párrafos segundo y tercero del art. 46

Los párrafos segundo y tercero del art. 46 no fijan el valor de la transmisión que este `scope` calcula:
fijan el valor de adquisición que el **donatario** tendrá «a efectos de futuras transmisiones» y la
subrogación en la posición del donante cuando transmita antes del fallecimiento. Esos valores llegan ya
resueltos por `lucrative_acquisition_value` y las fechas de adquisición no tienen entrada, así que la
subrogación se prueba solo por su valor: `Lucrative_Transmission` publica 180.000,00 − 100.000,00 =
80.000,00 con el valor del ISyD en el canal lucrativo (`severity: baja`, `needs_adr: false`).
