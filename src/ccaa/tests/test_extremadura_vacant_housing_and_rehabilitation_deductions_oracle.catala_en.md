> Using Extremadura_vacant_housing_and_rehabilitation_deductions

# Tests (Oracle) — W2-EX-06 Deducciones para arrendadores de viviendas vacías (art. 9 bis) y por rehabilitación de viviendas rurales para alquiler (art. 9 ter)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde la `catala-metadata` congelada, con la aritmética escrita al lado de cada caso, y
no proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni
sus tests: si un caso falla, el hallazgo es que la implementación o la especificación congelada no
reproducen el BOE, y se escala con el cierre JSON del ticket; **no se ajusta el caso**.

Texto fijado: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), artículos 9 bis (líneas 337-376), 9 ter (líneas 377-418)
y 9 quater (líneas 419-438). Spec congelada por el Planner en `docs/wave2_backlog/extremadura.json`,
huella `b398b3ebe4d6816720f108558fbe3134dfc9cd38e0f51b0abfa0fd3ae2549f45`.

Interfaz que se prueba (la única superficie publicada; las tres `internal` de cada *scope*
—`coefficient`, `maximum_deduction`, `maximum_deduction_base`, `day_share`— no son accesibles desde un
subscope y se comprueban a través de la salida):

- `ExtremaduraVacantHousingLeaseDeduction`: `net_reduced_rental_income content money`,
  `requirements_met content boolean`, `output vacant_housing_lease_deduction content money`.
- `ExtremaduraRuralRehabilitationForLeaseDeduction`:
  `rehabilitation_investment_amounts content money`, `qualifying_days content integer`,
  `period_days content integer`, `output rural_rehabilitation_for_lease_deduction content money`.

## 0. Texto de los preceptos (cita literal)

**Artículo 9 bis. Deducción autonómica para arrendadores de viviendas vacías.**

```text
1\. Los propietarios o usufructuarios que arrienden viviendas que hayan estado en desuso, podrán aplicar una deducción en la cuota íntegra autonómica del 100 % del rendimiento neto reducido obtenido por dichos arrendamientos, con un máximo de 1200 euros por contribuyente, siempre que concurran los siguientes requisitos:

a) Que la vivienda arrendada esté situada en Extremadura.

b) Que haya estado vacía y en desuso durante al menos un año antes de la formalización del contrato y se destine a ser la vivienda habitual del arrendatario.

c) Que la duración del contrato de arrendamiento sea igual o superior a tres años.

d) Que no se tenga la propiedad o el usufructo sobre más de tres viviendas, excluidas plazas de garaje y trasteros, cualquiera que sea el porcentaje de titularidad.

e) Que declaren en el impuesto sobre la renta de las personas físicas el rendimiento derivado del arrendamiento como rendimientos del capital inmobiliario.

2\. Los requisitos señalados deberán cumplirse en el momento de celebrar el contrato de arrendamiento siendo la deducción aplicable mientras éstos se sigan cumpliendo.

4\. El importe de la deducción se calculará sobre los rendimientos netos reducidos obtenidos por el arrendamiento y declarados por el contribuyente en su autoliquidación no siendo aplicable si se iniciara un procedimiento de verificación de datos, de comprobación limitada o de inspección que tuviera por objeto la comprobación de los rendimientos de capital inmobiliario o de la deducción que terminara con su regularización.
```

**Artículo 9 ter. Deducción autonómica por inversiones en la rehabilitación de viviendas en zonas
rurales para ser destinadas a su alquiler.**

```text
1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica el 15 % de las cantidades que durante el periodo impositivo hayan sido invertidas en actuaciones de rehabilitación de viviendas para ser destinadas a su alquiler, siempre y cuando se cumplan los siguientes requisitos:

c) Que el inmueble sea destinado a ser la vivienda habitual del arrendatario.

e) Si durante los cinco años previstos en la letra anterior se produjeran periodos en los que la vivienda no estuviera efectivamente arrendada por causas no imputables al arrendador, pero se encuentre ofertada para el alquiler, la deducción prevista en este artículo se calculará de forma proporcional al número de días del periodo impositivo en el que se cumplan los requisitos señalados anteriormente.

2\. La base de esta deducción estará constituida por las cantidades satisfechas para la rehabilitación de la vivienda y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de Medidas de Reforma Económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

La base máxima total de la deducción, por contribuyente y vivienda rehabilitada, será de 180.000 euros, o el importe de la rehabilitación de la vivienda que da origen a la deducción si este fuera menor. La base máxima aplicable en cada ejercicio, por declaración, será de 9.040 euros.

En el caso de que se hubiera reconocido el derecho a percibir alguna subvención o ayuda pública relacionada con la rehabilitación, el importe de la ayuda no formará parte de la base de deducción.

4\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto a una misma vivienda y para un mismo periodo impositivo, el coste de la rehabilitación se prorrateará entre ellos según el porcentaje de titularidad, salvo acreditación de un reparto distinto de dicho coste.
```

Las notas de consolidación del BOE (`> <small>…</small>`) de los dos artículos se excluyen de este
fichero: no aportan cuantías ni requisitos y su `>` inicial sería leído por Catala como directiva de
módulo. Su contenido se resume en prosa: los dos artículos se añadieron con efectos 1 de enero de 2025
por la Ley 1/2025 y por el Decreto-ley 1/2025, después de que la Resolución de 22 de noviembre de 2024
dejara sin efecto la redacción anterior del Decreto-ley 2/2024. La redacción transcrita es, por tanto,
la vigente en 2026.

## 1. Cómo se deducen los valores esperados

| Fórmula del BOE | Operador / cálculo | Fuente |
| :--- | :--- | :--- |
| «una deducción en la cuota íntegra autonómica del 100 % del rendimiento neto reducido obtenido por dichos arrendamientos, con un máximo de 1200 euros por contribuyente» (art. 9 bis.1) | `coefficient = 1.0`; deducción = `Money.min of (1 × net_reduced_rental_income), ($1,200.00)`; el 100 % no redondea nada, de modo que no hay producto que arrastrar | lectura literal, ADR 003 §3.b |
| «siempre que concurran los siguientes requisitos» (art. 9 bis.1) y «siendo la deducción aplicable mientras éstos se sigan cumpliendo» (art. 9 bis.2) | `requirements_met` es un hecho del llamador; con `false` la deducción es `$0.00` sea cual sea el rendimiento | lectura literal, ADR 003 §4.4 |
| «el 15 % de las cantidades que durante el periodo impositivo hayan sido invertidas» (art. 9 ter.1) | `coefficient = 0.15` | lectura literal |
| «se calculará de forma proporcional al número de días del periodo impositivo en el que se cumplan los requisitos» (art. 9 ter.1.e) | `day_share = qualifying_days / period_days` en `decimal`, exacta, sin redondeo intermedio; divisor protegido con `Integer.max of (period_days, 1)` | lectura literal, ADR 003 §3.c.1 y §3.e |
| «La base máxima total […] 180.000 euros, o el importe de la rehabilitación […] si este fuera menor. La base máxima aplicable en cada ejercicio, por declaración, será de 9.040 euros» (art. 9 ter.2) | la base es el mínimo de los tres importes: la inversión, el tope anual de `$9,040.00` y el tope total de `$180,000.00` | lectura literal, ADR 003 §3.b |
| Redondeo | `base × 0,15 × day_share` se arrastra en `decimal` y se convierte a `money` **una sola vez**, al céntimo más próximo y mitad al alza | ADR 003 §3.c.1, §3.d.1 y §3.d.4 |
| Suelo de la deducción | toda deducción en cuota se acota en `$0` (ADR 003 §4.1, regla de las deducciones de la Oleada 2): un rendimiento o una inversión negativos —entradas fuera de dominio que el texto no regula— no pueden producir una minoración negativa de la cuota | ADR 003 §4.1 |

### 1.1 Lo que este ticket no tiene

1. **No hay escala autonómica.** Ni el art. 9 bis ni el art. 9 ter traen tramos, tipos progresivos ni
   columna «cuota íntegra»: son un porcentaje único (100 % y 15 %) con un tope en euros. La
   comprobación de la escala y de la columna «cuota íntegra» del cuadro del BOE (ADR 003 §1.2) es de
   `Extremadura_scale`/`Extremadura_tax_liability` (W2-EX-01) y aquí no se ejerce.
2. **No hay `label` ni `exception`.** La `catala-metadata` congelada no declara ninguno y los dos
   preceptos no contienen supuestos de prelación: los requisitos del art. 9 bis.1 son **acumulativos**
   («siempre que concurran los siguientes requisitos») y los del art. 9 ter.1 también, de modo que no
   hay conflicto que encadenar (`AGENTS.md` §1.2). La salvedad del art. 9 bis.2, párrafo segundo
   (fallecimiento del arrendatario antes del plazo o supuestos que no hacen perder la condición de
   vivienda habitual) se resuelve dentro del hecho `requirements_met`, no como excepción del *scope*.
3. **No hay listas ni fechas.** La interfaz son dos importes, un booleano y dos enteros; por eso las
   clases `empty_and_singleton_list` y `boundary_dates` no pertenecen a este ticket.
4. **El censo del art. 9 quater no computa.** El art. 9 ter.1.b) remite a los municipios de menos de
   3.000 habitantes y a los núcleos del censo que crea el art. 9 quater; la pertenencia al censo es un
   hecho acreditado del llamador y el art. 9 quater no fija ninguna cuantía. No genera aserción.

## 2. Art. 9 bis: suelo, requisitos y máximo de 1.200 euros

Base legal: deducción = 100 % del rendimiento neto reducido, con máximo de 1.200 euros por
contribuyente (art. 9 bis.1). El 100 % es la identidad sobre un `money` de dos decimales, así que el
único trabajo del cálculo es el tope y el suelo.

### 2.1 Suelo y primer céntimo

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Cero:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Cero:
  # Art. 9 bis.1 con todos los requisitos del art. 9 bis.1 a) a e) acreditados y rendimiento neto
  # reducido nulo.
  # Cálculo: 100 % × 0,00 = 0,00; el máximo de 1.200,00 no actúa.
  definition result.net_reduced_rental_income equals $0.00
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Un_Centimo:
  # Primer céntimo de rendimiento: el 100 % de 0,01 es 0,01 exacto, sin redondeo y sin que actúe el
  # suelo (ADR 003 §4.1: el suelo solo recorta por debajo de cero).
  definition result.net_reduced_rental_income equals $0.01
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Por_Debajo_Del_Maximo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Por_Debajo_Del_Maximo:
  # El «100 % del rendimiento neto reducido» sin tope: 600,00 está muy por debajo de los 1.200,00.
  # Cálculo: 1,0 × 600,00 = 600,00.
  definition result.net_reduced_rental_income equals $600.00
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $600.00
```

### 2.2 La frontera del máximo de 1.200 euros (u − 0,01, u y u + 0,01)

| Caso | `net_reduced_rental_income` | Cálculo a mano | Salida |
| :--- | ---: | :--- | ---: |
| 2.2.1 | `$1,199.99` | 100 % × 1.199,99 = 1.199,99; 1.199,99 ≤ 1.200,00 | `$1,199.99` |
| 2.2.2 | `$1,200.00` | 100 % × 1.200,00 = 1.200,00; el límite pertenece al tramo inferior (ADR 003 §1.2): «con un máximo de 1200 euros» es `≤` | `$1,200.00` |
| 2.2.3 | `$1,200.01` | 100 % × 1.200,01 = 1.200,01; el tope recorta 0,01 | `$1,200.00` |
| 2.2.4 | `$5,000.00` | el tope recorta 3.800,00 | `$1,200.00` |
| 2.2.5 | `$12,000.00` | el tope recorta 10.800,00; el máximo es por contribuyente, no por vivienda | `$1,200.00` |

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Maximo_Menos_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Maximo_Menos_Un_Centimo:
  # Frontera del art. 9 bis.1 en u − 0,01: 1.199,99 todavía no toca el máximo de 1.200 euros.
  # Cálculo: 100 % × 1.199,99 = 1.199,99 ≤ 1.200,00 → 1.199,99.
  definition result.net_reduced_rental_income equals $1,199.99
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,199.99
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Maximo_Exacto:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Maximo_Exacto:
  # Frontera en u: «con un máximo de 1200 euros por contribuyente» es un límite cerrado, y el
  # límite pertenece al tramo que lo cierra (ADR 003 §1.2). 1.200,00 exactos se deducen íntegros.
  # Cálculo: 100 % × 1.200,00 = 1.200,00 = máximo → 1.200,00.
  definition result.net_reduced_rental_income equals $1,200.00
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Maximo_Mas_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Maximo_Mas_Un_Centimo:
  # Frontera en u + 0,01: el céntimo que excede el máximo se pierde, sin arrastre a otro ejercicio
  # (el art. 9 bis no prevé deducir lo no aplicado).
  # Cálculo: min(1.200,01; 1.200,00) = 1.200,00.
  definition result.net_reduced_rental_income equals $1,200.01
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Cinco_Mil:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Cinco_Mil:
  # El tope es por contribuyente y no por vivienda: un rendimiento agregado de 5.000,00 de varias
  # viviendas en desuso sigue topado en 1.200,00.
  # Cálculo: min(5.000,00; 1.200,00) = 1.200,00.
  definition result.net_reduced_rental_income equals $5,000.00
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Doce_Mil:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Doce_Mil:
  # Segundo punto del tope, lejos de la frontera: el máximo no es proporcional al rendimiento.
  # Cálculo: min(12.000,00; 1.200,00) = 1.200,00.
  definition result.net_reduced_rental_income equals $12,000.00
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,200.00
```

### 2.3 El hecho `requirements_met` del art. 9 bis.1 y 9 bis.2

«Siempre que concurran los siguientes requisitos» (apartado 1) y «siendo la deducción aplicable
mientras éstos se sigan cumpliendo» (apartado 2): sin requisitos no hay deducción, y el importe del
rendimiento no la rescata. Es también el cauce del apartado 4 (procedimiento de verificación,
comprobación limitada o inspección que termine con regularización), que no tiene entrada propia en la
spec congelada.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Sin_Requisitos_Rendimiento_Alto:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Sin_Requisitos_Rendimiento_Alto:
  # Un requisito del art. 9 bis.1 incumplido (por ejemplo, la vivienda no estuvo vacía un año o el
  # contrato no alcanza tres años): «siempre que concurran» deja la deducción en cero aunque el
  # rendimiento sea muy superior al máximo.
  # Cálculo: requirements_met = false → 0,00.
  definition result.net_reduced_rental_income equals $5,000.00
  definition result.requirements_met equals false
  assertion result.vacant_housing_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Sin_Requisitos_Rendimiento_Justo_Bajo_El_Maximo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Sin_Requisitos_Rendimiento_Justo_Bajo_El_Maximo:
  # Un rendimiento de 1.199,99 con los requisitos incumplidos: el tope no es la causa del cero, la
  # causa es el propio art. 9 bis.1. Discrimina un módulo que aplicara el tope pero ignorara
  # `requirements_met`.
  # Cálculo: requirements_met = false → 0,00.
  definition result.net_reduced_rental_income equals $1,199.99
  definition result.requirements_met equals false
  assertion result.vacant_housing_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Sin_Requisitos_Rendimiento_Cero:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Sin_Requisitos_Rendimiento_Cero:
  # Las dos puertas cerradas a la vez: ni hay requisitos ni hay rendimiento.
  # Cálculo: 0,00.
  definition result.net_reduced_rental_income equals $0.00
  definition result.requirements_met equals false
  assertion result.vacant_housing_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Sin_Requisitos_Rendimiento_Negativo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Sin_Requisitos_Rendimiento_Negativo:
  # El suelo de la deducción y el requisito incumplido coinciden en la misma salida: cero.
  # Cálculo: requirements_met = false → 0,00.
  definition result.net_reduced_rental_income equals -$1,000.00
  definition result.requirements_met equals false
  assertion result.vacant_housing_lease_deduction = $0.00
```

### 2.4 Importes negativos (clase `negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Negativo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Negativo:
  # Clase de entrada «negative_money». Un rendimiento neto reducido negativo no está regulado por el
  # art. 9 bis, y una deducción en cuota nunca es una minoración negativa (ADR 003 §4.1).
  # Cálculo: 100 % × (−1.000,00) = −1.000,00 → suelo en 0,00.
  definition result.net_reduced_rental_income equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Negativo_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraVacantHousingLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Vacancia_Rendimiento_Negativo_Un_Centimo:
  # Clase «negative_money» en el extremo inferior: el céntimo negativo también se acota, sin
  # tolerancia de redondeo.
  # Cálculo: 100 % × (−0,01) = −0,01 → suelo en 0,00.
  definition result.net_reduced_rental_income equals -$0.01
  definition result.requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.00
```

## 3. Art. 9 ter: base máxima anual de 9.040 euros

Base = mínimo de la inversión, de los `$9,040.00` aplicables en cada ejercicio y de los `$180,000.00`
totales por contribuyente y vivienda (art. 9 ter.2). Con días de cumplimiento completos
(`365/365`) la fracción del art. 9 ter.1.e vale 1 y la deducción es `base × 0,15`.

### 3.1 Suelo, primer céntimo y el medio céntimo del 15 %

| Caso | `rehabilitation_investment_amounts` | Cálculo a mano | Salida |
| :--- | ---: | :--- | ---: |
| 3.1.1 | `$0.00` | 0,15 × 0,00 = 0,0000 | `$0.00` |
| 3.1.2 | `$0.01` | 0,15 × 0,01 = 0,0015 → por debajo de medio céntimo | `$0.00` |
| 3.1.3 | `$0.10` | 0,15 × 0,10 = 0,0150 → **medio céntimo exacto**, sube a 0,02 (ADR 003 §3.e.1: se redondea, no se trunca) | `$0.02` |
| 3.1.4 | `$1,000.00` | 0,15 × 1.000,00 = 150,00 exactos | `$150.00` |
| 3.1.5 | `$5,000.00` | 0,15 × 5.000,00 = 750,00 exactos | `$750.00` |

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Cero:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Cero:
  # Art. 9 ter.1 sin inversión en el período: no hay «cantidades […] invertidas» que retribuir.
  # Cálculo: 0,15 × 0,00 × 365/365 = 0,00.
  definition result.rehabilitation_investment_amounts equals $0.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Un_Centimo:
  # Clase «negative_money» y suelo, lado positivo mínimo: 0,0015 de deducción no alcanza el medio
  # céntimo, así que el valor es cero por redondeo y no por el suelo.
  # Cálculo: 0,15 × 0,01 = 0,0015 → 0,00.
  definition result.rehabilitation_investment_amounts equals $0.01
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Diez_Centimos:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Diez_Centimos:
  # Medio céntimo exacto: 0,15 × 0,10 = 0,015. ADR 003 §3.e.1 y §3.d.1 mandan redondear al
  # céntimo más próximo y mitad al alza, de modo que la salida es 0,02 y no 0,01 (truncar daría
  # 0,01, que es la lectura que se descarta).
  # Cálculo: 0,15 × 0,10 × 1 = 0,015 → 0,02.
  definition result.rehabilitation_investment_amounts equals $0.10
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Mil:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Mil:
  # «el 15 % de las cantidades […] invertidas» sin que actúe ningún tope.
  # Cálculo: 0,15 × 1.000,00 = 150,00.
  definition result.rehabilitation_investment_amounts equals $1,000.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Cinco_Mil:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Cinco_Mil:
  # Cálculo sin tope por debajo de la base máxima anual.
  # Cálculo: 0,15 × 5.000,00 = 750,00.
  definition result.rehabilitation_investment_amounts equals $5,000.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $750.00
```

### 3.2 La frontera de los 9.040 euros (u − 0,01, u y u + 0,01)

La base máxima «aplicable en cada ejercicio, por declaración» es de 9.040 euros (art. 9 ter.2,
párrafo segundo). Con la fracción de días en 1:

| Caso | Inversión | Base | Cálculo a mano | Salida |
| :--- | ---: | ---: | :--- | ---: |
| 3.2.1 | `$9,039.99` | 9.039,99 | 0,15 × 9.039,99 = 1.355,9985 → 1.356,00 | `$1,356.00` |
| 3.2.2 | `$9,040.00` | 9.040,00 | 0,15 × 9.040,00 = 1.356,00 exactos | `$1,356.00` |
| 3.2.3 | `$9,040.01` | 9.040,00 | el tope recorta 0,01 de base; 0,15 × 9.040,00 = 1.356,00 | `$1,356.00` |

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Base_Menos_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Base_Menos_Un_Centimo:
  # Frontera de los 9.040 euros en u − 0,01: todavía no actúa el tope anual.
  # Cálculo: 0,15 × 9.039,99 = 1.355,9985 → 1.356,00.
  definition result.rehabilitation_investment_amounts equals $9,039.99
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Base_Exacta:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Base_Exacta:
  # Frontera en u: la base máxima anual es de 9.040 euros y el límite pertenece al tramo que lo
  # cierra (ADR 003 §1.2), de modo que la inversión íntegra es base.
  # Cálculo: 0,15 × 9.040,00 = 1.356,00.
  definition result.rehabilitation_investment_amounts equals $9,040.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Base_Mas_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Base_Mas_Un_Centimo:
  # Frontera en u + 0,01: el céntimo que excede la base máxima anual no se deduce en este ejercicio
  # y el precepto no prevé arrastre (solo el tope total de los 180.000 euros mira más allá del año).
  # Cálculo: min(9.040,01; 9.040,00) = 9.040,00 → 0,15 × 9.040,00 = 1.356,00.
  definition result.rehabilitation_investment_amounts equals $9,040.01
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```

### 3.3 La frontera de los 180.000 euros (u − 0,01, u y u + 0,01)

«La base máxima total de la deducción, por contribuyente y vivienda rehabilitada, será de 180.000
euros, o el importe de la rehabilitación de la vivienda que da origen a la deducción si este fuera
menor» (art. 9 ter.2). Es un tope que opera sobre el total de la vida de la vivienda, no sobre el
ejercicio; en un solo período impositivo manda el tope anual de 9.040 euros, y por eso los tres
puntos de la frontera de 180.000 euros dan la misma deducción que 9.040 euros. Los tres casos
discriminan a la vez un módulo que **no** aplicara el tope anual (daría 27.000,00 y 27.000,00 en los
dos primeros) y un módulo sin tope alguno.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Total_Menos_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Total_Menos_Un_Centimo:
  # Frontera del tope total en u − 0,01: 179.999,99 de inversión cabe entera en el tope total de
  # 180.000 euros, pero el tope anual de 9.040 euros la recorta a 9.040,00.
  # Cálculo: min(179.999,99; 9.040,00; 180.000,00) = 9.040,00 → 0,15 × 9.040,00 = 1.356,00.
  definition result.rehabilitation_investment_amounts equals $179,999.99
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Total_Exacto:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Total_Exacto:
  # Frontera en u del tope total: 180.000,00 es base íntegra en el total y el tope anual sigue
  # mandando en el ejercicio.
  # Cálculo: min(180.000,00; 9.040,00; 180.000,00) = 9.040,00 → 1.356,00.
  definition result.rehabilitation_investment_amounts equals $180,000.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Total_Mas_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Total_Mas_Un_Centimo:
  # Frontera en u + 0,01 del tope total: el céntimo que excede los 180.000 euros nunca será base,
  # ni en este ejercicio ni en los siguientes.
  # Cálculo: min(180.000,01; 9.040,00; 180.000,00) = 9.040,00 → 1.356,00.
  definition result.rehabilitation_investment_amounts equals $180,000.01
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,356.00
```

## 4. Art. 9 ter.1.e): proporción por días y redondeo único

«la deducción prevista en este artículo se calculará de forma proporcional al número de días del
periodo impositivo en el que se cumplan los requisitos». La fracción `qualifying_days / period_days`
se arrastra en `decimal` y se multiplica al final, con una sola conversión a `money`
(ADR 003 §3.c.1 y §3.d.1).

| Caso | Inversión | Días | Fracción | Cálculo exacto | Salida |
| :--- | ---: | :---: | :---: | :--- | ---: |
| 4.1 | `$6,000.00` | 366/366 | 1 | 0,15 × 6.000,00 = 900,00 | `$900.00` |
| 4.2 | `$6,000.00` | 365/366 | 0,9972677595… | 900,00 × 365/366 = 897,5409836… | `$897.54` |
| 4.3 | `$6,000.00` | 182/365 | 0,4986301369… | 900,00 × 182/365 = 448,7671232… → 448,77 (truncar daría 448,76) | `$448.77` |
| 4.4 | `$9,040.00` | 365/366 | 0,9972677595… | 1.356,00 × 365/366 = 1.352,2950819… → 1.352,30 (truncar daría 1.352,29) | `$1,352.30` |
| 4.5 | `$9,039.99` | 365/366 | 0,9972677595… | 1.355,9985 × 365/366 = 1.352,2935860… → 1.352,29 (un céntimo menos que con la base topada) | `$1,352.29` |
| 4.6 | `$9,040.00` | 182/365 | 0,4986301369… | 1.356,00 × 182/365 = 676,1424657… | `$676.14` |
| 4.7 | `$9,040.00` | 1/365 | 0,0027397260… | 1.356,00 × 1/365 = 3,7150684… | `$3.72` |
| 4.8 | `$9,040.00` | 364/365 | 0,9972602739… | 1.356,00 × 364/365 = 1.352,2849315… | `$1,352.28` |
| 4.9 | `$9,040.00` | 0/365 | 0 | 1.356,00 × 0 = 0 | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Dias_Anio_Bisiesto_Completo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Dias_Anio_Bisiesto_Completo:
  # Período impositivo de 366 días con cumplimiento íntegro: la fracción vale exactamente 1.
  # Cálculo: 0,15 × 6.000,00 × 366/366 = 900,00.
  definition result.rehabilitation_investment_amounts equals $6,000.00
  definition result.qualifying_days equals 366
  definition result.period_days equals 366
  assertion result.rural_rehabilitation_for_lease_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Dias_Uno_Menos_En_Bisiesto:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Dias_Uno_Menos_En_Bisiesto:
  # 365 días de cumplimiento sobre un período de 366: la proporción es un cociente exacto que se
  # arrastra en decimal y se redondea una sola vez, al final.
  # Cálculo: 900,00 × 365/366 = 328.500/366 = 897,5409836… → 897,54.
  definition result.rehabilitation_investment_amounts equals $6,000.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 366
  assertion result.rural_rehabilitation_for_lease_deduction = $897.54
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Medio_Anio_No_Bisiesto:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Medio_Anio_No_Bisiesto:
  # Un período en que la vivienda solo cumple 182 días de un año de 365. El cociente no es exacto y
  # la salida discrimina redondeo (448,77) frente a truncamiento (448,76).
  # Cálculo: 900,00 × 182/365 = 163.800/365 = 448,7671232… → 448,77.
  definition result.rehabilitation_investment_amounts equals $6,000.00
  definition result.qualifying_days equals 182
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $448.77
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Base_Maxima_Con_Bisiesto:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Base_Maxima_Con_Bisiesto:
  # Base en el tope anual y período de 366 días con 365 de cumplimiento: el tope se aplica antes
  # de la fracción y la conversión a money es única.
  # Cálculo: 0,15 × 9.040,00 = 1.356,00; 1.356,00 × 365/366 = 494.940/366 = 1.352,2950819… →
  # 1.352,30 (truncar daría 1.352,29).
  definition result.rehabilitation_investment_amounts equals $9,040.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 366
  assertion result.rural_rehabilitation_for_lease_deduction = $1,352.30
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Base_Menos_Un_Centimo_Con_Bisiesto:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Base_Menos_Un_Centimo_Con_Bisiesto:
  # El par que fija el tope anual cuando la fracción de días no es 1: con 9.039,99 de inversión y
  # 365/366 la deducción baja un céntimo respecto del caso con la base topada (1.352,30).
  # Cálculo: 0,15 × 9.039,99 = 1.355,9985; × 365/366 = 1.352,2935860… → 1.352,29.
  definition result.rehabilitation_investment_amounts equals $9,039.99
  definition result.qualifying_days equals 365
  definition result.period_days equals 366
  assertion result.rural_rehabilitation_for_lease_deduction = $1,352.29
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Base_Maxima_Medio_Anio:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Base_Maxima_Medio_Anio:
  # Inversión muy por encima del tope anual, con la mitad del año de cumplimiento: la base se topa
  # primero y la fracción se aplica sobre el tope.
  # Cálculo: 0,15 × 9.040,00 = 1.356,00; 1.356,00 × 182/365 = 246.792/365 = 676,1424657… → 676,14.
  definition result.rehabilitation_investment_amounts equals $50,000.00
  definition result.qualifying_days equals 182
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $676.14
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Un_Dia:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Un_Dia:
  # Un solo día de cumplimiento sobre 365: la deducción es proporcional y no cero, porque la
  # letra e) del art. 9 ter.1 no exige un mínimo de días.
  # Cálculo: 1.356,00 × 1/365 = 1.356/365 = 3,7150684… → 3,72.
  definition result.rehabilitation_investment_amounts equals $9,040.00
  definition result.qualifying_days equals 1
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $3.72
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Un_Dia_Menos:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Un_Dia_Menos:
  # 364 de 365 días, el punto inmediatamente anterior al año completo: la proporción recorta
  # 3,72 euros respecto de la deducción íntegra de 1.356,00.
  # Cálculo: 1.356,00 × 364/365 = 493.584/365 = 1.352,2849315… → 1.352,28.
  definition result.rehabilitation_investment_amounts equals $9,040.00
  definition result.qualifying_days equals 364
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $1,352.28
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Cero_Dias:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Cero_Dias:
  # Ningún día del período cumple los requisitos: la proporción vale 0 y la deducción es cero,
  # aunque la inversión sea la máxima.
  # Cálculo: 1.356,00 × 0/365 = 0,00.
  definition result.rehabilitation_investment_amounts equals $9,040.00
  definition result.qualifying_days equals 0
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $0.00
```

## 5. Divisor a cero (clase `zero_divisor`)

El único divisor del *scope* es `period_days` (denominador de la fracción del art. 9 ter.1.e), que la
spec congelada declara `integer` y cuyo contrato dice que el llamador «garantiza un valor positivo».
La convención de la flota blinda todo divisor con `Integer.max of (n, 1)` (`AGENTS.md` §5, chuleta), de
modo que un cero del llamador no puede reventar el cociente: con `Integer.max of (0, 1)` la fracción es
`0/1 = 0` y la deducción queda en `$0.00` sin `DivisionByZero`.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Divisor_Cero:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Divisor_Cero:
  # Clase de entrada «zero_divisor»: período impositivo de 0 días, dato fuera de dominio del
  # llamador. Con el divisor blindado a 1 la fracción es 0/1 = 0.
  # Cálculo: 0,15 × 9.040,00 × 0/1 = 0,00.
  definition result.rehabilitation_investment_amounts equals $9,040.00
  definition result.qualifying_days equals 0
  definition result.period_days equals 0
  assertion result.rural_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Divisor_Cero_Sin_Inversion:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Divisor_Cero_Sin_Inversion:
  # El divisor a cero con la base también a cero: las dos puertas cerradas, sin cociente que
  # resolver.
  # Cálculo: 0,15 × 0,00 × 0/1 = 0,00.
  definition result.rehabilitation_investment_amounts equals $0.00
  definition result.qualifying_days equals 0
  definition result.period_days equals 0
  assertion result.rural_rehabilitation_for_lease_deduction = $0.00
```

## 6. Importes negativos del art. 9 ter (clase `negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Negativa:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Negativa:
  # Clase «negative_money»: una «cantidad invertida» negativa no es una cantidad satisfecha y el
  # art. 9 ter no la regula; una deducción en cuota nunca minora en negativo (ADR 003 §4.1).
  # Cálculo: 0,15 × (−1.000,00) = −150,00 → suelo en 0,00.
  definition result.rehabilitation_investment_amounts equals -$1,000.00
  definition result.qualifying_days equals 365
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Negativa_Un_Centimo:
  output result scope Extremadura_vacant_housing_and_rehabilitation_deductions.ExtremaduraRuralRehabilitationForLeaseDeduction

scope Test_Oracle_Extremadura_W2EX06_Rehabilitacion_Inversion_Negativa_Un_Centimo:
  # El céntimo negativo, con cero días además: el suelo no depende del redondeo.
  # Cálculo: 0,15 × (−0,01) × 0/365 = 0,00 → 0,00.
  definition result.rehabilitation_investment_amounts equals -$0.01
  definition result.qualifying_days equals 0
  definition result.period_days equals 365
  assertion result.rural_rehabilitation_for_lease_deduction = $0.00
```
