> Using LaRioja_rural_and_disability_works_deductions

# Tests de frontera — W2-LR-15. Deducciones transitorias por segunda vivienda en el medio rural y por obras de adecuación de la vivienda habitual para personas con discapacidad (DT 1.ª c y d, DT 2.ª)

El ticket fija un único umbral en dinero, los 9.040 euros, y aparece dos veces con naturalezas
distintas: en la letra c) es la base máxima de la disposición transitoria segunda 2, que se minora en
la base estatal de la deducción por inversión en vivienda habitual de la disposición transitoria
decimoctava; en la letra d) es la base máxima conjunta de la disposición transitoria segunda 3, que se
minora en la base que la deducción por rehabilitación de la letra a) ya consume. En los dos casos el
umbral acota la **base**, así que sus tres puntos se prueban sobre las dos magnitudes que lo comparan:
la cantidad que se acota —invertida en la letra c), satisfecha en la letra d)— y la base que se resta
de los 9.040 euros. El importe fijo de 450,76 euros de la letra c) acota, en cambio, el resultado, y
tiene su propia frontera en el punto en que el 8 por 100 lo alcanza.

`maximum_base` y `deduction_base` son campos `internal` de la `catala-metadata` congelada y un test
solo alcanza las salidas públicas del *scope*, de modo que los tres puntos del umbral se prueban por
sus efectos: sobre la cantidad que cruza el umbral y sobre el resultado. Un céntimo de base no se ve
en una salida en `money` redondeada al céntimo —0,08 × 0,01 = 0,0008 y 0,15 × 0,01 = 0,0015—, así que
la frontera del umbral se documenta con sus tres literales y el módulo se prueba además en el borde de
redondeo, donde las diferencias sí se distinguen (secciones 4 y 5).

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$9,040.00` | DT 2.ª 2, base máxima de la letra c) | cantidad invertida: 9.039,99 / 9.040,00 / 9.040,01 euros | 450,76 en los tres puntos: el límite anual de la misma letra muerde mucho antes |
| `$9,040.00` | DT 2.ª 2, base máxima de la letra c) | base estatal que se resta: 9.039,99 / 9.040,00 / 9.040,01 euros | 0,00 en los tres: 0,0008 euros redondean a cero y la diferencia negativa se acota en cero |
| `$9,040.00` | DT 2.ª 3, base máxima conjunta de la letra d) | cantidad satisfecha: 9.039,99 / 9.040,00 / 9.040,01 euros | 1.356,00 en los tres puntos |
| `$9,040.00` | DT 2.ª 3, base máxima conjunta de la letra d) | base consumida: 9.039,99 / 9.040,00 / 9.040,01 euros | 0,00 en los tres: 0,0015 euros redondean a cero y la diferencia negativa se acota en cero |
| `$450.76` | DT 1.ª c), límite anual | cantidad invertida que lleva el 8 por 100 al tope | 450,75 / 450,76 / 450,76 euros |
| `$0` y `$0.01` | DT 1.ª c) y d) | cantidad invertida y cantidad satisfecha | `$0.00` en los dos: el 8 y el 15 por 100 de un céntimo no llegan al céntimo |

Los importes esperados están calculados a mano desde los dos preceptos, con una sola conversión a
`money` por deducción (ADR 003 §3.d.1):

- letra c): `min(0,08 × min(cantidades invertidas; max(0; 9.040,00 − max(0; base estatal))); 450,76)`,
  con suelo en cero en la base máxima, en la base de la deducción y en el resultado.
- letra d): `0,15 × min(cantidades satisfechas; max(0; 9.040,00 − max(0; base consumida por la
  letra a)))`, con el mismo suelo en cero en las tres magnitudes.

Las clases de entrada del ticket se cubren así:

- `negative_money`: una cantidad invertida negativa en la letra c) y una cantidad satisfecha negativa
  en la letra d), que se acotan en cero; y una base estatal negativa y una base consumida negativa,
  que se acotan en `$0` antes de la resta para que el tope no crezca por encima de los 9.040 euros
  (ADR 003 §4.1).
- `empty_and_singleton_list`: **no aplica**. La `catala-metadata` congelada no declara ninguna entrada
  ni salida de tipo lista —las dos deducciones son importes únicos— y el módulo no recorre ninguna
  lista, así que no hay extremo vacío ni de un solo elemento que probar. Queda escrito para que el
  Planner ajuste la clase del ticket si procede; no se fabrica evidencia sintáctica de una lista que
  el modelo no tiene.

## 1. Base máxima de la disposición transitoria segunda 2 en la letra c): 9.040,00 euros

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Base_Menos_Un_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Base_Menos_Un_Centimo:
  # 9.039,99 euros invertidos con la base estatal en cero: un céntimo por debajo de la base máxima de
  # la disposición transitoria segunda 2. El 8 por 100 son 723,1992 euros, que el límite anual deja
  # en 450,76.
  definition result.amounts_invested equals $9,039.99
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.76
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Base_En_El_Umbral:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Base_En_El_Umbral:
  # 9.040,00 euros exactos: la base máxima de la disposición transitoria segunda 2 se alcanza justo,
  # la base de la deducción es la cantidad íntegra y el 8 por 100 son 723,20 euros, que el límite
  # anual recorta a 450,76.
  definition result.amounts_invested equals $9,040.00
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.76
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Base_Mas_Un_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Base_Mas_Un_Centimo:
  # 9.040,01 euros: el céntimo que excede la base máxima no entra en la base de la deducción, que se
  # queda en 9.040,00.
  definition result.amounts_invested equals $9,040.01
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.76
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Base_Estatal_Menos_Un_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Base_Estatal_Menos_Un_Centimo:
  # La otra cara del umbral: una base estatal de 9.039,99 euros deja la base máxima de la disposición
  # transitoria segunda 2 en un céntimo, y el 8 por 100 de ese céntimo son 0,0008 euros, que redondean
  # a cero.
  definition result.amounts_invested equals $9,040.00
  definition result.state_home_investment_deduction_base equals $9,039.99
  assertion result.rural_second_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Base_Estatal_En_El_Umbral:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Base_Estatal_En_El_Umbral:
  # Una base estatal de 9.040,00 euros consume la base máxima entera: nada que deducir de la letra c).
  definition result.amounts_invested equals $9,040.00
  definition result.state_home_investment_deduction_base equals $9,040.00
  assertion result.rural_second_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Base_Estatal_Mas_Un_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Base_Estatal_Mas_Un_Centimo:
  # Una base estatal de 9.040,01 euros deja la diferencia en menos un céntimo: el suelo en cero impide
  # que una base máxima negativa exista, y la deducción es cero (ADR 003 §4.1).
  definition result.amounts_invested equals $9,040.00
  definition result.state_home_investment_deduction_base equals $9,040.01
  assertion result.rural_second_home_deduction = $0.00
```

## 2. Límite anual de la letra c): 450,76 euros

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Tope_Menos_Un_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Tope_Menos_Un_Centimo:
  # 5.634,37 euros al 8 por 100 son 450,7496 euros: un céntimo por debajo del límite anual, que no
  # muerde.
  definition result.amounts_invested equals $5,634.37
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.75
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Tope_En_El_Umbral:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Tope_En_El_Umbral:
  # 5.634,50 euros al 8 por 100 son 450,76 euros exactos: el límite anual se alcanza justo, sin
  # recortar nada.
  definition result.amounts_invested equals $5,634.50
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.76
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Tope_Mas_Un_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Tope_Mas_Un_Centimo:
  # 5.634,62 euros al 8 por 100 son 450,7696 euros, que redondean a 450,77: el límite anual recorta el
  # céntimo que sobra.
  definition result.amounts_invested equals $5,634.62
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.76
```

## 3. Base máxima conjunta de la disposición transitoria segunda 3 en la letra d): 9.040,00 euros

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Base_Menos_Un_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Base_Menos_Un_Centimo:
  # 9.039,99 euros satisfechos sin base consumida por la letra a): un céntimo por debajo de los 9.040
  # euros de la base máxima conjunta. El 15 por 100 son 1.355,9985 euros, que redondean a 1.356,00.
  definition result.amounts_satisfied equals $9,039.99
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Base_En_El_Umbral:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Base_En_El_Umbral:
  # 9.040,00 euros exactos: el 15 por 100 son 1.356,00 euros y no hay céntimo que redondear.
  definition result.amounts_satisfied equals $9,040.00
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Base_Mas_Un_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Base_Mas_Un_Centimo:
  # 9.040,01 euros: el céntimo que excede la base máxima conjunta no entra en la base de la deducción.
  definition result.amounts_satisfied equals $9,040.01
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Conjunta_Menos_Un_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Conjunta_Menos_Un_Centimo:
  # La letra a) ha consumido 9.039,99 euros de los 9.040 de la base conjunta: queda un céntimo de base
  # máxima y el 15 por 100 de ese céntimo —0,0015 euros— redondea a cero.
  definition result.amounts_satisfied equals $9,040.00
  definition result.transitional_rehabilitation_deduction_base equals $9,039.99
  assertion result.disability_home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Conjunta_En_El_Umbral:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Conjunta_En_El_Umbral:
  # La letra a) ha consumido los 9.040,00 euros enteros: la base máxima conjunta de la letra d) queda
  # en cero.
  definition result.amounts_satisfied equals $9,040.00
  definition result.transitional_rehabilitation_deduction_base equals $9,040.00
  assertion result.disability_home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Conjunta_Mas_Un_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Conjunta_Mas_Un_Centimo:
  # Una base consumida de 9.040,01 euros deja la diferencia en menos un céntimo: el suelo en cero
  # impide que la base máxima negativa exista (ADR 003 §4.1).
  definition result.amounts_satisfied equals $9,040.00
  definition result.transitional_rehabilitation_deduction_base equals $9,040.01
  assertion result.disability_home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Conjunta_Reparto:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Conjunta_Reparto:
  # Caso de reparto del tope conjunto: la letra a) consume 7.000,00 euros y quedan 2.040,00 de los
  # 9.040. Con 3.000,00 euros satisfechos, la base de la letra d) se queda en esos 2.040,00 y el 15
  # por 100 son 306,00 euros.
  definition result.amounts_satisfied equals $3,000.00
  definition result.transitional_rehabilitation_deduction_base equals $7,000.00
  assertion result.disability_home_works_deduction = $306.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Conjunta_Resto_Justo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Conjunta_Resto_Justo:
  # La letra a) consume 4.040,00 euros, así que la letra d) dispone exactamente de los 5.000,00
  # satisfechos: el 15 por 100 son 750,00 euros y el tope conjunto no recorta nada.
  definition result.amounts_satisfied equals $5,000.00
  definition result.transitional_rehabilitation_deduction_base equals $4,040.00
  assertion result.disability_home_works_deduction = $750.00
```

## 4. Cero, un céntimo y redondeo único

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Cero:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Cero:
  # Nada invertido y nada consumido por la deducción estatal: la base máxima sigue siendo la del
  # precepto y la deducción es cero.
  definition result.amounts_invested equals $0.00
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Un_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Un_Centimo:
  # Un céntimo invertido: el 8 por 100 son 0,0008 euros, que redondean a cero.
  definition result.amounts_invested equals $0.01
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Cero:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Cero:
  # Nada satisfecho y nada consumido por la letra a): la base máxima conjunta es la del precepto y la
  # deducción es cero.
  definition result.amounts_satisfied equals $0.00
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Un_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Un_Centimo:
  # Un céntimo satisfecho: el 15 por 100 son 0,0015 euros, que redondean a cero.
  definition result.amounts_satisfied equals $0.01
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Redondeo_Al_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Redondeo_Al_Centimo:
  # 1.000,07 euros al 8 por 100 son 80,0056 euros: un solo redondeo al céntimo sobre el producto
  # calculado en `decimal` (ADR 003 §3.d.1) da 80,01.
  definition result.amounts_invested equals $1,000.07
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $80.01
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Redondeo_Al_Centimo:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Redondeo_Al_Centimo:
  # 1.000,70 euros al 15 por 100 son 150,105 euros: un solo redondeo al céntimo, alejándose de cero,
  # sobre el producto calculado en `decimal` (ADR 003 §3.d.1) da 150,11.
  definition result.amounts_satisfied equals $1,000.70
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $150.11
```

## 5. Importes negativos

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Cantidad_Negativa:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Cantidad_Negativa:
  # Una cantidad invertida negativa es un dato fuera de contrato del llamador, pero no puede producir
  # una deducción negativa que aumente la cuota: la base se acota en cero (ADR 003 §4.1).
  definition result.amounts_invested equals -$1,234.56
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Rural_Base_Estatal_Negativa:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction

scope Test_W2LR15_Coder_Rural_Base_Estatal_Negativa:
  # Una base estatal negativa se acota en cero antes de la resta: el tope no puede crecer por encima
  # de los 9.040 euros del precepto, y la deducción es la misma que con una base estatal de cero.
  definition result.amounts_invested equals $9,040.00
  definition result.state_home_investment_deduction_base equals -$1,234.56
  assertion result.rural_second_home_deduction = $450.76
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Cantidad_Negativa:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Cantidad_Negativa:
  # Una cantidad satisfecha negativa se acota en cero: ni deducción negativa ni base ampliada.
  definition result.amounts_satisfied equals -$1,234.56
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR15_Coder_Obras_Base_Consumida_Negativa:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction

scope Test_W2LR15_Coder_Obras_Base_Consumida_Negativa:
  # Una base consumida negativa se acota en cero antes de la resta: la letra d) no puede disponer de
  # más de los 9.040 euros de la base conjunta.
  definition result.amounts_satisfied equals $9,040.00
  definition result.transitional_rehabilitation_deduction_base equals -$1,234.56
  assertion result.disability_home_works_deduction = $1,356.00
```
