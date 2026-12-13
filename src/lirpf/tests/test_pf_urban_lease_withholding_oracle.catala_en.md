> Using Pf_urban_lease_withholding

# Tests (Oracle) — W4-PF-02 Retención sobre arrendamientos y subarrendamientos de inmuebles urbanos (Modelos 115 y 180)

**Oracle ciego.** Cada valor esperado de este fichero está deducido **a mano** del texto legal
fijado y de la `catala-metadata` congelada, con la aritmética escrita al lado de cada caso, y **no**
procede de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni
sus tests: si un caso falla, el hallazgo es que el módulo o la spec congelada están mal, y se escala
con el cierre JSON del ticket, no se ajusta el caso.

Texto fijado:

- `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md` (BOE-A-2007-6820, commit
  `d21982c4b567d6ec3694c18ed93c3e5fbf1ad76d`, SHA-256
  `475b41ff1678c27a334e833ac2afcb607addb961c059aa5b2d6eb177bd3b48d6`) [RIRPF_439_2007], artículos
  75.2.a) (líneas 2225-2229), 75.3.g) (líneas 2267-2275) y 100 (líneas 3156-3160).
- `sources/lirpf_35_2006/2026/pre2027/BOE-A-2007-6820.pre2027-42269705b9fe.md` (BOE-A-2007-6820,
  commit `42269705b9fe77b1a0287b361335ad251c6f0702`, SHA-256
  `331c1a61a17efb2813807b8a288ce7a2583ca0ad7e900906ee1108742be84be4`) [RIRPF_439_2007_PRE2027_A],
  artículo 100 en su redacción pre2027 (líneas 3148-3152), idéntica a la del fichero principal: se
  cita para contrastar que el precepto no contiene cláusula de no negatividad en ninguna de las dos
  redacciones.
- `sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md` (BOE-A-2006-20764,
  commit `dd330ae0614f9cf0baed9f67923437b00efbd706`, SHA-256
  `f6d1505b2ae6a5e41e192c1824e4ac5860247191a06f9beb6032662c1d2daee2`) [LIRPF_35_2006_PRE2027_A],
  artículo 101.8 LIRPF (líneas 3854-3856), que es el `source_lines` `tipo_y_reduccion_lirpf_101_8`
  del ticket.

Las tres citas se componen con la ruta, el `boe_id`, el commit y el SHA-256 de la propia instantánea
de `sources/MANIFEST.json` (ADR 028 §4.2 y §4.3): el fichero `pre2027` del RIRPF es `BOE-A-2007-6820`
con commit `42269705b9fe…`, y el del art. 101.8 es el `pre2027` de la LIRPF, `BOE-A-2006-20764` con
commit `dd330ae0614f…`.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`8b8093d0f1b3daaba81847eec5e0edeb55f20c4f7bb71b5c5fcde919599cfbb2`.

## 0. Texto de los artículos (cita literal)

### 0.1 Artículo 75.2.a) RIRPF — sujeción (líneas 2225-2229)

```text
2\. También estarán sujetas a retención o ingreso a cuenta las siguientes rentas, independientemente de su calificación:

a) Los rendimientos procedentes del arrendamiento o subarrendamiento de inmuebles urbanos.

A estos efectos, las referencias al arrendamiento se entenderán realizadas también al subarrendamiento.
```

### 0.2 Artículo 75.3.g) RIRPF — exclusiones de la obligación de retener (líneas 2267-2275)

```text
g) Los rendimientos procedentes del arrendamiento o subarrendamiento de inmuebles urbanos en los siguientes supuestos:

1.º Cuando se trate de arrendamiento de vivienda por empresas para sus empleados.

2.º Cuando las rentas satisfechas por el arrendatario a un mismo arrendador no superen los 900 euros anuales.

3.º Cuando la actividad del arrendador esté clasificada en alguno de los epígrafes del grupo 861 de la Sección Primera de las Tarifas del Impuesto sobre Actividades Económicas, aprobadas por el Real Decreto Legislativo 1175/1990, de 28 de septiembre, o en algún otro epígrafe que faculte para la actividad de arrendamiento o subarrendamiento de bienes inmuebles urbanos, y aplicando al valor catastral de los inmuebles destinados al arrendamiento o subarrendamiento las reglas para determinar la cuota establecida en los epígrafes del citado grupo 861, no hubiese resultado cuota cero.

A estos efectos, el arrendador deberá acreditar frente al arrendatario el cumplimiento del citado requisito, en los términos que establezca el Ministro de Economía y Hacienda.
```

### 0.3 Artículo 100 RIRPF — importe de la retención (líneas 3156-3160)

```text
###### Artículo 100. Importe de las retenciones sobre arrendamientos y subarrendamientos de inmuebles.

La retención a practicar sobre los rendimientos procedentes del arrendamiento o subarrendamiento de inmuebles urbanos, cualquiera que sea su calificación, será el resultado de aplicar el porcentaje del 19 por ciento sobre todos los conceptos que se satisfagan al arrendador, excluido el Impuesto sobre el Valor Añadido.

Este porcentaje se reducirá en el 60 por ciento cuando el inmueble urbano esté situado en Ceuta o Melilla, en los términos previstos en el artículo 68.4 de la Ley del Impuesto.
```

### 0.4 Artículo 101.8 LIRPF — porcentaje y reducción (líneas 3854-3856)

```text
8\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes del arrendamiento o subarrendamiento de bienes inmuebles urbanos, cualquiera que sea su calificación, será del 19 por ciento.

Este porcentaje se reducirá en un 60 por ciento cuando el inmueble esté situado en Ceuta o Melilla en los términos previstos en el artículo 68.4 de esta Ley.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **La base es el importe que llega, y el tipo también.** El art. 100 manda aplicar «el porcentaje
   del 19 por ciento sobre todos los conceptos que se satisfagan al arrendador, excluido el Impuesto
   sobre el Valor Añadido»: el scope recibe esa suma ya depurada de IVA en
   `lease_consideration_excluding_vat` y el porcentaje ya resuelto en `withholding_rate`, que es como
   el backlog reparte el trabajo con `Withholdings.FixedWithholdings` (W1-18), donde
   `UrbanPropertyLease` fija el 19 % y su reducción del 60 % en Ceuta y Melilla. Este módulo **no
   reconstruye** ni el 19 % ni el 60 %: aplica el tipo que recibe. Por eso los casos del §3 fijan el
   valor exacto de los dos umbrales porcentuales del backlog con los literales `19%` y `7.6%`
   (= 19 % × 40 %, el tipo del art. 100, párrafo segundo, y del art. 101.8 LIRPF).
2. **Redondeo único** (ADR 003 §3.d): el importe es **un solo** producto `money × decimal` con una
   única conversión al céntimo. Ningún caso encadena dos operaciones sobre `money`, así que la única
   elección que discrimina es redondear contra truncar, y los casos del §3.2 y del §7.2 la separan
   (234,5683 → 234,57 redondeando, 234,56 truncando; y en negativo, −234,5664 → −234,57 frente a
   −234,56).
3. **Desigualdades** (ADR 003 §1.1):
   - «no superen los 900 euros anuales» → `<= $900.00`: **$900.00 queda dentro de la exclusión**
     (§4.2) y $900.01 ya no (§4.3), contrato que el backlog fija en sus `rounding_notes`.
   - «no hubiese resultado cuota cero» y «no superen» son condiciones de hecho del pagador que llegan
     como booleanos (`landlord_activity_under_group_861_with_non_zero_quota`,
     `dwelling_leased_by_company_for_its_employees`); el módulo no los recalcula.
4. **El signo se conserva: el art. 100 no acota la base en `$0`.** El precepto es una sola frase y no
   contiene cláusula de no negatividad —el contraste con el art. 85.1 RIRPF, único sitio donde el
   Reglamento escribe «sin que pueda resultar negativa», lo prueba—, así que la base es la suma de los
   conceptos satisfechos **con su signo** y el importe es su producto por el tipo (ADR 028 §0.2 y
   §4.1). El §7.2 fija el caso negativo completo: base `-$1,234.56` e importe `-$234.57`.
5. **La exclusión del art. 75.3.g) deja base e importe en `$0.00`.** Los tres supuestos de la letra g)
   suprimen la obligación de retener, y con ella el importe; la base publicada tampoco subsiste
   (ADR 028, indicaciones al Oracle del ticket). Se afirma `withholding_base = $0.00` en **todos** los
   casos excluidos, no solo el importe.
6. **Las tres exclusiones del art. 75.3.g) no se jerarquizan.** La letra g) enumera tres supuestos del
   mismo rango («en los siguientes supuestos») y admite que concurran; la ley no dice que uno
   prevalezca sobre otro, y la consecuencia es idéntica en los tres (no hay obligación de retener). Los
   casos del §6 prueban cada supuesto aislado y las concurrencias de dos y de tres, todas con el mismo
   resultado: `retention_required = false`, `withholding_base = $0.00` y `withholding_amount = $0.00`
   (ADR 003 §4.3). No hay, por tanto, ninguna cadena de `label`/`exception` que el texto haga
   prevalecer sobre otra: la letra g) es una sola condición positiva frente a la regla general del
   art. 100.
7. **Sin escala, sin listas y sin divisores.** El artículo es un único producto con tres condiciones
   de hecho: no hay tramos que probar en sus límites (esa comprobación es de los tickets de escala
   estatal y autonómica, y el art. 100 no tiene columna «cuota íntegra») ni listas en la interfaz
   (`empty_and_singleton_list` no la declara el ticket) ni un divisor (`zero_divisor_fields` está
   vacío en el backlog). La única clase de entrada declarada es `negative_money`, y se prueba en el §7.

## 2. Aritmética con la que se fijan los importes

Con `withholding_rate = 19% = 0,19` y base `B`:

| Base `B` | `B × 0,19` | Esperado (céntimo) |
| ---: | ---: | ---: |
| $1,500.00 | 285,0000 | $285.00 |
| $1,234.57 | 234,5683 | $234.57 |
| $2,345.67 | 445,6773 | $445.68 |
| $3,000.00 | 570,0000 | $570.00 |
| $2,000.00 | 380,0000 | $380.00 |
| $0.01 | 0,0019 | $0.00 |
| $0.00 | 0 | $0.00 |
| -$1,234.56 | -234,5664 | -$234.57 |
| -$1,500.00 | -285,0000 | -$285.00 |

Con `withholding_rate = 7.6% = 0,076` (19 % reducido en el 60 %: 19 % × 40 %):

| Base `B` | `B × 0,076` | Esperado (céntimo) |
| ---: | ---: | ---: |
| $1,000.00 | 76,0000 | $76.00 |
| $1,234.57 | 93,82732 | $93.83 |

$0.01 × 0,19 = 0,0019 euros no llega a medio céntimo, así que el importe es `$0.00` bajo cualquier
modo de redondeo: es el punto `u + 0.01` del umbral `$0` del §5.

## 3. Art. 100 — la retención es el tipo sobre la base sin IVA

`retention_required = true` en los cinco casos de esta sección: no concurre ninguno de los supuestos
del art. 75.3.g) (rentas del arrendatario muy por encima de 900 euros anuales, ni empresa con
vivienda para empleados, ni actividad del grupo 861 con cuota no cero).

### 3.1 Base `$1,500.00` al 19 %

1.500,00 × 0,19 = **285,00**.

```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Art100_Base_1500:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Art100_Base_1500:
  # Art. 100 RIRPF: «todos los conceptos que se satisfagan al arrendador, excluido el IVA».
  definition result.lease_consideration_excluding_vat equals $1,500.00
  # Art. 101.8 LIRPF: «será del 19 por ciento».
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $18,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $1,500.00
  # 1.500,00 × 0,19 = 285,00
  assertion result.withholding_amount = $285.00
```

### 3.2 Base `$1,234.57` al 19 % — redondear contra truncar

1.234,57 × 0,19 = 234,5683 → **234,57**. Truncar daría `$234.56`, así que este caso separa el
redondeo único del céntimo (ADR 003 §3.d) de un truncamiento.

```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Art100_Base_1234_57:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Art100_Base_1234_57:
  definition result.lease_consideration_excluding_vat equals $1,234.57
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $14,814.84
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $1,234.57
  # 1.234,57 × 0,19 = 234,5683 → 234,57 (truncar daría 234,56)
  assertion result.withholding_amount = $234.57
```

### 3.3 Base `$2,345.67` al 19 %

2.345,67 × 0,19 = 445,6773 → **445,68**.

```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Art100_Base_2345_67:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Art100_Base_2345_67:
  definition result.lease_consideration_excluding_vat equals $2,345.67
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $28,148.04
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $2,345.67
  # 2.345,67 × 0,19 = 445,6773 → 445,68
  assertion result.withholding_amount = $445.68
```

### 3.4 Ceuta o Melilla al tipo reducido del 60 % — `7.6%` exacto, base `$1,000.00`

El art. 100, párrafo segundo, y el art. 101.8 LIRPF: «Este porcentaje se reducirá en el 60 por
ciento». 19 % × (1 − 0,60) = 19 % × 0,40 = **7,6 %**, y 1.000,00 × 0,076 = **76,00**. El tipo llega
ya reducido del llamador: un módulo que lo rebajara otra vez daría 1.000,00 × 0,19 × 0,40 = 30,40.

```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Art100_Ceuta_Melilla_1000:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Art100_Ceuta_Melilla_1000:
  definition result.lease_consideration_excluding_vat equals $1,000.00
  # 19 % reducido en el 60 %: 19 × 0,40 = 7,6 %
  definition result.withholding_rate equals 7.6%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $12,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $1,000.00
  # 1.000,00 × 0,076 = 76,00 (rebajar otra vez daría 30,40)
  assertion result.withholding_amount = $76.00
```

### 3.5 Ceuta o Melilla al 7,6 % con base `$1,234.57`

1.234,57 × 0,076 = 93,82732 → **93,83** (truncar daría 93,82; rebajar otra vez el tipo daría
37,53).

```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Art100_Ceuta_Melilla_1234_57:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Art100_Ceuta_Melilla_1234_57:
  definition result.lease_consideration_excluding_vat equals $1,234.57
  definition result.withholding_rate equals 7.6%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $14,814.84
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $1,234.57
  # 1.234,57 × 0,076 = 93,82732 → 93,83
  assertion result.withholding_amount = $93.83
```

## 4. Art. 75.3.g).2.º — frontera de los 900 euros anuales

Base `$3,000.00` y tipo del 19 % en los tres casos; lo único que cambia es la renta anual satisfecha
por el arrendatario al mismo arrendador. «No superen los 900 euros anuales» es `<= $900.00`
(ADR 003 §1.1), así que el umbral exacto está **dentro** de la exclusión.

| `annual_rent_paid_by_tenant_to_same_landlord` | ¿Excluido? | `retention_required` | `withholding_base` | `withholding_amount` |
| ---: | :--- | :--- | ---: | ---: |
| $899.99 | sí (u − 0.01) | `false` | $0.00 | $0.00 |
| $900.00 | sí (u) | `false` | $0.00 | $0.00 |
| $900.01 | no (u + 0.01) | `true` | $3,000.00 | $570.00 |

```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Art753g_2_Rent_899_99:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Art753g_2_Rent_899_99:
  # u − 0.01 del umbral de 900 euros anuales: por debajo, no hay obligación de retener.
  definition result.lease_consideration_excluding_vat equals $3,000.00
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $899.99
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Art753g_2_Rent_900:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Art753g_2_Rent_900:
  # u del umbral: «no superen los 900 euros anuales» incluye el valor exacto (ADR 003 §1.1),
  # así que 900,00 sigue excluido.
  definition result.lease_consideration_excluding_vat equals $3,000.00
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $900.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Art753g_2_Rent_900_01:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Art753g_2_Rent_900_01:
  # u + 0.01: un céntimo por encima del umbral ya no ampara la exclusión, y vuelve la regla
  # general del art. 100: 3.000,00 × 0,19 = 570,00.
  definition result.lease_consideration_excluding_vat equals $3,000.00
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $900.01
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $3,000.00
  assertion result.withholding_amount = $570.00
```

## 5. Umbral `$0` — base nula y base de un céntimo

### 5.1 Base `$0.00`

Sin conceptos satisfechos al arrendador no hay nada sobre lo que aplicar el porcentaje: la retención
es **$0.00** aunque la sujeción del art. 75.2.a) y la ausencia de exclusiones den
`retention_required = true`.

```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Base_Zero:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Base_Zero:
  definition result.lease_consideration_excluding_vat equals $0.00
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $12,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $0.00
  # 0,00 × 0,19 = 0,00
  assertion result.withholding_amount = $0.00
```

### 5.2 Base `$0.01`

0,01 × 0,19 = 0,0019 euros, menos de medio céntimo: el importe redondeado al céntimo es **$0.00**.

```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Base_One_Cent:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Base_One_Cent:
  definition result.lease_consideration_excluding_vat equals $0.01
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $12,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $0.01
  # 0,01 × 0,19 = 0,0019 → 0,00 al céntimo
  assertion result.withholding_amount = $0.00
```

## 6. Art. 75.3.g), supuestos 1.º y 3.º, y concurrencia de los tres

Base `$2,000.00` y tipo del 19 % en todos los casos de la sección, de modo que la retención de la
regla general sería 2.000,00 × 0,19 = **380,00**. Renta anual `$12,000.00` salvo donde se dice otra
cosa, para que el supuesto 2.º no interfiera.

| Supuesto 1.º (empresa, vivienda de empleados) | Supuesto 2.º (renta anual) | Supuesto 3.º (grupo 861 con cuota no cero) | `retention_required` | `withholding_amount` |
| :--- | ---: | :--- | :--- | ---: |
| `false` | $12,000.00 | `false` | `true` | $380.00 |
| `true` | $12,000.00 | `false` | `false` | $0.00 |
| `false` | $12,000.00 | `true` | `false` | $0.00 |
| `true` | $900.00 | `false` | `false` | $0.00 |
| `false` | $900.00 | `true` | `false` | $0.00 |
| `true` | $900.00 | `true` | `false` | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_No_Exclusion_Applies:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_No_Exclusion_Applies:
  # Ninguno de los tres supuestos del art. 75.3.g): vuelve la regla general del art. 100.
  definition result.lease_consideration_excluding_vat equals $2,000.00
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $12,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = true
  assertion result.withholding_base = $2,000.00
  # 2.000,00 × 0,19 = 380,00
  assertion result.withholding_amount = $380.00
```
```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Art753g_1_Company_Dwelling:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Art753g_1_Company_Dwelling:
  # Art. 75.3.g).1.º: «arrendamiento de vivienda por empresas para sus empleados».
  definition result.lease_consideration_excluding_vat equals $2,000.00
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals true
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $12,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Art753g_3_Group_861_Quota:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Art753g_3_Group_861_Quota:
  # Art. 75.3.g).3.º: actividad del arrendador en el grupo 861 del IAE con cuota no cero. La
  # comprobación de la cuota es un hecho del pagador (las Tarifas del IAE no están en `sources/`).
  definition result.lease_consideration_excluding_vat equals $2,000.00
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $12,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals true
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Exclusions_1_And_2_Concur:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Exclusions_1_And_2_Concur:
  # 1.º y 2.º a la vez: la ley no los jerarquiza y el resultado es el mismo, sin conflicto.
  definition result.lease_consideration_excluding_vat equals $2,000.00
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals true
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $900.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Exclusions_2_And_3_Concur:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Exclusions_2_And_3_Concur:
  # 2.º y 3.º a la vez, con renta de exactamente 900,00 euros (el límite entra en la exclusión).
  definition result.lease_consideration_excluding_vat equals $2,000.00
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $900.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals true
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Exclusions_All_Three_Concur:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Exclusions_All_Three_Concur:
  # Los tres supuestos del art. 75.3.g) a la vez: una sola consecuencia, no tres.
  definition result.lease_consideration_excluding_vat equals $2,000.00
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals true
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $900.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals true
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

## 7. Evidencia `negative_money` — importes negativos literales

### 7.1 Renta anual negativa: la comparación del art. 75.3.g).2.º es numérica

`annual_rent_paid_by_tenant_to_same_landlord = -$1,234.56` es un dato fuera de dominio (ADR 003
§4.4), pero la comparación «no superen los 900 euros anuales» es `money` contra `money` y un importe
negativo la satisface, así que la exclusión opera y la retención es **$0.00**.

```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Negative_Annual_Rent:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Negative_Annual_Rent:
  definition result.lease_consideration_excluding_vat equals $2,000.00
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals -$1,234.56
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  # -1.234,56 <= 900,00 → opera el supuesto 2.º del art. 75.3.g)
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

### 7.2 Base negativa: el art. 100 no acota y el signo se conserva

`lease_consideration_excluding_vat = -$1,234.56` con una renta anual muy por encima del umbral: los
tres supuestos del art. 75.3.g) quedan fuera y la renta sigue sujeta (art. 75.2.a),
«independientemente de su calificación»). El art. 100 es una sola frase —«será el resultado de
aplicar el porcentaje del 19 por ciento sobre todos los conceptos que se satisfagan al arrendador»— y
no contiene cláusula de no negatividad, a diferencia del art. 85.1 RIRPF («sin que pueda resultar
negativa»): la base es **-$1,234.56** y el importe **-$234.57** (−234,5664 redondeado al céntimo más
próximo; truncar hacia cero daría −234,56). Es lo que ADR 028 §4.1 decide y lo que el llamador
necesita ver cuando el arrendatario ha satisfecho de más.

```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Negative_Consideration:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Negative_Consideration:
  definition result.lease_consideration_excluding_vat equals -$1,234.56
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $18,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  # Ninguna exclusión del art. 75.3.g) opera: la renta está sujeta.
  assertion result.retention_required = true
  # El art. 100 no acota: la base es la suma de los conceptos satisfechos con su signo.
  assertion result.withholding_base = -$1,234.56
  # -1.234,56 × 0,19 = -234,5664 → -234,57
  assertion result.withholding_amount = -$234.57
```

### 7.3 Base negativa con la exclusión del art. 75.3.g).2.º operando

La exclusión y la base negativa a la vez: la letra g) suprime la obligación de retener y deja base e
importe en cero, cualquiera que sea el signo del importe satisfecho (ADR 028 §4.1). Un módulo que
aplicara primero el tipo y luego la exclusión publicaría −234,57; uno que acotara la base en `$0`
daría el mismo `$0.00` que aquí se espera, pero por el motivo equivocado.

```catala
#[test]
declaration scope Test_Oracle_PfUrbanLeaseWithholding_Negative_Base_Excluded:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Oracle_PfUrbanLeaseWithholding_Negative_Base_Excluded:
  definition result.lease_consideration_excluding_vat equals -$1,234.56
  definition result.withholding_rate equals 19%
  definition result.dwelling_leased_by_company_for_its_employees equals false
  # 900,00 no supera el umbral: opera el supuesto 2.º del art. 75.3.g).
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $900.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.retention_required = false
  assertion result.withholding_base = $0.00
  assertion result.withholding_amount = $0.00
```

## 8. Resumen de la cobertura

| Punto | Casos |
| :--- | :--- |
| Art. 100 RIRPF y art. 101.8 LIRPF — tipo del 19 % | §3.1, §3.2, §3.3 |
| Art. 100, párrafo segundo — reducción del 60 % (tipo 7,6 %) | §3.4, §3.5 |
| Art. 75.3.g).2.º — umbral `$900.00` en `u − 0.01`, `u` y `u + 0.01` | §4.1, §4.2, §4.3 |
| Umbral `$0` en `$0.00` y `$0.01` | §5.1, §5.2 |
| Art. 75.3.g).1.º y 3.º, y concurrencia de los tres supuestos | §6.1 a §6.6 |
| Clase `negative_money` | §7.1 (renta anual), §7.2 (base), §7.3 (base negativa excluida) |
| Base e importe negativos sin acotar (ADR 028 §4.1) | §7.2 |
| Escala del impuesto | no aplica: el art. 100 es un único producto, sin tramos ni columna «cuota íntegra» |
| Clases `zero_divisor`, `empty_and_singleton_list` y `boundary_dates` | no declaradas por el ticket: el scope no divide, ni recibe listas, ni fechas |
