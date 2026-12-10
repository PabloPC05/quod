> Module Fiscal_math

# Aritmética fiscal — escala progresiva por tramos

`Fiscal_math` es el núcleo aritmético común de todas las escalas del Impuesto sobre la Renta de
las Personas Físicas: recibe una tabla de tramos y una base, y devuelve la cuota que resulta de
aplicar la tabla. No contiene ninguna cifra legal: ni tramos, ni umbrales, ni tipos. Las tablas
las aportan los módulos que fijan cada escala (`AGENTS.md` §1.1 y §1.3).

| Consumidor | Escala que aporta | Artículo |
| :--- | :--- | :--- |
| Escala general estatal | tabla del art. 63.1 | `State_gross_tax` (Oleada 1) |
| Escalas del ahorro | tablas de los arts. 66.1 y 66.2 | `State_gross_tax` (Oleada 1) |
| Residentes en el extranjero | art. 63.1 y segunda escala del art. 65 | `Beckham_regime` (Oleada 1) |
| Escalas autonómicas y de Ceuta y Melilla | 15 escalas de régimen común y DA 32.ª | Oleadas 2A, 2B y 2C |
| Cuota de retención | escala del art. 85.1 RIRPF | `Withholdings` (Oleada 1) |

El apartado 3 del art. 85 RIRPF, añadido con efectos desde el 1 de enero de 2027, no se usa en el
ejercicio 2026 (`sources/README.md`); la escala vigente en 2026 es la del apartado 1.

## 1. Texto literal del BOE: el formato de una escala

Todas las escalas del Impuesto comparten la misma tabla de cuatro columnas: el límite inferior de
la base liquidable del tramo («Base liquidable – Hasta euros»), la cuota acumulada hasta ese
límite («Cuota íntegra – Euros»), la amplitud del tramo («Resto base liquidable – Hasta euros») y
el tipo del tramo («Tipo aplicable – Porcentaje»). El último tramo deja la amplitud en blanco con
la expresión «En adelante».

Se reproduce a continuación el texto de los tres artículos del ticket, copiado literalmente de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, **solo como ilustración del formato**: ninguna
cifra de estas tablas es un dato de `Fiscal_math` ni se usa en ningún *scope* de este módulo. Los
tramos de cada escala se aportan como entrada (`scale_brackets`) desde el módulo del artículo.

### Artículo 63. Escala general del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar a que se refiere el artículo 56 de esta Ley será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
| 35.200,00 | 4.362,75 | 24.800,00 | 18,50 |
| 60.000,00 | 8.950,75 | 240.000,00 | 22,50 |
| 300.000,00 | 62.950,75 | En adelante | 24,50 |

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general estatal el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general estatal se expresará con dos decimales.

### Artículo 65. Escala aplicable a los residentes en el extranjero.

En el caso de los contribuyentes que tuviesen su residencia habitual en el extranjero por concurrir alguna de las circunstancias a las que se refieren el apartado 2 del artículo 8 y el apartado 1 del artículo 10 de esta Ley, las escalas aplicables serán la establecida en el apartado 1 del artículo 63 y la siguiente:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0,00 | 0,00 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
| 35.200,00 | 4.362,75 | 24.800,00 | 18,50 |
| 60.000,00 | 8.950,75 | En adelante | 22,50 |

### Artículo 66. Tipos de gravamen del ahorro.

1\. La parte de base liquidable del ahorro que exceda, en su caso, del importe del mínimo personal y familiar a que se refiere el artículo 56 de esta ley será gravada de la siguiente forma:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable del ahorro correspondiente al mínimo personal y familiar, la escala prevista en el número 1.º anterior.

2\. En el caso de los contribuyentes que tuviesen su residencia habitual en el extranjero por concurrir alguna de las circunstancias a las que se refieren el apartado 2 del artículo 8 y el apartado 1 del artículo 10 de esta ley, la parte de base liquidable del ahorro que exceda, en su caso, del importe del mínimo personal y familiar a que se refiere el artículo 56 de esta ley será gravada de la siguiente forma:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 19 |
| 6.000,00 | 1.140 | 44.000 | 21 |
| 50.000,00 | 10.380 | 150.000 | 23 |
| 200.000,00 | 44.880 | 100.000 | 27 |
| 300.000,00 | 71.880 | En adelante | 30 |

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable del ahorro correspondiente al mínimo personal y familiar, la escala prevista en el número 1.º anterior.

## 2. El tramo: `ScaleBracket`

Los tres formatos de cabecera conviven: el art. 63.1 abre la tabla con una fila de columnas
separada, el art. 65 añade además una fila vacía antes de la cabecera y el art. 66 usa cifras sin
decimales en algunas celdas («0», «6.000», «9,5»). Nada de eso cambia el contenido: las tres
tablas se leen igual y el mismo `ScaleBracket` las representa.

Cada fila de la tabla es un tramo. Los tres datos del tramo son exactamente las tres columnas
que no son la cuota acumulada:

| Columna del BOE | Campo | Tipo | Notas |
| :--- | :--- | :--- | :--- |
| Base liquidable – Hasta euros | `bracket_floor` | `money` | Límite inferior de la base liquidable del tramo |
| Resto base liquidable – Hasta euros | `bracket_width` | `optional of money` | Amplitud del tramo; `Absent` es «En adelante» |
| Tipo aplicable – Porcentaje | `applicable_rate` | `decimal` | Tipo marginal del tramo |

La columna «Cuota íntegra – Euros» **no** se guarda: es redundante, porque la cuota acumulada en
un límite es justo el resultado del cálculo y guardarla permitiría que la tabla se contradijera a
sí misma. El resultado del cálculo se contrasta con esa columna en
`src/core/tests/test_fiscal_math.catala_en.md`, límite a límite.

```catala-metadata
declaration structure ScaleBracket:
  data bracket_floor content money
  data bracket_width content optional of money
  data applicable_rate content decimal
```

Contrato de la lista que se pasa como `scale_brackets`:

1. Está ordenada de menor a mayor `bracket_floor`.
2. El primer tramo empieza en `$0` en todas las escalas del Impuesto (comprobado en las tablas de
   los arts. 63.1, 65, 66.1 y 66.2 y en la del art. 85.1 RIRPF), así que la base se grava desde
   cero.
3. Se cumple `bracket_floor` + `bracket_width` = `bracket_floor` del tramo siguiente. Es la
   aritmética interna de la tabla del BOE y se verifica en los tests.
4. Solo el último tramo tiene `bracket_width` igual a `Absent` («En adelante»).

`ProgressiveScale` no reordena, no fusiona, no valida ni corrige la lista: aplica lo que recibe.
Una lista desordenada o con amplitudes incoherentes es un error de quien llama al *scope*, no un
supuesto que la ley regule, y por eso no se enmascara con una regla de corrección (el mismo
criterio que `TaxPeriod` aplica a `deceased_on` fuera del ejercicio, ver `docs/ADR/001-territorio-fiscal.md`).

## 3. El cálculo: `ProgressiveScale`

La cuota de una escala por tramos es la suma, sobre todos los tramos, de la parte de la base que
cae dentro del tramo multiplicada por su tipo. Con `b` la base recibida y `f`, `w`, `t` el límite,
la amplitud (ausente en el último tramo) y el tipo de cada tramo:

- La parte de la base por encima del límite del tramo es `b - f`, y nunca es negativa: un tramo
  cuyos límites están por encima de la base no aporta nada.
- Esa parte se recorta a la amplitud del tramo, `w`, si existe; si `w` es `Absent` el tramo no
  tiene techo y se grava todo lo que exceda del límite.
- Cada tramo aporta esa parte multiplicada por su tipo, y la cuota es la suma de todos los tramos.

```catala-metadata
declaration scope ProgressiveScale:
  input scale_brackets content list of ScaleBracket
  input base_amount content money
  output scale_gross_tax content money
```

```catala
scope ProgressiveScale:
  definition scale_gross_tax equals
    Money.sum of
      (map each bracket among scale_brackets to
        let base_excess equals Money.max of (base_amount - bracket.bracket_floor), $0 in
        let taxable_amount equals
          match bracket.bracket_width with pattern
          -- Absent: base_excess
          -- Present content width: Money.min of base_excess, width
        in
        bracket.applicable_rate * taxable_amount)
```

Propiedades que se cumplen para cualquier lista y cualquier base, sin ninguna condición sobre el
número de tramos (probadas en los tests: 1 tramo, 4 tramos, 5 tramos y 6 tramos):

1. `base_amount` igual a `$0` da `$0`: todos los tramos aportan cero porque ningún exceso es
   positivo.
2. Con una lista de un solo tramo `Absent` la cuota es `t × b`: la escala es un tipo único.
3. La cuota es continua: en cada límite `u` el cálculo desde el tramo de abajo y desde el de
   arriba da el mismo importe, que es el de la columna «Cuota íntegra» del BOE.
4. La cuota no depende de la escala concreta: el mismo *scope* sirve para la escala general, las
   del ahorro, la de residentes en el extranjero, las 15 autonómicas y la de retenciones.

`scale_gross_tax` es la cuantía resultante de aplicar la tabla, es decir el importe que el BOE
llama «cuota íntegra» de la escala. El *scope* aplica la tabla a la base que recibe y no hace nada
más: la minoración del importe derivado de aplicar la escala al mínimo personal y familiar
(art. 63.1.2.º para la escala general y art. 66.1.2.º y 66.2.2.º para las del ahorro) es un paso
posterior del módulo que determine la cuota íntegra estatal, que puede hacerlo invocando este
mismo *scope* dos veces o pasando directamente la parte de la base que excede del mínimo. Del
mismo modo, la aplicación separada de la escala a las anualidades por alimentos del art. 64 y el
cálculo del tipo medio de gravamen del art. 63.2 quedan fuera de este módulo.

## 4. Redondeo de `money` y su efecto en la cuota

El resultado depende del redondeo nativo de `money` en Catala 1.3.2, documentado y fijado con
tests en `src/core/fiscal_types.catala_en.md` §4: **cada** producto y **cada** suma redondean a
dos decimales alejándose de cero, no solo el resultado final. `scale_gross_tax` es, por tanto, una
suma de importes ya redondeados, y no el redondeo de una suma exacta. Consecuencias, todas
verificadas en `src/core/tests/test_fiscal_math.catala_en.md`:

1. **No hay desviación frente al BOE en los límites de tramo.** En los arts. 63.1, 65, 66.1 y 66.2
   todas las amplitudes son euros enteros y todos los tipos producen importes exactos en céntimos,
   de modo que cada producto es exacto y la suma de los tramos coincide al céntimo con la columna
   «Cuota íntegra». Los tests lo comprueban en los cuatro artículos, en cada límite.
2. **Los incrementos por debajo del céntimo desaparecen.** Un exceso de `$0.01` en un tramo al
   12 % produce `$0.00` (0,0012 € redondeado a céntimos) y la cuota no se mueve; con `$0.05`
   produce `$0.01`. La cuota es, por construcción, una función escalonada del céntimo, no una
   recta exacta.
3. **Amplitudes con céntimos impares podrían desviar hasta un céntimo por tramo.** Si una escala
   futura tuviera una amplitud con céntimos (por ejemplo una escala autonómica que acabe en
   `,20`), varios tramos podrían aportar fracciones de céntimo y la suma de los importes
   redondeados diferiría en un céntimo del redondeo de la suma exacta. Ninguna norma de `sources/`
   fija ese redondeo y `AGENTS.md` §1.1 prohíbe inventarlo, así que no se corrige: se documenta y
   se fija con un caso en los tests. Ninguna de las escalas de los arts. 63.1, 65, 66.1 y 66.2
   entra en ese supuesto.

## 5. Fronteras probadas

Los límites de tramo del art. 63.1 son `$0`, `$12,450.00`, `$20,200.00`, `$35,200.00`,
`$60,000.00` y `$300,000.00`; coinciden con los del backlog del ticket. Para cada límite `u` los
tests evalúan `u - $0.01`, `u` y `u + $0.01`, más la base `$0`. En `u = $0` no se evalúa
`u - $0.01`: la base liquidable no puede ser negativa, porque el art. 50.1 y el art. 50.2 LIRPF
lo impiden («sin que pueda resultar negativa como consecuencia de dichas disminuciones» y «sin
que pueda resultar negativa como consecuencia de tal disminución»). `ProgressiveScale` no inventa
un resultado para bases negativas: el recorte a `$0` de cada tramo hace que devuelva `$0`, que es
el valor coherente con esa prohibición.

Los tests repiten la comprobación completa con las escalas del ahorro de los arts. 66.1 y 66.2
(límites `$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00`), con la segunda escala
del art. 65 propia de los residentes en el extranjero (límites `$0`, `$12,450.00`, `$20,200.00`,
`$35,200.00` y `$60,000.00`) y con una lista de un solo tramo.

## 6. Fuera de alcance

- Las tablas concretas de cada escala: son datos de los módulos de cada artículo.
- El número 2.º del art. 63.1 (minoración por el mínimo personal y familiar) y el tipo medio del
  art. 63.2.
- La aplicación separada de la escala a las anualidades por alimentos del art. 64.
- Cualquier regla de redondeo distinta de la nativa de `money` (§4).
