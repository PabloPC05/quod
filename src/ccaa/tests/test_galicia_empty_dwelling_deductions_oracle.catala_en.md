> Using Galicia_empty_dwelling_deductions

# Tests (Oracle) — W2-GA-12 Deducción por adecuación de inmuebles vacíos (art. 5.Veintidós) y por el arrendamiento de viviendas vacías (art. 5.Veintitrés)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde el Manual práctico de Renta 2025 de la AEAT, con la aritmética escrita al lado de
cada caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo
del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo o la especificación están mal,
y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), artículo 5, apartados **Veintidós** (líneas 629-657) y
**Veintitrés** (líneas 659-677). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/galicia.json`, con huella
`fb443f2a9a138f44a85ffce0246e0834affe014f98150f952d2cf57dfbb137e0`.

## 0. Texto de los dos apartados (cita literal)

**Veintidós. Deducción por gastos derivados de la adecuación de un inmueble vacío con destino al
arrendamiento como vivienda.**

- Número 1: «Los contribuyentes podrán deducir de la cuota autonómica el 15 % de las cantidades
  satisfechas por las obras de reparación y conservación, así como cualquier otro gasto necesario para
  que un inmueble radicado en Galicia se encuentre en condiciones de ser arrendado como vivienda,
  incluidas la obtención del certificado de eficiencia energética y la formalización del contrato de
  arrendamiento, en el periodo impositivo en que se constituya el arrendamiento. La aplicación de la
  deducción no podrá dar como resultado una cuota autonómica negativa.»
- Número 2: «La base máxima de esta deducción ascenderá a 9.000 euros por vivienda y estará constituida
  por las cantidades justificadas con factura [...]».
- Número 3: «La base máxima anual de esta deducción será de 3.000 euros por vivienda, tanto en
  tributación individual como en tributación conjunta. Las cantidades satisfechas no deducidas por
  exceder la base este máximo podrán deducirse con el mismo límite en los dos ejercicios siguientes.»
- Número 4, encabezamiento: «La deducción solo resultará aplicable para los inmuebles en que se
  constituya el arrendamiento de vivienda previsto en el artículo 2 de la Ley 29/1994, de 24 de
  noviembre, de arrendamientos urbanos, y quedará sujeta al cumplimiento de los siguientes
  requisitos:» y letras a) a g): vacío «durante, por lo menos, un año anterior al inicio de las obras»;
  «Las obras deberán concluir en el plazo máximo de dos años»; «El bien inmueble deberá estar
  arrendado en un plazo máximo de seis meses desde la fecha de finalización de las obras»; «El valor
  del bien inmueble no podrá superar los 250.000 euros»; arrendataria que no sea «el cónyuge ni un
  pariente, por consanguinidad o por afinidad, hasta el tercer grado inclusive»; declaración del NIF de
  las personas prestadoras; y «Que el contribuyente sea propietario de un máximo de tres viviendas».
- Número 5: «En caso de que convivan en el tiempo la deducción regulada en este artículo para dos o
  para las tres viviendas, a los efectos del límite señalado en el apartado 3, se elevará hasta 6.000
  euros la base máxima total anual, y las cantidades satisfechas no deducidas por exceder este importe
  se podrán deducir con el mismo límite en los cuatro ejercicios siguientes.»
- Números 6 y 7: el arrendamiento de duración inferior a tres años no hace perder el derecho si hay
  expectativa de alquiler y nuevo contrato en seis meses con suma de al menos tres años; y «La
  aplicación de la deducción no podrá dar como resultado una cuota autonómica negativa. Si, a
  consecuencia de ello, el contribuyente no pudiera aplicar la deducción en su totalidad, podrá
  deducirse la cantidad no deducida en los cuatro ejercicios siguientes hasta su agotamiento».

**Veintitrés. Deducción por el arrendamiento de viviendas vacías.**

- Número 1: «Los contribuyentes propietarios o usufructuarios de viviendas vacías podrán deducir 500
  euros por vivienda de la cuota íntegra autonómica del primer período impositivo en que pongan en
  arrendamiento la vivienda. La cuantía señalada se aplicará por cada uno de los bienes inmuebles
  radicados en Galicia que se destinen al arrendamiento de vivienda previsto en el artículo 2 de la
  Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos.»
- Número 2: «El importe de la deducción se prorrateará en función del porcentaje de participación en la
  propiedad del inmueble.»
- Número 3: letras a) a d): vacío «durante, por lo menos, un año anterior a la formalización del
  contrato de arrendamiento de vivienda»; «Que el precio mensual del alquiler de la vivienda, incluidos
  sus anexos, no supere los 700 euros»; arrendatario que no sea «el cónyuge ni un pariente, por
  consanguinidad o por afinidad, hasta el tercer grado inclusive»; y «Que el contribuyente sea
  propietario o usufructuario de un máximo de tres viviendas».
- Números 4 y 5: la duración inferior a tres años con expectativa de alquiler y nuevo contrato en seis
  meses que sume tres años no hace perder el derecho; y «La aplicación de la deducción no podrá dar
  como resultado una cuota autonómica negativa».

## 1. Contraste con el Manual práctico de Renta 2025 (ADR 004 §6)

Los dos apartados tienen topes y el porcentaje del art. 5.Veintidós es un «15 %» literal, así que se
contrastan con la lectura administrativa antes de fijar ningún valor esperado (`AGENTS.md` §4.2 y
ADR 004 §6, que nace precisamente de un tope adicional que ni el Coder ni el Oracle de W2-GA-07
vieron).

- **Galicia 10.11.20 (art. 5.Veintidós):** «La base máxima anual de la deducción ascenderá a 3.000
  euros por vivienda, tanto en tributación individual como en tributación conjunta»; «En el caso de
  que convivan en el tiempo la deducción prevista para 2 o para 3 viviendas, la base máxima total
  anual ascenderá a 6.000 euros y las cantidades satisfechas no deducidas por exceder este importe
  podrán deducirse con el mismo límite en los 4 ejercicios siguientes»; «La base máxima de la
  deducción ascenderá a 9.000 euros por vivienda, tanto en tributación individual como en tributación
  conjunta, y estará constituida por las cantidades justificadas con factura»; y «Serán asimismo
  deducibles los gastos devengados en el plazo con que cuenta el contribuyente para arrendar el
  inmueble a partir de la finalización de las obras».
- **Galicia 10.11.21 (art. 5.Veintitrés):** «500 euros por cada uno de los bienes inmuebles destinados
  al arrendamiento de vivienda»; «El importe de la deducción se prorrateará en función del porcentaje
  de participación en la propiedad o en el usufructo»; «El precio mensual del alquiler de la vivienda,
  incluidos sus anexos, no supere los 700 euros»; y, para el suelo, «Si el contribuyente no pudiera
  aplicar la deducción en su totalidad por insuficiencia de cuota, podrá deducirse la cantidad no
  deducida en los cuatro ejercicios siguientes hasta su agotamiento».

**Conclusión del contraste.** El Manual confirma los seis importes del backlog (`$9,000.00`,
`$3,000.00`, `$6,000.00`, `$250,000.00`, `$700.00`, `$500.00`) y **no añade ningún porcentaje ni tope
nuevo**: el 15 % del art. 5.Veintidós.1 y los 500 euros del art. 5.Veintitrés.1 son los únicos
coeficientes, y el Manual no los modifica. Dos precisiones que sí cambian la lectura y se incorporan
abajo: (i) el prorrateo del art. 5.Veintitrés.2 alcanza también al **usufructo**, no solo a la
propiedad; (ii) el tope de 9.000 euros es **por vivienda y por el total de la deducción a lo largo de
los ejercicios**, no un tope anual — el Manual lo describe junto a la base anual de 3.000, que es la
que muerde cada año.

## 2. Convenciones con las que se fijan los valores esperados

1. **Art. 5.Veintidós — una base acotada, un producto.** El 15 % se aplica con un solo producto sobre
   la base ya acotada y con un solo redondeo final (ADR 003 §3.c.1 y §3.d.1, y los `rounding_notes`
   del ticket): `deduction = min(redondeo_al_céntimo(0,15 × min(works_deduction_base, tope)), cuota)`.
   El tope de base es `$3,000.00` con una vivienda y `$6,000.00` con dos o con tres (art. 5.Veintidós.3
   y 5). No se redondea ningún importe intermedio.
2. **Art. 5.Veintitrés — un producto, no dos.** `deduction = min(redondeo(500 × n × participación),
   cuota)`. El importe de 500 euros por vivienda es exacto en euros y la participación se arrastra en
   `decimal`, así que la conversión a `money` es única y final (ADR 003 §3.c.1, ADR 004 §7). Un módulo
   que redondease 500 × `participación` vivienda a vivienda y después sumase se apartaría del
   resultado: por eso el caso `Prorrateo_Mitad_Al_Alza` usa una participación de cinco decimales.
3. **Redondeo al céntimo más próximo, mitad al alza** (ADR 003 §3.d.1: la AEAT «redondea una sola vez
   al céntimo más próximo (mitad al alza)» y «No se trunca» salvo el art. 80.2). Los cuatro casos de
   redondeo del fichero están elegidos para que truncar o redondear con mitad al par dé otro importe:
   `100,005 → $100.01` (truncar y mitad al par dan 100,00), `150,045 → $150.05` (dan 150,04) y
   `600,045 → $600.05` (dan 600,04).
4. **Suelo en `$0` y techo en la cuota, en ese orden** (ADR 003 §4.1 y `rounding_notes`: los dos
   apartados prohíben la cuota autonómica negativa). La deducción es una minoración y su importe nunca
   es negativo: `max($0, min(deducción, regional_gross_tax))`. Los casos de cuota `$0.00` prueban el
   suelo y los de `u-0,01` de la cuota prueban que el techo es de céntimo.
5. **`requirements_met` = hecho acreditado.** El art. 5.Veintidós.4 («la deducción solo resultará
   aplicable [...] y quedará sujeta al cumplimiento de los siguientes requisitos») y el art.
   5.Veintitrés.3 configuran los requisitos como condición del derecho, de modo que con `false` la
   deducción es `$0.00` aunque la base sea la máxima. El plazo de un año de vacía, el de dos años de
   obras, el de seis meses para arrendar, la duración de tres años, el valor de 250.000 euros y el
   tercer grado de parentesco **no tienen entrada propia** en la interfaz congelada: viajan en este
   booleano. El único requisito con entrada propia es el precio mensual del art. 5.Veintitrés.3.b)
   (`monthly_rent`), y por eso es el único que se prueba con importe.
6. **`dwellings_leased_in_period` = 0 no da derecho.** El art. 5.Veintidós.1 ancla la deducción «al
   periodo impositivo en que se constituya el arrendamiento» y el número 3 la acota «por vivienda»: sin
   ninguna vivienda arrendada en el periodo no hay base que aplicar, y `maximum_deduction_base` vale
   `$0.00`. Los dos casos `Sin_Arrendamiento_*` lo fijan. Es la duda más importante del ticket (ver el
   cierre) porque una lectura literal de la sola escalera 3.000/6.000 devolvería `$450.00`.
7. **El tope de `$9,000.00` no es observable con esta interfaz y se prueba como no observable.** El
   art. 5.Veintidós.2 acota la base a 9.000 euros **por vivienda** para el conjunto de la deducción,
   mientras que el número 3 la acota a 3.000 euros **anuales** por vivienda y el número 5 a 6.000
   euros anuales totales con dos o tres viviendas. Como 3.000 ≤ 9.000 y 6.000 ≤ 9.000, en un cálculo de
   un solo ejercicio el tope de 9.000 nunca muerde: los tres puntos de frontera (`$8,999.99`, `$9,000.00`
   y `$9,000.01`) tienen que dar **el mismo importe** que el tope anual, y eso es lo que afirman los
   cuatro casos `Umbral_9000_*`. El arrastre de los números 3, 5 y 7 a ejercicios siguientes es del
   llamador (ADR 003 §4.2) y el módulo no guarda historial.
8. **Sin cadena de excepciones dentro de los dos `scope`.** Ninguno de los dos apartados hace
   prevalecer un supuesto sobre otro: los requisitos son copulativos y, si falla uno, el importe cae a
   `$0.00`. Las prelaciones del texto son de otra naturaleza y no son `label`/`exception` de este
   módulo: la incompatibilidad entre deducciones la resuelve el contribuyente en la declaración
   (ADR 004 §2) y el suelo de cuota es una regla de cálculo (ADR 003 §4.1). La prueba de que el modelo
   no se inventa una cadena es que cada requisito falla **en solitario**.
9. **Sin escala autonómica en este ticket.** Los dos apartados son «porcentaje × base acotada» y «500
   euros prorrateados»: no hay tramos ni columna «Cuota íntegra» del cuadro del BOE que contrastar. La
   regla del límite que pertenece al tramo inferior (ADR 003 §1.2) se aplicaría al art. 4 y a su tabla,
   que es del ticket `W2-GA-01`, y aquí no tiene ningún umbral al que aplicarse. `regional_gross_tax`
   entra como dato ya calculado.
10. **`zero_divisor`.** El ticket lo declara con `zero_divisor_fields` vacío y el módulo no divide,
    pero los tres factores que pueden anular el resultado son un importe y un reparto: se prueban a
    cero `works_deduction_base` (`$0.00`), `regional_gross_tax` (`$0.00`), `ownership_share` (`0.0`),
    `vacant_dwellings_leased` (`0`) y `dwellings_leased_in_period` (`0`). Ninguno de los ceros puede
    producir una excepción ni un importe distinto de `$0.00`.
11. **`boundary_dates` no es expresable con esta interfaz.** La `catala-metadata` congelada no declara
    **ninguna** entrada de tipo `date`: los cuatro plazos del art. 5.Veintidós.4.a) a c) y 6 y del art.
    5.Veintitrés.3.a) y 4 (un año de vacía, dos años de obras, seis meses para arrendar, tres años de
    duración) entran ya resueltos en `requirements_met`. Los dos casos `Fechas_Resueltas_*` documentan
    el contrato con la frontera que el `check_boundaries` busca (vacía desde el 29 de febrero de 2024,
    arrendada el 31 de agosto de 2024, dentro de los seis meses): el módulo **no** puede rederivar el
    plazo y su importe es el de la aritmética, no el de la fecha. Queda como duda en el cierre, porque
    la clase está declarada y el fichero no puede darle evidencia literal.
12. **Sin `negative_money`.** El ticket no declara esa clase, y las seis entradas son cantidades
    satisfechas, un precio de alquiler, una cuota y dos contadores: un importe negativo sería un dato
    fuera de dominio (ADR 003 §4.4), no un supuesto regulado. Por eso este fichero no contiene ningún
    literal negativo.
13. **Importes elegidos para que la aritmética sea legible al céntimo.** Como `0,15 = 3/20`, una base
    múltiplo de `$0.20` da un producto exacto con dos decimales; las bases que no lo son se marcan
    expresamente como casos de redondeo.

## 3. Aritmética a mano

| Apartado | Fórmula | Topes |
| :--- | :--- | ---: |
| 5.Veintidós | `min(0,15 × min(base, tope de base), cuota)` | `$3,000.00` / `$6,000.00` de base, `$0.00` de suelo |
| 5.Veintitrés | `min(500 × viviendas × participación, cuota)` | `$700.00` de alquiler, `$0.00` de suelo |

### 3.1 Base máxima anual de `$3,000.00` (una vivienda)

| Punto | `works_deduction_base` | Base computable | Producto | Importe |
| :--- | ---: | ---: | ---: | ---: |
| u − 0,01 | `$2,999.99` | 2.999,99 | 449,9985 → 450,00 | `$450.00` |
| u − 0,01 exacto | `$2,999.80` | 2.999,80 | 449,97 | `$449.97` |
| u | `$3,000.00` | 3.000,00 | 450,00 | `$450.00` |
| u + 0,01 | `$3,000.01` | 3.000,00 | 450,00 | `$450.00` |
| u + 0,01 exacto | `$3,000.20` | 3.000,00 | 450,00 (sin tope, 450,03) | `$450.00` |
| tope mordiendo | `$20,000.00` | 3.000,00 | 450,00 | `$450.00` |

La fila `$2,999.99` documenta que el céntimo de base que falta no se recupera por redondeo del tope, y
la fila `$3,000.20` documenta que el primer céntimo de base que el tope recorta es el que hace que el
producto bruto pase de 450,00.

### 3.2 Base máxima anual de `$6,000.00` (dos o tres viviendas)

| Punto | `works_deduction_base` | Viviendas | Base computable | Producto | Importe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| u − 0,01 | `$5,999.99` | 2 | 5.999,99 | 899,9985 → 900,00 | `$900.00` |
| u − 0,01 exacto | `$5,999.80` | 2 | 5.999,80 | 899,97 | `$899.97` |
| u | `$6,000.00` | 2 | 6.000,00 | 900,00 | `$900.00` |
| u + 0,01 | `$6,000.01` | 2 | 6.000,00 | 900,00 | `$900.00` |
| u | `$6,000.00` | 3 | 6.000,00 | 900,00 | `$900.00` |
| base media | `$4,000.00` | 3 | 4.000,00 | 600,00 | `$600.00` |

### 3.3 La escalera 3.000 / 6.000 con la misma base

| Viviendas | Base | Base computable | Producto | Importe |
| ---: | ---: | ---: | ---: | ---: |
| 1 | `$3,000.20` | 3.000,00 | 450,00 | `$450.00` |
| 2 | `$3,000.20` | 3.000,20 | 450,03 | `$450.03` |
| 3 | `$3,000.20` | 3.000,20 | 450,03 | `$450.03` |

Es la tabla que separa las dos lecturas del apartado 5: si la ampliación a 6.000 no existiera, las
filas de 2 y 3 viviendas darían `$450.00`, un céntimo por cada 0,03 de exceso que la ley sí permite
deducir.

### 3.4 Tope de `$9,000.00` (no observable en un solo ejercicio)

| Punto | `works_deduction_base` | Viviendas | Base computable | Importe |
| :--- | ---: | ---: | ---: | ---: |
| u − 0,01 | `$8,999.99` | 2 | 6.000,00 | `$900.00` |
| u | `$9,000.00` | 2 | 6.000,00 | `$900.00` |
| u + 0,01 | `$9,000.01` | 2 | 6.000,00 | `$900.00` |
| u, una vivienda | `$9,000.00` | 1 | 3.000,00 | `$450.00` |

### 3.5 Suelo en `$0` y tope en la cuota (art. 5.Veintidós.1 y 7)

| Deducción antes de la cuota | `regional_gross_tax` | Importe |
| ---: | ---: | ---: |
| 450,00 | `$449.99` | `$449.99` |
| 450,00 | `$450.00` | `$450.00` |
| 450,00 | `$450.01` | `$450.00` |
| 450,00 | `$0.00` | `$0.00` |
| 900,00 (tres viviendas) | `$200.00` | `$200.00` |

### 3.6 Redondeo único, mitad al alza

| Base | Viviendas | Producto exacto | Importe | Truncar / mitad al par |
| ---: | ---: | ---: | ---: | ---: |
| `$666.70` | 1 | 0,15 × 666,70 = 100,005 | `$100.01` | `$100.00` |
| `$1,000.30` | 1 | 0,15 × 1.000,30 = 150,045 | `$150.05` | `$150.04` |
| `$4,000.30` | 2 | 0,15 × 4.000,30 = 600,045 | `$600.05` | `$600.04` |
| `$2,000.13` | 1 | 0,15 × 2.000,13 = 300,0195 | `$300.02` | `$300.01` |

### 3.7 Sin arrendamiento en el periodo y base cero

| Caso | Entrada | Importe |
| :--- | :--- | ---: |
| ninguna vivienda arrendada | base `$3,000.00`, 0 viviendas | `$0.00` |
| base cero | base `$0.00`, 1 vivienda | `$0.00` |
| base de un céntimo | base `$0.01`, 1 vivienda | `$0.00` |

La base de un céntimo da `0,0015`, que redondeado al céntimo es `$0.00`: no hay importe mínimo de
deducción en el texto.

### 3.8 Art. 5.Veintitrés — 500 euros por vivienda

| Viviendas | Participación | Alquiler | Producto | Importe |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1.0 | `$700.00` | 500,00 | `$500.00` |
| 2 | 1.0 | `$700.00` | 1.000,00 | `$1,000.00` |
| 3 | 1.0 | `$650.00` | 1.500,00 | `$1,500.00` |

### 3.9 Frontera de `$700.00` del precio mensual (art. 5.Veintitrés.3.b)

| Punto | `monthly_rent` | Importe |
| :--- | ---: | ---: |
| u − 0,01 | `$699.99` | `$500.00` |
| u | `$700.00` | `$500.00` |
| u + 0,01 | `$700.01` | `$0.00` |

«No supere los 700 euros» es `<=` (ADR 003 §1.1): el valor exacto queda dentro, y el primer céntimo
que excluye la deducción es `$700.01`, con la cuota intacta.

### 3.10 Prorrateo del art. 5.Veintitrés.2

| Viviendas | Participación | Producto | Importe |
| ---: | ---: | ---: | ---: |
| 1 | 0.5 | 250,00 | `$250.00` |
| 1 | 0.25 | 125,00 | `$125.00` |
| 1 | 0.3 | 150,00 | `$150.00` |
| 1 | 0.45 | 225,00 | `$225.00` |
| 1 | 0.10 | 50,00 | `$50.00` |
| 3 | 0.16687 | 1.500,00 × 0,16687 = 250,305 | `$250.31` |

La última fila es la que separa el producto único del producto por vivienda redondeado dos veces
(500 × 0,16687 = 83,435 → `$83.44` × 3 = `$250.32`) y la del truncamiento (`$250.30`).

### 3.11 Suelo en `$0` y tope en la cuota (art. 5.Veintitrés.5)

| Deducción antes de la cuota | `regional_gross_tax` | Importe |
| ---: | ---: | ---: |
| 1.000,00 | `$999.99` | `$999.99` |
| 1.000,00 | `$1,000.00` | `$1,000.00` |
| 1.000,00 | `$1,000.01` | `$1,000.00` |
| 750,00 (tres viviendas al 50 %) | `$700.00` | `$700.00` |
| 500,00 | `$0.00` | `$0.00` |

### 3.12 Ceros que anulan el producto

| Caso | Entrada | Importe |
| :--- | :--- | ---: |
| participación cero | 1 vivienda, participación `0.0` | `$0.00` |
| ninguna vivienda arrendada | 0 viviendas, participación `1.0` | `$0.00` |
| ni viviendas ni participación | 0 viviendas, participación `0.0` | `$0.00` |

## 4. GaliciaEmptyDwellingRefurbishmentDeduction (art. 5.Veintidós)

61 casos: 35 sobre el art. 5.Veintidós y 26 sobre el art. 5.Veintitrés.

### 4.1 Base máxima anual de `$3,000.00` con una vivienda

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_3000_Justo_Debajo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_3000_Justo_Debajo:
  # u - 0,01: 2.999,99 x 0,15 = 449,9985, que al céntimo más próximo es 450,00. El céntimo
  # de base que falta no lo recupera el redondeo del tope.
  definition result.works_deduction_base equals $2,999.99
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_3000_Justo_Debajo_Exacto:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_3000_Justo_Debajo_Exacto:
  # u - 0,01 sin redondeo de por medio: 2.999,80 x 0,15 = 449,97 exactos. Es el primer
  # importe por debajo del tope que se distingue al céntimo.
  definition result.works_deduction_base equals $2,999.80
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $449.97
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_3000_Exacto:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_3000_Exacto:
  # u: 3.000,00 x 0,15 = 450,00 exactos. En el tope la base es la de la ley, no un céntimo
  # menos: el límite pertenece al tramo que lo alcanza (ADR 003 §1.2) y el tope solo recorta
  # por encima del valor exacto.
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_3000_Justo_Encima:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_3000_Justo_Encima:
  # u + 0,01: 3.000,01 se acota a 3.000,00 antes de multiplicar, así que el importe no se
  # mueve. Sin acotar, el producto sería 450,0015 y también daría 450,00: la diferencia se ve
  # en el caso siguiente.
  definition result.works_deduction_base equals $3,000.01
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_3000_Justo_Encima_Exacto:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_3000_Justo_Encima_Exacto:
  # u + 0,01 exacto: 3.000,20 x 0,15 = 450,03 sin tope; con el tope de 3.000,00 son 450,00.
  # Es el primer céntimo de base que el tope recorta de verdad.
  definition result.works_deduction_base equals $3,000.20
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_3000_Tope_Mordiendo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_3000_Tope_Mordiendo:
  # Tope mordiendo con holgura: 20.000,00 se acota a 3.000,00 y el 15 % es 450,00. Es el
  # máximo que la norma permite con una sola vivienda.
  definition result.works_deduction_base equals $20,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

### 4.2 Base máxima anual de `$6,000.00` con dos o tres viviendas

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_6000_Justo_Debajo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_6000_Justo_Debajo:
  # u - 0,01 con dos viviendas: 5.999,99 x 0,15 = 899,9985, que al céntimo más próximo es
  # 900,00. El tope de 6.000,00 no llega a morder y el importe ya es el máximo.
  definition result.works_deduction_base equals $5,999.99
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_6000_Justo_Debajo_Exacto:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_6000_Justo_Debajo_Exacto:
  # u - 0,01 sin redondeo: 5.999,80 x 0,15 = 899,97 exactos. Un céntimo por debajo del
  # máximo con dos viviendas.
  definition result.works_deduction_base equals $5,999.80
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $899.97
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_6000_Exacto:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_6000_Exacto:
  # u con dos viviendas: 6.000,00 x 0,15 = 900,00 exactos, que es el doble del máximo de una
  # sola vivienda. Es el importe que el art. 5.Veintidós.5 añade al apartado 3.
  definition result.works_deduction_base equals $6,000.00
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_6000_Justo_Encima:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_6000_Justo_Encima:
  # u + 0,01 con dos viviendas: 6.000,01 se acota a 6.000,00. El tope es de base, no de
  # cuota, y con dos o tres viviendas la base máxima total anual es 6.000,00 (art. 5.5).
  definition result.works_deduction_base equals $6,000.01
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_6000_Media_Base_Tres_Viviendas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_6000_Media_Base_Tres_Viviendas:
  # Tres viviendas con 4.000,00 de base: 4.000,00 x 0,15 = 600,00 exactos. Con tres viviendas
  # el tope sigue siendo 6.000,00 en total (no 3.000,00 por vivienda): 9.000,00 x 0,15 habría
  # dado 1.350,00, que ninguna lectura permite.
  definition result.works_deduction_base equals $4,000.00
  definition result.dwellings_leased_in_period equals 3
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Tres_Viviendas_Exacto:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Tres_Viviendas_Exacto:
  # u con tres viviendas: 6.000,00 x 0,15 = 900,00. La ampliación a 6.000,00 cubre las dos y
  # las tres viviendas, y no se acumula una tercera vez.
  definition result.works_deduction_base equals $6,000.00
  definition result.dwellings_leased_in_period equals 3
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $900.00
```

### 4.3 La escalera 3.000 / 6.000 con la misma base

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Una_Vivienda_Sin_Ampliacion:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Una_Vivienda_Sin_Ampliacion:
  # La misma base que los dos casos siguientes con una sola vivienda: 3.000,20 se acota a
  # 3.000,00 y el importe es 450,00.
  definition result.works_deduction_base equals $3,000.20
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Dos_Viviendas_Con_Ampliacion:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Dos_Viviendas_Con_Ampliacion:
  # Dos viviendas con 3.000,20: la base no se acota (el tope es 6.000,00) y 3.000,20 x 0,15
  # = 450,03. Si la ampliación del art. 5.5 no existiera, daría 450,00.
  definition result.works_deduction_base equals $3,000.20
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.03
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Tres_Viviendas_Con_Ampliacion:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Tres_Viviendas_Con_Ampliacion:
  # Tres viviendas con la misma base: 450,03, idéntico a dos viviendas. El apartado 5 eleva
  # el tope «para dos o para las tres viviendas» al mismo importe.
  definition result.works_deduction_base equals $3,000.20
  definition result.dwellings_leased_in_period equals 3
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.03
```

### 4.4 Tope de `$9,000.00`: los tres puntos dan el mismo importe

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_9000_Justo_Debajo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_9000_Justo_Debajo:
  # u - 0,01 del tope de 9.000,00: 8.999,99 se acota a 6.000,00 por el tope anual del
  # apartado 5, así que el importe es 900,00. El tope de 9.000,00 no puede morder en un solo
  # ejercicio porque 6.000,00 < 9.000,00.
  definition result.works_deduction_base equals $8,999.99
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_9000_Exacto:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_9000_Exacto:
  # u del tope de 9.000,00: 9.000,00 x 0,15 serían 1.350,00 si el tope de base fuera ese,
  # pero el tope anual de 6.000,00 manda antes y el importe es 900,00.
  definition result.works_deduction_base equals $9,000.00
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_9000_Justo_Encima:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_9000_Justo_Encima:
  # u + 0,01 del tope de 9.000,00: 900,00 otra vez. Los tres puntos del umbral dan el mismo
  # importe, y ese es exactamente el aserto: el tope de 9.000,00 es acumulado por vivienda a
  # lo largo de los ejercicios, no anual.
  definition result.works_deduction_base equals $9,000.01
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Umbral_9000_Una_Vivienda:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Umbral_9000_Una_Vivienda:
  # El mismo importe de base con una sola vivienda: 9.000,00 se acota a 3.000,00 y da 450,00.
  # El tope de 9.000,00 tampoco aquí es el que muerde.
  definition result.works_deduction_base equals $9,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

### 4.5 Sin arrendamiento en el periodo y base cero

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Sin_Arrendamiento_en_el_Periodo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Sin_Arrendamiento_en_el_Periodo:
  # Ninguna vivienda arrendada en el periodo: el art. 5.Veintidós.1 ancla la deducción «al
  # periodo impositivo en que se constituya el arrendamiento» y el 3 la acota «por vivienda»,
  # así que la base máxima es 0,00 y no 3.000,00. Un módulo que solo mirase la escalera
  # 3.000/6.000 devolvería 450,00 y estaría concediendo una deducción sin arrendamiento.
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 0
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Base_Cero:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Base_Cero:
  # Base cero con todo lo demás cumplido: 0,00 x 0,15 = 0,00.
  definition result.works_deduction_base equals $0.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Base_Un_Centimo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Base_Un_Centimo:
  # Base de un céntimo: 0,01 x 0,15 = 0,0015, que al céntimo más próximo es 0,00. El texto
  # no fija ninguna deducción mínima.
  definition result.works_deduction_base equals $0.01
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $0.00
```

### 4.6 Suelo en `$0` y tope en la cuota (art. 5.Veintidós.1 y 7)

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Cuota_Cero:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Cuota_Cero:
  # Cuota íntegra autonómica cero: la deducción de 450,00 deja la cuota negativa, y el art.
  # 5.Veintidós.1 prohíbe ese resultado. La salida se acota en 0,00, no en 450,00 ni en -450,00.
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $0.00
  assertion result.empty_dwelling_refurbishment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Cuota_Justo_Debajo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Cuota_Justo_Debajo:
  # u - 0,01 de la cuota: la deducción de 450,00 se limita a 449,99. El techo es de céntimo.
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $449.99
  assertion result.empty_dwelling_refurbishment_deduction = $449.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Cuota_Exacta:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Cuota_Exacta:
  # u de la cuota: 450,00 de deducción con 450,00 de cuota deja la cuota en cero, que el texto
  # permite («no podrá dar como resultado una cuota autonómica negativa»).
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $450.00
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Cuota_Justo_Encima:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Cuota_Justo_Encima:
  # u + 0,01 de la cuota: sobra un céntimo de cuota y la deducción vuelve a ser su importe
  # íntegro, 450,00.
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $450.01
  assertion result.empty_dwelling_refurbishment_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Cuota_Menor_Tres_Viviendas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Cuota_Menor_Tres_Viviendas:
  # 900,00 de deducción con 200,00 de cuota: el suelo y el techo se aplican después de
  # calcular la deducción, no antes sobre la base.
  definition result.works_deduction_base equals $6,000.00
  definition result.dwellings_leased_in_period equals 3
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $200.00
  assertion result.empty_dwelling_refurbishment_deduction = $200.00
```

### 4.7 Requisitos del art. 5.Veintidós.4

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Requisitos_No_Cumplidos:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Requisitos_No_Cumplidos:
  # Base máxima con una vivienda y cuota sobrada, pero sin acreditar los requisitos del art.
  # 5.Veintidós.4: la deducción es 0,00 aunque el cálculo dé 450,00.
  definition result.works_deduction_base equals $3,000.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals false
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Requisitos_No_Cumplidos_Tres_Viviendas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Requisitos_No_Cumplidos_Tres_Viviendas:
  # Lo mismo con tres viviendas y la base máxima del apartado 5: 0,00. El requisito no es un
  # factor de la base, es una condición del derecho.
  definition result.works_deduction_base equals $6,000.00
  definition result.dwellings_leased_in_period equals 3
  definition result.requirements_met equals false
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $0.00
```

### 4.8 Redondeo único, mitad al alza

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Redondeo_Mitad_Al_Alza_Cien:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Redondeo_Mitad_Al_Alza_Cien:
  # Mitad exacta: 666,70 x 0,15 = 100,005, que se redondea al alza a 100,01 (ADR 003 §3.d.1).
  # Truncar o redondear con mitad al par darían 100,00.
  definition result.works_deduction_base equals $666.70
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $100.01
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Redondeo_Mitad_Al_Alza_Ciento_Cincuenta:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Redondeo_Mitad_Al_Alza_Ciento_Cincuenta:
  # Otra mitad exacta: 1.000,30 x 0,15 = 150,045 -> 150,05. Truncar y mitad al par dan 150,04.
  definition result.works_deduction_base equals $1,000.30
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $150.05
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Redondeo_Mitad_Al_Alza_Seiscientos:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Redondeo_Mitad_Al_Alza_Seiscientos:
  # Mitad exacta por encima de la base de una vivienda: 4.000,30 x 0,15 = 600,045 -> 600,05.
  # Prueba que el redondeo se hace una sola vez sobre la base acotada, no sobre la base bruta.
  definition result.works_deduction_base equals $4,000.30
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $600.05
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Redondeo_Sin_Mitad:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Redondeo_Sin_Mitad:
  # Redondeo que no es mitad: 2.000,13 x 0,15 = 300,0195 -> 300,02. Truncar daría 300,01.
  definition result.works_deduction_base equals $2,000.13
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $300.02
```

### 4.9 Fronteras que no tienen entrada propia en la interfaz

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Valor_Inmueble_Exacto_250000:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Valor_Inmueble_Exacto_250000:
  # El valor de referencia del inmueble es exactamente 250.000,00, el límite del art.
  # 5.Veintidós.4.d): el requisito se cumple y no altera el cálculo. La interfaz no recibe el
  # valor del inmueble, así que esta frontera solo puede viajar en requirements_met.
  definition result.works_deduction_base equals $4,500.00
  definition result.dwellings_leased_in_period equals 2
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $675.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Fechas_Resueltas_Vacio_29_Febrero:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingRefurbishmentDeduction
scope Test_Oracle_Galicia_W2GA12_Fechas_Resueltas_Vacio_29_Febrero:
  # Vacía desde el 29 de febrero de 2024 y arrendada el 31 de agosto de 2024, dentro de los
  # seis meses del art. 5.Veintidós.4.c): el plazo entra ya resuelto en requirements_met y la
  # aritmética es 1.500,00 x 0,15 = 225,00. No hay ninguna entrada de tipo date en el scope,
  # así que el módulo no puede rederivar el plazo.
  definition result.works_deduction_base equals $1,500.00
  definition result.dwellings_leased_in_period equals 1
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_refurbishment_deduction = $225.00
```

## 5. GaliciaEmptyDwellingLeaseDeduction (art. 5.Veintitrés)

### 5.1 500 euros por cada vivienda (art. 5.Veintitrés.1)

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Una_Vivienda_Entera:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Una_Vivienda_Entera:
  # 500 euros por una vivienda al 100 %: 500 x 1 x 1,0 = 500,00 exactos.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Dos_Viviendas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Dos_Viviendas:
  # Dos viviendas al 100 %: 500 x 2 x 1,0 = 1.000,00. El art. 5.Veintitrés.1 dice «por cada
  # uno de los bienes inmuebles»: no hay tope de 500 euros por declaración.
  definition result.vacant_dwellings_leased equals 2
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Tres_Viviendas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Tres_Viviendas:
  # Tres viviendas al 100 % con un alquiler de 650,00: 500 x 3 = 1.500,00. El máximo de tres
  # viviendas del art. 5.Veintitrés.3.d) es un requisito del titular, no un tope de importe.
  definition result.vacant_dwellings_leased equals 3
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $650.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $1,500.00
```

### 5.2 Frontera de `$700.00` del precio mensual (art. 5.Veintitrés.3.b)

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Alquiler_Justo_Debajo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Alquiler_Justo_Debajo:
  # u - 0,01 del precio mensual: 699,99 no supera los 700 euros, la deducción se aplica
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $699.99
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Alquiler_Exacto:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Alquiler_Exacto:
  # u del precio: 700,00 exactos. «No supere los 700 euros» es <= (ADR 003 §1.1): el valor
  # exacto queda dentro y la deducción es 500,00.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Alquiler_Justo_Encima:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Alquiler_Justo_Encima:
  # u + 0,01 del precio: 700,01 supera el límite del art. 5.Veintitrés.3.b) y la deducción es
  # 0,00 aunque el contribuyente cumpla todo lo demás y la cuota sea sobrada.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.01
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Alquiler_Exacto_Cuota_Baja:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Alquiler_Exacto_Cuota_Baja:
  # Precio en el límite exacto y cuota de 300,00: la deducción entra y el techo de cuota la
  # deja en 300,00. Separa «precio fuera de límite» de «cuota insuficiente», que dan 0,00 los dos.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $300.00
  assertion result.empty_dwelling_lease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Alquiler_Justo_Encima_Cuota_Alta:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Alquiler_Justo_Encima_Cuota_Alta:
  # Precio un céntimo por encima del límite con un millón de cuota: 0,00. La exclusión no
  # depende de la cuota.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.01
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $10,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

### 5.3 Prorrateo del art. 5.Veintitrés.2

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Prorrateo_Mitad:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Prorrateo_Mitad:
  # Art. 5.Veintitrés.2: 500 x 1 x 0,5 = 250,00.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 0.5
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Prorrateo_Cuarto:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Prorrateo_Cuarto:
  # Un cuarto de la propiedad: 500 x 0,25 = 125,00.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 0.25
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $125.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Prorrateo_Tres_Decimos:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Prorrateo_Tres_Decimos:
  # Tres décimos: 500 x 0,3 = 150,00 exactos.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 0.3
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Prorrateo_Cuarenta_y_Cinco_Centesimas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Prorrateo_Cuarenta_y_Cinco_Centesimas:
  # Cuarenta y cinco centésimas: 500 x 0,45 = 225,00 exactos.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 0.45
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Prorrateo_Diez_Centesimas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Prorrateo_Diez_Centesimas:
  # Un 10 % de la propiedad: 500 x 0,10 = 50,00. Es el coeficiente real de una comunidad de
  # propietarios de diez vecinos.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 0.10
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Prorrateo_Mitad_Al_Alza:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Prorrateo_Mitad_Al_Alza:
  # Producto único con tres viviendas y una participación de cinco decimales: 1.500,00 x
  # 0,16687 = 250,305, que al céntimo más próximo es 250,31. Redondear vivienda a vivienda
  # (500 x 0,16687 = 83,435 -> 83,44, x 3) daría 250,32 y truncar daría 250,30.
  definition result.vacant_dwellings_leased equals 3
  definition result.ownership_share equals 0.16687
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $250.31
```

### 5.4 Ceros que anulan el producto

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Cuota_Participacion_Cero:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Cuota_Participacion_Cero:
  # Participación cero: 500 x 1 x 0,0 = 0,00, sin excepción ni división por cero.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 0.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Cuota_Cero:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Cuota_Cero:
  # Cuota íntegra autonómica cero con una deducción de 500,00: el art. 5.Veintitrés.5 impide
  # la cuota negativa y la salida es 0,00.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $0.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Sin_Vivienda_Arrendada:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Sin_Vivienda_Arrendada:
  # Ninguna vivienda puesta en arrendamiento: 500 x 0 = 0,00.
  definition result.vacant_dwellings_leased equals 0
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Sin_Vivienda_Cuota_Participacion_Cero:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Sin_Vivienda_Cuota_Participacion_Cero:
  # Los dos factores a cero a la vez: 0,00. Ni un cero como divisor produce excepción.
  definition result.vacant_dwellings_leased equals 0
  definition result.ownership_share equals 0.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

### 5.5 Suelo en `$0` y tope en la cuota (art. 5.Veintitrés.5)

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Cuota_Justo_Debajo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Cuota_Justo_Debajo:
  # u - 0,01 de la cuota: 1.000,00 de deducción con 999,99 de cuota da 999,99; el techo es de
  # céntimo.
  definition result.vacant_dwellings_leased equals 2
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $999.99
  assertion result.empty_dwelling_lease_deduction = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Cuota_Exacta:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Cuota_Exacta:
  # u de la cuota: 1.000,00 con 1.000,00. Deja la cuota autonómica en cero, que el apartado 5
  # permite expresamente.
  definition result.vacant_dwellings_leased equals 2
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Cuota_Justo_Encima:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Cuota_Justo_Encima:
  # u + 0,01 de la cuota: la deducción vuelve a su importe íntegro de 1.000,00.
  definition result.vacant_dwellings_leased equals 2
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.01
  assertion result.empty_dwelling_lease_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Cuota_Menor_Prorrateo:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Cuota_Menor_Prorrateo:
  # Tres viviendas al 50 % son 750,00 y la cuota es 700,00: el techo se aplica sobre la
  # deducción ya prorrateada, no sobre los 1.500,00 brutos.
  definition result.vacant_dwellings_leased equals 3
  definition result.ownership_share equals 0.5
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $700.00
  assertion result.empty_dwelling_lease_deduction = $700.00
```

### 5.6 Requisitos del art. 5.Veintitrés.3

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Requisitos_No_Cumplidos:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Requisitos_No_Cumplidos:
  # Sin acreditar los requisitos del art. 5.Veintitrés.3: 0,00 aunque el producto dé 500,00.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals false
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Requisitos_No_Cumplidos_Tres_Viviendas:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Requisitos_No_Cumplidos_Tres_Viviendas:
  # Lo mismo con tres viviendas y 1.500,00 de producto: 0,00.
  definition result.vacant_dwellings_leased equals 3
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $650.00
  definition result.requirements_met equals false
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Cuatro_Viviendas_Requisitos_No_Cumplidos:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Cuatro_Viviendas_Requisitos_No_Cumplidos:
  # Cuatro viviendas: el art. 5.Veintitrés.3.d) exige un máximo de tres, así que con cuatro el
  # requisito no puede estar acreditado y la deducción es 0,00. El caso documenta que cuatro
  # viviendas es un dato fuera de dominio del scope y que su único resultado defendible es 0,00.
  definition result.vacant_dwellings_leased equals 4
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $650.00
  definition result.requirements_met equals false
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $0.00
```

### 5.7 Frontera de fechas resuelta por el llamador

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA12_Lease_Fechas_Resueltas_Vacio_29_Febrero:
  output result scope Galicia_empty_dwelling_deductions.GaliciaEmptyDwellingLeaseDeduction
scope Test_Oracle_Galicia_W2GA12_Lease_Fechas_Resueltas_Vacio_29_Febrero:
  # Vacía desde el 29 de febrero de 2024 y contrato formalizado el 31 de agosto de 2024: el
  # plazo del art. 5.Veintitrés.3.a) entra resuelto en requirements_met y la aritmética es
  # 500 x 1 x 1,0 = 500,00. No hay entrada de tipo date en el scope.
  definition result.vacant_dwellings_leased equals 1
  definition result.ownership_share equals 1.0
  definition result.monthly_rent equals $700.00
  definition result.requirements_met equals true
  definition result.regional_gross_tax equals $1,000.00
  assertion result.empty_dwelling_lease_deduction = $500.00
```

## 6. Lo que este fichero no puede probar

1. **El valor de 250.000 euros del art. 5.Veintidós.4.d), el año de vacía, los dos años de
   obras, los seis meses para arrendar, los tres años de duración y el tercer grado de
   parentesco** no tienen entrada en la `catala-metadata` congelada: entran en
   `requirements_met` y el fichero solo puede probar el conmutador, no el umbral (casos 4.7,
   5.6, 4.9 y 5.7).
2. **El arrastre de las cantidades no deducidas** de los arts. 5.Veintidós.3, 5 y 7 y
   5.Veintitrés.5 es del llamador (ADR 003 §4.2): el módulo no guarda historial y aquí solo
   se prueba el importe del ejercicio en que nace el derecho.
3. **La agregación en tributación conjunta** de los 3.000,00 euros del art. 5.Veintidós.3
   («tanto en tributación individual como en tributación conjunta») es un solo límite para la
   unidad familiar: el scope no tiene `filing_mode` y modela un sujeto pasivo.
4. **La incompatibilidad entre deducciones autonómicas** no se prueba porque no existe en
   estos dos apartados: la resuelve el contribuyente en la declaración (ADR 004 §2).

