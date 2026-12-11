> Using LaRioja_young_home_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-LR-10 Deducciones por inversión en vivienda habitual y por arrendamiento de vivienda habitual de los menores de 36 años (art. 32.11 y 32.12)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket
sin ajustar el caso.

Texto fijado: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`), artículo **32.11** (líneas 623-644), artículo **32.12**
(líneas 645-668) y artículo **58 bis** (líneas 1351-1393) para el concepto de adquisición. La
interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/la_rioja.json`, con huella
`4113c76e4837d68811e2250c9b012625b6d51b126004de39a55bf58c00c38fe5`.

## 0. Texto de los preceptos (cita literal)

### Artículo 32.11 — líneas 623-644

```text
11\. Deducción por inversión en vivienda habitual de jóvenes menores de 36 años.

1\. Los contribuyentes menores de 36 años a fecha de devengo del impuesto podrán deducir el 15 % de las cantidades satisfechas en el periodo de que se trate por la adquisición o rehabilitación de la vivienda situada en el territorio de la Comunidad Autónoma de La Rioja que constituya o vaya a constituir la residencia habitual del contribuyente. El concepto de adquisición será el definido en el artículo 58 bis de la presente ley.

La base máxima de esta deducción será de 9.000 euros anuales y estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de medidas de reforma económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

Cuando se adquiera una vivienda habitual habiendo disfrutado de la deducción por adquisición de otras viviendas habituales anteriores, no se podrá practicar deducción por la adquisición o rehabilitación de la nueva en tanto las cantidades invertidas en la misma no superen las invertidas en las anteriores, en la medida en que hubiesen sido objeto de deducción.

3\. La presente deducción será incompatible con las establecidas en los apartados a) y b) de la disposición transitoria 1.ª de la Ley 10/2017, de 27 de octubre, por la que se consolidan las disposiciones legales de la Comunidad Autónoma de la Rioja en materia de impuestos propios y tributos cedidos, para aquellos jóvenes que hubieran adquirido o rehabilitado su vivienda antes del día 1 de enero de 2013, los cuales seguirán aplicándose las previstas en la disposición transitoria 1.ª a) y b) antes mencionadas.

4\. Solo podrán aplicarse esta deducción los contribuyentes cuya base liquidable general sometida a tributación, definida en el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro sometida a tributación, definida en el artículo 50 antes mencionado, no supere los 1.800 euros.

5\. La aplicación de la deducción por inversión en vivienda, cualquiera que sea el contribuyente beneficiario de la medida, requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el periodo de la imposición exceda del valor que arrojase su comprobación al comienzo del mismo al menos en la cuantía de las inversiones realizadas, sin computar los intereses y demás gastos de financiación.
```

El apartado 2 y los párrafos cuarto y quinto del apartado 1 se omiten de la cita por longitud: no
contienen ninguna cifra ni ningún umbral que se pruebe en este fichero y su lectura íntegra está en
`sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:627-643`. Lo que añaden son **hechos del llamador**
en la `catala-metadata` congelada (§1.11): la minoración por ganancia exenta por reinversión y la
comparación con las cantidades invertidas en las viviendas anteriores.

### Artículo 32.12 — líneas 645-668

```text
12\. Deducción por arrendamiento de vivienda habitual para contribuyentes menores de 36 años.

Los contribuyentes menores de 36 años que durante el periodo impositivo satisfagan cantidades en concepto de alquiler de su vivienda habitual situada en la Comunidad Autónoma La Rioja podrán aplicar sobre la cuota íntegra autonómica alguna de las siguientes deducciones:

El 10 % de las cantidades no subvencionadas satisfechas en el ejercicio, con el límite anual de 300 € por contrato de arrendamiento, tanto en tributación individual como en conjunta, con carácter general o, en su caso,

El 20 % de las cantidades no subvencionadas satisfechas en el ejercicio, con el límite anual de 400 € por contrato de arrendamiento, tanto en tributación individual como en conjunta, siempre y cuando la vivienda habitual se encuentre situada en uno de los pequeños municipios enumerados en el anexo I de esta ley.

Para ello deberán cumplirse los siguientes requisitos:

1\) Que el contribuyente no haya cumplido los 36 años de edad a la fecha de devengo del impuesto. En caso de tributación conjunta el requisito de la edad habrá de cumplirlo al menos uno de los cónyuges.

4\) Que el contribuyente no tenga derecho durante el mismo periodo impositivo a deducción alguna por inversión en vivienda habitual.

5\) Que la base liquidable general sometida a tributación del contribuyente, definida en el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro sometida a tributación, definida en dicho artículo 50, no supere los 1.800 euros.

Cuando dos contribuyentes tengan derecho a la aplicación de la deducción, el importe total, sin exceder del límite establecido por contrato de arrendamiento, se prorrateará por partes iguales en la declaración de cada uno de ellos.

La práctica de esta deducción quedará condicionada a su justificación documental.
```

Los requisitos 2.º (vivienda habitual ocupada efectivamente y localizada en La Rioja) y 3.º
(titularidad del contrato con modelo del ITPAJD presentado) se omiten por no contener cifras: están
en `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:659-663` y son hechos del llamador (§1.11).

### Artículo 58 bis — líneas 1351-1393

Del concepto de adquisición solo se cita lo que delimita las entradas de este ticket: la asimilación
de la construcción y la ampliación y la exclusión de garajes, jardines, mejoras y gastos de
conservación. Ninguno de sus apartados contiene un umbral que se pruebe aquí; el único límite
numérico del precepto —«con el máximo de dos» plazas de garaje— no lo recibe la `catala-metadata` y
lo resuelve el llamador antes de componer el importe.

```text
###### Artículo 58 bis. Adquisición de la vivienda habitual.

1\. Se asimila a la adquisición de vivienda la construcción o ampliación de la misma, en los siguientes términos:

Ampliación de vivienda, cuando se produzca el aumento de su superficie habitable, mediante cerramiento de parte descubierta o por cualquier otro medio, de forma permanente y durante todas las épocas del año.

Construcción, cuando el contribuyente satisfaga directamente los gastos derivados de la ejecución de las obras, o entregue cantidades a cuenta al promotor de aquellas, siempre que finalicen en un plazo no superior a cuatro años desde el inicio de la inversión.

2\. Por el contrario, no se considerarán adquisición de vivienda:

a) Los gastos de conservación o reparación. A estos efectos, tendrán la consideración de gastos de reparación y conservación:

Los efectuados regularmente con la finalidad de mantener el uso normal de los bienes materiales, como el pintado, revoco o arreglo de instalaciones.

Los de sustitución de elementos, como instalaciones de calefacción, ascensor, puertas de seguridad u otros.

b) Las mejoras.

c) La adquisición de plazas de garaje, jardines, parques, piscinas e instalaciones deportivas y, en general, los anexos o cualquier otro elemento que no constituya la vivienda propiamente dicha, siempre que se adquieran independientemente de esta. Se asimilarán a viviendas las plazas de garaje adquiridas con estas, con el máximo de dos.
```

La nota de consolidación del apartado 4 (`<small>Se añade por el art. 1.15 de la Ley 2/2018, de 30
de enero de 2018.</small>`) se omite a propósito: es una nota del BOE, no texto del precepto.

## 1. Convenciones con las que se fijan los valores esperados

1. **«menores de 36 años» → `completed_age < 36`,** y «no haya cumplido los 36 años de edad» → lo
   mismo (art. 61.3.ª LIRPF y ADR 003 §1.1, fila «menor de N años»; ADR 002). La edad es la
   **cumplida** en la fecha de devengo, con el aniversario recortado al último día del mes cuando el
   día de nacimiento no existe en el año de referencia (`Fiscal_types.CompletedAge`, art. 5.1 CC y
   ADR 003 §2.2). **Quien cumple 36 años el mismo día del devengo ya no es «menor de 36»;** quien los
   cumple al día siguiente, sí. Las dos redacciones —«menores de 36 años a fecha de devengo»
   (32.11.1) y «no haya cumplido los 36 años de edad a la fecha de devengo» (32.12.1.º)— describen el
   mismo conjunto y este fichero las prueba con las mismas fechas en los dos *scopes* (§7 y §8.1).
2. **«La base máxima de esta deducción será de 9.000 euros anuales»: la base se acota en 9.000,00 y
   el 15 % se aplica sobre la base ya acotada.** Leer los 9.000 como tope de la deducción daría
   `0,15 × 9.000 = 1.350`, que coincide con el tope real de la deducción —es el 15 % de 9.000,00—,
   así que la frontera de los 9.000 se prueba además con un importe que discrimina (§3.3 frente a
   §3.6).
3. **El 15 %, el 10 % y el 20 % son fracciones de `decimal`** (ADR 003 §3.e.2) y el producto se
   arrastra en `decimal` hasta una **única** conversión a `money` (ADR 003 §3.c.1 y §3.d.1,
   `rounding_notes` del ticket).
4. **Redondeo de `money`**: al céntimo más próximo, **mitad alejándose de cero** (ADR 003 §3.d.1 y
   `Fiscal_types` §4). Valores usados aquí: `0,15 × 8.999,99 = 1.349,9985` → `$1,350.00`;
   `0,15 × 0,01 = 0,0015` → `$0.00`; `0,10 × 2.999,99 = 299,999` → `$300.00`;
   `0,20 × 1.999,99 = 399,998` → `$400.00`; `0,20 × 0,01 = 0,002` → `$0.00`;
   `100,00 ÷ 3 = 33,333…` → `$33.33`.
5. **«con el límite anual de 300 € por contrato de arrendamiento» y «de 400 €»: los 300 y los 400 son
   importes de deducción, no bases,** y se aplican **después** del producto, con `Money.min` sobre el
   importe ya calculado (ADR 003 §3.b). Leerlos como base del alquiler daría `0,10 × 300 = 30,00`, que
   no es lo que dice el texto: la ley limita «el 10 % de las cantidades» con un tope anual por
   contrato. El tope de 300 se agota con una cantidad de `300 ÷ 0,10 = 3.000,00` y el de 400 con
   `400 ÷ 0,20 = 2.000,00` (§4.5 y §4.10).
6. **El tope de 300 acompaña al 10 % y el de 400 al 20 %,** porque el texto asocia cada límite al
   porcentaje de su propio inciso: «El 10 % ... con el límite anual de 300 € ... con carácter general
   o, en su caso, El 20 % ... con el límite anual de 400 € ... siempre y cuando la vivienda habitual
   se encuentre situada en uno de los pequeños municipios». En la estructura del ticket, el 20 % y su
   tope de 400 se aplican **por contrato** cuando el campo `housing_in_small_municipality` de ese
   contrato vale `true`.
7. **Tope total de la deducción: 400,00.** El BOE no lo dice; lo fija el Manual de Renta 2025 («la
   deducción total aplicada no podrá exceder de 400 euros, tanto en tributación individual como en la
   conjunta») y la `catala-metadata` congelada lo incorpora con el comentario «con el tope de 400
   euros antes del reparto». Se aplica a la **suma** de los importes ya acotados por contrato y antes
   del prorrateo (§5). Consecuencia que conviene tener a la vista: si todos los contratos son de
   municipio del anexo I, el tope de 400 «por contrato» queda absorbido por el tope total (§5.7).
8. **Prorrateo: `total ÷ n`, con `n = Integer.max of (taxpayers_sharing_deduction, 1)`.** «el importe
   total, sin exceder del límite establecido por contrato de arrendamiento, se prorrateará por partes
   iguales en la declaración de cada uno de ellos»: se reparte el **total ya acotado**, no cada
   contrato por separado (§6.2 lo distingue: repartir por contrato daría `$300.00` donde el texto da
   `$200.00`). La fracción `1/n` queda en `[0, 1]` gracias al `Integer.max` (ADR 003 §3.e.2 y el
   blindaje del divisor del enunciado del ticket).
9. **Suelo `$0` en la deducción y en cada sumando por separado** (ADR 003 §4.1, regla de las
   deducciones de la Oleada 2): un importe negativo no resta, aporta `$0.00`, y el total nunca es
   negativo (§3.10, §3.11, §6.6).
10. **Las dos incompatibilidades se prueban como hechos del llamador.** `transitional_home_deduction_applies`
    (art. 32.11.3) y `home_investment_deduction_applies` (art. 32.12.4.º) son `input` booleanos: el
    *scope* no los deduce, los recibe. Este fichero comprueba que cada uno **frena la deducción en
    solitario** y que, cuando concurren con el fallo del límite de renta, no hay `Conflict` (§3.14,
    §8.6, §8.7): las dos consecuencias son `$0.00` y el resultado no depende del orden.
11. **Hechos que acredita el llamador y que la `catala-metadata` no recibe como entrada.** Que la
    vivienda sea la habitual del contribuyente y esté situada en La Rioja (art. 32.11.1 y 32.12.2.º);
    que se haya adquirido con posterioridad al 1 de enero de 2013 o iniciado la rehabilitación
    después; el requisito patrimonial del art. 32.11.5; la minoración por ganancia exenta por
    reinversión y la comparación con las viviendas anteriores (art. 32.11.1, párrafos cuarto y
    quinto); la titularidad del contrato de arrendamiento con modelo del ITPAJD (32.12.3.º); la
    ocupación efectiva y la justificación documental. Son hechos constitutivos: quien invoca el
    *scope* afirma que concurren (ADR 003 §4.4). No hay campo donde hacerlos fallar y este fichero no
    los prueba. El límite de base liquidable de los arts. 32.11.4 y 32.12.5.º **sí** se prueba, porque
    sí tiene campo (§3.13, §8.5): llega ya resuelto como `income_limit_met` desde `W2-LR-03`.
12. **Los tests solo pueden afirmar sobre las salidas.** En un `#[test]` de Catala el `result` es el
    registro de **salidas** del *scope*, así que las variables `internal` de la `catala-metadata`
    (`young_taxpayer`, `maximum_base`, `deduction_base`, `contract_amounts`, `deduction_total`) no son
    afirmables. Por eso cada caso aísla un único requisito con todo lo demás cumplido y afirma solo
    `young_home_investment_deduction` o `young_home_rent_deduction`: si el importe coincide en las dos
    direcciones de la frontera, la variable interna que lo gobierna no puede estar mal.
13. **Sin escala autonómica y sin cuota íntegra en este ticket.** Los dos *scopes* devuelven un
    importe de deducción; la escala de La Rioja y su columna «cuota íntegra» son de `W2-LR-01`
    (`LaRioja_scale`) y el límite de base liquidable común es de `W2-LR-03`
    (`LaRioja_deduction_limits`). Este fichero no declara tramos ni comprueba el cuadro del BOE:
    no hay ninguno en el art. 32.11 ni en el art. 32.12, que solo fijan porcentajes y topes.
14. **Valores de las entradas no protagonistas de cada caso**, para no repetirlos en la prosa:
    contribuyente nacido el `|1995-06-15|` (31 años cumplidos al devengo del `|2026-12-31|`),
    `income_limit_met` `true`, `transitional_home_deduction_applies` /
    `home_investment_deduction_applies` `false` y `taxpayers_sharing_deduction` `1`. Cada caso escribe
    **todas** las entradas: las únicas que se mueven respecto de esta base son las que el caso nombra.

## 2. Aritmética a mano

### 2.1 La fórmula de los dos *scopes*

```
# Art. 32.11
edad_ok    ≡ completed_age(taxpayer_birth_date, accrual_date) < 36
base       ≡ max(min(amounts_satisfied, 9.000,00), 0)                    (arts. 32.11.1 y 32.11.2)
deducción  ≡ if edad_ok and not transitional and income_limit_met
             then 0,15 × base (en decimal, a money una sola vez) else 0,00
             (arts. 32.11.1, 32.11.3 y 32.11.4)

# Art. 32.12
edad_ok     ≡ completed_age(taxpayer_birth_date, accrual_date) < 36       (32.12.1.º)
por contrato i:
  pct_i     ≡ 0,20 si small_i, 0,10 en otro caso                          (32.12, incisos 1.º y 2.º)
  tope_i    ≡ 400,00 si small_i, 300,00 en otro caso
  importe_i ≡ max(min(pct_i × pagado_i, tope_i), 0)                       (suelo por sumando)
total       ≡ min(Σ_i importe_i, 400,00)                                  (Manual de Renta 2025)
deducción   ≡ if edad_ok and not home_investment and income_limit_met
              then total ÷ max(n, 1) (en decimal, a money una sola vez) else 0,00
              (32.12, requisitos 4.º y 5.º, y párrafo de prorrateo)
```

### 2.2 El 15 % del art. 32.11 y su base máxima

| `amounts_satisfied` | Base tras el tope | `0,15 × base` | Deducción | Caso |
| ---: | ---: | ---: | ---: | :--- |
| 0,00 | 0,00 | 0,0000 | **0,00** | §3.7 |
| 0,01 | 0,01 | 0,0015 | **0,00** | §3.8 |
| 2.000,00 | 2.000,00 | 300,00 | **300,00** | §3.9 |
| 7.000,00 | 7.000,00 | 1.050,00 | **1.050,00** | §3.1 |
| 8.999,00 | 8.999,00 | 1.349,85 | **1.349,85** | §3.3 |
| 8.999,99 | 8.999,99 | 1.349,9985 | **1.350,00** | §3.4 |
| 9.000,00 | 9.000,00 | 1.350,00 | **1.350,00** | §3.5 |
| 9.000,01 | 9.000,00 | 1.350,00 | **1.350,00** | §3.6 |
| 10.000,00 | 9.000,00 | 1.350,00 | **1.350,00** | §3.2 |

La frontera de los 9.000,00 **no discrimina** de `u − 0,01` a `u + 0,01`: un céntimo por debajo del
tope ya produce `1.349,9985`, que redondea a `1.350,00`. Por eso la fila que prueba el tope es la de
`8.999,00` → `1.349,85` (§3.3), y la serie `8.999,99 / 9.000,00 / 9.000,01` se incluye igual porque es
la que exige la puerta de fronteras. La serie también delata la lectura que acota la **deducción** en
vez de la **base**: con ese error §3.1 daría `1.050,00` (no discrimina) pero §3.6 daría `1.349,85` en
lugar de `1.350,00`.

### 2.3 Los topes por contrato del art. 32.12

`u` = cantidad satisfecha que agota el tope. A la izquierda de `u` manda el porcentaje; a la derecha,
el tope.

| Tope | Porcentaje | `u` | `u − 0,01` | `u` | `u + 0,01` |
| ---: | ---: | ---: | :--- | :--- | :--- |
| 300 | 10 % | `$3,000.00` | 2.999,99 → 299,999 → **300,00** (§4.4) | 300,00 → **300,00** (§4.5) | 300,001 → tope → **300,00** (§4.6) |
| 400 | 20 % | `$2,000.00` | 1.999,99 → 399,998 → **400,00** (§4.9) | 400,00 → **400,00** (§4.10) | 400,002 → tope → **400,00** (§4.11) |

Como en §2.2, el punto `u − 0,01` ya llega al tope por redondeo, así que la fila que discrimina está un
euro más abajo en la escala del producto: `$2,999.00 → 299,90` (§4.3) y `$1,999.00 → 399,80` (§4.8),
frente a `$5,000.00 → tope` (§4.7 y §4.12).

### 2.4 El tope total de 400 y el prorrateo

| Contratos | Suma por contrato | Tope total | `n` | Deducción | Caso |
| :--- | ---: | ---: | ---: | ---: | :--- |
| — (lista vacía) | 0,00 | 0,00 | 1 | **0,00** | §5.1 |
| general 1.000,00 → 100,00 + anexo I 1.000,00 → 200,00 | 300,00 | 300,00 | 1 | **300,00** | §5.2 |
| general 2.000,00 → 200,00 + anexo I 1.000,00 → 200,00 | 400,00 | 400,00 | 1 | **400,00** | §5.3 |
| general 1.990,00 → 199,00 + anexo I 1.000,00 → 200,00 | 399,00 | 399,00 | 1 | **399,00** | §5.4 |
| general 2.000,00 → 200,00 + anexo I 1.050,00 → 210,00 | 410,00 | 400,00 | 1 | **400,00** | §5.5 |
| general 1.500,00 → 150,00 + anexo I 1.500,00 → 300,00 | 450,00 | 400,00 | 1 | **400,00** | §5.6 |
| anexo I 1.500,00 → 300,00 + anexo I 1.500,00 → 300,00 | 600,00 | 400,00 | 1 | **400,00** | §5.7 |
| general 1.000,00 → 100,00 ×2 + anexo I 1.000,00 → 200,00 | 400,00 | 400,00 | 1 | **400,00** | §5.8 |
| general 2.000,00 → 200,00 | 200,00 | 200,00 | 2 | **100,00** | §6.1 |
| anexo I 1.500,00 → 300,00 + anexo I 1.500,00 → 300,00 | 600,00 | 400,00 | 2 | **200,00** | §6.2 |
| general 1.000,00 → 100,00 | 100,00 | 100,00 | 3 | **33,33** | §6.3 |
| general 1.000,00 → 100,00 | 100,00 | 100,00 | 0 → 1 | **100,00** | §6.4 |

## 3. Art. 32.11 — el 15 % sobre la base acotada en 9.000 euros

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_15_Percent_7000:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_15_Percent_7000:
  # Art. 32.11.1: «podrán deducir el 15 % de las cantidades satisfechas». Contribuyente nacido el
  # 1995-06-15: 31 años cumplidos al devengo de 2026-12-31 (menor de 36). 0,15 × 7.000,00 = 1.050,00,
  # por debajo de la base máxima de 9.000,00 y del tope de la deducción (1.350,00).
  definition result.amounts_satisfied equals $7,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $1,050.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Base_Maximum_10000:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Base_Maximum_10000:
  # Art. 32.11.1, párrafo segundo: «La base máxima de esta deducción será de 9.000 euros anuales».
  # Base = min(10.000,00; 9.000,00) = 9.000,00 → 0,15 × 9.000,00 = 1.350,00. Es el caso de control
  # del ADR 006 §12, que da el mismo 1.350,00 al céntimo.
  definition result.amounts_satisfied equals $10,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Under_Cap_8999_00:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Under_Cap_8999_00:
  # Un euro por debajo de la base máxima, para que el tope no pueda morder y el 15 % se vea entero:
  # 0,15 × 8.999,00 = 1.349,85.
  definition result.amounts_satisfied equals $8,999.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $1,349.85
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Boundary_8999_99:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Boundary_8999_99:
  # Frontera inferior del umbral de 9.000,00: 0,15 × 8.999,99 = 1.349,9985, que redondea al céntimo
  # más próximo mitad alejándose de cero → 1.350,00. La frontera no discrimina en la deducción
  # (ADR 003 §3.d.1); se documenta así porque es lo que manda la aritmética.
  definition result.amounts_satisfied equals $8,999.99
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Boundary_9000_00:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Boundary_9000_00:
  # Valor exacto de la base máxima: la ley dice «será de 9.000 euros», una base, no un umbral de
  # exclusión. Con 9.000,00 la base es 9.000,00 → 0,15 × 9.000,00 = 1.350,00.
  definition result.amounts_satisfied equals $9,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Boundary_9000_01:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Boundary_9000_01:
  # Frontera superior del umbral: un céntimo por encima de la base máxima, la base se queda en
  # 9.000,00 y no en 9.000,01 → 0,15 × 9.000,00 = 1.350,00.
  definition result.amounts_satisfied equals $9,000.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Zero_Amounts:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Zero_Amounts:
  # Suelo del umbral en $0,00: sin cantidades satisfechas no hay base y la deducción es 0,00 aunque
  # el contribuyente sea joven y cumpla el límite de renta.
  definition result.amounts_satisfied equals $0.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_One_Cent:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_One_Cent:
  # El otro extremo del suelo: 0,15 × 0,01 = 0,0015, que redondea a 0,00 (más cerca de 0,00 que de
  # 0,01). La deducción no queda en una fracción de céntimo ni en un importe negativo.
  definition result.amounts_satisfied equals $0.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Fifteen_Percent_Of_2000:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Fifteen_Percent_Of_2000:
  # El tipo es el 15 %, no el 16 % ni el 20 %: con 2.000,00 de cantidades el 15 % da 300,00 (el 16 %
  # daría 320,00 y el 20 % 400,00). Fija el valor exacto del porcentaje del precepto.
  definition result.amounts_satisfied equals $2,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Negative_Amounts:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Negative_Amounts:
  # negative_money. Unas cantidades satisfechas negativas están fuera del dominio del art. 32.11.1
  # («cantidades satisfechas»): ADR 003 §4.1 (regla de las deducciones de la Oleada 2) acota la base
  # en 0,00 y la deducción no puede ser negativa. 0,15 × 0,00 = 0,00.
  definition result.amounts_satisfied equals -$1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Negative_Amounts_Large:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Negative_Amounts_Large:
  # El mismo suelo con un importe negativo de signo grande: -20.000,00 no puede convertirse en una
  # deducción de -3.000,00 por el juego del tope de la base. Suelo en 0,00.
  definition result.amounts_satisfied equals -$20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Transitional_Deduction_Incompatible:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Transitional_Deduction_Incompatible:
  # Art. 32.11.3: la deducción es incompatible con las letras a) y b) de la disposición transitoria
  # 1.ª para quien adquirió o rehabilitó la vivienda antes del 1 de enero de 2013. Con todas las
  # demás condiciones cumplidas y 7.000,00 satisfechos (que solos darían 1.050,00), la deducción es
  # 0,00: el llamador afirma que el contribuyente sigue aplicando la DT 1.ª a)/b).
  definition result.amounts_satisfied equals $7,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals true
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Income_Limit_Fails:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Income_Limit_Fails:
  # Requisito del art. 32.11.4 («no exceda de 18.030 euros en tributación individual o de 30.050
  # euros en tributación conjunta, siempre que la base liquidable del ahorro ... no supere los 1.800
  # euros»), que llega resuelto como income_limit_met desde W2-LR-03. Con el requisito incumplido la
  # deducción es 0,00 aunque el contribuyente sea joven y haya satisfecho 7.000,00.
  definition result.amounts_satisfied equals $7,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals false
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Both_Blockers_No_Conflict:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Both_Blockers_No_Conflict:
  # Las dos condiciones de bloqueo a la vez (incompatibilidad de la DT 1.ª y fallo del límite de
  # renta) sobre la misma definición. AGENTS.md §1.2 y ADR 003 §4.3: las excepciones se encadenan
  # con label/exception, nunca son hermanas, así que concurrir no puede levantar un Conflict; la
  # consecuencia es única, 0,00, y no depende del orden en que el módulo las evalúe.
  definition result.amounts_satisfied equals $7,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals true
  definition result.income_limit_met equals false
  assertion result.young_home_investment_deduction = $0.00
```

## 4. Art. 32.12 — el 10 % con tope de 300 y el 20 % con tope de 400, por contrato

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_General_10_Percent_Singleton:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_General_10_Percent_Singleton:
  # Inciso primero: «El 10 % de las cantidades no subvencionadas satisfechas en el ejercicio, con el
  # límite anual de 300 € por contrato de arrendamiento ... con carácter general». Lista de un solo
  # elemento, vivienda fuera del anexo I: 0,10 × 1.000,00 = 100,00, por debajo del tope de 300;
  # total 100,00; un contribuyente con derecho → 100,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Small_Municipality_20_Percent:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Small_Municipality_20_Percent:
  # Inciso segundo: «El 20 % ... con el límite anual de 400 € por contrato ..., siempre y cuando la
  # vivienda habitual se encuentre situada en uno de los pequeños municipios enumerados en el anexo
  # I». Misma cantidad que §4.1: 0,20 × 1.000,00 = 200,00 (tope 400) → 200,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_General_Under_Cap_2999_00:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_General_Under_Cap_2999_00:
  # Un euro por debajo de la cantidad que agota el tope de 300 al 10 % (300 ÷ 0,10 = 3.000,00):
  # 0,10 × 2.999,00 = 299,90. Discrimina un módulo que aplique el tope antes del porcentaje.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $2,999.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $299.90
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_General_Boundary_2999_99:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_General_Boundary_2999_99:
  # Frontera inferior del tope de 300: 0,10 × 2.999,99 = 299,999 → 300,00 por redondeo al céntimo.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $2,999.99 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_General_Boundary_3000_00:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_General_Boundary_3000_00:
  # Valor exacto del tope de 300: 0,10 × 3.000,00 = 300,00, que no lo supera → 300,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $3,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_General_Boundary_3000_01:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_General_Boundary_3000_01:
  # Frontera superior del tope de 300: 0,10 × 3.000,01 = 300,001, acotado por «el límite anual de
  # 300 € por contrato de arrendamiento» → 300,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $3,000.01 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_General_Cap_Bites_5000:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_General_Cap_Bites_5000:
  # El tope mordiendo con holgura: 0,10 × 5.000,00 = 500,00 → «límite anual de 300 € por contrato»
  # → 300,00. Un módulo que ignore el tope devolvería 500,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $5,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Small_Under_Cap_1999_00:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Small_Under_Cap_1999_00:
  # Un euro por debajo de la cantidad que agota el tope de 400 al 20 % (400 ÷ 0,20 = 2.000,00):
  # 0,20 × 1.999,00 = 399,80.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,999.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $399.80
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Small_Boundary_1999_99:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Small_Boundary_1999_99:
  # Frontera inferior del tope de 400: 0,20 × 1.999,99 = 399,998 → 400,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,999.99 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Small_Boundary_2000_00:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Small_Boundary_2000_00:
  # Valor exacto del tope de 400: 0,20 × 2.000,00 = 400,00, que no lo supera → 400,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $2,000.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Small_Boundary_2000_01:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Small_Boundary_2000_01:
  # Frontera superior del tope de 400: 0,20 × 2.000,01 = 400,002, acotado por «el límite anual de
  # 400 € por contrato de arrendamiento» → 400,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $2,000.01 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Small_Cap_Bites_5000:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Small_Cap_Bites_5000:
  # El tope de 400 mordiendo con holgura: 0,20 × 5.000,00 = 1.000,00 → 400,00. El tope es un importe
  # de deducción, no una base: leerlo como base daría 0,20 × 400,00 = 80,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $5,000.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

## 5. Art. 32.12 — el tope total de la deducción (Manual de Renta 2025)

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Empty_List:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Empty_List:
  # empty_and_singleton_list, extremo inferior: sin ningún contrato de arrendamiento no hay
  # «cantidades no subvencionadas satisfechas» y la deducción es 0,00 con el resto de requisitos
  # cumplidos. La suma de una lista vacía no puede quedar indefinida.
  definition result.rental_contracts equals []
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Mixed_Under_Total_Cap:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Mixed_Under_Total_Cap:
  # Dos contratos con cada tipo de tope, sin llegar al total: el del anexo I al 20 % con tope de 400
  # (0,20 × 1.000,00 = 200,00) y el general al 10 % con tope de 300 (0,10 × 1.000,00 = 100,00).
  # Suma 300,00, por debajo de los 400 del total → 300,00. Prueba que el porcentaje y el tope los
  # elige el municipio de ESE contrato: si los dos fueran al 20 % la suma sería 400,00 y si los dos
  # fueran al 10 % sería 200,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }; LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Total_Cap_Exactly_400:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Total_Cap_Exactly_400:
  # Valor exacto del tope total: 0,10 × 2.000,00 = 200,00 (general, tope 300) + 0,20 × 1.000,00 =
  # 200,00 (anexo I, tope 400) = 400,00, que no excede de 400 → 400,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $2,000.00 -- housing_in_small_municipality: false }; LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Total_Cap_Just_Below_400:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Total_Cap_Just_Below_400:
  # Frontera inferior del tope total: 0,10 × 1.990,00 = 199,00 + 0,20 × 1.000,00 = 200,00 = 399,00,
  # que no lo alcanza → 399,00. La pareja §5.4/§5.5 fija el punto exacto en que el tope empieza a
  # morder: 399,00, 400,00 y 410,00 acotado.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,990.00 -- housing_in_small_municipality: false }; LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $399.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Total_Cap_Above_400:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Total_Cap_Above_400:
  # Frontera superior del tope total: 0,10 × 2.000,00 = 200,00 + 0,20 × 1.050,00 = 210,00 = 410,00
  # → acotado en 400,00. Un módulo que no implemente el tope total devolvería 410,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $2,000.00 -- housing_in_small_municipality: false }; LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,050.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Mixed_Total_Cap_Bites:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Mixed_Total_Cap_Bites:
  # El caso mixto del Manual de Renta 2025 con los dos tipos de contrato: 0,10 × 1.500,00 = 150,00
  # (general, tope 300) + 0,20 × 1.500,00 = 300,00 (anexo I, tope 400) = 450,00 → «la deducción
  # total aplicada no podrá exceder de 400 euros» → 400,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,500.00 -- housing_in_small_municipality: false }; LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,500.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Two_Small_Contracts_Absorbed_By_Total_Cap:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Two_Small_Contracts_Absorbed_By_Total_Cap:
  # Dos contratos en municipio del anexo I: 0,20 × 1.500,00 = 300,00 cada uno (los dos por debajo de
  # su tope de 400 y sumando 600,00) → tope total 400,00. Consecuencia del Manual que el cierre JSON
  # abre como duda: el tope de 400 «por contrato» queda absorbido por el tope de 400 de la deducción
  # total cuando todos los contratos son del anexo I.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,500.00 -- housing_in_small_municipality: true }; LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,500.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Three_Contracts_Sum_400:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Three_Contracts_Sum_400:
  # Tres contratos que suman exactamente el tope total sin que muerda ningún tope por contrato:
  # 0,10 × 1.000,00 = 100,00 (general) + 0,10 × 1.000,00 = 100,00 (general) + 0,20 × 1.000,00 =
  # 200,00 (anexo I) = 400,00 → 400,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }; LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }; LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

## 6. Art. 32.12 — prorrateo entre contribuyentes y blindaje del divisor

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Prorated_Between_Two:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Prorated_Between_Two:
  # «Cuando dos contribuyentes tengan derecho a la aplicación de la deducción, el importe total ...
  # se prorrateará por partes iguales en la declaración de cada uno de ellos». Total 0,10 × 2.000,00
  # = 200,00 → 200,00 ÷ 2 = 100,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $2,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.young_home_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Total_Capped_Then_Prorated:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Total_Capped_Then_Prorated:
  # El orden del reparto. Dos contratos del anexo I: 300,00 + 300,00 = 600,00 → tope total 400,00 →
  # «el importe total, sin exceder del límite establecido por contrato de arrendamiento, se
  # prorrateará por partes iguales»: 400,00 ÷ 2 = 200,00. Repartir contrato a contrato antes de
  # sumar daría 150,00 + 150,00 = 300,00, que es la lectura que este caso descarta; el comentario de
  # la spec congelada fija el mismo orden («el tope de 400 euros antes del reparto»).
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,500.00 -- housing_in_small_municipality: true }; LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,500.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.young_home_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Prorated_Between_Three:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Prorated_Between_Three:
  # Reparto entre tres con fracción de céntimo: 0,10 × 1.000,00 = 100,00 → 100,00 ÷ 3 = 33,333… →
  # 33,33 por redondeo único al céntimo (ADR 003 §3.c.1 y §3.d.1).
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.young_home_rent_deduction = $33.33
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Sharing_Zero_Divisor:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Sharing_Zero_Divisor:
  # zero_divisor. El texto solo prevé uno o dos contribuyentes con derecho («cuando dos
  # contribuyentes tengan derecho»), así que 0 está fuera de dominio; el enunciado del ticket blinda
  # el divisor con Integer.max of (n, 1) y el importe es el íntegro: 0,10 × 1.000,00 = 100,00 ÷ 1 =
  # 100,00. Sin el blindaje la división no estaría definida y el módulo rompería antes de devolver.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.young_home_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Sharing_Zero_Divisor_At_Total_Cap:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Sharing_Zero_Divisor_At_Total_Cap:
  # El mismo divisor a 0 con el tope total mordiendo: 300,00 + 300,00 = 600,00 → 400,00 ÷ 1 =
  # 400,00. Prueba que el blindaje del divisor no se salta ninguna de las dos acotaciones.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,500.00 -- housing_in_small_municipality: true }; LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,500.00 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Negative_Contract_Adds_Zero:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Negative_Contract_Adds_Zero:
  # negative_money por sumando (ADR 003 §4.1): un contrato con cantidad negativa aporta 0,00 y no
  # resta al otro. 0,10 × (−500,00) = −50,00 → suelo 0,00; 0,10 × 1.000,00 = 100,00; suma 100,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: -$500.00 -- housing_in_small_municipality: false }; LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Zero_Rent:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Zero_Rent:
  # Suelo del umbral en $0,00: un contrato sin cantidades satisfechas da 0,10 × 0,00 = 0,00 y la
  # deducción es 0,00 aunque el resto de requisitos se cumplan.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $0.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_One_Cent:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_One_Cent:
  # El otro extremo del suelo con el 20 %: 0,20 × 0,01 = 0,002 → 0,00 (más cerca de 0,00 que de 0,01).
  # No queda una fracción de céntimo ni un importe negativo.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $0.01 -- housing_in_small_municipality: true }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00
```

## 7. La frontera de los 36 años, al detalle del calendario

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Age_36_Exactly_At_Accrual:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Age_36_Exactly_At_Accrual:
  # boundary_dates: nacimiento |1990-12-31|, fin de mes y fin de año. Quien cumple 36 años el mismo
  # día del devengo ya no es «menor de 36 años a fecha de devengo» (art. 61.3.ª LIRPF y ADR 003
  # §1.1): 36 no es < 36. Con 7.000,00 satisfechos (solos darían 1.050,00) la deducción es 0,00.
  definition result.amounts_satisfied equals $7,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Age_35_Next_Day:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Age_35_Next_Day:
  # Un solo día de diferencia con §7.1: nacimiento |1991-01-01| → 35 años cumplidos al devengo de
  # 2026-12-31, que sí es < 36. La deducción vuelve a los 1.050,00. La pareja §7.1/§7.2 es la
  # frontera exacta del umbral de edad.
  definition result.amounts_satisfied equals $7,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $1,050.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Age_36_Mid_Month:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Age_36_Mid_Month:
  # 36 años cumplidos el 2026-06-15, antes del devengo de 2026-12-31: la edad cumplida es 36 y no
  # 35 → 0,00.
  definition result.amounts_satisfied equals $7,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Leap_Day_Birth:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Leap_Day_Birth:
  # boundary_dates: nacimiento el 29 de febrero de un año bisiesto (|1992-02-29|). En 2026, que no es
  # bisiesto, el aniversario se recorta al último día de febrero (art. 5.1 CC y ADR 003 §2.2) y la
  # edad cumplida al devengo es 34 (< 36) → 0,15 × 7.000,00 = 1.050,00. Un módulo que no recorte el
  # aniversario tropieza con «ambiguous date computation».
  definition result.amounts_satisfied equals $7,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $1,050.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Investment_Accrual_2028_02_29:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction
scope Test_W2LR10_Oracle_Investment_Accrual_2028_02_29:
  # El otro lado del calendario: devengo en un 29 de febrero real (|2028-02-29|). Nacido el
  # |1992-02-29|, el aniversario de 2028 sí existe y la edad es 36 → ya no es menor de 36 → 0,00.
  # Es la prueba de que la edad se mide contra el devengo y no contra el 31 de diciembre.
  definition result.amounts_satisfied equals $7,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

## 8. Art. 32.12 — los requisitos que anulan la deducción

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Age_36_Exactly_At_Accrual:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Age_36_Exactly_At_Accrual:
  # Art. 32.12.1.º: «Que el contribuyente no haya cumplido los 36 años de edad a la fecha de
  # devengo». Nacido el |1990-12-31| cumple 36 justo el día del devengo, así que ya los ha cumplido
  # → 0,00. La misma fecha que §7.1, para que se vea que las dos redacciones describen el mismo
  # conjunto.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Age_35_Next_Day:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Age_35_Next_Day:
  # Nacido el |1991-01-01|: 35 años al devengo de 2026-12-31, «no ha cumplido los 36» → se cumple el
  # requisito y la deducción es 0,10 × 1.000,00 = 100,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Leap_Day_Birth:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Leap_Day_Birth:
  # boundary_dates: nacido el |1992-02-29|, 34 años cumplidos al devengo de 2026-12-31 (aniversario
  # recortado al 28 de febrero) → 100,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Home_Investment_Incompatible:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Home_Investment_Incompatible:
  # Art. 32.12.4.º: «Que el contribuyente no tenga derecho durante el mismo periodo impositivo a
  # deducción alguna por inversión en vivienda habitual». Con el requisito incumplido la deducción
  # por arrendamiento es 0,00 aunque todo lo demás se cumpla y la cuantía sola daría 100,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals true
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Income_Limit_Fails:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Income_Limit_Fails:
  # Art. 32.12.5.º: los mismos 18.030 / 30.050 con base liquidable del ahorro máxima de 1.800 euros
  # del art. 32.11.4, resueltos por W2-LR-03 y recibidos como income_limit_met. Incumplido → 0,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Both_Blockers_No_Conflict:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Both_Blockers_No_Conflict:
  # Las dos condiciones de bloqueo a la vez sobre la misma definición (incompatibilidad del
  # art. 32.12.4.º y fallo del límite de renta del 32.12.5.º). AGENTS.md §1.2 y ADR 003 §4.3: se
  # encadenan con label/exception, nunca son hermanas; concurrir no puede levantar un Conflict y el
  # resultado es 0,00.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals true
  definition result.income_limit_met equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_Oracle_Rent_Every_Requirement_At_Once:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction
scope Test_W2LR10_Oracle_Rent_Every_Requirement_At_Once:
  # Todos los frenos a la vez (36 años cumplidos, deducción por inversión en vivienda aplicándose y
  # límite de renta incumplido) sobre una lista de dos contratos que solos darían 200,00 + 100,00 =
  # 300,00: 0,00 y sin Conflict entre las excepciones.
  definition result.rental_contracts equals [LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: true }; LaRioja_young_home_deductions.LaRiojaRentalContract { -- non_subsidised_rent_paid: $1,000.00 -- housing_in_small_municipality: false }]
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals true
  definition result.income_limit_met equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.young_home_rent_deduction = $0.00
```

## 9. Cobertura de fronteras y clases de borde

### 9.1 Umbrales del backlog

| Umbral | `u − 0,01` | `u` | `u + 0,01` | Otros puntos que discriminan |
| :--- | :--- | :--- | :--- | :--- |
| `$9,000.00` (base máxima del art. 32.11.1) | §3.4 (`$8,999.99`) | §3.5 (`$9,000.00`) | §3.6 (`$9,000.01`) | §3.3 (`$8,999.00` → 1.349,85), §3.2 (`$10,000.00`), §3.7 (`$0.00`), §3.8 (`$0.01`), §3.10 (`-$1,000.00`), §3.11 (`-$20,000.00`) |
| 36 años (arts. 32.11.1 y 32.12.1.º) | §7.2 y §8.2 (35 años, un día después del 36.º aniversario) | §7.1 y §8.1 (36 exactos el día del devengo) | §7.3 (36 cumplidos a mitad de año) | §7.4 y §8.3 (29 de febrero), §7.5 (devengo en 29 de febrero) |

### 9.2 Importes fijos del ticket (`fixed_amounts`)

| Importe | Porcentaje | `u − 0,01` | `u` | `u + 0,01` | Tope mordiendo |
| ---: | ---: | :--- | :--- | :--- | :--- |
| `$300.00` | 10 % | §4.4 (`$2,999.99`) | §4.5 (`$3,000.00`) | §4.6 (`$3,000.01`) | §4.3 (`$2,999.00` → 299,90), §4.7 (`$5,000.00`) |
| `$400.00` | 20 % | §4.9 (`$1,999.99`) | §4.10 (`$2,000.00`) | §4.11 (`$2,000.01`) | §4.8 (`$1,999.00` → 399,80), §4.12 (`$5,000.00`) |
| `$400.00` | tope total | §5.4 (`$399.00`) | §5.3 (`$400.00`) | §5.5 (`$410.00` → 400,00) | §5.6, §5.7, §5.8 |

### 9.3 Clases de entrada declaradas

| Clase | Evidencia literal | Casos |
| :--- | :--- | :--- |
| `negative_money` | `amounts_satisfied = -$1,000.00` y `-$20,000.00`; `non_subsidised_rent_paid: -$500.00` | §3.10, §3.11, §6.6 |
| `zero_divisor` | `taxpayers_sharing_deduction equals 0` | §6.4, §6.5 |
| `empty_and_singleton_list` | `rental_contracts equals []` y listas de un solo contrato | §5.1 (vacía) y §4.1, §4.2, §6.1 a §6.8 (unitarias) |
| `boundary_dates` | `|1990-12-31|` (fin de mes y de año), `|1992-02-29|` (29 de febrero bisiesto), `|2028-02-29|` (devengo bisiesto) | §7.1, §7.4, §7.5, §8.1, §8.3 |

### 9.4 Lo que este fichero no prueba, y por qué

- **La escala autonómica de La Rioja y la coherencia de la columna «cuota íntegra» del cuadro del
  BOE**, porque los arts. 32.11 y 32.12 no contienen ninguna escala ni cuota: solo un porcentaje y
  dos topes. El límite del tramo que pertenece al tramo inferior (ADR 003 §1.2) se prueba en
  `W2-LR-01` (`LaRioja_scale`).
- **Los límites de base liquidable de 18.030, 30.050 y 1.800 euros**, porque llegan resueltos como
  `income_limit_met` desde `W2-LR-03`; se prueba el efecto del booleano (§3.13, §8.5), no el cálculo
  del umbral.
- **El reparto en gananciales del art. 32.12.3.º**, porque la `catala-metadata` congelada lo reduce a
  `taxpayers_sharing_deduction` y el reparto por partes iguales del párrafo final del precepto coincide
  con el de §6.
- **Los hechos del llamador del §1.11** (residencia habitual en La Rioja, adquisición posterior al 1
  de enero de 2013, requisito patrimonial del art. 32.11.5, ganancia exenta por reinversión,
  titularidad del contrato con modelo del ITPAJD y justificación documental): no hay campo donde
  hacerlos fallar.
