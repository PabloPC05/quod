> Using Lgt_prescription_periods

# Tests (Oracle) — W6-LGT-05 Plazos de prescripción: los cuatro años del art. 66 y los diez años del art. 66 bis para comprobar bases y deducciones

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).
Fuente única: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), artículos 66 (líneas 1316-1324) y 66 bis (líneas
1330-1334, con su nota de la Ley 34/2015 en 1338-1340).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`774a886974af69678f0579ed6ed3d4898bd187cf045edbb4d6357b1d350a190c`. Los dos *scopes* del ticket son
`LgtPrescriptionPeriod` y `LgtCompensationCheckPeriod`, y todos los escenarios de este fichero se
declaran con el prefijo `Test_W6LGT05_`.

## 0. Texto fijado que se aplica

```text
Prescribirán a los cuatro años los siguientes derechos:

a) El derecho de la Administración para determinar la deuda tributaria mediante la oportuna liquidación.

b) El derecho de la Administración para exigir el pago de las deudas tributarias liquidadas y autoliquidadas.

c) El derecho a solicitar las devoluciones derivadas de la normativa de cada tributo, las devoluciones de ingresos indebidos y el reembolso del coste de las garantías.

d) El derecho a obtener las devoluciones derivadas de la normativa de cada tributo, las devoluciones de ingresos indebidos y el reembolso del coste de las garantías.
```

```text
2\. El derecho de la Administración para iniciar el procedimiento de comprobación de las bases o cuotas compensadas o pendientes de compensación o de deducciones aplicadas o pendientes de aplicación, prescribirá a los diez años a contar desde el día siguiente a aquel en que finalice el plazo reglamentario establecido para presentar la declaración o autoliquidación correspondiente al ejercicio o periodo impositivo en que se generó el derecho a compensar dichas bases o cuotas o a aplicar dichas deducciones.

En los procedimientos de inspección de alcance general a que se refiere el artículo 148 de esta Ley, respecto de obligaciones tributarias y periodos cuyo derecho a liquidar no se encuentre prescrito, se entenderá incluida, en todo caso, la comprobación de la totalidad de las bases o cuotas pendientes de compensación o de las deducciones pendientes de aplicación, cuyo derecho a comprobar no haya prescrito de acuerdo con lo dispuesto en el párrafo anterior. En otro caso, deberá hacerse expresa mención a la inclusión, en el objeto del procedimiento, de la comprobación a que se refiere este apartado, con indicación de los ejercicios o periodos impositivos en que se generó el derecho a compensar las bases o cuotas o a aplicar las deducciones que van a ser objeto de comprobación.

La comprobación a que se refiere este apartado y, en su caso, la corrección o regularización de bases o cuotas compensadas o pendientes de compensación o deducciones aplicadas o pendientes de aplicación respecto de las que no se hubiese producido la prescripción establecida en el párrafo primero, sólo podrá realizarse en el curso de procedimientos de comprobación relativos a obligaciones tributarias y periodos cuyo derecho a liquidar no se encuentre prescrito.
```

Nota de la Ley 34/2015, de 21 de septiembre, que introduce el art. 66 bis (sin el `>` inicial, que
Catala leería como directiva de módulo):

```text
<small>Se añade por el art. único.8 de la Ley 34/2015, de 21 de septiembre. [Ref. BOE-A-2015-10143#aunico](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-10143).</small>

<small>Téngase en cuenta para su aplicación la disposición transitoria única.2 de la citada Ley.</small>
```

El art. 66 bis.1 («la prescripción del art. 66 no afectará al derecho de la Administración para
realizar comprobaciones e investigaciones …, salvo lo dispuesto en el apartado siguiente», `:1328`)
no está en el extracto fijado de este ticket, pero es la otra mitad del par que la `catala-metadata`
modela con `compensated_bases_or_applied_deductions_to_check`: el módulo publica el plazo de diez
años **solo** para la comprobación de bases o cuotas compensadas y de deducciones aplicadas, y para
cualquier otra comprobación rige el plazo general de cuatro años del art. 66 (ADR 018 §12, decisión 2).

## 1. `LgtPrescriptionPeriod`: los cuatro años del art. 66, letra a letra

El art. 66 abre con «Prescribirán **a los cuatro años** los siguientes derechos» y enumera cuatro
letras. El plazo es uno solo y se predica de los cuatro derechos, así que la deducción a mano es
idéntica para las cuatro entradas de la enumeración congelada:

| Letra del art. 66 | Derecho (texto del BOE) | Variante de `LgtPrescribedRight` | `prescription_years` esperado |
| :--- | :--- | :--- | ---: |
| a) | «determinar la deuda tributaria mediante la oportuna liquidación» | `DetermineTaxDebtByAssessment` | `4` |
| b) | «exigir el pago de las deudas tributarias liquidadas y autoliquidadas» | `EnforcePaymentOfLiquidatedDebt` | `4` |
| c) | «solicitar las devoluciones …» | `RequestRefunds` | `4` |
| d) | «obtener las devoluciones …» | `ObtainRefunds` | `4` |

El cálculo a mano es el mismo en los cuatro casos: no hay ninguna condición en el art. 66 que
distinga una letra de otra, ningún apartado que module la cifra y ninguna remisión a otro precepto
para el plazo. `4` es, por tanto, el valor exacto del umbral «4 años» en los cuatro escenarios, y
ninguno de ellos puede devolver `3` ni `5`: si una letra devolviera otra cifra, el módulo habría
inventado una excepción que el BOE no escribe.

```catala
#[test]
declaration scope Test_W6LGT05_Prescription_Right_A_Determine_Tax_Debt:
  output result scope Lgt_prescription_periods.LgtPrescriptionPeriod

scope Test_W6LGT05_Prescription_Right_A_Determine_Tax_Debt:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  assertion result.prescription_years = 4

#[test]
declaration scope Test_W6LGT05_Prescription_Right_B_Enforce_Payment:
  output result scope Lgt_prescription_periods.LgtPrescriptionPeriod

scope Test_W6LGT05_Prescription_Right_B_Enforce_Payment:
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  assertion result.prescription_years = 4

#[test]
declaration scope Test_W6LGT05_Prescription_Right_C_Request_Refunds:
  output result scope Lgt_prescription_periods.LgtPrescriptionPeriod

scope Test_W6LGT05_Prescription_Right_C_Request_Refunds:
  definition result.prescribed_right equals RequestRefunds
  assertion result.prescription_years = 4

#[test]
declaration scope Test_W6LGT05_Prescription_Right_D_Obtain_Refunds:
  output result scope Lgt_prescription_periods.LgtPrescriptionPeriod

scope Test_W6LGT05_Prescription_Right_D_Obtain_Refunds:
  definition result.prescribed_right equals ObtainRefunds
  assertion result.prescription_years = 4
```

Los cuatro escenarios son también la evidencia de que la enumeración congelada tiene cuatro
variantes y de que ninguna de ellas queda sin plazo: una variante que el módulo no contemplara
dejaría el scope sin valor y el `typecheck` del proyecto fallaría antes de llegar aquí.

## 2. `LgtCompensationCheckPeriod`: los diez años del art. 66 bis.2 y su día inicial

El art. 66 bis.2 da **dos** datos y este fichero los prueba por separado en cada escenario:

1. el plazo: «prescribirá **a los diez años**»;
2. el día inicial: «a contar **desde el día siguiente** a aquel en que finalice el plazo
   reglamentario establecido para presentar la declaración o autoliquidación correspondiente al
   ejercicio o periodo impositivo en que se generó el derecho».

`filing_deadline_date` es ese «plazo reglamentario … para presentar la declaración o
autoliquidación», que la normativa de cada tributo fija y que `sources/` no contiene: el llamador lo
entrega ya cerrado. La salida `check_right_prescription_start_date` es, leída literalmente, **el día
siguiente natural** a esa fecha —no el mismo día, no el último día del mes siguiente—, y
`check_right_prescription_years` es exactamente `10`.

El cómputo a mano del día siguiente en cada fecha de frontera que se prueba:

| `filing_deadline_date` | Por qué es frontera | Día siguiente esperado |
| :--- | :--- | :--- |
| `2024-02-28` | víspera del 29 de febrero de un año bisiesto | `2024-02-29` (el 29 existe) |
| `2024-02-29` | el 29 de febrero bisiesto: último día de febrero de 2024 | `2024-03-01` |
| `2025-02-28` | último día de febrero de un año no bisiesto | `2025-03-01` |
| `2025-12-31` | fin de año: el día siguiente cambia de año | `2026-01-01` |
| `2026-01-31` | fin de mes de 31 días | `2026-02-01` |
| `2026-03-31` | fin de trimestre | `2026-04-01` |
| `2026-04-30` | fin de mes de 30 días | `2026-05-01` |
| `2026-06-30` | fin de mes y fin de semestre | `2026-07-01` |

Ninguno de los ocho casos admite el redondeo «al último día del mes» del ADR 003 §1.4: el día
siguiente de un 31 de enero es el 1 de febrero, no el 28 de febrero. Si el módulo usara
`Date.add_round_down of …, 1 day` sobre un fin de mes obtendría el mismo día o un día recortado, y
los casos de esta tabla lo delatan.

```catala
#[test]
declaration scope Test_W6LGT05_Compensation_Deadline_Leap_Eve_2024_02_28:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_W6LGT05_Compensation_Deadline_Leap_Eve_2024_02_28:
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2024-02-28|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2024-02-29|

#[test]
declaration scope Test_W6LGT05_Compensation_Deadline_Leap_Day_2024_02_29:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_W6LGT05_Compensation_Deadline_Leap_Day_2024_02_29:
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2024-02-29|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2024-03-01|

#[test]
declaration scope Test_W6LGT05_Compensation_Deadline_Non_Leap_February_End_2025_02_28:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_W6LGT05_Compensation_Deadline_Non_Leap_February_End_2025_02_28:
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2025-02-28|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2025-03-01|

#[test]
declaration scope Test_W6LGT05_Compensation_Deadline_Year_End_2025_12_31:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_W6LGT05_Compensation_Deadline_Year_End_2025_12_31:
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2025-12-31|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2026-01-01|

#[test]
declaration scope Test_W6LGT05_Compensation_Deadline_Month_End_January_2026_01_31:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_W6LGT05_Compensation_Deadline_Month_End_January_2026_01_31:
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2026-01-31|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2026-02-01|

#[test]
declaration scope Test_W6LGT05_Compensation_Deadline_Month_End_March_2026_03_31:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_W6LGT05_Compensation_Deadline_Month_End_March_2026_03_31:
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2026-03-31|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2026-04-01|

#[test]
declaration scope Test_W6LGT05_Compensation_Deadline_Month_End_April_2026_04_30:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_W6LGT05_Compensation_Deadline_Month_End_April_2026_04_30:
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2026-04-30|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2026-05-01|

#[test]
declaration scope Test_W6LGT05_Compensation_Deadline_Half_Year_2026_06_30:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_W6LGT05_Compensation_Deadline_Half_Year_2026_06_30:
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2026-06-30|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2026-07-01|
```

## 3. La prelación del art. 66 bis.2 sobre el art. 66 bis.1: el par de ramas

El único conflicto que estos artículos plantean está en el art. 66 bis.1, que enuncia una regla
general —la prescripción del art. 66 «no afectará al derecho de la Administración para realizar
comprobaciones e investigaciones …»— y la cierra con «**salvo lo dispuesto en el apartado
siguiente**». La excepción no se modela con una condición negativa escondida (`AGENTS.md` §1.2),
sino con la bifurcación que la `catala-metadata` ya declara: `compensated_bases_or_applied_deductions_to_check`.

- Con `true` manda el art. 66 bis.2: **10** años y día inicial en el día siguiente al plazo de
  presentación (los ocho casos del §2).
- Con `false` manda el art. 66 bis.1 y el plazo general del art. 66: **4** años (ADR 018 §12,
  decisión 2: «el resto de la comprobación sigue en cuatro años (66 bis.1)»).

El par que se prueba con la **misma** fecha de plazo reglamentario `|2026-06-30|` es el que aisla la
bifurcación: solo el booleano cambia, así que un módulo que devolviera siempre el mismo plazo falla
en uno de los dos escenarios, y uno que devolviera `9`, `11`, `3` o `5` falla en los dos. La fecha de
inicio es la misma en ambas ramas porque el día inicial del art. 66 bis.2 y el del plazo general
coinciden literalmente —«desde el día siguiente a aquel en que finalice el plazo reglamentario»— y
porque `filing_deadline_date` es la única fecha de la interfaz.

```catala
#[test]
declaration scope Test_W6LGT05_Compensation_Check_Applies_Ten_Years_2026_06_30:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_W6LGT05_Compensation_Check_Applies_Ten_Years_2026_06_30:
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2026-06-30|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2026-07-01|

#[test]
declaration scope Test_W6LGT05_General_Check_Stays_Four_Years_2026_06_30:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_W6LGT05_General_Check_Stays_Four_Years_2026_06_30:
  definition result.compensated_bases_or_applied_deductions_to_check equals false
  definition result.filing_deadline_date equals |2026-06-30|
  assertion result.check_right_prescription_years = 4
  assertion result.check_right_prescription_start_date = |2026-07-01|

#[test]
declaration scope Test_W6LGT05_General_Check_Stays_Four_Years_Leap_Day_2024_02_29:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_W6LGT05_General_Check_Stays_Four_Years_Leap_Day_2024_02_29:
  definition result.compensated_bases_or_applied_deductions_to_check equals false
  definition result.filing_deadline_date equals |2024-02-29|
  assertion result.check_right_prescription_years = 4
  assertion result.check_right_prescription_start_date = |2024-03-01|

#[test]
declaration scope Test_W6LGT05_General_Check_Stays_Four_Years_Year_End_2025_12_31:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_W6LGT05_General_Check_Stays_Four_Years_Year_End_2025_12_31:
  definition result.compensated_bases_or_applied_deductions_to_check equals false
  definition result.filing_deadline_date equals |2025-12-31|
  assertion result.check_right_prescription_years = 4
  assertion result.check_right_prescription_start_date = |2026-01-01|
```

## 4. Fronteras de los dos umbrales del ticket («4 años» y «10 años»)

Los umbrales de `boundary_thresholds` son temporales, no dinerarios, y el módulo **no recibe ningún
número de años**: los dos plazos son constantes legales que el scope publica como `integer`. Por eso
no existe aquí un `u-0.01` / `u+0.01` expresable como entrada —no hay magnitud que desplazar un
céntimo ni un año—, y la cobertura equivalente es doble:

1. **El valor exacto del umbral** se afirma literalmente en cada escenario: `= 4` para los cuatro
   derechos del art. 66 (§1) y `= 10` para las bases compensadas y las deducciones aplicadas (§2).
   Una cifra distinta rompe la aserción, tanto por defecto como por exceso.
2. **Los vecinos enteros del umbral** quedan excluidos por el par de ramas del §3, que produce los
   dos plazos legales (`4` y `10`) con la misma fecha de entrada: `3`, `5`, `9` y `11` —los años
   inmediatamente inferior y superior de cada umbral— harían fallar uno de los dos escenarios.
3. **El día inicial** se afirma en los dos umbrales, de modo que un cómputo que arrancara el mismo
   día del plazo (un día antes) o un año más tarde se detecta aunque la cifra de años fuera correcta.

El límite de cada umbral pertenece al tramo inferior por la regla del ADR 003 §1.2; aquí no hay
escala ni tramos que repartir, y el único «límite» es el día siguiente al fin del plazo
reglamentario, que se alcanza exactamente en los ocho casos de frontera del §2 y en los tres del §3.

## 5. Clases de borde del ticket (`boundary_dates`)

La clase `boundary_dates` es la única que el ticket declara, y su evidencia son las fechas de
`filing_deadline_date` que rompen un cómputo de plazos: los fines de mes (`|2026-01-31|`,
`|2026-03-31|`, `|2026-04-30|`, `|2026-06-30|`, `|2025-02-28|`), el fin de año (`|2025-12-31|`) y el
29 de febrero de un año bisiesto (`|2024-02-29|`, y su víspera `|2024-02-28|`). Todas están en los
§2 y §3, en la rama de diez años y en la de cuatro.

El módulo no recibe importes ni listas ni divisores, así que las clases `negative_money`,
`zero_divisor` y `empty_and_singleton_list` no tienen entrada sobre la que probarse: no hay `money`,
ni `list`, ni cociente en la interfaz congelada.

## 6. Lo que este fichero no prueba, y por qué

- **El art. 66 bis.3** (aportación de liquidaciones y contabilidad) es una obligación documental, no
  un plazo, y no tiene campo en la interfaz (ADR 018 §12, decisión 4).
- **El párrafo segundo del art. 66 bis.2** (la inspección de alcance general del art. 148 incluye en
  todo caso las bases y deducciones pendientes) y el **párrafo tercero** (la comprobación solo cabe
  en procedimientos cuyo derecho a liquidar no esté prescrito) son condiciones de procedimiento, no
  plazos, y el módulo no las convierte en cálculo (ADR 018 §12, decisión 3).
- **La composición con la prescripción del art. 66**: la relación entre el derecho a liquidar y el
  derecho a comprobar lo publica cada scope por separado; la composición es del consumidor
  (`Lgt_prescription_computation` y `Lgt_prescription_interruption`).
- **La nota de la Ley 34/2015** (disposición transitoria única.2) regula el tránsito al art. 66 bis y
  no añade cifra alguna (ADR 018 §15).
