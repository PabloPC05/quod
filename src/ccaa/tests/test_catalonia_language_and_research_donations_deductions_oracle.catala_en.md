> Using Catalonia_language_and_research_donations_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CT-08 Donaciones a entidades que fomentan la lengua catalana o la occitana y a entidades de investigación (arts. 612-6 y 612-7)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde la `catala-metadata` congelada por el Planner, con la aritmética escrita al lado de
cada caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo
del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo o la especificación no reproducen
el BOE, y se escala con el cierre JSON del ticket; **no se ajusta el caso**.

Texto fijado: `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (norma `BOE-A-2024-6951`, commit
`af00db0c3136bc6b6758ca2cd20807994b70f6c2`), artículos 612-6 (líneas 322–328) y 612-7 (líneas 330–336).
Spec congelada por el Planner en `docs/wave2_backlog/cataluna.json`, huella
`7e9580d06def09e00a457ee445d840d709947177341ee02400261a32cda4f2f5`.

## 0. Texto de los dos preceptos (cita literal)

**Artículo 612-6. Deducción por donaciones a entidades que fomentan el uso de la lengua catalana o de la occitana.**

```text
1\. Los contribuyentes se pueden aplicar, junto con la reducción porcentual que corresponda sobre el importe total de las deducciones de la cuota establecidas por la Ley del Estado reguladora del impuesto, una deducción del 15 %, con el límite máximo del 10 % de la cuota íntegra autonómica, por los donativos a favor del Instituto de Estudios Catalanes, del Instituto de Estudios Araneses-Academia Aranesa de la Lengua Occitana, de entidades privadas sin finalidad de lucro, de organizaciones sindicales y empresariales o de colegios profesionales u otras corporaciones de derecho público que fomenten la lengua catalana o la occitana, circunstancia que queda acreditada mediante su inclusión en el censo de estas entidades que elabora el departamento competente en materia de política lingüística.

2\. La deducción queda condicionada a la justificación documental adecuada y suficiente de los presupuestos de hecho y de los requisitos que determinen su aplicabilidad. En particular, las entidades beneficiarias de estos donativos deben enviar a la Agencia Tributaria de Cataluña, dentro de los primeros veinte días de cada año, una lista de las personas físicas que han efectuado donativos durante el año anterior, con la indicación de las cantidades donadas por cada una de ellas.

3\. Mediante una orden de la persona titular del departamento competente en materia de hacienda se regula el procedimiento y el modelo de envío de la información a que hace referencia el apartado 2.
```

**Artículo 612-7. Deducción por donaciones a entidades que fomenten la investigación científica y el desarrollo y la innovación tecnológicos.**

```text
1\. Los contribuyentes se pueden aplicar, junto con la reducción porcentual que corresponda sobre el importe total de las deducciones de la cuota establecidas por la Ley del Estado reguladora del impuesto, una deducción del 30 %, con el límite máximo del 10 % de la cuota íntegra autonómica, por los donativos que se hagan a favor de las universidades catalanas, de los institutos universitarios y otros centros de investigación integrados o adscritos a universidades catalanas, y de los centros de investigación promovidos o participados por la Generalitat, que tengan por objeto el fomento de la investigación científica y el desarrollo y la innovación tecnológicos. La suma de esta deducción junto con la deducción por donativos a favor de entidades sin finalidad de lucro establecida por la normativa del Estado no puede superar en ningún caso el porcentaje de deducción del 100 %.

2\. La deducción queda condicionada a la justificación documental adecuada y suficiente de los presupuestos de hecho y de los requisitos que determinen su aplicabilidad. En particular, las entidades beneficiarias de estos donativos han de enviar a la Agencia Tributaria de Cataluña, dentro de los primeros veinte días de cada año, una lista de las personas físicas que han efectuado donativos durante el año anterior, con la indicación de las cantidades donadas por cada una de estas personas.

3\. Mediante una orden de la persona titular del departamento competente en materia de hacienda se regula el procedimiento y el modelo de envío de la información a que hace referencia el apartado 2.
```

## 1. Cómo se deducen los valores esperados

La única superficie que cada *scope* publica es su salida (`language_donations_deduction` y
`research_donations_deduction`); los `internal` de la spec congelada (`deduction_before_cap`,
`maximum_deduction`, `combined_rate_limit`) no son accesibles desde un subscope, así que se comprueban
**a través de la salida**, que es la única magnitud que el consumidor ve.

De los dos preceptos se deducen cuatro operaciones y ningún parámetro más:

1. **El 15 por 100 o el 30 por 100 del importe donado** («una deducción del 15 %» en el art. 612-6;
   «una deducción del 30 %» en el art. 612-7). La base donada llega como `money` de dos decimales; el
   producto se compone en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1), porque la
   cadena no puede encadenar dos productos o divisiones sobre `money` (`AGENTS.md` §5.4).
2. **El 10 por 100 de la cuota íntegra autonómica** («con el límite máximo del 10 % de la cuota íntegra
   autonómica»): `0,10 × regional_gross_tax`, también en `decimal`.
3. **La segunda frase del art. 612-7.1, solo en la deducción por investigación**: «la suma de esta
   deducción junto con la deducción por donativos a favor de entidades sin finalidad de lucro [….] no
   puede superar en ningún caso el porcentaje de deducción del 100 %». Siguiendo el ADR 005 §8, el
   «porcentaje de deducción» se mide sobre la **misma base donada**, de modo que el importe disponible
   para la deducción autonómica es `base donada − deducción estatal por esos donativos`, con suelo en
   `0` y en `decimal`. El máximo es `min(10 % × cuota íntegra autonómica; ese límite)`.
4. **«con el límite máximo del …»** es `≤`: el límite pertenece al tramo que cierra (ADR 003 §1.2), así
   que una deducción exactamente igual al límite se aplica íntegra y el exceso se pierde. Los dos
   artículos no prevén arrastre a ejercicios siguientes, así que no hay límite negativo ni remanente.
5. **Suelo en `$0`** de la salida (ADR 003 §4.1): una donación negativa, una cuota negativa o una
   deducción estatal negativa son entradas fuera de dominio que el texto no regula, y una minoración de
   la cuota íntegra no puede ser negativa.

**Redondeo.** Con la spec congelada, la comparación con los topes se hace en `decimal` y hay **un solo**
redondeo, el de la salida a `money`, al céntimo más próximo con la mitad al alza (ADR 003 §3.d y §3.e.1).
Los productos `0,15 × D` y `0,30 × D` con `D` de dos decimales pueden tener hasta cuatro decimales
(`0,15 × 666,67 = 100,0005`), y los topes `0,10 × C` caen justo en medio céntimo cuando la cuota termina
en `5` céntimos (`0,10 × 1.000,05 = 100,005`). Los casos 13 a 16 y R10 fijan ese redondeo: si un caso
falla por un céntimo en esos puntos, el módulo está truncando o redondeando dos veces.

**Unidades.** Todos los importes esperados y todas las entradas se escriben en `$` con dos decimales
(la ficha del proyecto prohíbe `€` en `catala_en`) y ninguna entrada va más allá del céntimo, así que
ningún caso depende de una tolerancia.

**Clases de entrada.** El ticket declara una sola clase, `negative_money`; se cubre con importes
negativos literales en los casos 19 a 22 (art. 612-6) y R21 a R24 (art. 612-7). Las clases
`empty_and_singleton_list` y `boundary_dates` no pertenecen a este ticket: la interfaz no recibe listas
ni fechas. `zero_divisor` tampoco está declarada —ninguno de los dos artículos divide por una magnitud
del contribuyente—, pero la cuota a `$0.00` sí se prueba (casos 17, 18, R24) porque es el único importe
del que podría colgar un cociente y porque deja el tope en `$0`.

**Escala autonómica.** El cuadro de tramos de Cataluña **no es la superficie de este ticket**: los
arts. 612-6 y 612-7 no transcriben ninguna escala, y el límite pertenece al tramo inferior solo en el
sentido de que el 10 por 100 se aplica al total de la cuota íntegra autonómica del art. 73 LIRPF que se
recibe en `regional_gross_tax`, que publica `Catalonia_scale`/`Catalonia_tax_liability` (W2-CT-01), donde
se prueban sus tramos y la coherencia de su columna «cuota íntegra». Aquí solo se fija que el tope se
mide sobre **el total recibido** y no sobre una de sus partes: los casos 09 a 16 y R06 a R10 usan cuotas
redondas y el caso R20 compone el límite conjunto con una cuota distinta de la base.

**Cadena de excepciones: ninguna.** Ni el art. 612-6 ni el art. 612-7 contienen supuestos de prelación
entre entidades beneficiarias ni entre deducciones, y la spec congelada no declara ningún `label` ni
`exception`: las listas de entidades del apartado 1 son clases que dan el mismo derecho y ya vienen
calificadas por el llamador (`donations_to_catalan_language_entities`,
`donations_to_research_entities`). La única relación de orden del texto —«junto con la reducción
porcentual que corresponda […]» y el límite del 100 %— es una suma de importes con tope, no una
excepción que haga prevalecer un supuesto sobre otro, así que no hay conflicto que encadenar
(`AGENTS.md` §1.2).

## 2. Artículo 612-6: suelo y primeros céntimos del 15 por 100

### 01. Donación nula

«una deducción del 15 %» de `$0.00`: `0,15 × 0,00 = 0`; el tope del 10 por 100 de una cuota de
`$10,000.00` es `1.000,00`. El mínimo es `0` → `$0.00`.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Donacion_Cero:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Donacion_Cero:
  # donations_to_catalan_language_entities: $0.00 (art. 612-6.1, suelo de la deducción).
  # regional_gross_tax: $10,000.00 (art. 73 LIRPF, cuota íntegra autonómica).
  definition result.donations_to_catalan_language_entities equals $0.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.language_donations_deduction = $0.00
```

### 02. Un céntimo donado: 0,0015 de deducción, por debajo del medio céntimo

`0,15 × 0,01 = 0,0015`, que no llega a medio céntimo: la salida es `$0.00` sin que actúe el suelo. El
tope es `1.000,00`, muy por encima.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Un_Centimo:
  # 0,15 × $0.01 = 0,0015 → $0.00 (ADR 003 §3.d.1).
  definition result.donations_to_catalan_language_entities equals $0.01
  definition result.regional_gross_tax equals $10,000.00
  assertion result.language_donations_deduction = $0.00
```

### 03. Tres céntimos: 0,0045, todavía por debajo del medio céntimo

`0,15 × 0,03 = 0,0045 < 0,005` → `$0.00`. Es el último céntimo de donación que no produce deducción a
esta cuota.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Tres_Centimos:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Tres_Centimos:
  # 0,15 × $0.03 = 0,0045 → $0.00.
  definition result.donations_to_catalan_language_entities equals $0.03
  definition result.regional_gross_tax equals $10,000.00
  assertion result.language_donations_deduction = $0.00
```

### 04. Cuatro céntimos: primer céntimo de deducción

`0,15 × 0,04 = 0,006 ≥ 0,005` → **`$0.01`**. Es la frontera baja del redondeo al céntimo.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Cuatro_Centimos:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Cuatro_Centimos:
  # 0,15 × $0.04 = 0,006 → $0.01.
  definition result.donations_to_catalan_language_entities equals $0.04
  definition result.regional_gross_tax equals $10,000.00
  assertion result.language_donations_deduction = $0.01
```

### 05. Diez céntimos: medio céntimo exacto, mitad al alza

`0,15 × 0,10 = 0,015`, exactamente medio céntimo por encima de `0,01` → **`$0.02`** (ADR 003 §3.d:
mitad al alza; truncar daría `$0.01`).

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Diez_Centimos_Medio_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Diez_Centimos_Medio_Centimo:
  # 0,15 × $0.10 = 0,015 → $0.02 (medio céntimo al alza).
  definition result.donations_to_catalan_language_entities equals $0.10
  definition result.regional_gross_tax equals $10,000.00
  assertion result.language_donations_deduction = $0.02
```

### 06. Treinta céntimos: 0,045, que distingue «mitad al alza» de «mitad al par»

`0,15 × 0,30 = 0,045`. La mitad al alza da **`$0.05`**; la mitad al par (bancaria) daría `$0.04` porque
el céntimo inferior es par. Este caso fija el criterio del ADR 003 §3.d.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Treinta_Centimos_Mitad_Al_Alza:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Treinta_Centimos_Mitad_Al_Alza:
  # 0,15 × $0.30 = 0,045 → $0.05 (mitad al alza, no al par).
  definition result.donations_to_catalan_language_entities equals $0.30
  definition result.regional_gross_tax equals $10,000.00
  assertion result.language_donations_deduction = $0.05
```

### 07. Treinta y tres céntimos: 0,0495

`0,15 × 0,33 = 0,0495`. Entre los dos céntimos vecinos, `0,04` y `0,05`, la mitad está en `0,045`, y
`0,0495 > 0,045`, así que el céntimo más próximo es **`$0.05`**.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Treinta_Y_Tres_Centimos:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Treinta_Y_Tres_Centimos:
  # 0,15 × $0.33 = 0,0495 → $0.05.
  definition result.donations_to_catalan_language_entities equals $0.33
  definition result.regional_gross_tax equals $10,000.00
  assertion result.language_donations_deduction = $0.05
```

### 08. Treinta y cuatro céntimos: 0,051

`0,15 × 0,34 = 0,051` → **`$0.05`**. Cierra el par de fronteras de los cinco céntimos: `0,0495` y `0,051`
caen los dos en `$0.05`, y con `0,35` (`0,0525`) seguiría en `$0.05`.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Treinta_Y_Cuatro_Centimos:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Treinta_Y_Cuatro_Centimos:
  # 0,15 × $0.34 = 0,051 → $0.05.
  definition result.donations_to_catalan_language_entities equals $0.34
  definition result.regional_gross_tax equals $10,000.00
  assertion result.language_donations_deduction = $0.05
```

## 3. Artículo 612-6: el 15 por 100 frente al tope del 10 por 100

Cuota de `$10,000.00` → tope `0,10 × 10.000,00 = 1.000,00`, holgado en todos los casos de esta sección.

### 09. El tipo es el 15 por 100, no el 20 ni el 10

`0,15 × 1.000,00 = 150,00 < 1.000,00` → **`$150.00`**. Un 20 por 100 daría `$200.00` y un 10 por 100,
`$100.00`: el caso fija el tipo del art. 612-6.1.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Quince_Por_Ciento:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Quince_Por_Ciento:
  # 0,15 × $1,000.00 = 150,00; tope 0,10 × $10,000.00 = 1.000,00 → $150.00.
  definition result.donations_to_catalan_language_entities equals $1,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.language_donations_deduction = $150.00
```

### 10. Tope una frontera por debajo de la deducción (`u - 0,01`)

Donación `$1,000.00` → deducción `150,00`. Cuota `$1,499.90` → tope `0,10 × 1.499,90 = 149,99` →
**`$149.99`**: un céntimo menos que la deducción y manda el tope.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Tope_Un_Centimo_Por_Debajo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Tope_Un_Centimo_Por_Debajo:
  # 0,15 × $1,000.00 = 150,00; tope 0,10 × $1,499.90 = 149,99 → $149.99.
  definition result.donations_to_catalan_language_entities equals $1,000.00
  definition result.regional_gross_tax equals $1,499.90
  assertion result.language_donations_deduction = $149.99
```

### 11. Deducción exactamente igual al tope: el límite se aplica íntegro

Donación `$1,000.00` → deducción `150,00`; cuota `$1,500.00` → tope `150,00`. «Hasta el límite» incluye
el límite (ADR 003 §1.2: el límite pertenece al tramo inferior) → **`$150.00`**, no `$149.99` ni `$150.01`.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Deduccion_Igual_Al_Tope:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Deduccion_Igual_Al_Tope:
  # 0,15 × $1,000.00 = 150,00 = tope 0,10 × $1,500.00 → $150.00 (límite incluido).
  definition result.donations_to_catalan_language_entities equals $1,000.00
  definition result.regional_gross_tax equals $1,500.00
  assertion result.language_donations_deduction = $150.00
```

### 12. Tope una frontera por encima de la deducción (`u + 0,01`)

Donación `$1,000.10` → deducción `0,15 × 1.000,10 = 150,015`. Cuota `$1,500.10` → tope
`0,10 × 1.500,10 = 150,01`. El mínimo es `150,01` → **`$150.01`**: el céntimo que la deducción excede de
`150,00` lo pone el tope, que es el que se aplica.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Tope_Un_Centimo_Por_Encima:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Tope_Un_Centimo_Por_Encima:
  # 0,15 × $1,000.10 = 150,015; tope 0,10 × $1,500.10 = 150,01 → $150.01.
  definition result.donations_to_catalan_language_entities equals $1,000.10
  definition result.regional_gross_tax equals $1,500.10
  assertion result.language_donations_deduction = $150.01
```

## 4. Artículo 612-6: el redondeo del tope (un solo redondeo, mitad al alza)

### 13. El tope cae justo en medio céntimo

Cuota `$1,000.05` → tope `0,10 × 1.000,05 = 100,005`, exactamente medio céntimo: mitad al alza →
**`$100.01`**. Truncar daría `$100.00`. La donación `$10,000.00` deja la deducción en `1.500,00`, muy
por encima, así que la salida es el tope.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Tope_Medio_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Tope_Medio_Centimo:
  # deducción 0,15 × $10,000.00 = 1.500,00; tope 0,10 × $1,000.05 = 100,005 → $100.01.
  definition result.donations_to_catalan_language_entities equals $10,000.00
  definition result.regional_gross_tax equals $1,000.05
  assertion result.language_donations_deduction = $100.01
```

### 14. Deducción y tope iguales en medio céntimo

Donación `$666.70` → `0,15 × 666,70 = 100,005`. Cuota `$1,000.05` → tope `100,005`. Los dos operandos
coinciden y el mínimo es `100,005` → **`$100.01`**, una sola vez redondeado.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Deduccion_Y_Tope_Medio_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Deduccion_Y_Tope_Medio_Centimo:
  # 0,15 × $666.70 = 100,005 = tope 0,10 × $1,000.05 → $100.01.
  definition result.donations_to_catalan_language_entities equals $666.70
  definition result.regional_gross_tax equals $1,000.05
  assertion result.language_donations_deduction = $100.01
```

### 15. Tope dos milésimos por debajo del medio céntimo

Cuota `$1,000.02` → tope `100,002` → **`$100.00`**. Es `u - 0,003` del tope de medio céntimo y confirma
que no se redondea hacia arriba todo lo que tenga fracción.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Tope_Bajo_Medio_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Tope_Bajo_Medio_Centimo:
  # tope 0,10 × $1,000.02 = 100,002 → $100.00.
  definition result.donations_to_catalan_language_entities equals $10,000.00
  definition result.regional_gross_tax equals $1,000.02
  assertion result.language_donations_deduction = $100.00
```

### 16. Tope dos milésimos por encima del medio céntimo

Cuota `$1,000.07` → tope `100,007` → **`$100.01`**. Con el caso 15 fija el céntimo de `$100.00` por los
dos lados.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Tope_Sobre_Medio_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Tope_Sobre_Medio_Centimo:
  # tope 0,10 × $1,000.07 = 100,007 → $100.01.
  definition result.donations_to_catalan_language_entities equals $10,000.00
  definition result.regional_gross_tax equals $1,000.07
  assertion result.language_donations_deduction = $100.01
```

## 5. Artículo 612-6: cuota nula e importes negativos (`negative_money`)

### 17. Cuota íntegra autonómica cero

Donación `$1,000.00` → deducción `150,00`; tope `0,10 × 0,00 = 0` → **`$0.00`**. Sin cuota autonómica no
hay contra qué deducir, y el mínimo no puede caer en negativo.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Cuota_Cero:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Cuota_Cero:
  # tope 0,10 × $0.00 = 0 → $0.00.
  definition result.donations_to_catalan_language_entities equals $1,000.00
  definition result.regional_gross_tax equals $0.00
  assertion result.language_donations_deduction = $0.00
```

### 18. Las dos entradas a cero

`0,15 × 0,00 = 0` y `0,10 × 0,00 = 0` → **`$0.00`**.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Dos_Entradas_Cero:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Dos_Entradas_Cero:
  # 0,15 × $0.00 = 0 y tope 0,10 × $0.00 = 0 → $0.00.
  definition result.donations_to_catalan_language_entities equals $0.00
  definition result.regional_gross_tax equals $0.00
  assertion result.language_donations_deduction = $0.00
```

### 19. Donación negativa de un céntimo

`0,15 × (-0,01) = -0,0015` → suelo en `$0` (ADR 003 §4.1) → **`$0.00`**. El suelo manda sobre el tope,
que era `1.000,00`.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Donacion_Negativa_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Donacion_Negativa_Un_Centimo:
  # negative_money: 0,15 × (-$0.01) = -0,0015, acotado en $0 → $0.00.
  definition result.donations_to_catalan_language_entities equals -$0.01
  definition result.regional_gross_tax equals $10,000.00
  assertion result.language_donations_deduction = $0.00
```

### 20. Donación negativa corriente

`0,15 × (-1.000,00) = -150,00` → **`$0.00`** por el suelo de la deducción.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Donacion_Negativa:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Donacion_Negativa:
  # negative_money: 0,15 × (-$1,000.00) = -150,00 → $0.00.
  definition result.donations_to_catalan_language_entities equals -$1,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.language_donations_deduction = $0.00
```

### 21. Cuota negativa

Donación `$1,000.00` → deducción `150,00`; el tope `0,10 × (-1.000,00) = -100,00` es negativo, y el
mínimo de `150,00` y `-100,00` no puede salir de la deducción → **`$0.00`** por el suelo.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Cuota_Negativa:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Cuota_Negativa:
  # negative_money: tope 0,10 × (-$1,000.00) = -100,00 → $0.00.
  definition result.donations_to_catalan_language_entities equals $1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.language_donations_deduction = $0.00
```

### 22. Las dos entradas negativas

`0,15 × (-1.000,00) = -150,00` y tope `-100,00` → **`$0.00`**.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Dos_Entradas_Negativas:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Dos_Entradas_Negativas:
  # negative_money: deducción -150,00 y tope -100,00 → $0.00.
  definition result.donations_to_catalan_language_entities equals -$1,000.00
  definition result.regional_gross_tax equals -$10,000.00
  assertion result.language_donations_deduction = $0.00
```

## 6. Artículo 612-6: importes grandes y el producto de cuatro decimales

### 23. Cuota de un millón con la deducción holgada

`0,15 × 400.000,00 = 60.000,00`; tope `0,10 × 1.000.000,00 = 100.000,00` → **`$60,000.00`**. No hay
ningún otro tope en el art. 612-6.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Importes_Grandes_Holgada:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Importes_Grandes_Holgada:
  # 0,15 × $400,000.00 = 60.000,00 < tope 100.000,00 → $60,000.00.
  definition result.donations_to_catalan_language_entities equals $400,000.00
  definition result.regional_gross_tax equals $1,000,000.00
  assertion result.language_donations_deduction = $60,000.00
```

### 24. La deducción toma el valor del tope

`0,15 × 1.000.000,00 = 150.000,00 > 100.000,00` → **`$100,000.00`**.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Importes_Grandes_En_El_Tope:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Importes_Grandes_En_El_Tope:
  # 0,15 × $1,000,000.00 = 150.000,00; tope 100.000,00 → $100,000.00.
  definition result.donations_to_catalan_language_entities equals $1,000,000.00
  definition result.regional_gross_tax equals $1,000,000.00
  assertion result.language_donations_deduction = $100,000.00
```

### 25. Tope más un céntimo, a gran escala (`u + 0,01` del tope)

Donación `$666,667.00` → `0,15 × 666.667,00 = 100.000,05`, un céntimo por encima del tope
`100.000,00` → **`$100,000.00`**. La frontera se comporta igual que en el caso 10.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Importes_Grandes_Sobre_El_Tope:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Importes_Grandes_Sobre_El_Tope:
  # 0,15 × $666,667.00 = 100.000,05 > tope 100.000,00 → $100,000.00.
  definition result.donations_to_catalan_language_entities equals $666,667.00
  definition result.regional_gross_tax equals $1,000,000.00
  assertion result.language_donations_deduction = $100,000.00
```

### 26. Tope menos un céntimo, a gran escala (`u - 0,01` del tope)

Donación `$666,666.60` → `0,15 × 666.666,60 = 99.999,99` → **`$99,999.99`**: un céntimo por debajo del
tope y manda la deducción.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Importes_Grandes_Bajo_El_Tope:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Importes_Grandes_Bajo_El_Tope:
  # 0,15 × $666,666.60 = 99.999,99 < tope 100.000,00 → $99,999.99.
  definition result.donations_to_catalan_language_entities equals $666,666.60
  definition result.regional_gross_tax equals $1,000,000.00
  assertion result.language_donations_deduction = $99,999.99
```

### 27. Producto de cuatro decimales por debajo del medio céntimo

`0,15 × 666,67 = 100,0005`, que no llega a `100,005` → **`$100.00`**. Es el caso que distingue «un solo
redondeo final en `decimal`» de un redondeo intermedio: con dos redondeos encadenados sobre `money` el
producto pasaría por `100,00` antes del mínimo, pero aquí el valor no cambia; lo que fija el caso es que
la fracción de cuatro decimales no se descarta hacia arriba.

```catala
#[test]
declaration scope Test_Catalonia_Lengua_Producto_Cuatro_Decimales:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaLanguageDonationsDeduction

scope Test_Catalonia_Lengua_Producto_Cuatro_Decimales:
  # 0,15 × $666.67 = 100,0005 → $100.00 (ADR 003 §3.d.1, un solo redondeo).
  definition result.donations_to_catalan_language_entities equals $666.67
  definition result.regional_gross_tax equals $10,000.00
  assertion result.language_donations_deduction = $100.00
```

## 7. Artículo 612-7: suelo y primeros céntimos del 30 por 100

### R01. Donación nula

`0,30 × 0,00 = 0`; tope `0,10 × 10.000,00 = 1.000,00`; límite del 100 % `1.000,00 − 0,00 = 1.000,00` →
**`$0.00`**.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Donacion_Cero:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Donacion_Cero:
  # donations_to_research_entities: $0.00; cuota $10,000.00; estatal $0.00 (art. 68.3 LIRPF).
  definition result.donations_to_research_entities equals $0.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $0.00
```

### R02. Un céntimo donado: 0,003

`0,30 × 0,01 = 0,003 < 0,005` → **`$0.00`**.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Un_Centimo:
  # 0,30 × $0.01 = 0,003 → $0.00.
  definition result.donations_to_research_entities equals $0.01
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $0.00
```

### R03. Dos céntimos donados: 0,006, primer céntimo

`0,30 × 0,02 = 0,006 ≥ 0,005` → **`$0.01`**. Al ser el tipo el doble que en el art. 612-6, el primer
céntimo llega con la mitad de donación que allí (`0,04`).

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Dos_Centimos:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Dos_Centimos:
  # 0,30 × $0.02 = 0,006 → $0.01.
  definition result.donations_to_research_entities equals $0.02
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $0.01
```

### R04. Cinco céntimos: medio céntimo exacto

`0,30 × 0,05 = 0,015` → **`$0.02`** (mitad al alza).

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Medio_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Medio_Centimo:
  # 0,30 × $0.05 = 0,015 → $0.02.
  definition result.donations_to_research_entities equals $0.05
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $0.02
```

### R05. Quince céntimos: 0,045, mitad al alza frente a mitad al par

`0,30 × 0,15 = 0,045` → **`$0.05`** (la mitad al par daría `$0.04`).

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Mitad_Al_Alza:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Mitad_Al_Alza:
  # 0,30 × $0.15 = 0,045 → $0.05.
  definition result.donations_to_research_entities equals $0.15
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $0.05
```

## 8. Artículo 612-7: el 30 por 100 frente al tope del 10 por 100

### R06. El tipo es el 30 por 100

`0,30 × 1.000,00 = 300,00`; tope `0,10 × 10.000,00 = 1.000,00`; límite del 100 % `1.000,00` →
**`$300.00`**. Un 15 por 100 daría `$150.00`: el caso fija el tipo del art. 612-7.1 frente al del
art. 612-6.1.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Treinta_Por_Ciento:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Treinta_Por_Ciento:
  # 0,30 × $1,000.00 = 300,00; tope 1.000,00; límite del 100 % 1.000,00 → $300.00.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $300.00
```

### R07. Tope del 10 por 100 una frontera por debajo (`u - 0,01`)

Tope `0,10 × 999,90 = 99,99`; deducción `300,00`; límite del 100 % `1.000,00` → mínimo `99,99` →
**`$99.99`**.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Tope_Diez_Un_Centimo_Por_Debajo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Tope_Diez_Un_Centimo_Por_Debajo:
  # tope 0,10 × $999.90 = 99,99 → $99.99.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $999.90
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $99.99
```

### R08. Tope del 10 por 100 exacto en el valor del umbral

Tope `0,10 × 1.000,00 = 100,00` → **`$100.00`**. El tope pertenece al tramo inferior y se aplica
íntegro (ADR 003 §1.2), igual que en el caso 11.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Tope_Diez_En_El_Valor:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Tope_Diez_En_El_Valor:
  # tope 0,10 × $1,000.00 = 100,00 → $100.00.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $100.00
```

### R09. Tope del 10 por 100 una frontera por encima (`u + 0,01`)

Tope `0,10 × 1.000,10 = 100,01` → **`$100.01`**, con la deducción `300,00` fuera de juego.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Tope_Diez_Un_Centimo_Por_Encima:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Tope_Diez_Un_Centimo_Por_Encima:
  # tope 0,10 × $1,000.10 = 100,01 → $100.01.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $1,000.10
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $100.01
```

### R10. Tope del 10 por 100 en medio céntimo

`0,10 × 1.000,05 = 100,005` → **`$100.01`** (mitad al alza; truncar daría `$100.00`), con la deducción
`300,00` y el límite del 100 % en `1.000,00`.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Tope_Medio_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Tope_Medio_Centimo:
  # tope 0,10 × $1,000.05 = 100,005 → $100.01.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $1,000.05
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $100.01
```

## 9. Artículo 612-7: el límite del 100 por 100 de la segunda frase

El límite es `base donada − deducción estatal por esos donativos`, con suelo en `0`, y se compara en
`decimal` (ADR 005 §8). En toda esta sección la cuota es `$10,000.00`, cuyo tope del 10 por 100
(`1.000,00`) es holgado, de modo que **solo** actúa el límite del 100 por 100.

### R11. Caso de control del ADR 005 §8: 250 € donados con 80 % estatal

`0,30 × 250,00 = 75,00`; límite `250,00 − 200,00 = 50,00` → mínimo `50,00` → **`$50.00`**. Es el caso de
control que fija el ADR 005 §8 y la suma de la deducción autonómica (`50,00`) con la estatal (`200,00`)
da exactamente los `250,00` donados, es decir el 100 % de la base.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Limite_Cien_Control_ADR_005:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Limite_Cien_Control_ADR_005:
  # 0,30 × $250.00 = 75,00; límite 250,00 - 200,00 = 50,00 → $50.00 (ADR 005 §8).
  definition result.donations_to_research_entities equals $250.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $200.00
  assertion result.research_donations_deduction = $50.00
```

### R12. Límite del 100 por 100 una frontera por debajo (`u - 0,01`)

Deducción `0,30 × 1.000,00 = 300,00`; límite `1.000,00 − 700,01 = 299,99` → **`$299.99`**.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Limite_Cien_Un_Centimo_Por_Debajo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Limite_Cien_Un_Centimo_Por_Debajo:
  # deducción 300,00; límite 1.000,00 - 700,01 = 299,99 → $299.99.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $700.01
  assertion result.research_donations_deduction = $299.99
```

### R13. Deducción exactamente igual al límite del 100 por 100

`1.000,00 − 700,00 = 300,00 = 0,30 × 1.000,00` → **`$300.00`**: el límite se aplica íntegro, la suma con
la estatal da exactamente la base donada y no hay un céntimo que recortar (ADR 003 §1.2).

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Limite_Cien_Igual:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Limite_Cien_Igual:
  # deducción 300,00; límite 1.000,00 - 700,00 = 300,00 → $300.00.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $700.00
  assertion result.research_donations_deduction = $300.00
```

### R14. Límite del 100 por 100 una frontera por encima (`u + 0,01`)

Límite `1.000,00 − 699,99 = 300,01` > deducción `300,00` → **`$300.00`**: con un céntimo de holgura
manda la deducción y no el límite.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Limite_Cien_Un_Centimo_Por_Encima:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Limite_Cien_Un_Centimo_Por_Encima:
  # deducción 300,00; límite 1.000,00 - 699,99 = 300,01 → $300.00.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $699.99
  assertion result.research_donations_deduction = $300.00
```

### R15. La deducción estatal consume el 100 % de la base

Límite `1.000,00 − 1.000,00 = 0` → **`$0.00`**: no queda nada por encima del 100 % del importe donado.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Limite_Cien_Consumido:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Limite_Cien_Consumido:
  # límite 1.000,00 - 1.000,00 = 0 → $0.00.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $1,000.00
  assertion result.research_donations_deduction = $0.00
```

### R16. La deducción estatal excede la base: suelo en cero del límite

Límite `1.000,00 − 1.000,01 = -0,01` → suelo en `0` → **`$0.00`**. Sin el suelo, el mínimo sería negativo
y la deducción podría restar de la cuota.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Limite_Cien_Negativo_Un_Centimo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Limite_Cien_Negativo_Un_Centimo:
  # límite 1.000,00 - 1.000,01 = -0,01, con suelo 0 → $0.00.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $1,000.01
  assertion result.research_donations_deduction = $0.00
```

### R17. La deducción estatal excede mucho la base

`1.000,00 − 1.500,00 = -500,00` → suelo en `0` → **`$0.00`**.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Limite_Cien_Negativo_Grande:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Limite_Cien_Negativo_Grande:
  # límite 1.000,00 - 1.500,00 = -500,00, con suelo 0 → $0.00.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $1,500.00
  assertion result.research_donations_deduction = $0.00
```

## 10. Artículo 612-7: los dos topes a la vez

### R18. Manda el límite del 100 por 100

Cuota `$1,000.00` → tope del 10 por 100 `100,00`; límite del 100 % `1.000,00 − 950,00 = 50,00`;
deducción `300,00`. El máximo es `min(100,00; 50,00) = 50,00` → **`$50.00`**. Es el orden de la spec
congelada: primero el límite conjunto, después el tope del 10 por 100.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Dos_Topes_Manda_Cien:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Dos_Topes_Manda_Cien:
  # deducción 300,00; tope 10 % = 100,00; límite 100 % = 50,00 → $50.00.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $1,000.00
  definition result.state_donations_deduction_for_same_donations equals $950.00
  assertion result.research_donations_deduction = $50.00
```

### R19. Manda el tope del 10 por 100

Cuota `$500.00` → tope `50,00`; límite del 100 % `1.000,00`; deducción `300,00` → **`$50.00`**.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Dos_Topes_Manda_Diez:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Dos_Topes_Manda_Diez:
  # deducción 300,00; tope 10 % = 0,10 × $500.00 = 50,00; límite 100 % = 1.000,00 → $50.00.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $500.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $50.00
```

### R20. Los dos topes iguales

Cuota `$500.00` → tope `50,00`; límite `1.000,00 − 950,00 = 50,00` → **`$50.00`**. Fija que la
intersección de los dos mínimos se aplica una sola vez y no se compone.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Dos_Topes_Iguales:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Dos_Topes_Iguales:
  # tope 10 % = 50,00; límite 100 % = 50,00 → $50.00.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals $500.00
  definition result.state_donations_deduction_for_same_donations equals $950.00
  assertion result.research_donations_deduction = $50.00
```

## 11. Artículo 612-7: importes negativos (`negative_money`)

### R21. Donación negativa

`0,30 × (-1.000,00) = -300,00`; el límite del 100 % sería negativo y su suelo lo deja en `0`; la
deducción, acotada en `$0` (ADR 003 §4.1) → **`$0.00`**.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Donacion_Negativa:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Donacion_Negativa:
  # negative_money: 0,30 × (-$1,000.00) = -300,00 → $0.00.
  definition result.donations_to_research_entities equals -$1,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $0.00
```

### R22. Deducción estatal negativa: el límite crece

`0,30 × 250,00 = 75,00`; límite `250,00 − (-100,00) = 350,00`; tope `1.000,00`. El mínimo es `75,00` →
**`$75.00`**. Es la lectura literal de `base donada − deducción estatal` con suelo solo en el resultado:
una deducción estatal negativa deja más margen bajo el 100 % y no recorta la autonómica.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Estatal_Negativa:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Estatal_Negativa:
  # negative_money: límite 250,00 - (-$100.00) = 350,00; deducción 75,00 → $75.00.
  definition result.donations_to_research_entities equals $250.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals -$100.00
  assertion result.research_donations_deduction = $75.00
```

### R23. Cuota negativa

Tope `0,10 × (-1.000,00) = -100,00`; límite del 100 % `1.000,00`; deducción `300,00`. El mínimo
`-100,00` lo corta el suelo → **`$0.00`**.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Cuota_Negativa:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Cuota_Negativa:
  # negative_money: tope 0,10 × (-$1,000.00) = -100,00 → $0.00.
  definition result.donations_to_research_entities equals $1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $0.00
```

### R24. Las tres entradas a cero

`0,30 × 0,00 = 0`; tope `0,00`; límite `0,00 − 0,00 = 0` → **`$0.00`**.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Tres_Entradas_Cero:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Tres_Entradas_Cero:
  # 0,30 × $0.00 = 0; tope 0,10 × $0.00 = 0; límite 0,00 - 0,00 = 0 → $0.00.
  definition result.donations_to_research_entities equals $0.00
  definition result.regional_gross_tax equals $0.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $0.00
```

## 12. Artículo 612-7: importes grandes

### R25. Cuota de diez millones con la deducción holgada

`0,30 × 400.000,00 = 120.000,00`; tope `0,10 × 10.000.000,00 = 1.000.000,00`; límite del 100 %
`400.000,00` → **`$120,000.00`**.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Importes_Grandes_Holgada:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Importes_Grandes_Holgada:
  # 0,30 × $400,000.00 = 120.000,00 → $120,000.00.
  definition result.donations_to_research_entities equals $400,000.00
  definition result.regional_gross_tax equals $10,000,000.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $120,000.00
```

### R26. La deducción toma el tope del 10 por 100 a gran escala

`0,30 × 1.000.000,00 = 300.000,00` > tope `100.000,00` → **`$100,000.00`**.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Importes_Grandes_En_El_Tope:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Importes_Grandes_En_El_Tope:
  # deducción 300.000,00; tope 0,10 × $1,000,000.00 = 100.000,00 → $100,000.00.
  definition result.donations_to_research_entities equals $1,000,000.00
  definition result.regional_gross_tax equals $1,000,000.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $100,000.00
```

### R27. La deducción toma el límite del 100 por 100 a gran escala, en el valor exacto

`0,30 × 1.000.000,00 = 300.000,00`; límite `1.000.000,00 − 700.000,00 = 300.000,00` → **`$300,000.00`**
(límite incluido, igual que en R13).

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Importes_Grandes_Limite_Cien_Igual:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Importes_Grandes_Limite_Cien_Igual:
  # deducción 300.000,00 = límite 1.000.000,00 - 700.000,00 → $300,000.00.
  definition result.donations_to_research_entities equals $1,000,000.00
  definition result.regional_gross_tax equals $10,000,000.00
  definition result.state_donations_deduction_for_same_donations equals $700,000.00
  assertion result.research_donations_deduction = $300,000.00
```

### R28. El límite del 100 por 100 a gran escala, un céntimo por debajo

`1.000.000,00 − 700.000,01 = 299.999,99` → **`$299,999.99`**.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Importes_Grandes_Limite_Cien_Bajo:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Importes_Grandes_Limite_Cien_Bajo:
  # deducción 300.000,00; límite 1.000.000,00 - 700.000,01 = 299.999,99 → $299,999.99.
  definition result.donations_to_research_entities equals $1,000,000.00
  definition result.regional_gross_tax equals $10,000,000.00
  definition result.state_donations_deduction_for_same_donations equals $700,000.01
  assertion result.research_donations_deduction = $299,999.99
```

### R29. Producto de cuatro decimales

`0,30 × 666,67 = 200,001` → **`$200.00`**. Igual que el caso 27 para el art. 612-6: la fracción de cuatro
decimales se redondea una sola vez y no hacia arriba por tener cola.

```catala
#[test]
declaration scope Test_Catalonia_Investigacion_Producto_Cuatro_Decimales:
  output result scope Catalonia_language_and_research_donations_deductions.CataloniaResearchDonationsDeduction

scope Test_Catalonia_Investigacion_Producto_Cuatro_Decimales:
  # 0,30 × $666.67 = 200,001 → $200.00.
  definition result.donations_to_research_entities equals $666.67
  definition result.regional_gross_tax equals $10,000.00
  definition result.state_donations_deduction_for_same_donations equals $0.00
  assertion result.research_donations_deduction = $200.00
```

## 13. Cobertura de las fronteras declaradas

Los umbrales del backlog son el 15 %, el 30 %, el 10 % y el 100 %. Los tres primeros son tipos: se
prueban sobre la deducción resultante, que es la única magnitud en euros donde el umbral se manifiesta,
y el cuarto se prueba sobre el importe que queda bajo el 100 % de la base donada.

| Umbral | `u - 0,01` | `u` | `u + 0,01` | Casos |
| --- | --- | --- | --- | --- |
| 15 % (art. 612-6.1) | `$149.99` (deducción `150,00`) | `$150.00` | `$150.01` | 09 · 10 · 11 · 12 |
| 30 % (art. 612-7.1) | `$299.99` | `$300.00` | `$300.00` | R06 · R12 · R13 · R14 |
| 10 % (arts. 612-6.1 y 612-7.1) | `$149.99` / `$99.99` | `$150.00` / `$100.00` | `$150.01` / `$100.01` | 10 · 11 · 12 · R07 · R08 · R09 |
| 10 % en medio céntimo | `$100.00` (a 0,003) | `$100.01` (a 0,005) | `$100.01` (a 0,007) | 13 · 15 · 16 · R10 |
| 100 % (art. 612-7.1, 2.ª frase) | `$299.99` | `$300.00` | `$300.00` | R12 · R13 · R14 |
| 100 % a gran escala | `$299,999.99` | `$300,000.00` | — | R27 · R28 |
| Suelo de la deducción (`$0`) | `$0.00` | `$0.01` (primer céntimo) | — | 01 · 02 · 04 · R01 · R02 · R03 |

Los dos topes en euros que el texto fija en porcentaje se comprueban además en un importe redondo y en
uno grande: el 10 por 100 en `$1,500.00 → $150.00` (caso 11) y en `$1,000,000.00 → $100,000.00`
(casos 24 y R26); el límite del 100 por 100 en `$1,000.00 − $700.00 = $300.00` (R13) y en
`$1,000,000.00 − $700,000.00 = $300,000.00` (R27).

**Casos de no-regresión de la lectura prohibida.** El art. 612-6 **no** lleva el límite del 100 por 100:
solo lo lleva el art. 612-7.1, y la spec congelada no le da el dato de la deducción estatal. El caso 24
(`$100,000.00`) y el caso 12 (`$150.01`) fijan que la deducción por donativos a la lengua catalana o
occitana se queda con el 15 por 100 y el 10 por 100 de la cuota, sin ningún tope adicional sobre la base
donada; si el módulo aplicara ahí el límite conjunto, el caso 09 daría `$150.00` igualmente (la base es
`1.000,00`), pero el caso 24 daría `$100,000.00` frente a `150.000,00` de base, también igual: el
caso que discrimina es el 11, donde una base de `1.000,00` y una deducción de `150,00` no pueden estar
limitadas por el 100 % de la base. Se deja escrito para que la auditoría *streaming* lo compruebe.
