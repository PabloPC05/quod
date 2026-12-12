> Using Navarre_taxable_event

# Tests (Oracle) — W2-NA-01 Hecho imponible, clasificación de la renta y rentas no sujetas (arts. 5 y 6)

Casos del **Oracle ciego**. Cada valor esperado está calculado a mano desde el texto legal fijado y
la aritmética va escrita al lado del caso; **ninguno** procede de una ejecución del módulo ni de sus
tests (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni su fichero de tests: si un caso
falla, el hallazgo es que la implementación (o la `catala-metadata` congelada) no reproduce el BOE,
y se escala con el cierre JSON del ticket, sin ajustar el caso.

Texto fijado: `sources/ccaa/2026/navarra/BON-n-2008-90013.md` (BON-n-2008-90013, commit
`5e54720246ed751d514d34ea7335c2b88a78725c`), artículo 5 (líneas 249-265) y artículo 6 (líneas
267-269). La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`dd890db846c610a3a3b30746edad3da0503d9be71a8862eb9c5386cc35de3966`:

| `scope` | Entradas | Salidas | Artículo |
| :--- | :--- | :--- | :--- |
| `NavarreTaxableEvent` | `income_item_amount` (`money`), `income_item_class` (`NavarreIncomeClass`), `income_item_subject_to_inheritance_tax` (`boolean`) | `income_item_is_taxable` (`boolean`), `taxable_income_amount` (`money`), `non_subject_income_amount` (`money`) | 5 y 6 |

## 1. Texto fijado (cita literal)

###### Artículo 5. Hecho imponible.

1\. Constituye el hecho imponible la obtención de renta por el sujeto pasivo.

La renta se entenderá obtenida en función del origen o fuente de la misma cualquiera que sea, en su caso, el régimen económico del matrimonio.

2\. Componen la renta del sujeto pasivo:

a) Los rendimientos del trabajo.

b) Los rendimientos del capital.

c) Los rendimientos de las actividades empresariales o profesionales.

d) Los incrementos y disminuciones de patrimonio.

e) Las atribuciones e imputaciones de renta.

###### Artículo 6. Rentas no sujetas.

No estará sujeta a este impuesto la renta que se encuentre sujeta al Impuesto sobre Sucesiones y Donaciones.

## 2. Cómo se deduce cada salida del texto legal

- **`income_item_is_taxable`** es la negación de la entrada
  `income_item_subject_to_inheritance_tax`. El art. 6 es una regla de **no sujeción** («No estará
  sujeta a este impuesto la renta que se encuentre sujeta al Impuesto sobre Sucesiones y
  Donaciones»): si la renta ya está sujeta al ISD, queda fuera del hecho imponible del art. 5.1 y
  `income_item_is_taxable` vale `false`; en cualquier otro caso, la renta cae en el art. 5.1 y vale
  `true`. No hay grados ni umbrales: es una partición del espacio de casos en dos mitades exactas.
- **`taxable_income_amount`** y **`non_subject_income_amount`** son las dos ramas de esa misma
  partición sobre el importe del art. 5.2: la renta sujeta va íntegra a `taxable_income_amount` y la
  no sujeta va íntegra a `non_subject_income_amount`. Para un mismo ítem de renta, la suma de las dos
  salidas es exactamente `income_item_amount` (el ítem no se duplica ni se pierde), y la que no
  corresponde vale `$0.00`.
- **La clase no cambia el importe.** El art. 5.2 enumera cinco componentes de la renta (trabajo,
  capital, actividades, incrementos y disminuciones de patrimonio, y atribuciones e imputaciones) y
  los cinco **componen la renta del sujeto pasivo** por igual: la clase sirve para ordenar la renta
  (art. 5.1, «en función del origen o fuente»), no para graduar la sujeción. Por eso las cinco clases
  dan el mismo resultado con el mismo importe.
- **El art. 5.2.d) admite importes negativos.** La letra d) no dice «incrementos de patrimonio»
  sino «incrementos **y disminuciones** de patrimonio»: una disminución es renta (art. 5.1, «la
  obtención de renta») con signo negativo, y la ley no la acota en `$0` en el hecho imponible. El
  suelo en `$0` de ADR 003 §4.1 es para **deducciones y sus sumandos**, no para los componentes de la
  renta, que es lo que aquí se clasifica. Un `-$2,500.50` viaja con su signo a la salida que le toque.
- **El régimen económico del matrimonio no altera nada.** El párrafo segundo del art. 5.1 («cualquiera
  que sea, en su caso, el régimen económico del matrimonio») manda al llamador: la spec congelada no
  tiene ninguna entrada de régimen matrimonial, así que el módulo no puede —ni debe— reclasificar el
  importe por esa circunstancia. La individualización de la renta entre cónyuges es de los arts. 10 y
  11 (`Navarre_income_individualization`, W2-NA-04).

## 3. Alcance: qué **no** se prueba aquí, y por qué

- **No hay umbrales.** `boundary_thresholds` del ticket está vacío: los arts. 5 y 6 no fijan ningún
  importe. No existe por tanto ningún trío «u − 0,01 / u / u + 0,01» que probar. Los dos únicos puntos
  de importe que el protocolo exige siempre —`$0` y `$0.01`— sí se prueban, en las dos ramas de la
  sujeción (casos 3, 4, 6, 7 y 14).
- **No hay escala autonómica en estos artículos.** La tabla de tramos de Navarra, sus límites (el
  límite pertenece al tramo inferior, ADR 003 §1.2) y la coherencia de su columna «cuota íntegra» son
  del art. 58 y del ticket `W2-NA-26` (`test_navarre_scale_oracle.catala_en.md`). Duplicarlos aquí
  rompería el contrato de un ticket por bloque de artículos (`AGENTS.md` §5.3).
- **No hay cadena de `label`/`exception`.** El art. 6 no es una excepción que compita con otra regla
  del mismo módulo: es una exclusión lógica cuyo hecho habilitante (estar sujeto al ISD) lo determina
  el llamador con `income_item_subject_to_inheritance_tax`. El módulo **no** debe declarar un
  `exception` ni un `label` para el art. 6, y no debe silenciar nada con un `not (…)` (AGENTS.md
  §1.2): la salida `income_item_is_taxable` es la negación limpia de la entrada.
- **`edge_classes` del ticket: `negative_money`.** Es la única clase declarada y se cubre con importes
  negativos literales en las dos ramas de la sujeción (casos 3, 13, 14 y 15). `zero_divisor` no
  aplica (el `scope` no tiene ningún divisor: ni base, ni cuota de titularidad, ni periodo);
  `empty_and_singleton_list` tampoco (`NavarreTaxableEvent` no recibe listas); y `boundary_dates`
  tampoco (no hay fechas en la interfaz: el devengo lo resuelve `Navarre_tax_period_and_imputation`).

## 4. Art. 6 con la renta **sujeta** al Impuesto sobre Sucesiones y Donaciones

La renta queda **no sujeta**: `income_item_is_taxable = false`, `taxable_income_amount = $0.00` y todo
el importe va a `non_subject_income_amount`.

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Subject_True_Employment:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Subject_True_Employment:
  # Art. 6 con un rendimiento del trabajo de 20.000,00 sujeto al ISD: no sujeto a este
  # impuesto. taxable = 0,00; non_subject = 20.000,00.
  definition result.income_item_amount equals $20,000.00
  definition result.income_item_class equals EmploymentIncome
  definition result.income_item_subject_to_inheritance_tax equals true
  assertion result.income_item_is_taxable = false
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $20,000.00
```

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Subject_True_Capital_One_Cent:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Subject_True_Capital_One_Cent:
  # El céntimo siguiente al punto 0 en la rama no sujeta: 0,01 sujeto al ISD.
  # taxable = 0,00; non_subject = 0,01 (no se pierde ningún céntimo).
  definition result.income_item_amount equals $0.01
  definition result.income_item_class equals CapitalIncome
  definition result.income_item_subject_to_inheritance_tax equals true
  assertion result.income_item_is_taxable = false
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $0.01
```

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Subject_True_Business_Zero:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Subject_True_Business_Zero:
  # Punto 0 del importe en la rama no sujeta: 0,00 sujeto al ISD. Las dos salidas valen
  # 0,00 y la sujeción es false por el art. 6.
  definition result.income_item_amount equals $0.00
  definition result.income_item_class equals BusinessIncome
  definition result.income_item_subject_to_inheritance_tax equals true
  assertion result.income_item_is_taxable = false
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Subject_True_CapitalVariation_Negative:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Subject_True_CapitalVariation_Negative:
  # negative_money en la rama no sujeta: una disminución de patrimonio de -1.000,00
  # (art. 5.2.d) sujeta al ISD. El signo se conserva al pasar el ítem a la rama no
  # sujeta: taxable = 0,00; non_subject = -1.000,00.
  definition result.income_item_amount equals -$1,000.00
  definition result.income_item_class equals CapitalVariation
  definition result.income_item_subject_to_inheritance_tax equals true
  assertion result.income_item_is_taxable = false
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = -$1,000.00
```

## 5. Art. 6 con la renta **no** sujeta al Impuesto sobre Sucesiones y Donaciones

La renta cae en el hecho imponible del art. 5.1: `income_item_is_taxable = true`, todo el importe va
a `taxable_income_amount` y `non_subject_income_amount = $0.00`.

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Subject_False_Employment:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Subject_False_Employment:
  # Rendimiento del trabajo de 20.000,00 que no está sujeto al ISD: sujeta por el
  # art. 5.1. taxable = 20.000,00; non_subject = 0,00.
  definition result.income_item_amount equals $20,000.00
  definition result.income_item_class equals EmploymentIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $20,000.00
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Subject_False_Capital_One_Cent:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Subject_False_Capital_One_Cent:
  # El céntimo siguiente al punto 0 en la rama sujeta: 0,01 no sujeto al ISD.
  # taxable = 0,01; non_subject = 0,00.
  definition result.income_item_amount equals $0.01
  definition result.income_item_class equals CapitalIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $0.01
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Subject_False_Attributed_Zero:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Subject_False_Attributed_Zero:
  # Punto 0 del importe en la rama sujeta: 0,00 no sujeto al ISD. La sujeción es true
  # (el art. 5.1 no pide importe positivo) y las dos salidas valen 0,00.
  definition result.income_item_amount equals $0.00
  definition result.income_item_class equals AttributedIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Subject_False_Capital_Large:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Subject_False_Capital_Large:
  # Importe de siete cifras sin ningún techo legal en el hecho imponible: 123.456,78 de
  # rendimiento del capital. taxable = 123.456,78; non_subject = 0,00.
  definition result.income_item_amount equals $123,456.78
  definition result.income_item_class equals CapitalIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $123,456.78
  assertion result.non_subject_income_amount = $0.00
```

## 6. Art. 5.2 — los cinco componentes de la renta

Las cinco letras del art. 5.2 con el **mismo** importe (1.234,56) y la misma sujeción: los cinco
resultados son idénticos, lo que prueba que la clase ordena la renta (art. 5.1) pero no la sujeta ni
la cuantifica.

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Class_A_Employment:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Class_A_Employment:
  # Art. 5.2.a) «Los rendimientos del trabajo»: 1.234,56 íntegros a taxable.
  definition result.income_item_amount equals $1,234.56
  definition result.income_item_class equals EmploymentIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $1,234.56
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Class_B_Capital:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Class_B_Capital:
  # Art. 5.2.b) «Los rendimientos del capital»: 1.234,56 íntegros a taxable, igual que la
  # letra a): la clase no cambia el importe.
  definition result.income_item_amount equals $1,234.56
  definition result.income_item_class equals CapitalIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $1,234.56
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Class_C_Business:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Class_C_Business:
  # Art. 5.2.c) «Los rendimientos de las actividades empresariales o profesionales»:
  # 1.234,56 íntegros a taxable.
  definition result.income_item_amount equals $1,234.56
  definition result.income_item_class equals BusinessIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $1,234.56
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Class_D_CapitalVariation:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Class_D_CapitalVariation:
  # Art. 5.2.d) «Los incrementos y disminuciones de patrimonio», en su cara de incremento
  # (+1.234,56): íntegro a taxable.
  definition result.income_item_amount equals $1,234.56
  definition result.income_item_class equals CapitalVariation
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $1,234.56
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Class_E_Attributed:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Class_E_Attributed:
  # Art. 5.2.e) «Las atribuciones e imputaciones de renta»: 1.234,56 íntegros a taxable.
  definition result.income_item_amount equals $1,234.56
  definition result.income_item_class equals AttributedIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $1,234.56
  assertion result.non_subject_income_amount = $0.00
```

## 7. `negative_money` — art. 5.2.d) con importes negativos

La letra d) nombra expresamente las **disminuciones** de patrimonio: un ítem de renta negativo es
renta del art. 5.1 y no se acota en `$0` (el suelo de ADR 003 §4.1 es de deducciones y sus sumandos).
El signo viaja a la salida que le toque.

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Negative_Employment_Income:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Negative_Employment_Income:
  # Rendimiento del trabajo negativo de -2.500,50 (rendimiento íntegro negativo, art. 5.2.a):
  # la renta existe con signo negativo, así que taxable = -2.500,50 y non_subject = 0,00.
  # Si la salida viniera acotada en 0,00, la implementación estaría aplicando a la renta un
  # suelo que el texto legal solo impone a las deducciones.
  definition result.income_item_amount equals -$2,500.50
  definition result.income_item_class equals EmploymentIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = -$2,500.50
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Negative_One_Cent_Capital_Variation:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Negative_One_Cent_Capital_Variation:
  # negative_money en su valor mínimo: una disminución de patrimonio de -0,01 (art. 5.2.d).
  # taxable = -0,01 (no 0,00 ni 0,01); non_subject = 0,00.
  definition result.income_item_amount equals -$0.01
  definition result.income_item_class equals CapitalVariation
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = -$0.01
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Oracle_Negative_Attributed_Income:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Oracle_Negative_Attributed_Income:
  # Una atribución de renta negativa de -1.234,56 (art. 5.2.e): es renta con signo negativo,
  # taxable = -1.234,56; non_subject = 0,00.
  definition result.income_item_amount equals -$1,234.56
  definition result.income_item_class equals AttributedIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = -$1,234.56
  assertion result.non_subject_income_amount = $0.00
```

## 8. Resumen de casos y del cálculo a mano

| # | Caso | Entrada (importe / clase / ¿ISD?) | `is_taxable` | `taxable` | `non_subject` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Sujeta al ISD, trabajo | 20.000,00 / `EmploymentIncome` / sí | `false` | 0,00 | 20.000,00 |
| 2 | Sujeta al ISD, céntimo | 0,01 / `CapitalIncome` / sí | `false` | 0,00 | 0,01 |
| 3 | Sujeta al ISD, cero | 0,00 / `BusinessIncome` / sí | `false` | 0,00 | 0,00 |
| 4 | Sujeta al ISD, negativa | -1.000,00 / `CapitalVariation` / sí | `false` | 0,00 | -1.000,00 |
| 5 | No sujeta al ISD, trabajo | 20.000,00 / `EmploymentIncome` / no | `true` | 20.000,00 | 0,00 |
| 6 | No sujeta al ISD, céntimo | 0,01 / `CapitalIncome` / no | `true` | 0,01 | 0,00 |
| 7 | No sujeta al ISD, cero | 0,00 / `AttributedIncome` / no | `true` | 0,00 | 0,00 |
| 8 | No sujeta al ISD, siete cifras | 123.456,78 / `CapitalIncome` / no | `true` | 123.456,78 | 0,00 |
| 9 | Art. 5.2.a) | 1.234,56 / `EmploymentIncome` / no | `true` | 1.234,56 | 0,00 |
| 10 | Art. 5.2.b) | 1.234,56 / `CapitalIncome` / no | `true` | 1.234,56 | 0,00 |
| 11 | Art. 5.2.c) | 1.234,56 / `BusinessIncome` / no | `true` | 1.234,56 | 0,00 |
| 12 | Art. 5.2.d) incremento | 1.234,56 / `CapitalVariation` / no | `true` | 1.234,56 | 0,00 |
| 13 | Art. 5.2.e) | 1.234,56 / `AttributedIncome` / no | `true` | 1.234,56 | 0,00 |
| 14 | `negative_money`, trabajo | -2.500,50 / `EmploymentIncome` / no | `true` | -2.500,50 | 0,00 |
| 15 | `negative_money`, céntimo | -0,01 / `CapitalVariation` / no | `true` | -0,01 | 0,00 |
| 16 | `negative_money`, atribución | -1.234,56 / `AttributedIncome` / no | `true` | -1.234,56 | 0,00 |

Invariante que estos dieciséis casos imponen al módulo: para todo ítem de renta,

  `taxable_income_amount + non_subject_income_amount = income_item_amount`

con `non_subject_income_amount = $0.00` cuando `income_item_subject_to_inheritance_tax` es `false` y
`taxable_income_amount = $0.00` cuando es `true`. La suma se cumple en los dieciséis casos, incluidos
los de importe `$0.00` y los de importe negativo.
