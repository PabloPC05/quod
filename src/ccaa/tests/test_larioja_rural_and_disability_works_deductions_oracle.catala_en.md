> Using LaRioja_rural_and_disability_works_deductions

# Tests (Oracle) — W2-LR-15 Deducciones transitorias por segunda vivienda en el medio rural y por obras de adecuación de la vivienda habitual para personas con discapacidad (DT 1.ª c y d, DT 2.ª)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket
(`docs/ticket_reports/W2-LR-15__oracle.json`).

Texto fijado: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`), disposición transitoria primera c) —líneas 1845-1849—,
disposición transitoria primera d) —líneas 1851-1861— y disposición transitoria segunda —líneas
1873-1882—. La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/la_rioja.json`, con huella
`5b97abd21b77ff8dfc1448ddb767fb92b6d8000e21645ca6e6657c2b18a4071b`: dos *scope*
(`LaRiojaRuralSecondHomeDeduction` y `LaRiojaDisabilityHomeWorksDeduction`), cada uno con dos
entradas `money` y una salida `money`, más dos campos internos (`maximum_base` y `deduction_base`)
que no se aseveran porque son privados del *scope*.

## 0. Texto literal de los artículos (cita del BOE, sin resumir)

### DT 1.ª c) — líneas 1845-1849

```text
c) Deducción por adquisición o rehabilitación de segunda vivienda en el medio rural, siempre que la adquisición sea anterior al 1 de enero de 2013 o se hayan satisfecho cantidades para la rehabilitación de la misma con anterioridad a dicha fecha.

Los contribuyentes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja que adquieran o rehabiliten una vivienda que constituya su segunda residencia en cualquiera de los municipios que se relacionan en el anexo II de la presente ley, y siempre que dicho municipio sea diferente al de su vivienda habitual, podrán deducir el 8% de las cantidades invertidas durante el ejercicio para tal fin, con el límite anual de 450,76 euros. De esta deducción solo podrá beneficiarse una única vivienda distinta de la habitual por contribuyente.

Solo tendrán derecho a la presente deducción los contribuyentes que hubieran adquirido segunda vivienda en el medio rural antes del 1 de enero de 2013 o satisfecho cantidades para las obras de rehabilitación de la misma con anterioridad a dicha fecha, siempre que las mismas estén terminadas antes del 1 de enero de 2017.
```

### DT 1.ª d) — líneas 1851-1861

```text
d) Deducción por las cantidades invertidas durante el ejercicio en obras de adecuación de vivienda habitual en La Rioja para personas con discapacidad.

Siempre que se cumplan los requisitos para tener derecho a la deducción estatal de la disposición transitoria decimoctava, apartados 1.c) y 2, de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

1.º Las personas con discapacidad con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja podrán deducir el 15% de las cantidades satisfechas en obras de adecuación de aquella vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual. Se consideran obras de adecuación las definidas en el artículo 68.1.4.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, en su redacción vigente a 31 de diciembre de 2012.

2.º Solo tendrán derecho a la presente deducción los contribuyentes mencionados en los puntos anteriores que hubieran adquirido su vivienda habitual antes del 1 de enero de 2013 o satisfecho cantidades con anterioridad a dicha fecha para la construcción de la misma. En este último supuesto, salvo las ampliaciones excepcionales contempladas en la normativa del impuesto en vigor a 31 de diciembre de 2012, las obras deberán finalizar antes del plazo de cuatro años desde el inicio de la inversión, conforme al régimen de deducción aplicable en caso de construcción de vivienda habitual.

En todo caso, resultará necesario que el contribuyente hubiera practicado la deducción por inversión en vivienda habitual en un periodo impositivo devengado antes del 1 de enero de 2013, salvo que hubiera resultado de aplicación lo dispuesto en el artículo 68.1.2.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, en su redacción vigente a 31 de diciembre de 2012, relativo a los límites de la aplicación de la deducción por adquisición o rehabilitación de otras viviendas habituales anteriores y por la generación de una ganancia patrimonial exenta por reinversión, que impiden la práctica de la deducción por adquisición de la nueva en tanto no se superen los importes detallados en dicho artículo.

3.º Las obras e instalaciones de adecuación deberán ser certificadas mediante el correspondiente informe técnico emitido por órgano competente en la materia como necesarias para la accesibilidad y comunicación sensorial que faciliten el desenvolvimiento digno y adecuado de las personas con discapacidad.
```

### DT 2.ª — líneas 1873-1882

```text
###### Disposición transitoria segunda. Requisitos de aplicación de las deducciones autonómicas a aplicar sobre la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas, reguladas en la disposición transitoria primera.

1\. Para tener derecho a las deducciones autonómicas regulada en las letras a), b) y c) de la disposición transitoria primera, se exigirá el cumplimiento de todos los requisitos que establecía la normativa estatal reguladora del impuesto sobre la renta de las personas físicas en su redacción vigente a 31 de diciembre de 2012, para los conceptos de vivienda habitual, adquisición y rehabilitación de la misma; y elementos que integran la base de la deducción aplicable, así como sobre comprobación de la situación patrimonial del contribuyente al finalizar el periodo de la imposición. En todo caso, los criterios establecidos en la disposición transitoria decimoctava de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, sobre deducción por inversión en vivienda habitual serán de obligado cumplimiento.

2\. La base máxima anual de las deducciones autonómicas para adquisición de vivienda y de segunda vivienda en el medio rural, reguladas en las letras b) y c) de la disposición transitoria primera, vendrá constituida por el importe resultante de minorar la cantidad de 9.040 euros en aquellas cantidades que constituyan para el contribuyente la base de la deducción por inversión en vivienda habitual contemplada en la disposición transitoria decimoctava de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio. A estos efectos, en la consideración de la base de la deducción no se tendrá en cuenta lo que corresponda, en su caso, por las obras e instalaciones de adecuación efectuadas por las personas con discapacidad a que se refiere la normativa estatal reguladora del impuesto sobre la renta de las personas físicas.

3\. La base máxima anual conjunta de las deducciones por rehabilitación de vivienda habitual y por obras de adecuación de vivienda habitual para personas con discapacidad, reguladas en las letras a) y d) de la disposición transitoria primera, se establece en 9.040 euros.

4\. A los efectos de la aplicación de las deducciones previstas en la disposición transitoria primera, tendrá la consideración de «joven» aquel contribuyente que no haya cumplido los 36 años de edad a la finalización del periodo impositivo. Asimismo, para tener la condición de «persona con discapacidad» deberán cumplirse los requisitos establecidos en el artículo 72.1 del Real Decreto 439/2007, de 30 de marzo, por el que se aprueba el Reglamento del Impuesto sobre la Renta de las Personas Físicas y se modifica el Reglamento de Planes y Fondos de Pensiones, aprobado por Real Decreto 304/2004, de 20 de febrero.
```

Las cinco notas de consolidación de las líneas 1863-1871 (tres «Se modifica…» y dos «Téngase en
cuenta…») afectan a los apartados a) y b) y al apartado 3.º de la letra d) y no se copian aquí; el
texto que este ticket modela está completo arriba. Se citan sin el `>` inicial, como manda
`AGENTS.md`, cuando se mencionan.

## 1. La regla que este fichero deduce a mano del texto

### 1.1 Las dos fórmulas

```text
# DT 1.ª c) — segunda vivienda en el medio rural (8 %, con el tope anual de 450,76 euros):
maximum_base   = max($0.00, 9.040,00 - state_home_investment_deduction_base)   # DT 2.ª 2
deduction_base = min(amounts_invested, maximum_base)
rural_second_home_deduction = max($0.00, min(8 % × deduction_base, 450,76))    # DT 1.ª c)

# DT 1.ª d) — obras de adecuación de la vivienda habitual (15 %, base conjunta de 9.040,00 euros):
maximum_base   = max($0.00, 9.040,00 - transitional_rehabilitation_deduction_base)  # DT 2.ª 3
deduction_base = min(amounts_satisfied, maximum_base)
disability_home_works_deduction = max($0.00, 15 % × deduction_base)                 # DT 1.ª d).1.º
```

El suelo `$0` de cada fórmula es el de ADR 003 §4.1 (toda deducción en cuota es una minoración y su
importe nunca es negativo) y el suelo de cada resta es el de la misma regla aplicada a la base: la
letra c) no puede deducir sobre una base negativa y la letra d) tampoco.

### 1.2 El tope de 450,76 euros de la letra c)

«podrán deducir el 8 % de las cantidades invertidas durante el ejercicio para tal fin, **con el
límite anual de 450,76 euros**». El tope es un importe legal en `money` y se aplica a la deducción,
no a la base: es el importe que el Manual de Renta 2025 publica como «El límite máximo de deducción
aplicable es de 450,76 euros anuales». La frontera se alcanza con 5.634,50 euros invertidos
(5.634,50 × 0,08 = 450,76 exactos), de modo que por debajo del tope la deducción es proporcional
(5.634,00 × 0,08 = 450,72) y por encima nunca pasa de 450,76 (§3).

### 1.3 La base de 9.040 euros, y por qué es distinta en las dos letras

- **Letra c) (DT 2.ª 2)**: «La base máxima anual de las deducciones autonómicas para adquisición de
  vivienda y de segunda vivienda en el medio rural, reguladas en las letras b) y c) … vendrá
  constituida por el importe resultante de minorar la cantidad de 9.040 euros en aquellas cantidades
  que constituyan para el contribuyente la base de la deducción por inversión en vivienda habitual
  contemplada en la disposición transitoria decimoctava». Es la misma base que la letra b) (W2-LR-14):
  9.040,00 minorados en la base estatal, que llega ya resuelta desde W1-16.
- **Letra d) (DT 2.ª 3)**: «La base máxima anual **conjunta** de las deducciones por rehabilitación
  de vivienda habitual y por obras de adecuación de vivienda habitual para personas con
  discapacidad, reguladas en las letras a) y d) …, se establece en 9.040 euros». Aquí la base no se
  minora en la base estatal, sino en la base que ya consumió la letra a) —que es
  `transitional_rehabilitation_deduction_base`, publicada por W2-LR-14—: las dos letras juntas no
  pueden pasar de 9.040,00, y lo que la letra a) gastó lo pierde la d).

Las dos lecturas se prueban por separado y con los mismos tres puntos de frontera (§4, §5, §8 y §9):
el umbral `$9,040.00` aparece como cantidad invertida o satisfecha y como base ya consumida.

### 1.4 Redondeo

Una sola conversión a `money` por magnitud legal y al céntimo más próximo, mitad al alza
(ADR 003 §3.c.1 y §3.d.1: es lo que reproduce las seis cifras oficiales del Manual de Renta 2025).
Con dos decimales el redondeo se ve en los dos tipos:

| Tipo | Cantidad | Producto exacto | Redondeo | Esperado |
| :--- | ---: | ---: | :--- | ---: |
| 8 % | $0.06 | 0,0048 | por debajo de medio céntimo | $0.00 |
| 8 % | $0.07 | 0,0056 | por encima de medio céntimo | $0.01 |
| 8 % | $1,234.56 | 98,7648 | por encima de medio céntimo | $98.76 |
| 8 % | $1,234.57 | 98,7656 | por encima de medio céntimo | $98.77 |
| 15 % | $0.03 | 0,0045 | por debajo de medio céntimo | $0.00 |
| 15 % | $0.10 | 0,0150 | mitad exacta, al alza | $0.02 |
| 15 % | $0.13 | 0,0195 | por encima de medio céntimo | $0.02 |
| 15 % | $1,234.56 | 185,1840 | por debajo de medio céntimo | $185.18 |
| 15 % | $1,234.58 | 185,1870 | por encima de medio céntimo | $185.19 |
| 15 % | $40.10 | 6,0150 | mitad exacta, al alza | $6.02 |

El `$0.10` del 15 % y el `$40.10` son los dos únicos casos que caen exactamente en medio céntimo:
`0,15 × 0,10 = 0,015` y `0,15 × 40,10 = 6,015`. Truncar daría `$0.01` y `$6.01`, y el texto no
manda truncar: ADR 003 §3.e.1 reserva el truncamiento al art. 80.2 LIRPF. Con el 8 % no existe
ningún importe de dos decimales que caiga en medio céntimo (`0,08 × b` con `b` en céntimos solo vale
`k + 0,5` si `b` tiene cuatro decimales), así que el redondeo del 8 % se fija con los cuatro casos de
la tabla, no con una mitad exacta.

### 1.5 Los umbrales y sus puntos de frontera

| Umbral del BOE | Precepto | `u - 0,01` | `u` | `u + 0,01` | Casos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $9,040.00 — base máxima de la letra c) | DT 2.ª 2 | $9,039.99 | $9,040.00 | $9,040.01 | §4 (cantidades invertidas) y §5 (base estatal) |
| $9,040.00 — base conjunta de las letras a) y d) | DT 2.ª 3 | $9,039.99 | $9,040.00 | $9,040.01 | §9.2 (base de rehabilitación ya consumida) |
| $9,040.00 — cantidades satisfechas de la letra d) | DT 1.ª d).1.º con DT 2.ª 3 | $9,039.99 | $9,040.00 | $9,040.01 | §8 |
| $450.76 — límite anual de la letra c) | DT 1.ª c) | el punto representable inmediatamente inferior: $450.72 (5.634,00 × 8 %); 450,75 no es el 8 % de ningún importe de dos decimales | $450.76 (5.634,50 × 8 %) | tope activo: 5.635,00 × 8 % = 450,80 → 450,76 | §3 |
| $0.00 de cada entrada | ADR 003 §4.1 | — | $0.00 | $0.01 | §2 (los dos primeros casos) y §7 (los dos primeros casos) |

El umbral `$9,040.00` del backlog es a la vez cantidad y base, y por eso se prueba en los dos
papeles. En la letra c) la frontera no puede cambiar el resultado por el lado de la cantidad —el tope
de 450,76 ya se alcanza con 5.634,50, dos veces por debajo de 9.040— y por eso §4 asevera el tope
también en los tres puntos; la frontera que sí cambia el resultado es la de la base estatal (§5), que
deja la base máxima en 0,00 al llegar a 9.040,00. En la letra d) la cantidad satisfecha tampoco
cambia nada por encima de la base máxima, así que la frontera útil vuelve a ser la base consumida
(§9).

### 1.6 Qué no puede probar este fichero y por qué

- **Residencia habitual, a efectos fiscales, en La Rioja**: la resuelve el llamador antes de invocar
  cualquier *scope* de la comunidad (ADR 006 §14); ninguno de los dos *scope* declara una entrada de
  residencia y aquí no se simula.
- **Los hechos del llamador de la letra c)**: que el municipio esté en el anexo II y sea distinto del
  de la vivienda habitual, que la vivienda sea segunda residencia, que se haya adquirido antes del 1
  de enero de 2013 o satisfecho cantidades para su rehabilitación antes de esa fecha con obras
  terminadas antes del 1 de enero de 2017, que la deducción se aplique a una única vivienda distinta
  de la habitual por contribuyente y el requisito patrimonial de la DT 2.ª 1. No hay entrada que los
  represente.
- **Los hechos del llamador de la letra d)**: la condición legal de persona con discapacidad del art.
  72.1 RIRPF (DT 2.ª 4), los requisitos de la DT 18.ª 1.c) y 2 de la LIRPF, la adquisición de la
  vivienda habitual antes del 1 de enero de 2013 o las cantidades satisfechas antes de esa fecha con
  las obras terminadas en el plazo de cuatro años, la deducción practicada en un periodo devengado
  antes de esa fecha con la salvedad del art. 68.1.2.º y el informe técnico del órgano competente del
  apartado 3.º. Igual que arriba, no son entradas del *scope*.
- **La exclusión de las obras de adecuación en la base estatal**: la DT 2.ª 2 añade que «en la
  consideración de la base de la deducción no se tendrá en cuenta lo que corresponda, en su caso, por
  las obras e instalaciones de adecuación efectuadas por las personas con discapacidad». Ese ajuste
  entra ya hecho en `state_home_investment_deduction_base` (W1-16) y aquí no se puede verificar.
- **La escala autonómica y la columna «cuota íntegra»**: este ticket no es un tramo de escala sino una
  deducción «a aplicar sobre la cuota íntegra autonómica» (encabezamiento de la DT 1.ª y de la DT
  2.ª), de modo que ADR 003 §1.2 no tiene aquí tabla que contrastar; la escala riojana es el ticket
  `LaRioja_scale`. Por la misma razón no hay una escala de tramos cuyos límites pertenezcan al tramo
  inferior.
- **La cadena de excepciones `label` / `exception`**: las dos letras tienen un solo tipo cada una
  —8 % y 15 %— y no hay dos supuestos que puedan concurrir sobre la misma magnitud, así que no hay
  prelación que probar. El reparto entre las letras a) y d) no es una excepción sino una base común
  minorada (DT 2.ª 3), y se prueba en §9. Escribir aquí una excepción hermana o una condición
  negativa sería el atajo que prohíbe `AGENTS.md` §1.2.
- **Divisores y prorrateos**: ninguna de las dos interfaces divide por nada ni reparte entre
  cotitulares, así que el ticket no declara `zero_divisor` ni `zero_divisor_fields`.

### 1.7 Las clases de borde declaradas y su evidencia

| Clase | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | importes negativos literales: `-$1,234.56` en el primer caso de §6 y de §10 (cantidad invertida y cantidad satisfecha negativas, que el suelo de ADR 003 §4.1 deja en `$0.00`) y `-$1,000.00` en el segundo caso de §6 y de §10 (bases ya consumidas negativas) |
| `empty_and_singleton_list` | declarada por el backlog, pero **no hay extremo que ejercer**: la `catala-metadata` congelada de este módulo no declara ninguna entrada de tipo lista, así que ni la lista vacía `[]` ni la lista unitaria `[$0.00]` tienen un campo donde entrar. La nota del primer caso de §6 lo deja escrito y el cierre JSON lo eleva como duda de backlog |
| `zero_divisor` | no declarada; aun así `state_home_investment_deduction_base` y `transitional_rehabilitation_deduction_base` se llevan a `$0.00` en §2, §5.1, §7 y §9.1 (es el punto que deja la base máxima íntegra) |
| `boundary_dates` | no declarada y no aplicable: ningún *input* de las dos interfaces es una fecha; los plazos de 2013 y de cuatro años son hechos del llamador |

## 2. Letra c): el 8 % sobre la base íntegra

Base estatal `$0.00`, luego `maximum_base = 9.040,00` y solo acota la cantidad invertida; el tope de
450,76 no llega a activarse.

| Cantidades invertidas | 8 % exacto | Redondeo al céntimo | Esperado |
| ---: | ---: | :--- | ---: |
| 0,00 | 0,0000 | cero | $0.00 |
| 0,01 | 0,0008 | por debajo de medio céntimo | $0.00 |
| 0,06 | 0,0048 | por debajo de medio céntimo | $0.00 |
| 0,07 | 0,0056 | por encima de medio céntimo | $0.01 |
| 1.000,00 | 80,0000 | exacto | $80.00 |
| 1.234,56 | 98,7648 | por encima de medio céntimo | $98.76 |
| 1.234,57 | 98,7656 | por encima de medio céntimo | $98.77 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_Zero_00:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_Zero_00:
  # Punto $0 de la entrada: 8 % × 0,00 = 0,00 y el suelo de ADR 003 §4.1 lo deja en $0.00.
  definition result.amounts_invested equals $0.00
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_One_Cent:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_One_Cent:
  # Punto $0.01: 8 % × 0,01 = 0,0008, que no llega a medio céntimo → $0.00 (no $0.01).
  definition result.amounts_invested equals $0.01
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_Six_Cents:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_Six_Cents:
  # 8 % × 0,06 = 0,0048, por debajo de medio céntimo → $0.00.
  definition result.amounts_invested equals $0.06
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_Seven_Cents:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_Seven_Cents:
  # 8 % × 0,07 = 0,0056, por encima de medio céntimo → $0.01: el primer céntimo de deducción.
  definition result.amounts_invested equals $0.07
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_One_Thousand:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_One_Thousand:
  # DT 1.ª c): 8 % × 1.000,00 = 80,00, muy por debajo del tope anual de 450,76.
  definition result.amounts_invested equals $1,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_1234_56:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_1234_56:
  # 8 % × 1.234,56 = 98,7648 → $98.76 (un solo redondeo al final, ADR 003 §3.d.1).
  definition result.amounts_invested equals $1,234.56
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $98.76
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_1234_57:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_1234_57:
  # Un céntimo más de inversión: 8 % × 1.234,57 = 98,7656 → $98.77 y no $98.76.
  definition result.amounts_invested equals $1,234.57
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $98.77
```

## 3. Letra c): el tope anual de 450,76 euros

«con el límite anual de 450,76 euros». El tope se alcanza con 5.634,50 euros invertidos
(5.634,50 × 0,08 = 450,76 exactos); por debajo la deducción es proporcional y por encima se queda en
el tope.

| Cantidades invertidas | 8 % exacto | Esperado |
| ---: | ---: | ---: |
| 5.634,00 | 450,7200 | $450.72 |
| 5.634,50 | 450,7600 | $450.76 |
| 5.635,00 | 450,8000 | $450.76 |
| 50.000,00 | 723,2000 | $450.76 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Cap_Below_5634_00:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Cap_Below_5634_00:
  # u − 0,50 del tope: 8 % × 5.634,00 = 450,72, todavía proporcional y por debajo de 450,76.
  definition result.amounts_invested equals $5,634.00
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.72
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Cap_Exact_5634_50:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Cap_Exact_5634_50:
  # u del tope: 8 % × 5.634,50 = 450,76 exactos, el límite anual de la letra c) sin pasarlo.
  definition result.amounts_invested equals $5,634.50
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.76
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Cap_Above_5635_00:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Cap_Above_5635_00:
  # u + 0,50 del tope: 8 % × 5.635,00 = 450,80 y el tope lo recorta a $450.76.
  definition result.amounts_invested equals $5,635.00
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.76
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Cap_Far_Above_50000_00:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Cap_Far_Above_50000_00:
  # 50.000,00 invertidos: la base ya es la máxima (9.040,00), 8 % × 9.040,00 = 723,20 y el tope
  # deja $450.76. Es el importe máximo de la deducción en cualquier caso.
  definition result.amounts_invested equals $50,000.00
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.76
```

## 4. Letra c): el umbral de 9.040,00 en la cantidad invertida

Los tres puntos del umbral del backlog sobre `amounts_invested` con la base estatal a `$0.00`. El
tope de 450,76 ya está activo en los tres, así que la aserción fija que 9.040 euros es la base máxima
—la deducción no crece con la inversión— y no un umbral que cambie la deducción: 9.039,99 y 9.040,01
invertidos dan el mismo tope que 9.040,00 exactos.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_Base_Max_Minus:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_Base_Max_Minus:
  # u − 0,01 de la base máxima: 8 % × 9.039,99 = 723,1992 → tope → $450.76.
  definition result.amounts_invested equals $9,039.99
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.76
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_Base_Max_Exact:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_Base_Max_Exact:
  # u: 8 % × 9.040,00 = 723,20 → tope → $450.76.
  definition result.amounts_invested equals $9,040.00
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.76
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_Base_Max_Plus:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Amounts_Base_Max_Plus:
  # u + 0,01: la base no pasa de 9.040,00, 8 % × 9.040,00 = 723,20 → tope → $450.76.
  definition result.amounts_invested equals $9,040.01
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $450.76
```

## 5. Letra c): el umbral de 9.040,00 en la base estatal (la base máxima)

La DT 2.ª 2 minora 9.040 euros en la base estatal. Esta es la frontera que sí cambia el resultado:
mientras quede base, la deducción se calcula sobre lo invertido; cuando la base estatal llega a
9.040,00 no queda nada que deducir.

### 5.1 La base estatal todavía no acota

| Base estatal | Base máxima | Cantidades invertidas | 8 % | Esperado |
| ---: | ---: | ---: | ---: | ---: |
| 8.500,00 | 540,00 | 1.000,00 | 43,2000 | $43.20 |
| 8.500,00 | 540,00 | 400,00 | 32,0000 | $32.00 |
| 8.500,00 | 540,00 | 540,00 | 43,2000 | $43.20 |
| 8.500,00 | 540,00 | 540,01 | 43,2000 | $43.20 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_Binds:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_Binds:
  # Base máxima = 9.040,00 − 8.500,00 = 540,00; se invirtieron 1.000,00, así que la base de la
  # deducción es 540,00 y 8 % × 540,00 = 43,20 → $43.20.
  definition result.amounts_invested equals $1,000.00
  definition result.state_home_investment_deduction_base equals $8,500.00
  assertion result.rural_second_home_deduction = $43.20
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_Does_Not_Bind:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_Does_Not_Bind:
  # Misma base máxima (540,00) con 400,00 invertidos: acota la inversión, no la base,
  # 8 % × 400,00 = 32,00 → $32.00.
  definition result.amounts_invested equals $400.00
  definition result.state_home_investment_deduction_base equals $8,500.00
  assertion result.rural_second_home_deduction = $32.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_Equal_540_00:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_Equal_540_00:
  # Inversión igual a la base máxima: 8 % × 540,00 = 43,20 → $43.20, el mismo importe que
  # invirtiendo más.
  definition result.amounts_invested equals $540.00
  definition result.state_home_investment_deduction_base equals $8,500.00
  assertion result.rural_second_home_deduction = $43.20
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_One_Cent_Above:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_One_Cent_Above:
  # Un céntimo por encima de la base máxima (540,01 invertidos): la base sigue siendo 540,00 y
  # 8 % × 540,00 = 43,20 → $43.20.
  definition result.amounts_invested equals $540.01
  definition result.state_home_investment_deduction_base equals $8,500.00
  assertion result.rural_second_home_deduction = $43.20
```

### 5.2 La base máxima se agota

| Base estatal | Base máxima | Cantidades invertidas | 8 % | Esperado |
| ---: | ---: | ---: | ---: | ---: |
| 8.999,99 | 40,01 | 1.000,00 | 3,2008 | $3.20 |
| 9.000,00 | 40,00 | 1.000,00 | 3,2000 | $3.20 |
| 9.000,01 | 39,99 | 1.000,00 | 3,1992 | $3.20 |
| 9.039,99 | 0,01 | 1.000,00 | 0,0008 | $0.00 |
| 9.040,00 | 0,00 | 1.000,00 | 0,0000 | $0.00 |
| 9.040,01 | 0,00 (suelo) | 1.000,00 | 0,0000 | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_8999_99:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_8999_99:
  # Base máxima = 9.040,00 − 8.999,99 = 40,01; 8 % × 40,01 = 3,2008 → $3.20.
  definition result.amounts_invested equals $1,000.00
  definition result.state_home_investment_deduction_base equals $8,999.99
  assertion result.rural_second_home_deduction = $3.20
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_9000_00:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_9000_00:
  # Base máxima = 40,00 exactos; 8 % × 40,00 = 3,20 → $3.20.
  definition result.amounts_invested equals $1,000.00
  definition result.state_home_investment_deduction_base equals $9,000.00
  assertion result.rural_second_home_deduction = $3.20
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_9000_01:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_9000_01:
  # Base máxima = 39,99; 8 % × 39,99 = 3,1992 → $3.20.
  definition result.amounts_invested equals $1,000.00
  definition result.state_home_investment_deduction_base equals $9,000.01
  assertion result.rural_second_home_deduction = $3.20
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_Max_Minus:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_Max_Minus:
  # u − 0,01 de la base estatal: queda 0,01 de base máxima y 8 % × 0,01 = 0,0008 → $0.00.
  definition result.amounts_invested equals $1,000.00
  definition result.state_home_investment_deduction_base equals $9,039.99
  assertion result.rural_second_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_Max_Exact:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_Max_Exact:
  # u: base estatal de 9.040,00, base máxima 0,00 y la deducción es $0.00.
  definition result.amounts_invested equals $1,000.00
  definition result.state_home_investment_deduction_base equals $9,040.00
  assertion result.rural_second_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_Max_Plus:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_State_Base_Max_Plus:
  # u + 0,01: la resta da −0,01 y el suelo de ADR 003 §4.1 deja la base máxima en 0,00 → $0.00
  # (sin el suelo, 8 % × −0,01 = −0,0008 tampoco llegaría a un céntimo negativo, pero la base no
  # puede ser negativa).
  definition result.amounts_invested equals $1,000.00
  definition result.state_home_investment_deduction_base equals $9,040.01
  assertion result.rural_second_home_deduction = $0.00
```

## 6. Letra c): importes negativos

Una cantidad invertida o una base son datos del llamador; si llegan negativos, la deducción no puede
ser negativa (ADR 003 §4.1: «toda deducción en cuota … su importe nunca es negativo»).

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Negative_Amounts:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Negative_Amounts:
  # negative_money: cantidad invertida negativa literal −1.234,56; 8 % × (−1.234,56) = −98,7648 y
  # el suelo deja la deducción en $0.00, no en un importe negativo.
  # empty_and_singleton_list (clase declarada por el backlog): la interfaz congelada de este módulo
  # no declara ninguna entrada de tipo lista, así que ni la lista vacía [] ni la unitaria [$0.00]
  # tienen un campo donde entrar; la clase no tiene extremo que ejercer y se eleva en el cierre.
  definition result.amounts_invested equals -$1,234.56
  definition result.state_home_investment_deduction_base equals $0.00
  assertion result.rural_second_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Rural_Negative_State_Base:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaRuralSecondHomeDeduction
scope Test_Oracle_LaRioja_W2LR15_Rural_Negative_State_Base:
  # Base estatal negativa (−1.000,00): la lectura literal de la DT 2.ª 2 da 9.040,00 − (−1.000,00)
  # = 10.040,00 y una lectura que además acote la base máxima en los 9.040,00 del precepto da
  # 9.040,00; con 1.000,00 invertidos las dos lecturas dan la misma base (1.000,00) y el mismo
  # importe: 8 % × 1.000,00 = 80,00 → $80.00. Por eso la aserción no distingue entre las dos.
  definition result.amounts_invested equals $1,000.00
  definition result.state_home_investment_deduction_base equals -$1,000.00
  assertion result.rural_second_home_deduction = $80.00
```

## 7. Letra d): el 15 % sobre la base íntegra

Base de rehabilitación ya consumida `$0.00`, luego `maximum_base = 9.040,00` y solo acota la cantidad
satisfecha en obras.

| Cantidades satisfechas | 15 % exacto | Redondeo al céntimo | Esperado |
| ---: | ---: | :--- | ---: |
| 0,00 | 0,0000 | cero | $0.00 |
| 0,01 | 0,0015 | por debajo de medio céntimo | $0.00 |
| 0,03 | 0,0045 | por debajo de medio céntimo | $0.00 |
| 0,10 | 0,0150 | mitad exacta, al alza | $0.02 |
| 0,13 | 0,0195 | por encima de medio céntimo | $0.02 |
| 1.000,00 | 150,0000 | exacto | $150.00 |
| 2.500,00 | 375,0000 | exacto | $375.00 |
| 1.234,56 | 185,1840 | por debajo de medio céntimo | $185.18 |
| 1.234,58 | 185,1870 | por encima de medio céntimo | $185.19 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Zero_00:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Zero_00:
  # Punto $0 de la entrada con la base conjunta sin consumir: 15 % × 0,00 = 0,00 → $0.00.
  definition result.amounts_satisfied equals $0.00
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_One_Cent:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_One_Cent:
  # Punto $0.01: 15 % × 0,01 = 0,0015, por debajo de medio céntimo → $0.00.
  definition result.amounts_satisfied equals $0.01
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Three_Cents:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Three_Cents:
  # 15 % × 0,03 = 0,0045, por debajo de medio céntimo → $0.00.
  definition result.amounts_satisfied equals $0.03
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Ten_Cents:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Ten_Cents:
  # 15 % × 0,10 = 0,015 exactos: mitad de céntimo al alza → $0.02 (truncar daría $0.01).
  definition result.amounts_satisfied equals $0.10
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Thirteen_Cents:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Thirteen_Cents:
  # 15 % × 0,13 = 0,0195, por encima de medio céntimo → $0.02.
  definition result.amounts_satisfied equals $0.13
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_One_Thousand:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_One_Thousand:
  # DT 1.ª d).1.º: 15 % × 1.000,00 = 150,00 → $150.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_2500_00:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_2500_00:
  # 15 % × 2.500,00 = 375,00 → $375.00 (la letra d) no tiene tope propio: su límite es la base).
  definition result.amounts_satisfied equals $2,500.00
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $375.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_1234_56:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_1234_56:
  # 15 % × 1.234,56 = 185,184 → $185.18 (no $185.19).
  definition result.amounts_satisfied equals $1,234.56
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $185.18
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_1234_58:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_1234_58:
  # 15 % × 1.234,58 = 185,187 → $185.19.
  definition result.amounts_satisfied equals $1,234.58
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $185.19
```

## 8. Letra d): el umbral de 9.040,00 en las obras satisfechas

La letra d) no tiene tope propio en euros: lo que la limita es la base máxima conjunta de la DT 2.ª 3.
Con la base de rehabilitación a `$0.00` los tres puntos del umbral del backlog sobre
`amounts_satisfied` dan la misma deducción que 9.040,00 exactos, porque la base no pasa de 9.040,00:
15 % × 9.040,00 = 1.356,00.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Base_Max_Minus:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Base_Max_Minus:
  # u − 0,01: 15 % × 9.039,99 = 1.355,9985 → $1,356.00.
  definition result.amounts_satisfied equals $9,039.99
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Base_Max_Exact:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Base_Max_Exact:
  # u: 15 % × 9.040,00 = 1.356,00 exactos → $1,356.00.
  definition result.amounts_satisfied equals $9,040.00
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Base_Max_Plus:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Amounts_Base_Max_Plus:
  # u + 0,01: la base de la deducción es 9.040,00 y 15 % × 9.040,00 = 1.356,00 → $1,356.00.
  definition result.amounts_satisfied equals $9,040.01
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $1,356.00
```

## 9. Letra d): la base conjunta de 9.040,00 y lo que ya consumió la letra a)

La DT 2.ª 3 fija en 9.040 euros la base máxima anual **conjunta** de las letras a) y d). Con la base
de rehabilitación ya consumida a 6.040,00 la letra d) dispone de 3.000,00; si la rehabilitación llegó
a 9.040,00 no queda nada. Es el caso que el módulo no puede resolver solo: recibe la base de W2-LR-14.

### 9.1 La base consumida acota

| Base de rehabilitación | Base disponible | Obras satisfechas | 15 % | Esperado |
| ---: | ---: | ---: | ---: | ---: |
| 5.000,00 | 4.040,00 | 6.000,00 | 606,0000 | $606.00 |
| 6.040,00 | 3.000,00 | 3.500,00 | 450,0000 | $450.00 |
| 6.041,00 | 2.999,00 | 3.500,00 | 449,8500 | $449.85 |
| 6.041,01 | 2.998,99 | 3.500,00 | 449,8485 | $449.85 |
| 8.999,90 | 40,10 | 1.000,00 | 6,0150 (mitad al alza) | $6.02 |
| 9.000,00 | 40,00 | 1.000,00 | 6,0000 | $6.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_5000_00:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_5000_00:
  # Base disponible = 9.040,00 − 5.000,00 = 4.040,00; 15 % × 4.040,00 = 606,00 → $606.00
  # (la base acota los 6.000,00 satisfechos).
  definition result.amounts_satisfied equals $6,000.00
  definition result.transitional_rehabilitation_deduction_base equals $5,000.00
  assertion result.disability_home_works_deduction = $606.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_6040_00:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_6040_00:
  # Base disponible = 3.000,00; 15 % × 3.000,00 = 450,00 → $450.00.
  definition result.amounts_satisfied equals $3,500.00
  definition result.transitional_rehabilitation_deduction_base equals $6,040.00
  assertion result.disability_home_works_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_6041_00:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_6041_00:
  # Un euro más de base consumida: disponible 2.999,00 y 15 % × 2.999,00 = 449,85 → $449.85.
  definition result.amounts_satisfied equals $3,500.00
  definition result.transitional_rehabilitation_deduction_base equals $6,041.00
  assertion result.disability_home_works_deduction = $449.85
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_6041_01:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_6041_01:
  # Un céntimo más: disponible 2.998,99 y 15 % × 2.998,99 = 449,8485 → $449.85.
  definition result.amounts_satisfied equals $3,500.00
  definition result.transitional_rehabilitation_deduction_base equals $6,041.01
  assertion result.disability_home_works_deduction = $449.85
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_8999_90:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_8999_90:
  # Base disponible = 40,10; 15 % × 40,10 = 6,015 exactos → mitad al alza → $6.02 (truncar daría
  # $6.01). Es el caso que separa el redondeo legal del truncamiento en la letra d).
  definition result.amounts_satisfied equals $1,000.00
  definition result.transitional_rehabilitation_deduction_base equals $8,999.90
  assertion result.disability_home_works_deduction = $6.02
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_9000_00:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_9000_00:
  # Base disponible = 40,00; 15 % × 40,00 = 6,00 → $6.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.transitional_rehabilitation_deduction_base equals $9,000.00
  assertion result.disability_home_works_deduction = $6.00
```

### 9.2 El umbral de 9.040,00 de la base conjunta

| Base de rehabilitación | Base disponible | Obras satisfechas | 15 % | Esperado |
| ---: | ---: | ---: | ---: | ---: |
| 9.039,99 | 0,01 | 1.000,00 | 0,0015 | $0.00 |
| 9.040,00 | 0,00 | 1.000,00 | 0,0000 | $0.00 |
| 9.040,01 | 0,00 (suelo) | 1.000,00 | 0,0000 | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_Max_Minus:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_Max_Minus:
  # u − 0,01 de la base conjunta: queda 0,01 y 15 % × 0,01 = 0,0015 → $0.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.transitional_rehabilitation_deduction_base equals $9,039.99
  assertion result.disability_home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_Max_Exact:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_Max_Exact:
  # u: la letra a) consumió los 9.040,00 de la base conjunta y la letra d) no deduce nada → $0.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.transitional_rehabilitation_deduction_base equals $9,040.00
  assertion result.disability_home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_Max_Plus:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Rehab_Base_Max_Plus:
  # u + 0,01: la resta da −0,01 y el suelo de ADR 003 §4.1 impide que la letra d) reviva con una
  # base negativa: $0.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.transitional_rehabilitation_deduction_base equals $9,040.01
  assertion result.disability_home_works_deduction = $0.00
```

## 10. Letra d): importes negativos

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Negative_Amounts:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Negative_Amounts:
  # negative_money: obras satisfechas negativas literales −1.234,56; 15 % × (−1.234,56) = −185,184
  # y el suelo deja la deducción en $0.00.
  definition result.amounts_satisfied equals -$1,234.56
  definition result.transitional_rehabilitation_deduction_base equals $0.00
  assertion result.disability_home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR15_Works_Negative_Rehab_Base:
  output result scope LaRioja_rural_and_disability_works_deductions.LaRiojaDisabilityHomeWorksDeduction
scope Test_Oracle_LaRioja_W2LR15_Works_Negative_Rehab_Base:
  # Base consumida negativa (−1.000,00): la lectura literal da 10.040,00 de base disponible y una
  # lectura acotada en los 9.040,00 del precepto da 9.040,00; con 1.000,00 satisfechos las dos dan
  # 1.000,00 de base y 15 % × 1.000,00 = 150,00 → $150.00, así que la aserción no distingue.
  definition result.amounts_satisfied equals $1,000.00
  definition result.transitional_rehabilitation_deduction_base equals -$1,000.00
  assertion result.disability_home_works_deduction = $150.00
```

## 11. Cobertura del fichero

| Elemento | Dónde |
| :--- | :--- |
| Umbral `$9,040.00` como cantidad invertida (u − 0,01 / u / u + 0,01) | §4 |
| Umbral `$9,040.00` como base estatal de la DT 2.ª 2 (u − 0,01 / u / u + 0,01) | §5.2 |
| Umbral `$9,040.00` como obras satisfechas de la letra d) (u − 0,01 / u / u + 0,01) | §8 |
| Umbral `$9,040.00` como base conjunta consumida de la DT 2.ª 3 (u − 0,01 / u / u + 0,01) | §9.2 |
| Tope `$450.76` de la letra c) (por debajo, exacto y por encima) | §3 |
| Punto `$0` y `$0.01` de cada entrada | §2 (los dos primeros casos) y §7 (los dos primeros casos) |
| Redondeo mitad al alza (los dos casos de medio céntimo exacto) | §7, caso de `$0.10` ($0.02) y §9.1, caso de la base 40,10 ($6.02) |
| `negative_money` | los dos casos de §6 y los dos de §10 |
| `zero_divisor` (no declarada) | bases a `$0.00` en §2, §5.1, §7 y §9.1 |
| `empty_and_singleton_list` (declarada sin campo donde entrar) | nota del primer caso de §6 y cierre JSON |
| Escala autonómica y columna «cuota íntegra» | no aplica: §1.6 |
| Cadena `label` / `exception` | no aplica: §1.6 |
