> Using Extremadura_patronage_donations_deduction

# Tests (Oracle) — W2-EX-11 Deducción por donaciones a entidades culturales, artísticas y para patrocinio a deportistas (art. 11 quinquies)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde la spec congelada, con la aritmética escrita al lado de cada caso, y no proceden
de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests:
si un caso falla, el hallazgo es que el módulo o la especificación están mal, y se escala con el
cierre JSON del ticket; **no se ajusta el caso**.

Texto fijado: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), artículo 11 quinquies, líneas 551-592. Spec congelada
por el Planner en `docs/wave2_backlog/extremadura.json`, huella
`c128551657d227d5e1e199d146fc10dc855c1d98a7571c84b3c502b0d3fb22d3`.

## 0. Los apartados del precepto que fijan las operaciones (cita literal)

- Encabezado: «Artículo 11 quinquies. Deducción en la cuota íntegra autonómica por donaciones de
  dinero a entidades culturales, artísticas y para patrocinio a deportistas.».
- Apartado 1: «Los contribuyentes con residencia habitual en Extremadura podrán aplicar en la cuota
  íntegra autonómica una deducción del 20 por 100 de las cantidades donadas durante el ejercicio a
  entidades con domicilio fiscal en Extremadura que desarrollen en el territorio de la comunidad
  autónoma alguna de las siguientes actividades:» (letras a) a g): cinematografía y artes
  audiovisuales y multimedia; artes escénicas, música, danza, teatro y circo; artes plásticas o
  bellas artes, fotografía y diseño; ediciones literarias, fonográficas y cinematográficas; las
  relacionadas con el patrimonio cultural material e inmaterial de Extremadura; el folclore y las
  tradiciones populares; las artes aplicadas como la orfebrería y cerámica artesanal).
- Apartado 2: «También podrán deducir de la cuota íntegra autonómica el 20 por 100 de las cantidades
  donadas durante el ejercicio con la finalidad de patrocinar a deportistas con domicilio fiscal en
  Extremadura que se dediquen voluntariamente y de manera habitual a la práctica deportiva de
  acuerdo con lo establecido en el apartado segundo del artículo 21 de la Ley 39/2022, de 30 de
  diciembre, del Deporte, o norma que la sustituya.».
- Apartado 3: «El importe máximo de las deducciones no podrá superar los 500 euros anuales por
  contribuyente.».
- Apartado 4: «Las donaciones deberán ser puras, simples e irrevocables, formalizarse por escrito y
  dejar constancia expresa de tal carácter en el documento que recoja la donación.».
- Apartado 5, párrafo primero: «No dará derecho a la deducción prevista en este artículo las
  donaciones realizadas por quien tenga la condición de socio, asociado o partícipe de la entidad
  beneficiaria, o por el cónyuge, pareja de hecho, ascendiente o descendiente de cualquiera de
  ellos, siempre que tengan una cuota de participación en el capital igual o superior al 50 %, ya
  sea computada de manera individual o conjunta con su cónyuge, ascendiente o descendiente.».
- Apartado 5, párrafo segundo: «Tampoco dará derecho a la deducción las donaciones realizadas a los
  deportistas contemplados en el artículo 21.2 de la Ley 39/2022, de 30 de diciembre, del Deporte,
  cuando se efectúen por quien tenga la condición de cónyuge, pareja de hecho, ascendiente o
  descendiente del beneficiario.».
- Apartado 6: «Las entidades donatarias a las que se refiere el apartado 1 deberán comunicar a la
  Consejería competente en materia de Hacienda las donaciones percibidas en cada año natural […].
  Esta comunicación se efectuará en el mes de enero de cada año a través de la Sede Electrónica de
  la Junta de Extremadura y se referirá a las donaciones percibidas en el año inmediato anterior.» —
  obligación formal de la **entidad donataria**, no del contribuyente: no genera ninguna entrada del
  *scope* ni ninguna condición del cálculo.

## 1. Cómo se deducen los valores esperados

El *scope* publica una sola magnitud, `cultural_and_sports_patronage_deduction: money`, y recibe tres
entradas: `cultural_entity_donations` (apartado 1), `sports_sponsorship_donations` (apartado 2) y
`requirements_met` (apartados 4 y 5). Las dos `internal` de la spec (`coefficient`,
`maximum_deduction`) no son accesibles desde un subscope, así que se comprueban **a través de la
salida**, que es lo único que ve el consumidor.

De los apartados 1 a 3 se deducen tres operaciones y ningún parámetro más:

1. **Un 20 por 100 por cada una de las dos bases** («una deducción del 20 por 100 de las cantidades
   donadas» en el apartado 1, «el 20 por 100 de las cantidades donadas» en el apartado 2). El tipo es
   el mismo en los dos apartados, y la spec lo congela en una sola `internal coefficient: decimal`.
2. **La suma de las dos partes**, porque el apartado 3 habla de «el importe máximo **de las
   deducciones**» en plural: el tope se aplica al conjunto, no a cada una por separado (el Manual
   práctico de Renta 2025 lo explicita en la cita que recoge la spec congelada: «Se trata de un
   límite máximo conjunto para las 2 deducciones anteriores»).
3. **Un tope de 500 euros anuales por contribuyente** y **un suelo de `$0`** (ADR 003 §4.1: toda
   deducción en cuota es una minoración y su importe nunca es negativo).

**Aritmética exacta del 20 por 100 sobre un `money` de dos decimales.** Si la donación vale `c`
céntimos, el 20 por 100 exacto son `2c` milésimas de euro. Convertir a céntimos es redondear
`2c / 10` a la unidad más próxima, mitad al alza (ADR 003 §3.d.1). Como `2c` es siempre **par**, el
dígito de las milésimas nunca es 5: el redondeo de estos casos nunca cae justo en el medio céntimo y
no depende de la dirección del desempate. En el resto del documento escribo el cálculo con los euros
(`0,20 × donación`) y el resultado en céntimos.

**Nota sobre el orden del redondeo.** La spec congela un único `coefficient` y una única
`maximum_deduction`, de modo que no fija si el 20 por 100 se redondea por base y luego se suma o si
se suma primero y se redondea una vez. Los dos órdenes pueden diferir en un céntimo cuando **las dos**
bases son de céntimos bajos (por ejemplo `$0.03` y `$0.03`: `0,006 + 0,006` da `$0.02` redondeando
por base y `$0.01` redondeando la suma). Todos los casos compuestos de este fichero usan importes
cuyo 20 por 100 es exacto al céntimo —múltiplos de `$0.05`—, así que **el valor esperado es el mismo
bajo las dos lecturas** y ningún caso falla por esta ambigüedad. Queda anotada en el cierre JSON del
ticket como duda abierta, no como aserción.

## 2. Importe nulo y primer céntimo de deducción

Con la donación a `$0` la deducción es `$0`, y hace falta una donación de `$0.03` para que aparezca
el primer céntimo (`AGENTS.md` §3: `$0` se prueba en `$0` y en `$0.01`).

### 01. Las dos donaciones a cero

`requirements_met` se cumple, pero no hay cantidad donada: `0,20 × 0,00 + 0,20 × 0,00 = 0,00` →
`$0.00`.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Donaciones_Cero:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Donaciones_Cero:
  definition result.cultural_entity_donations equals $0.00
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```

### 02. Un céntimo donado (0,002 de deducción)

`0,20 × 0,01 = 0,002` → `$0.00` al céntimo más próximo. No llega a medio céntimo: redondeo y
truncamiento coinciden, así que el `$0.00` no lo produce el suelo.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Un_Centimo_Donado:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Un_Centimo_Donado:
  definition result.cultural_entity_donations equals $0.01
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```

### 03. Dos céntimos donados (0,004 de deducción)

`0,20 × 0,02 = 0,004` → `$0.00`. Sigue por debajo del primer céntimo de deducción.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Dos_Centimos_Donados:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Dos_Centimos_Donados:
  definition result.cultural_entity_donations equals $0.02
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```

### 04. Tres céntimos donados (el primer céntimo de deducción)

`0,20 × 0,03 = 0,006` → `$0.01`. Es la pareja `$0` / `$0.01` de la deducción: con `$0.02` la
deducción es `$0.00` (caso 03) y con `$0.03` ya es `$0.01`.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Tres_Centimos_Donados:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Tres_Centimos_Donados:
  definition result.cultural_entity_donations equals $0.03
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $0.01
```

### 05. Cinco céntimos donados (0,010 exacto)

`0,20 × 0,05 = 0,01` exacto, sin fracción de céntimo: `$0.01`. Fija que el céntimo del caso 04 no es
un artefacto del redondeo.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Cinco_Centimos_Donados:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Cinco_Centimos_Donados:
  definition result.cultural_entity_donations equals $0.05
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $0.01
```

## 3. La frontera del tope de 500 euros (apartado 3), con una sola base

El tope del apartado 3 es de `$500.00` anuales. Con una sola donación, la deducción lo alcanza cuando
`0,20 × D = 500,00`, es decir `D = 2.500,00`. Los tres puntos pedidos se prueban sobre la donación
(`u - 0,01`, `u`, `u + 0,01`) y sobre la deducción resultante.

### 06. Un céntimo por debajo del tope: donación 2.499,95

`0,20 × 2.499,95 = 499,99` exacto. `499,99 < 500,00`, así que no actúa el tope: `$499.99`.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Bajo_El_Tope:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Bajo_El_Tope:
  definition result.cultural_entity_donations equals $2,499.95
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $499.99
```

### 07. Tope exacto: donación 2.500,00

`0,20 × 2.500,00 = 500,00`. «No podrá superar los 500 euros» incluye el propio límite (ADR 003 §1.2:
el límite pertenece al tramo inferior y se aplica íntegro): `$500.00`.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Tope_Exacto:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Tope_Exacto:
  definition result.cultural_entity_donations equals $2,500.00
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

### 08. Un céntimo por encima del tope: donación 2.500,05

`0,20 × 2.500,05 = 500,01 > 500,00`: el céntimo de exceso **no** se deduce y la salida se queda en
`$500.00`. Es el caso que distingue un `Money.min` del texto de una igualdad.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Sobre_El_Tope:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Sobre_El_Tope:
  definition result.cultural_entity_donations equals $2,500.05
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

### 09. Fracción de céntimo que cae justo en el tope: donación 2.500,01

`0,20 × 2.500,01 = 500,002` → redondeado a céntimos, `500,00`, que es exactamente el tope: `$500.00`.
Aquí el redondeo y el tope coinciden y el resultado no depende de cuál se aplique primero.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Fraccion_En_El_Tope:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Fraccion_En_El_Tope:
  definition result.cultural_entity_donations equals $2,500.01
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

### 10. Un millón de euros de donación cultural

`0,20 × 1.000.000,00 = 200.000,00`, muy por encima del tope: `$500.00`. El exceso de 199.500 euros
de deducción se pierde: el art. 11 quinquies no prevé arrastre a ejercicios siguientes.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Importe_Millonario:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Importe_Millonario:
  definition result.cultural_entity_donations equals $1,000,000.00
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

## 4. El tope es **conjunto** para las dos deducciones (apartado 3)

El apartado 3 dice «el importe máximo de las deducciones» (plural) y el Manual práctico de Renta
2025, citado por la spec congelada, lo confirma: es un límite máximo **conjunto** para las dos
deducciones de los apartados 1 y 2. De ahí se sigue que sumar 500 euros por cada base (1.000 en
total) es contrario al texto. Todos los importes de esta sección son múltiplos de `$0.05`, de modo
que cada 20 por 100 es exacto al céntimo y el valor esperado no depende del orden del redondeo.

### 11. Las dos bases agotan el tope justo: 1.250,00 + 1.250,00

`0,20 × 1.250,00 = 250,00` por cada base; `250,00 + 250,00 = 500,00`, exactamente el tope: `$500.00`.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Tope_Conjunto_Exacto:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Tope_Conjunto_Exacto:
  definition result.cultural_entity_donations equals $1,250.00
  definition result.sports_sponsorship_donations equals $1,250.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

### 12. La suma conjunta un céntimo por debajo del tope: 1.249,95 + 1.250,00

`0,20 × 1.249,95 = 249,99` y `0,20 × 1.250,00 = 250,00`; `249,99 + 250,00 = 499,99 < 500,00` →
`$499.99`. La frontera del tope se alcanza por la **suma**, no por cada base (cada una está muy lejos
del tope).

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Tope_Conjunto_Bajo:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Tope_Conjunto_Bajo:
  definition result.cultural_entity_donations equals $1,249.95
  definition result.sports_sponsorship_donations equals $1,250.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $499.99
```

### 13. La suma conjunta un céntimo por encima del tope: 1.250,00 + 1.250,05

`250,00 + 250,01 = 500,01 > 500,00`: el céntimo de exceso se pierde → `$500.00`.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Tope_Conjunto_Sobre:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Tope_Conjunto_Sobre:
  definition result.cultural_entity_donations equals $1,250.00
  definition result.sports_sponsorship_donations equals $1,250.05
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

### 14. Suma de 600,00 frente al tope conjunto de 500,00: 2.000,00 + 1.000,00

`0,20 × 2.000,00 = 400,00` y `0,20 × 1.000,00 = 200,00`; `400,00 + 200,00 = 600,00 > 500,00` →
`$500.00`. Un tope por base daría 400,00 + 200,00 = 600,00 y un tope de 500 por cada deducción daría
lo mismo: el caso discrimina las dos lecturas frente a la conjunta.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Tope_Conjunto_Discrimina:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Tope_Conjunto_Discrimina:
  definition result.cultural_entity_donations equals $2,000.00
  definition result.sports_sponsorship_donations equals $1,000.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

### 15. Las dos bases agotan por separado el tope: 2.500,00 + 2.500,00

`500,00 + 500,00 = 1.000,00`, la suma de dos topes independientes; con el tope **conjunto** del
apartado 3 la salida es `$500.00`. Es la comprobación más directa de que el tope no se duplica.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Tope_Conjunto_No_Se_Duplica:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Tope_Conjunto_No_Se_Duplica:
  definition result.cultural_entity_donations equals $2,500.00
  definition result.sports_sponsorship_donations equals $2,500.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

### 16. Suma de 400,00, por debajo del tope: 1.000,00 + 1.000,00

`200,00 + 200,00 = 400,00 < 500,00` → `$400.00`. Sin esta pareja, los casos 14 y 15 serían
compatibles con un modelo que devolviera siempre el tope.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Suma_Bajo_El_Tope:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Suma_Bajo_El_Tope:
  definition result.cultural_entity_donations equals $1,000.00
  definition result.sports_sponsorship_donations equals $1,000.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $400.00
```

## 5. Los requisitos de los apartados 4 y 5 (`requirements_met`)

La spec congela los apartados 4 y 5 en una sola entrada booleana: donaciones puras, simples e
irrevocables formalizadas por escrito (apartado 4) y no realizadas por socios, partícipes ni
familiares del beneficiario con cuota de participación igual o superior al 50 % (apartado 5, primer
párrafo), ni por el cónyuge, pareja de hecho, ascendiente o descendiente del deportista patrocinado
(apartado 5, segundo párrafo). Si no se cumple, el precepto dice que **«no dará derecho a la
deducción»**: la salida es `$0.00` aunque las cantidades donadas sean grandes.

### 17. Requisitos incumplidos con donaciones que sí darían 500,00

Con `requirements_met` en falso, las dos bases de los casos 14 y 15 no generan deducción: `$0.00`.
El contraste con el caso 14 (`$500.00` con las mismas cantidades y los requisitos cumplidos) es lo que
prueba que la entrada booleana se aplica y no se ignora.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Requisitos_Incumplidos:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Requisitos_Incumplidos:
  definition result.cultural_entity_donations equals $2,000.00
  definition result.sports_sponsorship_donations equals $1,000.00
  definition result.requirements_met equals false
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```

### 18. Requisitos incumplidos y donaciones a cero

`requirements_met` en falso y ninguna cantidad donada: `$0.00`. Es el doble motivo de nulidad y fija
que la rama de los requisitos no necesita una donación positiva para resolverse.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Requisitos_Incumplidos_Sin_Donacion:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Requisitos_Incumplidos_Sin_Donacion:
  definition result.cultural_entity_donations equals $0.00
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals false
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```

## 6. Cada base por separado y el redondeo de la fracción de céntimo

Los dos apartados son independientes: el 1 cubre las entidades culturales y artísticas, el 2 el
patrocinio de deportistas. Cada caso de esta sección deja la otra base a cero para fijar que la
ausencia de una de las dos donaciones no rebaja ni bloquea la otra.

### 19. Solo patrocinio deportivo: 500,00

`0,20 × 500,00 = 100,00` y la base cultural está a cero → `$100.00`.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Solo_Deportistas:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Solo_Deportistas:
  definition result.cultural_entity_donations equals $0.00
  definition result.sports_sponsorship_donations equals $500.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $100.00
```

### 20. Solo entidades culturales: 2.000,00

`0,20 × 2.000,00 = 400,00` y la base de deportistas está a cero → `$400.00`.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Solo_Entidades_Culturales:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Solo_Entidades_Culturales:
  definition result.cultural_entity_donations equals $2,000.00
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $400.00
```

### 21. Fracción de céntimo que redondea hacia abajo: donación 1.234,56

`0,20 × 1.234,56 = 246,912` → `$246.91` (la milésima es 2).

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Fraccion_Hacia_Abajo:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Fraccion_Hacia_Abajo:
  definition result.cultural_entity_donations equals $1,234.56
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $246.91
```

### 22. La misma donación dos céntimos mayor: 1.234,58

`0,20 × 1.234,58 = 246,916` → `$246.92`. La milésima 6 sube a la centésima (ADR 003 §3.d.1: se
redondea, no se trunca).

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Fraccion_Hacia_Arriba:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Fraccion_Hacia_Arriba:
  definition result.cultural_entity_donations equals $1,234.58
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $246.92
```

### 23. Un céntimo por debajo del anterior: 1.234,57

`0,20 × 1.234,57 = 246,914` → `$246.91`. Con el caso 22 fija el umbral de redondeo en la donación.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Fraccion_Umbral:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Fraccion_Umbral:
  definition result.cultural_entity_donations equals $1,234.57
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $246.91
```

### 24. El redondeo sube a un euro entero: donación 1.249,99

`0,20 × 1.249,99 = 249,998` → `$250.00`. Es el caso que rompe cualquier truncamiento: truncar daría
`$249.99` y la salida legal es `$250.00`.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Redondeo_A_Euro_Entero:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Redondeo_A_Euro_Entero:
  definition result.cultural_entity_donations equals $1,249.99
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $250.00
```

### 25. Fracción de céntimo en la base de deportistas: 17,03

`0,20 × 17,03 = 3,406` → `$3.41` (la milésima 6 sube). Prueba que el redondeo es el mismo en la
rama del apartado 2 que en la del 1.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Fraccion_Deportistas:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Fraccion_Deportistas:
  definition result.cultural_entity_donations equals $0.00
  definition result.sports_sponsorship_donations equals $17.03
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $3.41
```

## 7. Importes negativos (`edge_classes: negative_money`)

Una cantidad donada negativa es un dato fuera de dominio del llamador (ADR 003 §4.4: las
precondiciones no se enmascaran), pero la deducción es una minoración de cuota y su importe nunca
puede ser negativo (ADR 003 §4.1). La salida se acota en `$0`, y aquí importa que el suelo **no**
sea el único mecanismo: con la base negativa aislada el 20 por 100 es negativo y la salida legal es
`$0.00`, no el importe negativo.

### 26. Donación cultural negativa aislada

`0,20 × (-1.234,56) = -246,912` → `-246,91` antes del suelo; acotado: `$0.00`.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Donacion_Cultural_Negativa:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Donacion_Cultural_Negativa:
  definition result.cultural_entity_donations equals -$1,234.56
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```

### 27. Patrocinio deportivo negativo aislado

`0,20 × (-500,00) = -100,00`, acotado a `$0.00`. Prueba el suelo también en la base del apartado 2.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Deportistas_Negativo:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Deportistas_Negativo:
  definition result.cultural_entity_donations equals $0.00
  definition result.sports_sponsorship_donations equals -$500.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```

### 28. Las dos bases negativas: -1.000,00 y -2.000,00

`-200,00 + (-400,00) = -600,00`; acotado en `$0.00`. La suma negativa no dispara el tope de 500 (un
`Money.min` sin suelo devolvería `-600,00`), así que el caso separa el tope del suelo: hacen falta
los dos.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Dos_Bases_Negativas:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Dos_Bases_Negativas:
  definition result.cultural_entity_donations equals -$1,000.00
  definition result.sports_sponsorship_donations equals -$2,000.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```

## 8. Importes grandes y coherencia del tope

### 29. Donación cultural de 4.999,95 (deducción de 999,99)

`0,20 × 4.999,95 = 999,99`, y el tope del apartado 3 la reduce a `$500.00`. El exceso de 499,99 se
pierde.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Gran_Donacion_Cultural:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Gran_Donacion_Cultural:
  definition result.cultural_entity_donations equals $4,999.95
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

### 30. Un millón de euros de patrocinio deportivo

`0,20 × 1.000.000,00 = 200.000,00` → tope `$500.00`. Cierra la simetría del caso 10 en la rama del
apartado 2: el tope del apartado 3 es el mismo para las dos deducciones.

```catala
#[test]
declaration scope Test_Extremadura_Mecenazgo_Gran_Patrocinio_Deportivo:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction

scope Test_Extremadura_Mecenazgo_Gran_Patrocinio_Deportivo:
  definition result.cultural_entity_donations equals $0.00
  definition result.sports_sponsorship_donations equals $1,000,000.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

## 9. Cobertura de las fronteras y de las clases de entrada

### 9.1 El único umbral en euros del precepto: 500 euros (apartado 3)

| Punto | Valor | Casos | Qué fija |
| :--- | :--- | :--- | :--- |
| `u - 0,01` | `$499.99` | 06 (`$2,499.95`), 12 (`$1,249.95` + `$1,250.00`) | la deducción un céntimo por debajo del tope se paga entera |
| `u` | `$500.00` | 07 (`$2,500.00`), 09 (`$2,500.01`), 11 (`$1,250.00` × 2) | «no podrá superar los 500 euros» incluye los 500 |
| `u + 0,01` | `$500.01` | 08 (`$2,500.05`), 13 (`$1,250.00` + `$1,250.05`) | el céntimo de exceso no se deduce |
| suelo `$0` | `$0.00` / `$0.01` | 01, 02, 03 (`$0.00`), 04, 05 (`$0.01`) | el `$0` de la deducción y el primer céntimo |

`docs/wave2_backlog/extremadura.json` no declara `boundary_thresholds` para este ticket y su
`fixed_amounts` es `["$500.00"]`: el único umbral en euros es el del apartado 3 y se cubre con los
tres puntos en las dos formas en que el precepto lo alcanza (una base sola y la suma de las dos).

### 9.2 Clases de entrada declaradas

| Clase | Evidencia | Casos |
| :--- | :--- | :--- |
| `negative_money` | importes negativos literales (`-$1,234.56`, `-$500.00`, `-$1,000.00`, `-$2,000.00`) | 26, 27, 28 |

El ticket declara `edge_classes: ["negative_money"]` con `edge_classes_strict: true` y no declara
`zero_divisor_fields`: el *scope* no divide por ningún campo, no recorre ninguna lista ni recibe
fechas, así que las otras tres clases cerradas de `scripts/check_boundaries.py` no tienen evidencia
posible en este precepto.

### 9.3 Lo que este fichero **no** afirma, y por qué

- **La donación negativa junto a una positiva** (por ejemplo `-$1,234.56` cultural con `$1,000.00`
  de patrocinio). La spec no congela si el suelo de ADR 003 §4.1 se aplica a cada sumando antes de
  sumar (`0,00 + 200,00 = 200,00`) o una sola vez al final (`-246,91 + 200,00 = -46,91 → 0,00`): los
  dos resultados son defendibles y no hay texto legal que los desempate, porque una donación negativa
  es un dato fuera de dominio. Se deja como duda en el cierre JSON en vez de como aserción, para no
  producir un falso hallazgo contra el Coder.
- **El reparto del tope entre las dos bases**, que el apartado 3 no ordena. Todos los casos que lo
  rozan (11 a 16) tienen la suma por encima o por debajo del tope sin ambigüedad de reparto.
- **La tributación conjunta.** El apartado 3 dice «500 euros anuales por contribuyente», y el
  precepto no regula cómo se aplica el tope cuando dos contribuyentes de la misma unidad familiar
  aplican la deducción. La spec no recibe ninguna entrada de cotitularidad, así que ningún caso
  modela ese supuesto.
