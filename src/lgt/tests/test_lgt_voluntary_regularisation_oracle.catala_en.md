> Using Lgt_voluntary_regularisation
> Using Lgt_late_payment_interest
> Using Lgt_prescription_periods
> Using Lgt_prescription_computation
> Using Lgt_prescription_interruption

# Tests (Oracle) — W6-LGT-08 Integración de la regularización voluntaria: recargo del art. 27, interés del art. 26 y estado del derecho de los arts. 66 a 68

**Oracle ciego.** Ningún valor esperado de este fichero sale de una ejecución del módulo ni de la
lectura de su implementación o de sus tests. Todos están deducidos a mano del texto legal fijado
—`sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), artículos 26 (líneas 496-538), 27 (540-578), 66
(1316-1324), 67 (1344-1362) y 68 (1370-1418)— y de la `catala-metadata` congelada por el Planner en
`docs/wave6_backlog/lgt_deuda.json`, ticket `W6-LGT-08`, huella
`85582ebe86dc1f86d6acf07034f88533d405d1023ed2c3b17e486ab78deb617d`, con la aritmética escrita al
lado de cada aserción (`AGENTS.md` §2 y §5.2).

La `catala-metadata` de este ticket se **recongeló después** de la primera lectura de este fichero,
en dos cosas: (i) el calificador `internal` de las líneas de subscope se retiró de la metadata,
porque Catala 1.3.2 no lo admite en la declaración de un subscope, y (ii) la revisión adversarial
añadió una salida, `effective_prescription_expiry_date`, en `LgtRegularisationPrescriptionCheck`.
Las **entradas de los dos scopes y las salidas que este fichero aserta no cambiaron**; la salida
nueva no se aserta, y `prescription_expiry_date` sigue siendo el vencimiento computado desde el día
inicial (lo que se prueba en §3.1 y §3.6). La independencia de este Oracle es, por tanto, sobre las
entradas y las salidas vigentes, no sobre la huella con la que empezó a escribirse.

La interfaz que se prueba son dos *scopes*, `LgtRegularisationCharge` (dieciocho entradas, doce
salidas) y `LgtRegularisationPrescriptionCheck` (veintidós entradas, diez salidas). Cada escenario
define **todas** las entradas de su scope: dejar una sin definir deja la salida sin valor y la
aserción no comprobaría nada.

## 0. Texto fijado que se aplica y reglas de lectura

| Precepto | Fragmento del BOE que ancla la magnitud | Campo del `scope` |
| :--- | :--- | :--- |
| 27.1 | «fuera de plazo sin requerimiento previo de la Administración tributaria» | `prior_administrative_requirement`, `presented_after_statutory_deadline` → `late_filing_surcharge_applies` |
| 27.2, párr. 1 | «un porcentaje igual al 1 por ciento más otro 1 por ciento adicional por cada mes completo de retraso» | `complete_months_of_delay` → `surcharge_percentage` = `0.01 + 0.01 · meses` |
| 27.2, párr. 2 | «se calculará sobre el importe a ingresar» y «excluirá las sanciones … y los intereses de demora devengados hasta la presentación» | `amount_to_be_paid` → `late_filing_surcharge`; rama que excluye el interés |
| 27.2, párr. 3 | «una vez transcurridos 12 meses … el recargo será del 15 por ciento» y «se exigirán los intereses de demora por el período transcurrido desde el día siguiente al término de los 12 meses» | rama del 15 % y `interest_accrual_start_date` |
| 27.3 | «no efectúen el ingreso ni presenten solicitud de aplazamiento … al tiempo de la presentación» | `paid_or_requested_deferral_at_presentation` → `enforcement_period_surcharges_also_chargeable` |
| 27.5 | «El importe de los recargos a que se refiere el apartado 2 anterior se reducirá en el 25 por ciento» | `surcharge_reduction_amount`, `reduced_surcharge_amount` |
| 26.2.b) in fine | «salvo lo dispuesto en el apartado 2 del artículo 27 … relativo a la presentación de declaraciones extemporáneas sin requerimiento previo» | `interest_excluded_by_surcharge_regime`, `interest_status` |
| 26.3 | «se calculará sobre el importe no ingresado en plazo» | base del interés = `amount_to_be_paid` |
| 26.4 | «No se exigirán intereses de demora desde el momento en que la Administración tributaria incumpla … alguno de los plazos fijados en esta ley para resolver» | `administration_delays` → `interest_excluded_days`, `interest_accrual_days` |
| 26.6 | «el interés legal del dinero vigente a lo largo del período …, incrementado en un 25 por ciento» | `accredited_interest_rate_segments` (el tipo es del llamador, ADR 018 §4) |
| 66 | «Prescribirán a los cuatro años los siguientes derechos» | `prescription_years` = `4` |
| 67.1 | «desde el día siguiente a aquel en que finalice el plazo reglamentario para presentar la correspondiente declaración o autoliquidación» | `prescription_start_date` |
| 68.6 | «Producida la interrupción, se iniciará de nuevo el cómputo del plazo» | `restart_state`, `prescription_restart_date` |
| 68.8 | «dicho efecto se extiende a todos los demás obligados» y la excepción mancomunada | `interruption_extends_to_other_obligors` |
| 68.9 | «cuando en éstas se produzca o haya de producirse una tributación distinta» | `interruption_extends_to_connected_obligations` |

Cuatro reglas gobiernan toda la aritmética de este fichero:

1. **Un solo redondeo por resultado legal** (ADR 003 §3.d). El recargo es un único producto
   `importe × porcentaje` convertido a `money` una vez; el interés se compone en `decimal` como
   `Σ (tipo_i × días_i) × importe ÷ 365` y se convierte a `money` una sola vez (decisión del
   Planner sobre el art. 26.3 y 26.6: «un divisor único de 365 días», duda D-2 resuelta en ADR 018
   §2). Ningún caso cae en el medio céntimo exacto, así que la aserción no depende de si el
   redondeo es al alza o al par.
2. **Un porcentaje es una fracción en `[0, 1]`** (ADR 003 §3.e.2): el 1 % se escribe `0.01`, el
   15 % `0.15` y el 13 % `0.13`.
3. **Las fechas se suman con `Date.add_round_down`** (ADR 003 §2.1 y art. 5.1 CC): los 12 meses del
   art. 27.2, párr. 3, se cuentan desde el término del plazo, y el 29 de febrero se prueba en la
   frontera (§7). «El día siguiente a» se modela sumando un día.
4. **El umbral de los 12 meses es «una vez transcurridos»**: la presentación es posterior al término
   cuando cae **después** del día del duodécimo aniversario. El mismo día del aniversario los 12
   meses todavía no se han agotado —el plazo vence al acabar ese día—, de modo que la rama sigue
   siendo la escala del 1 % + 1 % y el término del párrafo tercero empieza a correr al día siguiente
   (`Date.add_round_down |término| 12 Month` + 1 día). Los tres casos de frontera (§2.4 a §2.6) son
   el día del aniversario, el día anterior y el día siguiente.

Las tres fronteras que declara el ticket se prueban así: `$0` de base (§2.7), `1 %` en 0 y 1 mes
completo (§2.1 y §2.2), `15 %` en el tránsito de los 12 meses (§2.3 a §2.6) y `25 %` de reducción
(§2.2 sobre la escala y §2.8 sobre la rama del 15 %). Las clases de borde `zero_divisor` (§2.9),
`empty_and_singleton_list` (§2.11, §2.12 y §3.4 a §3.6) y `boundary_dates` (§2.4 a §2.7, §2.12 y
§3.1) están cubiertas con literales.

Datos sintéticos: importes y fechas inventados, ninguna persona ni contribuyente real.

## 1. Lo que este fichero no fija, y por qué

El ticket de integración no transcribe precepto nuevo: compone los módulos de los arts. 26, 27, 66,
67 y 68. Por eso tres magnitudes no se asertan aquí porque el texto fijado no las determina, y se
declaran en el informe del Oracle en lugar de inventarse:

- **El importe del interés cuando el régimen del art. 27.2 lo excluye.** El párrafo segundo del
  art. 27.2 «excluye» los intereses devengados hasta la presentación; no dice que sean cero. Los
  casos §2.1, §2.2, §2.4, §2.5, §2.9 y §2.12 asertan el hecho de la exclusión
  (`interest_excluded_by_surcharge_regime`) y el estado (`interest_status`), y no el importe.
- **El estado de la tasa cuando la lista acreditada llega vacía.** `accredited_interest_rate_segments`
  es `optional of list`: `Absent` no acredita tramos y el estado es
  `InterestDueRateNotAccredited` con el importe `Absent` (§2.8 y §2.11), pero que una lista vacía
  `Present content []` acredite o no un tipo es una frontera que ningún precepto resuelve; §2.12
  ejercita el literal y no aserta ninguna magnitud que dependa de la tasa.
- **La liquidación derivada de una declaración extemporánea** (art. 27.2, párr. 4, y art. 68: el
  tramo que no se exige entre la presentación y el plazo de pago en voluntaria) no se aserta: todos
  los escenarios declaran `liquidation_derived_from_late_declaration equals false`, que es el
  expediente de autoliquidación que el ticket describe, y el tramo exento de ese párrafo no tiene
  magnitud en las salidas de estos dos scopes.

## 2. `LgtRegularisationCharge` — arts. 27.1, 27.2, 27.3, 27.5 y 26.2.b), 26.3, 26.4, 26.6

### 2.1 Escala del 1 % con 0 meses completos: exclusión del interés en la rama del 1 % + 1 %

Frontera inferior de la escala: sin ningún mes completo el porcentaje es el 1 % del párrafo primero.
El hecho que decide la salvedad del art. 26.2.b) in fine es el **régimen** que excluye el interés
—recargo procedente y rama de la escala—, no la procedencia del recargo por sí sola (ADR 055 §2 y
`consumes` del ticket). Aquí concurren los dos hechos: el interés no se exige.

```catala
#[test]
declaration scope Test_W6LGT08_Charge_Escala_Cero_Meses:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_W6LGT08_Charge_Escala_Cero_Meses:
  # 27.1: autoliquidación fuera de plazo, sin requerimiento previo, sin ingreso ni aplazamiento al
  # presentar.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  # 27.2, párr. 1: término del plazo |2026-04-30|, presentación |2026-05-20|, 0 meses completos de
  # retraso -> 1 % + 1 % x 0 = 0.01. Sin pago ni aplazamiento: no hay reducción del 27.5.
  definition result.filing_deadline_date equals |2026-04-30|
  definition result.presentation_date equals |2026-05-20|
  definition result.complete_months_of_delay equals 0
  definition result.amount_to_be_paid equals $12,000.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  # 27.2, párr. 4: el expediente es una autoliquidación, no una liquidación derivada.
  definition result.liquidation_derived_from_late_declaration equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  # 26.3 y 26.4: del día siguiente al término (|2026-05-01|) a la presentación, 20 días; sin
  # dilaciones imputables a la Administración.
  definition result.interest_delay_days equals 20
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-05-01|
  # 26.6 y ADR 018 §4: el tipo no está en sources/ y el expediente no lo acredita.
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  assertion result.late_filing_surcharge_applies = true
  # 1 % x 12.000,00 = 120,00.
  assertion result.surcharge_percentage = 0.01
  assertion result.late_filing_surcharge = $120.00
  # 27.5: sin ingreso del recargo ni de la deuda, no hay reducción: 120,00 - 0,00 = 120,00.
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $120.00
  # 27.3: no ingresó ni pidió aplazamiento al presentar, así que la liquidación por recargos e
  # intereses no impide los recargos del período ejecutivo.
  assertion result.enforcement_period_surcharges_also_chargeable = true
  # 26.2.b) in fine con 27.2, párr. 2: la rama de la escala excluye el interés devengado hasta la
  # presentación.
  assertion result.interest_excluded_by_surcharge_regime = true
  assertion result.interest_status = InterestExcludedByLateFilingSurcharge
  # 26.3 y 26.4: 20 días de retraso, ninguno imputable a la Administración.
  assertion result.interest_accrual_days = 20
  assertion result.interest_excluded_days = 0
```

### 2.2 Escala del 1 % con 1 mes completo (2 %) y reducción del 25 % del art. 27.5

Frontera superior inmediata de la escala: un mes completo añade un punto. La reducción del 27.5 se
aplica sobre el recargo ya calculado y exige el ingreso del importe restante del recargo en el plazo
del art. 62.2 abierto con su notificación **y** el ingreso de la deuda resultante de la
autoliquidación extemporánea al tiempo de su presentación o en ese mismo plazo.

```catala
#[test]
declaration scope Test_W6LGT08_Charge_Escala_Un_Mes_Con_Reduccion:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_W6LGT08_Charge_Escala_Un_Mes_Con_Reduccion:
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  # 27.2, párr. 1: de |2026-04-30| a |2026-06-15| hay 1 mes completo y 15 días -> 1 % + 1 % x 1 =
  # 0.02, todavía en la escala (no han pasado 12 meses).
  definition result.filing_deadline_date equals |2026-04-30|
  definition result.presentation_date equals |2026-06-15|
  definition result.complete_months_of_delay equals 1
  definition result.amount_to_be_paid equals $12,000.00
  # 27.5: ingresa el recargo restante en el plazo del 62.2 y la deuda al presentar.
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  # 26.3: |2026-05-01| a |2026-06-15| = 31 + 15 = 46 días.
  definition result.interest_delay_days equals 46
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-05-01|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  # 2 % x 12.000,00 = 240,00.
  assertion result.surcharge_percentage = 0.02
  assertion result.late_filing_surcharge = $240.00
  # 27.5: 25 % de 240,00 = 60,00 de reducción; 240,00 - 60,00 = 180,00.
  assertion result.surcharge_reduction_amount = $60.00
  assertion result.reduced_surcharge_amount = $180.00
  assertion result.interest_excluded_by_surcharge_regime = true
  assertion result.interest_status = InterestExcludedByLateFilingSurcharge
  assertion result.interest_accrual_days = 46
  assertion result.interest_excluded_days = 0
```

### 2.3 Rama del 15 %: el interés se exige y corre con el tipo acreditado

Pasados 12 meses el recargo es el 15 % y el párrafo tercero solo excluye las sanciones: los
intereses de demora se exigen «desde el día siguiente al término de los 12 meses». El término de los
12 meses desde |2024-11-30| es |2025-11-30|; el interés arranca el |2025-12-01|. La fecha general
que aporta el llamador se declara deliberadamente distinta (|2024-12-01|) para que un módulo que no
lea el párrafo tercero no pase la aserción.

```catala
#[test]
declaration scope Test_W6LGT08_Charge_Rama_Quince_Por_Ciento_Con_Tasa:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_W6LGT08_Charge_Rama_Quince_Por_Ciento_Con_Tasa:
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  # 27.3: ingresó/pidió aplazamiento al presentar, así que no se añaden los recargos del período
  # ejecutivo sobre el importe de la autoliquidación.
  definition result.paid_or_requested_deferral_at_presentation equals true
  # 27.2, párr. 3: término |2024-11-30|, doce meses |2025-11-30|, presentación |2026-03-31|,
  # posterior -> 15 %. Los 16 meses completos de retraso ya no se usan: si el módulo los aplicara,
  # publicaría 0.17.
  definition result.filing_deadline_date equals |2024-11-30|
  definition result.presentation_date equals |2026-03-31|
  definition result.complete_months_of_delay equals 16
  definition result.amount_to_be_paid equals $12,000.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  # 26.3: del |2025-12-01| a la presentación |2026-03-31| = 31 + 31 + 28 + 31 = 121 días.
  definition result.interest_delay_days equals 121
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2024-12-01|
  # 26.6: un único tramo de tipo acreditado que cubre los 121 días de devengo al 5 %.
  definition result.accredited_interest_rate_segments equals
    Present content [
      Lgt_late_payment_interest.LgtInterestRateSegment {
        -- segment_start_date: |2025-12-01|
        -- segment_end_date: |2026-03-31|
        -- segment_days: 121
        -- applicable_interest_rate: 0.05 }
    ]
  definition result.interest_segments_cover_accrual_period equals true
  # 15 % x 12.000,00 = 1.800,00; sin ingreso, no hay reducción del 27.5.
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $1,800.00
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $1,800.00
  assertion result.enforcement_period_surcharges_also_chargeable = false
  # 27.2, párr. 3: la rama del 15 % no excluye el interés; arranca el día siguiente al término de
  # los 12 meses.
  assertion result.interest_excluded_by_surcharge_regime = false
  assertion result.interest_accrual_start_date = Present content |2025-12-01|
  assertion result.interest_accrual_days = 121
  assertion result.interest_excluded_days = 0
  assertion result.interest_status = InterestDueAndComputed
  # 26.3 y 26.6: 0,05 x 121 = 6,05; 6,05 x 12.000,00 = 72.600,00; / 365 = 198,9041 -> 198,90.
  assertion result.default_interest_amount = Present content $198.90
```

### 2.4 Frontera de los 12 meses: el día del duodécimo aniversario

Término del plazo |2025-12-31| (último día del mes, clase `boundary_dates`); los 12 meses del
párrafo tercero vencen el |2026-12-31|. La presentación de ese mismo día no es posterior al término
—los 12 meses se agotan al acabar el día—, de modo que sigue la escala del párrafo primero con 12
meses completos: 1 % + 12 % = 13 %.

```catala
#[test]
declaration scope Test_W6LGT08_Charge_Frontera_Aniversario_Doce_Meses:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_W6LGT08_Charge_Frontera_Aniversario_Doce_Meses:
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  # 27.2, párr. 1: término |2025-12-31|, presentación justo el |2026-12-31|, 12 meses completos ->
  # 1 % + 1 % x 12 = 0.13.
  definition result.filing_deadline_date equals |2025-12-31|
  definition result.presentation_date equals |2026-12-31|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $10,000.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  # 26.3: |2026-01-01| a |2026-12-31| = 365 días (2026 no es bisiesto).
  definition result.interest_delay_days equals 365
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-01-01|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  # 13 % x 10.000,00 = 1.300,00.
  assertion result.surcharge_percentage = 0.13
  assertion result.late_filing_surcharge = $1,300.00
  # Todavía en la rama de la escala: el interés sigue excluido hasta la presentación.
  assertion result.interest_excluded_by_surcharge_regime = true
  assertion result.interest_status = InterestExcludedByLateFilingSurcharge
  assertion result.interest_accrual_days = 365
  assertion result.interest_excluded_days = 0
```

### 2.5 Frontera de los 12 meses: el día anterior al aniversario

```catala
#[test]
declaration scope Test_W6LGT08_Charge_Frontera_Dia_Antes_Del_Aniversario:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_W6LGT08_Charge_Frontera_Dia_Antes_Del_Aniversario:
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  # 27.2, párr. 1: término |2025-12-31|, presentación |2026-12-30|: 11 meses completos y 30 días ->
  # 1 % + 1 % x 11 = 0.12.
  definition result.filing_deadline_date equals |2025-12-31|
  definition result.presentation_date equals |2026-12-30|
  definition result.complete_months_of_delay equals 11
  definition result.amount_to_be_paid equals $10,000.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  # 26.3: |2026-01-01| a |2026-12-30| = 364 días.
  definition result.interest_delay_days equals 364
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-01-01|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  # 12 % x 10.000,00 = 1.200,00.
  assertion result.surcharge_percentage = 0.12
  assertion result.late_filing_surcharge = $1,200.00
  assertion result.interest_excluded_by_surcharge_regime = true
  assertion result.interest_status = InterestExcludedByLateFilingSurcharge
  assertion result.interest_accrual_days = 364
```

### 2.6 Frontera de los 12 meses: el día siguiente al aniversario

Primer día de la rama del 15 % y, a la vez, primer día de devengo del interés del párrafo tercero.
Con un solo día de retraso y un tipo acreditado del 4 % el importe es el de un día:
`0,04 × 1 × 10.000,00 ÷ 365 = 1,0959 → 1,10`.

```catala
#[test]
declaration scope Test_W6LGT08_Charge_Frontera_Dia_Despues_Del_Aniversario:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_W6LGT08_Charge_Frontera_Dia_Despues_Del_Aniversario:
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  # 27.2, párr. 3: término |2025-12-31|, doce meses |2026-12-31|, presentación |2027-01-01|,
  # posterior -> 15 %. Si el módulo aplicara la escala con los 12 meses del llamador, daría 0.13.
  definition result.filing_deadline_date equals |2025-12-31|
  definition result.presentation_date equals |2027-01-01|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $10,000.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  # 26.3: del |2027-01-01| a la presentación del mismo día, 1 día de devengo.
  definition result.interest_delay_days equals 1
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-01-01|
  definition result.accredited_interest_rate_segments equals
    Present content [
      Lgt_late_payment_interest.LgtInterestRateSegment {
        -- segment_start_date: |2027-01-01|
        -- segment_end_date: |2027-01-01|
        -- segment_days: 1
        -- applicable_interest_rate: 0.04 }
    ]
  definition result.interest_segments_cover_accrual_period equals true
  # 15 % x 10.000,00 = 1.500,00.
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $1,500.00
  assertion result.interest_excluded_by_surcharge_regime = false
  assertion result.interest_accrual_start_date = Present content |2027-01-01|
  assertion result.interest_accrual_days = 1
  assertion result.interest_status = InterestDueAndComputed
  # 0,04 x 1 = 0,04; 0,04 x 10.000,00 = 400,00; / 365 = 1,0958 -> 1,10.
  assertion result.default_interest_amount = Present content $1.10
```

### 2.7 Base $0 y término del plazo en el 29 de febrero

Frontera del importe: sin importe no ingresado no hay recargo ni interés. El término cae en el
último día de febrero (clase `boundary_dates`) y los 12 meses del párrafo tercero vencen el
|2025-02-28|, porque en ese mes no hay día 29 (art. 5.1 CC y ADR 003 §2.1). El interés se exige
—rama del 15 %— y su importe es cero por la base, no por falta de tasa: el tipo está acreditado.

```catala
#[test]
declaration scope Test_W6LGT08_Charge_Base_Cero:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_W6LGT08_Charge_Base_Cero:
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  # 27.2, párr. 3: término |2024-02-29| (bisiesto), doce meses |2025-02-28|, presentación
  # |2025-06-30|, posterior -> 15 %.
  definition result.filing_deadline_date equals |2024-02-29|
  definition result.presentation_date equals |2025-06-30|
  definition result.complete_months_of_delay equals 12
  # 26.3: no hay importe no ingresado en plazo.
  definition result.amount_to_be_paid equals $0.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  # 26.3: del |2025-03-01| al |2025-06-30| = 31 + 30 + 31 + 30 = 122 días.
  definition result.interest_delay_days equals 122
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2024-03-01|
  definition result.accredited_interest_rate_segments equals
    Present content [
      Lgt_late_payment_interest.LgtInterestRateSegment {
        -- segment_start_date: |2025-03-01|
        -- segment_end_date: |2025-06-30|
        -- segment_days: 122
        -- applicable_interest_rate: 0.05 }
    ]
  definition result.interest_segments_cover_accrual_period equals true
  # 15 % x 0,00 = 0,00.
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $0.00
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $0.00
  assertion result.interest_excluded_by_surcharge_regime = false
  assertion result.interest_accrual_start_date = Present content |2025-03-01|
  assertion result.interest_accrual_days = 122
  assertion result.interest_status = InterestDueAndComputed
  # 0,05 x 122 x 0,00 = 0,00: el cero viene de la base del art. 26.3, con la tasa acreditada.
  assertion result.default_interest_amount = Present content $0.00
```

### 2.8 Sin tramos de tipo acreditados: el importe es `Absent`, nunca `$0`

Disciplina del hecho no acreditado (nota del ticket y `ADR 018 §4`): el tipo del interés de demora no
está en `sources/`, lo aporta el llamador, y sin tramos acreditados el estado es
`InterestDueRateNotAccredited` con el importe `Absent`. Aquí el interés **sí** se exige (rama del
15 %) y además concurre la reducción del 25 % sobre el recargo del 15 %: son dos hechos
independientes.

```catala
#[test]
declaration scope Test_W6LGT08_Charge_Sin_Tramos_Acreditados:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_W6LGT08_Charge_Sin_Tramos_Acreditados:
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  # 27.2, párr. 3: término |2024-06-30|, doce meses |2025-06-30|, presentación |2026-02-15|,
  # posterior -> 15 %.
  definition result.filing_deadline_date equals |2024-06-30|
  definition result.presentation_date equals |2026-02-15|
  definition result.complete_months_of_delay equals 19
  definition result.amount_to_be_paid equals $8,000.00
  # 27.5: ingresa el recargo restante en el plazo del 62.2 y la deuda al presentar.
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  # 26.3: del |2025-07-01| al |2026-02-15| = 31 + 31 + 30 + 31 + 30 + 31 + 31 + 15 = 230 días.
  definition result.interest_delay_days equals 230
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2024-07-01|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  # 15 % x 8.000,00 = 1.200,00; 25 % de 1.200,00 = 300,00; 1.200,00 - 300,00 = 900,00.
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $1,200.00
  assertion result.surcharge_reduction_amount = $300.00
  assertion result.reduced_surcharge_amount = $900.00
  assertion result.interest_excluded_by_surcharge_regime = false
  assertion result.interest_accrual_days = 230
  assertion result.interest_excluded_days = 0
  # Sin tasa acreditada no hay cero: el importe queda Absent y el estado lo dice.
  assertion result.interest_status = InterestDueRateNotAccredited
  assertion result.default_interest_amount = Absent
```

### 2.9 `zero_divisor`: cero días de devengo

Clase de borde del ticket: `interest_delay_days` igual a `0`. El llamador aporta los días (ADR 018
§3) y el módulo no divide por ellos: el cociente del tipo medio no se publica sin días (ADR 003
§3.e.4). El expediente es el de la rama de la escala, así que el interés está excluido por el
régimen del art. 27.2 y ningún importe se publica.

```catala
#[test]
declaration scope Test_W6LGT08_Charge_Dias_De_Devengo_Cero:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_W6LGT08_Charge_Dias_De_Devengo_Cero:
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  # 27.2, párr. 1: término |2026-03-31|, presentación |2026-04-10|, 0 meses completos -> 0.01.
  definition result.filing_deadline_date equals |2026-03-31|
  definition result.presentation_date equals |2026-04-10|
  definition result.complete_months_of_delay equals 0
  definition result.amount_to_be_paid equals $5,000.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  # Sonda de frontera: el llamador declara 0 días de devengo (denominador nulo del tipo medio).
  definition result.interest_delay_days equals 0
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-04-01|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  # 1 % x 5.000,00 = 50,00.
  assertion result.surcharge_percentage = 0.01
  assertion result.late_filing_surcharge = $50.00
  assertion result.interest_excluded_by_surcharge_regime = true
  assertion result.interest_status = InterestExcludedByLateFilingSurcharge
  # 0 días de retraso y ninguna dilación imputable a la Administración.
  assertion result.interest_accrual_days = 0
  assertion result.interest_excluded_days = 0
```

### 2.10 Requerimiento previo: el régimen del art. 27.1 no procede y la salvedad del art. 26.2.b) tampoco

La salvedad del art. 26.2.b) in fine remite al «apartado 2 del artículo 27 … relativo a la
presentación de declaraciones extemporáneas sin requerimiento previo». Con requerimiento previo no
hay régimen que excluya el interés: es el hecho combinado —recargo procedente **y** rama de la
escala— el que excluye, no la rama por sí sola (ADR 055 §2).

```catala
#[test]
declaration scope Test_W6LGT08_Charge_Requerimiento_Previo_Sin_Exclusion:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_W6LGT08_Charge_Requerimiento_Previo_Sin_Exclusion:
  # 27.1: hubo requerimiento previo, así que no hay recargo por declaración extemporánea.
  definition result.prior_administrative_requirement equals true
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  # Fechas de la rama de la escala (2 meses completos), para separar el hecho de la rama del hecho
  # del régimen.
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2026-03-31|
  definition result.complete_months_of_delay equals 2
  definition result.amount_to_be_paid equals $7,500.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  # 26.3: |2026-02-01| a |2026-03-31| = 28 + 31 = 59 días.
  definition result.interest_delay_days equals 59
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-02-01|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  # 27.1: sin requerimiento previo es presupuesto del recargo; con él, no procede.
  assertion result.late_filing_surcharge_applies = false
  # 26.2.b) in fine: sin régimen del 27.2 no hay exclusión del interés (ADR 055 §2).
  assertion result.interest_excluded_by_surcharge_regime = false
```

### 2.11 Dilación imputable a la Administración: un solo tramo

Art. 26.4: no se exigirán intereses desde que la Administración incumple un plazo de resolución
hasta que se dicte la resolución. El tramo del acto de liquidación descuenta sus días del período de
devengo; el interés se exige (rama del 15 %) pero el expediente no acredita ningún tramo de tipo.

```catala
#[test]
declaration scope Test_W6LGT08_Charge_Dilacion_Administrativa_Un_Tramo:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_W6LGT08_Charge_Dilacion_Administrativa_Un_Tramo:
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  # 27.2, párr. 3: término |2024-09-30|, doce meses |2025-09-30|, presentación |2026-03-31|,
  # posterior -> 15 %.
  definition result.filing_deadline_date equals |2024-09-30|
  definition result.presentation_date equals |2026-03-31|
  definition result.complete_months_of_delay equals 18
  definition result.amount_to_be_paid equals $6,000.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  # 26.3: |2025-10-01| a |2026-03-31| = 31 + 30 + 31 + 31 + 28 + 31 = 182 días.
  definition result.interest_delay_days equals 182
  # 26.4: incumplimiento del plazo para dictar el acto de liquidación, 10 días (|2025-11-03| a
  # |2025-11-12|), que no devengan.
  definition result.administration_delays equals [
    Lgt_late_payment_interest.LgtAdministrationDelay {
      -- delay_start_date: |2025-11-03|
      -- delay_end_date: |2025-11-12|
      -- delay_days: 10
      -- delay_kind: AssessmentDeadline }
  ]
  definition result.interest_accrual_start_date_general equals |2024-10-01|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  # 15 % x 6.000,00 = 900,00.
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $900.00
  assertion result.interest_excluded_by_surcharge_regime = false
  assertion result.interest_accrual_start_date = Present content |2025-10-01|
  # 182 - 10 = 172 días de devengo.
  assertion result.interest_excluded_days = 10
  assertion result.interest_accrual_days = 172
  assertion result.interest_status = InterestDueRateNotAccredited
  assertion result.default_interest_amount = Absent
```

### 2.12 Lista de tramos vacía (`Present content []`)

Clase `empty_and_singleton_list` sobre `accredited_interest_rate_segments`: el literal vacío. El
expediente cae en la rama de la escala, así que el interés está excluido y la aserción no depende de
si una acreditación vacía constituye o no un tipo (frontera que el texto fijado no resuelve, §1).

```catala
#[test]
declaration scope Test_W6LGT08_Charge_Tramos_Vacios:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_W6LGT08_Charge_Tramos_Vacios:
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  # 27.2, párr. 1: término |2026-02-28| (último día de febrero), presentación |2026-03-15|, 0 meses
  # completos -> 0.01.
  definition result.filing_deadline_date equals |2026-02-28|
  definition result.presentation_date equals |2026-03-15|
  definition result.complete_months_of_delay equals 0
  definition result.amount_to_be_paid equals $2,000.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  # 26.3: |2026-03-01| a |2026-03-15| = 15 días.
  definition result.interest_delay_days equals 15
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-03-01|
  definition result.accredited_interest_rate_segments equals Present content []
  definition result.interest_segments_cover_accrual_period equals false
  # 1 % x 2.000,00 = 20,00.
  assertion result.surcharge_percentage = 0.01
  assertion result.late_filing_surcharge = $20.00
  assertion result.interest_excluded_by_surcharge_regime = true
  assertion result.interest_status = InterestExcludedByLateFilingSurcharge
  assertion result.interest_accrual_days = 15
  assertion result.interest_excluded_days = 0
```

## 3. `LgtRegularisationPrescriptionCheck` — arts. 66, 67 y 68

El plazo son los cuatro años del art. 66 para los cuatro derechos; el día inicial es el que fija el
art. 67.1 para cada regla de cómputo —el día siguiente al hecho, salvo el devengo en los tributos de
cobro periódico por recibo—; y el vencimiento es un hecho que hay que acreditar (ADR 044 §3): sin
vencimiento acreditado el estado es `PrescriptionNotAccredited`, que no es «no prescrito».

### 3.1 Plazo en curso

```catala
#[test]
declaration scope Test_W6LGT08_Prescription_Plazo_Corriendo:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_W6LGT08_Prescription_Plazo_Corriendo:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  # 67.1, caso a): el plazo reglamentario termina el |2026-04-30| y el cómputo empieza el día
  # siguiente.
  definition result.filing_deadline_date equals |2026-04-30|
  definition result.voluntary_period_end_date equals |2026-06-30|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  # 68: sin actos interruptivos no hay interrupción.
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # 66 y art. 5.1 CC: cuatro años desde el día inicial -> |2030-05-01|. Acreditado.
  definition result.accredited_prescription_expiry_date equals Present content |2030-05-01|
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  # Fecha de referencia del expediente, último día del mes.
  definition result.reference_date equals |2026-12-31|
  # 66: cuatro años para el derecho a liquidar.
  assertion result.prescription_years = 4
  assertion result.prescription_start_date = Present content |2026-05-01|
  assertion result.prescription_expiry_date = Present content |2030-05-01|
  # 68: sin acto no hay interrupción ni fecha de reinicio.
  assertion result.interruption_occurred = false
  assertion result.restart_state = NoInterruption
  assertion result.prescription_restart_date = Absent
  # |2026-12-31| es anterior al vencimiento acreditado |2030-05-01|: el plazo corre.
  assertion result.right_status = PrescriptionPeriodRunning
```

### 3.2 Derecho prescrito en la fecha de referencia

```catala
#[test]
declaration scope Test_W6LGT08_Prescription_Prescrito:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_W6LGT08_Prescription_Prescrito:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-04-30|
  definition result.voluntary_period_end_date equals |2026-06-30|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Present content |2030-05-01|
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  # |2032-06-30| es posterior al vencimiento acreditado |2030-05-01|.
  definition result.reference_date equals |2032-06-30|
  assertion result.prescription_years = 4
  assertion result.prescription_start_date = Present content |2026-05-01|
  assertion result.interruption_occurred = false
  assertion result.right_status = PrescriptionExpired
```

### 3.3 Sin vencimiento acreditado: estado `PrescriptionNotAccredited`

El plazo se computa —día inicial y cuatro años— pero el vencimiento no consta: el estado del derecho
no es «no prescrito», es «no acreditado» (ADR 044 §3 y ADR 054 §1).

```catala
#[test]
declaration scope Test_W6LGT08_Prescription_Sin_Vencimiento_Acreditado:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_W6LGT08_Prescription_Sin_Vencimiento_Acreditado:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-04-30|
  definition result.voluntary_period_end_date equals |2026-06-30|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # El expediente no acredita el vencimiento.
  definition result.accredited_prescription_expiry_date equals Absent
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2031-12-31|
  assertion result.prescription_years = 4
  # El día inicial sí consta: 67.1, caso a), día siguiente al término |2026-04-30|.
  assertion result.prescription_start_date = Present content |2026-05-01|
  assertion result.right_status = PrescriptionNotAccredited
```

### 3.4 Un acto interruptivo (`singleton`) que extiende el efecto

Art. 68.1.a): cualquier acción de la Administración conducente a la liquidación interrumpe el
derecho del art. 66 a). Art. 68.6: el cómputo se reinicia, y el día inicial del nuevo cómputo es el
siguiente al acto (ADR 018 §14 y art. 5.1 CC). Art. 68.8: el efecto se extiende a todos los demás
obligados porque la obligación no es mancomunada con reclamación a uno solo. Art. 68.9: se extiende
a las obligaciones conexas porque en ellas ha de producirse una tributación distinta.

```catala
#[test]
declaration scope Test_W6LGT08_Prescription_Interrupcion_Extiende:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_W6LGT08_Prescription_Interrupcion_Extiende:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-04-30|
  definition result.voluntary_period_end_date equals |2026-06-30|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  # 68.1.a): una sola acción de la Administración, |2026-09-30|.
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-09-30|
      -- act_kind: AdministrationAssessmentAction }
  ]
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  # 66: vencimiento del plazo en curso, posterior al acto (cuatro años desde el |2026-05-01|).
  definition result.accredited_prescription_expiry_date equals Present content |2030-05-01|
  # 68.6: vencimiento del cómputo reiniciado, cuatro años desde el |2026-10-01|.
  definition result.accredited_restarted_prescription_expiry_date equals Present content |2030-10-01|
  definition result.administrative_court_suspension_agreed equals false
  # 68.8: obligación solidaria, no mancomunada con reclamación parcial -> se extiende.
  definition result.obligation_is_joint_shared equals true
  definition result.claim_limited_to_one_obligor equals false
  # 68.9: obligaciones conexas con tributación distinta -> se extiende.
  definition result.connected_obligations_with_different_taxation equals true
  definition result.reference_date equals |2027-06-30|
  assertion result.prescription_years = 4
  assertion result.prescription_start_date = Present content |2026-05-01|
  assertion result.interruption_occurred = true
  # 68.6: el cómputo se reinicia el día siguiente al acto.
  assertion result.restart_state = Restarted
  assertion result.prescription_restart_date = Present content |2026-10-01|
  assertion result.interruption_extends_to_other_obligors = Extends
  assertion result.interruption_extends_to_connected_obligations = Extends
  # |2027-06-30| es anterior a los dos vencimientos acreditados.
  assertion result.right_status = PrescriptionPeriodRunning
```

### 3.5 La excepción mancomunada del art. 68.8 y las conexas sin tributación distinta

Segunda frase del párrafo primero del art. 68.8: «si la obligación es mancomunada y solo se reclama
a uno de los obligados tributarios la parte que le corresponde, el plazo no se interrumpe para los
demás». Y el art. 68.9 solo extiende a las conexas «cuando en éstas se produzca o haya de producirse
una tributación distinta»: sin ese hecho, no extiende.

```catala
#[test]
declaration scope Test_W6LGT08_Prescription_Interrupcion_No_Extiende:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_W6LGT08_Prescription_Interrupcion_No_Extiende:
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-04-30|
  definition result.voluntary_period_end_date equals |2026-06-30|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals [
    Lgt_prescription_interruption.LgtInterruptiveAct {
      -- act_date: |2026-09-30|
      -- act_kind: AdministrationAssessmentAction }
  ]
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Present content |2030-05-01|
  definition result.accredited_restarted_prescription_expiry_date equals Present content |2030-10-01|
  definition result.administrative_court_suspension_agreed equals false
  # 68.8, segunda frase: mancomunada y reclamada a uno solo -> no se interrumpe para los demás.
  definition result.obligation_is_joint_shared equals true
  definition result.claim_limited_to_one_obligor equals true
  # 68.9: sin tributación distinta en las conexas no hay extensión.
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2027-06-30|
  assertion result.prescription_years = 4
  assertion result.interruption_occurred = true
  assertion result.restart_state = Restarted
  assertion result.prescription_restart_date = Present content |2026-10-01|
  assertion result.interruption_extends_to_other_obligors = DoesNotExtend
  assertion result.interruption_extends_to_connected_obligations = DoesNotExtend
```

### 3.6 Día inicial que no consta: ni fecha de inicio ni vencimiento

Art. 67.1, caso c): el día inicial es el siguiente al plazo para solicitar la devolución. Si ese
plazo no consta, no se publica día inicial y `Absent` no se rellena con otra fecha (ADR 043 §2).

```catala
#[test]
declaration scope Test_W6LGT08_Prescription_Inicio_No_Publicado:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_W6LGT08_Prescription_Inicio_No_Publicado:
  definition result.prescribed_right equals RequestRefunds
  definition result.start_rule equals RequestRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-04-30|
  definition result.voluntary_period_end_date equals |2026-06-30|
  definition result.accrual_date equals Absent
  # 67.1, caso c): el plazo para solicitar la devolución no consta.
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Absent
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2031-03-31|
  # 66, caso c): el derecho a solicitar devoluciones también prescribe a los cuatro años.
  assertion result.prescription_years = 4
  # 67.1: sin el hecho que fija la regla no hay día inicial, y sin día inicial no hay vencimiento.
  assertion result.prescription_start_date = Absent
  assertion result.prescription_expiry_date = Absent
  assertion result.right_status = PrescriptionNotAccredited
```
