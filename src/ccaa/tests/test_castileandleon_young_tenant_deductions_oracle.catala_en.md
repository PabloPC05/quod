> Using CastileAndLeon_young_tenant_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CL-10 Deducción por el arrendamiento de la vivienda habitual por jóvenes, con el límite conjunto del medio rural

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket
sin ajustar el caso.

Texto fijado: `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (BOCL-h-2013-90254, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), artículo 7, apartados **4** (líneas 354-356) y **5**
(líneas 358-362), y artículo **10.1** (línea 474) para el límite de renta. La interfaz que se prueba
es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/castilla_y_leon.json`, con
huella `161ccc8f86d7491c651ae5836099931d276192f3cc836dc46a18747663288c4c`.

## 0. Texto de los tres preceptos (cita literal)

### Artículo 7.4 — líneas 354-356

```text
4\. Por el arrendamiento de la vivienda habitual por jóvenes.

Los contribuyentes menores de 36 años que durante el período impositivo satisfagan cantidades en concepto de alquiler de su vivienda habitual situada en Castilla y León podrán deducirse el 20 % de las cantidades satisfechas con un límite de 459 euros, con carácter general.
```

### Artículo 7.5 — líneas 358-362

```text
5\. Por el arrendamiento de la vivienda habitual por jóvenes en el medio rural.

El porcentaje establecido en el apartado anterior será el 25 % con un límite de 612 euros cuando la vivienda habitual se encuentre situada en un municipio o en una entidad local menor de la Comunidad de Castilla y León que no exceda de 10.000 habitantes, con carácter general, o de 3.000 habitantes, si dista menos de 30 kilómetros de la capital de la provincia.

El importe deducible por el contribuyente por aplicación de los apartados 4 y 5 anteriores no podrá superar la diferencia entre las cantidades efectivamente satisfechas por el mismo en concepto de renta de alquiler y el importe del total de las ayudas que perciba de cualquier administración o ente público por dicho concepto.
```

### Artículo 10.1 — línea 474

```text
1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **«menores de 36 años» → `completed_age < 36`** (art. 61.3.ª LIRPF y ADR 003 §1.1, fila «menor de
   N años»). La edad es la **cumplida** en la fecha de devengo, con el aniversario recortado al último
   día del mes cuando el día de nacimiento no existe en el año de referencia
   (`Fiscal_types.CompletedAge`, art. 5.1 CC y ADR 003 §2.2). **Quien cumple 36 años el mismo día del
   devengo ya no es «menor de 36»**; quien los cumple al día siguiente, sí (§3). El recorte del
   aniversario **no puede cambiar el importe de este umbral**: 36 es múltiplo de 4, así que el 36.º
   aniversario de un nacimiento del 29 de febrero vuelve a caer en un año bisiesto y no hay día que
   recortar. Por eso §3.9 fija la edad y la frontera de fin de mes con fechas que existen en el
   calendario, y §16.6 razona por qué la clase `boundary_dates` se cubre así.
2. **«no exceda de 10.000 habitantes» / «no exceda de 3.000 habitantes» → `<=`** (ADR 003 §1.1, fila
   «no supere / no exceda»): **10.000 habitantes cumplen** y 10.001 no; **3.000 cumplen** y 3.001 no
   (§5 y §6).
3. **«dista menos de 30 kilómetros» → `distance < 30`** (ADR 003 §1.1, fila «inferior a U»): **29 km
   cumplen** y **30 km no**. El límite de 30 km no pertenece al supuesto rural por la distancia, sino
   al «carácter general» de los 10.000 habitantes (§7).
4. **La lectura de las dos magnitudes del art. 7.5 es la que da efecto a las dos.** El precepto fija
   «10.000 habitantes, con carácter general, o de 3.000 habitantes, si dista menos de 30 kilómetros de
   la capital de la provincia». Leído como disyunción pura, el umbral de 3.000 sería superfluo (todo
   municipio de menos de 3.000 habitantes ya está por debajo de 10.000) y el texto legal no contiene
   cláusulas inútiles: la única lectura que da contenido a las dos cifras es que **los 3.000 son la
   regla especial del municipio próximo a la capital** (a menos de 30 km) y los 10.000 la regla
   general. Este fichero modela por tanto
   `rural ≡ población <= 10.000 and (distancia >= 30 or población <= 3.000)`.
   De ahí la consecuencia que separa los dos porcentajes: **un municipio que no exceda de 10.000
   habitantes es medio rural aunque diste de la capital**, y el 20 % del art. 7.4 con su tope de 459
   exige un municipio de **más de 10.000 habitantes** (o de más de 3.000 si dista menos de 30 km). Los
   casos que necesitan una vivienda no rural usan 15.000 habitantes a 45 km, 12.000 y 20.000: con
   5.000 habitantes a 45 km, 9.000 a 50 km u 8.000 a 60 km el municipio **sí** es rural y el porcentaje
   es el 25 % del art. 7.5.
   Es la frontera que separan §5, §6 y §7, y queda abierta como duda en el cierre JSON porque la
   `catala-metadata` congelada no la fija.
5. **El tope del art. 7.4 (459) y el del art. 7.5 (612) son importes de deducción**, no bases: se
   aplican **después** del producto, con `Money.min` sobre el importe ya calculado (ADR 003 §3.b). Leer
   los 459 como base del alquiler daría `459 × 20 % = 91,80`, que no es lo que dice el texto.
6. **Un solo producto y un solo redondeo** (ADR 003 §3.c.1 y §3.d.1): la deducción de cada contrato es
   `decimal (porcentaje) × decimal (cantidad)` convertida a `money` **una sola vez**; con varios
   contratos la suma se compone también en `decimal` y se convierte una sola vez (`rounding_notes` del
   ticket). Ningún caso de este fichero encadena dos productos ni dos divisiones.
7. **Redondeo de `money`**: al céntimo más próximo, **mitad alejándose de cero** (ADR 003 §3.d.1).
   Ejemplos usados aquí: `2.294,99 × 20 % = 458,998` → `$459.00`; `2.447,90 × 25 % = 611,975` →
   `$611.98`; `2.447,99 × 25 % = 611,9975` → `$612.00`; `0,01 × 20 % = 0,002` → `$0.00`.
8. **Art. 7.5, párrafo segundo: el tope es la renta neta de ayudas.** El importe deducible no puede
   superar `total de rentas satisfechas − total de ayudas públicas percibidas`, con `Money.min` sobre
   el producto ya acotado por 459/612, y el resultado **no puede ser negativo** (§10). Este tope es
   **adicional** a los de 459 y 612, no los sustituye: se aplica el menor de los tres (§10.7).
9. **Suelo `$0` en la deducción y en cada sumando por separado** (ADR 003 §4.1): un contrato con
   cantidad negativa aporta `$0.00` a la suma, y el total nunca es negativo (§10.5, §10.6, §13.8,
   §13.9).
10. **«supere la cuantía de 18.900 euros» → aplica si `base imponible total − mínimo <= U`** (ADR 003
    §1.1, fila «exceda de»: el precepto excluye cuando **supera**, luego el requisito se cumple con
    `<=`). La base imponible total es `general + ahorro` y se le resta el mínimo personal y familiar
    estatal. **18.900,00 € cumple** y 18.900,01 € no en individual; **31.500,00 € cumple** y 31.500,01
    € no en conjunta (§11 y §12).
11. **Los dos umbrales de renta son excluyentes por modo de declaración.** El art. 10.1 fija 18.900
    «en tributación individual» y 31.500 «en el caso de tributación conjunta»: el de conjunta **no** se
    extiende a la individual (§12.4) y el de individual **no** limita a la conjunta (§12.5).
12. **Los apartados 4 y 5 están sujetos al límite de renta.** El art. 10.1 exceptúa «el artículo 7
    (apartado 2 y 3)»; los apartados 4 y 5 **no** figuran en la lista de excepciones, así que la
    deducción por arrendamiento de jóvenes del art. 7 sí se pierde por base imponible (§12, §14).
13. **No hay cadena de `label`/`exception` en estos dos apartados.** El art. 7.5 no es una excepción
    del art. 7.4 que excluya un supuesto: es la misma deducción con otro porcentaje y otro tope cuando
    la vivienda es rural, de modo que no hay dos supuestos que puedan concurrir sobre la misma
    definición (ADR 003 §4.3). Lo que sí hay son **requisitos acumulativos** (edad, límite de renta,
    vivienda habitual en Castilla y León, titularidad del contrato), y cada uno **frena la deducción en
    solitario**: §3.2, §12.4 y §14 lo fijan con el resto de condiciones cumplidas.
14. **Hechos que acredita el llamador y que la `catala-metadata` no recibe como entrada.** Que la
    vivienda sea la habitual del contribuyente y esté situada en Castilla y León (arts. 7.4 y 10.2.e),
    que el contribuyente sea titular del contrato de arrendamiento (Manual de Renta 2025) y que el
    municipio sea «entidad local menor» son hechos constitutivos: quien invoca el *scope* afirma que
    concurren (ADR 003 §4.4). No hay campo donde hacerlos fallar y este fichero no los prueba.
15. **Sin escala autonómica y sin divisor en este ticket.** El *scope* no calcula cuota íntegra
    autonómica —las fronteras de la escala de Castilla y León son de `W2-CL-01`— y el backlog declara
    `zero_divisor_fields: []`: ningún campo divide, así que la clase `zero_divisor` y las fronteras de
    tramos no tienen evidencia posible aquí (§16).
16. **Valores de las entradas no protagonistas de cada caso**, para no repetirlos en la prosa:
    contribuyente nacido el `|1995-06-15|` (31 años al devengo, cumple el art. 7.4), devengo
    `|2026-12-31|`, `general_tax_base` `$15,000.00`, `savings_tax_base` `$2,000.00`,
    `state_personal_and_family_allowance` `$2,000.00` (base menos mínimo `15.000,00 €`, por debajo del
    umbral individual) y `filing_mode` `Individual`. Cada caso escribe **todas** las entradas: las
    únicas que se mueven respecto de esta base son las que el caso nombra.
17. **Los tests solo pueden afirmar sobre la salida.** En un `#[test]` de Catala el `result` es el
    registro de **salidas** del *scope*, así que las variables `internal` de la `catala-metadata`
    (`taxpayer_age`, `income_limit_met`, `total_rent_amount_paid`, `joint_maximum_deduction`,
    `rents_net_of_aids_limit`…) no son afirmables. Por eso cada caso aísla un único requisito con todo
    lo demás cumplido y comprueba solo `young_tenant_deduction`: si el importe coincide en las dos
    direcciones de la frontera, la variable interna que lo gobierna no puede estar mal.

## 2. Aritmética a mano

### 2.1 La fórmula del *scope*

```
edad_ok    ≡ completed_age(devengo) < 36                                       (art. 7.4 + 61.3.ª)
renta_ok   ≡ general + ahorro − mínimo <= 18.900 (individual) | 31.500 (conjunta)    (art. 10.1)

por contrato i:
  rural_i    ≡ población_i <= 10.000 and (distancia_i >= 30 or población_i <= 3.000)
  pct_i      ≡ 25 % si rural_i, 20 % en otro caso                             (arts. 7.4 y 7.5)
  producto_i ≡ pct_i × cantidad_i                                             (en decimal)

bruto      ≡ Σ_i max(producto_i, 0)                                           (suelo por sumando)
tope       ≡ 612 si algún contrato es rural (art. 7.5); 459 en otro caso      (art. 7.4)
renta_neta ≡ Σ_i cantidad_i − Σ_i ayudas_i                                   (art. 7.5, párr. 2.º)
deducción  ≡ if edad_ok and renta_ok then max(min(bruto, tope, renta_neta), 0) else 0
```

### 2.2 Los dos topes y su frontera en la cantidad satisfecha

| Tope | Producto que lo alcanza | Cantidad `u` | `u − 0,01` | `u` | `u + 0,01` |
| ---: | :--- | ---: | ---: | ---: | ---: |
| 459 | 20 % | `$2,295.00` | 458,998 → `$459.00` | 459,000 → `$459.00` | 459,002 → `$459.00` (tope) |
| 612 | 25 % | `$2,448.00` | 611,9975 → `$612.00` | 612,000 → `$612.00` | 612,0025 → `$612.00` (tope) |

`u − 0,01` ya llega al tope por redondeo, así que la fila que **discrimina** el tope está un céntimo
más abajo en la escala del producto: en el tope de 459, `$2,294.90 → 458,98` (§8.1) frente a
`$2,295.10 → 459,02 sin tope, 459,00 con él` (§8.5); en el de 612, `$2,447.90 → 611,975 → 611,98`
(§9.1) frente a `$2,448.01 → 612,0025 → 612,00` (§9.4).

### 2.3 Los umbrales del art. 7.5, aislados uno por uno

| Umbral | Se aísla con | Frontera |
| :--- | :--- | :--- |
| 10.000 habitantes | distancia ≥ 30 km (nunca entra la regla de los 3.000) | 9.999 rural · 10.000 rural · 10.001 no rural |
| 3.000 habitantes | distancia 20 km (< 30) | 2.999 rural · 3.000 rural · 3.001 no rural |
| 30 kilómetros | población 5.000 (entre 3.000 y 10.000) | 29 km no rural · 30 km rural · 31 km rural |

En las tres tablas la cantidad satisfecha es `$2,000.00`, elegida para que el porcentaje decida sin que
ningún tope muerda: `25 % × 2.000,00 = 500,00` (rural) frente a `20 % × 2.000,00 = 400,00` (general).

### 2.4 El tope de renta neta de ayudas, sobre `$1,000.00` de alquiler general

Producto: `20 % × 1.000,00 = 200,00`; tope del art. 7.4: 459,00.

| Ayudas | Renta neta | Producto | Menor de los tres | Esperado |
| ---: | ---: | ---: | ---: | ---: |
| `$799.99` | 200,01 | 200,00 | 200,00 | `$200.00` |
| `$800.00` | 200,00 | 200,00 | 200,00 | `$200.00` |
| `$800.01` | 199,99 | 200,00 | 199,99 | `$199.99` |
| `$900.00` | 100,00 | 200,00 | 100,00 | `$100.00` |
| `$1,000.00` | 0,00 | 200,00 | 0,00 | `$0.00` |
| `$1,200.00` | −200,00 | 200,00 | −200,00 → suelo | `$0.00` |

### 2.5 Los umbrales de renta del art. 10.1 (base imponible total menos mínimo)

| Umbral | Modo | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | ---: | ---: | ---: |
| `$18,900.00` | Individual | 18.899,99 → aplica | 18.900,00 → aplica | 18.900,01 → no aplica |
| `$31,500.00` | Conjunta | 31.499,99 → aplica | 31.500,00 → aplica | 31.500,01 → no aplica |

## 3. Art. 7.4 y 61.3.ª — la frontera de los 36 años

Canónico de todos los casos: un contrato en un municipio de 15.000 habitantes, que excede los 10.000
del art. 7.5 y por tanto **no** es medio rural (§1.4), `$1,000.00` de alquiler sin ayudas →
`20 % × 1.000,00 = 200,00`, muy por debajo de todos los topes, de modo que el único resorte es la
edad.

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Age_35_Birthday_Reached:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Age_35_Birthday_Reached:
  # u - 0,01 en años: nacido el 01-01-1991, al devengo 31-12-2026 tiene 35 años cumplidos (su
  # 36.º aniversario es el 01-01-2027). «Menor de 36 años» se cumple (35 < 36):
  # 20 % × 1.000,00 = 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Age_36_At_Devengo:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Age_36_At_Devengo:
  # u en años: nacido el 31-12-1990, cumple 36 años EXACTAMENTE el día del devengo (31-12-2026),
  # de modo que ese día ya no es «menor de 36» y no hay deducción aunque el alquiler sea el mismo.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Age_36_One_Day_Over:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Age_36_One_Day_Over:
  # u + 0,01 en años: nacido el 30-12-1990, el devengo le pilla con 36 años cumplidos y un día:
  # la deducción es 0,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1990-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Age_35_One_Day_Under:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Age_35_One_Day_Under:
  # Simétrico del anterior por abajo: nacido el 02-01-1991 tiene 35 años al devengo y cumple el
  # requisito: 20 % × 1.000,00 = 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1991-01-02|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Age_34_Anniversary_Pending:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Age_34_Anniversary_Pending:
  # Fecha de devengo de fin de mes (27-02-2026) con un aniversario aún no llegado: nacido el
  # 28-02-1991, al 27-02-2026 no ha cumplido los 35 (los cumple al día siguiente), luego tiene
  # 34 años cumplidos y el requisito se cumple: 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1991-02-28|
  definition result.accrual_date equals |2026-02-27|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Age_Month_End_Accrual:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Age_Month_End_Accrual:
  # Devengo en el último día de febrero (28-02-2026) con nacimiento el día 1.º del mes siguiente:
  # nacido el 01-03-1991, ese día no ha llegado su aniversario y tiene 34 años cumplidos.
  # Deducción 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1991-03-01|
  definition result.accrual_date equals |2026-02-28|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Age_Month_End_Day_Before:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Age_Month_End_Day_Before:
  # Frontera de fin de mes por abajo: nacido el 31-01-1990 y devengo el 30-01-2026. Su 36.º
  # aniversario es el 31-01-2026, que todavía no ha llegado, así que tiene 35 años cumplidos y
  # deduce 20 % × 1.000,00 = 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1990-01-31|
  definition result.accrual_date equals |2026-01-30|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Age_Month_End_At:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Age_Month_End_At:
  # La otra mitad de la frontera de fin de mes: el mismo nacimiento (31-01-1990) con el devengo
  # el 31-01-2026 ya cumple los 36 años y no hay deducción.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1990-01-31|
  definition result.accrual_date equals |2026-01-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Age_Leap_Birthday:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Age_Leap_Birthday:
  # Fecha de nacimiento del 29 de febrero (1992, año bisiesto) con devengo de fin de mes
  # (28-02-2026): el aniversario de 34 años se recorta al último día de febrero (art. 5.1 CC y
  # ADR 003 §2.2) y la edad cumplida es 34, así que deduce 200,00. Un cálculo que restara años en
  # crudo diría 35 ese día (§16.6: con este umbral el recorte no cambia el importe).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

## 4. Los dos porcentajes: 20 % (art. 7.4) y 25 % (art. 7.5)

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Percentage_20_General:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Percentage_20_General:
  # Valor exacto del 20 % con la vivienda fuera del medio rural (15.000 habitantes, por encima de
  # los 10.000 del art. 7.5):
  # 0,20 × 1.000,00 = 200,00, por debajo del tope de 459.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Percentage_25_Rural:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Percentage_25_Rural:
  # Valor exacto del 25 % con la misma cantidad y el mismo contribuyente: basta con que la vivienda
  # esté en el medio rural (2.500 habitantes a 45 km). 0,25 × 1.000,00 = 250,00 (tope 612).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 2500 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $250.00
```

## 5. Art. 7.5 — umbral de 10.000 habitantes (con distancia ≥ 30 km)

Distancia 45 km en los tres casos: la regla especial de los 3.000 no puede decidir y el único resorte
es la población. Alquiler `$2,000.00` → rural `500,00`, general `400,00`.

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Population_10000_Under:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Population_10000_Under:
  # u - 1 habitante: 9.999 habitantes a 45 km. Rural: 0,25 × 2.000,00 = 500,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 9999 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Population_10000_At:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Population_10000_At:
  # u: 10.000 habitantes exactos. «No exceda de 10.000» es <= (ADR 003 §1.1), luego sigue siendo
  # rural: 500,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 10000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Population_10000_Over:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Population_10000_Over:
  # u + 1 habitante: 10.001 habitantes a 45 km exceden el umbral, la vivienda no es rural y el
  # art. 7.4 da 0,20 × 2.000,00 = 400,00 con el tope de 459.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 10001 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $400.00
```

## 6. Art. 7.5 — umbral de 3.000 habitantes (con distancia < 30 km)

Distancia 20 km en los tres casos: el municipio está próximo a la capital, así que la regla especial de
los 3.000 habitantes sustituye a la general de los 10.000 (§1.4).

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Population_3000_Under:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Population_3000_Under:
  # u - 1 habitante: 2.999 habitantes a 20 km. Rural: 0,25 × 2.000,00 = 500,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 2999 -- distance_to_provincial_capital_km: 20 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Population_3000_At:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Population_3000_At:
  # u: 3.000 habitantes exactos a 20 km. «No exceda de 3.000» es <=, luego rural: 500,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 3000 -- distance_to_provincial_capital_km: 20 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Population_3000_Over:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Population_3000_Over:
  # u + 1 habitante: 3.001 habitantes a 20 km. Próximo a la capital pero por encima de los 3.000,
  # así que NO es medio rural con la lectura de §1.4 y deduce 0,20 × 2.000,00 = 400,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 3001 -- distance_to_provincial_capital_km: 20 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $400.00
```

## 7. Art. 7.5 — umbral de 30 kilómetros

Población 5.000 en los cuatro casos: por encima de los 3.000 y por debajo de los 10.000, de modo que
el único resorte es la distancia a la capital de la provincia.

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Distance_30_Under:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Distance_30_Under:
  # u - 1 km: 29 km. «Dista menos de 30 kilómetros» se cumple, pero con 5.000 habitantes excede los
  # 3.000, así que la regla especial no le alcanza y no es rural: 0,20 × 2.000,00 = 400,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 5000 -- distance_to_provincial_capital_km: 29 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Distance_30_At:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Distance_30_At:
  # u: 30 km exactos NO son «menos de 30», luego el municipio vuelve al régimen general y, con
  # 5.000 habitantes, sí es medio rural: 0,25 × 2.000,00 = 500,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 5000 -- distance_to_provincial_capital_km: 30 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Distance_30_Over:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Distance_30_Over:
  # u + 1 km: 31 km. Régimen general y 5.000 habitantes: rural, 500,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 5000 -- distance_to_provincial_capital_km: 31 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Distance_Zero:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Distance_Zero:
  # Distancia 0 km: el municipio es la capital de la provincia. Menos de 30 km, pero 5.000
  # habitantes > 3.000, luego no es rural: 400,00. La distancia no es divisor de nada, así que 0 es
  # un valor legal y no hay `zero_divisor` que probar aquí (§16).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 5000 -- distance_to_provincial_capital_km: 0 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $400.00
```

## 8. Art. 7.4 — tope de 459 euros (vivienda no rural)

Municipio de 15.000 habitantes en todos los casos: excede los 10.000 del art. 7.5, así que la vivienda
no es medio rural y el tope es el de 459 del art. 7.4. `20 % × u = 459,00` cuando `u = 2.295,00`.

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Cap_459_Under:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Cap_459_Under:
  # Por debajo del tope con margen: 0,20 × 2.294,90 = 458,98 exactos.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,294.90 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $458.98
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Cap_459_One_Cent_Under:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Cap_459_One_Cent_Under:
  # u - 0,01: 0,20 × 2.294,99 = 458,998 → redondeo a $459.00 (mitad alejándose de cero).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,294.99 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Cap_459_At:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Cap_459_At:
  # u: 0,20 × 2.295,00 = 459,00, exactamente el tope del art. 7.4 y entero deducible (el tope no
  # resta, acota).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Cap_459_Over:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Cap_459_Over:
  # u + 0,01: 0,20 × 2.295,01 = 459,002 → el tope muerde y deja 459,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.01 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Cap_459_Ten_Cents_Over:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Cap_459_Ten_Cents_Over:
  # El caso que discrimina el tope del céntimo de redondeo: 0,20 × 2.295,10 = 459,02 sin tope;
  # con el tope de 459,00 el resultado es 459,00 y no 459,02.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.10 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Cap_459_Bites:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Cap_459_Bites:
  # El tope muy dentro: 0,20 × 5.000,00 = 1.000,00 → 459,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $5,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Zero_Rent:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Zero_Rent:
  # $0 en el producto y en el suelo: 0,20 × 0,00 = 0,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $0.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_One_Cent_Rent:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_One_Cent_Rent:
  # $0,01 en el otro extremo: 0,20 × 0,01 = 0,002 → $0.00 (no llega a medio céntimo).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $0.01 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

## 9. Art. 7.5 — tope de 612 euros (vivienda rural)

Municipio de 2.500 habitantes a 45 km en todos los casos. `25 % × u = 612,00` cuando `u = 2.448,00`.

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Cap_612_Under:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Cap_612_Under:
  # Por debajo del tope con margen: 0,25 × 2.447,90 = 611,975 → 611,98 (mitad alejándose de cero).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,447.90 -- municipality_population: 2500 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $611.98
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Cap_612_One_Cent_Under:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Cap_612_One_Cent_Under:
  # u - 0,01: 0,25 × 2.447,99 = 611,9975 → 612,00 por redondeo, sin que el tope intervenga.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,447.99 -- municipality_population: 2500 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $612.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Cap_612_At:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Cap_612_At:
  # u: 0,25 × 2.448,00 = 612,00, exactamente el tope del art. 7.5 y entero deducible.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,448.00 -- municipality_population: 2500 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $612.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Cap_612_Over:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Cap_612_Over:
  # u + 0,01: 0,25 × 2.448,01 = 612,0025 → el tope deja 612,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,448.01 -- municipality_population: 2500 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $612.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Cap_612_Bites:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Cap_612_Bites:
  # El tope rural muy dentro y su diferencia con el general: 0,25 × 10.000,00 = 2.500,00 → 612,00
  # (con el tope de 459 del art. 7.4 habría sido 459,00: es el caso que prueba que el apartado 5
  # cambia el tope y no solo el porcentaje).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $10,000.00 -- municipality_population: 2500 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $612.00
```

## 10. Art. 7.5, párrafo segundo — tope de la renta neta de ayudas

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Net_Aids_Bite:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Net_Aids_Bite:
  # Renta 1.000,00 y ayudas 900,00: renta neta 100,00. El producto es 0,20 × 1.000,00 = 200,00 y
  # el tope de 459 no muerde; muerde el párrafo segundo: 100,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $900.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Net_Aids_Under_Product:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Net_Aids_Under_Product:
  # u - 0,01 del tope de renta neta: ayudas 799,99 → renta neta 200,01, superior al producto
  # (200,00), luego la deducción sigue siendo el producto: 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $799.99 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Net_Aids_At_Product:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Net_Aids_At_Product:
  # u: ayudas 800,00 → renta neta 200,00, exactamente igual al producto; el tope no resta y la
  # deducción es 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $800.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Net_Aids_Over_Product:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Net_Aids_Over_Product:
  # u + 0,01: ayudas 800,01 → renta neta 199,99, que es ahora el menor de los tres topes y deja
  # 199,99 (el céntimo exacto, sin redondeo posterior porque el tope es él mismo un importe).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $800.01 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $199.99
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Net_Aids_Equal_Rent:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Net_Aids_Equal_Rent:
  # Ayudas iguales a la renta: renta neta 0,00 → deducción 0,00 aunque el producto sea 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $1,000.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Net_Aids_Above_Rent:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Net_Aids_Above_Rent:
  # Ayudas superiores a la renta: renta neta -200,00. Una deducción negativa no tiene encaje legal
  # (ADR 003 §4.1), así que el resultado se acota en $0.00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $1,200.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Net_Aids_Beat_612:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Net_Aids_Beat_612:
  # El tope de renta neta manda sobre el de 612: rural, renta 3.000,00 y ayudas 2.500,00. Producto
  # 0,25 × 3.000,00 = 750,00; tope del art. 7.5 612,00; renta neta 500,00 → 500,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $3,000.00 -- municipality_population: 2500 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $2,500.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Net_Aids_Negative:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Net_Aids_Negative:
  # Importe negativo (dato fuera de dominio del llamador): ayudas -100,00 → renta neta 1.100,00,
  # que no muerde. La deducción sigue siendo el producto: 0,20 × 1.000,00 = 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: -$100.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

## 11. Art. 10.1 — umbral de 18.900 euros en tributación individual

Alquiler `$1,000.00` no rural en todos los casos (producto 200,00): lo único que cambia es la base
imponible total menos el mínimo personal y familiar.

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Income_Individual_At:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Income_Individual_At:
  # u: 18.000,00 + 900,00 - 0,00 = 18.900,00 exactos. El precepto excluye solo si «supere» la
  # cuantía, luego el límite se cumple: 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $900.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Income_Individual_Over:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Income_Individual_Over:
  # u + 0,01: 18.000,00 + 900,01 = 18.900,01 supera la cuantía y el art. 10.1 deja la deducción
  # del art. 7 en 0,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $900.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Income_Individual_Under:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Income_Individual_Under:
  # u - 0,01: 18.000,00 + 899,99 = 18.899,99, un céntimo por debajo del umbral: 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $899.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Income_Allowance_At:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Income_Allowance_At:
  # La misma frontera por el mínimo personal y familiar: 20.000,00 + 0,00 - 1.100,00 = 18.900,00.
  # Sin la resta del mínimo la base sería 20.000,00 y la deducción sería 0,00: el caso prueba que
  # el mínimo se resta. Resultado 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $1,100.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Income_Allowance_Over:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Income_Allowance_Over:
  # Un céntimo menos de mínimo personal y familiar: 20.000,00 - 1.099,99 = 18.900,01 → 0,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $1,099.99
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Income_Base_Negative:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Income_Base_Negative:
  # Importe negativo (dato fuera de dominio, `negative_money`): base imponible total -5.000,00
  # menos mínimo 2.000,00 = -7.000,00, muy por debajo del umbral. El límite de renta se cumple y
  # la deducción es el producto del alquiler: 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

## 12. Art. 10.1 — umbral de 31.500 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Income_Joint_At:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Income_Joint_At:
  # u de la conjunta: 30.000,00 + 1.500,00 - 0,00 = 31.500,00 exactos → el límite se cumple y la
  # deducción es 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,500.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Income_Joint_Over:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Income_Joint_Over:
  # u + 0,01 de la conjunta: 30.000,00 + 1.500,01 = 31.500,01 → 0,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,500.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Income_Joint_Under:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Income_Joint_Under:
  # u - 0,01 de la conjunta: 30.000,00 + 1.499,99 = 31.499,99 → 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,499.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Income_Individual_No_Joint_Extension:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Income_Individual_No_Joint_Extension:
  # 20.000,00 + 5.000,00 = 25.000,00 en declaración INDIVIDUAL: el umbral de la conjunta (31.500)
  # no se extiende a la individual y la base supera 18.900,00 → 0,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Income_Joint_No_Individual_Restriction:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Income_Joint_No_Individual_Restriction:
  # La simétrica: 18.000,00 + 900,01 = 18.900,01 en CONJUNTA. El umbral de la individual no limita
  # a la conjunta, que tiene 31.500,00 → 200,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $900.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_deduction = $200.00
```

## 13. La lista de contratos: varios titulares, lista vacía y lista de un elemento

Salvo §13.7, todos los casos dejan la suma **por debajo de 459,00**, de modo que el valor no depende de
cuál sea el tope conjunto cuando hay más de un contrato (duda abierta en el cierre JSON). El tope
conjunto de 612 euros de la vivienda múltiple no se prueba a propósito (§16.5).

```catala
#[test]
declaration scope Test_W2CL10_Oracle_List_Empty:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_List_Empty:
  # Lista vacía: no hay contrato, no hay cantidad satisfecha ni ayudas. Deducción 0,00.
  definition result.rent_contracts equals []
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_List_Singleton_Rural:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_List_Singleton_Rural:
  # Lista de un solo elemento, el caso mínimo: 3.000 habitantes a 29 km (rural por la regla
  # especial, §1.4) y 500,00 de alquiler. 0,25 × 500,00 = 125,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $500.00 -- municipality_population: 3000 -- distance_to_provincial_capital_km: 29 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_List_Two_General_Contracts:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_List_Two_General_Contracts:
  # Dos viviendas no rurales de 500,00 cada una: 0,20 × 500,00 + 0,20 × 500,00 = 100,00 + 100,00
  # = 200,00 (suma en decimal, una sola conversión a money).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $500.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }; CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $500.00 -- municipality_population: 12000 -- distance_to_provincial_capital_km: 10 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_List_Two_Uneven_Contracts:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_List_Two_Uneven_Contracts:
  # Importes distintos para que la suma se note: 0,20 × 300,00 + 0,20 × 400,00 = 60,00 + 80,00
  # = 140,00. Si el módulo se quedara con un solo contrato el resultado sería 60,00 u 80,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $300.00 -- municipality_population: 12000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }; CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $400.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 5 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $140.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_List_Mixed_Rural_And_General:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_List_Mixed_Rural_And_General:
  # Una vivienda rural y otra general: el porcentaje se aplica contrato a contrato.
  # 0,25 × 400,00 = 100,00 (2.000 habitantes a 45 km) + 0,20 × 600,00 = 120,00 (15.000 habitantes)
  # = 220,00. Un solo porcentaje sobre la suma daría 200,00 (20 %) o 250,00 (25 %).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $400.00 -- municipality_population: 2000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }; CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $600.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $220.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_List_Three_Contracts:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_List_Three_Contracts:
  # Tres contratos, dos generales y uno rural intercalado:
  # 0,20 × 100,00 = 20,00  +  0,25 × 200,00 = 50,00  +  0,20 × 300,00 = 60,00  =  130,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $100.00 -- municipality_population: 12000 -- distance_to_provincial_capital_km: 60 -- public_housing_aid_received: $0.00 }; CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $200.00 -- municipality_population: 1200 -- distance_to_provincial_capital_km: 10 -- public_housing_aid_received: $0.00 }; CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $300.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 3 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $130.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_List_Net_Limit_On_Sum:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_List_Net_Limit_On_Sum:
  # El tope de renta neta se aplica a la SUMA de los contratos: dos alquileres generales de
  # 1.500,00 (0,20 × 3.000,00 = 600,00) y 2.650,00 de ayudas → renta neta 350,00, que manda sobre
  # el producto y sobre los topes de 459 y 612, y además queda por debajo de 459,00 para no
  # depender del tope conjunto de la vivienda múltiple. Resultado 350,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,500.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $2,000.00 }; CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,500.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $650.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $350.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_List_Negative_Contract:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_List_Negative_Contract:
  # `negative_money` en un sumando: un contrato de 500,00 y otro con -300,00 (dato fuera de
  # dominio). El suelo de $0 se aplica a cada sumando por separado (ADR 003 §4.1), así que el
  # segundo aporta 0,00 y la deducción es 0,20 × 500,00 = 100,00. Sumar en crudo daría
  # 0,20 × 200,00 = 40,00.
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $500.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }; CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: -$300.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_List_Single_Negative_Contract:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_List_Single_Negative_Contract:
  # Un único contrato con cantidad negativa (-500,00): 0,20 × -500,00 = -100,00, que el suelo del
  # ADR 003 §4.1 acota en $0.00 (una deducción en cuota nunca suma).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: -$500.00 -- municipality_population: 15000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

## 14. Los requisitos frenan la deducción en solitario

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Age_Fails_With_Rural_Rent:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Age_Fails_With_Rural_Rent:
  # Vivienda rural con 10.000,00 de alquiler y base imponible muy por debajo del umbral: el único
  # requisito que falla es la edad (36 años cumplidos el día del devengo), y basta para dejar la
  # deducción en 0,00 (habría sido 612,00).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $10,000.00 -- municipality_population: 2500 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Oracle_Income_Fails_With_Rural_Rent:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction
scope Test_W2CL10_Oracle_Income_Fails_With_Rural_Rent:
  # Joven de 31 años con vivienda rural y 10.000,00 de alquiler, pero base imponible total menos
  # mínimo de 18.900,01: el art. 10.1 excluye el art. 7 (apartados 4 y 5) y la deducción es 0,00
  # (habría sido 612,00).
  definition result.rent_contracts equals [CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $10,000.00 -- municipality_population: 2500 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $900.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

## 15. Resumen de los valores esperados

| # | Caso | Entrada que decide | Esperado |
| ---: | :--- | :--- | ---: |
| 1 | `Age_35_Birthday_Reached` | 35 años cumplidos al devengo | `$200.00` |
| 2 | `Age_36_At_Devengo` | 36 años el día del devengo | `$0.00` |
| 3 | `Age_36_One_Day_Over` | 36 años y un día | `$0.00` |
| 4 | `Age_35_One_Day_Under` | 35 años cumplidos, un día más joven | `$200.00` |
| 5 | `Age_34_Anniversary_Pending` | devengo 27-02, aniversario el 28-02 | `$200.00` |
| 6 | `Age_Month_End_Accrual` | devengo 28-02, nacimiento el 01-03 | `$200.00` |
| 7 | `Age_Month_End_Day_Before` | nacido 31-01-1990, devengo 30-01-2026 | `$200.00` |
| 8 | `Age_Month_End_At` | devengo 31-01-2026, cumple 36 | `$0.00` |
| 9 | `Age_Leap_Birthday` | nacido 29-02-1992, devengo 28-02-2026 | `$200.00` |
| 10 | `Percentage_20_General` | 20 % | `$200.00` |
| 11 | `Percentage_25_Rural` | 25 % | `$250.00` |
| 12 | `Population_10000_Under` | 9.999 habitantes a 45 km | `$500.00` |
| 13 | `Population_10000_At` | 10.000 habitantes a 45 km | `$500.00` |
| 14 | `Population_10000_Over` | 10.001 habitantes a 45 km | `$400.00` |
| 15 | `Population_3000_Under` | 2.999 habitantes a 20 km | `$500.00` |
| 16 | `Population_3000_At` | 3.000 habitantes a 20 km | `$500.00` |
| 17 | `Population_3000_Over` | 3.001 habitantes a 20 km | `$400.00` |
| 18 | `Distance_30_Under` | 29 km, 5.000 habitantes | `$400.00` |
| 19 | `Distance_30_At` | 30 km, 5.000 habitantes | `$500.00` |
| 20 | `Distance_30_Over` | 31 km, 5.000 habitantes | `$500.00` |
| 21 | `Distance_Zero` | 0 km, 5.000 habitantes | `$400.00` |
| 22 | `Cap_459_Under` | 2.294,90 | `$458.98` |
| 23 | `Cap_459_One_Cent_Under` | 2.294,99 | `$459.00` |
| 24 | `Cap_459_At` | 2.295,00 | `$459.00` |
| 25 | `Cap_459_Over` | 2.295,01 | `$459.00` |
| 26 | `Cap_459_Ten_Cents_Over` | 2.295,10 | `$459.00` |
| 27 | `Cap_459_Bites` | 5.000,00 | `$459.00` |
| 28 | `Zero_Rent` | 0,00 | `$0.00` |
| 29 | `One_Cent_Rent` | 0,01 | `$0.00` |
| 30 | `Cap_612_Under` | 2.447,90 rural | `$611.98` |
| 31 | `Cap_612_One_Cent_Under` | 2.447,99 rural | `$612.00` |
| 32 | `Cap_612_At` | 2.448,00 rural | `$612.00` |
| 33 | `Cap_612_Over` | 2.448,01 rural | `$612.00` |
| 34 | `Cap_612_Bites` | 10.000,00 rural | `$612.00` |
| 35 | `Net_Aids_Bite` | ayudas 900,00 | `$100.00` |
| 36 | `Net_Aids_Under_Product` | ayudas 799,99 | `$200.00` |
| 37 | `Net_Aids_At_Product` | ayudas 800,00 | `$200.00` |
| 38 | `Net_Aids_Over_Product` | ayudas 800,01 | `$199.99` |
| 39 | `Net_Aids_Equal_Rent` | ayudas 1.000,00 | `$0.00` |
| 40 | `Net_Aids_Above_Rent` | ayudas 1.200,00 | `$0.00` |
| 41 | `Net_Aids_Beat_612` | rural, ayudas 2.500,00 | `$500.00` |
| 42 | `Net_Aids_Negative` | ayudas −100,00 | `$200.00` |
| 43 | `Income_Individual_At` | base menos mínimo 18.900,00 | `$200.00` |
| 44 | `Income_Individual_Over` | 18.900,01 | `$0.00` |
| 45 | `Income_Individual_Under` | 18.899,99 | `$200.00` |
| 46 | `Income_Allowance_At` | mínimo 1.100,00 sobre 20.000,00 | `$200.00` |
| 47 | `Income_Allowance_Over` | mínimo 1.099,99 | `$0.00` |
| 48 | `Income_Base_Negative` | base general −5.000,00 | `$200.00` |
| 49 | `Income_Joint_At` | 31.500,00 conjunta | `$200.00` |
| 50 | `Income_Joint_Over` | 31.500,01 conjunta | `$0.00` |
| 51 | `Income_Joint_Under` | 31.499,99 conjunta | `$200.00` |
| 52 | `Income_Individual_No_Joint_Extension` | 25.000,00 individual | `$0.00` |
| 53 | `Income_Joint_No_Individual_Restriction` | 18.900,01 conjunta | `$200.00` |
| 54 | `List_Empty` | lista vacía | `$0.00` |
| 55 | `List_Singleton_Rural` | un contrato de 500,00 rural | `$125.00` |
| 56 | `List_Two_General_Contracts` | 500,00 + 500,00 | `$200.00` |
| 57 | `List_Two_Uneven_Contracts` | 300,00 + 400,00 | `$140.00` |
| 58 | `List_Mixed_Rural_And_General` | 400,00 rural + 600,00 | `$220.00` |
| 59 | `List_Three_Contracts` | 100,00 + 200,00 rural + 300,00 | `$130.00` |
| 60 | `List_Net_Limit_On_Sum` | 1.500,00 + 1.500,00, ayudas 2.650,00 | `$350.00` |
| 61 | `List_Negative_Contract` | 500,00 + (−300,00) | `$100.00` |
| 62 | `List_Single_Negative_Contract` | −500,00 | `$0.00` |
| 63 | `Age_Fails_With_Rural_Rent` | la edad falla con renta rural grande | `$0.00` |
| 64 | `Income_Fails_With_Rural_Rent` | la renta falla con alquiler rural grande | `$0.00` |

## 16. Lo que este fichero no prueba, y por qué

1. **`zero_divisor`.** El backlog declara `zero_divisor_fields: []` y la `catala-metadata` congelada no
   tiene ningún campo que sea divisor: el porcentaje multiplica y los topes se aplican con `Money.min`.
   No hay evidencia que producir y la clase no se declara en el cierre. La distancia `0` sí se prueba
   (§7.4), pero como valor legal, no como divisor.
2. **Las fronteras de la escala autonómica y la coherencia de la columna «cuota íntegra» del cuadro del
   BOE.** Este *scope* no calcula cuota íntegra autonómica: deduce directamente sobre la cuota, así que
   no hay tramos ni cuota íntegra que contrastar. Esas fronteras son del ticket de la escala de Castilla
   y León (`W2-CL-01`, `src/ccaa/tests/test_castileandleon_scale_oracle.catala_en.md`).
3. **La cadena de `label`/`exception`.** No existe en los apartados 4 y 5 (§1.13). Lo que se prueba es
   que cada requisito frena la deducción por sí solo (§3.2, §11.2, §12.4, §14), sin que otro
   requisito lo rescate.
4. **Los hechos acreditados del llamador** (vivienda habitual, vivienda situada en Castilla y León,
   titularidad del contrato, condición de entidad local menor): §1.14.
5. **La discriminación del recorte del 29 de febrero sobre el importe.** No es posible en este
   ticket: el único umbral de edad es 36 años, múltiplo de 4, de modo que el 36.º aniversario de un
   nacimiento del 29 de febrero siempre existe. Lo que sí fija §3.9 es que la edad se calcula sobre el
   calendario y no restando años en crudo (el 28-02-2026, un nacido el 29-02-1992 tiene 34 años
   cumplidos y no 35), y §3.7 y §3.8 prueban la frontera de fin de mes con un nacimiento del día 31.
6. **El tope conjunto de 612 euros de la vivienda múltiple** que la `catala-metadata` atribuye al Manual
   de Renta 2025 se deja fuera a propósito: el texto legal no contiene esa regla, la spec congelada no
   fija cómo se combina con los topes de 459 y 612 de cada contrato, y ningún caso de este fichero
   depende de esa elección (§13). Queda como duda en el cierre JSON.
