# Venta de participaciones no cotizadas por persona física: contado frente a aplazado

Ejecución real de dos escenarios de **la misma operación**: mismo paquete de participaciones (valor
nominal, coste y fecha de adquisición, fecha de transmisión), mismo precio total y mismo comprador
acreditado. Solo cambia el calendario de **vencimientos**. El motor es
`engine/vertical_share_transfer.py`; la renta de cada ejercicio la publica el *scope* del art. 14.2.d
congelado en el ADR 060, no una fórmula de este repositorio. Los hechos son sintéticos y genéricos, y
el resultado **no es asesoramiento ni una recomendación**.

## 1. Qué se ejecuta (y con qué evidencia)

| concepto | módulo · *scope* · salida | estado |
| :--- | :--- | :--- |
| ganancia patrimonial con el mínimo del art. 37.1.b) | `Capital_gains_rules.CapitalGainOrLoss.capital_gain_or_loss` | `auditado` |
| condición del art. 14.2.d) (pagos sucesivos > 1 año) | `Exemptions_and_accrual.TemporalImputation.installment_price_deferral_exceeds_one_year` | `auditado` |
| año de la alteración patrimonial | `Exemptions_and_accrual.TemporalImputation.imputed_tax_year` | `auditado` |
| **reparto de la renta por exigibilidad** | `Deferred_price_allocation.DeferredPriceIncomeAllocation.outcome.amounts.income_imputable_to_period` | `en_curso` (ADR 060) |
| cadena estatal y gallega del ejercicio, y baseline sin la operación | `State_gross_tax`, `State_deductions`, `Galicia_tax_liability`, `Filing_obligation_and_modelo100` | `auditado` |
| adquisición de participaciones propias por la emisora (SL) | `Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition.acquisition_permitted` | `auditado` |

Cada importe `determined` lleva módulo, *scope*, salida, estado de `docs/COVERAGE.md`, `sha256` del
`.catala_en.md` y *commit*: es un *scope* ejecutado, no un módulo validado. Ninguna evidencia dice
`validado_aeat`. El único módulo en `en_curso` es el del reparto: tiene Coder (58 tests) y Oracle ciego
(72 tests, 44 casos) ejecutados en ramas separadas y en los cuatro backends, y **no** tiene Auditor.

## 2. Tabla ejecutada por año y actor

Hechos del caso: 2.000 de 10.000 participaciones, nominal 10,00 por participación (20.000,00 en
total), adquisición 2019-05-02 por 60.000,00 más 1.000,00 de gastos, transmisión y entrega
2026-06-30 por 200.000,00, patrimonio neto prorrateado 150.000,00 (por debajo del precio, así que el
valor de transmisión del art. 37.1.b es el precio y la ganancia resulta
200.000,00 − 61.000,00 = **139.000,00**), y una renta del ahorro declarada de 12.000,00 que hace que la
baseline sin operación no sea cero.

Calendarios (vencimientos, no cobros; la caja va aparte y acreditada):

- **contado**: 200.000,00 exigibles el 2026-06-30, cobrados el mismo día.
- **aplazado**: 100.000,00 exigibles el 2026-06-30 (cobrados) y 100.000,00 exigibles el 2027-12-31, de
  los que se cobran **80.000,00**: hay un **impago de 20.000,00** que no mueve la renta.

### 2.1 Vendedor, por ejercicio

| escenario | año | renta imputada (art. 14.2.d) | base del ahorro | cuota estatal | cuota gallega | cuota total | baseline sin operación | cuota marginal |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| contado | 2026 | 139.000,00 | 151.000,00 | 16.277,75 | 16.255,04 | **32.532,79** | 1.322,79 | 31.210,00 |
| aplazado | 2026 | 69.500,00 | 81.500,00 | 8.285,25 | 8.262,54 | **16.547,79** | 1.322,79 | 15.225,00 |
| aplazado | 2027 | 69.500,00 | — | `unavailable` | `unavailable` | `unavailable` | — | `unavailable` |
| aplazado (proyección 2027) | 2027 | 69.500,00 | — | 8.285,25 | 8.262,54 | 16.547,79 | — | 15.225,00 |

La fila de 2027 es el punto delicado y va partida en dos: la **renta** de 2027 sí está ejecutada (la
publica el *scope* del reparto, 69.500,00) y su **cuota** está `unavailable` con `NORMATIVA-2027`,
porque `sources/` y el paquete `lirpf_2026` solo tienen la redacción de 2026. La última fila es el
**escenario de proyección**, expresamente etiquetado (`proyeccion_legislacion_2026_congelada`), que
aplica la redacción y las escalas de 2026 al ejercicio 2027: no es una liquidación futura válida y no
se ordena. Coincide al céntimo con 2026 porque la renta imputada y la ley aplicada son las mismas; no
es una predicción de la cuota de 2027.

Caja y exigibilidad, ejecutadas y separadas:

| escenario | año | precio exigible | caja cobrada | diferencia (impago + / anticipo −) |
| :--- | ---: | ---: | ---: | ---: |
| contado | 2026 | 200.000,00 | 200.000,00 | 0,00 |
| aplazado | 2026 | 100.000,00 | 100.000,00 | 0,00 |
| aplazado | 2027 | 100.000,00 | 80.000,00 | **+20.000,00** (impago) |

### 2.2 Comprador

| escenario | año | precio exigible | caja pagada | caja de salida total | coste fiscal del activo | gasto deducible del precio | cuota del IS |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- | :--- |
| contado | 2026 | 200.000,00 | 200.000,00 | — | — | — | — |
| aplazado | 2026 | 100.000,00 | 100.000,00 | — | — | — | — |
| aplazado | 2027 | 100.000,00 | 80.000,00 | — | — | — | — |

Con comprador persona física no hay cadena del IS. Cuando el comprador es sociedad (caso
`synthetic_third_party_company_case`), el módulo publica la caja de salida como hecho y deja
`coste_fiscal_del_activo`, `gasto_deducible_del_precio` y `cuota_sociedades` en `unavailable` con
`G-01` y `W4-IS-07`: el precio de adquisición de un activo **no** es un gasto del ejercicio.

### 2.3 Tabla completa generada por el motor

La tabla anterior se reproduce con `Comparison.render()`, que emite una fila por escenario, actor,
año y concepto con su estado y su motivo. Extracto de la ejecución (las filas `determined` llevan
importe; las demás, motivo):

```
# vendedor_a → comprador_b, ejercicio 2026

Valor nominal de lo transmitido: 20000.00 (no es el precio ni el valor temporal de nada)

| escenario | actor | año | concepto | estado | importe | motivo |
| :--- | :--- | ---: | :--- | :--- | ---: | :--- |
| contado | vendedor_a | 2026 | ganancia_patrimonial | determined | 139000.00 |  |
| contado | vendedor_a | 2026 | irpf_total | determined | 32532.79 |  |
| contado | vendedor_a | 2026 | irpf_sin_operacion | determined | 1322.79 |  |
| contado | vendedor_a | 2026 | irpf_marginal_total | determined | 31210.00 |  |
| contado | vendedor_a | 2026 | neto_operacion | determined | 168790.00 |  |
| contado | vendedor_a | 2026 | iva | unavailable |  | la calificación de la entrega de participaciones a efectos del IVA no está modelada: no se publica un cero que nadie ha acreditado |
| aplazado | vendedor_a | 2026 | ganancia_patrimonial | determined | 69500.00 |  |
| aplazado | vendedor_a | 2026 | irpf_total | determined | 16547.79 |  |
| aplazado | vendedor_a | 2026 | irpf_marginal_total | determined | 15225.00 |  |
| aplazado | vendedor_a | 2026 | neto_operacion | determined | 84775.00 |  |
| aplazado | vendedor_a | 2027 | ganancia_patrimonial | determined | 69500.00 |  |
| aplazado | vendedor_a | 2027 | irpf_total | unavailable |  | 2027: la redacción fijada en sources/ y el paquete lirpf_2026 son de 2026; … |
| aplazado | vendedor_a | 2027 | caja_cobrada | determined | 80000.00 |  |
| aplazado | vendedor_a | 2027 | diferencia_exigible_cobrado | determined | 20000.00 |  |

## Escenario de proyección (no es una liquidación futura válida)

| proyeccion_legislacion_2026_congelada-2027 | vendedor_a | 2027 | ganancia_patrimonial | determined | 69500.00 |  |
| proyeccion_legislacion_2026_congelada-2027 | vendedor_a | 2027 | irpf_total | determined | 16547.79 |  |
```

Invariantes que el motor contrasta en esta ejecución (`Comparison.invariants` y las de cada
escenario):

- `mismo precio total en los dos calendarios`.
- `art. 14.2.d) e I1: la renta imputada a los años del calendario más el año de la alteración suma la
  renta total (139000.00)` — en los dos escenarios.
- `art. 37.1.b): la renta de la operación la publica Capital_gains_rules (139000.00)`.
- `los ejercicios no modelados no se publican como liquidación: la proyección va etiquetada
  (proyeccion_legislacion_2026_congelada) y no se ordena`.

## 3. El reparto por exigibilidad del art. 14.2.d (lo que ya no es un hueco)

`TemporalImputation` sigue publicando **solo** condición y fecha: `imputed_tax_year` con la opción
ejercida devuelve 2026, el año de la alteración del art. 14.1.c, y usarlo como cifra imputaría todo el
precio al ejercicio de la venta. El importe de cada ejercicio lo publica ahora
`DeferredPriceIncomeAllocation` (ADR 060), y este motor solo pasa hechos y lee su estado:

- **Exigibilidad, no caja.** Reparte `due_date`; `collections` se publica aparte y nunca entra en el
  cálculo. El impago de 20.000,00 de 2027 no mueve el reparto.
- **Redondeo acumulado.** `renta(y) = acumulado(31-12-y) − acumulado(31-12-(y−1))`, con un solo
  producto `money × decimal` por acumulado; el último año cierra por telescopaje y la suma es la renta
  total al céntimo. El r1 daba `−0,01` en el último año con renta `0,02` en cuatro plazos iguales.
- **Estado discriminado y bloque opcional.** Los quince estados del *scope* (`DeferredAllocationComputed`,
  `IncomeImputedAtAlterationYear`, `IncomeNotDetermined`, `ElectionNotAccredited`, las siete guardas
  del calendario, `TemporalImputationFactsIncoherent` y las tres exclusiones del art. 14) publican
  `amounts = Absent` cuando no hay cifra: ni aserciones en lugar de estado ni ceros de relleno.
- **La opción no se presume.** `ElectionNotAccredited` solo bloquea cuando la operación es a plazo; sin
  plazo superior al año manda el art. 14.1.c con independencia de la opción.
- **Nada de Python para la regla.** Ni `139.000,00 / 2` ni ningún otro reparto aparece como importe en
  el motor: la cifra viene de la ejecución del *scope*.

El hueco `G-04` de `engine/vertical_gaps.py` queda actualizado: apunta al módulo nuevo, su estado es
`en_curso` (Coder y Oracle ciego ejecutados, **sin Auditor**) y su desbloqueo es la auditoría.

## 4. Los años que no están modelados no se calculan

`lirpf_2026` y `sources/` solo tienen la redacción de 2026. Por eso:

- el calendario de 2027 (100.000,00 con vencimiento 2027-12-31) se publica como **hecho declarado**;
- la **renta** imputada a 2027 sí se publica (es aritmética sobre hechos: renta de la operación ×
  cuota exigible, con el reparto congelado);
- su **cuota** se publica `unavailable` con `NORMATIVA-2027` y su motivo: no se aplica la escala de 2026
  como si estuviera certificada para 2027;
- se ofrece además un **escenario de proyección** etiquetado (`proyeccion_legislacion_2026_congelada`),
  con la ley de 2026 congelada, que no es una liquidación futura válida ni una recomendación y que no
  cuenta como resultado completo (`Scenario.complete` es `False` en una proyección);
- una transmisión con fecha de 2027 se bloquea entera, sin ejecutar la cadena.

## 5. Comprador sociedad: coste del activo, no gasto deducible

- `precio_exigible` y `caja_pagada`: la obligación y el desembolso, separados y como hechos (si la caja
  no consta acreditada, `unavailable`, no un cero);
- `caja_salida`: el desembolso total del calendario, como hecho;
- `coste_fiscal_del_activo`, `gasto_deducible_del_precio` y `cuota_sociedades`: `unavailable` con `G-01`
  y `W4-IS-07`, porque `Lis_taxable_base` sigue `pendiente`;
- `autocartera_lsc`: si el comprador **no** es la emisora, `not_applicable`; si **es** la emisora y
  declara los hechos del art. 140 LSC, se ejecuta `LscLimitedLiabilityOwnSharesAcquisition` y se
  publica `permitida`. Una autocartera **nula** (art. 140.2 LSC) o **indeterminada** (faltan los hechos
  del art. 140, o la forma es anónima sin los datos del art. 146.1.b) **bloquea la admisibilidad**: no
  es un hallazgo menor, es que no hay operación que ordenar.

## 6. Lo que no se afirma

- **IVA**: la calificación de la entrega de participaciones (LIVA art. 20.1.18) no está modelada; el
  término es `unavailable` con `IVA-20.1.18`, nunca un cero.
- **Cotizaciones**: sin relación laboral ni actividad económica el término es `not_applicable` con el
  hecho que lo sostiene; si los hechos trajeran renta del trabajo, pasa a `unavailable` (`G-05`).
- **Donación y remuneración simulada**: el módulo rechaza la operación (`Inadmissible`) si los hechos
  declaran donación o trabajo pagado con etiqueta de venta (LGT arts. 13, 15 y 16), si el comprador no
  consta acreditado, si el calendario no suma el precio, si un vencimiento es negativo o anterior a la
  entrega, si los vencimientos no están ordenados o si el precio no es positivo.
- **Equivalencia de liquidez**: el nominal coincide y el precio total también, pero el valor temporal no
  se equipara: el término es `unavailable` con `TIPO-DESCUENTO`. La **comparabilidad** (misma operación,
  mismo comprador) se publica aparte y sí se afirma.
- **Efectos cambiarios, rentas vitalicias y pérdida de residencia**: se declaran como hechos y el
  *scope* los nombra con su estado (`BillsOfExchangeRuleNotModeled`, `LifeAnnuityConsiderationNotModeled`
  y `ResidencyChangeNotModeled`, este último sin depender del plazo). No se simulan.

## 7. Puertas y orden

`Comparison.gates` publica `aeat_gate: "intacta"`, `validado_aeat: false`, `declara_aeat: false`,
`recommendation: false` y `coverage_claimed: false`.

El orden de escenarios (`Comparison.ordering`) es `False` mientras quede un importe ausente: un
resultado incompleto no se presenta como el menor ni como el mejor. Los resultados parciales se
publican igualmente, por actor y por año, cada uno con su estado y su motivo.

## 8. Cómo reproducirlo

```sh
env -u LD_LIBRARY_PATH nix develop --command scripts/clerk_slot.sh \
  python3 -m pytest tests/engine/test_vertical_share_transfer.py -q
env -u LD_LIBRARY_PATH nix develop --command scripts/clerk_slot.sh clerk test lirpf_2026 --backend interpret
env -u LD_LIBRARY_PATH nix develop --command scripts/clerk_slot.sh python3 scripts/check_repo.py
```

La ejecución de Catala necesita `_target/python` (`scripts/clerk_slot.sh clerk build`). Sin él, las
pruebas del motor se saltan y el resto del checkout sigue pasando.

## 9. Lo que sigue pendiente (y no se maquilla)

1. El **Auditor ciego** del módulo del reparto: hasta que exista, la fila de `docs/COVERAGE.md` es
   `en_curso` y la cuota de cada ejercicio se publica con el estado del *scope*, no como cuota
   auditada.
2. La base y la cuota del IS del comprador (`G-01`, `W4-IS-07`) y la valoración del activo adquirido.
3. La calificación en el IVA de la entrega de participaciones (`IVA-20.1.18`).
4. Los ejercicios posteriores a 2026, que necesitan su propia redacción fijada en `sources/`: hoy solo
   hay proyección etiquetada.
