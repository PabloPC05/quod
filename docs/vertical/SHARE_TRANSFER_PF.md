# Venta de participaciones no cotizadas por persona física: contado frente a aplazado

Ejecución real de dos escenarios de **la misma operación**: mismo paquete de participaciones (valor
nominal, coste y fecha de adquisición, fecha de transmisión), mismo precio total y mismo comprador
acreditado. Solo cambia el calendario de cobro. El motor es `engine/vertical_share_transfer.py`; los
hechos son sintéticos y genéricos, y el resultado **no es asesoramiento ni una recomendación**.

## 1. Qué se ejecuta (y con qué evidencia)

| concepto | módulo · *scope* · salida | estado |
| :--- | :--- | :--- |
| ganancia patrimonial con el mínimo del art. 37.1.b) | `Capital_gains_rules.CapitalGainOrLoss.capital_gain_or_loss` | `auditado` |
| condición del art. 14.2.d) (pagos sucesivos > 1 año) | `Exemptions_and_accrual.TemporalImputation.installment_price_deferral_exceeds_one_year` | `auditado` |
| año de la alteración patrimonial | `Exemptions_and_accrual.TemporalImputation.imputed_tax_year` | `auditado` |
| cadena estatal y gallega del ejercicio, y baseline sin la operación | `State_gross_tax`, `State_deductions`, `Galicia_tax_liability`, `Filing_obligation_and_modelo100` | `auditado` |
| adquisición de participaciones propias por la emisora (SL) | `Lsc_own_shares.LscLimitedLiabilityOwnSharesAcquisition.acquisition_permitted` | `auditado` |

Cada importe `determined` lleva módulo, *scope*, salida, estado de `docs/COVERAGE.md`, `sha256` del
`.catala_en.md` y *commit*: es un *scope* ejecutado, no un módulo validado. Ninguna evidencia dice
`validado_aeat`.

## 2. Tabla de años por actor

Hechos del caso: 2.000 de 10.000 participaciones, nominal 10,00 por participación (20.000,00 en
total), adquisición 2019-05-02 por 60.000,00 más 1.000,00 de gastos, transmisión 2026-06-30 por
200.000,00, patrimonio neto prorrateado 150.000,00 (por debajo del precio, así que el valor de
transmisión del art. 37.1.b) es el precio y la ganancia resulta 200.000,00 − 61.000,00 = 139.000,00),
y una renta del ahorro declarada de 12.000,00 que hace que la baseline sin operación no sea cero.

### Tabla ejecutada por año y actor

Valor nominal de lo transmitido: 20000.00 (no es el precio ni el valor temporal de nada)

| escenario | actor | año | concepto | estado | importe | motivo |
| :--- | :--- | ---: | :--- | :--- | ---: | :--- |
| contado | comprador_b | 2026 | precio_pagado | determined | 200000.00 |  |
| contado | vendedor_a | 2026 | base_ahorro | determined | 151000.00 |  |
| contado | vendedor_a | 2026 | cotizaciones_ss | not_applicable |  | los hechos no contienen trabajo ni actividad: no hay renta que cotice. Si la hubiera, el término se publicaría bloqueado, no a cero |
| contado | vendedor_a | 2026 | ganancia_patrimonial | determined | 139000.00 |  |
| contado | vendedor_a | 2026 | irpf_autonomico | determined | 16255.04 |  |
| contado | vendedor_a | 2026 | irpf_estatal | determined | 16277.75 |  |
| contado | vendedor_a | 2026 | irpf_marginal_autonomico | determined | 15605.00 |  |
| contado | vendedor_a | 2026 | irpf_marginal_estatal | determined | 15605.00 |  |
| contado | vendedor_a | 2026 | irpf_marginal_total | determined | 31210.00 |  |
| contado | vendedor_a | 2026 | irpf_sin_operacion | determined | 1322.79 |  |
| contado | vendedor_a | 2026 | irpf_total | determined | 32532.79 |  |
| contado | vendedor_a | 2026 | iva | unavailable |  | la calificación de la entrega de participaciones a efectos del IVA no está modelada: no se publica un cero que nadie ha acreditado |
| contado | vendedor_a | 2026 | neto_operacion | determined | 168790.00 |  |
| contado | vendedor_a | 2026 | precio_cobrado | determined | 200000.00 |  |
| contado | comprador_b | 2026 | comprador_acreditado | determined | acreditado |  |
| contado | comprador_b | 2026 | autocartera_lsc | not_applicable |  | el comprador no es la entidad emisora: es una adquisición por tercero y no entra en los arts. 140 y 146 LSC |
| aplazado | comprador_b | 2026 | precio_pagado | determined | 100000.00 |  |
| aplazado | vendedor_a | 2026 | cotizaciones_ss | not_applicable |  | los hechos no contienen trabajo ni actividad: no hay renta que cotice. Si la hubiera, el término se publicaría bloqueado, no a cero |
| aplazado | vendedor_a | 2026 | ganancia_patrimonial | unavailable |  | art. 14.2.d) LIRPF ejercida: el reparto por cobros no tiene *scope* que publique el importe de cada período; TemporalImputation solo entrega la condición y la fecha de la alteración, y prorratear aquí fabricaría la cifra del año |
| aplazado | vendedor_a | 2026 | irpf_autonomico | unavailable |  | art. 14.2.d) LIRPF ejercida: el reparto por cobros no tiene *scope* que publique el importe de cada período; TemporalImputation solo entrega la condición y la fecha de la alteración, y prorratear aquí fabricaría la cifra del año |
| aplazado | vendedor_a | 2026 | irpf_estatal | unavailable |  | art. 14.2.d) LIRPF ejercida: el reparto por cobros no tiene *scope* que publique el importe de cada período; TemporalImputation solo entrega la condición y la fecha de la alteración, y prorratear aquí fabricaría la cifra del año |
| aplazado | vendedor_a | 2026 | irpf_total | unavailable |  | art. 14.2.d) LIRPF ejercida: el reparto por cobros no tiene *scope* que publique el importe de cada período; TemporalImputation solo entrega la condición y la fecha de la alteración, y prorratear aquí fabricaría la cifra del año |
| aplazado | vendedor_a | 2026 | iva | unavailable |  | la calificación de la entrega de participaciones a efectos del IVA no está modelada: no se publica un cero que nadie ha acreditado |
| aplazado | vendedor_a | 2026 | neto_operacion | unavailable |  | art. 14.2.d) LIRPF ejercida: el reparto por cobros no tiene *scope* que publique el importe de cada período; TemporalImputation solo entrega la condición y la fecha de la alteración, y prorratear aquí fabricaría la cifra del año |
| aplazado | vendedor_a | 2026 | precio_cobrado | determined | 100000.00 |  |
| aplazado | comprador_b | 2027 | precio_pagado | determined | 100000.00 |  |
| aplazado | vendedor_a | 2027 | ganancia_patrimonial | unavailable |  | art. 14.2.d) LIRPF ejercida: el reparto por cobros no tiene *scope* que publique el importe de cada período; TemporalImputation solo entrega la condición y la fecha de la alteración, y prorratear aquí fabricaría la cifra del año. 2027: la redacción fijada en sources/ y el paquete lirpf_2026 son de 2026; no se aplica la normativa de 2026 como certificada a un ejercicio que no está modelado, así que su cuota no se publica (ni como proyección congelada) |
| aplazado | vendedor_a | 2027 | irpf_autonomico | unavailable |  | art. 14.2.d) LIRPF ejercida: el reparto por cobros no tiene *scope* que publique el importe de cada período; TemporalImputation solo entrega la condición y la fecha de la alteración, y prorratear aquí fabricaría la cifra del año. 2027: la redacción fijada en sources/ y el paquete lirpf_2026 son de 2026; no se aplica la normativa de 2026 como certificada a un ejercicio que no está modelado, así que su cuota no se publica (ni como proyección congelada) |
| aplazado | vendedor_a | 2027 | irpf_estatal | unavailable |  | art. 14.2.d) LIRPF ejercida: el reparto por cobros no tiene *scope* que publique el importe de cada período; TemporalImputation solo entrega la condición y la fecha de la alteración, y prorratear aquí fabricaría la cifra del año. 2027: la redacción fijada en sources/ y el paquete lirpf_2026 son de 2026; no se aplica la normativa de 2026 como certificada a un ejercicio que no está modelado, así que su cuota no se publica (ni como proyección congelada) |
| aplazado | vendedor_a | 2027 | irpf_total | unavailable |  | art. 14.2.d) LIRPF ejercida: el reparto por cobros no tiene *scope* que publique el importe de cada período; TemporalImputation solo entrega la condición y la fecha de la alteración, y prorratear aquí fabricaría la cifra del año. 2027: la redacción fijada en sources/ y el paquete lirpf_2026 son de 2026; no se aplica la normativa de 2026 como certificada a un ejercicio que no está modelado, así que su cuota no se publica (ni como proyección congelada) |
| aplazado | vendedor_a | 2027 | neto_operacion | unavailable |  | art. 14.2.d) LIRPF ejercida: el reparto por cobros no tiene *scope* que publique el importe de cada período; TemporalImputation solo entrega la condición y la fecha de la alteración, y prorratear aquí fabricaría la cifra del año. 2027: la redacción fijada en sources/ y el paquete lirpf_2026 son de 2026; no se aplica la normativa de 2026 como certificada a un ejercicio que no está modelado, así que su cuota no se publica (ni como proyección congelada) |
| aplazado | vendedor_a | 2027 | precio_cobrado | determined | 100000.00 |  |
| aplazado | comprador_b | 2026 | comprador_acreditado | determined | acreditado |  |
| aplazado | comprador_b | 2026 | autocartera_lsc | not_applicable |  | el comprador no es la entidad emisora: es una adquisición por tercero y no entra en los arts. 140 y 146 LSC |

Comparable: True (misma operación (participaciones, nominal, coste, fechas) y mismo comprador acreditado: solo cambia el calendario de cobro, así que los dos escenarios son comparables aunque no sean equivalentes en liquidez). Ordenable: False (no se ordena un resultado incompleto: contado/vendedor_a/2026/cotizaciones_ss, contado/vendedor_a/2026/iva, aplazado/vendedor_a/2026/cotizaciones_ss, aplazado/vendedor_a/2026/ganancia_patrimonial, aplazado/vendedor_a/2026/irpf_autonomico, aplazado/vendedor_a/2026/irpf_estatal …).
## 3. El reparto por años del art. 14.2.d) no existe como *scope*

`TemporalImputation` publica `period`, `imputation_date`, `imputed_tax_year`,
`imputation_within_tax_period`, `installment_price_deferral_exceeds_one_year`,
`complementary_self_assessment_required` y `pending_income_imputed_to_final_period`. Con la opción
del art. 14.2.d ejercida, `installment_price_deferral_exceeds_one_year` sale `True` y
`imputed_tax_year` sigue devolviendo **2026**, el año de la alteración patrimonial del art. 14.1.c).

Ese `2026` **no** es el reparto: usarlo como cifra imputaría todo el precio al ejercicio de la venta,
que es exactamente lo contrario de lo que la opción pide. Como ningún *scope* publica el importe
imputable a cada período, el módulo publica la ganancia y la cuota de **cada** año como `unavailable`,
con el motivo (`art. 14.2.d) LIRPF`) y lo que falta: el hueco `G-04` que ya declara
`engine/vertical_gaps.py` y el contrato mínimo `ART-14-2-D` que lo cierra. No hay prorrateo en
Python: ni `139.000,00 / 2`, ni ningún otro reparto, aparece como importe.

El contrato mínimo de ese *scope* —entradas, salidas, invariantes y casos ciegos calculados a mano
desde el texto del BOE— va en la **PR separada** (`docs/ADR/054-*` y sus casos de Oracle), porque
cablearlo aquí obligaría a tocar `clerk.toml`, `docs/COVERAGE.md` y el índice de símbolos, y esta PR
solo añade ficheros nuevos. Mientras el contrato no exista, el término se publica sin cifra y no se
suma.

## 4. Los años que no están modelados no se calculan

`lirpf_2026` y `sources/` solo tienen la redacción de 2026. Por eso:

- el calendario de 2027 (100.000,00 con vencimiento 2027-12-31) se publica como **hecho declarado**,
  porque una fecha y un importe pactados no dependen de ninguna normativa;
- la cuota de un ejercicio distinto de 2026 se publica `unavailable` con `NORMATIVA-2027` y su
  motivo: no se aplica la escala de 2026 como si estuviera certificada para 2027, y no se etiqueta
  como proyección congelada;
- una transmisión con fecha de 2027 se bloquea entera, sin ejecutar la cadena (hay prueba de ello en
  `tests/engine/test_vertical_share_transfer.py`).

## 5. Comprador sociedad: coste del activo, no gasto deducible

Si el comprador es una sociedad, el módulo publica:

- `precio_pagado` y `caja_salida`: el desembolso del calendario, como hecho;
- `coste_fiscal_del_activo`, `gasto_deducible_del_precio` y `cuota_sociedades`: `unavailable` con
  `G-01` y `W4-IS-07`, porque `Lis_taxable_base` sigue `pendiente`. El precio de adquisición de un
  activo **no** se clasifica como gasto del ejercicio: hacerlo lo computaría dos veces (en la compra
  y en la transmisión o la amortización) y ningún *scope* lo autoriza;
- `autocartera_lsc`: si el comprador **no** es la emisora, `not_applicable` (adquisición por
  tercero); si **es** la emisora y declara los hechos del art. 140 LSC, se ejecuta
  `LscLimitedLiabilityOwnSharesAcquisition` y se publica su resultado (`permitida` o `nula de pleno
  derecho`); si no constan esos hechos —o la forma es anónima y faltan los datos del art. 146.1.b)—,
  queda `unavailable` y **no se asume viabilidad**.

## 6. Lo que no se afirma

- **IVA**: la calificación de la entrega de participaciones (LIVA art. 20.1.18) no está modelada, así
  que no se publica un cero; el término es `unavailable` con `IVA-20.1.18`.
- **Cotizaciones**: con estos hechos no hay relación laboral ni actividad económica y el término sale
  `not_applicable` con el hecho que lo sostiene. Si los hechos trajeran renta del trabajo, el término
  pasa a `unavailable` (`G-05`) en vez de afirmar su ausencia.
- **Donación y remuneración simulada**: el módulo rechaza la operación (`Inadmissible`) si los hechos
  declaran donación o trabajo pagado con etiqueta de venta (LGT arts. 13, 15 y 16), y si el comprador
  no consta acreditado.
- **Equivalencia de liquidez**: el valor nominal coincide y el precio total también, pero el valor
  temporal no se equipara: cuantificar la diferencia exige un tipo de descuento que no es un hecho del
  caso. El término es `unavailable` con `TIPO-DESCUENTO`; no se fabrica ningún valor actual. La
  **comparabilidad** (misma operación, mismo comprador) se publica aparte y sí se afirma.

## 7. Puertas y orden

`Comparison.gates` publica `aeat_gate: "intacta"`, `validado_aeat: false`, `declara_aeat: false`,
`recommendation: false` y `coverage_claimed: false`. No se cruza ninguna puerta de la AEAT y no hay
recomendación de cobro.

El orden de escenarios (`Comparison.ordering`) es `False` mientras quede un importe ausente: un
resultado incompleto no se presenta como el menor ni como el mejor. Los resultados parciales se
publican igualmente, por actor y por año, cada uno con su estado y su motivo.

## 8. Cómo reproducirlo

```sh
env -u LD_LIBRARY_PATH nix develop --command scripts/clerk_slot.sh \
  python3 -m pytest tests/engine/test_vertical_share_transfer.py -q
env -u LD_LIBRARY_PATH nix develop --command scripts/clerk_slot.sh python3 scripts/check_repo.py
```

La ejecución de Catala necesita `_target/python` (`scripts/clerk_slot.sh clerk build`); sin él, las
pruebas se saltan y el resto del checkout sigue pasando.

## 9. Lo que sigue pendiente (y no se maquilla)

1. El *scope* del reparto por cobros del art. 14.2.d (hueco `G-04`, contrato `ART-14-2-D`), con su
   contrato congelado y sus casos de Oracle ciego: **PR separada**.
2. La base y la cuota del IS del comprador (`G-01`, `W4-IS-07`) y la valoración del activo adquirido.
3. La calificación en el IVA de la entrega de participaciones (`IVA-20.1.18`).
4. Los ejercicios posteriores a 2026, que necesitan su propia redacción fijada en `sources/`.
