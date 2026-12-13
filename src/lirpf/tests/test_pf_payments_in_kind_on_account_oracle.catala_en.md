> Using Pf_payments_in_kind_on_account

# Tests (Oracle) — W4-PF-06 Ingresos a cuenta sobre retribuciones en especie del trabajo y del capital mobiliario

**Oracle ciego.** Cada valor esperado de este fichero está deducido **a mano** del texto legal
fijado y de la `catala-metadata` congelada, con la aritmética escrita al lado de cada caso, y **no**
procede de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni
sus tests: si un caso falla, el hallazgo es que el módulo o la spec congelada están mal, y se escala
con el cierre JSON del ticket, no se ajusta el caso.

Texto fijado: `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md` (BOE-A-2007-6820, commit
`d21982c4b567d6ec3694c18ed93c3e5fbf1ad76d`) [RIRPF_439_2007], artículos 102.1 (línea 3182), 102.2
(línea 3184), 103.1 (línea 3188), 103.2 (línea 3190) y 80.1.3.º y 4.º (líneas 2437-2443);
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764, commit
`688dc2066620c95c604b1d2673bcc8e1b8c5386b`) [LIRPF_35_2006], artículo 43.1 (líneas 1736-1738); y
`sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md` (BOE-A-2006-20764,
commit `42269705b9fe77b1a0287b361335ad251c6f0702`) [RIRPF_439_2007_PRE2027_A], artículo 101.4 LIRPF
(línea 3826). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave4_backlog/pagos_a_cuenta.json`, con huella
`d68b63a937be894a0e358562e814e312e1d0800c67e35755bcebce818699b28a`, con las precisiones del
ADR 028 §6.1 (la base del art. 103.1 es `decimal`), §6.2 (la obligación no depende del importe) y
§6.3 (la base del art. 103.2 conserva el signo).

## 0. Texto de los artículos (cita literal)

### 0.1 Artículo 102 RIRPF — ingresos a cuenta del trabajo (líneas 3180-3184)

```text
###### Artículo 102. Ingresos a cuenta sobre retribuciones en especie del trabajo.

1\. La cuantía del ingreso a cuenta que corresponda realizar por las retribuciones satisfechas en especie se calculará aplicando a su valor, determinado conforme a las reglas del artículo 43.1 de la Ley del Impuesto, y mediante la aplicación, en su caso, del procedimiento previsto en la disposición adicional segunda de este Reglamento, el tipo que corresponda de los previstos en el artículo 80 de este Reglamento.

2\. No existirá obligación de efectuar ingresos a cuenta respecto a las contribuciones satisfechas por los promotores de planes de pensiones, de planes de previsión social empresarial y de mutualidades de previsión social que reduzcan la base imponible.
```

### 0.2 Artículo 103 RIRPF — ingresos a cuenta del capital mobiliario (líneas 3186-3190)

```text
###### Artículo 103. Ingresos a cuenta sobre retribuciones en especie del capital mobiliario.

1\. La cuantía del ingreso a cuenta que corresponda realizar por las retribuciones satisfechas en especie se calculará aplicando el porcentaje previsto en la sección 2.ª del capítulo II anterior al resultado de incrementar en un 20 por ciento el valor de adquisición o el coste para el pagador.

2\. Cuando la obligación de ingresar a cuenta tenga su origen en el ajuste secundario derivado de lo previsto en el artículo 18.11 de la Ley 27/2014, de 27 de noviembre, del Impuesto sobre Sociedades, constituirá la base del ingreso a cuenta la diferencia entre el valor convenido y el valor de mercado.
```

### 0.3 Artículo 43.1 LIRPF — valoración de las rentas en especie (líneas 1736-1738)

```text
###### Artículo 43. Valoración de las rentas en especie.

1\. Con carácter general, las rentas en especie se valorarán por su valor normal en el mercado, con las siguientes especialidades:
```

### 0.4 Artículo 80.1.3.º y 4.º RIRPF — los tipos que el art. 102.1 manda aplicar (líneas 2437-2443)

```text
3.º El 35 por ciento para las retribuciones que se perciban por la condición de administradores y miembros de los Consejos de Administración, de las Juntas que hagan sus veces y demás miembros de otros órganos representativos.

No obstante, cuando los rendimientos procedan de entidades cuyo importe neto de la cifra de negocios del último período impositivo finalizado con anterioridad al pago de los rendimientos sea inferior a 100.000 euros, el porcentaje de retención e ingreso a cuenta será del 19 por ciento. Si dicho período impositivo hubiere tenido una duración inferior al año, el importe neto de la cifra de negocios se elevará al año.

4.º El 15 por ciento para los rendimientos derivados de impartir cursos, conferencias, coloquios, seminarios y similares, o derivados de la elaboración de obras literarias, artísticas o científicas, siempre que se ceda el derecho a su explotación.

No obstante lo anterior, el porcentaje de retención sobre los rendimientos del trabajo derivados de la elaboración de obras literarias, artísticas o científicas a que se refiere el párrafo anterior será del 7 por ciento cuando el volumen de tales rendimientos íntegros correspondiente al ejercicio inmediato anterior sea inferior a 15.000 euros y represente más del 75 por ciento de la suma de los rendimientos íntegros de actividades económicas y del trabajo obtenidos por el contribuyente en dicho ejercicio. Para la aplicación de este tipo de retención, los contribuyentes deberán comunicar al pagador de los rendimientos la concurrencia de dichas circunstancias, quedando obligado el pagador a conservar la comunicación debidamente firmada.
```

### 0.5 Artículo 101.4 LIRPF — el porcentaje al que remite el art. 103.1 (línea 3826, instantánea pre2027)

```text
4\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos del capital mobiliario será del 19 por ciento. Dicho porcentaje será el 15 por ciento para los rendimientos del capital mobiliario procedentes de la propiedad intelectual cuando el contribuyente no sea el autor.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **El tipo llega resuelto y el módulo no lo reconstruye.** El art. 102.1 manda aplicar «el tipo
   que corresponda de los previstos en el artículo 80»; el art. 103.1 manda aplicar «el porcentaje
   previsto en la sección 2.ª del capítulo II anterior», que es el 19 % del art. 101.4 LIRPF y su
   15 % para la propiedad intelectual cuando el contribuyente no sea el autor. En los dos casos el
   porcentaje entra por `employment_withholding_rate` o por `movable_capital_withholding_rate` desde
   `Withholdings` (W1-18), así que los umbrales porcentuales del backlog se prueban con los literales
   exactos `35%`, `19%`, `15%` y `7%`, no con bandas alrededor de ellos: no son comparaciones del
   módulo, son el dato que el llamador entrega.
2. **Redondeo único** (ADR 003 §3.d y ADR 028 §6.1). El art. 103.1 nombra **una** magnitud —la
   cuantía del ingreso a cuenta— y describe su base como «el resultado de incrementar en un 20 por
   ciento el valor de adquisición o el coste para el pagador», que no es un importe que se declare.
   Con `internal payment_on_account_base content decimal`, el importe se compone en una sola cadena
   y se convierte a `money` una vez:
   `amount = money of ((decimal de valor × 1,20) × tipo)` en la rama del art. 103.1 y
   `amount = money of ((decimal de valor convenido − decimal de valor de mercado) × tipo)` en la del
   art. 103.2. Los casos §6.1, §6.2 y §6.3 están elegidos para que el céntimo de esa única cadena
   difiera del que daría un `money` intermedio redondeado a `$120.10` o a `$300.13`.
3. **El 20 % no es un umbral con banda: es un factor.** La magnitud que el precepto ordena calcular
   es `valor × 1,20` y el módulo no la recibe como entrada, así que no se puede barrer `19,99 %`,
   `20 %` y `20,01 %`. Se prueba con literales cuyo producto sólo cierra con el 1,20 exacto (§6.4 y
   §6.7, donde prescindir del incremento daría `$190.00` y `$95.00`) y con los tres casos de céntimo
   partido (§6.1, §6.2, §6.3).
4. **La obligación y la cuantía son dos preguntas distintas** (ADR 028 §6.2). «No existirá obligación
   de efectuar ingresos a cuenta» del art. 102.2 es la **única** exclusión del booleano: una cuantía
   que redondea a cero **no** extingue la obligación, y así se afirma en §5.1, §5.2 y §8.1.
5. **La base del art. 103.2 conserva el signo** (ADR 028 §6.3 y ADR 003 §4.1). «La diferencia entre
   el valor convenido y el valor de mercado» no está acotada en `$0` por el precepto y no es una
   deducción en cuota: un valor convenido inferior al de mercado da una base negativa y un importe
   negativo, y así se afirma en §7.2, §7.3, §7.6 y §8.2.
6. **Sin escala, sin listas, sin divisores y sin fechas.** Los arts. 102 y 103 son un único producto
   con condiciones de hecho: no hay tramos que probar en sus límites ni columna de «cuota íntegra»
   del BOE que comprobar (esa comprobación es de los tickets de escala), la interfaz no recibe listas
   (`empty_and_singleton_list` no la declara el ticket) y `zero_divisor_fields` está vacío en el
   backlog. La única clase de entrada declarada es `negative_money`, y se prueba en §8.
7. **Dato fuera de dominio** (ADR 003 §4.4). Un importe negativo o un valor de retribución en especie
   negativo no son supuestos regulados. Donde la consecuencia aritmética está mandada por el propio
   precepto (la diferencia del art. 103.2, §8.2) se afirma; donde el texto no dice qué resultado
   daría el importe (§8.1) **no se afirma el importe** y la duda se abre en el cierre JSON, en vez de
   inventar un valor.

## 2. Aritmética con la que se fijan los importes

### 2.1 Art. 102.1 — `valor × tipo`, un solo producto

| `payment_in_kind_value` | `employment_withholding_rate` | Producto | Esperado |
| ---: | ---: | ---: | ---: |
| $1,500.00 | 19 % | 285,0000 | $285.00 |
| $1,234.57 | 19 % | 234,5683 | $234.57 |
| $2,345.67 | 19 % | 445,6773 | $445.68 |
| $3,000.00 | 35 % | 1.050,0000 | $1,050.00 |
| $2,000.00 | 15 % | 300,0000 | $300.00 |
| $1,234.57 | 7 % | 86,4199 | $86.42 |
| $2,500.00 | 19 % | 475,0000 | $475.00 |
| $0.01 | 19 % | 0,0019 | $0.00 |
| $0.00 | 19 % | 0,0000 | $0.00 |

### 2.2 Art. 103.1 — `valor × 1,20 × tipo`, una sola cadena en `decimal`

| `acquisition_value_or_cost_for_payer` | Tipo | Base `valor × 1,20` | Producto | Esperado | Doble redondeo daría |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $100.11 | 19 % | 120,132 | 22,82508 | $22.83 | $22.82 (`120,13 × 0,19`) |
| $100.08 | 15 % | 120,096 | 18,0144 | $18.01 | $18.02 (`120,10 × 0,15 = 18,015`) |
| $250.11 | 19 % | 300,132 | 57,02508 | $57.03 | $57.02 (`300,13 × 0,19`) |
| $1,000.00 | 19 % | 1.200,000 | 228,0000 | $228.00 | igual |
| $1,234.57 | 19 % | 1.481,484 | 281,48196 | $281.48 | igual |
| $2,000.00 | 15 % | 2.400,000 | 360,0000 | $360.00 | igual |
| $500.00 | 19 % | 600,000 | 114,0000 | $114.00 | igual |
| $0.01 | 19 % | 0,012 | 0,00228 | $0.00 | igual |
| $0.00 | 19 % | 0,000 | 0,0000 | $0.00 | igual |

Sin el incremento del 20 por ciento, `$1,000.00 × 0,19 = $190.00` y `$500.00 × 0,19 = $95.00`: los
dos casos del §6.4 y del §6.7 separan el 1,20 del precepto de un simple producto por el tipo.

### 2.3 Art. 103.2 — `(convenido − mercado) × tipo`, con el signo de la diferencia

| `agreed_value` | `market_value` | Base | Tipo | Producto | Esperado |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $1,200.00 | $1,000.00 | 200,00 | 19 % | 38,0000 | $38.00 |
| $1,000.00 | $1,200.00 | −200,00 | 19 % | −38,0000 | −$38.00 |
| $750.00 | $1,500.00 | −750,00 | 15 % | −112,5000 | −$112.50 |
| $1,000.00 | $1,000.00 | 0,00 | 19 % | 0,0000 | $0.00 |
| $1,234.57 | $1,000.00 | 234,57 | 19 % | 44,5683 | $44.57 |
| $1,000.00 | $1,234.57 | −234,57 | 19 % | −44,5683 | −$44.57 |
| −$1,200.00 | −$1,000.00 | −200,00 | 19 % | −38,0000 | −$38.00 |

`$0.01 × 0,19 = 0,0019` euros y `$0.01 × 1,20 × 0,19 = 0,00228` no llegan a medio céntimo, así que
la cuantía es `$0.00` bajo cualquier modo de redondeo: son el punto `u + 0.01` del umbral `$0` del
§5.

## 3. Art. 102.1 — el ingreso a cuenta del trabajo es el tipo del art. 80 sobre el valor del art. 43.1

`payment_on_account_required = true` en los siete casos de esta sección: no hay contribución de
promotor de plan de pensiones, y el valor entra ya determinado conforme al art. 43.1 LIRPF (este
módulo no lo recalcula).

### 3.1 Valor `$1,500.00` al 19 %

1.500,00 × 0,19 = **285,00**. El 19 % es el del art. 80.1.3.º, párrafo segundo, para rendimientos de
administradores de entidades con cifra de negocios inferior a 100.000 euros.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_1500:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_1500:
  # Art. 102.1 RIRPF: «a su valor, determinado conforme a las reglas del artículo 43.1 de la Ley
  # del Impuesto».
  definition result.payment_in_kind_value equals $1,500.00
  # Art. 80.1.3.º, párrafo segundo, RIRPF: «será del 19 por ciento».
  definition result.employment_withholding_rate equals 19%
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  # 1.500,00 × 0,19 = 285,00
  assertion result.payment_on_account_amount = $285.00
```

### 3.2 Valor `$1,234.57` al 19 % — redondear contra truncar

1.234,57 × 0,19 = 234,5683 → **234,57**. Truncar daría `$234.56`.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_1234_57:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_1234_57:
  definition result.payment_in_kind_value equals $1,234.57
  definition result.employment_withholding_rate equals 19%
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  # 1.234,57 × 0,19 = 234,5683 → 234,57 (truncar daría 234,56)
  assertion result.payment_on_account_amount = $234.57
```

### 3.3 Valor `$2,345.67` al 19 %

2.345,67 × 0,19 = 445,6773 → **445,68**.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_2345_67:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_2345_67:
  definition result.payment_in_kind_value equals $2,345.67
  definition result.employment_withholding_rate equals 19%
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  # 2.345,67 × 0,19 = 445,6773 → 445,68
  assertion result.payment_on_account_amount = $445.68
```

### 3.4 Valor `$3,000.00` al 35 % del art. 80.1.3.º

3.000,00 × 0,35 = **1.050,00**.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_3000_Rate_35:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_3000_Rate_35:
  definition result.payment_in_kind_value equals $3,000.00
  # Art. 80.1.3.º RIRPF: «El 35 por ciento para las retribuciones que se perciban por la condición
  # de administradores y miembros de los Consejos de Administración».
  definition result.employment_withholding_rate equals 35%
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  # 3.000,00 × 0,35 = 1.050,00
  assertion result.payment_on_account_amount = $1,050.00
```

### 3.5 Valor `$2,000.00` al 15 % del art. 80.1.4.º

2.000,00 × 0,15 = **300,00**.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_2000_Rate_15:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_2000_Rate_15:
  definition result.payment_in_kind_value equals $2,000.00
  # Art. 80.1.4.º RIRPF: «El 15 por ciento para los rendimientos derivados de impartir cursos,
  # conferencias, coloquios, seminarios y similares».
  definition result.employment_withholding_rate equals 15%
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  # 2.000,00 × 0,15 = 300,00
  assertion result.payment_on_account_amount = $300.00
```

### 3.6 Valor `$1,234.57` al 7 % del art. 80.1.4.º, párrafo segundo

1.234,57 × 0,07 = 86,4199 → **86,42**. El 7 % es el de la obra literaria con volumen inferior a
15.000 euros y más del 75 % de los rendimientos: el módulo lo consume, no lo decide.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_1234_57_Rate_7:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_1234_57_Rate_7:
  definition result.payment_in_kind_value equals $1,234.57
  # Art. 80.1.4.º, párrafo segundo: «será del 7 por ciento cuando el volumen de tales rendimientos
  # íntegros correspondiente al ejercicio inmediato anterior sea inferior a 15.000 euros».
  definition result.employment_withholding_rate equals 7%
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  # 1.234,57 × 0,07 = 86,4199 → 86,42
  assertion result.payment_on_account_amount = $86.42
```

### 3.7 Valor `$2,500.00` al 19 % del art. 80.1.3.º, párrafo segundo

2.500,00 × 0,19 = **475,00**.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_2500_Rate_19:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_1_Value_2500_Rate_19:
  definition result.payment_in_kind_value equals $2,500.00
  definition result.employment_withholding_rate equals 19%
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  # 2.500,00 × 0,19 = 475,00
  assertion result.payment_on_account_amount = $475.00
```

## 4. Art. 102.2 — la exclusión prevalece sobre el art. 102.1

El art. 102.2 es una excepción de hecho que no graduúa la ley: concurre la contribución del promotor
que reduce la base imponible y entonces «no existirá obligación de efectuar ingresos a cuenta», con
independencia de cuál sea el valor de la retribución y del tipo. El importe es `$0.00`: sin
obligación no hay cuantía que ingresar, que es la lectura que fija el propio backlog en el umbral
`$0` («de modo que el importe es cero»).

### 4.1 Contribución del promotor con valor `$1,500.00` al 19 % — exclusión

Valor 1.500,00 al 19 % daría 285,00 por el art. 102.1, y el art. 102.2 lo excluye: **0,00**.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_2_Promoter_Contribution_1500:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_2_Promoter_Contribution_1500:
  definition result.payment_in_kind_value equals $1,500.00
  definition result.employment_withholding_rate equals 19%
  # Art. 102.2 RIRPF: contribución del promotor de un plan de pensiones que reduce la base
  # imponible.
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals true
  assertion result.payment_on_account_required = false
  # Sin obligación no hay cuantía: el art. 102.1 no llega a aplicarse.
  assertion result.payment_on_account_amount = $0.00
```

### 4.2 Contribución del promotor con valor `$1,000.00` al 35 % — la excepción manda sobre el tipo alto

El art. 102.1 daría 1.000,00 × 0,35 = 350,00 y el art. 102.2 lo excluye igual: **0,00**. La
excepción no depende del importe ni del tipo.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_2_Promoter_Contribution_1000_Rate_35:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_2_Promoter_Contribution_1000_Rate_35:
  definition result.payment_in_kind_value equals $1,000.00
  definition result.employment_withholding_rate equals 35%
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals true
  assertion result.payment_on_account_required = false
  # 1.000,00 × 0,35 = 350,00 sería la cuantía del art. 102.1 sin la exclusión del art. 102.2.
  assertion result.payment_on_account_amount = $0.00
```

### 4.3 Sin contribución del promotor, el mismo valor y el mismo tipo sí obligan

1.000,00 × 0,35 = **350,00** con `required = true`: lo único que separa este caso del §4.2 es el
booleano del art. 102.2.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_2_No_Promoter_Contribution_1000_Rate_35:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art102_2_No_Promoter_Contribution_1000_Rate_35:
  definition result.payment_in_kind_value equals $1,000.00
  definition result.employment_withholding_rate equals 35%
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  # 1.000,00 × 0,35 = 350,00
  assertion result.payment_on_account_amount = $350.00
```

## 5. Umbral `$0` — la cuantía cero no extingue la obligación (ADR 028 §6.2)

Los dos scopes en el punto `u = $0` y en `u + 0.01 = $0.01`. El punto inferior de `$0` sería un
importe negativo y no es un valor de retribución en especie: queda en el §8 como dato fuera de
dominio.

### 5.1 Trabajo, valor `$0.00` al 19 % — obligación sí, cuantía cero

0,00 × 0,19 = **0,00**, y `required = true`: la obligación existe porque hay retribución en especie y
no concurre el art. 102.2.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Zero_Value_Zero_Amount:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Zero_Value_Zero_Amount:
  definition result.payment_in_kind_value equals $0.00
  definition result.employment_withholding_rate equals 19%
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  # ADR 028 §6.2: la obligación no depende del importe; la única exclusión es la del art. 102.2.
  assertion result.payment_on_account_required = true
  # 0,00 × 0,19 = 0,00
  assertion result.payment_on_account_amount = $0.00
```

### 5.2 Trabajo, valor `$0.01` al 19 % — el céntimo que redondea a cero

0,01 × 0,19 = 0,0019 → **0,00** con `required = true`.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_One_Cent_Value_Rounds_To_Zero:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_One_Cent_Value_Rounds_To_Zero:
  definition result.payment_in_kind_value equals $0.01
  definition result.employment_withholding_rate equals 19%
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  assertion result.payment_on_account_required = true
  # 0,01 × 0,19 = 0,0019 → 0,00
  assertion result.payment_on_account_amount = $0.00
```

### 5.3 Capital mobiliario, valor `$0.00` al 19 %

El art. 103.1 sobre cero: (0,00 × 1,20) = 0,00 y 0,00 × 0,19 = **0,00**.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Movable_Zero_Value:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Movable_Zero_Value:
  definition result.acquisition_value_or_cost_for_payer equals $0.00
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $0.00
  definition result.market_value equals $0.00
  # (0,00 × 1,20) × 0,19 = 0,00
  assertion result.payment_on_account_amount = $0.00
```

### 5.4 Capital mobiliario, valor `$0.01` al 19 %

(0,01 × 1,20) × 0,19 = 0,012 × 0,19 = 0,00228 → **0,00**.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Movable_One_Cent_Value:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Movable_One_Cent_Value:
  definition result.acquisition_value_or_cost_for_payer equals $0.01
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $0.01
  definition result.market_value equals $0.01
  # 0,012 × 0,19 = 0,00228 → 0,00
  assertion result.payment_on_account_amount = $0.00
```

## 6. Art. 103.1 — el 20 % y los porcentajes del art. 101.4 LIRPF

La base es «el resultado de incrementar en un 20 por ciento el valor de adquisición o el coste para
el pagador», un intermedio que se arrastra en `decimal` (ADR 028 §6.1); el tipo es el 19 % del
art. 101.4 LIRPF o su 15 % para la propiedad intelectual cuando el contribuyente no es el autor.

### 6.1 `$100.11` al 19 % — `$22.83` contra `$22.82` del doble redondeo

100,11 × 1,20 = 120,132 y 120,132 × 0,19 = 22,82508 → **22,83**. Redondear la base a `$120.13`
daría 120,13 × 0,19 = 22,8247 → `$22.82`. Es el céntimo que separa la cadena única.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_100_11:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_100_11:
  # Art. 103.1 RIRPF: «el valor de adquisición o el coste para el pagador».
  definition result.acquisition_value_or_cost_for_payer equals $100.11
  # Art. 101.4 LIRPF: «será del 19 por ciento».
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $100.11
  definition result.market_value equals $100.11
  # 100,11 × 1,20 × 0,19 = 22,82508 → 22,83 (con la base redondeada a 120,13 daría 22,82)
  assertion result.payment_on_account_amount = $22.83
```

### 6.2 `$100.08` al 15 % — `$18.01` contra `$18.02` del doble redondeo

100,08 × 1,20 = 120,096 y 120,096 × 0,15 = 18,0144 → **18,01**. Redondear la base a `$120.10` daría
120,10 × 0,15 = 18,015 → `$18.02`. El tipo del 15 % es el del art. 101.4 LIRPF para la propiedad
intelectual cuando el contribuyente no es el autor.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_100_08_Rate_15:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_100_08_Rate_15:
  definition result.acquisition_value_or_cost_for_payer equals $100.08
  # Art. 101.4 LIRPF: «Dicho porcentaje será el 15 por ciento para los rendimientos del capital
  # mobiliario procedentes de la propiedad intelectual cuando el contribuyente no sea el autor».
  definition result.movable_capital_withholding_rate equals 15%
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $100.08
  definition result.market_value equals $100.08
  # 100,08 × 1,20 × 0,15 = 18,0144 → 18,01 (con la base redondeada a 120,10 daría 18,02)
  assertion result.payment_on_account_amount = $18.01
```

### 6.3 `$250.11` al 19 % — tercer punto que separa las dos cadenas

250,11 × 1,20 = 300,132 y 300,132 × 0,19 = 57,02508 → **57,03**. Con la base redondeada a `$300.13`,
300,13 × 0,19 = 57,0247 → `$57.02`.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_250_11:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_250_11:
  definition result.acquisition_value_or_cost_for_payer equals $250.11
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $250.11
  definition result.market_value equals $250.11
  # 250,11 × 1,20 × 0,19 = 57,02508 → 57,03 (con la base redondeada a 300,13 daría 57,02)
  assertion result.payment_on_account_amount = $57.03
```

### 6.4 `$1,000.00` al 19 % — el incremento del 20 % exacto

1.000,00 × 1,20 = 1.200,00 y 1.200,00 × 0,19 = **228,00**. Sin el incremento del precepto el producto
sería 1.000,00 × 0,19 = 190,00.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_1000:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_1000:
  definition result.acquisition_value_or_cost_for_payer equals $1,000.00
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $1,000.00
  definition result.market_value equals $1,000.00
  # 1.000,00 × 1,20 × 0,19 = 228,00 (sin el incremento del 20 por ciento daría 190,00)
  assertion result.payment_on_account_amount = $228.00
```

### 6.5 `$1,234.57` al 19 %

1.234,57 × 1,20 = 1.481,484 y 1.481,484 × 0,19 = 281,48196 → **281,48**.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_1234_57:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_1234_57:
  definition result.acquisition_value_or_cost_for_payer equals $1,234.57
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $1,234.57
  definition result.market_value equals $1,234.57
  # 1.234,57 × 1,20 × 0,19 = 281,48196 → 281,48
  assertion result.payment_on_account_amount = $281.48
```

### 6.6 `$2,000.00` al 15 %

2.000,00 × 1,20 = 2.400,00 y 2.400,00 × 0,15 = **360,00**.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_2000_Rate_15:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_2000_Rate_15:
  definition result.acquisition_value_or_cost_for_payer equals $2,000.00
  definition result.movable_capital_withholding_rate equals 15%
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $2,000.00
  definition result.market_value equals $2,000.00
  # 2.000,00 × 1,20 × 0,15 = 360,00
  assertion result.payment_on_account_amount = $360.00
```

### 6.7 `$500.00` al 19 % — el 20 % sobre un valor redondo

500,00 × 1,20 = 600,00 y 600,00 × 0,19 = **114,00**. Sin el incremento sería 500,00 × 0,19 = 95,00,
así que este caso también aísla el factor 1,20.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_500:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Value_500:
  definition result.acquisition_value_or_cost_for_payer equals $500.00
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $500.00
  definition result.market_value equals $500.00
  # 500,00 × 1,20 × 0,19 = 114,00 (sin el incremento del 20 por ciento daría 95,00)
  assertion result.payment_on_account_amount = $114.00
```

## 7. Art. 103.2 — el ajuste secundario prevalece y su base conserva el signo

Cuando la obligación nace del ajuste secundario del art. 18.11 LIS, la base ya **no** es el valor
incrementado en un 20 por ciento sino «la diferencia entre el valor convenido y el valor de mercado».
El §7.1 y el §7.7 tienen las mismas entradas salvo el booleano: separan las dos ramas. El §7.2, el
§7.3 y el §7.6 afirman el signo negativo de la diferencia (ADR 028 §6.3).

### 7.1 Convenido `$1,200.00` y mercado `$1,000.00` al 19 %

(1.200,00 − 1.000,00) = 200,00 y 200,00 × 0,19 = **38,00**. Por la rama del art. 103.1, el mismo
valor de adquisición de `$1,000.00` daría 1.000,00 × 1,20 × 0,19 = 228,00.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_2_Secondary_Positive_38:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_2_Secondary_Positive_38:
  definition result.acquisition_value_or_cost_for_payer equals $1,000.00
  definition result.movable_capital_withholding_rate equals 19%
  # Art. 103.2 RIRPF: la obligación nace del ajuste secundario del art. 18.11 LIS.
  definition result.secondary_adjustment_under_article_18_11_lis equals true
  definition result.agreed_value equals $1,200.00
  definition result.market_value equals $1,000.00
  # (1.200,00 − 1.000,00) × 0,19 = 38,00; por la rama del art. 103.1 sería 228,00
  assertion result.payment_on_account_amount = $38.00
```

### 7.2 Convenido `$1,000.00` y mercado `$1,200.00` al 19 % — base negativa

(1.000,00 − 1.200,00) = −200,00 y −200,00 × 0,19 = **−38,00**. El precepto no acota la diferencia en
`$0` y no es una deducción en cuota (ADR 028 §6.3).

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_2_Secondary_Negative_38:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_2_Secondary_Negative_38:
  definition result.acquisition_value_or_cost_for_payer equals $1,000.00
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals true
  definition result.agreed_value equals $1,000.00
  definition result.market_value equals $1,200.00
  # (1.000,00 − 1.200,00) × 0,19 = −38,00: la base conserva el signo
  assertion result.payment_on_account_amount = -$38.00
```

### 7.3 Convenido `$750.00` y mercado `$1,500.00` al 15 % — base negativa con el tipo de la propiedad intelectual

(750,00 − 1.500,00) = −750,00 y −750,00 × 0,15 = **−112,50**.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_2_Secondary_Negative_112_50:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_2_Secondary_Negative_112_50:
  definition result.acquisition_value_or_cost_for_payer equals $1,500.00
  definition result.movable_capital_withholding_rate equals 15%
  definition result.secondary_adjustment_under_article_18_11_lis equals true
  definition result.agreed_value equals $750.00
  definition result.market_value equals $1,500.00
  # (750,00 − 1.500,00) × 0,15 = −112,50
  assertion result.payment_on_account_amount = -$112.50
```

### 7.4 Convenido igual al mercado — base cero

(1.000,00 − 1.000,00) = 0,00 y 0,00 × 0,19 = **0,00**. El ajuste secundario existe y no produce
diferencia: la cuantía es cero sin que el precepto excluya la obligación.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_2_Secondary_Zero_Difference:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_2_Secondary_Zero_Difference:
  definition result.acquisition_value_or_cost_for_payer equals $1,000.00
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals true
  definition result.agreed_value equals $1,000.00
  definition result.market_value equals $1,000.00
  # (1.000,00 − 1.000,00) × 0,19 = 0,00
  assertion result.payment_on_account_amount = $0.00
```

### 7.5 Convenido `$1,234.57` y mercado `$1,000.00` al 19 % — céntimo partido en la diferencia

(1.234,57 − 1.000,00) = 234,57 y 234,57 × 0,19 = 44,5683 → **44,57**.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_2_Secondary_44_57:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_2_Secondary_44_57:
  definition result.acquisition_value_or_cost_for_payer equals $1,000.00
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals true
  definition result.agreed_value equals $1,234.57
  definition result.market_value equals $1,000.00
  # (1.234,57 − 1.000,00) × 0,19 = 44,5683 → 44,57
  assertion result.payment_on_account_amount = $44.57
```

### 7.6 Convenido `$1,000.00` y mercado `$1,234.57` al 19 % — céntimo partido con signo negativo

(1.000,00 − 1.234,57) = −234,57 y −234,57 × 0,19 = −44,5683 → **−44,57**.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_2_Secondary_Negative_44_57:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_2_Secondary_Negative_44_57:
  definition result.acquisition_value_or_cost_for_payer equals $1,000.00
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals true
  definition result.agreed_value equals $1,000.00
  definition result.market_value equals $1,234.57
  # (1.000,00 − 1.234,57) × 0,19 = −44,5683 → −44,57
  assertion result.payment_on_account_amount = -$44.57
```

### 7.7 Las mismas entradas del §7.1 sin ajuste secundario — manda el art. 103.1

Sin ajuste secundario, la base vuelve a ser el valor incrementado: 1.000,00 × 1,20 = 1.200,00 y
1.200,00 × 0,19 = **228,00**. El par §7.1/§7.7 aísla la elección de rama.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Not_Secondary_228:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Art103_1_Not_Secondary_228:
  definition result.acquisition_value_or_cost_for_payer equals $1,000.00
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals false
  definition result.agreed_value equals $1,200.00
  definition result.market_value equals $1,000.00
  # 1.000,00 × 1,20 × 0,19 = 228,00; con ajuste secundario sería 38,00 (art. 103.2)
  assertion result.payment_on_account_amount = $228.00
```

## 8. Evidencia `negative_money` — importes negativos literales

### 8.1 Trabajo con retribución en especie negativa: la obligación no depende del importe

`payment_in_kind_value = -$1,500.00` es un dato fuera de dominio (ADR 003 §4.4) y el art. 102.1 no
regula un valor negativo. Lo que sí está determinado es el booleano: el art. 102.2 es la única
exclusión y la obligación no depende del importe (ADR 028 §6.2), así que `required = true`. **Del
importe no se afirma nada**: ni el texto ni la spec dicen qué cuantía resulta de un valor negativo, y
la duda se abre en el cierre JSON del ticket en lugar de inventar el valor.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Negative_In_Kind_Value:
  output result scope Pf_payments_in_kind_on_account.PfEmploymentPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Negative_In_Kind_Value:
  definition result.payment_in_kind_value equals -$1,500.00
  definition result.employment_withholding_rate equals 19%
  definition result.promoter_contribution_to_pension_plan_reducing_tax_base equals false
  # Art. 102.2 RIRPF es la única exclusión: con un valor negativo tampoco hay contribución de
  # promotor, así que la obligación subsiste.
  assertion result.payment_on_account_required = true
```

### 8.2 Ajuste secundario con los dos importes negativos: la diferencia manda

(−1.200,00) − (−1.000,00) = −200,00 y −200,00 × 0,19 = **−38,00**. El art. 103.2 manda la diferencia
entre dos importes y no excluye que el resultado sea negativo (ADR 028 §6.3), así que aquí sí se
afirma el importe.

```catala
#[test]
declaration scope Test_Oracle_PfPaymentsInKindOnAccount_Negative_Agreed_And_Market:
  output result scope Pf_payments_in_kind_on_account.PfMovableCapitalPaymentInKindOnAccount

scope Test_Oracle_PfPaymentsInKindOnAccount_Negative_Agreed_And_Market:
  definition result.acquisition_value_or_cost_for_payer equals -$1,000.00
  definition result.movable_capital_withholding_rate equals 19%
  definition result.secondary_adjustment_under_article_18_11_lis equals true
  definition result.agreed_value equals -$1,200.00
  definition result.market_value equals -$1,000.00
  # (−1.200,00 − (−1.000,00)) × 0,19 = −38,00
  assertion result.payment_on_account_amount = -$38.00
```

## 9. Resumen de la cobertura

| Punto | Casos |
| :--- | :--- |
| Art. 102.1 RIRPF — tipo del art. 80 sobre el valor del art. 43.1 LIRPF | §3.1, §3.2, §3.3 |
| Art. 80.1.3.º RIRPF — 35 % de administradores y 19 % de cifra de negocios reducida | §3.4, §3.7 |
| Art. 80.1.4.º RIRPF — 15 % y 7 % | §3.5, §3.6 |
| Art. 102.2 RIRPF — exclusión y su prevalencia sobre el art. 102.1 | §4.1, §4.2, §4.3 |
| Umbral `$0` en `$0.00` y `$0.01`, en los dos scopes | §5.1, §5.2, §5.3, §5.4 |
| Art. 103.1 RIRPF — incremento del 20 % y cadena única en `decimal` | §6.1, §6.2, §6.3 |
| Art. 103.1 RIRPF — el 1,20 exacto | §6.4, §6.7 |
| Art. 101.4 LIRPF — 19 % y 15 % de la propiedad intelectual | §6.1, §6.2, §6.5, §6.6 |
| Art. 103.2 RIRPF — ajuste secundario, prevalencia y signo | §7.1, §7.2, §7.3, §7.4, §7.5, §7.6, §7.7 |
| Clase `negative_money` | §8.1 (literal negativo en el valor) y §8.2 (literales negativos en el ajuste) |
| Escala del impuesto y columna «cuota íntegra» | no aplica: los arts. 102 y 103 son un producto y una diferencia, sin tramos |
| Clases `zero_divisor`, `empty_and_singleton_list` y `boundary_dates` | no declaradas por el ticket: el scope no divide, ni recibe listas, ni fechas |
