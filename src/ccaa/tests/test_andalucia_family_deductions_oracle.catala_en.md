> Using Andalucia_family_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AN-05 Deducciones por familia monoparental (con ascendientes mayores de 75 años) y por familia numerosa

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (BOE-A-2021-17915, commit
`feeb17585f1e3df312b83aae43ad8f81ce6f41f2`), artículo 13 (líneas 319-328), artículo 14 (líneas
329-338), artículo 4 (líneas 209-216) y artículo 5 (líneas 217-222). Preceptos estatales invocados por
los arts. 13.2 y 13.3: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, arts. 59 y 61. La interfaz
que se prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/andalucia.json`,
con huella `38478afa06552a0200d1e252a109f03996bd5e3f0b24fbb3ded53ae2bd3b2175`.

## 0. Texto de los artículos (cita literal)

**Artículo 4. Concepto de familia monoparental.**

A los efectos de esta Ley, en los casos de separación legal o cuando no existiera vínculo matrimonial, tendrá la consideración de familia monoparental la formada por la madre o el padre y los hijos que convivan con una u otro y que reúnan alguno de los siguientes requisitos:

a) Hijos menores de edad, con excepción de los que, con el consentimiento de los padres, vivan independientes de éstos.

b) Hijos mayores de edad con discapacidad a quienes, por resolución judicial, asista un curador.

**Artículo 5. Concepto de familia numerosa.**

1\. A los efectos de esta Ley, el concepto de familia numerosa es el fijado en el artículo 2 de la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas, o norma que la sustituya.

2\. La aplicación de los beneficios fiscales previstos en esta Ley para los miembros de familias numerosas queda condicionada a que los contribuyentes ostenten, a la fecha del devengo del impuesto, el título de familia numerosa que acredita dicha condición y categoría.

**Artículo 13. Deducción autonómica para madre o padre de familia monoparental y, en su caso, con ascendientes mayores de 75 años.**

1\. Sin perjuicio de lo dispuesto en el apartado 2 de este artículo, los contribuyentes que sean madres o padres de familia monoparental en la fecha del devengo del impuesto tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 100 euros.

Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 80.000 euros en tributación individual o a 100.000 euros en caso de tributación conjunta.

2\. La deducción prevista en el apartado anterior se incrementará adicionalmente en 100 euros por cada ascendiente que conviva con la familia monoparental, siempre que éstos generen el derecho a la aplicación del mínimo por ascendientes mayores de 75 años establecido en la normativa estatal del impuesto sobre la renta de las personas físicas.

3\. Cuando varios contribuyentes tengan derecho a la aplicación de la deducción prevista en el apartado 2, se estará a las reglas de prorrateo, convivencia y demás límites previstos en la normativa estatal del impuesto sobre la renta de las personas físicas.

**Artículo 14. Deducción autonómica para familia numerosa.**

1\. Los contribuyentes que sean ascendientes y formen parte de una familia numerosa tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 200 euros, en el caso de familias numerosas de categoría general, y de 400 euros para el caso de familias de categoría especial.

2\. De igual forma, tendrán derecho a esta deducción los hermanos huérfanos en los casos establecidos en los párrafos d) y e) del artículo 2.2 de la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

3\. Será requisito para la práctica de esta deducción que la suma de las bases imponibles general y del ahorro no sea superior a 25.000 euros en tributación individual o a 30.000 euros en caso de tributación conjunta.

4\. Cuando sean varios los contribuyentes que tengan derecho a la aplicación de la deducción, su importe se distribuirá por partes iguales.

**Artículo 59.2 LIRPF (el umbral que invoca el art. 13.2).**

2\. Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere el apartado 1 anterior se aumentará en 1.400 euros anuales.

**Artículo 61 LIRPF (las «reglas de prorrateo, convivencia y demás límites» del art. 13.3), normas 1.ª, 2.ª y 5.ª.**

1.ª Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por descendientes, ascendientes o discapacidad, respecto de los mismos ascendientes o descendientes, su importe se prorrateará entre ellos por partes iguales.

2.ª No procederá la aplicación del mínimo por descendientes, ascendientes o discapacidad, cuando los ascendientes o descendientes que generen el derecho a los mismos presenten declaración por este Impuesto con rentas superiores a 1.800 euros.

5.ª Para la aplicación del mínimo por ascendientes, será necesario que éstos convivan con el contribuyente, al menos, la mitad del período impositivo o, en el caso de fallecimiento del ascendiente antes de la finalización de este, la mitad del período transcurrido entre el inicio del período impositivo y la fecha de fallecimiento.

## 1. Reglas de traducción aplicadas (ADR 001, 002, 003 y 004; convenciones del fragmento)

| Fórmula del BOE | Operador / composición | Fuente |
| :--- | :--- | :--- |
| «no sea superior a 80.000 euros en tributación individual o a 100.000 euros en caso de tributación conjunta» (art. 13.1, párrafo segundo) | `suma <= $80,000.00` si `Individual`; `suma <= $100,000.00` si `Joint` | ADR 003 §1.1, fila «no supere U»: el valor exacto queda dentro |
| «no sea superior a 25.000 euros en tributación individual o a 30.000 euros en caso de tributación conjunta» (art. 14.3) | `suma <= $25,000.00` si `Individual`; `suma <= $30,000.00` si `Joint` | ADR 003 §1.1, fila «no supere U» |
| «la suma de las bases imponibles general y del ahorro» (arts. 13.1 y 14.3) | `general_tax_base + savings_tax_base` en `money`, sin acotar a `$0` | art. 50 LIRPF: la base imponible es la suma de las dos; ADR 003 §4.1 (una base admite signo) |
| «100 euros» (art. 13.1) y «se incrementará adicionalmente en 100 euros por cada ascendiente» (art. 13.2) | `$100.00` + `$100.00 × n`, suma y no sustitución (duda D-5 del backlog, resuelta así) | literal del art. 13.2: «adicionalmente» y «La deducción prevista en el apartado anterior» |
| «200 euros … categoría general, y de 400 euros … categoría especial» (art. 14.1) | `$200.00` / `$400.00`, excluyentes | literal: la especial no se suma a la general |
| «por partes iguales» (art. 14.4) y prorrateo estatal del art. 13.3 | una sola conversión a `money` al final, en `decimal` | ADR 003 §3.c.1 y §3.d.1; `AGENTS.md` §5.4 |
| toda deducción en cuota | se acota en `$0` | ADR 003 §4.1 y convención del fragmento |
| `taxpayers_sharing_deduction` = 0 (fuera de dominio) | divisor protegido a 1 | convención del fragmento (`zero_divisor_fields: []`, divisores por defecto de `scripts/check_boundaries.py`) |
| «mayor de 75 años» (art. 59.2 LIRPF, invocado por el art. 13.2) | `completed_age >= 75` a la fecha de devengo | ADR 002 y ADR 003 §1.3 |
| «que conviva» (art. 13.2) y «al menos, la mitad del período impositivo» (art. 61.5.ª) | hecho del llamador | ADR 003 §4.2: el mínimo estatal no se reconstruye aquí |

### 1.1 Cómo se compone la deducción del art. 13

1. **Art. 13.1, párrafo primero — 100 euros.** Requisito personal: ser madre o padre de familia
   monoparental **en la fecha del devengo** (concepto del art. 4: la madre o el padre y los hijos
   menores de edad que convivan con uno u otro, o los hijos mayores con discapacidad y curador
   judicial). Es un hecho acreditado del llamador (`single_parent_family`).
2. **Art. 13.1, párrafo segundo — límite de renta que condiciona el derecho.** «Tendrán derecho a
   aplicar esta deducción aquellos contribuyentes cuando la suma … no sea superior a 80.000 euros en
   tributación individual o a 100.000 euros en caso de tributación conjunta». No es una reducción
   proporcional: por encima del umbral la deducción es 0,00 aunque haya familia monoparental y
   ascendientes. «No sea superior» es `<=` (ADR 003 §1.1): el umbral exacto **cumple**.
3. **Art. 13.2 — incremento de 100 euros por cada ascendiente.** «Se incrementará adicionalmente en
   100 euros por cada ascendiente que conviva con la familia monoparental, siempre que éstos generen
   el derecho a la aplicación del mínimo por ascendientes mayores de 75 años». Es **suma**, no
   sustitución (así lo congeló el Planner, duda D-5): 100 + 100 × n. Y la condición es la del mínimo
   estatal del art. 59: ascendiente mayor de 75 años a la fecha de devengo (art. 59.2: «sea mayor de
   75 años»; ADR 002: `completed_age >= 75`), que conviva al menos la mitad del período (art. 61.5.ª)
   y cuyas rentas no superen los 8.000 euros (art. 59.1) ni presente declaración con rentas
   superiores a 1.800 euros (art. 61.2.ª). Los cuatro hechos llegan resueltos en el contador
   `cohabiting_ascendants_over_75_count`.
4. **Art. 13.3 — prorrateo entre los contribuyentes con derecho.** Importa «las reglas de prorrateo,
   convivencia y demás límites» de la normativa estatal (art. 61.1.ª: partes iguales entre los que
   tengan derecho respecto de los mismos ascendientes). El número de contribuyentes entra como dato
   (`taxpayers_sharing_deduction`) y el reparto se compone en `decimal` con un único redondeo.

La fórmula que se prueba es, por tanto:

```
deducción = $0.00                              si no hay familia monoparental
          = $0.00                              si la suma de bases supera el umbral de su modalidad
          = ($100.00 + $100.00 × n) ÷ k        en otro caso (un solo redondeo; suelo en $0)
```

**Duda abierta (va al cierre JSON).** El art. 13.3 nombra «la deducción prevista en el apartado 2».
Se prueba la lectura de que ese apartado no crea una deducción nueva —«La deducción prevista en el
apartado anterior se incrementará»— y que, por tanto, lo que se prorratea es la deducción ya
incrementada, que es la única magnitud que la `catala-metadata` congelada divide (`sharing_share` +
`taxpayers_sharing_deduction`). La lectura contraria (no dividir los 100 euros del apartado 1 y
dividir solo el incremento) da 100,00 + 100,00 × n ÷ k; difiere en los casos de §6.1 con `k > 1` y el
cálculo de las dos aparece en la tabla de §2.3.

### 1.2 Cómo se compone la deducción del art. 14

1. **Art. 14.1 — 200 euros (categoría general) o 400 euros (categoría especial).** Requisito: ser
   ascendiente **y** formar parte de una familia numerosa, con el título vigente a la fecha de
   devengo y con su categoría (art. 5.2). El título y la categoría son hechos acreditados del
   llamador (`large_family_title`, `large_family_special_category`). Las dos cuantías son
   **excluyentes**: la especial no se suma a la general.
2. **Art. 14.2 — hermanos huérfanos.** «De igual forma, tendrán derecho a esta deducción los hermanos
   huérfanos en los casos establecidos en los párrafos d) y e) del artículo 2.2 de la Ley 40/2003».
   Es una habilitación autónoma: el hermano huérfano no es «ascendiente» (art. 14.1) y, sin este
   apartado, no tendría derecho. Entra como `orphan_siblings_in_large_family` y **suma derecho** con
   el título, no importe.
3. **Art. 14.3 — límite de renta que condiciona el derecho.** «Será requisito para la práctica de
   esta deducción que la suma … no sea superior a 25.000 euros en tributación individual o a 30.000
   euros en caso de tributación conjunta»: 0,00 por encima del umbral; en el umbral cumple (`<=`).
4. **Art. 14.4 — partes iguales** entre los contribuyentes con derecho, en `decimal` y con un único
   redondeo.

La fórmula que se prueba es:

```
deducción = $0.00                              si no hay título ni hermanos huérfanos
          = $0.00                              si la suma de bases supera el umbral de su modalidad
          = ($400.00 si la categoría es especial, $200.00 si es general) ÷ k   en otro caso
```

## 2. Cuentas a mano — Art. 13 (familia monoparental)

### 2.1 Cuantía antes de repartir

| Familia monoparental | Ascendientes (n) | Cadena exacta | Importe |
| :--- | ---: | :--- | ---: |
| no | cualquiera | no hay derecho (art. 13.1) | $0.00 |
| sí | 0 | 100,00 (art. 13.1) | $100.00 |
| sí | 1 | 100,00 + 100,00 × 1 (art. 13.2) | $200.00 |
| sí | 2 | 100,00 + 100,00 × 2 | $300.00 |
| sí | 3 | 100,00 + 100,00 × 3 | $400.00 |

Si el art. 13.2 se leyera como sustitución (100 × n) los casos de 0 y 1 ascendiente darían 0,00 y
100,00 en lugar de 100,00 y 200,00: el caso de **cero ascendientes** es el que discrimina la lectura.

### 2.2 El límite de renta del art. 13.1

`suma = general_tax_base + savings_tax_base`; cumple si `suma <= 80.000,00` (individual) o
`<= 100.000,00` (conjunta).

| Modalidad | Base general | Base del ahorro | Suma | Umbral | ¿Cumple? | Esperado (n = 0, k = 1) |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| Individual | 0,00 | 0,00 | 0,00 | 80.000,00 | sí (extremo 0) | $100.00 |
| Individual | 79.999,99 | 0,00 | 79.999,99 | 80.000,00 | sí (u − 0,01) | $100.00 |
| Individual | 80.000,00 | 0,00 | 80.000,00 | 80.000,00 | sí (u) | $100.00 |
| Individual | 80.000,01 | 0,00 | 80.000,01 | 80.000,00 | no (u + 0,01) | $0.00 |
| Conjunta | 99.999,99 | 0,00 | 99.999,99 | 100.000,00 | sí (u − 0,01) | $100.00 |
| Conjunta | 100.000,00 | 0,00 | 100.000,00 | 100.000,00 | sí (u) | $100.00 |
| Conjunta | 100.000,01 | 0,00 | 100.000,01 | 100.000,00 | no (u + 0,01) | $0.00 |
| Individual | 100.000,00 | 0,00 | 100.000,00 | 80.000,00 | no (el umbral de la conjunta no se aplica en individual) | $0.00 |
| Conjunta | 85.000,00 | 0,00 | 85.000,00 | 100.000,00 | sí (el umbral de la individual no se aplica en conjunta) | $100.00 |
| Conjunta | 95.000,00 | 5.000,00 | 100.000,00 | 100.000,00 | sí (por la suma de las dos bases) | $100.00 |
| Individual | 0,00 | 80.000,00 | 80.000,00 | 80.000,00 | sí (todo en la base del ahorro) | $100.00 |
| Individual | 82.000,00 | −2.000,01 | 79.999,99 | 80.000,00 | sí (la base del ahorro negativa resta) | $100.00 |
| Individual | −5.000,00 | 0,00 | −5.000,00 | 80.000,00 | sí (base imponible negativa) | $100.00 |

La fila de 100.000,00 en individual frente a la de 85.000,00 en conjunta prueba que el umbral lo elige
la **modalidad** y no el importe.

### 2.3 El reparto del art. 13.3 — un solo redondeo

| n | k | Cadena exacta | Lectura que se prueba (todo ÷ k) | Lectura alternativa (solo el incremento ÷ k) |
| ---: | ---: | :--- | ---: | ---: |
| 0 | 2 | 100,00 ÷ 2 | $50.00 | $100.00 |
| 1 | 2 | 200,00 ÷ 2 | $100.00 | $150.00 |
| 2 | 2 | 300,00 ÷ 2 | $150.00 | $200.00 |
| 1 | 3 | 200,00 ÷ 3 = 66,666… | $66.67 | 100,00 + 33,33 = $133.33 |
| 2 | 3 | 300,00 ÷ 3 = 100,00 | $100.00 | 100,00 + 66,67 = $166.67 |
| 0 | 7 | 100,00 ÷ 7 = 14,285714… | $14.29 | $100.00 |
| 3 | 7 | 400,00 ÷ 7 = 57,142857… | $57.14 | 100,00 + 42,86 = $142.86 |
| 1 | 0 | 200,00 ÷ 1 (divisor blindado) | $200.00 | $300.00 |

La fila de `n = 1, k = 3` discrimina además el redondeo por sumando: 100,00 ÷ 3 = 33,33 y
100,00 ÷ 3 = 33,33 darían 66,66, mientras que el cociente exacto 66,666… redondeado una sola vez es
**66,67** (ADR 003 §3.c.1 y §3.d.1).

## 3. Cuentas a mano — Art. 14 (familia numerosa)

### 3.1 Cuantía antes de repartir

| Título | Categoría | Huérfanos (art. 14.2) | Cadena exacta | Importe |
| :--- | :--- | :--- | :--- | ---: |
| no | — | no | no hay derecho (arts. 14.1 y 14.2) | $0.00 |
| sí | general | no | 200,00 (art. 14.1) | $200.00 |
| sí | especial | no | 400,00 (art. 14.1) | $400.00 |
| no | — | sí | la deducción del art. 14.1 en su cuantía general, 200,00 (art. 14.2) | $200.00 |
| sí | general | sí | 200,00 (el derecho se suma, la cuantía no) | $200.00 |

La categoría especial **no se acumula** a la general: una familia de categoría especial son 400,00, no
600,00. Y la habilitación del art. 14.2 no duplica la cuantía: un huérfano con título general son
200,00, no 400,00.

### 3.2 El límite de renta del art. 14.3

| Modalidad | Base general | Base del ahorro | Suma | Umbral | ¿Cumple? | Esperado (general, k = 1) |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| Individual | 0,00 | 0,00 | 0,00 | 25.000,00 | sí (extremo 0) | $200.00 |
| Individual | 24.999,99 | 0,00 | 24.999,99 | 25.000,00 | sí (u − 0,01) | $200.00 |
| Individual | 25.000,00 | 0,00 | 25.000,00 | 25.000,00 | sí (u) | $200.00 |
| Individual | 25.000,01 | 0,00 | 25.000,01 | 25.000,00 | no (u + 0,01) | $0.00 |
| Conjunta | 29.999,99 | 0,00 | 29.999,99 | 30.000,00 | sí (u − 0,01) | $200.00 |
| Conjunta | 30.000,00 | 0,00 | 30.000,00 | 30.000,00 | sí (u) | $200.00 |
| Conjunta | 30.000,01 | 0,00 | 30.000,01 | 30.000,00 | no (u + 0,01) | $0.00 |
| Individual | 30.000,00 | 0,00 | 30.000,00 | 25.000,00 | no (el umbral de la conjunta no se aplica en individual) | $0.00 |
| Conjunta | 26.000,00 | 0,00 | 26.000,00 | 30.000,00 | sí (supera los 25.000 de la individual y cumple) | $200.00 |
| Individual | 0,00 | 25.000,00 | 25.000,00 | 25.000,00 | sí (todo en la base del ahorro) | $200.00 |
| Conjunta | 20.000,00 | 10.000,00 | 30.000,00 | 30.000,00 | sí (por la suma de las dos bases) | $200.00 |
| Individual | 26.000,00 | −1.000,01 | 24.999,99 | 25.000,00 | sí (la base del ahorro negativa resta) | $200.00 |
| Conjunta | 30.000,00 | 0,00 (especial) | 30.000,00 | 30.000,00 | sí (u, categoría especial) | $400.00 |

### 3.3 El reparto del art. 14.4 — un solo redondeo

| Cuantía | k | Cadena exacta | Esperado |
| ---: | ---: | :--- | ---: |
| 200,00 | 2 | 200,00 ÷ 2 = 100,00 | $100.00 |
| 200,00 | 3 | 200,00 ÷ 3 = 66,666… | $66.67 |
| 200,00 | 7 | 200,00 ÷ 7 = 28,571428… | $28.57 |
| 400,00 | 2 | 400,00 ÷ 2 = 200,00 | $200.00 |
| 400,00 | 3 | 400,00 ÷ 3 = 133,333… | $133.33 |
| 400,00 | 7 | 400,00 ÷ 7 = 57,142857… | $57.14 |
| 200,00 | 0 | 200,00 ÷ 1 (divisor blindado) | $200.00 |
| 400,00 | 0 | 400,00 ÷ 1 (divisor blindado) | $400.00 |

En el caso de `k = 7` con 200,00 el redondeo por sumando de 100,00 + 100,00 daría 14,29 + 14,29 =
28,58, frente al cociente exacto 28,571428… → **28,57**: el caso discrimina el reparto correcto.

## 4. Cadena de excepciones y prelación que el texto impone

1. **Art. 13.1, párrafo segundo, prevalece sobre las cuantías.** El límite de renta no reduce el
   importe: lo anula. Por encima del umbral la deducción es 0,00 **aunque haya dos ascendientes**
   (§6.1, caso de 80.000,01 con n = 2), porque «esta deducción» incluye su incremento.
2. **Art. 13.1 → art. 13.2: el incremento se suma, no sustituye** («Sin perjuicio de lo dispuesto en
   el apartado 2» y «se incrementará adicionalmente»). El caso de n = 0 (100,00) y el de n = 1
   (200,00) fijan la diferencia con la lectura sustitutiva (0,00 y 100,00).
3. **Art. 13.1 exige la condición de familia monoparental como puerta única.** Sin ella el incremento
   de 100 euros por ascendiente no se aplica (no hay «deducción prevista en el apartado anterior» que
   incrementar): n = 2 sin familia monoparental son 0,00 y no 200,00.
4. **Art. 14.1: la categoría especial sustituye a la general.** 400,00, no 600,00. El caso de
   categoría especial con el mismo límite y el mismo contribuyente que el general lo fija.
5. **Art. 14.3 prevalece sobre los arts. 14.1 y 14.2.** Por encima del umbral son 0,00 tanto con
   título de categoría especial como con hermanos huérfanos.
6. **Art. 14.2 prevalece sobre la exigencia de ser ascendiente del art. 14.1.** El hermano huérfano no
   es ascendiente y aun así tiene derecho; el caso «sin título y sin huérfanos» da 0,00, que es el
   único supuesto en que el derecho no nace.
7. **Art. 11.5 (incompatibilidad con el art. 14) no vive en este módulo.** La elección entre la
   deducción del art. 11 y la del art. 14 la hace el contribuyente y el llamador entrega `$0` en la
   que no aplique (ADR 004 §2). Este fichero prueba que cada *scope* publica su importe íntegro: el
   art. 14 devuelve 400,00 con categoría especial sin anularse por nada.

## 5. Fronteras y clases de entrada cubiertas

| Frontera del ticket | `u − 0,01` | `u` | `u + 0,01` | `0` |
| :--- | :--- | :--- | :--- | :--- |
| $80,000.00 (art. 13.1, individual) | 79.999,99 → cumple ($100.00) | 80.000,00 → cumple ($100.00) | 80.000,01 → no cumple ($0.00) | 0,00 → cumple ($100.00) |
| $100,000.00 (art. 13.1, conjunta) | 99.999,99 → cumple ($100.00) | 100.000,00 → cumple ($100.00) | 100.000,01 → no cumple ($0.00) | 0,00 → cumple |
| $25,000.00 (art. 14.3, individual) | 24.999,99 → cumple ($200.00) | 25.000,00 → cumple ($200.00) | 25.000,01 → no cumple ($0.00) | 0,00 → cumple ($200.00) |
| $30,000.00 (art. 14.3, conjunta) | 29.999,99 → cumple ($200.00) | 30.000,00 → cumple ($200.00) | 30.000,01 → no cumple ($0.00) | 0,00 → cumple |
| 75 años (art. 13.2, vía art. 59.2 LIRPF) | no ejercitable: el *scope* recibe el contador ya resuelto (§7) | — | — | n = 0 → sin incremento ($100.00) |

Las cuantías fijas se prueban multiplicadas por 0, 1, 2 y 3 ascendientes (arts. 13.1 y 13.2), por las
dos categorías (art. 14.1) y divididas entre 0, 1, 2, 3 y 7 contribuyentes (arts. 13.3 y 14.4).

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `zero_divisor` (declarada por el ticket) | `taxpayers_sharing_deduction = 0` en los dos *scope*: el divisor se blinda a 1, así que el importe es el íntegro ($200.00 en el art. 13 con un ascendiente y $400.00 en el art. 14 con categoría especial) |
| `negative_money` (no declarada) | `savings_tax_base = -$2,000.01` en el art. 13 y `-$1,000.01` en el art. 14: la suma baja hasta el umbral y el límite se cumple; además `general_tax_base = -$5,000.00` en el art. 13 |
| `empty_and_singleton_list` (no declarada) | no aplica: ningún *input* del ticket es una lista |
| `boundary_dates` (no declarada) | no aplica: ningún *input* del ticket es una fecha (el devengo, la convivencia y la edad del ascendiente llegan resueltos) |

## 6. Casos

### 6.1 Art. 13 — familia monoparental

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Zero_Base_100_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Zero_Base_100_00:
  # Extremo inferior del umbral: base imponible 0,00. Art. 13.1: 100,00 (art. 13.2 sin ascendientes).
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_79_999_99_100_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_79_999_99_100_00:
  # Frontera u - 0,01 del art. 13.1 en individual: 79.999,99 <= 80.000,00 cumple -> 100,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $79,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_80_000_00_100_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_80_000_00_100_00:
  # Frontera u del art. 13.1 en individual: «no sea superior a 80.000 euros» es <=; el umbral exacto cumple.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_80_000_01_0_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_80_000_01_0_00:
  # Frontera u + 0,01 del art. 13.1 en individual: 80.000,01 supera el umbral y no hay derecho -> 0,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_99_999_99_100_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_99_999_99_100_00:
  # Frontera u - 0,01 del art. 13.1 en conjunta: 99.999,99 <= 100.000,00 cumple -> 100,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $99,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_100_000_00_100_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_100_000_00_100_00:
  # Frontera u del art. 13.1 en conjunta: 100.000,00 exactos cumplen (<=).
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_100_000_01_0_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_100_000_01_0_00:
  # Frontera u + 0,01 del art. 13.1 en conjunta: 100.000,01 supera el umbral -> 0,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $100,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_At_Joint_Threshold_0_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_At_Joint_Threshold_0_00:
  # El umbral lo elige la modalidad: 100.000,00 en individual supera los 80.000 del art. 13.1 -> 0,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_85_000_00_100_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_85_000_00_100_00:
  # Los 85.000,00 incumplen el umbral individual y cumplen el de la conjunta (100.000) -> 100,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $85,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_Sum_Both_Bases_100_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_Sum_Both_Bases_100_00:
  # El límite se mide sobre la suma de las dos bases: 95.000,00 + 5.000,00 = 100.000,00 -> cumple.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $95,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_All_In_Savings_100_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_All_In_Savings_100_00:
  # Todo en la base del ahorro: 0,00 + 80.000,00 = 80.000,00, en el umbral -> cumple.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $80,000.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_Negative_Savings_100_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_Negative_Savings_100_00:
  # Importe negativo literal en la base del ahorro: 82.000,00 - 2.000,01 = 79.999,99 <= 80.000,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $82,000.00
  definition result.savings_tax_base equals -$2,000.01
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_Negative_Base_100_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Individual_Negative_Base_100_00:
  # Base imponible general negativa: -5.000,00 <= 80.000,00 cumple. La base conserva su signo
  # (ADR 003 §4.1): no se acota a $0 antes de comparar.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Not_Single_Parent_0_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Not_Single_Parent_0_00:
  # Sin familia monoparental (arts. 4 y 13.1) no hay deducción ni incremento: 100,00 + 100,00 × 2 no
  # se aplica -> 0,00 aunque haya dos ascendientes.
  definition result.single_parent_family equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Not_Single_Parent_At_Limit_0_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Not_Single_Parent_At_Limit_0_00:
  # La condición personal es independiente del límite: con 80.000,00 pero sin familia monoparental -> 0,00.
  definition result.single_parent_family equals false
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_One_Ascendant_200_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_One_Ascendant_200_00:
  # Art. 13.2, suma y no sustitución: 100,00 + 100,00 × 1 = 200,00 (la lectura sustitutiva daría 100,00).
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Two_Ascendants_300_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Two_Ascendants_300_00:
  # Art. 13.2 «por cada ascendiente»: 100,00 + 100,00 × 2 = 300,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Three_Ascendants_400_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Three_Ascendants_400_00:
  # Art. 13.2: 100,00 + 100,00 × 3 = 400,00. El texto no pone tope al incremento.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 3
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Two_Ascendants_At_Limit_300_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Two_Ascendants_At_Limit_300_00:
  # En el umbral exacto (u) el derecho nace íntegro con su incremento: 100,00 + 200,00 = 300,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Two_Ascendants_Over_Limit_0_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Two_Ascendants_Over_Limit_0_00:
  # El límite del art. 13.1 condiciona «esta deducción», incremento incluido: 80.000,01 -> 0,00,
  # no 200,00 del incremento suelto.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.single_parent_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Shared_Two_No_Ascendant_50_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Shared_Two_No_Ascendant_50_00:
  # Art. 13.3 (art. 61.1.ª LIRPF), partes iguales: 100,00 ÷ 2 = 50,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.single_parent_family_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Shared_Two_One_Ascendant_100_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Shared_Two_One_Ascendant_100_00:
  # 200,00 ÷ 2 = 100,00 (la lectura que solo divide el incremento daría 100,00 + 50,00 = 150,00).
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.single_parent_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Shared_Three_One_Ascendant_66_67:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Shared_Three_One_Ascendant_66_67:
  # 200,00 ÷ 3 = 66,666… -> 66,67 con un solo redondeo (33,33 + 33,33 = 66,66 sería doble redondeo).
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.single_parent_family_deduction = $66.67
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Shared_Seven_No_Ascendant_14_29:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Shared_Seven_No_Ascendant_14_29:
  # 100,00 ÷ 7 = 14,285714… -> 14,29.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 0
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.single_parent_family_deduction = $14.29
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Shared_Seven_Three_Ascendants_57_14:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Shared_Seven_Three_Ascendants_57_14:
  # 400,00 ÷ 7 = 57,142857… -> 57,14.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 3
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.single_parent_family_deduction = $57.14
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Shared_Three_Two_Ascendants_100_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Shared_Three_Two_Ascendants_100_00:
  # 300,00 ÷ 3 = 100,00 exactos.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.single_parent_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Zero_Divisor_200_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Zero_Divisor_200_00:
  # Clase de entrada zero_divisor: con 0 contribuyentes el divisor se blinda a 1 -> 200,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.single_parent_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Zero_Divisor_Not_Single_Parent_0_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Zero_Divisor_Not_Single_Parent_0_00:
  # El divisor blindado no inventa derecho: sin familia monoparental y con 0 contribuyentes -> 0,00.
  definition result.single_parent_family equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabiting_ascendants_over_75_count equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.single_parent_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_Shared_Two_At_Limit_150_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_Shared_Two_At_Limit_150_00:
  # Conjunta en el umbral (100.000,00), dos ascendientes y dos contribuyentes: 300,00 ÷ 2 = 150,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $95,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.cohabiting_ascendants_over_75_count equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.single_parent_family_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_Shared_Two_Over_Limit_0_00:
  output result scope Andalucia_family_deductions.AndaluciaSingleParentFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Single_Parent_Joint_Shared_Two_Over_Limit_0_00:
  # El límite anula también el caso repartido: conjunta con 100.000,01 -> 0,00.
  definition result.single_parent_family equals true
  definition result.general_tax_base equals $95,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.cohabiting_ascendants_over_75_count equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.single_parent_family_deduction = $0.00
```

### 6.2 Art. 14 — familia numerosa

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_General_Zero_Base_200_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_General_Zero_Base_200_00:
  # Extremo inferior del umbral del art. 14.3: base 0,00. Categoría general: 200,00 (art. 14.1).
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Individual_24_999_99_200_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Individual_24_999_99_200_00:
  # Frontera u - 0,01 del art. 14.3 en individual: 24.999,99 <= 25.000,00 -> 200,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Individual_25_000_00_200_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Individual_25_000_00_200_00:
  # Frontera u del art. 14.3 en individual: 25.000,00 exactos cumplen (<=).
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Individual_25_000_01_0_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Individual_25_000_01_0_00:
  # Frontera u + 0,01 del art. 14.3 en individual: 25.000,01 -> 0,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Joint_29_999_99_200_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Joint_29_999_99_200_00:
  # Frontera u - 0,01 del art. 14.3 en conjunta: 29.999,99 <= 30.000,00 -> 200,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Joint_30_000_00_200_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Joint_30_000_00_200_00:
  # Frontera u del art. 14.3 en conjunta: 30.000,00 exactos cumplen.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Joint_30_000_01_0_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Joint_30_000_01_0_00:
  # Frontera u + 0,01 del art. 14.3 en conjunta: 30.000,01 -> 0,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Individual_At_Joint_Threshold_0_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Individual_At_Joint_Threshold_0_00:
  # El umbral lo elige la modalidad: 30.000,00 en individual supera los 25.000 del art. 14.3 -> 0,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Joint_Above_Individual_Threshold_200_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Joint_Above_Individual_Threshold_200_00:
  # 26.000,00 en conjunta supera los 25.000 de la individual y cumple el umbral de 30.000 -> 200,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_400_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_400_00:
  # Art. 14.1, categoría especial: 400,00 (no se suma a los 200 de la general).
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_25_000_01_0_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_25_000_01_0_00:
  # El límite del art. 14.3 prevalece sobre la categoría especial: 25.000,01 -> 0,00 (no 400,00).
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_Joint_At_Limit_400_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_Joint_At_Limit_400_00:
  # Conjunta en el umbral (30.000,00) con categoría especial: 400,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Joint_Sum_Both_Bases_400_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Joint_Sum_Both_Bases_400_00:
  # El límite se mide sobre la suma: 20.000,00 + 10.000,00 = 30.000,00 -> cumple; especial 400,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Individual_All_In_Savings_200_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Individual_All_In_Savings_200_00:
  # Todo en la base del ahorro: 0,00 + 25.000,00 = 25.000,00, en el umbral -> 200,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $25,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Negative_Savings_200_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Negative_Savings_200_00:
  # Importe negativo literal en la base del ahorro: 26.000,00 - 1.000,01 = 24.999,99 <= 25.000,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $26,000.00
  definition result.savings_tax_base equals -$1,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_No_Title_No_Orphan_0_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_No_Title_No_Orphan_0_00:
  # Sin título (art. 5.2) ni hermanos huérfanos (art. 14.2) no hay derecho: 0,00.
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_No_Entitlement_Special_0_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_No_Entitlement_Special_0_00:
  # La categoría no crea derecho: sin título ni huérfanos, «special» da 0,00 igual que «general».
  definition result.large_family_title equals false
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Orphan_Siblings_200_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Orphan_Siblings_200_00:
  # Art. 14.2: los hermanos huérfanos de los párrafos d) y e) del art. 2.2 de la Ley 40/2003 tienen
  # derecho a «esta deducción» sin ser ascendientes del art. 14.1: cuantía general 200,00.
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Orphan_Siblings_Over_Limit_0_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Orphan_Siblings_Over_Limit_0_00:
  # El art. 14.3 condiciona también el derecho del art. 14.2: 25.000,01 -> 0,00.
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals true
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Title_And_Orphan_200_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Title_And_Orphan_200_00:
  # El título y la habilitación del art. 14.2 no se acumulan en importe: general con huérfanos -> 200,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Shared_Two_100_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Shared_Two_100_00:
  # Art. 14.4, partes iguales: 200,00 ÷ 2 = 100,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Shared_Three_66_67:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Shared_Three_66_67:
  # 200,00 ÷ 3 = 66,666… -> 66,67 con un solo redondeo.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $66.67
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_Shared_Two_200_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_Shared_Two_200_00:
  # 400,00 ÷ 2 = 200,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_Shared_Three_133_33:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_Shared_Three_133_33:
  # 400,00 ÷ 3 = 133,333… -> 133,33.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $133.33
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Shared_Seven_28_57:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Shared_Seven_28_57:
  # 200,00 ÷ 7 = 28,571428… -> 28,57 (el redondeo por sumando de 100,00 + 100,00 daría 28,58).
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.large_family_deduction = $28.57
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_Shared_Seven_57_14:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_Shared_Seven_57_14:
  # 400,00 ÷ 7 = 57,142857… -> 57,14.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.large_family_deduction = $57.14
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Zero_Divisor_200_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Zero_Divisor_200_00:
  # Clase de entrada zero_divisor: 0 contribuyentes -> divisor blindado a 1 -> 200,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_Zero_Divisor_400_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Special_Zero_Divisor_400_00:
  # zero_divisor con categoría especial: 400,00 ÷ 1 = 400,00.
  definition result.large_family_title equals true
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Zero_Divisor_No_Entitlement_0_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Zero_Divisor_No_Entitlement_0_00:
  # El divisor blindado no inventa derecho: sin título ni huérfanos y con 0 contribuyentes -> 0,00.
  definition result.large_family_title equals false
  definition result.large_family_special_category equals true
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Shared_Two_Over_Limit_0_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Shared_Two_Over_Limit_0_00:
  # Límite y reparto a la vez: 25.000,01 con dos contribuyentes -> 0,00 (no 100,00).
  definition result.large_family_title equals true
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals false
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN05_Large_Family_Orphan_Shared_Two_100_00:
  output result scope Andalucia_family_deductions.AndaluciaLargeFamilyDeduction
scope Test_Oracle_Andalucia_W2AN05_Large_Family_Orphan_Shared_Two_100_00:
  # Art. 14.2 con el reparto del art. 14.4: 200,00 ÷ 2 = 100,00.
  definition result.large_family_title equals false
  definition result.large_family_special_category equals false
  definition result.orphan_siblings_in_large_family equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $100.00
```

## 7. Cobertura declarada y cobertura no aplicable

- **Fronteras probadas en el céntimo:** $80,000.00 y $100,000.00 del art. 13.1 y $25,000.00 y
  $30,000.00 del art. 14.3, con `u − 0,01`, `u` y `u + 0,01` de cada uno, el extremo `0` de cada
  umbral, el cruce de modalidades (el umbral de la conjunta medido en individual y al revés) y la
  suma de las dos bases con la base del ahorro negativa.
- **Umbral de 75 años (art. 13.2, vía art. 59.2 LIRPF):** no es una entrada del contrato congelado.
  El *scope* recibe `cohabiting_ascendants_over_75_count` ya resuelto, de modo que la edad cumplida a
  la fecha de devengo (`completed_age >= 75`, ADR 002 y ADR 003 §1.3), la convivencia de al menos la
  mitad del período (art. 61.5.ª) y los límites de rentas de los arts. 59.1 y 61.2.ª se resuelven en
  el llamador. Este fichero prueba los extremos que sí le corresponden —contador a 0 (sin incremento,
  $100.00) y contadores 1, 2 y 3 ($200.00, $300.00 y $400.00)— y el caso de contador 2 con el límite
  de renta incumplido, que devuelve 0,00. Queda anotado en el cierre JSON.
- **Escala autonómica y columna «Cuota íntegra»:** no aplican a este ticket. Los arts. 13 y 14 son
  deducciones de cuota con importe fijo, no tramos ni tipos de gravamen; la escala de la Comunidad
  (art. 23) y el contraste de la columna «Cuota íntegra» del cuadro del BOE son de `W2-AN-01`
  (`Andalucia_scale`). No hay límite de tramo que asignar al inferior en este fichero (ADR 003 §1.2
  no se ejercita aquí).
- **`empty_and_singleton_list` y `boundary_dates`:** no aplican (`edge_classes_strict: true`; el
  ticket declara solo `zero_divisor`). Ningún *input* es una lista ni una fecha: el devengo, la
  convivencia del ascendiente y la vigencia del título del art. 5.2 llegan resueltos por el llamador.
- **`zero_divisor`:** es la única clase declarada y se prueba en los dos *scope* con
  `taxpayers_sharing_deduction = 0`, incluido un caso en que el divisor ciego no debe inventar
  derecho (0,00).
- **`negative_money`:** no está declarada, pero se añade evidencia con `-$2,000.01` y `-$1,000.01` en
  la base del ahorro de los dos *scope* y con `-$5,000.00` en la base general del art. 13, porque son
  las únicas entradas de importe del ticket.
