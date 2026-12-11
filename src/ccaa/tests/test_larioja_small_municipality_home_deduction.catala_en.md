> Using LaRioja_small_municipality_home_deduction

# Tests de frontera — W2-LR-05. Deducción por adquisición, construcción o rehabilitación de vivienda habitual en pequeños municipios (art. 32.2)

El texto del art. 32.2 fija dos umbrales en dinero y una fecha. La fecha —«a partir del 1 de enero de
2017»— es un hecho del llamador y no llega al *scope*: la `catala-metadata` congelada no declara
ninguna entrada de fecha, de modo que su cobertura es documental (`docs/ticket_reports/W2-LR-05__coder.json`)
y no se puede probar aquí. Los dos importes sí:

| Umbral del art. 32.2 | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| Base máxima: 9.040,00 euros | $9,039.99 | $9,040.00 | $9,040.01 |

La base máxima se prueba en los tres puntos sobre `amounts_satisfied`, que es la magnitud que la
compara. El tope de 452 euros es una cuantía fija del ticket y no una frontera sobre una entrada: se
prueba sobre la deducción resultante con las cantidades satisfechas que lo dejan justo por debajo
—9.000,00 euros dan 450,00—, exactamente en él —9.040,00 euros dan 452,00— y por encima —9.040,02
euros dan 452,00, porque la base se acota antes en 9.040,00—.

Los dos topes muerden a la vez y hay que decirlo: el 5 por 100 exacto de 9.040,00 euros es 452,00
euros, así que en el umbral de la base los dos límites del precepto coinciden y por encima de él la
deducción ya no puede crecer. Los casos se dejan escritos con su importe exacto para que un cambio
futuro en cualquiera de las dos acotaciones rompa la frontera en el punto que le toca; el caso de
9.039,90 euros fija además el redondeo al céntimo que hace coincidir la base con el tope un céntimo
antes del umbral (451,995 euros se redondean a 452,00).

Las cuantías redondas completan el mapa: el 5 por 100 de 2.000,00 euros son 100,00, el de 8.000,00
euros son 400,00 y el de 1.000,10 euros son 50,005, que se redondean a 50,01 euros —el redondeo es
único y se hace al céntimo, alejándose de cero, sobre el producto en `decimal` (ADR 003 §3.d.1)—.

El suelo en `$0` se fija en los dos extremos que pide el protocolo: en `$0` con una cantidad
satisfecha de cero y en `$0,01` con una cantidad de un céntimo, cuyo 5 por 100 son 0,0005 euros y se
redondea a 0,00. La clase de entrada `negative_money` del ticket se cubre al final con cantidades
satisfechas negativas: ni una base negativa ni un importe negativo pueden producir una deducción
negativa (ADR 003 §4.1).

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

## 1. Frontera de la base máxima: 9.040,00 euros

```catala
#[test]
declaration scope Test_W2LR05_Coder_Base_Umbral_Menos_Un_Centimo:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Base_Umbral_Menos_Un_Centimo:
  # 9.039,99 euros de cantidad satisfecha, un céntimo por debajo de la base máxima del art. 32.2: el
  # 5 por 100 son 451,9995 euros, que se redondean a 452,00 y coinciden con el tope de la deducción.
  definition result.amounts_satisfied equals $9,039.99
  assertion result.small_municipality_home_deduction = $452.00
```

```catala
#[test]
declaration scope Test_W2LR05_Coder_Base_En_El_Umbral:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Base_En_El_Umbral:
  # 9.040,00 euros exactos: la base máxima del art. 32.2 se alcanza justo y el 5 por 100 son 452,00
  # euros, el tope exacto de la deducción.
  definition result.amounts_satisfied equals $9,040.00
  assertion result.small_municipality_home_deduction = $452.00
```

```catala
#[test]
declaration scope Test_W2LR05_Coder_Base_Umbral_Mas_Un_Centimo:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Base_Umbral_Mas_Un_Centimo:
  # 9.040,01 euros: la base se acota en 9.040,00 antes de aplicar el 5 por 100, así que la deducción
  # no crece y sigue en 452,00 euros.
  definition result.amounts_satisfied equals $9,040.01
  assertion result.small_municipality_home_deduction = $452.00
```

```catala
#[test]
declaration scope Test_W2LR05_Coder_Base_Muy_Por_Encima_Del_Umbral:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Base_Muy_Por_Encima_Del_Umbral:
  # 10.000,00 euros: el 5 por 100 de la cantidad satisfecha serían 500,00 euros, pero la base máxima
  # de 9.040,00 euros los deja en 452,00. Fija que el tope de la base no es cosmético.
  definition result.amounts_satisfied equals $10,000.00
  assertion result.small_municipality_home_deduction = $452.00
```

```catala
#[test]
declaration scope Test_W2LR05_Coder_Base_Diez_Centimos_Bajo_El_Umbral:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Base_Diez_Centimos_Bajo_El_Umbral:
  # 9.039,90 euros: el 5 por 100 son 451,995 euros, que se redondean a 452,00. Diez céntimos por
  # debajo de la base máxima la deducción ya toca el tope por la vía del redondeo.
  definition result.amounts_satisfied equals $9,039.90
  assertion result.small_municipality_home_deduction = $452.00
```

## 2. Frontera del tope de la deducción: 452,00 euros

```catala
#[test]
declaration scope Test_W2LR05_Coder_Tope_Umbral_Menos_Un_Centimo:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Tope_Umbral_Menos_Un_Centimo:
  # 9.000,00 euros al 5 por 100 son 450,00 euros: un céntimo por debajo del tope de 452,00 y sin que
  # la base máxima muerda.
  definition result.amounts_satisfied equals $9,000.00
  assertion result.small_municipality_home_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2LR05_Coder_Tope_En_El_Umbral:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Tope_En_El_Umbral:
  # 9.040,00 euros al 5 por 100 son 452,00 euros exactos: el tope del art. 32.2 se alcanza sin
  # recortar nada.
  definition result.amounts_satisfied equals $9,040.00
  assertion result.small_municipality_home_deduction = $452.00
```

```catala
#[test]
declaration scope Test_W2LR05_Coder_Tope_Umbral_Mas_Un_Centimo:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Tope_Umbral_Mas_Un_Centimo:
  # 9.040,02 euros: por encima del umbral, la base acotada da 452,001 euros al 5 por 100 y el tope
  # deja la deducción en 452,00.
  definition result.amounts_satisfied equals $9,040.02
  assertion result.small_municipality_home_deduction = $452.00
```

## 3. Cuantías redondas y redondeo único

```catala
#[test]
declaration scope Test_W2LR05_Coder_Base_Dos_Mil:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Base_Dos_Mil:
  # 2.000,00 euros al 5 por 100 son 100,00 euros, muy por debajo de los dos topes.
  definition result.amounts_satisfied equals $2,000.00
  assertion result.small_municipality_home_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR05_Coder_Base_Ocho_Mil:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Base_Ocho_Mil:
  # 8.000,00 euros al 5 por 100 son 400,00 euros: la base máxima aún no muerde y el tope tampoco.
  definition result.amounts_satisfied equals $8,000.00
  assertion result.small_municipality_home_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR05_Coder_Redondeo_Al_Centimo:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Redondeo_Al_Centimo:
  # 1.000,10 euros al 5 por 100 son 50,005 euros: un solo redondeo al céntimo, alejándose de cero,
  # sobre el producto calculado en `decimal` (ADR 003 §3.d.1) da 50,01 euros.
  definition result.amounts_satisfied equals $1,000.10
  assertion result.small_municipality_home_deduction = $50.01
```

```catala
#[test]
declaration scope Test_W2LR05_Coder_Base_De_Un_Euro:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Base_De_Un_Euro:
  # 1,00 euro al 5 por 100 son 0,05 euros exactos.
  definition result.amounts_satisfied equals $1.00
  assertion result.small_municipality_home_deduction = $0.05
```

## 4. Suelo en `$0`: cantidad satisfecha de cero y de un céntimo

```catala
#[test]
declaration scope Test_W2LR05_Coder_Suelo_En_Cero:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Suelo_En_Cero:
  # Cantidad satisfecha de 0,00 euros: el 5 por 100 es 0,00 y la deducción queda en el suelo.
  definition result.amounts_satisfied equals $0.00
  assertion result.small_municipality_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR05_Coder_Suelo_En_Un_Centimo:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Suelo_En_Un_Centimo:
  # Cantidad satisfecha de 0,01 euros: el 5 por 100 son 0,0005 euros, que se redondean a 0,00.
  definition result.amounts_satisfied equals $0.01
  assertion result.small_municipality_home_deduction = $0.00
```

## 5. Clase de entrada `negative_money`

```catala
#[test]
declaration scope Test_W2LR05_Coder_Cantidad_Negativa:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Cantidad_Negativa:
  # Cantidad satisfecha de -1.000,00 euros —dato fuera de contrato del llamador—: el suelo en `$0`
  # de la base y de la deducción impide una deducción negativa que aumentaría la cuota (ADR 003
  # §4.1).
  definition result.amounts_satisfied equals -$1,000.00
  assertion result.small_municipality_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR05_Coder_Cantidad_Negativa_De_Un_Centimo:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Cantidad_Negativa_De_Un_Centimo:
  # Cantidad satisfecha de -0,01 euros: mismo suelo, deducción de 0,00 euros.
  definition result.amounts_satisfied equals -$0.01
  assertion result.small_municipality_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR05_Coder_Cantidad_Negativa_Muy_Grande:
  output result scope LaRioja_small_municipality_home_deduction.LaRiojaSmallMunicipalityHomeDeduction

scope Test_W2LR05_Coder_Cantidad_Negativa_Muy_Grande:
  # Cantidad satisfecha de -10.000,00 euros, por debajo de la base máxima en valor absoluto: el suelo
  # no depende de la magnitud del dato negativo.
  definition result.amounts_satisfied equals -$10,000.00
  assertion result.small_municipality_home_deduction = $0.00
```
