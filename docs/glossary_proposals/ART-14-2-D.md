# ART-14-2-D — Reparto por exigibilidad del precio aplazado (art. 14.2.d) LIRPF)

Términos nuevos que introduce el *scope* `DeferredPriceIncomeAllocation`, en el formato de
`docs/GLOSSARY.md` (término BOE | identificador Catala | tipo | artículo). No es un ticket del Planner
de oleada: su interfaz es la que congela `docs/ADR/060-recongelado-art-14-2-d-exigibilidad-y-redondeo-acumulado.md`.

Los nombres ya fijados en `docs/GLOSSARY.md` y en `docs/SYMBOLS_INDEX.md` se reutilizan tal cual y **no**
se proponen: `TaxPeriod`, `tax_year`, `period_start`, `period_end` (arts. 12 y 13 LIRPF),
`imputed_tax_year`, `installment_price_deferral_exceeds_one_year` y `delivery_date`
(`Exemptions_and_accrual.TemporalImputation`, W1-01) y `capital_gain_or_loss`
(`Capital_gains_rules`, W1-08).

## Términos del reparto

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Cobro exigible del precio aplazado («a medida que se hagan exigibles los cobros») | `PriceInstalment` | `structure` con `due_date` e `instalment_amount` | Art. 14.2.d), párrafo primero |
| Vencimiento del plazo | `due_date` | `date`; campo de `PriceInstalment` | Art. 14.2.d), párrafo primero |
| Importe del plazo | `instalment_amount` | `money`; campo de `PriceInstalment` | Art. 14.2.d), párrafo primero |
| Cobro efectivo (caja) | `PriceCollection` | `structure` con `collection_date` y `collected_amount` | Art. 14.2.d), párrafo primero (hecho distinto de la exigibilidad) |
| Fecha del cobro efectivo | `collection_date` | `date`; campo de `PriceCollection` | — |
| Importe cobrado | `collected_amount` | `money`; campo de `PriceCollection` | — |
| Opción del contribuyente por imputar por exigibilidad | `election` | `DeferredAllocationElection` | Art. 14.2.d), párrafo primero |
| Acreditación del calendario de caja | `cash_calendar` | `CashCalendarAccreditation` | — (hecho del llamador) |
| Renta imputable al período | `income_imputable_to_period` | `money`; salida de `DeferredAllocationAmounts` | Art. 14.2.d), párrafo primero |
| Renta imputable acumulada hasta el cierre del período | `income_imputable_through_period` | `money` | Art. 14.2.d), párrafo primero |
| Renta pendiente de imputación tras el período | `income_pending_after_period` | `money` | Arts. 14.2.d) y 14.3 |
| Caja cobrada en el período | `cash_collected_in_period` | `optional of money` | — (hecho declarado) |
| Diferencia entre lo exigible y lo cobrado | `cash_gap_through_period` | `optional of money` | — (impago si positivo, anticipo si negativo) |
| Resultado discriminado del reparto | `DeferredAllocationOutcome` | `structure` con `allocation_status` y `amounts` | Art. 14.2.d) |
| Estado del reparto | `DeferredAllocationStatus` | `enumeration` de 15 constructores | Art. 14.2.d) |
| Importes del período | `DeferredAllocationAmounts` | `structure` | Art. 14.2.d) |

## Constructores de `DeferredAllocationElection`

| Constructor | Significado | Precepto |
| :--- | :--- | :--- |
| `ElectionExercised` | El contribuyente ejerce la opción de imputar por exigibilidad | Art. 14.2.d), párrafo primero |
| `ElectionNotExercised` | La descarta: manda el art. 14.1.c) | Arts. 14.1.c) y 14.2.d) |
| `ElectionNotAccredited` | No consta si la ejerció, y no se lee como ninguna de las dos ramas | Art. 14.2.d), párrafo primero |

## Constructores de `CashCalendarAccreditation`

| Constructor | Significado |
| :--- | :--- |
| `CashCalendarAccredited` | El calendario de caja consta acreditado y se publica |
| `CashCalendarNotAccredited` | No consta: los dos importes de caja son `Absent`, no un cero |

## Constructores de `DeferredAllocationStatus`

| Constructor | Significado | Precepto |
| :--- | :--- | :--- |
| `DeferredAllocationComputed` | Opción ejercida sobre una operación a plazo con calendario coherente | Art. 14.2.d), párrafo primero |
| `IncomeImputedAtAlterationYear` | Sin opción o sin plazo superior al año: la renta entera va al año de la alteración | Art. 14.1.c) |
| `IncomeNotDetermined` | La renta de la operación no está determinada | Art. 37.1.b) (dueño ajeno) |
| `ElectionNotAccredited` | La opción no consta | Art. 14.2.d), párrafo primero |
| `PriceNotPositive` | El precio no es positivo: no hay divisor | — |
| `NoInstalment` | No hay ningún plazo que repartir | — |
| `InstalmentAmountNegative` | Un importe de plazo es negativo | — |
| `TotalPriceMismatch` | Los plazos no suman el precio | — |
| `DeliveryNotCoherent` | Un vencimiento es anterior a la entrega | Art. 14.2.d), párrafo primero |
| `CalendarNotOrdered` | Los vencimientos no son no decrecientes | — |
| `CashCalendarAmountNegative` | Un importe cobrado es negativo | — |
| `TemporalImputationFactsIncoherent` | La condición o el año publicados por `TemporalImputation` no cuadran con los hechos | Arts. 14.1.c) y 14.2.d) |
| `BillsOfExchangeRuleNotModeled` | Efectos cambiarios transmitidos antes del vencimiento: no modelado | Art. 14.2.d), párrafo segundo |
| `LifeAnnuityConsiderationNotModeled` | Contraprestación en renta vitalicia o temporal: excluida por la ley y no modelada | Art. 14.2.d), párrafo tercero |
| `ResidencyChangeNotModeled` | Pérdida de residencia antes de imputar todo: no modelada | Art. 14.3 |

## Notas de nomenclatura

1. **`instalment_amount` y no `amount`.** El proyecto nombra los campos de importe con su concepto
   (`instalment_amount` en `LisDeferredInstalment`, `expense_amount` en `LisExpenseItem`) para que una
   suma sobre una lista no oculte qué se está sumando.
2. **`exigible` no aparece como campo: aparece como fecha.** El precepto no pide un booleano de
   exigibilidad por plazo sino la fecha en que cada plazo vence; el nombre `due_date` ya está en
   `LisDeferredInstalment.instalment_due_date` y aquí se acorta porque no colisiona.
3. **No se propone ningún nombre para la cuota.** Este *scope* reparte renta; la base del ahorro, el
   tramo y la cuota son de `Tax_bases_integration`, `State_gross_tax` y la cadena gallega.
4. **`cash_gap_through_period` no es «importe pendiente de cobro».** Es una diferencia con signo entre
   lo exigible y lo cobrado: negativa cuando la caja va por delante del vencimiento. Su nombre evita
   sugerir que la renta pendiente de imputación y el precio pendiente de cobro son la misma magnitud.
