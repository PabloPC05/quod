# ADR-060: recongelado r2 del reparto del art. 14.2.d) LIRPF — exigibilidad, caja separada y redondeo acumulado

- **Fecha:** 2026-12-16
- **Estado:** Aceptado como **contrato congelado r2** (recongelado mínimo). Sustituye como vigente al r1
  de `docs/ADR/057-imputacion-precio-aplazado-art-14-2-d.md` (PR #79, abierta y **no** fusionada), que
  queda en el historial con sus 13 casos ciegos intactos.
- **Motivo:** la revisión `6361328584` de la PR #79 bloqueó el contrato r1 antes de arrancar Coder. Los
  motivos eran de fondo, no de redacción: (i) el art. 14.2.d imputa cuando los cobros **se hacen
  exigibles**, no cuando se cobran, y el r1 hablaba de «cobros» sin separar vencimiento, caja, impago ni
  anticipo; (ii) el reparto r1 («el último plazo absorbe el residuo») produce importes **negativos** en
  un caso legal: renta de 0,02 € en cuatro plazos iguales, tres redondeos de 0,005 a 0,01 al alza dejan
  el último año en −0,01 €, lo que contradice sus propios I3 e I6; (iii) las guardas del calendario no
  eran ejecutables ni publicaban estado, y no había sitio para «la opción no consta»; (iv) I1 se
  calculaba sobre los años con vencimiento y dejaba fuera el año de la alteración.
- **Ámbito:** LIRPF 35/2006, art. 14.1.c), 14.2.d), párrafos primero a tercero, y 14.3 (solo declarado
  como no modelado). **Un** módulo nuevo y **cero** cambios en módulos existentes.
- **Número:** el ADR más alto de `origin/main` es el 054; el 055, 056, 057, 058 y 059 están tomados por
  ramas abiertas (`review-fix/is05-saldo-per-exercici`, `review-fix/is03-evidencia-y-duda`,
  `pazos/art14-2d-contract`, `review-fix/is03-guarda-consumidor`, `review-fix/is05-dominio-estrecho`).
  El 060 está libre en todas las ramas publicadas a fecha de este ADR.
- **Fuentes fijadas:**
  - `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, `source_norm: LIRPF_35_2006` en
    `sources/MANIFEST.json`. El art. 14.1.c) está en la **línea 548** (la 554 es el párrafo segundo
    del art. 14.2.b, error de referencia corregido tras la primera lectura del Coder), el art. 14.2.d)
    en la **560** (párrafo primero), **562** (párrafo segundo) y **564** (párrafo tercero), y el
    art. 14.3 en la **622**. La instantánea `pre2027` es idéntica en este artículo.
  - `src/lirpf/2026/exemptions_and_accrual.catala_en.md` §3: `TemporalImputation` (W1-01, `auditado`)
    ya decide la condición del aplazamiento y el año de la alteración. Este módulo **consume** esas dos
    salidas; no las recalcula como regla propia.
  - `docs/ADR/003-convenciones-de-modelado.md` §3.d: la magnitud compuesta se arrastra en `decimal` y
    se convierte a `money` una sola vez, en el último paso.
  - `src/lis/2026/lis_taxable_base.catala_en.md` (`LisDeferredPriceOperation`, ADR 038 §10): precedente
    del repositorio para el reparto de un precio aplazado por vencimientos, con **redondeo acumulado**
    y diferencia de acumulados. No se copia su regla —es el art. 11.4 LIS—, solo la técnica de
    redondeo, que aquí se justifica con el contraejemplo del §5.4.

## 1. Texto literal (copia del BOE fijado; no se resume)

###### Artículo 14. Imputación temporal.

1\. Regla general.

c) Las ganancias y pérdidas patrimoniales se imputarán al período impositivo en que tenga lugar la alteración patrimonial.

2\. Reglas especiales.

d) En el caso de operaciones a plazos o con precio aplazado, el contribuyente podrá optar por imputar proporcionalmente las rentas obtenidas en tales operaciones, a medida que se hagan exigibles los cobros correspondientes. Se considerarán operaciones a plazos o con precio aplazado aquellas cuyo precio se perciba, total o parcialmente, mediante pagos sucesivos, siempre que el período transcurrido entre la entrega o la puesta a disposición y el vencimiento del último plazo sea superior al año.

Cuando el pago de una operación a plazos o con precio aplazado se hubiese instrumentado, en todo o en parte, mediante la emisión de efectos cambiarios y éstos fuesen transmitidos en firme antes de su vencimiento, la renta se imputará al período impositivo de su transmisión.

En ningún caso tendrán este tratamiento, para el transmitente, las operaciones derivadas de contratos de rentas vitalicias o temporales. Cuando se transmitan bienes y derechos a cambio de una renta vitalicia o temporal, la ganancia o pérdida patrimonial para el rentista se imputará al período impositivo en que se constituya la renta.

3\. En el supuesto de que el contribuyente pierda su condición por cambio de residencia, todas las rentas pendientes de imputación deberán integrarse en la base imponible correspondiente al último período impositivo que deba declararse por este impuesto, en las condiciones que se fijen reglamentariamente, practicándose, en su caso, autoliquidación complementaria, sin sanción ni intereses de demora ni recargo alguno.

## 2. Decisión

Se congela **un** `scope`, `DeferredPriceIncomeAllocation`, en un módulo nuevo
`src/lirpf/2026/deferred_price_allocation.catala_en.md` (`> Module Deferred_price_allocation`,
`> Using Fiscal_types`), registrado en el target `lirpf_2026`. No se amplía `TemporalImputation` —su
contrato está auditado y su salida es de condición y fecha— ni `Capital_gains_rules`, que sigue siendo
el dueño del importe de la renta.

```catala-metadata
declaration structure PriceInstalment:
  # Art. 14.2.d), párrafo primero: el plazo es exigible en su vencimiento, no en la fecha en que se
  # cobra.
  data due_date content date
  data instalment_amount content money

declaration structure PriceCollection:
  # Calendario de caja: hecho distinto del vencimiento y sin efecto sobre la imputación.
  data collection_date content date
  data collected_amount content money

declaration enumeration DeferredAllocationElection:
  # Art. 14.2.d): «podrá optar». `ElectionNotAccredited` es la opción desconocida y no se lee como
  # ninguna de las dos ramas.
  -- ElectionExercised
  -- ElectionNotExercised
  -- ElectionNotAccredited

declaration enumeration CashCalendarAccreditation:
  # La caja solo se publica si consta acreditada; si no consta, no se publica un cero.
  -- CashCalendarAccredited
  -- CashCalendarNotAccredited

declaration enumeration DeferredAllocationStatus:
  # Estados del art. 14.2.d). Solo `DeferredAllocationComputed` e `IncomeImputedAtAlterationYear`
  # llevan importes; el resto no es una cifra y no se puede consumir como renta.
  -- DeferredAllocationComputed
  -- IncomeImputedAtAlterationYear
  -- IncomeNotDetermined
  -- ElectionNotAccredited
  -- PriceNotPositive
  -- NoInstalment
  -- InstalmentAmountNegative
  -- TotalPriceMismatch
  -- DeliveryNotCoherent
  -- CalendarNotOrdered
  -- CashCalendarAmountNegative
  -- TemporalImputationFactsIncoherent
  -- BillsOfExchangeRuleNotModeled
  -- LifeAnnuityConsiderationNotModeled
  -- ResidencyChangeNotModeled

declaration structure DeferredAllocationAmounts:
  # Importes del período. `cash_collected_in_period` y `cash_gap_through_period` son caja y solo
  # existen si `cash_calendar` es `CashCalendarAccredited`.
  data income_imputable_to_period content money
  data income_imputable_through_period content money
  data income_pending_after_period content money
  data cash_collected_in_period content optional of money
  data cash_gap_through_period content optional of money

declaration structure DeferredAllocationOutcome:
  # Resultado discriminado: `amounts` es `Absent` en todo estado distinto de los dos que publican
  # importe.
  data allocation_status content DeferredAllocationStatus
  data amounts content optional of DeferredAllocationAmounts

declaration scope DeferredPriceIncomeAllocation:
  # Ejercicio que se liquida. Se consume como hecho y no se redeclara el período impositivo
  # (`Fiscal_types.TaxPeriod` es de `TaxPeriod`, no de este contrato), igual que en
  # `Exemptions_and_accrual.TemporalImputation`.
  input tax_year content integer
  input total_income content optional of money
  input total_price content money
  input delivery_date content date
  input temporal_imputation_imputed_tax_year content integer
  input temporal_imputation_deferral_exceeds_one_year content boolean
  input election content DeferredAllocationElection
  input instalments content list of PriceInstalment
  input cash_calendar content CashCalendarAccreditation
  input collections content list of PriceCollection
  input bills_of_exchange_transmitted_before_maturity content boolean
  input consideration_is_life_or_temporary_annuity content boolean
  input loses_residence_before_full_imputation content boolean
  output outcome content DeferredAllocationOutcome
```

`sha256` del texto del bloque anterior (contenido entre las vallas, con `\n` final de cada línea y sin
las vallas): **`2baa96cf434a8a68d5d94f5769f6999b0353b630050871161f604e0849dfbb53`**.

### Dueño declarado de cada entrada

| entrada | quién la produce | por qué no se recalcula aquí |
| :--- | :--- | :--- |
| `total_income` | `Capital_gains_rules.CapitalGainOrLoss` (art. 37.1.b) o el *scope* de la renta de que se trate | el importe de la renta es de otro contrato auditado; su ausencia entra como `Absent` y **no** como cero |
| `total_price` | hecho del llamador (precio pactado) | es un dato, no un cálculo |
| `delivery_date` | hecho del llamador (entrega o puesta a disposición) | es la fecha que el art. 14.2.d compara con el último plazo |
| `temporal_imputation_imputed_tax_year` | `Exemptions_and_accrual.TemporalImputation.imputed_tax_year` (art. 14.1.c) | el año de la alteración ya está decidido por el módulo auditado |
| `temporal_imputation_deferral_exceeds_one_year` | `Exemptions_and_accrual.TemporalImputation.installment_price_deferral_exceeds_one_year` | la condición de plazo ya está decidida por el módulo auditado |
| `election` | hecho del contribuyente con prueba (art. 14.2.d: «podrá optar») | la opción es un hecho, no una presunción; «no consta» tiene constructor propio |
| `instalments` | hecho del llamador (vencimientos pactados) | son fechas exigibles e importes, no cobros |
| `cash_calendar`, `collections` | hecho del llamador (cobros efectivos) | la caja se publica, pero **nunca** mueve la renta (§5.6) |
| `bills_of_exchange_transmitted_before_maturity` | hecho del llamador | activa la exclusión del párrafo segundo, que este *scope* no modela |
| `consideration_is_life_or_temporary_annuity` | hecho del llamador | activa la exclusión del párrafo tercero, que este *scope* no modela |
| `loses_residence_before_full_imputation` | hecho del llamador | el art. 14.3 no se modela (§9) |
| `tax_year` | hecho del llamador (el ejercicio que se liquida) | el período impositivo no se redeclara aquí; `TaxPeriod` es de su propio *scope* |

## 3. Semántica congelada (lo que el Coder tiene que implementar)

Notación, toda en céntimos o en `decimal` exacto:

- `fin(y)` = `Date.of_year_month_day of (y, 12, 31)`.
- `exigible_hasta(f)` = `Money.sum` de `instalment_amount` de los plazos con `due_date <= f`.
- `Y*` = conjunto de años con al menos un `due_date`; `ultimo` = `max(Y*)`.
- `caja_hasta(f)` = `Money.sum` de `collected_amount` de los cobros con `collection_date <= f`.

1. **Año de la alteración.** `alteration_year = temporal_imputation_imputed_tax_year`. El *scope* no
   recibe un año aparte: recibirlo permitiría dos verdades sobre la misma fecha.

2. **Coherencia con `TemporalImputation`.** Recalcula la condición del párrafo primero con la misma
   fórmula del módulo auditado —`ultimo > Date.add_round_down of delivery_date, 1 year`— y exige:
   `temporal_imputation_deferral_exceeds_one_year` igual al recálculo, y
   `temporal_imputation_imputed_tax_year = Date.get_year of delivery_date`. Cualquier discrepancia es
   `TemporalImputationFactsIncoherent`: el error es del llamador y el *scope* no lo corrige con la
   rama que «parezca» buena.

3. **Precedencia de estados** (el estado se publica siempre, y el orden decide cuál se nombra cuando
   coinciden dos bloqueos):
   1. `TemporalImputationFactsIncoherent` — la interfaz con el módulo auditado está rota.
   2. Guardas del calendario, en este orden: `PriceNotPositive` (`total_price <= $0`), `NoInstalment`
      (`instalments` vacía), `InstalmentAmountNegative` (algún `instalment_amount < $0`),
      `TotalPriceMismatch` (`Σ instalment_amount <> total_price`), `DeliveryNotCoherent` (algún
      `due_date < delivery_date`), `CalendarNotOrdered` (los `due_date` no son no decrecientes en el
      orden de la lista), `CashCalendarAmountNegative` (con caja acreditada, algún
      `collected_amount < $0`).
   3. `ElectionNotAccredited` — **solo si la operación es a plazo**
      (`temporal_imputation_deferral_exceeds_one_year = true`): la opción decide entre repartir y la
      regla general, y no consta. Si la operación no es a plazo no hay opción que ejercer y este
      estado **no** se nombra nunca: manda el art. 14.1.c con independencia de la opción, porque el
      art. 14.2.d no llega a aplicarse.
   4. `IncomeNotDetermined` — `total_income` es `Absent`.
   5. Supuestos especiales excluidos (§9): `BillsOfExchangeRuleNotModeled`,
      `LifeAnnuityConsiderationNotModeled`, `ResidencyChangeNotModeled`.
   6. Desenlace: `IncomeImputedAtAlterationYear` o `DeferredAllocationComputed`.

   Las guardas 2 van antes de la 3 y la 4 a propósito: un calendario imposible es un error de hechos y
   se nombra aunque además falte la opción o la renta; un hecho acreditado (la opción) se nombra antes
   que un importe que aún no existe.

   Tres precisiones que el Oracle ciego del r2 necesitó y que el contrato resuelve aquí:

   - **`IncomeNotDetermined` no depende del plazo.** Sin renta no hay ni reparto ni imputación en la
     alteración que publicar, así que el estado es `IncomeNotDetermined` también cuando la operación
     no es a plazo y la opción no se consulta: el estado nombra la ausencia de la renta, no una rama.
   - **Con `instalments` vacía no se comprueba la coherencia con `TemporalImputation`.** Esa
     comprobación necesita el máximo de los vencimientos y con la lista vacía no existe; el estado es
     `NoInstalment`, que es un error de hechos del llamador y se nombra en vez de inventar un último
     plazo.
   - **Las tres exclusiones del §9 se nombran en el orden en que se listan**: efectos cambiarios,
     renta vitalicia o temporal y pérdida de residencia.

4. **Sin reparto: art. 14.1.c).** Si la operación no es a plazo
   (`temporal_imputation_deferral_exceeds_one_year = false`) —y entonces la opción ni se consulta— o
   la opción no se ejerce (`ElectionNotExercised`), el estado es `IncomeImputedAtAlterationYear` y

   - `income_imputable_to_period = total_income` si `tax_year = alteration_year`, `$0` en
     cualquier otro año;
   - `income_imputable_through_period = total_income` si `tax_year >= alteration_year`, `$0` en
     los anteriores;
   - `income_pending_after_period = total_income − income_imputable_through_period`.

   El año de la alteración entra en la suma **aunque no tenga ningún vencimiento** (entrega en 2026 y
   primer plazo en 2027): es el caso que el r1 dejaba fuera de I1.

5. **Reparto por exigibilidad: art. 14.2.d).** Con `ElectionExercised` y
   `temporal_imputation_deferral_exceeds_one_year = true`, el estado es `DeferredAllocationComputed` y

   - `cuota_exigible(f) = exigible_hasta(f) / total_price` en `decimal`;
   - `acumulado(f) = total_income * cuota_exigible(f)` — **un solo** producto `money × decimal`, que es
     la única conversión a `money` (ADR 003 §3.d);
   - `income_imputable_through_period = acumulado(fin(tax_year))`;
   - `income_imputable_to_period = acumulado(fin(tax_year)) −
     acumulado(fin(tax_year − 1))` — resta exacta de dos acumulados ya redondeados;
   - `income_pending_after_period = total_income − income_imputable_through_period` — resta exacta.

   Nada se prorratea plazo a plazo. El último año no «absorbe un residuo»: su importe es la diferencia
   de acumulados, que por telescopaje da `total_income − acumulado(año anterior)`.

6. **Caja separada, y sin efecto (art. 14.2.d: exigible, no cobrado).** La imputación de §5 no depende
   de `collections` ni de `cash_calendar`. Si `cash_calendar = CashCalendarAccredited`:

   - `cash_collected_in_period = Money.sum` de los cobros con `Date.get_year of collection_date =
     tax_year`;
   - `cash_gap_through_period = exigible_hasta(fin(tax_year)) − caja_hasta(fin(tax_year))`,
     con el signo que resulte: positivo es precio vencido y no cobrado (**impago**), negativo es caja
     por delante del vencimiento (**anticipo**). No se acota a cero: acotarlo escondería justo el
     hecho que el artículo distingue.

   Con `CashCalendarNotAccredited` los dos campos son `Absent`: no se publica un cero que nadie ha
   acreditado. Los dos campos de caja se publican en **los dos** estados que llevan importe
   (`DeferredAllocationComputed` e `IncomeImputedAtAlterationYear`): la caja es un hecho del
   calendario, no un subproducto del reparto, y en el estado del art. 14.1.c el lector necesita ver
   igualmente qué se cobró frente a qué era exigible.

7. **Ningún estado inventa un importe.** `amounts` es `Absent` en todo estado que no sea
   `DeferredAllocationComputed` o `IncomeImputedAtAlterationYear`. Prohibido el `$0` de relleno, la
   `assertion` como sustituto de un estado y el reparto a partes iguales por número de plazos.

8. **La `catala-metadata` no declara `internal`.** Todo lo que el contrato quiere publicar es salida
   (`income_imputable_to_period`, `income_imputable_through_period`,
   `income_pending_after_period` y los dos campos de caja), y las magnitudes derivadas
   intermedias no necesitan nombre propio ni superficie de prueba: si un consumidor las necesita,
   se recongela el bloque. No es una omisión del Coder: añadir un `internal` cambia el `sha256`
   congelado.

## 4. Invariantes (el Oracle las usa como aserciones)

- **I1.** `Σ income_imputable_to_period` sobre `Y* ∪ {alteration_year}` `= total_income`, al céntimo,
  en los dos estados con importe. En el estado de art. 14.1.c el año de la alteración entra aunque no
  tenga vencimiento.
- **I2.** Sin reparto (`IncomeImputedAtAlterationYear`): solo el año de la alteración es distinto de
  `$0`, y vale `total_income` exacto.
- **I3.** `income_imputable_to_period` tiene el signo de `total_income` o es cero, y
  `|income_imputable_to_period| <= |total_income|` en **todos** los años, incluido el último. El r1 no
  cumplía esto con renta 0,02 € y cuatro plazos iguales (§5.4).
- **I4.** Si `exigible_hasta(fin(y)) = exigible_hasta(fin(y − 1))` (año sin vencimiento, o con un
  vencimiento de importe `$0`), entonces `income_imputable_to_period(y) = $0` exacto.
- **I5.** `|income_imputable_to_period(y) − total_income * (exigible(fin y) − exigible(fin(y−1))) /
  total_price| <= $0.01`: el error de una sola conversión a `money` no pasa de un céntimo por año.
- **I6.** `income_pending_after_period` es la resta exacta y su valor absoluto no crece con el año;
  en `ultimo` (y en los posteriores) vale exactamente `$0`.
- **I7.** La caja no mueve la renta: dos entradas idénticas en todo salvo `collections` (y
  `cash_calendar`) producen los mismos tres importes de §5.5.
- **I8.** En los estados sin importe, `amounts = Absent`; en los dos estados con importe,
  `amounts = Present`. Ningún estado intermedio.

## 5. El punto que bloqueaba el r1, y su corrección

### 5.1 Exigibilidad, no caja

El precepto dice «a medida que **se hagan exigibles** los cobros correspondientes». El r1 usaba «cobros»
y no distinguía las tres cosas que la revisión separa: **vencimiento** (cuándo el plazo es exigible),
**caja** (cuándo se cobra de verdad) y **anticipo** (caja antes del vencimiento). Aquí el vencimiento es
`due_date` y es lo único que reparte; la caja es el par `collections`/`cash_calendar` y solo se publica.

### 5.2 El impago no desplaza la renta

Un plazo vencido e impagado sigue imputándose a su año: el artículo no autoriza a esperar al cobro, y el
supuesto de impago con derecho pendiente de resolución judicial tiene su propia regla (art. 14.2.a, en
`TemporalImputation`), que este *scope* no sustituye. Por eso `cash_gap_through_period` puede ser
positivo sin que cambie ni un céntimo de `income_imputable_to_period`.

### 5.3 El anticipo tampoco

Cobrar antes del vencimiento no adelanta la renta: la caja por delante del vencimiento se publica como
`cash_gap_through_period` negativo y el reparto sigue midiéndose por `due_date`.

### 5.4 Redondeo acumulado por año, y por qué el residuo al último plazo no vale

El r1 repartía cada año con su propia división y daba el residuo al último plazo. Contraejemplo legal
(el de la revisión): renta `$0.02`, precio `$0.04` en cuatro plazos iguales de `$0.01` con vencimientos
en cuatro años consecutivos. Con reparto por plazo y residuo al último:

| año | cuota exacta | r1 (por plazo) | r2 (acumulado) |
| :--- | ---: | ---: | ---: |
| 1 | 0,005 | 0,01 | 0,01 |
| 2 | 0,005 | 0,01 | 0,00 |
| 3 | 0,005 | 0,01 | 0,01 |
| 4 | 0,005 | **−0,01** | 0,00 |
| Σ | 0,02 | 0,02 | 0,02 |

El r1 conservaba la suma y rompía el signo y el tope (I3) y la monotonía de la renta pendiente (I6). El
r2 no necesita regla especial: `acumulado` es no decreciente porque la cuota exigible lo es, y la
diferencia de acumulados de dos años consecutivos nunca es negativa con renta positiva ni cambia de
signo con pérdida. Es el mismo telescopaje que el repositorio ya usa en `LisDeferredPriceOperation`
(ADR 038 §10.3) y la misma convención de una sola conversión a `money` de ADR 003 §3.d.

### 5.5 Año sin vencimiento, año con vencimiento cero y último vencimiento exactamente a un año

- **Año sin vencimiento** (hueco intermedio): `exigible_hasta` no cambia y la diferencia es `$0` exacto.
- **Vencimiento de importe `$0`**: no aporta cuota exigible; el año en que cae imputa `$0` exacto. La
  condición de plazo, en cambio, **sí** se mide con ese vencimiento, porque el precepto habla del
  «vencimiento del último plazo» y no de su importe.
- **Último plazo a un año exacto de la entrega**: `TemporalImputation` publica `false` (la comparación
  es estricta) y el estado es `IncomeImputedAtAlterationYear`; a un año y un día, `true` y reparto.

## 6. Clases de frontera congeladas

| clase | descripción | desenlace esperado |
| :--- | :--- | :--- |
| `E1` | último plazo exactamente a un año de la entrega (la opción no se consulta) | `IncomeImputedAtAlterationYear` |
| `E2` | último plazo a un año y un día | `DeferredAllocationComputed` |
| `E3` | residuo de un céntimo entre dos años | el acumulado; el último año cierra con la diferencia exacta |
| `E4` | renta total `$0.00` | reparto de ceros, estado `DeferredAllocationComputed` |
| `E5` | renta total negativa (pérdida) | reparto con signo, I3 en valor absoluto |
| `E6` | un solo plazo (contado) | `IncomeImputedAtAlterationYear` |
| `E7` | año intermedio sin vencimiento | `$0` exacto ese año |
| `E8` | `Σ plazos <> total_price` | `TotalPriceMismatch`, sin importes |
| `E9` | medio céntimo exacto | redondeo al alza por operación `money` (alejándose de cero) |
| `E10` | renta `$0.02`, precio `$0.04`, cuatro plazos iguales | 0,01 / 0,00 / 0,01 / 0,00 (el contraejemplo del §5.4) |
| `E11` | entrega en el año de la alteración sin ningún vencimiento ese año | con opción, `$0` ese año; sin opción, `total_income` |
| `E12` | último vencimiento con importe `$0` | imputa `$0` exacto y cierra la suma |
| `E13` | opción desconocida | `ElectionNotAccredited`, sin importes |
| `E14` | precio no positivo | `PriceNotPositive` |
| `E15` | lista de plazos vacía | `NoInstalment` |
| `E16` | importe de plazo negativo | `InstalmentAmountNegative` |
| `E17` | vencimiento anterior a la entrega | `DeliveryNotCoherent` |
| `E18` | vencimientos desordenados | `CalendarNotOrdered` |
| `E19` | hechos de `TemporalImputation` incoherentes (condición o año) | `TemporalImputationFactsIncoherent` |
| `E20` | caja distinta de la exigibilidad (impago y anticipo) | importes idénticos a la misma entrada sin caja (I7) |
| `E21` | renta ausente (`Absent`) | `IncomeNotDetermined`, sin importes |
| `E22` | efectos cambiarios transmitidos antes del vencimiento | `BillsOfExchangeRuleNotModeled` |
| `E23` | contraprestación en renta vitalicia o temporal | `LifeAnnuityConsiderationNotModeled` |
| `E24` | pérdida de residencia antes de imputar todo | `ResidencyChangeNotModeled` |

## 7. Historial: los 13 casos ciegos del r1 se conservan

El r1 (`docs/vertical/oracle_art14_2_d_cases_r1.json` y `docs/vertical/ORACLE_ART14_2_D_R1.md`) tenía
13 casos calculados a mano: reparto exacto, tres plazos, residuo de un céntimo, medio céntimo al alza,
opción descartada, las dos fronteras del año, renta cero, pérdida, cobro cero intermedio, contado y
precondición violada. **Se copian verbatim** a este árbol como historial y no se editan. No todos
sobreviven al contrato r2: `alteration_year` deja de ser una entrada propia, la opción pasa a
enumeración de tres constructores, el residuo al último plazo desaparece y la renta pasa a `optional`.
Por eso el r2 tiene su propio Oracle ciego, calculado de nuevo desde este ADR y desde el BOE, sin leer
ni el código del Coder ni los 13 esperados anteriores como plantilla de resultados. Los 13 quedan como
prueba de que ningún esperado se cambió «por conveniencia».

## 8. Lo que este ADR **no** decide

- **No** decide si la operación es a plazo: eso es `TemporalImputation` (y aquí solo se comprueba la
  coherencia de lo que publicó).
- **No** decide el importe de la renta: eso es `Capital_gains_rules` (art. 37.1.b) o el *scope* de la
  renta de que se trate.
- **No** aplica la normativa de 2027 ni posteriores: el reparto puede expresarse en años futuros porque
  es aritmética sobre hechos, pero la **cuota** de esos años exige su redacción fijada en `sources/` y
  su escala auditada. Un año no modelado no se publica como liquidación.
- **No** modela el art. 14.2.b) (autoliquidación complementaria) ni el 14.4 (fallecimiento).

## 9. Supuestos especiales excluidos de forma expresa

Tres supuestos del propio art. 14 quedan **fuera** y se nombran con su estado, sin fallback a la regla
general y sin importe:

Los dos primeros son párrafos del art. 14.2.d y, por el mismo razonamiento que en §3.3, **solo se
nombran cuando la operación es a plazo** (`temporal_imputation_deferral_exceeds_one_year = true`): sin
plazo superior al año el art. 14.2.d no llega a aplicarse y no hay tratamiento especial que excluir. El
tercero es del art. 14.3 y no depende de esa condición.

1. **Efectos cambiarios (art. 14.2.d, párrafo segundo).** Si el pago se instrumentó con efectos
   cambiarios transmitidos en firme antes del vencimiento, la renta se imputa al período de la
   transmisión, no a los vencimientos. Este *scope* no recibe la fecha de transmisión de los efectos ni
   su importe: con el hecho declarado, `BillsOfExchangeRuleNotModeled`.
2. **Rentas vitalicias o temporales (art. 14.2.d, párrafo tercero).** «En ningún caso tendrán este
   tratamiento»: con el hecho declarado, `LifeAnnuityConsiderationNotModeled`.
3. **Pérdida de residencia (art. 14.3).** La integración de todas las rentas pendientes en el último
   período exige el reglamento y el hecho del cambio de residencia: con el hecho declarado,
   `ResidencyChangeNotModeled`. `income_pending_after_period` es la magnitud que ese artículo
   necesitará, pero no se aplica aquí.

## 10. Consecuencias y trabajo que abre

1. **Coder:** crear el módulo con esta `catala-metadata` **sin cambios**, registrarlo en el target
   `lirpf_2026`, añadir su fila en `docs/COVERAGE.md`, regenerar `docs/SYMBOLS_INDEX.md` y sus tests de
   frontera en `src/lirpf/tests/`. Cualquier desviación del contrato exige recongelar este ADR.
2. **Oracle ciego, en worktree separado:** calcula sus casos a mano desde este ADR y el BOE y los
   escribe en `src/lirpf/tests/test_deferred_price_allocation_oracle.catala_en.md` y
   `docs/vertical/ORACLE_ART14_2_D_R2.md`, sin leer el módulo del Coder.
3. **Consumidor:** `engine/vertical_share_transfer.py` sustituye las filas `unavailable` del escenario
   aplazado por las que produzca el *scope*, y retira el bloqueo `G-04` de ese camino. El motor Python
   sigue sin contener ninguna regla fiscal: solo ordena entradas y lee salidas.
4. **Glosario:** `docs/glossary_proposals/ART-14-2-D.md` con los términos nuevos.

## 11. Alternativas descartadas

- **Prorratear en el motor Python.** Prohibido por AGENTS.md §1 y por el propio hueco: es la regla, no
  un cálculo de presentación.
- **Reparto por plazo con residuo al último año (r1).** Lo rechaza el contraejemplo de §5.4: importe
  negativo con un caso legal y pérdida de I3/I6.
- **Ampliar `TemporalImputation`.** Rompe un contrato auditado y su salida (condición y fecha) para colar
  un importe.
- **Repartir a partes iguales por número de plazos.** El precepto reparte por exigibilidad; con cobros
  desiguales da cifras distintas.
- **Tomar la caja como hecho de la imputación.** Es el error que la revisión bloqueó: confunde exigible,
  cobrado e impagado.
- **Un `boolean` para la opción.** No distingue «no consta» de «no se ejerce», y la revisión exige que la
  ausencia de un hecho acreditado no se lea como una rama.
