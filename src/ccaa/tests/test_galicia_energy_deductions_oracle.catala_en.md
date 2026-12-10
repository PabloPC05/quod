> Using Galicia_energy_deductions

# Tests (Oracle) — W2-GA-10 Deducción por climatización con energías renovables (art. 5.Trece) y por obras de mejora de eficiencia energética (art. 5.Dieciocho)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde el Manual práctico de Renta 2025 de la AEAT, con la aritmética escrita al lado de
cada caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo
del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo o la especificación están mal,
y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), artículo 5, apartados **Trece** (líneas 489-515) y
**Dieciocho** (líneas 563-593). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/galicia.json`, con huella
`2473a371ea80184518959e41ea9468955a6d67fc1c0ab3d80dcef78f6665b22b`.

## 0. Texto de los dos apartados (cita literal)

**Trece. Deducción por inversión en instalaciones de climatización y/o agua caliente sanitaria que
empleen energías renovables en la vivienda habitual y destinadas exclusivamente al autoconsumo.**

- Número 1, párrafo primero: «Los contribuyentes podrán deducir en la cuota íntegra autonómica el 5 %
  de las cantidades satisfechas en el ejercicio por la instalación en la vivienda habitual de
  sistemas de climatización y/o agua caliente sanitaria en las edificaciones que empleen fuentes de
  energía renovables, y con un límite de 280 euros por sujeto pasivo».
- Número 1, párrafo tercero: «En caso de edificios de viviendas en régimen de propiedad horizontal que
  sean de nueva construcción o en los que se proceda a la sustitución de los equipos de generación
  térmica por otros que empleen energías renovables, esta deducción podrá aplicarla cada uno de los
  propietarios individualmente en el porcentaje que le corresponda en la comunidad de propietarios».
- Número 2: «La base de esta deducción estará constituida por las cantidades efectivamente
  satisfechas en la totalidad de la instalación, esto es, sistema de generación, sistema de emisión
  térmica y sistema de captación [...] En ningún caso darán derecho a practicar esta deducción las
  cantidades satisfechas mediante entregas de dinero de curso legal».
- Número 3: «Solo se podrá practicar la deducción si se cumplen los siguientes requisitos: a) La
  instalación debe estar debidamente registrada por el instalador, que debe estar habilitado para el
  efecto, en la Oficina Virtual de Industria (OVI) [...] b) Posteriormente, y siempre antes de que
  expire el plazo para presentar la autoliquidación correspondiente al período impositivo en el que
  se sufragó la instalación, será necesario aportar a través de la OVI la siguiente documentación
  [...]».
- Número 4: «Para poder practicarse esta deducción debe constar en la declaración tributaria del
  sujeto pasivo la referencia al código de la instalación proporcionado por la OVI en el certificado
  de registro de la instalación».

**Dieciocho. Deducción en la cuota íntegra autonómica por obras de mejora de eficiencia energética en
edificios de viviendas o en viviendas unifamiliares.**

- Número 1: «Los contribuyentes podrán deducir de la cuota íntegra autonómica en el ejercicio en que
  se finalice la obra de mejora de eficiencia energética de los inmuebles de uso residencial vivienda:
  a) El 15 % de las cantidades totales invertidas. La base de la deducción tendrá como límite 9.000 €
  por sujeto pasivo. b) El coste de los honorarios para la obtención del certificado que justifique el
  salto de letra en la calificación energética del inmueble, así como las tasas relacionadas con su
  inscripción en el Registro de Certificados de Eficiencia Energética de Edificios de la Comunidad
  Autónoma de Galicia, con un límite único de 150 € que será prorrateado en función del porcentaje de
  titularidad de la vivienda».
- Párrafo segundo, letra b): serán obras de mejora las que «tengan por objeto principal subir una
  letra en la escala de calificación energética de emisiones de CO2 y en la escala de consumo de
  energía primaria no renovable».
- Números 3 y 4: presentación telemática del certificado inscrito, del informe del técnico
  competente, de las facturas y de los justificantes de pago, y «deberá constar en la declaración
  tributaria del sujeto pasivo el número de inscripción del certificado de eficiencia energética tras
  la reforma».
- Número 5: «La deducción prevista en este número es incompatible con la prevista por inversión en
  instalaciones de climatización y/o agua caliente sanitaria que empleen energías renovables en la
  vivienda habitual y destinada exclusivamente al autoconsumo».

Contraste con el Manual práctico de Renta 2025 de la AEAT (`AGENTS.md` §4.2), que es la fuente
autorizada para los topes y los porcentajes:

- Galicia 10.11.15 (art. 5.Trece): «El límite máximo de la deducción es de 280 euros por
  contribuyente»; en tributación conjunta el límite se aplica a cada contribuyente que cumpla los
  requisitos.
- Galicia 10.11.16 (art. 5.Dieciocho): «La base de la deducción será el importe de las cantidades
  efectivamente satisfechas por el contribuyente (con el límite de 9.000 euros por contribuyente),
  sin que pueda exceder del resultado de aplicar el porcentaje de titularidad en el inmueble al
  importe total invertido»; y, para la letra b), «con un límite único por certificado e inscripción de
  150 €. **Tanto este límite como el importe de los honorarios han de prorratearse en función del
  porcentaje de titularidad en la vivienda**».

El Manual confirma, por tanto, los tres topes del backlog (`$280.00`, `$9,000.00`, `$150.00`) y los dos
porcentajes (5 % y 15 %), y desambigua la letra b) en el sentido de que **se prorratean las dos
magnitudes** (honorarios y tope), no solo el tope.

## 1. Convenciones con las que se fijan los valores esperados

1. **Art. 5.Trece.** El 5 % se aplica con un solo producto sobre la base ya prorrateada y con un solo
   redondeo final (ADR 003 §3.c.1 y §3.d.1, y `rounding_notes` del ticket):
   `renewable_climatization_deduction = min(redondeo(0,05 × base × cuota), $280.00)`. El producto se
   arrastra en `decimal`; la conversión a `money` es final.
2. **El tope de `$280.00` es «por sujeto pasivo» y no se prorratea.** El texto lo dice en singular
   («por sujeto pasivo») y el Manual repite «por contribuyente». En propiedad horizontal se prorratea
   la base (la parte de la instalación que satisface el propietario), no el tope. Los casos
   `Trece_Tope_No_Prorrateado` y `Trece_Comunidad_Mitad` lo prueban con las dos lecturas posibles: si
   el tope se prorratease, darían `$28.00` y `$140.00` en lugar de `$280.00`.
3. **Art. 5.Dieciocho.1.a).** `redondeo(0,15 × min(works_deduction_base, $9,000.00))`. El tope de
   `$9,000.00` es de **base**, no de cuota: en el tope exacto la deducción es `0,15 × 9.000,00 =
   1.350,00`, que es el máximo posible.
4. **Art. 5.Dieciocho.1.b).** La deducción es el coste de honorarios y tasas, no un porcentaje de
   él, y el prorrateo por titularidad alcanza a las dos magnitudes (Manual 10.11.16):
   `min(honorarios × cuota, $150.00 × cuota)`. Es la misma cuenta escrita de dos formas; la única
   lectura que se descarta es la de prorratear solo el tope.
5. **Dos magnitudes, dos redondeos finales, una suma.** La ley describe la letra a) y la letra b) como
   dos importes separados y el `rounding_notes` del ticket manda redondear cada uno por su cuenta
   (ADR 003 §3.c.2); la salida es su suma, que con dos importes ya redondeados al céntimo es exacta.
6. **Aislamiento de las dos magnitudes.** La base de la letra a) trae su propio techo legal en el
   Manual («sin que pueda exceder del resultado de aplicar el porcentaje de titularidad al importe
   total invertido») que la `catala-metadata` congelada no puede comprobar, porque `ownership_share`
   está declarada únicamente para la letra b): quien construye `works_deduction_base` es el llamador y
   ya entrega «las cantidades efectivamente satisfechas por el contribuyente». Por eso los casos de la
   letra a) usan cuota `1.0`, los de la letra b) usan base de obras `$0.00`, y ninguna aserción de
   este fichero depende de esa frontera. Queda como duda abierta en el informe del ticket.
7. **Requisitos = hecho acreditado.** `requirements_met` significa «el llamador acredita los
   requisitos documentales del art. 5.Trece.3 y 4 y del art. 5.Dieciocho.3 y 4». La ley los configura
   como condición del derecho («solo se podrá practicar», «para tener derecho deberá presentarse»), de
   modo que con `false` la deducción es `$0.00` aunque la base sea la máxima.
8. **Cadena de excepciones: no hay ninguna dentro de los dos `scope`.** Ninguno de los dos apartados
   hace prevalecer un supuesto sobre otro: los requisitos son copulativos y, si falla uno, el importe
   cae a `$0.00`. La única prelación del texto es la **incompatibilidad del art. 5.Dieciocho.5** con la
   deducción del art. 5.Trece, y el backlog la deja expresamente fuera de los `scope` («el modelo
   calcula las dos y el llamador aplica una sola»): no es un `label`/`exception` de este módulo, y por
   eso aquí no se prueba una exclusión mutua que la ley resuelve en la declaración, no en el cálculo.
   La prueba de que el modelo no se inventa una cadena es que cada requisito falla **en solitario**.
9. **Sin escala autonómica en este ticket.** Los dos apartados son «porcentaje × importe con tope»: no
   hay tramos ni columna «Cuota íntegra» del cuadro del BOE que contrastar. Los tramos del art. 4 y su
   columna de cuota son del ticket `W2-GA-01` (`test_galicia_scale_oracle.catala_en.md`), y la regla
   del límite que pertenece al tramo inferior (ADR 003 §1.2) no tiene aquí ningún umbral al que
   aplicarse.
10. **Sin `negative_money`.** El ticket declara solo la clase `zero_divisor`, y los cuatro importes de
    entrada son cantidades satisfechas, honorarios y tasas: un importe negativo es un dato fuera de
    dominio (ADR 003 §4.4), no un supuesto regulado. Por eso este fichero no contiene ningún literal
    negativo; los ceros sí están, y son los que blindan el multiplicador.
11. **`zero_divisor` con `zero_divisor_fields` vacío.** El módulo no divide, pero `ownership_share` es
    el único factor que puede anular el resultado y el único campo de reparto del que depende el
    importe. Se prueba a `0.0` en los dos `scope`: la deducción es `$0.00` y no hay error de ejecución.
    Se prueban además `0.10` y `0.25`, que son los coeficientes reales de una comunidad de
    propietarios.
12. **Importes elegidos para que la aritmética sea exacta al céntimo.** Como `0,05 = 1/20` y
    `0,15 = 3/20`, una base múltiplo de `$0.20` da un producto exacto con dos decimales; los casos de
    frontera usan esas bases y los de redondeo se marcan expresamente.
13. **Redondeo al céntimo más próximo, mitad al alza** (ADR 003 §3.d.1). Los dos casos de mitad exacta
    del fichero son `1.234,50 × 5 % = 61,725 → $61.73` y `4.444,50 × 15 % = 666,675 → $666.68`.

## 2. Aritmética a mano de los dos apartados

| Apartado | Fórmula | Tope |
| :--- | :--- | ---: |
| 5.Trece | `min(0,05 × base × cuota, tope)` | `$280.00` |
| 5.Dieciocho.1.a) | `0,15 × min(base, tope)` | `$9,000.00` de base |
| 5.Dieciocho.1.b) | `min(honorarios × cuota, tope prorrateado)` | `$150.00 × cuota` |

### 2.1 Tope de `$280.00` (art. 5.Trece, 5 %)

La base que agota el tope con cuota `1.0` es `280 ÷ 0,05 = 5.600,00` €, cantidad en céntimos: el punto
`u` es alcanzable y los tres puntos de frontera existen sin aproximaciones.

| Punto | Base | Producto | Importe |
| :--- | ---: | ---: | ---: |
| u − 0,01 (producto) | `$5,599.80` | 5.599,80 × 5 % = 279,99 | `$279.99` |
| u − 0,01 (base) | `$5,599.99` | 5.599,99 × 5 % = 279,9995 → 280,00 | `$280.00` |
| u | `$5,600.00` | 5.600,00 × 5 % = 280,00 | `$280.00` |
| u + 0,01 (producto) | `$5,600.20` | 5.600,20 × 5 % = 280,01 → el tope lo devuelve | `$280.00` |
| tope mordiendo | `$10,000.00` | 10.000,00 × 5 % = 500,00 | `$280.00` |

El punto `$5,599.99` documenta que la frontera del producto (`$280.01`) no se alcanza por base: a
`5.599,99` el producto todavía redondea a `280,00`, y el primer céntimo de base que supera el tope es
`5.600,20`.

### 2.2 Prorrateo en propiedad horizontal (art. 5.Trece, párrafo tercero)

| Cuota | Base (total de la instalación) | Producto | Importe |
| ---: | ---: | ---: | ---: |
| 1.0 | `$11,200.00` | 11.200,00 × 5 % = 560,00 | `$280.00` (tope) |
| 0.5 | `$11,200.00` | 11.200,00 × 5 % × 0,5 = 280,00 | `$280.00` |
| 0.5 | `$11,196.00` | 559,80 × 0,5 = 279,90 | `$279.90` |
| 0.5 | `$11,204.00` | 560,20 × 0,5 = 280,10 | `$280.00` (tope) |
| 0.25 | `$22,400.00` | 1.120,00 × 0,25 = 280,00 | `$280.00` |
| 0.25 | `$3,333.00` | 166,65 × 0,25 = 41,6625 | `$41.66` |
| 0.10 | `$100,000.00` | 5.000,00 × 0,10 = 500,00 | `$280.00` (tope **no** prorrateado) |
| 0.5 | `$5,600.00` | 280,00 × 0,5 = 140,00 | `$140.00` |
| 0.0 | `$12,000.00` | 600,00 × 0,0 = 0,00 | `$0.00` |

La fila de cuota `0.10` es la que separa las dos lecturas del tope: prorrateado daría `$28.00`.

### 2.3 Base máxima de `$9,000.00` (art. 5.Dieciocho.1.a), 15 %)

| Punto | Base | Base computable | Producto | Importe |
| :--- | ---: | ---: | ---: | ---: |
| u − 0,01 | `$8,999.99` | 8.999,99 | 1.349,9985 → 1.350,00 | `$1,350.00` |
| u − 0,01 (exacto) | `$8,999.80` | 8.999,80 | 1.349,97 | `$1,349.97` |
| u | `$9,000.00` | 9.000,00 | 1.350,00 | `$1,350.00` |
| u + 0,01 | `$9,000.01` | 9.000,00 | 1.350,00 | `$1,350.00` |
| u + 0,01 (exacto) | `$9,000.20` | 9.000,00 | 1.350,00 (sin tope serían 1.350,03) | `$1,350.00` |
| tope mordiendo | `$20,000.00` | 9.000,00 | 1.350,00 | `$1,350.00` |

### 2.4 Límite único de `$150.00` prorrateado (art. 5.Dieciocho.1.b)

| Punto | Honorarios y tasas | Cuota | Tope prorrateado | Importe |
| :--- | ---: | ---: | ---: | ---: |
| u − 0,01 | `$149.99` | 1.0 | 150,00 | `$149.99` |
| u | `$150.00` | 1.0 | 150,00 | `$150.00` |
| u + 0,01 | `$150.01` | 1.0 | 150,00 | `$150.00` |
| tope mordiendo | `$500.00` | 1.0 | 150,00 | `$150.00` |
| prorrateo, sin tope | `$100.00` | 0.5 | 75,00 | `$50.00` |
| prorrateo, con tope | `$200.00` | 0.5 | 75,00 | `$75.00` |
| prorrateo, con tope | `$600.00` | 0.25 | 37,50 | `$37.50` |
| cuota cero | `$150.00` | 0.0 | 0,00 | `$0.00` |

La fila `$100.00` con cuota `0.5` es la que separa las dos lecturas de la letra b): si solo se
prorratease el tope, daría `$75.00`; el Manual manda prorratear también los honorarios, luego
`$50.00`.

### 2.5 Porcentajes exactos

Con base `$1,000.00` el 5 % del art. 5.Trece da `$50.00` y el 15 % del art. 5.Dieciocho.1.a) da
`$150.00`; con base `$2,000.00` el 5 % da `$100.00` y con `$6,000.00` el 15 % da `$900.00`. Un
coeficiente distinto (6 %, 4,9 %, 16 %) rompe las cuatro aserciones, que es para lo que están.

## 3. Art. 5.Trece — frontera del tope de `$280.00`

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Tope_280_Justo_Debajo:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Tope_280_Justo_Debajo:
  # u - 0,01 del producto: 5.599,80 x 5 % = 279,99 exactos, sin que el tope
  # llegue a recortar.
  definition result.installation_deduction_base equals $5,599.80
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $279.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Tope_280_Por_Redondeo:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Tope_280_Por_Redondeo:
  # u - 0,01 de la base: 5.599,99 x 5 % = 279,9995, que redondeado al céntimo
  # más próximo (mitad al alza) es 280,00. Prueba que el tope no es un umbral de
  # base sino de cuota: 5.599,99 no topa, y el primer céntimo que topa es 5.600,20.
  definition result.installation_deduction_base equals $5,599.99
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $280.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Tope_280_Exacto:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Tope_280_Exacto:
  # u del tope: 5.600,00 x 5 % = 280,00 exactos. En el tope la deducción es el
  # tope: el límite solo recorta por encima.
  definition result.installation_deduction_base equals $5,600.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $280.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Tope_280_Justo_Encima:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Tope_280_Justo_Encima:
  # u + 0,01 del producto: 5.600,20 x 5 % = 280,01 sin tope (el importe 280,01
  # solo aparece aquí, en el cálculo intermedio) y el límite lo devuelve a
  # 280,00.
  definition result.installation_deduction_base equals $5,600.20
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $280.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Tope_280_Muerde:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Tope_280_Muerde:
  # Tope mordiendo: 10.000,00 x 5 % = 500,00, que el límite deja en 280,00.
  definition result.installation_deduction_base equals $10,000.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $280.00
```

## 4. Art. 5.Trece — porcentaje del 5 % y redondeo

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Porcentaje_5:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Porcentaje_5:
  # 1.000,00 x 5 % = 50,00. Con un 6 % daría 60,00 y con un 4,9 % 49,00.
  definition result.installation_deduction_base equals $1,000.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Porcentaje_5_Doble:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Porcentaje_5_Doble:
  # 2.000,00 x 5 % = 100,00, todavía muy por debajo del tope: el caso no puede
  # atribuir el importe a un recorte del límite.
  definition result.installation_deduction_base equals $2,000.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Redondeo_Mitad_Alza:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Redondeo_Mitad_Alza:
  # 1.234,50 x 5 % = 61,725: mitad exacta, se redondea alejándose de cero
  # (ADR 003 §3.d.1), así que el importe es 61,73 y no 61,72.
  definition result.installation_deduction_base equals $1,234.50
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $61.73
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Base_Cero:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Base_Cero:
  # Base cero: 0,00 x 5 % = 0,00. Ningún céntimo satisfecho, ninguna deducción.
  definition result.installation_deduction_base equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $0.00
```

## 5. Art. 5.Trece — propiedad horizontal (párrafo tercero del número 1)

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Comunidad_Mitad:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Comunidad_Mitad:
  # Instalación de 11.200,00 en propiedad horizontal con cuota del 50 %:
  # 11.200,00 x 5 % x 0,5 = 280,00, exactamente el tope no prorrateado.
  definition result.installation_deduction_base equals $11,200.00
  definition result.ownership_share equals 0.5
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $280.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Comunidad_Mitad_Debajo:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Comunidad_Mitad_Debajo:
  # 11.196,00 x 5 % = 559,80, x 0,5 = 279,90: un céntimo de deducción por
  # debajo del tope.
  definition result.installation_deduction_base equals $11,196.00
  definition result.ownership_share equals 0.5
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $279.90
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Comunidad_Mitad_Encima:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Comunidad_Mitad_Encima:
  # 11.204,00 x 5 % = 560,20, x 0,5 = 280,10: el tope lo devuelve a 280,00.
  definition result.installation_deduction_base equals $11,204.00
  definition result.ownership_share equals 0.5
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $280.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Comunidad_Cuarto:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Comunidad_Cuarto:
  # Cuota del 25 %: 22.400,00 x 5 % = 1.120,00, x 0,25 = 280,00 exactos.
  definition result.installation_deduction_base equals $22,400.00
  definition result.ownership_share equals 0.25
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $280.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Comunidad_Cuarto_Fraccion:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Comunidad_Cuarto_Fraccion:
  # 3.333,00 x 5 % = 166,65, x 0,25 = 41,6625: el prorrateo se arrastra en
  # decimal y se redondea una sola vez al final, luego 41,66. Encadenar dos
  # redondeos de money daría 41,66 igualmente aquí, pero el importe deja de ser
  # el producto exacto del prorrateo.
  definition result.installation_deduction_base equals $3,333.00
  definition result.ownership_share equals 0.25
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $41.66
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Tope_No_Prorrateado:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Tope_No_Prorrateado:
  # Cuota del 10 % sobre 100.000,00: 5.000,00 x 0,10 = 500,00 y el tope de 280
  # «por sujeto pasivo» lo deja en 280,00. Si el tope se prorratease daría
  # 28,00: es el caso que discrimina las dos lecturas.
  definition result.installation_deduction_base equals $100,000.00
  definition result.ownership_share equals 0.10
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $280.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Comunidad_Mitad_Sin_Tope:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Comunidad_Mitad_Sin_Tope:
  # Instalación unifamiliar de 5.600,00 con cuota del 50 %: 280,00 x 0,5 =
  # 140,00. Mismo importe total que el punto u del tope, pero aquí la mitad
  # pertenece a otro propietario.
  definition result.installation_deduction_base equals $5,600.00
  definition result.ownership_share equals 0.5
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $140.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Cuota_Cero:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Cuota_Cero:
  # Clase de entrada zero_divisor: el único factor que puede anular la base es
  # la cuota de participación. Con 0.0 no hay parte de la instalación imputable
  # al sujeto pasivo (600,00 x 0,0 = 0,00) y el cálculo no divide por ella.
  definition result.installation_deduction_base equals $12,000.00
  definition result.ownership_share equals 0.0
  definition result.requirements_met equals true
  assertion result.renewable_climatization_deduction = $0.00
```

## 6. Art. 5.Trece — requisitos del número 3 y del número 4

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Sin_Requisitos:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Sin_Requisitos:
  # «Solo se podrá practicar la deducción si se cumplen los siguientes
  # requisitos»: sin registro en la OVI o sin el código de la instalación en la
  # declaración no hay derecho, aunque la base sea la del tope exacto.
  definition result.installation_deduction_base equals $5,600.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals false
  assertion result.renewable_climatization_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Trece_Sin_Requisitos_Tope_Mordiendo:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_Oracle_Galicia_W2GA10_Trece_Sin_Requisitos_Tope_Mordiendo:
  # La misma exclusión con la base muy por encima del tope: el requisito manda
  # sobre el importe y no se aplica un tope parcial ni un importe mínimo.
  definition result.installation_deduction_base equals $20,000.00
  definition result.ownership_share equals 0.5
  definition result.requirements_met equals false
  assertion result.renewable_climatization_deduction = $0.00
```

## 7. Art. 5.Dieciocho.1.a) — frontera de la base máxima de `$9,000.00`

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Maxima_Exacta:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Maxima_Exacta:
  # u de la base: 9.000,00 x 15 % = 1.350,00, que es la deducción máxima del
  # apartado. La letra b) queda a cero para aislar la letra a).
  definition result.works_deduction_base equals $9,000.00
  definition result.certificate_fees_and_rates equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $1,350.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Maxima_Centimo_Debajo:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Maxima_Centimo_Debajo:
  # u - 0,01 de la base: 8.999,99 x 15 % = 1.349,9985, que redondeado al
  # céntimo es 1.350,00. El céntimo de base no se ve porque el redondeo lo
  # absorbe; el tope tampoco recorta (la base es inferior a 9.000,00).
  definition result.works_deduction_base equals $8,999.99
  definition result.certificate_fees_and_rates equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $1,350.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Maxima_Debajo_Exacta:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Maxima_Debajo_Exacta:
  # 8.999,80 x 15 % = 1.349,97 exactos: un céntimo de deducción por debajo del
  # punto u, sin redondeo que lo disfrace.
  definition result.works_deduction_base equals $8,999.80
  definition result.certificate_fees_and_rates equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $1,349.97
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Maxima_Centimo_Encima:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Maxima_Centimo_Encima:
  # u + 0,01 de la base: la base computable se queda en 9.000,00 y la deducción
  # en 1.350,00. Sin tope serían 1.350,0015 -> 1.350,00 por redondeo, así que
  # el caso que prueba de verdad el recorte es el siguiente.
  definition result.works_deduction_base equals $9,000.01
  definition result.certificate_fees_and_rates equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $1,350.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Maxima_Encima:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Maxima_Encima:
  # 9.000,20 x 15 % = 1.350,03 sin tope; con la base acotada a 9.000,00 la
  # deducción es 1.350,00. Es el primer céntimo de base que el tope recorta de
  # forma visible.
  definition result.works_deduction_base equals $9,000.20
  definition result.certificate_fees_and_rates equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $1,350.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Maxima_Muerde:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Maxima_Muerde:
  # Base muy por encima: 20.000,00 acotados a 9.000,00 y 15 % = 1.350,00, nunca
  # el 15 % de 20.000,00 (3.000,00).
  definition result.works_deduction_base equals $20,000.00
  definition result.certificate_fees_and_rates equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $1,350.00
```

## 8. Art. 5.Dieciocho.1.a) — porcentaje del 15 % y redondeo

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Porcentaje_15:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Porcentaje_15:
  # 1.000,00 x 15 % = 150,00. Con un 16 % daría 160,00 y con un 14 % 140,00.
  definition result.works_deduction_base equals $1,000.00
  definition result.certificate_fees_and_rates equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Porcentaje_15_Seis_Mil:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Porcentaje_15_Seis_Mil:
  # 6.000,00 x 15 % = 900,00, por debajo del tope de base: el importe no puede
  # atribuirse a un recorte.
  definition result.works_deduction_base equals $6,000.00
  definition result.certificate_fees_and_rates equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Redondeo_Mitad_Alza:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Redondeo_Mitad_Alza:
  # 4.444,50 x 15 % = 666,675: mitad exacta, se redondea alejándose de cero
  # (ADR 003 §3.d.1) y el importe es 666,68.
  definition result.works_deduction_base equals $4,444.50
  definition result.certificate_fees_and_rates equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $666.68
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Redondeo_Mitad_Baja:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Redondeo_Mitad_Baja:
  # 4.444,40 x 15 % = 666,66 exactos. Junto con el caso anterior fija las dos
  # caras del redondeo en el mismo entorno de base.
  definition result.works_deduction_base equals $4,444.40
  definition result.certificate_fees_and_rates equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $666.66
```

## 9. Art. 5.Dieciocho.1.b) — honorarios y tasas, frontera de `$150.00`

En todos los casos de esta sección la base de obras es `$0.00` para que la salida sea exactamente la
letra b) (convención 6).

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Debajo:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Debajo:
  # u - 0,01 del límite único: honorarios y tasas de 149,99, sin tope, se
  # deducen íntegros (la letra b) deduce el coste, no un porcentaje de él).
  definition result.works_deduction_base equals $0.00
  definition result.certificate_fees_and_rates equals $149.99
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $149.99
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Exactos:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Exactos:
  # u del límite único: 150,00 de honorarios y tasas se deducen íntegros. La
  # titularidad es del 100 %, luego el tope prorrateado es 150,00 x 1,0.
  definition result.works_deduction_base equals $0.00
  definition result.certificate_fees_and_rates equals $150.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Encima:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Encima:
  # u + 0,01: 150,01 quedan acotados a 150,00 por el límite único.
  definition result.works_deduction_base equals $0.00
  definition result.certificate_fees_and_rates equals $150.01
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Muerde:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Muerde:
  # Límite mordiendo: 500,00 de honorarios y tasas se quedan en 150,00.
  definition result.works_deduction_base equals $0.00
  definition result.certificate_fees_and_rates equals $500.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Cero:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Cero:
  # Sin honorarios ni tasas no hay letra b): 0,00 y el tope no aporta nada.
  definition result.works_deduction_base equals $0.00
  definition result.certificate_fees_and_rates equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Prorrateo_Mitad:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Prorrateo_Mitad:
  # Titularidad del 50 % y 100,00 de honorarios y tasas: 100,00 x 0,5 = 50,00,
  # por debajo del tope prorrateado de 75,00. Es el caso que separa las dos
  # lecturas: si solo se prorratease el tope, daría 75,00 (Manual 10.11.16:
  # «tanto este límite como el importe de los honorarios han de prorratearse»).
  definition result.works_deduction_base equals $0.00
  definition result.certificate_fees_and_rates equals $100.00
  definition result.ownership_share equals 0.5
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Prorrateo_Mitad_Tope:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Prorrateo_Mitad_Tope:
  # 200,00 x 0,5 = 100,00 frente al tope prorrateado de 75,00: la deducción es
  # 75,00 y no 150,00. Aquí las dos lecturas coinciden, que es justo lo que
  # confirma que el tope sí se prorratea.
  definition result.works_deduction_base equals $0.00
  definition result.certificate_fees_and_rates equals $200.00
  definition result.ownership_share equals 0.5
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Prorrateo_Cuarto_Tope:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Prorrateo_Cuarto_Tope:
  # Titularidad del 25 % y 600,00: 600,00 x 0,25 = 150,00, acotados al tope
  # prorrateado de 150,00 x 0,25 = 37,50.
  definition result.works_deduction_base equals $0.00
  definition result.certificate_fees_and_rates equals $600.00
  definition result.ownership_share equals 0.25
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $37.50
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Cuota_Cero:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Honorarios_Cuota_Cero:
  # Clase de entrada zero_divisor: con titularidad 0.0 no hay honorarios
  # imputables (150,00 x 0,0 = 0,00) ni tope prorrateado que aplicar, y el
  # cálculo no divide por la cuota.
  definition result.works_deduction_base equals $0.00
  definition result.certificate_fees_and_rates equals $150.00
  definition result.ownership_share equals 0.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $0.00
```

## 10. Art. 5.Dieciocho — suma de las dos letras y requisitos

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Suma_Dos_Letras:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Suma_Dos_Letras:
  # Las dos letras en su máximo con titularidad plena: letra a) 9.000,00 x 15 %
  # = 1.350,00 y letra b) 150,00 acotados a 150,00; total 1.500,00 (dos
  # magnitudes, dos redondeos, una suma).
  definition result.works_deduction_base equals $9,000.00
  definition result.certificate_fees_and_rates equals $150.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Suma_Honorarios_Sin_Tope:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Suma_Honorarios_Sin_Tope:
  # Letra a) 8.999,80 x 15 % = 1.349,97 y letra b) 149,99 sin tope: total
  # 1.499,96. La base de la letra a) está un céntimo por debajo del tope.
  definition result.works_deduction_base equals $8,999.80
  definition result.certificate_fees_and_rates equals $149.99
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $1,499.96
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Redondeo_Independiente_Letras:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Redondeo_Independiente_Letras:
  # Dos magnitudes con fracción de céntimo, cada una redondeada por separado:
  # 4.444,50 x 15 % = 666,675 -> 666,68 y 37,50 sin fracción; total 704,18.
  # Sumar primero y redondear después daría 704,175 -> 704,18 igualmente, pero
  # el importe se afirma como suma de dos importes legales (ADR 003 §3.c.2).
  definition result.works_deduction_base equals $4,444.50
  definition result.certificate_fees_and_rates equals $37.50
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $704.18
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Sin_Requisitos:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Sin_Requisitos:
  # «Para tener derecho a esta deducción deberá presentarse [...] el certificado
  # de eficiencia energética [...] inscrito» y «deberá constar en la declaración
  # [...] el número de inscripción»: sin esos requisitos las dos letras caen a
  # cero aunque la base y los honorarios sean los máximos.
  definition result.works_deduction_base equals $9,000.00
  definition result.certificate_fees_and_rates equals $150.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals false
  assertion result.energy_efficiency_works_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Cero:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_Oracle_Galicia_W2GA10_Dieciocho_Base_Cero:
  # Base de obras cero y sin honorarios: la deducción es 0,00, sin importe
  # mínimo ni cuota negativa.
  definition result.works_deduction_base equals $0.00
  definition result.certificate_fees_and_rates equals $0.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  assertion result.energy_efficiency_works_deduction = $0.00
```

## 11. Cobertura del ticket

### 11.1 Umbrales del backlog

| Umbral | Artículo | u − 0,01 | u | u + 0,01 |
| :--- | :--- | :--- | :--- | :--- |
| `$280.00` | 5.Trece.1 (cuota) | `Trece_Tope_280_Justo_Debajo` (`$279.99`) | `Trece_Tope_280_Exacto` (`$280.00`) | `Trece_Tope_280_Justo_Encima` (`$280.00`, producto `$280.01`) |
| `$9,000.00` | 5.Dieciocho.1.a) (base) | `Dieciocho_Base_Maxima_Centimo_Debajo` y `_Debajo_Exacta` | `Dieciocho_Base_Maxima_Exacta` | `Dieciocho_Base_Maxima_Centimo_Encima` y `_Encima` |
| `$150.00` | 5.Dieciocho.1.b) (límite único) | `Dieciocho_Honorarios_Debajo` (`$149.99`) | `Dieciocho_Honorarios_Exactos` | `Dieciocho_Honorarios_Encima` |
| `5 %` | 5.Trece.1 | — | `Trece_Porcentaje_5` y `Trece_Porcentaje_5_Doble` | — |
| `15 %` | 5.Dieciocho.1.a) | — | `Dieciocho_Porcentaje_15` y `_15_Seis_Mil` | — |

### 11.2 Clases de entrada

- `zero_divisor` (única clase declarada, `zero_divisor_fields` vacío): `Trece_Cuota_Cero`,
  `Trece_Base_Cero`, `Dieciocho_Honorarios_Cuota_Cero` y `Dieciocho_Base_Cero`, con
  `ownership_share` a `0.0` —el factor que puede anular el importe— y bases a `$0.00`.
- `negative_money`, `empty_and_singleton_list` y `boundary_dates` no están declaradas por el ticket y
  el módulo no tiene listas ni fechas: no se inventan casos fuera de dominio (convención 10).

### 11.3 Cadena de excepciones

No hay `label`/`exception` en ninguno de los dos `scope`: los requisitos son copulativos y, si falla
uno, el importe es `$0.00` (`Trece_Sin_Requisitos`, `Trece_Sin_Requisitos_Tope_Mordiendo`,
`Dieciocho_Sin_Requisitos`). La única prelación que el texto declara —la incompatibilidad del
art. 5.Dieciocho.5 con el art. 5.Trece— se resuelve en la declaración y no en el cálculo, según el
`notes` del backlog, y por eso no se prueba aquí como exclusión mutua.
