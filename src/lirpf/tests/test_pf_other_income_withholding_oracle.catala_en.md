> Using Pf_other_income_withholding

# Tests (Oracle) — W4-PF-05 Importe de las retenciones sobre derechos de imagen, resto del art. 75.2.b), premios y derechos de suscripción

Oracle ciego del ticket `W4-PF-05` (`agrupación W4-A`), sobre los tres scopes del módulo
`Pf_other_income_withholding`. Los valores esperados están deducidos **a mano** del texto legal
fijado y de la `catala-metadata` congelada, con la aritmética escrita al lado de cada caso, y **no**
proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Ningún caso se ha ajustado a la
implementación: si un valor no cuadra, se escala con el cierre JSON
`docs/ticket_reports/W4-PF-05__oracle.json`.

Texto fijado: `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md` (BOE-A-2007-6820, commit
`d21982c4b567d6ec3694c18ed93c3e5fbf1ad76d`) [RIRPF_439_2007], arts. 99 y 101 y las letras b) y f)
del art. 75; `sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md`
(BOE-A-2006-20764, commit `dd330ae0614f9cf0baed9f67923437b00efbd706`) [LIRPF_35_2006_PRE2027_A]
para los tipos del art. 101.6, 101.7, 101.9 y 101.10 LIRPF. Interfaz probada: la `catala-metadata`
congelada por el Planner en `docs/wave4_backlog/pagos_a_cuenta.json`, huella
`0652d3a478070fd709d83ae6409424c13b23347be51d17708016b30fb4347e1f`.

## 1. El texto que fija los casos

Artículo 75.2.b) RIRPF (sujetos a retención), tomado de
`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md:2231`:

b) Los rendimientos procedentes de la propiedad intelectual, industrial, de la prestación de asistencia técnica, del arrendamiento de bienes muebles, negocios o minas, del subarrendamiento sobre los bienes anteriores y los procedentes de la cesión del derecho a la explotación del derecho de imagen.

Artículo 75.3.f) RIRPF (exclusión de la obligación de retener), tomado de
`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md:2265`:

f) Los premios que se entreguen como consecuencia de juegos organizados al amparo de lo previsto en el Real Decreto-ley 16/1977, de 25 de febrero, por el que se regulan los aspectos penales, administrativos y fiscales de los juegos de suerte, envite o azar y apuestas, y demás normativa estatal y autonómica sobre el juego, así como aquellos cuya base de retención no sea superior a 300 euros.

Artículo 99 RIRPF (importe de las retenciones sobre otras ganancias patrimoniales), tomado de
`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md:3142-3148`:

###### Artículo 99. Importe de las retenciones sobre otras ganancias patrimoniales.

1\. La retención a practicar sobre los premios en metálico será del 19 por ciento de su importe.

2\. La retención a practicar sobre las ganancias patrimoniales derivadas de los aprovechamientos forestales de los vecinos en montes públicos será del 19 por ciento de su importe.

3\. La retención a practicar sobre las ganancias patrimoniales derivadas de la transmisión de derechos de suscripción será el 19 por ciento sobre el importe obtenido en la operación o, en el caso de que el obligado a practicarla sea la entidad depositaria, sobre el importe recibido por ésta para su entrega al contribuyente.

Artículo 101.1 y 101.2 RIRPF (derechos de imagen y otras rentas), tomado de
`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md:3168` y `:3170-3172`:

###### Artículo 101. Importe de las retenciones sobre derechos de imagen y otras rentas.

1\. La retención a practicar sobre los rendimientos procedentes de la cesión del derecho a la explotación del derecho de imagen, cualquiera que sea su calificación, será el resultado de aplicar el tipo de retención del 24 por ciento sobre los ingresos íntegros satisfechos.

2\. La retención a practicar sobre los rendimientos de los restantes conceptos previstos en el artículo 75.2.b) de este reglamento, cualquiera que sea su calificación, será el resultado de aplicar el tipo de retención del 19 por ciento sobre los ingresos íntegros satisfechos.

No obstante, el porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes de la propiedad intelectual, cualquiera que sea su calificación, será del 15 por ciento¸ salvo cuando resulte de aplicación el tipo del 7 por ciento previsto en el número 4.º del apartado 1 del artículo 80 o en la letra d) del apartado 1 del artículo 95 de este reglamento. Igualmente, dicho porcentaje será del 7 por ciento cuando se trate de anticipos a cuenta derivados de la cesión de la explotación de derechos de autor que se vayan a devengar a lo largo de varios años.

Los tipos de la Ley que el RIRPF aplica, tomados de
`sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md:3844-3852` y
`:3858-3862`:

6\. El porcentaje de pagos a cuenta sobre las ganancias patrimoniales derivadas de las transmisiones o reembolsos de acciones y participaciones de instituciones de inversión colectiva será del 19 por ciento. […] El porcentaje de retención e ingreso a cuenta sobre las ganancias patrimoniales derivadas de los aprovechamientos forestales de los vecinos en montes públicos que reglamentariamente se establezcan, será del 19 por 100. El porcentaje de retención e ingreso a cuenta sobre las ganancias patrimoniales derivadas de la transmisión de derechos de suscripción será el 19 por ciento.

7\. El porcentaje de retención e ingreso a cuenta sobre los premios que se entreguen como consecuencia de la participación en juegos, concursos, rifas o combinaciones aleatorias, estén o no vinculadas a la oferta, promoción o venta de determinados bienes, productos o servicios, será del 19 por ciento.

9\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes de la propiedad industrial, de la prestación de asistencia técnica, del arrendamiento de bienes muebles, negocios o minas y del subarrendamiento sobre los bienes anteriores, cualquiera que sea su calificación, será del 19 por ciento. […] El porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes de la propiedad intelectual, cualquiera que sea su calificación, será del 15 por ciento¸ salvo cuando resulte de aplicación el tipo del 7 por ciento previsto en los apartados 3 y 5 de este artículo. Igualmente, dicho porcentaje será del 7 por ciento cuando se trate de anticipos a cuenta derivados de la cesión de la explotación de derechos de autor que se vayan a devengar a lo largo de varios años.

10\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes de la cesión del derecho a la explotación del derecho de imagen, cualquiera que sea su calificación, será el 24 por ciento. El porcentaje de ingreso a cuenta en el supuesto previsto en el artículo 92.8 de esta Ley será del 19 por ciento.

## 2. Regla de cálculo que fijan los casos

Los tres apartados que el ticket modela tienen la misma estructura: **un tipo sobre los ingresos
íntegros satisfechos**, sin exclusiones, minoraciones ni bases negativas que reconstruir. El módulo
no compone la base; publica el importe satisfecho como base y concentra el cálculo en un único
producto.

- **Art. 101.1 y 101.2 (scope `PfImageRightsAndOtherIncomeWithholding`)**:
  `withholding_base` = `gross_income_paid` («sobre los ingresos íntegros satisfechos», sin
  minoración alguna) y `withholding_amount` = `gross_income_paid * withholding_rate`. Los cuatro
  tipos legales son 24 por ciento (imagen), 19 por ciento (restantes conceptos del 75.2.b), 15 por
  ciento (propiedad intelectual) y 7 por ciento (anticipos a cuenta de derechos de autor y los
  supuestos del art. 80.1.4.º y del art. 95.1.d). El tipo llega como `decimal` en fracción
  (`0.24`, `0.19`, `0.15`, `0.07`), que es la unidad que fija ADR 003 §3.e.2.
- **Art. 99.1 con el art. 75.3.f) (scope `PfPrizesWithholding`)**: el 19 por ciento se aplica
  «sobre su importe» redondeado al céntimo («la retención … será del 19 por ciento de su importe»),
  y no hay retención cuando el premio procede de juegos organizados al amparo del Real Decreto-ley
  16/1977 **o** cuando «su base de retención no sea superior a 300 euros». «No sea superior a 300
  euros» es `<=` (ADR 003 §1.1), de modo que la base de $300.00 queda **excluida** y la de $300.01
  ya está sujeta. Cuando la retención no procede, `retention_required` es `false` y
  `withholding_amount` es $0.00: no hay importe que ingresar. La base que el scope publica en ese
  caso no la fija ni el texto legal ni la spec congelada (ver la duda abierta del cierre), así que
  los casos de exclusión **no aseveran `withholding_base`**, salvo cuando su dos lecturas coinciden
  (importe del premio $0.00).
- **Art. 99.3 (scope `PfSubscriptionRightsWithholding`)**: hay dos bases **alternativas**, no
  concurrentes: el «importe obtenido en la operación» cuando el obligado a retener no es la entidad
  depositaria, y «el importe recibido por ésta para su entrega al contribuyente» cuando sí lo es.
  El llamador elige con `withholding_obligor_is_depositary_entity`; la ley no manda tomar el máximo
  ni el mínimo, así que los casos dan las dos magnitudes con valores distintos para que el módulo no
  pueda acertar por casualidad con un `max` o un `min`.
- **Redondeo (ADR 003 §3.d.1 y §3.c.1)**: el producto es `money * decimal` y redondea al céntimo
  más próximo, mitad al alza, **una sola vez**. Ningún caso intermedio necesita arrastrar `decimal`
  porque la única operación es el producto final.
- **Signo (ADR 023 §2)**: un importe negativo conserva su signo. Ninguna de las tres bases legales
  tiene suelo en $0: el suelo del $0 de ADR 003 §4.1 es de las deducciones en cuota y de cada
  sumando de una base, y aquí no hay ni deducción ni suma.

## 3. Umbrales, puntos probados y clases de entrada

Umbrales del backlog y dónde se fijan:

| Umbral | Precepto | Puntos probados |
| --- | --- | --- |
| 24 % | art. 101.1 RIRPF y art. 101.10 LIRPF | `0.2399`, `0.24`, `0.2401` sobre $1,000.00 |
| 19 % | art. 99.1, art. 99.3, art. 101.2, art. 101.6 y 101.7 LIRPF | `0.19` sobre $1,000.00, $300.01 y $900.00; `0.1899` y `0.1901` sobre $1,000.00 |
| 15 % | art. 101.2, párrafo segundo, y art. 101.9 LIRPF | `0.15` sobre $1,000.00 y sobre $1,234.56 |
| 7 % | art. 101.2, párrafo segundo, y art. 101.9 LIRPF | `0.07` sobre $1,000.00 y sobre $1,234.56 |
| $300.00 | art. 75.3.f) | `$299.99`, `$300.00` y `$300.01` |
| $0 | art. 75.3.f) y el suelo de cualquier base | `$0.00` y `$0.01` en los tres scopes |

Los tipos son un `input decimal` que el tickect consume de W1-18: los tres puntos del porcentaje
`u` son `u - 0.01` puntos porcentuales = `u - 0.0001` en fracción, `u` y `u + 0.01` puntos = `u +
0.0001`, y así se prueban el 24 por ciento y el 19 por ciento; el 15 por ciento y el 7 por ciento se
prueban en su valor exacto sobre dos bases distintas.

Clase de entrada declarada por el ticket (`edge_classes: ["negative_money"]`): se cubre en los tres
scopes con importes negativos literales —`gross_income_paid` de -$1,000.00, `prize_amount` de
-$500.00 y `amount_obtained_in_the_operation` de -$1,000.00—. El ticket no declara
`zero_divisor`, `empty_and_singleton_list` ni `boundary_dates`: el módulo no divide por ninguna
magnitud, no recorre listas y no maneja fechas, así que esas clases no tienen campo al que
aplicarse.

No hay **escala** en este ticket: el art. 99 y el art. 101 fijan porcentajes únicos y ninguna
tarifa por tramos, de modo que no hay límites de tramo ni columna «cuota íntegra» que comprobar.

La **cadena de excepciones** del art. 75.3.f) tiene dos motivos de exclusión que la ley enumera en
la misma letra: (i) premios de juegos organizados al amparo del Real Decreto-ley 16/1977 y demás
normativa sobre el juego, y (ii) premios «cuya base de retención no sea superior a 300 euros». Los
casos fijan cada motivo por separado y los dos a la vez, de modo que una implementación que solo
cablee uno de los dos brazos falla.

## 4. `PfImageRightsAndOtherIncomeWithholding` — arts. 101.1 y 101.2 RIRPF

### 4.1 Art. 101.1: el 24 por ciento sobre los ingresos íntegros satisfechos

$1,000.00 × 24 % = $240.00 exactos; la base es el propio importe satisfecho.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Image_Rights_TwentyFour_Percent:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Image_Rights_TwentyFour_Percent:
  # Art. 101.1: «aplicar el tipo de retención del 24 por ciento sobre los ingresos íntegros satisfechos».
  # 1.000,00 × 24 % = 240,00; la base no se minora.
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.24
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $240.00
```

### 4.2 Frontera del 24 %: un punto porcentual por debajo (`0.2399`)

$1,000.00 × 23,99 % = $239.90 exactos: el importe sigue al tipo, no a un 24 por ciento redondeado.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Image_Rights_Rate_Below:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Image_Rights_Rate_Below:
  # 1.000,00 × 23,99 % = 239,90.
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.2399
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $239.90
```

### 4.3 Frontera del 24 %: un punto porcentual por encima (`0.2401`)

$1,000.00 × 24,01 % = $240.10 exactos.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Image_Rights_Rate_Above:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Image_Rights_Rate_Above:
  # 1.000,00 × 24,01 % = 240,10.
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.2401
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $240.10
```

### 4.4 Art. 101.2: el 19 por ciento sobre los restantes conceptos del art. 75.2.b)

$1,000.00 × 19 % = $190.00 exactos.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Remaining_Concepts_Nineteen_Percent:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Remaining_Concepts_Nineteen_Percent:
  # Art. 101.2: «aplicar el tipo de retención del 19 por ciento sobre los ingresos íntegros satisfechos».
  # 1.000,00 × 19 % = 190,00.
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.00
```

### 4.5 Frontera del 19 %: un punto porcentual por debajo (`0.1899`)

$1,000.00 × 18,99 % = $189.90 exactos.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Remaining_Concepts_Rate_Below:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Remaining_Concepts_Rate_Below:
  # 1.000,00 × 18,99 % = 189,90.
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.1899
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $189.90
```

### 4.6 Frontera del 19 %: un punto porcentual por encima (`0.1901`)

$1,000.00 × 19,01 % = $190.10 exactos.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Remaining_Concepts_Rate_Above:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Remaining_Concepts_Rate_Above:
  # 1.000,00 × 19,01 % = 190,10.
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.1901
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.10
```

### 4.7 Art. 101.2, párrafo segundo: el 15 por ciento de la propiedad intelectual

$1,000.00 × 15 % = $150.00 exactos. El 15 por ciento desplaza al 19 por ciento del párrafo primero
cuando la renta procede de la propiedad intelectual: la base no cambia, solo el tipo.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Intellectual_Property_Fifteen_Percent:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Intellectual_Property_Fifteen_Percent:
  # Art. 101.2, párrafo segundo: «será del 15 por ciento».
  # 1.000,00 × 15 % = 150,00 (y no 190,00 si se aplicara el 19 por ciento del párrafo primero).
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.15
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $150.00
```

### 4.8 Art. 101.2, párrafo segundo: el 15 por ciento con fracción de céntimo

$1,234.56 × 15 % = $185.184 → $185.18 (tercera cifra decimal 4, se redondea hacia abajo).

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Intellectual_Property_Fifteen_Percent_Rounding:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Intellectual_Property_Fifteen_Percent_Rounding:
  # 1.234,56 × 15 % = 185,184 → 185,18.
  definition result.gross_income_paid equals $1,234.56
  definition result.withholding_rate equals 0.15
  assertion result.withholding_base = $1,234.56
  assertion result.withholding_amount = $185.18
```

### 4.9 Art. 101.2, párrafo segundo: el 7 por ciento de los anticipos a cuenta de derechos de autor

$1,000.00 × 7 % = $70.00 exactos: el 7 por ciento desplaza al 15 por ciento «cuando se trate de
anticipos a cuenta derivados de la cesión de la explotación de derechos de autor que se vayan a
devengar a lo largo de varios años».

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Author_Advances_Seven_Percent:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Author_Advances_Seven_Percent:
  # Art. 101.2, párrafo segundo: «dicho porcentaje será del 7 por ciento».
  # 1.000,00 × 7 % = 70,00 (y no 150,00 si se aplicara el 15 por ciento).
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.07
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $70.00
```

### 4.10 Art. 101.2, párrafo segundo: el 7 por ciento con fracción de céntimo

$1,234.56 × 7 % = $86.4192 → $86.42 (segunda cifra decimal 1, tercera 9: se redondea hacia arriba).

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Author_Advances_Seven_Percent_Rounding:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Author_Advances_Seven_Percent_Rounding:
  # 1.234,56 × 7 % = 86,4192 → 86,42.
  definition result.gross_income_paid equals $1,234.56
  definition result.withholding_rate equals 0.07
  assertion result.withholding_base = $1,234.56
  assertion result.withholding_amount = $86.42
```

### 4.11 Frontera `$0`: ingresos íntegros nulos

$0.00 × 24 % = $0.00. El art. 101 no tiene mínimo exento: la base es cero y la retención es cero,
sin que la base se sustituya por nada.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Gross_Income_Zero:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Gross_Income_Zero:
  # 0,00 × 24 % = 0,00.
  definition result.gross_income_paid equals $0.00
  definition result.withholding_rate equals 0.24
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

### 4.12 Frontera `$0.01`: un céntimo de ingresos íntegros

$0.01 × 24 % = $0.0024 → $0.00. La base **no** se redondea a cero: el importe desaparece por el
redondeo del producto, pero el ingreso satisfecho sigue siendo de un céntimo y la base lo refleja.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Gross_Income_One_Cent:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Gross_Income_One_Cent:
  # 0,01 × 24 % = 0,0024 → 0,00; la base queda en 0,01 y no se confunde con el importe.
  definition result.gross_income_paid equals $0.01
  definition result.withholding_rate equals 0.24
  assertion result.withholding_base = $0.01
  assertion result.withholding_amount = $0.00
```

### 4.13 Redondeo hacia abajo: $1,234.56 al 24 por ciento

$1,234.56 × 24 % = $296.2944; la tercera cifra decimal es 4, de modo que el redondeo al céntimo más
próximo da $296.29 y no $296.30.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Image_Rights_Rounding_Down:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Image_Rights_Rounding_Down:
  # 1.234,56 × 24 % = 296,2944 → 296,29.
  definition result.gross_income_paid equals $1,234.56
  definition result.withholding_rate equals 0.24
  assertion result.withholding_base = $1,234.56
  assertion result.withholding_amount = $296.29
```

### 4.14 Redondeo de la mitad exacta al alza: $1,234.50 al 19 por ciento

$1,234.50 × 19 % = $234.5550, mitad exacta de céntimo: ADR 003 §3.d.1 fija el redondeo al céntimo
más próximo **mitad al alza**, así que la retención es $234.56 y no $234.55.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Remaining_Concepts_Rounding_Half_Cent:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Remaining_Concepts_Rounding_Half_Cent:
  # 1.234,50 × 19 % = 234,5550 → mitad exacta → 234,56 (ADR 003 §3.d.1).
  definition result.gross_income_paid equals $1,234.50
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $1,234.50
  assertion result.withholding_amount = $234.56
```

### 4.15 Un solo redondeo: $1,234.56 al 19 por ciento

$1,234.56 × 19 % = $234.5664 → $234.57. El valor discrimina la cadena de un solo producto: dos
redondeos encadenados sobre `money` darían un céntimo distinto en cuanto la base tenga fracción.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Remaining_Concepts_Rounding_Single_Step:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Remaining_Concepts_Rounding_Single_Step:
  # 1.234,56 × 19 % = 234,5664 → 234,57.
  definition result.gross_income_paid equals $1,234.56
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $1,234.56
  assertion result.withholding_amount = $234.57
```

### 4.16 Clase `negative_money`: ingresos íntegros negativos

Un importe satisfecho negativo (una devolución o un reintegro de un cobro anterior) conserva su
signo: la base es -$1,000.00 y el producto -$1,000.00 × 19 % = -$190.00. Ningún precepto del art. 99
ni del art. 101 autoriza a sustituir un ingreso negativo por cero.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Gross_Income_Negative_Preserves_Sign:
  output result scope Pf_other_income_withholding.PfImageRightsAndOtherIncomeWithholding

scope Test_Oracle_W4PF05_Gross_Income_Negative_Preserves_Sign:
  # -1.000,00 × 19 % = -190,00; la base conserva el signo (ADR 023 §2).
  definition result.gross_income_paid equals -$1,000.00
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = -$1,000.00
  assertion result.withholding_amount = -$190.00
```

## 5. `PfPrizesWithholding` — art. 99.1 RIRPF con el art. 75.3.f)

Frontera del art. 75.3.f): «aquellos cuya base de retención no sea superior a 300 euros» queda
excluido. La frontera es, por tanto, `$300.00` **incluido** a la izquierda (excluido de la
retención) y `$300.01` ya sujeto. Los tres puntos que la fijan son $299.99, $300.00 y $300.01.

### 5.1 Frontera `$0`: premio de importe nulo

Base $0.00: no es superior a $300.00, luego no hay obligación de retener. La base es cero con las
dos lecturas posibles, así que se asevera.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Prize_Zero:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Oracle_W4PF05_Prize_Zero:
  # Art. 75.3.f): 0,00 ≤ 300,00 → excluido; 0,00 × 19 % = 0,00.
  definition result.prize_amount equals $0.00
  definition result.withholding_rate equals 0.19
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

### 5.2 Frontera `$0.01`: un céntimo de premio

$0.01 no es superior a $300.00 → excluido. La base que publica el scope en los casos de exclusión
queda como duda abierta del cierre, así que el caso solo fija la exclusión y el importe nulo.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Prize_One_Cent:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Oracle_W4PF05_Prize_One_Cent:
  # 0,01 ≤ 300,00 → no hay retención; el importe a ingresar es 0,00.
  definition result.prize_amount equals $0.01
  definition result.withholding_rate equals 0.19
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = false
  assertion result.withholding_amount = $0.00
```

### 5.3 Frontera `$299.99`: por debajo de los 300 euros

$299.99 ≤ $300.00 → excluido del art. 75.3.f): si se retuviera, el 19 por ciento daría $56.9981 →
$57.00, que es exactamente lo que la ley evita.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Prize_Below_Three_Hundred:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Oracle_W4PF05_Prize_Below_Three_Hundred:
  # 299,99 ≤ 300,00 → excluido (sin la exclusión serían 299,99 × 19 % = 56,99).
  definition result.prize_amount equals $299.99
  definition result.withholding_rate equals 0.19
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = false
  assertion result.withholding_amount = $0.00
```

### 5.4 Frontera `$300.00`: el umbral exacto queda excluido

«No sea superior a 300 euros» comprende el propio 300: `$300.00` **no** está sujeto (ADR 003
§1.1). Es el caso que discrimina `<=` de `<`.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Prize_Exactly_Three_Hundred:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Oracle_W4PF05_Prize_Exactly_Three_Hundred:
  # «no sea superior a 300 euros» = ≤ 300,00 → 300,00 queda excluido (con < estaría sujeto).
  definition result.prize_amount equals $300.00
  definition result.withholding_rate equals 0.19
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = false
  assertion result.withholding_amount = $0.00
```

### 5.5 Frontera `$300.01`: un céntimo por encima del umbral

$300.01 ya es superior a 300 euros y el premio está sujeto: base $300.01 y retención $300.01 × 19 %
= $57.0019 → $57.00.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Prize_Above_Three_Hundred:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Oracle_W4PF05_Prize_Above_Three_Hundred:
  # 300,01 > 300,00 → sujeto: 300,01 × 19 % = 57,0019 → 57,00.
  definition result.prize_amount equals $300.01
  definition result.withholding_rate equals 0.19
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $300.01
  assertion result.withholding_amount = $57.00
```

### 5.6 Art. 99.1: el 19 por ciento «de su importe»

$1,000.00 × 19 % = $190.00 exactos, sobre el importe íntegro del premio.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Prize_Nineteen_Percent:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Oracle_W4PF05_Prize_Nineteen_Percent:
  # Art. 99.1: «el 19 por ciento de su importe»; 1.000,00 × 19 % = 190,00.
  definition result.prize_amount equals $1,000.00
  definition result.withholding_rate equals 0.19
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.00
```

### 5.7 Primer brazo de la exclusión: premio de juego del Real Decreto-ley 16/1977

Con un premio de $1,000.00 —por encima del umbral de 300 euros— la exclusión solo puede venir del
primer brazo del art. 75.3.f): el premio procede de juegos organizados al amparo del Real
Decreto-ley 16/1977. Sin retención: $0.00.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Prize_Ley_16_1977_Above_Three_Hundred:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Oracle_W4PF05_Prize_Ley_16_1977_Above_Three_Hundred:
  # Art. 75.3.f), primer brazo: 1.000,00 > 300,00 pero el juego está amparado por el RDL 16/1977
  # → no hay retención.
  definition result.prize_amount equals $1,000.00
  definition result.withholding_rate equals 0.19
  definition result.prize_under_ley_16_1977_gaming_regulation equals true
  assertion result.retention_required = false
  assertion result.withholding_amount = $0.00
```

### 5.8 Los dos brazos de la exclusión a la vez

$300.01, ya por encima del umbral, procede además de un juego del Real Decreto-ley 16/1977: la ley
acumula los dos motivos con «así como» y el resultado es el mismo, sin retención. El caso fija que
ninguno de los dos brazos anula al otro.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Prize_Above_Three_Hundred_Ley_16_1977:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Oracle_W4PF05_Prize_Above_Three_Hundred_Ley_16_1977:
  # 300,01 > 300,00 y además RDL 16/1977 → los dos motivos del art. 75.3.f) concurren.
  definition result.prize_amount equals $300.01
  definition result.withholding_rate equals 0.19
  definition result.prize_under_ley_16_1977_gaming_regulation equals true
  assertion result.retention_required = false
  assertion result.withholding_amount = $0.00
```

### 5.9 Clase `negative_money`: premio de importe negativo

Un premio negativo (-$500.00, la anulación de un premio declarado antes) no es superior a $300.00,
luego no hay obligación de retener por el segundo brazo del art. 75.3.f) y el importe a ingresar es
$0.00.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Prize_Negative:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Oracle_W4PF05_Prize_Negative:
  # -500,00 ≤ 300,00 → excluido; el importe a ingresar no puede ser negativo.
  definition result.prize_amount equals -$500.00
  definition result.withholding_rate equals 0.19
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = false
  assertion result.withholding_amount = $0.00
```

### 5.10 Redondeo del premio: $1,234.56 al 19 por ciento

$1,234.56 × 19 % = $234.5664 → $234.57.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Prize_Rounding_Single_Step:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Oracle_W4PF05_Prize_Rounding_Single_Step:
  # 1.234,56 × 19 % = 234,5664 → 234,57.
  definition result.prize_amount equals $1,234.56
  definition result.withholding_rate equals 0.19
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $1,234.56
  assertion result.withholding_amount = $234.57
```

### 5.11 Redondeo de la mitad exacta al alza en el premio: $1,234.50 al 19 por ciento

$1,234.50 × 19 % = $234.5550 → $234.56 (mitad al alza, ADR 003 §3.d.1).

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Prize_Rounding_Half_Cent:
  output result scope Pf_other_income_withholding.PfPrizesWithholding

scope Test_Oracle_W4PF05_Prize_Rounding_Half_Cent:
  # 1.234,50 × 19 % = 234,5550 → 234,56.
  definition result.prize_amount equals $1,234.50
  definition result.withholding_rate equals 0.19
  definition result.prize_under_ley_16_1977_gaming_regulation equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $1,234.50
  assertion result.withholding_amount = $234.56
```

## 6. `PfSubscriptionRightsWithholding` — art. 99.3 RIRPF

Las dos bases del art. 99.3 son alternativas: la ley dice «sobre el importe obtenido en la
operación **o**, en el caso de que el obligado a practicarla sea la entidad depositaria, sobre el
importe recibido por ésta». Los casos dan siempre las dos magnitudes con valores **distintos**, de
modo que un `Money.max`, un `Money.min` o una suma de las dos fallan.

### 6.1 Obligado a retener distinto de la entidad depositaria: el importe de la operación

Operación de $1,000.00; el importe recibido por la depositaria no interviene y se deja en $0.00.
Base $1,000.00, retención $1,000.00 × 19 % = $190.00.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_Operation_Amount:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_Operation_Amount:
  # Art. 99.3, primera base: «el importe obtenido en la operación»; 1.000,00 × 19 % = 190,00.
  definition result.amount_obtained_in_the_operation equals $1,000.00
  definition result.amount_received_by_depositary_entity equals $0.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.00
```

### 6.2 Obligado a retener que es la entidad depositaria: el importe recibido por ella

Operación de $1,000.00 pero depositaria obligada a retener, que ha recibido $1,000.00 para
entregarlos: la base es la misma cifra por coincidir los dos importes, de modo que el caso no
discrimina por sí solo; los casos 6.3 a 6.6 sí.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_Depositary_Amount:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_Depositary_Amount:
  # Art. 99.3, segunda base: «el importe recibido por ésta para su entrega al contribuyente».
  definition result.amount_obtained_in_the_operation equals $0.00
  definition result.amount_received_by_depositary_entity equals $1,000.00
  definition result.withholding_obligor_is_depositary_entity equals true
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.00
```

### 6.3 Sin depositaria: manda la operación aunque la depositaria reciba menos

Operación $1,000.00 y $900.00 recibidos por la depositaria: la base es $1,000.00 y la retención
$190.00. Un `Money.min` daría $900.00 / $171.00.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_Operation_Above_Depositary:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_Operation_Above_Depositary:
  # La base es la de la operación: 1.000,00 × 19 % = 190,00 (no el mínimo de las dos, 900,00).
  definition result.amount_obtained_in_the_operation equals $1,000.00
  definition result.amount_received_by_depositary_entity equals $900.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.00
```

### 6.4 Sin depositaria: manda la operación aunque la depositaria reciba más

Operación $900.00 y $1,000.00 recibidos por la depositaria: la base es $900.00 y la retención
$900.00 × 19 % = $171.00. Un `Money.max` daría $1,000.00 / $190.00.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_Operation_Below_Depositary:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_Operation_Below_Depositary:
  # La base es la de la operación: 900,00 × 19 % = 171,00 (no el máximo de las dos, 1.000,00).
  definition result.amount_obtained_in_the_operation equals $900.00
  definition result.amount_received_by_depositary_entity equals $1,000.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $900.00
  assertion result.withholding_amount = $171.00
```

### 6.5 Con depositaria: manda lo que ella recibió aunque la operación fuese menor

Operación $900.00 y $1,000.00 en manos de la depositaria: la base es $1,000.00 y la retención
$190.00, no $171.00.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_Depositary_Above_Operation:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_Depositary_Above_Operation:
  # La base es lo recibido por la depositaria: 1.000,00 × 19 % = 190,00.
  definition result.amount_obtained_in_the_operation equals $900.00
  definition result.amount_received_by_depositary_entity equals $1,000.00
  definition result.withholding_obligor_is_depositary_entity equals true
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.00
```

### 6.6 Con depositaria: manda lo que ella recibió aunque la operación fuese mayor

Operación $1,000.00 y $900.00 en manos de la depositaria: la base es $900.00 y la retención
$171.00, no $190.00.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_Depositary_Below_Operation:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_Depositary_Below_Operation:
  # La base es lo recibido por la depositaria: 900,00 × 19 % = 171,00.
  definition result.amount_obtained_in_the_operation equals $1,000.00
  definition result.amount_received_by_depositary_entity equals $900.00
  definition result.withholding_obligor_is_depositary_entity equals true
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $900.00
  assertion result.withholding_amount = $171.00
```

### 6.7 Frontera del 19 % sobre derechos de suscripción: un punto porcentual por debajo

$1,000.00 × 18,99 % = $189.90 exactos.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_Rate_Below:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_Rate_Below:
  # 1.000,00 × 18,99 % = 189,90.
  definition result.amount_obtained_in_the_operation equals $1,000.00
  definition result.amount_received_by_depositary_entity equals $0.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 0.1899
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $189.90
```

### 6.8 Frontera del 19 % sobre derechos de suscripción: un punto porcentual por encima

$1,000.00 × 19,01 % = $190.10 exactos.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_Rate_Above:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_Rate_Above:
  # 1.000,00 × 19,01 % = 190,10.
  definition result.amount_obtained_in_the_operation equals $1,000.00
  definition result.amount_received_by_depositary_entity equals $0.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 0.1901
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $190.10
```

### 6.9 Frontera `$0`: operación de importe nulo

$0.00 × 19 % = $0.00. El art. 99.3 no tiene mínimo exento.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_Zero:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_Zero:
  # 0,00 × 19 % = 0,00.
  definition result.amount_obtained_in_the_operation equals $0.00
  definition result.amount_received_by_depositary_entity equals $0.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

### 6.10 Frontera `$0.01`: un céntimo de operación

$0.01 × 19 % = $0.0019 → $0.00: la retención desaparece por el redondeo del producto, pero la base
sigue siendo de un céntimo.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_One_Cent:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_One_Cent:
  # 0,01 × 19 % = 0,0019 → 0,00; la base queda en 0,01.
  definition result.amount_obtained_in_the_operation equals $0.01
  definition result.amount_received_by_depositary_entity equals $0.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $0.01
  assertion result.withholding_amount = $0.00
```

### 6.11 Redondeo de un solo paso: $1,234.56 al 19 por ciento

$1,234.56 × 19 % = $234.5664 → $234.57.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_Rounding_Single_Step:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_Rounding_Single_Step:
  # 1.234,56 × 19 % = 234,5664 → 234,57.
  definition result.amount_obtained_in_the_operation equals $1,234.56
  definition result.amount_received_by_depositary_entity equals $0.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $1,234.56
  assertion result.withholding_amount = $234.57
```

### 6.12 Redondeo de la mitad exacta al alza: $1,234.50 al 19 por ciento

$1,234.50 × 19 % = $234.5550 → $234.56, no $234.55.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_Rounding_Half_Cent:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_Rounding_Half_Cent:
  # 1.234,50 × 19 % = 234,5550 → 234,56.
  definition result.amount_obtained_in_the_operation equals $1,234.50
  definition result.amount_received_by_depositary_entity equals $0.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = $1,234.50
  assertion result.withholding_amount = $234.56
```

### 6.13 Clase `negative_money`: importe de la operación negativo

-$1,000.00 × 19 % = -$190.00, con la base en -$1,000.00: ADR 023 §2, un importe negativo conserva
su signo y el art. 99.3 no introduce ningún suelo en $0.

```catala
#[test]
declaration scope Test_Oracle_W4PF05_Subscription_Rights_Negative_Preserves_Sign:
  output result scope Pf_other_income_withholding.PfSubscriptionRightsWithholding

scope Test_Oracle_W4PF05_Subscription_Rights_Negative_Preserves_Sign:
  # -1.000,00 × 19 % = -190,00.
  definition result.amount_obtained_in_the_operation equals -$1,000.00
  definition result.amount_received_by_depositary_entity equals $0.00
  definition result.withholding_obligor_is_depositary_entity equals false
  definition result.withholding_rate equals 0.19
  assertion result.withholding_base = -$1,000.00
  assertion result.withholding_amount = -$190.00
```

## 7. Fuera de estos casos, y por qué

- **Art. 99.2** (aprovechamientos forestales de los vecinos en montes públicos, 19 por ciento): el
  ticket lo excluye expresamente y su tipo es el mismo del art. 99.1, de modo que no añade ninguna
  frontera nueva.
- **Arts. 101.6 y 101.7 LIRPF**: los porcentajes del 19 por ciento (instituciones de inversión
  colectiva, aprovechamientos forestales, derechos de suscripción y premios) se fijan aquí con los
  mismos tres puntos del 19 por ciento del art. 101.2 y del art. 99.1; el módulo no calcula el
  importe de una institución de inversión colectiva (depende del valor liquidativo).
- **Art. 101.3 LIRPF y art. 106 RIRPF**: el tipo reducido de las obras literarias lo fija W1-18 y el
  ingreso a cuenta de las rentas en especie no está en la `catala-metadata` congelada.
- **Casillas de los Modelos 190 y 111**: se aprueban por Orden ministerial, que no está en
  `sources/`; el ticket modela el importe de la retención, no las casillas.
