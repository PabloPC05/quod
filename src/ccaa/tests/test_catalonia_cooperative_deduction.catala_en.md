> Using Catalonia_cooperative_deduction

# Tests de frontera — W2-CT-11. Deducción por inversión en sociedades cooperativas agrarias y de
# vivienda (art. 612-12)

Los importes esperados están calculados a mano desde el art. 612-12 del Decreto Legislativo 1/2024,
sin ejecutar el módulo: el 20 % del apartado 1 sobre la aportación desembolsada, con el producto en
`decimal` y una sola conversión a `money`, el tope de 3.000 euros aplicado después sobre la
deducción y el suelo `$0` en la base (ADR 003 §3.d.1 y §4.1).

El porcentaje del 20 % no es un umbral de decisión sino el tipo que se aplica a una base, así que se
fija con importes que lo discriminan: `Test_W2CT11_Porcentaje_Veinte` (20 % de 1.000 euros son
200,00 y no los 250,00 del 25 % del apartado 2.1.b), `Test_W2CT11_Porcentaje_Veinte_Base_Diez_Mil`
(2.000,00), `Test_W2CT11_Redondeo_Un_Solo_Paso` (20 % de 1.234,56 son 246,912, que redondean a
246,91) y `Test_W2CT11_Redondeo_Al_Centimo_Superior` (20 % de 3.333,33 son 666,666, que redondean a
666,67).

El tope de 3.000 euros del apartado 1 se prueba en la frontera del importe de la deducción, que es
donde el texto lo sitúa: se alcanza con 15.000 euros de aportación, de modo que
`Test_W2CT11_Tope_Menos_Un_Centimo` ($14.999,95 → 2.999,99),
`Test_W2CT11_Tope_Exacto` ($15.000,00 → 3.000,00) y `Test_W2CT11_Tope_Mas_Un_Centimo` ($15.000,05 →
3.000,01 antes del recorte → 3.000,00) cubren `u-0.01`, `u` y `u+0.01` de la deducción.

La base se prueba en `$0` y en `$0.01` (`Test_W2CT11_Aportacion_Cero` y
`Test_W2CT11_Aportacion_Un_Centimo`) y la clase de entrada `negative_money` del ticket con una
aportación negativa que deja el resultado en `$0.00` (`Test_W2CT11_Aportacion_Negativa`, ADR 003
§4.1).

La exclusión del art. 612-12.2.2 se prueba en los dos valores del dato booleano y con una aportación
por encima del tope, para que se vea que la exclusión no depende del importe:
`Test_W2CT11_Cooperativa_Vivienda_Turistica`, `Test_W2CT11_Cooperativa_Vivienda_Turistica_Sobre_El_Tope`
y `Test_W2CT11_Cooperativa_Agraria_Ordinaria`.

Los otros dos umbrales que declara el backlog —el voto que no supera el 25 % de los votos sociales
(apartado 2.1.b) y el mantenimiento de las aportaciones durante cinco años (apartado 2.4)— son
hechos acreditados del llamador y la `catala-metadata` congelada no los recibe como entrada, así que
este módulo no tiene ningún valor sobre el que probarlos (notas 6 y 7 del módulo).

```catala
#[test]
declaration scope Test_W2CT11_Porcentaje_Veinte:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Porcentaje_Veinte:
  definition result.capital_contributions_to_cooperative equals $1,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  # 20 % de 1.000 euros son 200,00: el 25 % del apartado 2.1.b daría 250,00 y no es el tipo de la
  # deducción, sino el límite de voto del socio.
  assertion result.cooperative_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CT11_Porcentaje_Veinte_Base_Diez_Mil:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Porcentaje_Veinte_Base_Diez_Mil:
  definition result.capital_contributions_to_cooperative equals $10,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  # 20 % de 10.000 euros son 2.000,00, por debajo del tope del apartado 1.
  assertion result.cooperative_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2CT11_Redondeo_Un_Solo_Paso:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Redondeo_Un_Solo_Paso:
  definition result.capital_contributions_to_cooperative equals $1,234.56
  definition result.contribution_to_touristic_housing_cooperative equals false
  # 20 % de 1.234,56 son 246,912 euros: una sola conversión a `money` redondea al céntimo y da
  # 246,91 (ADR 003 §3.d.1).
  assertion result.cooperative_deduction = $246.91
```

```catala
#[test]
declaration scope Test_W2CT11_Redondeo_Al_Centimo_Superior:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Redondeo_Al_Centimo_Superior:
  definition result.capital_contributions_to_cooperative equals $3,333.33
  definition result.contribution_to_touristic_housing_cooperative equals false
  # 20 % de 3.333,33 son 666,666 euros, que redondean hacia arriba al céntimo: 666,67.
  assertion result.cooperative_deduction = $666.67
```

```catala
#[test]
declaration scope Test_W2CT11_Aportacion_Cero:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Aportacion_Cero:
  definition result.capital_contributions_to_cooperative equals $0
  definition result.contribution_to_touristic_housing_cooperative equals false
  # Sin aportación desembolsada no hay deducción.
  assertion result.cooperative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT11_Aportacion_Un_Centimo:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Aportacion_Un_Centimo:
  definition result.capital_contributions_to_cooperative equals $0.01
  definition result.contribution_to_touristic_housing_cooperative equals false
  # 20 % de 0,01 son 0,002 euros, que la conversión única a `money` redondea a 0,00.
  assertion result.cooperative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT11_Aportacion_Negativa:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Aportacion_Negativa:
  # Clase de entrada `negative_money`: una aportación negativa es un dato fuera de dominio del
  # llamador y la deducción es una minoración de cuota, así que la base se acota en `0.0` y el
  # resultado es `$0.00` (ADR 003 §4.1).
  definition result.capital_contributions_to_cooperative equals -$1,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT11_Tope_Menos_Un_Centimo:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Tope_Menos_Un_Centimo:
  definition result.capital_contributions_to_cooperative equals $14,999.95
  definition result.contribution_to_touristic_housing_cooperative equals false
  # `u-0.01` del tope del apartado 1: 20 % de 14.999,95 son 2.999,99, un céntimo por debajo de los
  # 3.000 euros.
  assertion result.cooperative_deduction = $2,999.99
```

```catala
#[test]
declaration scope Test_W2CT11_Tope_Exacto:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Tope_Exacto:
  definition result.capital_contributions_to_cooperative equals $15,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  # `u` del tope del apartado 1: 20 % de 15.000 euros son 3.000,00 exactos y el tope no recorta.
  assertion result.cooperative_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CT11_Tope_Mas_Un_Centimo:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Tope_Mas_Un_Centimo:
  definition result.capital_contributions_to_cooperative equals $15,000.05
  definition result.contribution_to_touristic_housing_cooperative equals false
  # `u+0.01` del tope del apartado 1: 20 % de 15.000,05 son 3.000,01, y el céntimo que excede el
  # límite no se deduce: la deducción se queda en 3.000,00.
  assertion result.cooperative_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CT11_Aportacion_Por_Encima_Del_Tope:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Aportacion_Por_Encima_Del_Tope:
  definition result.capital_contributions_to_cooperative equals $20,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  # 20 % de 20.000 euros serían 4.000,00, pero el tope del apartado 1 deja la deducción en 3.000,00.
  assertion result.cooperative_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2CT11_Cooperativa_Agraria_Ordinaria:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Cooperativa_Agraria_Ordinaria:
  definition result.capital_contributions_to_cooperative equals $10,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  # Una cooperativa agraria no está en la exclusión del apartado 2.2 y la deducción se practica.
  assertion result.cooperative_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2CT11_Cooperativa_Vivienda_Turistica:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Cooperativa_Vivienda_Turistica:
  definition result.capital_contributions_to_cooperative equals $10,000.00
  # Art. 612-12.2.2: la aportación a una cooperativa de vivienda para uso turístico o de corta
  # duración queda fuera de la deducción, aunque el importe esté por debajo del tope.
  definition result.contribution_to_touristic_housing_cooperative equals true
  assertion result.cooperative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CT11_Cooperativa_Vivienda_Turistica_Sobre_El_Tope:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_W2CT11_Cooperativa_Vivienda_Turistica_Sobre_El_Tope:
  definition result.capital_contributions_to_cooperative equals $50,000.00
  # La exclusión del apartado 2.2 no depende del importe: con una aportación muy por encima del
  # tope, el resultado sigue siendo `$0.00` y no 3.000,00.
  definition result.contribution_to_touristic_housing_cooperative equals true
  assertion result.cooperative_deduction = $0.00
```
