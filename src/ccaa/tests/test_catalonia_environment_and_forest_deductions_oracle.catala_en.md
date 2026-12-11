> Using Catalonia_environment_and_forest_deductions

# Tests (Oracle) — W2-CT-09 Donaciones ambientales e inversiones forestales: 15 % con el límite del 5 % de la cuota íntegra autonómica (arts. 612-8 y 612-14)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde la spec congelada, con la aritmética escrita al lado de cada caso, y no proceden
de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests:
si un caso falla, el hallazgo es que el módulo o la especificación están mal, y se escala con el
cierre JSON del ticket; **no se ajusta el caso**.

Texto fijado de la comunidad: `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (BOE-A-2024-6951,
commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`), artículos 612-8 (líneas 338-344) y 612-14
(líneas 434-440). Spec congelada por el Planner en `docs/wave2_backlog/cataluna.json`, huella
`c24ac03f5a00a5b1bbb8a52532edd215aa31da6f4401989a166612baca6ec47e`.

## 0. Texto de los dos preceptos (cita literal)

###### Artículo 612-8. Deducción por donaciones a determinadas entidades en beneficio del medio ambiente, la conservación del patrimonio natural y de custodia del territorio.

1\. Los contribuyentes se pueden aplicar, junto con la reducción porcentual que corresponda sobre el importe total de las deducciones de la cuota establecidas por la Ley del Estado reguladora del impuesto, una deducción del 15 % de las cantidades donadas, con el límite máximo del 5 % de la cuota íntegra autonómica, a favor de fundaciones o asociaciones que figuren en el censo de entidades ambientales vinculadas a la ecología y a la protección y mejora del medio ambiente del departamento competente en esta materia.

2\. La deducción queda condicionada a la justificación documental adecuada y suficiente de los presupuestos de hecho y de los requisitos que determinen su aplicabilidad. En particular, las entidades beneficiarias de estos donativos han de enviar a la Agencia Tributaria de Cataluña, dentro de los primeros veinte días de cada año, una lista de las personas físicas que han efectuado donativos durante el año anterior, con la indicación de las cantidades donadas para cada una de estas personas.

3\. Mediante una orden de la persona titular del departamento competente en materia de hacienda se regula el procedimiento y el modelo de envío de la información a que hace referencia el apartado 2.

###### Artículo 612-14. Deducción por inversiones no productivas y por prevención de incendios a titulares de terrenos forestales con un instrumento de ordenación forestal aprobado y vigente.

1\. Los contribuyentes pueden aplicarse, junto con la reducción porcentual que corresponda sobre el importe total de las deducciones de la cuota establecidas por la ley del Estado reguladora del impuesto, una deducción del 15%, con el límite máximo del 5% de la cuota íntegra autonómica, de las cantidades invertidas por inversiones no productivas y por prevención de incendios a titulares de terrenos forestales con un instrumento de ordenación forestal aprobado y vigente.

2\. Esta deducción queda condicionada a la justificación documental adecuada y suficiente de los presupuestos de hecho y de los requisitos que determinen su aplicabilidad. En particular, las personas interesadas en esta deducción deben solicitar al Centro de la Propiedad Forestal, dentro de los primeros veinte días de cada año, un certificado que acredite las inversiones para remitirlo a la Agencia Tributaria de Cataluña.

## 1. Los dos scopes que se prueban y la única superficie que publican

| Scope | Entradas | Salida |
| :--- | :--- | :--- |
| `CataloniaEnvironmentDonationsDeduction` | `environment_donations_paid` (`money`, art. 612-8.1), `regional_gross_tax` (`money`, art. 73 LIRPF) | `environment_donations_deduction` (`money`) |
| `CataloniaForestInvestmentDeduction` | `forest_investment_paid` (`money`, art. 612-14.1), `regional_gross_tax` (`money`, art. 73 LIRPF) | `forest_investment_deduction` (`money`) |

Las dos magnitudes `internal` de la spec congelada (`deduction_before_cap` y `maximum_deduction`,
ambas `decimal` por decisión del Planner) no son accesibles desde un subscope, así que se comprueban
**a través de la salida**, que es lo único que ve el consumidor. Que las dos sean `decimal` es, en sí,
una afirmación contrastable: el 15 % del art. 612-8.1 y el 5 % del límite no son importes legales
redondeados sino fracciones arrastradas, y la conversión a `money` ocurre una sola vez, en la salida
(ADR 003 §3.c.1 y §3.d.1).

## 2. Cómo se deducen los valores esperados

1. **El 15 % de la base.** «una deducción del 15 % de las cantidades donadas» (612-8.1) y «una
   deducción del 15% […] de las cantidades invertidas» (612-14.1). La cadena se hace en `decimal`
   (`decimal of` la base × `15%`) y se convierte a `money` **una sola vez**, al final (ADR 003 §3.c.1
   y §3.d.1). Los literales de `money` no admiten más de dos decimales (ADR 003 §3.c.4), de modo que
   un producto de tres o cuatro decimales nunca se escribe como literal intermedio.
2. **El 5 % de la cuota íntegra autonómica como límite máximo.** «con el límite máximo del 5 % de la
   cuota íntegra autonómica» (612-8.1) y «con el límite máximo del 5% de la cuota íntegra autonómica»
   (612-14.1): `decimal of` la cuota × `5%`, también en `decimal`. La cuota que se recibe es la del
   art. 73 LIRPF —«la suma de las cuantías resultantes de aplicar los tipos de gravamen […] a la base
   liquidable general y del ahorro»—, es decir, el **total**, no una de sus partes; el ticket W2-CT-01
   es quien la compone y aquí solo se comprueba que el porcentaje se mide sobre el total recibido.
3. **«límite máximo» es `≤`.** El importe exactamente igual al límite se aplica íntegro y el exceso
   se pierde: ni el art. 612-8 ni el art. 612-14 prevén arrastre a ejercicios siguientes (a diferencia,
   por ejemplo, del art. 5.Veintidós de Galicia). Es la regla del límite que cierra el tramo por
   arriba (ADR 003 §1.2): casos 13 a 17 y 05 a 08 de la segunda tabla.
4. **Un solo redondeo, mitad alejándose de cero.** Comprobado en `src/core/fiscal_types.catala_en.md`
   §4: `$0.05 / 2 = $0.03`. Por eso `0,15 × $0,05 = 0,0075` da `$0.01` (casos 05 y B02) y no `$0.00`;
   y `0,05 × $5.649,95 = 282,4975` da `$282.50` (caso 18) y no `$282.49`. Los casos con tercer y
   cuarto decimal están puestos a propósito en el medio céntimo exacto o a su lado.
5. **Suelo en `$0` de cada deducción, y también del mínimo** (ADR 003 §4.1, regla de las deducciones
   de la Oleada 2: una minoración de la cuota nunca es negativa). Una base o una cuota negativas son
   entradas fuera de dominio (ADR 003 §4.4) que el texto no regula; el *scope* solo se compromete a no
   publicar una deducción negativa. Se prueban en los cuatro cuadrantes de signos (casos 25 a 29 y
   B11 y B12), incluido el negativo más pequeño representable (`-$0.01`).
6. **El suelo se aplica sobre el resultado del mínimo, no sobre cada sumando por separado**, porque
   aquí no hay sumandos: cada *scope* compone una única cadena base × 15 % frente a cuota × 5 %. La
   regla del suelo por sumando (ADR 003 §4.1) no tiene objeto en este módulo, y eso se dice aquí para
   que la auditoría no lo busque.
7. **La comparación es monótona, así que el orden de las operaciones no cambia el resultado.** El
   mínimo de dos `decimal` seguido de una única conversión a `money` coincide siempre con convertir
   cada uno y quedarse el menor, salvo que el redondeo deje de ser monótono, y no lo es: el redondeo
   al céntimo es no decreciente. Por eso ningún caso de este fichero depende de ese orden y todos
   valen como aserción firme.

### Lo que este ticket no contiene

- **No hay cadena de excepciones.** Ni el art. 612-8 ni el art. 612-14 traen supuestos de prelación,
  y la spec congelada no declara ningún `label` ni `exception`: cada *scope* es un producto acotado.
  A diferencia del art. 612-7 (donde la suma con la deducción estatal «no puede superar en ningún
  caso el porcentaje de deducción del 100 %»), el art. 612-8 **no** tiene cláusula de tope conjunto,
  de modo que aquí no hay nada que encadenar ni que hacer prevalecer (`AGENTS.md` §1.2 y §1.1).
- **No hay escala autonómica en estos artículos.** El art. 612-8 no transcribe ningún cuadro de
  tramos y el art. 612-14 tampoco; lo único que el art. 73 aporta es la definición de la magnitud del
  límite. Los tramos de la escala catalana y la coherencia de su columna «cuota íntegra» se prueban en
  `test_catalonia_scale_oracle.catala_en.md` (W2-CT-01), no aquí: duplicarlos en este fichero sería
  probar otro ticket.
- **Clases de entrada del ticket.** El backlog declara solo `negative_money` (`edge_classes_strict`),
  y se cubre en los casos 25 a 29 y B11 y B12. `zero_divisor` no tiene estructura: ninguna de las dos
  cadenas divide por nada (`zero_divisor_fields` está vacío en el backlog), y aun así los casos 23, 24
  y B13 llevan la cuota a `$0.00` por si el límite se obtuviera algún día con un cociente.
  `empty_and_singleton_list` no aplica (no hay listas) y `boundary_dates` tampoco (no hay fechas): los
  plazos de los apartados 2 de los dos artículos —los «primeros veinte días de cada año»— son
  obligaciones de información de las entidades y del Centro de la Propiedad Forestal, no plazos del
  cálculo, y la justificación documental es un hecho acreditado del llamador (ADR 003 §4.2).
- **Los dos artículos están en el mismo ticket por su estructura numérica, no por su vigencia:** el
  612-8 viene del texto refundido y el 612-14 lo añadió el art. 37.2 de la Ley 11/2026. Nada de eso
  entra en la aritmética, que es idéntica.

## 3. Art. 612-8: suelo, primer céntimo y producto exacto

Cuota de referencia `regional_gross_tax = $10,000.00`, cuyo límite del 5 % es `$500.00`: en todos los
casos de esta sección el tope no actúa.

### 01. Donación nula

0,15 × 0,00 = 0,00; límite 500,00; mínimo 0,00 → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Cero:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Cero:
  definition result.environment_donations_paid equals $0.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $0.00
```

### 02. Un céntimo de donación

0,15 × 0,01 = 0,0015, que está por debajo del medio céntimo → `$0.00`. No hace falta el suelo.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Un_Centimo:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Un_Centimo:
  definition result.environment_donations_paid equals $0.01
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $0.00
```

### 03. Dos céntimos de donación

0,15 × 0,02 = 0,003 → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Dos_Centimos:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Dos_Centimos:
  definition result.environment_donations_paid equals $0.02
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $0.00
```

### 04. Tres céntimos de donación

0,15 × 0,03 = 0,0045 → `$0.00`. Es el último céntimo de base que no produce deducción.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Tres_Centimos:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Tres_Centimos:
  definition result.environment_donations_paid equals $0.03
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $0.00
```

### 05. Cinco céntimos: el primer céntimo de deducción, en el medio céntimo exacto

0,15 × 0,05 = 0,0075: es el medio céntimo exacto y se redondea alejándose de cero → `$0.01`. Un módulo
que truncara daría `$0.00` y este caso falla.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Cinco_Centimos:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Cinco_Centimos:
  definition result.environment_donations_paid equals $0.05
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $0.01
```

### 06. Diez céntimos: segundo medio céntimo exacto

0,15 × 0,10 = 0,015 → `$0.02`. El truncamiento daría `$0.01`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Diez_Centimos:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Diez_Centimos:
  definition result.environment_donations_paid equals $0.10
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $0.02
```

### 07. Treinta céntimos: cuarto medio céntimo exacto

0,15 × 0,30 = 0,045 → `$0.05`. Es la comprobación de que el redondeo mitad al alza no es un accidente
de los dos casos anteriores: el truncamiento daría `$0.04`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Treinta_Centimos:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Treinta_Centimos:
  definition result.environment_donations_paid equals $0.30
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $0.05
```

### 08. Un euro: producto exacto de dos decimales

0,15 × 1,00 = 0,15 exacto → `$0.15`. Fija que los céntimos de los casos 05 a 07 no son un artefacto
de redondeo: con base exacta la salida es exacta.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Un_Euro:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Un_Euro:
  definition result.environment_donations_paid equals $1.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $0.15
```

### 09. Donación de 123,45: producto exacto con céntimos

0,15 × 123,45 = 18,5175 → `$18.52`: el medio céntimo está en 18,515 y el producto lo supera, así que
redondea hacia arriba. Límite 500,00, no actúa.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Centimos_Exactos:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Centimos_Exactos:
  definition result.environment_donations_paid equals $123.45
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $18.52
```

### 10. Donación de 1.234,59: tercer decimal alto

0,15 × 1.234,59 = 185,1885 → `$185.19`. El truncamiento daría `$185.18`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Fraccion_Alta:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Fraccion_Alta:
  definition result.environment_donations_paid equals $1,234.59
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $185.19
```

### 11. Donación de 1.234,56: el par del caso 10

0,15 × 1.234,56 = 185,184 → `$185.18`. Con tres céntimos menos de base la deducción baja un céntimo.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Fraccion_Baja:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Fraccion_Baja:
  definition result.environment_donations_paid equals $1,234.56
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $185.18
```

### 12. Donación de 7.777,77 con cuota de 100.000,00: el límite es 5.000,00 y no actúa

0,15 × 7.777,77 = 1.166,6655 → `$1.166.67` (está por encima del medio céntimo). El truncamiento daría
`$1.166.66`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Fraccion_Amplia:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Fraccion_Amplia:
  definition result.environment_donations_paid equals $7,777.77
  definition result.regional_gross_tax equals $100,000.00
  assertion result.environment_donations_deduction = $1,166.67
```

## 4. Art. 612-8: la frontera del 5 % de la cuota íntegra autonómica

Con donación de `$3,000.00` la deducción del 15 % es exactamente `$450.00` (0,15 × 3.000,00 = 450,00).
El límite del 5 % vale 450,00 cuando la cuota es 450 ÷ 0,05 = 9.000,00, y como el límite se mueve un
céntimo por cada 20 céntimos de cuota, la frontera se prueba en los tres puntos pedidos **sobre la
deducción**: `$449.99`, `$450.00` y `$450.01`.

### 13. Un céntimo por debajo del límite: cuota 8.999,80

Límite 0,05 × 8.999,80 = 449,990 = `$449.99`; deducción 450,00 > límite → manda el límite: `$449.99`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Bajo_El_Limite:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Bajo_El_Limite:
  definition result.environment_donations_paid equals $3,000.00
  definition result.regional_gross_tax equals $8,999.80
  assertion result.environment_donations_deduction = $449.99
```

### 14. Límite exacto: cuota 9.000,00

Límite 0,05 × 9.000,00 = 450,00 = deducción. «límite máximo» incluye el propio límite (ADR 003 §1.2):
se aplica íntegro → `$450.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Limite_Exacto:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Limite_Exacto:
  definition result.environment_donations_paid equals $3,000.00
  definition result.regional_gross_tax equals $9,000.00
  assertion result.environment_donations_deduction = $450.00
```

### 15. Un céntimo por encima del límite: cuota 9.000,20

Límite 0,05 × 9.000,20 = 450,010 = `$450.01`; deducción 450,00 < límite → manda la deducción:
`$450.00`. El caso 14 y este dan el mismo importe por motivos distintos, y entre los dos fijan que la
frontera está donde está.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Sobre_El_Limite:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Sobre_El_Limite:
  definition result.environment_donations_paid equals $3,000.00
  definition result.regional_gross_tax equals $9,000.20
  assertion result.environment_donations_deduction = $450.00
```

### 16. Un céntimo de más de donación con la cuota en el límite exacto

Deducción 0,15 × 3.000,01 = 450,0015 > límite 450,00 → `$450.00`. El medio céntimo de exceso se
pierde: el exceso no se arrastra.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Exceso_De_Un_Centimo:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Exceso_De_Un_Centimo:
  definition result.environment_donations_paid equals $3,000.01
  definition result.regional_gross_tax equals $9,000.00
  assertion result.environment_donations_deduction = $450.00
```

### 17. Un céntimo de menos de donación con la cuota en el límite exacto

Deducción 0,15 × 2.999,99 = 449,9985 < límite 450,00: la deducción manda y **redondea hacia arriba**
hasta `$450.00`. Es el caso que separa «el tope no actúa» de «el tope actúa» sin cambiar el importe
publicado, y el que falla si el módulo redondea por operación sobre `money`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Defecto_De_Un_Centimo:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Defecto_De_Un_Centimo:
  definition result.environment_donations_paid equals $2,999.99
  definition result.regional_gross_tax equals $9,000.00
  assertion result.environment_donations_deduction = $450.00
```

## 5. Art. 612-8: el límite del 5 % y su redondeo

### 18. Cuota 5.649,95: el límite cae en el medio céntimo

0,05 × 5.649,95 = 282,4975 → `$282.50` redondeando mitad al alza (ADR 003 §3.d.1 y §3.e.1: se redondea,
no se trunca). Con donación de 10.000,00 la deducción sería 1.500,00, así que manda el límite. El
truncamiento daría `$282.49` y este caso falla.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Limite_Medio_Centimo:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Limite_Medio_Centimo:
  definition result.environment_donations_paid equals $10,000.00
  definition result.regional_gross_tax equals $5,649.95
  assertion result.environment_donations_deduction = $282.50
```

### 19. Cuota 5.649,89: el límite queda por debajo del medio céntimo

0,05 × 5.649,89 = 282,4945 → `$282.49`. Es el par del caso 18: seis céntimos menos de cuota bajan un
céntimo el límite, y aísla el redondeo del truncamiento en el otro sentido.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Limite_Medio_Centimo_Bajo:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Limite_Medio_Centimo_Bajo:
  definition result.environment_donations_paid equals $10,000.00
  definition result.regional_gross_tax equals $5,649.89
  assertion result.environment_donations_deduction = $282.49
```

### 20. Cuota de 10,00: el límite es de cincuenta céntimos

0,05 × 10,00 = 0,50; deducción 0,15 × 100,00 = 15,00 > límite → `$0.50`. El límite es proporcional a
la cuota, no un importe fijo.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Limite_Cincuenta_Centimos:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Limite_Cincuenta_Centimos:
  definition result.environment_donations_paid equals $100.00
  definition result.regional_gross_tax equals $10.00
  assertion result.environment_donations_deduction = $0.50
```

### 21. Cuota de 0,10: el límite es medio céntimo y redondea a un céntimo

0,05 × 0,10 = 0,005 → `$0.01` mitad al alza. Deducción 15,00, manda el límite. Un módulo que
redondeara el límite hacia abajo, o que lo truncara, daría `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Limite_Medio_Centimo_Minimo:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Limite_Medio_Centimo_Minimo:
  definition result.environment_donations_paid equals $100.00
  definition result.regional_gross_tax equals $0.10
  assertion result.environment_donations_deduction = $0.01
```

### 22. Cuota de 0,09: el límite queda por debajo del medio céntimo

0,05 × 0,09 = 0,0045 → `$0.00`. Es el par de 21 y el único punto del fichero en que el límite, sin
intervención del suelo, publica cero.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Limite_Subcentimo:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Limite_Subcentimo:
  definition result.environment_donations_paid equals $100.00
  definition result.regional_gross_tax equals $0.09
  assertion result.environment_donations_deduction = $0.00
```

## 6. Art. 612-8: cuota nula

### 23. Cuota cero con donación positiva

0,05 × 0,00 = 0,00 y el tope deja la deducción en `$0.00` aunque la donación sea de 1.000,00: sin
cuota íntegra autonómica no hay nada que minorar. Es la evidencia de la clase `zero_divisor` que
admite este módulo, aunque la cadena no divida: si el límite se obtuviera con un cociente, el
denominador sería esta cuota y aquí vale cero.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Cuota_Cero:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Cuota_Cero:
  definition result.environment_donations_paid equals $1,000.00
  definition result.regional_gross_tax equals $0.00
  assertion result.environment_donations_deduction = $0.00
```

### 24. Cuota cero y donación cero

Las dos entradas a `$0.00` → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Todo_Cero:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Todo_Cero:
  definition result.environment_donations_paid equals $0.00
  definition result.regional_gross_tax equals $0.00
  assertion result.environment_donations_deduction = $0.00
```

## 7. Art. 612-8: importes negativos (clase `negative_money`)

### 25. Donación negativa

0,15 × (−1.000,00) = −150,00; límite 500,00; el mínimo es −150,00 y el suelo lo lleva a `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Negativa:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Negativa:
  definition result.environment_donations_paid equals -$1,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $0.00
```

### 26. Cuota negativa

Límite 0,05 × (−1.000,00) = −50,00; deducción 150,00; el mínimo es −50,00 y el suelo lo lleva a
`$0.00`. El suelo tiene que cubrir también el caso en que el que manda es el límite.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Cuota_Negativa:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Cuota_Negativa:
  definition result.environment_donations_paid equals $1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.environment_donations_deduction = $0.00
```

### 27. Donación y cuota negativas

Deducción −150,00 y límite −50,00: el mínimo es −150,00 y se acota en `$0.00`. Ningún signo se
propaga a la cuota íntegra autonómica.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Las_Dos_Negativas:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Las_Dos_Negativas:
  definition result.environment_donations_paid equals -$1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.environment_donations_deduction = $0.00
```

### 28. Donación de menos un céntimo

0,15 × (−0,01) = −0,0015, que redondea a −0,00: `$0.00`. Es el extremo negativo más pequeño
representable y comprueba que el suelo no depende de la magnitud del importe.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Negativa_Minima:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Negativa_Minima:
  definition result.environment_donations_paid equals -$0.01
  definition result.regional_gross_tax equals $10,000.00
  assertion result.environment_donations_deduction = $0.00
```

### 29. Cuota de menos un céntimo con donación positiva

Límite 0,05 × (−0,01) = −0,0005 → por debajo del medio céntimo, −0,00: `$0.00`, y aunque no lo fuera,
el suelo lo garantiza.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Cuota_Negativa_Minima:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Cuota_Negativa_Minima:
  definition result.environment_donations_paid equals $100.00
  definition result.regional_gross_tax equals -$0.01
  assertion result.environment_donations_deduction = $0.00
```

## 8. Art. 612-8: importes grandes y empate exacto en la frontera

### 30. Cuota de un millón con donación de 400.000,00

Deducción 0,15 × 400.000,00 = 60.000,00; límite 0,05 × 1.000.000,00 = 50.000,00 → `$50,000.00`. No hay
ningún otro tope en el artículo.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Importes_Grandes_Sobre_El_Limite:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Importes_Grandes_Sobre_El_Limite:
  definition result.environment_donations_paid equals $400,000.00
  definition result.regional_gross_tax equals $1,000,000.00
  assertion result.environment_donations_deduction = $50,000.00
```

### 31. El límite justo por debajo: donación de 333.333,33

Deducción 0,15 × 333.333,33 = 49.999,9995 < límite 50.000,00; el mínimo es la deducción y una sola
conversión la lleva a `$50,000.00`. El truncamiento daría `$49,999.99` y este caso falla: es el caso
que distingue «arrastrar la cadena en `decimal`» de «redondear por operación» (ADR 003 §3.c.1).

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Importes_Grandes_Defecto:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Importes_Grandes_Defecto:
  definition result.environment_donations_paid equals $333,333.33
  definition result.regional_gross_tax equals $1,000,000.00
  assertion result.environment_donations_deduction = $50,000.00
```

### 32. Empate exacto con fracción: cuota 3.333,33 y donación 1.111,11

Deducción 0,15 × 1.111,11 = 166,6665 y límite 0,05 × 3.333,33 = 166,6665: los dos valen lo mismo, de
modo que el mínimo no decide nada y la única conversión a `money` redondea mitad al alza → `$166.67`
(el truncamiento daría `$166.66`). Es el punto en que la cuota vale exactamente el triple de la base.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Donacion_Empate_Exacto:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaEnvironmentDonationsDeduction

scope Test_Oracle_Catalonia_EnvForest_Donacion_Empate_Exacto:
  definition result.environment_donations_paid equals $1,111.11
  definition result.regional_gross_tax equals $3,333.33
  assertion result.environment_donations_deduction = $166.67
```

## 9. Art. 612-14: inversiones forestales

Los mismos tres elementos —15 % de la base, límite del 5 % de la cuota íntegra autonómica, suelo en
`$0`— sobre la otra base del ticket. Los importes son **distintos** de los del art. 612-8 a propósito:
si el módulo cruzara `environment_donations_paid` con `forest_investment_paid`, la sección 8 pasaría y
esta fallaría, y viceversa.

### B01. Inversión nula

0,15 × 0,00 = 0,00; límite 0,05 × 10.000,00 = 500,00 → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Cero:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Cero:
  definition result.forest_investment_paid equals $0.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.forest_investment_deduction = $0.00
```

### B02. Inversión de cinco céntimos: el primer céntimo, en el medio céntimo exacto

0,15 × 0,05 = 0,0075 → `$0.01`. Mismo medio céntimo que el caso 05 y sobre la otra entrada: es la
prueba de que el 15 % del art. 612-14.1 no se aplica con otro tipo ni con truncamiento.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Cinco_Centimos:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Cinco_Centimos:
  definition result.forest_investment_paid equals $0.05
  definition result.regional_gross_tax equals $10,000.00
  assertion result.forest_investment_deduction = $0.01
```

### B03. Inversión de diez céntimos

0,15 × 0,10 = 0,015 → `$0.02`. El truncamiento daría `$0.01`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Diez_Centimos:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Diez_Centimos:
  definition result.forest_investment_paid equals $0.10
  definition result.regional_gross_tax equals $10,000.00
  assertion result.forest_investment_deduction = $0.02
```

### B04. Inversión de 1.000,00 sin tope

0,15 × 1.000,00 = 150,00 < límite 500,00 → `$150.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Sin_Tope:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Sin_Tope:
  definition result.forest_investment_paid equals $1,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.forest_investment_deduction = $150.00
```

### B05. Frontera del 5 % por debajo: inversión 2.000,00 y cuota 5.999,80

Deducción 0,15 × 2.000,00 = 300,00; límite 0,05 × 5.999,80 = 299,990 = `$299.99` → manda el límite:
`$299.99`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Bajo_El_Limite:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Bajo_El_Limite:
  definition result.forest_investment_paid equals $2,000.00
  definition result.regional_gross_tax equals $5,999.80
  assertion result.forest_investment_deduction = $299.99
```

### B06. Frontera del 5 % en el límite exacto: cuota 6.000,00

Límite 0,05 × 6.000,00 = 300,00 = deducción → se aplica íntegro: `$300.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Limite_Exacto:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Limite_Exacto:
  definition result.forest_investment_paid equals $2,000.00
  definition result.regional_gross_tax equals $6,000.00
  assertion result.forest_investment_deduction = $300.00
```

### B07. Frontera del 5 % por encima: cuota 6.000,20

Límite 0,05 × 6.000,20 = 300,010 = `$300.01`; deducción 300,00 → `$300.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Sobre_El_Limite:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Sobre_El_Limite:
  definition result.forest_investment_paid equals $2,000.00
  definition result.regional_gross_tax equals $6,000.20
  assertion result.forest_investment_deduction = $300.00
```

### B08. Un céntimo de exceso de inversión con la cuota en el límite exacto

Deducción 0,15 × 2.000,01 = 300,0015 > límite 300,00 → `$300.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Exceso_De_Un_Centimo:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Exceso_De_Un_Centimo:
  definition result.forest_investment_paid equals $2,000.01
  definition result.regional_gross_tax equals $6,000.00
  assertion result.forest_investment_deduction = $300.00
```

### B09. Cuota de 12.345,67: el límite con fracción de céntimo

0,05 × 12.345,67 = 617,2835 → `$617.28` (el tercer decimal es 3, por debajo del medio céntimo).
Deducción 0,15 × 8.000,00 = 1.200,00 > límite → `$617.28`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Limite_Con_Fraccion:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Limite_Con_Fraccion:
  definition result.forest_investment_paid equals $8,000.00
  definition result.regional_gross_tax equals $12,345.67
  assertion result.forest_investment_deduction = $617.28
```

### B10. Cuota de 1.000,00: límite de 50,00

0,05 × 1.000,00 = 50,00; deducción 0,15 × 10.000,00 = 1.500,00 → `$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Limite_Cincuenta:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Limite_Cincuenta:
  definition result.forest_investment_paid equals $10,000.00
  definition result.regional_gross_tax equals $1,000.00
  assertion result.forest_investment_deduction = $50.00
```

### B11. Inversión negativa

0,15 × (−500,00) = −75,00; límite 500,00; mínimo −75,00 → suelo: `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Negativa:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Negativa:
  definition result.forest_investment_paid equals -$500.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.forest_investment_deduction = $0.00
```

### B12. Cuota negativa con inversión positiva

Límite 0,05 × (−500,00) = −25,00; deducción 150,00; mínimo −25,00 → suelo: `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Cuota_Negativa:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Cuota_Negativa:
  definition result.forest_investment_paid equals $1,000.00
  definition result.regional_gross_tax equals -$500.00
  assertion result.forest_investment_deduction = $0.00
```

### B13. Las dos entradas a cero

`$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Todo_Cero:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Todo_Cero:
  definition result.forest_investment_paid equals $0.00
  definition result.regional_gross_tax equals $0.00
  assertion result.forest_investment_deduction = $0.00
```

### B14. La misma frontera con la otra base: inversión 3.000,00 y cuota 9.000,00

Deducción 0,15 × 3.000,00 = 450,00 = límite 0,05 × 9.000,00 → `$450.00`. Es el caso 14 repetido sobre
la entrada forestal: el importe coincide a propósito para que un cruce entre las dos bases se vea en
B05 a B10 y no aquí.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_EnvForest_Inversion_Limite_Exacto_Base_Grande:
  output result scope Catalonia_environment_and_forest_deductions.CataloniaForestInvestmentDeduction

scope Test_Oracle_Catalonia_EnvForest_Inversion_Limite_Exacto_Base_Grande:
  definition result.forest_investment_paid equals $3,000.00
  definition result.regional_gross_tax equals $9,000.00
  assertion result.forest_investment_deduction = $450.00
```

## 10. Cobertura de las fronteras del ticket

Los umbrales que declara el backlog son **porcentajes**, no importes: el 15 % de la base y el 5 % de
la cuota. Se prueban donde se manifiestan en euros, es decir, sobre la deducción publicada, y en los
tres puntos pedidos (`u - 0,01`, `u`, `u + 0,01`) para cada magnitud que el texto acota.

### 10.1. El límite del 5 % de la cuota íntegra autonómica (art. 612-8.1 y 612-14.1)

| `u - 0,01` | `u` | `u + 0,01` | Cuota que produce el límite | Casos |
| --- | --- | --- | --- | --- |
| `$449.99` | `$450.00` | `$450.01` | 8.999,80 / 9.000,00 / 9.000,20 | 13 · 14 · 15 |
| `$299.99` | `$300.00` | `$300.01` | 5.999,80 / 6.000,00 / 6.000,20 | B05 · B06 · B07 |
| — | `$282.50` | — | 5.649,95 (medio céntimo al alza) | 18 |
| — | `$282.49` | — | 5.649,89 (medio céntimo a la baja) | 19 |
| — | `$617.28` | — | 12.345,67 (tercer decimal 3) | B09 |
| — | `$0.50` | — | 10,00 | 20 |
| — | `$0.01` | — | 0,10 (medio céntimo) | 21 |
| — | `$0.00` | — | 0,09 (por debajo del medio céntimo) | 22 |
| — | `$0.00` | — | 0,00 (cuota nula) | 23 · 24 · B13 |
| `$49.999,99` | `$50,000.00` | — | deducción 49.999,9995 frente al límite de un millón | 31 |

### 10.2. El tipo del 15 % de la base (art. 612-8.1 y 612-14.1)

| Base | Producto en `decimal` | Salida | Caso |
| --- | --- | --- | --- |
| `$0.00` | 0,00 | `$0.00` | 01 · B01 |
| `$0.01` | 0,0015 | `$0.00` | 02 |
| `$0.02` | 0,003 | `$0.00` | 03 |
| `$0.03` | 0,0045 | `$0.00` | 04 |
| `$0.05` | 0,0075 (medio céntimo) | `$0.01` | 05 · B02 |
| `$0.10` | 0,015 (medio céntimo) | `$0.02` | 06 · B03 |
| `$0.30` | 0,045 (medio céntimo) | `$0.05` | 07 |
| `$1.00` | 0,15 | `$0.15` | 08 |
| `$123.45` | 18,5175 | `$18.52` | 09 |
| `$1.234,56` | 185,184 | `$185.18` | 11 |
| `$1.234,59` | 185,1885 | `$185.19` | 10 |
| `$7.777,77` | 1.166,6655 | `$1.166,67` | 12 |
| `$1.000,00` | 150,00 | `$150.00` | B04 |
| `$1.111,11` | 166,6665 (empate con el 5 %) | `$166.67` | 32 |
| `$333.333,33` | 49.999,9995 | `$50,000.00` | 31 |

### 10.3. Suelo en `$0` (ADR 003 §4.1)

| Entrada | Signo | Salida | Caso |
| --- | --- | --- | --- |
| base −1.000,00 | base negativa | `$0.00` | 25 · B11 |
| cuota −1.000,00 | cuota negativa | `$0.00` | 26 · B12 |
| las dos −1.000,00 | las dos negativas | `$0.00` | 27 |
| base −0,01 | negativo mínimo | `$0.00` | 28 |
| cuota −0,01 | negativo mínimo | `$0.00` | 29 |

### 10.4. Clases de entrada

| Clase | Evidencia | Casos |
| --- | --- | --- |
| `negative_money` | importes negativos literales en las dos entradas y en los dos *scopes*, con el mínimo representable | 25 · 26 · 27 · 28 · 29 · B11 · B12 |
| `zero_divisor` | el backlog lo declara vacío y la cadena no divide; la cuota a `$0.00` cubre el denominador que un cociente tendría | 23 · 24 · B13 |
| `empty_and_singleton_list` | no aplica: la interfaz congelada no recibe listas | — |
| `boundary_dates` | no aplica: la interfaz congelada no recibe fechas; los «primeros veinte días de cada año» de los apartados 2 son deberes de información de terceros, no plazos del cálculo | — |

### 10.5. Escala autonómica y cadena de excepciones

| Requisito | Por qué no hay casos aquí |
| --- | --- |
| Tramos de la escala y columna «cuota íntegra» | estos artículos no traen cuadro de tramos; la escala catalana y sus límites se prueban en `test_catalonia_scale_oracle.catala_en.md` (W2-CT-01) |
| `label` / `exception` encadenados | ni el 612-8 ni el 612-14 tienen supuestos de prelación y la spec congelada no declara ninguno; el 612-8 **no** reproduce la cláusula del 100 % del art. 612-7 |
