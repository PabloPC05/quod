# Caso vertical de optimización fiscal conjunta: sociedad + socio residente en Galicia

*Plan genérico de desarrollo. No es asesoramiento jurídico ni un informe de validación: describe qué
tiene que existir en el motor para que un caso de este tipo se pueda evaluar sin inventar cifras, en
qué estado está hoy cada pieza y qué falta. Ninguna afirmación de este documento acredita exactitud
fiscal ni sustituye a la revisión de un profesional.*

## 1. Qué caso ataca este plan, en abstracto

Un perfil **sintético** con tres actores y un hecho:

1. **Sociedad** no cotizada, con un socio persona física que además trabaja para ella.
2. **Socio residente en Galicia**, con posible derecho a una **deuda remuneratoria por trabajo
   pasado** ya prestado y no pagado.
3. **Transmisión de participaciones no cotizadas** por parte de ese socio, con precio total o
   parcialmente aplazado.

El problema no es «cuánto paga el socio» sino **la carga total de los dos contribuyentes a lo largo
de los ejercicios afectados**: cuota del Impuesto sobre Sociedades de la sociedad, IRPF del socio
(estatal y autonómico gallego), ISD si hay donación, cotizaciones y, cuando proceda, recargos e
intereses. El motor solo es útil si esa comparación se hace **entre opciones que no cambian los
hechos**, o mostrando exactamente qué cambia cuando lo hacen.

No se trabaja con datos de clientes en este repositorio: los escenarios de prueba son perfiles
sintéticos con entradas explícitas, y ningún ejemplo de este documento lleva importes reales.

## 2. La admisibilidad precede al optimizador

El orden es fijo y no se puede invertir:

```
hechos probados → calificación jurídica → admisibilidad → escenarios lícitos → optimizador
```

Reglas de diseño que el motor debe hacer cumplir, no solo documentar:

- **La calificación no es una variable de optimización.** El optimizador recibe hechos ya
  calificados; no puede proponer «esto se declara como otra cosa». Un escenario que exige calificar
  de forma distinta el mismo hecho no es un escenario más barato: es otro caso con otros hechos, y
  solo entra si el hecho cambia de verdad (por ejemplo, una prestación efectivamente realizada y
  documentada, no una etiqueta).
- **Prohibido el encubrimiento.** Pagar trabajo pasado bajo la apariencia de compraventa de
  participaciones o de donación no es una palanca fiscal: es una divergencia entre el hecho y su
  calificación, con consecuencias en la LGT (arts. 13, 15 y 16: calificación, conflicto y
  simulación) y posibles infracciones. El catálogo de escenarios del motor **no incluye** esa
  opción, ni siquiera marcada como «no recomendada».
- **La omisión no es una opción.** Un escenario que solo ahorra porque deja de ingresar un tributo
  no es comparable con los demás: sale del espacio de búsqueda.
- **La regularización sí es una opción, y con nombre propio.** Cuando el hecho ya ocurrió con una
  calificación discutible, el escenario «regularizar» (con los recargos e intereses que procedan) se
  compara como cualquier otro, con su coste completo.
- **Sin términos materiales no hay orden.** Si falta un dato esencial (fecha de exigibilidad, valor
  de mercado, residencia, relación de vinculación, exclusividad del trabajo) o una pieza del cálculo
  no está implementada, el motor puede publicar la comparación **desglosada** pero no un «orden
  óptimo»: se declara el hueco como `fuera_de_alcance` o se pide el dato.

## 3. Datos mínimos que el motor exige antes de calcular

Checklist que un caso vertical debe aportar, con el motivo de cada campo. Los campos son hechos, no
estimaciones: si el asesor no los tiene, el escenario queda incompleto y así se publica.

| Bloque | Dato | Para qué |
| :--- | :--- | :--- |
| Contribuyentes | Residencia fiscal del socio en cada ejercicio (y su prueba) | Determina la normativa autonómica aplicable y el reparto IRPF estatal/autonómico |
| Contribuyentes | Ejercicio, período impositivo y fecha de devengo de cada hecho | Arts. 12 y 13 LIRPF (`TaxPeriod`), art. 27 LIS; sin fecha no hay tipo ni escala |
| Sociedad | Resultado contable, ajustes, bases imponibles negativas pendientes y su año de generación | Arts. 10, 11 y 26 LIS; el BIN caduca y su límite depende del ejercicio |
| Sociedad | Cifra de negocios del período anterior y si es entidad de nueva creación o art. 101 | Escala y tipos del art. 29 con la DT 44.ª vigente en el ejercicio |
| Sociedad + socio | Relación de vinculación, grado y si hay operación con precio distinto del de mercado | Arts. 16 a 18 LIS y art. 41 LIRPF; sin este dato la deducibilidad no es calculable |
| Socio | Contrato, funciones, exclusividad, fecha de la prestación y de la exigibilidad del pago | Separa trabajo (art. 17 LIRPF) de retribución de administrador (art. 15.e LIS) y de liberalidad |
| Socio | Retribuciones y retenciones ya soportadas en el ejercicio | Evita contar dos veces la retención y permite cerrar la cuota diferencial |
| Transmisión | Fecha de transmisión, valor de adquisición del lote concreto, gastos y mejoras | Art. 35 y art. 37.1.b) LIRPF; el orden de lotes del art. 37.2 lo aporta el llamador |
| Transmisión | Patrimonio neto y resultados de los tres ejercicios cerrados antes del devengo, prorrateados | Mínimos del art. 37.1.b), párrafos tercero y cuarto |
| Transmisión | Prueba de precio entre partes independientes, si existe | Exceptúa los mínimos del art. 37.1.b) |
| Cobros | Calendario de cobros, entrega o puesta a disposición y vencimiento del último plazo | Art. 14.2.d) LIRPF y art. 11.4 LIS: la opción de imputar por cobros exige más de un año |
| Donación, si se plantea | Si hay empobrecimiento y ánimo de liberalidad separables del negocio, parentesco y edad del donante | Arts. 618 y 619 CC, arts. 3, 20 y 21 ISD; sin separación jurídica no hay donación que calcular |
| Cuentas | Liquidez disponible y coste de caja de cada opción | La restricción de liquidez es parte del problema, no un detalle de presentación |

## 4. Espacio de escenarios lícitos

Taxonomía que el motor debe poder evaluar. Cada escenario fija **hecho, calificación y ejercicio**;
la comparación solo es válida entre escenarios con el mismo resultado económico, o mostrando la
diferencia.

| Escenario | Hecho y calificación | Piezas que lo calculan hoy |
| :--- | :--- | :--- |
| **S1 · Venta de participaciones con precio al contado** | Transmisión onerosa; ganancia o pérdida patrimonial en el socio y, en su caso, renta en la sociedad si hay vinculación | W1-08 (art. 37.1.b), W1-13, W1-15, W1-16, W2-GA-01/02/15, W4-IS-04 (valor de mercado arts. 16-18) |
| **S2 · Remuneración del trabajo pasado, cobrada en el ejercicio** | Rendimiento del trabajo (o retribución de administrador si procede) en el socio; gasto deducible en la sociedad si cumple art. 15 y art. 10.3 | W1-02, W1-03, W1-18, W4-IS-03 (art. 15), W4-PF-03 si la retención es profesional, W4-LSC-05/06 (arts. 217, 218, 219 LSC) |
| **S3 · Pago diferido del precio de la venta** | El hecho sigue siendo la transmisión; lo que cambia es cuándo se imputa la renta, si se opta | W1-01 `TemporalImputation` (art. 14.2.d); en la sociedad, W4-IS-07 `LisDeferredPriceOperation` (art. 11.4) — **spec recongelada el 2026-12-15 (ADR 038): las entregas de #14/#15 quedan anuladas y hay que rehacerlas** (ver §5.6.1) |
| **S4 · Deuda remuneratoria aplazada y pagada después** | Igual que S2, con devengo y exigibilidad en fechas distintas; el gasto de la sociedad y la renta del socio no tienen por qué coincidir en el ejercicio | W1-01, W1-02, W4-IS-07 `LisAccountingImputation` (art. 11.3 y 11.5) — **spec recongelada con el ordinal 2.º del art. 11.3.1 dentro del contrato** (ver §5.6.1) |
| **S5 · Donación genuina, si es jurídicamente separable** | Solo si hay acto gratuito distinto del negocio: base, reducciones estatales y gallegas, tarifa y coeficiente | W5-ISD-01/02/03/04/05 y W5-ISD-GA-01/05/06; W5-ISD-04 fusionado y `auditado` el 2026-12-15 (ver §5.2) |
| **S6 · Regularización** | El hecho ya realizado con calificación discutible: cuota, recargo por declaración extemporánea (art. 27 LGT), intereses de demora (art. 26 LGT) y, si procede, sanción | W6-LGT-02 (art. 27), W6-LGT-01 (art. 26, **sin implementar**), W6-SAN-* |
| **S7 · Reparto de dividendos / reducción de capital / autocartera** | Solo si el resultado económico es equivalente a la disposición de caja que se busca | W1-05 (art. 25), W4-LSC-03/04/07, W4-IS-07 (carga de la sociedad) |

Nota sobre S5: «donación genuina» no es una etiqueta para abaratar una remuneración. Si el acto no
es separable del negocio, no hay ISD que calcular y el escenario se cae por admisibilidad, no por
coste. Lo mismo vale para presentar una venta de participaciones como pago de trabajo: el escenario
no entra en el catálogo.

## 5. Ruta vertical por impuesto y estado real de cada pieza

Estados según `docs/COVERAGE.md`: `pendiente`, `en_curso`, `auditado`, `validado_aeat`. Hoy **no hay
ningún módulo en `validado_aeat`**: `auditado` significa texto literal verificado, sin atajos
anti-conflicto y suite en los tres backends, pero sin la Wave Gate 3 (≥ 15 golden, fuzzing y
diferencial). Integrar no es validar.

### 5.1 P0 — Impuesto sobre Sociedades (`W4-IS-01..07`, más el sucesor `W4-IS-09`)

| Ticket | Módulo y scopes | Estado del fichero en `main` | Qué falta para el caso |
| :--- | :--- | :--- | :--- |
| W4-IS-03 | `LisNonDeductibleExpenses`, `LisSeverancePaymentDeduction` (art. 15) | implementado, `pendiente` | Cierra la deducibilidad de la retribución al administrador (art. 15.e); su auditoría está en cola como P0 |
| W4-IS-04 | `LisNetFinancialExpensesDeduction`, `LisMarketValueIncome`, `LisCapitalReductionIncome`, `LisRelatedPartyDocumentation`, `LisRelatedPartyProfessionalServices`, `LisRelatedPartyDifferenceAllocation` (arts. 16-18) | implementado, `pendiente` | Aporta el límite del art. 16.5 y el valor de mercado de la operación vinculada; es el que decide si el precio de la venta se ajusta |
| W4-IS-05 | `LisLossOffset` (art. 26) | implementado, `pendiente` | BIN: límite del mayor del 70 % y del millón, con las reglas de la DA 15.ª y el art. 26.3 |
| W4-IS-06 | `LisTaxRate` (art. 29 y DT 44.ª) | implementado, `pendiente` | Tipos del ejercicio: 25 % general, escala del 19 %/21 % por cifra de negocios, 23 % art. 101 y 15 % de nueva creación. **La DT 44.ª es transitoria**: en 2027 y 2028 cambia, y no se puede extrapolar |
| W4-IS-02 | `LisProvisionDeduction`, `LisWarrantyProvisionLimit` (art. 14) | implementado, `pendiente` | Provisiones y gastos del art. 14; solo entra si el caso las tiene |
| W4-IS-01 | `LisStraightLineDepreciation`, `LisConstantPercentageDepreciation`, `LisSumOfDigitsDepreciation`, `LisIntangibleDepreciationLimit`, `LisFreeDepreciation`, `LisCreditImpairmentDeduction`, `LisAssetImpairmentDeduction` (arts. 12 y 13) | implementado y fusionado el 2026-12-15, `pendiente` | Amortizaciones y deterioros: sin ellos no se cierra la base imponible. El plazo de seis meses del art. 13.1.a) queda con el operador estricto (`>`, ADR 011 §11): 119 casos del Oracle y 64 del Coder en verde. Su cierre de auditor lo firma el mismo agente que corrigió el módulo, así que **no cuenta como auditoría independiente** y el ticket sigue en `pendiente` |
| W4-IS-07 | `LisTaxableBase`, `LisDeferredPriceOperation`, `LisDeferredInstalmentCreditImpairment`, `LisAccountingImputation` (arts. 10 y 11) | **spec recongelada el 2026-12-15**; las entregas de #14 (Coder 26 casos) y #15 (Oracle 42) quedan **anuladas** y las dos PR siguen abiertas como evidencia | Ya no hay bloqueo de contrato: el que había —renta derivada de cobros y sin importes por período— está corregido (ADR 038 y §5.6.1). Lo que falta es la implementación nueva y un Oracle ciego nuevo, y no se arranca sin esa spec |
| W4-IS-09 | `LisAccountingPolicyChange` (art. 11.3.2.º) | spec congelada, `needs_adr: true`, sin fichero en `src/` | Sucesor del recongelado: cargos y abonos a reservas por cambios de criterio contable. No se lanza hasta que el Integrador lo dé de alta |

El ahorro marginal real en la sociedad **no** es un tipo fijo: es el resultado de componer la base
(arts. 10 y 11), el BIN disponible (art. 26), los límites de los arts. 16 y 26 y los tipos del art. 29
con la DT 44.ª. Por eso no se puede modelar como parámetro mientras W4-IS-07 no esté implementado, y
por eso el contrato de carga total exige que Impuesto sobre Sociedades entre como `parametrico` y no
como `catala`.

### 5.2 P0 — ISD de la donación y Galicia (`W5-ISD-01..05`, `W5-ISD-GA-01/05/06`)

| Ticket | Módulo | Estado | Qué falta |
| :--- | :--- | :--- | :--- |
| W5-ISD-01 | `Isd_transfer_and_taxable_event` (arts. 618 y 619 CC; art. 3 ISD) | implementado, `pendiente` | Calificación de la entrega gratuita: es la puerta de S5 |
| W5-ISD-02 | `Isd_donation_taxpayer` (arts. 4 y 5) | implementado, `pendiente` | Sujeto pasivo y responsables |
| W5-ISD-03 | `Isd_donation_taxable_base` (arts. 9, 16 y 17) | implementado, `pendiente` | Base imponible, cargas y deudas |
| W5-ISD-04 | `IsdFamilyBusinessDonationReduction`, `IsdHistoricalHeritageDonationReduction`, `IsdDonationTaxableBaseReductions` (art. 20 y art. 48 Ley 22/2009) | implementado y fusionado el 2026-12-15 con el puerto de ADR 031, `pendiente` | El parentesco del art. 20.6 entra como supuesto (`donee_relationship_within_allowed_degrees` en `conditions_met`); metadata congelada byte a byte (huella `0f94ab2c…`), Coder 40/40 y Oracle 46/46 en los cuatro backends. Queda pendiente una auditoría independiente nueva: el cierre anterior es un rechazo caducado |
| W5-ISD-05 | `Isd_state_tariff_and_tax` (arts. 21 y 22) | implementado, `pendiente` | Tarifa estatal y cuota |
| W5-ISD-GA-05 | `Galicia_isd_tariff` (art. 9 del texto gallego) | implementado, `pendiente` | Tres escalas y su orden de aplicación |
| W5-ISD-GA-06 | `Galicia_isd_multiplier_coefficient` (art. 10) | implementado, `pendiente` | Coeficiente multiplicador autonómico |
| W5-ISD-GA-01 | `Galicia_isd_donation_reduction_rules` (art. 8) | implementado, `pendiente` | Reducciones propias y competencia normativa (art. 48 Ley 22/2009) |

Fuera de P0 por irrelevancia para el caso: `W5-ISD-GA-02` (vivienda y empresa familiar),
`W5-ISD-GA-03` (agrarias y forestales) y `W5-ISD-GA-04` (nueva empresa e incendios) — reducciones
especiales que solo entran si el perfil las activa. Madrid (`W5-ISD-MD-*`) queda al final de la cola.

### 5.3 P0 — IRPF del socio y Galicia

Esta parte es la que **mejor está** y por eso el caso se puede montar sobre ella:

| Pieza | Módulo | Estado |
| :--- | :--- | :--- |
| Imputación temporal e imputación de operaciones a plazos (arts. 6, 7, 14; `TemporalImputation`, art. 14.2.d) | `src/lirpf/2026/exemptions_and_accrual.catala_en.md` | `auditado` |
| Rendimientos del trabajo (arts. 17-20) | `employment_gross` + `employment_net` | `auditado` |
| Capital mobiliario (arts. 25 y 26) | `movable_capital_income` | `auditado` |
| Ganancias y pérdidas patrimoniales y valoración de participaciones no cotizadas (arts. 33-37, `CapitalGainOrLoss`) | `capital_gains_rules` | `auditado` |
| Integración y compensación, bases (arts. 44-49) | `tax_bases_integration` | `auditado` |
| Base liquidable y reducciones (arts. 50-55) | `tax_base_reductions` | `auditado` |
| Cuota íntegra estatal (arts. 62-66) y líquida (arts. 67-70) | `state_gross_tax`, `state_deductions` | `auditado` |
| Deducciones en cuota diferencial (arts. 80, 81, 81 bis) | `differential_deductions` | `auditado` |
| Retenciones y pagos a cuenta (arts. 99-101 LIRPF) | `withholdings` | `auditado` |
| Tributación conjunta (arts. 82-84) | `joint_filing` | `auditado` |
| Obligación de declarar e integración del Modelo 100 (art. 96) | `filing_obligation_and_modelo100` | `auditado` |
| Escala, mínimo y cuota líquida autonómica de Galicia | `galicia_scale`, `galicia_minimum`, `galicia_tax_liability` (W2-GA-01/02/15) | `auditado` |

Dos límites que el caso roza y que están documentados en el propio módulo, no resueltos por él:

- **Art. 37.2 (orden de lotes).** `CapitalGainOrLoss` recibe el valor de adquisición del lote que
  resulta de aplicar el orden del art. 37.2; la contabilidad de lotes la aporta la fuente de renta.
  En participaciones homogéneas, la elección de lote no es un detalle.
- **Art. 37.1.b), párrafo quinto.** El valor de transmisión calculado se publica como valor de
  adquisición del adquirente: si el escenario incluye una segunda transmisión, ese valor entra en el
  cálculo siguiente y no se recalcula.

### 5.4 P1 — lo que el caso necesita solo según cómo se plantee

| Familia | Tickets | Estado | Cuándo entra en el caso |
| :--- | :--- | :--- | :--- |
| LGT deuda | W6-LGT-02 (art. 27, implementado), W6-LGT-01 (art. 26, **sin implementar**, bloqueado por art. 68), W6-LGT-05/06/07 (arts. 66, 67 y 68; el 68 en verificación) | mixto | Solo en el escenario de regularización: sin interés de demora no hay coste completo |
| LGT calificación y sanciones | W6-SAN-01 (arts. 13, 15 y 16), W6-SAN-02..07 | implementados, `pendiente` | Para decir qué cuesta una calificación discutible y cuándo hay simulación; no es una palanca |
| IVA | W4-IVA-01 a W4-IVA-14 (base, deducción, prorrata, criterio de caja) | varios implementados; `iva_deduction_right`, `iva_cash_basis_accrual` y otros siguen esqueleto | Si la remuneración se factura en lugar de nómina, y por el IVA soportado de la operación |
| Cotizaciones | W4-SS-01 a W4-SS-07 (RETA y Régimen General; autonomía societaria en W4-SS-07) | W4-SS-02 y W4-SS-03 implementados; `ss_reta_contribution`, `ss_reta_annual_regularisation`, `ss_reta_reduced_quota` y `ss_autonomo_societario` siguen esqueleto | Nómina frente a factura cambia la cotización, y el socio-administrador puede ser autónomo societario |
| LSC | W4-LSC-01 a W4-LSC-08 (capital mínimo, reserva legal, dividendos, cantidades a cuenta, retribución de administradores, autocartera, pérdidas) | implementados, `pendiente` | Solo si el escenario dispone de caja por dividendos, reducción de capital o autocartera |

### 5.5 P2 — el puente y el comparador (`engine/`)

Lo que existe hoy:

- `engine/total_burden.py` (contrato y validador del informe de carga total, ADR 010 §6) y su
  esquema `engine/schema/total_burden_report.schema.json`.
- `engine/optimizer.py`: 31 líneas, `optimize_discrete`, que se queda con el escenario de menor
  cuota evaluada. **No es el optimizador del caso**: no conoce contribuyentes, ejercicios ni
  restricciones.

Lo que falta, y es el encargo real de P2:

1. **Multi-contribuyente.** Hoy el contrato suma términos de un escenario, no de dos sujetos con
   bases y escalas distintas. El informe tiene que publicar la carga **por actor** y el agregado, y
   la comparación tiene que ser `baseline` frente a `candidato` con el mismo perímetro de actores.
2. **Multi-ejercicio.** Sin dimensión temporal no hay pago diferido ni BIN que caduca. Cada término
   debe llevar su ejercicio y su fecha de devengo, y la suma no puede mezclar ejercicios sin
   descontar ni sin decirlo.
3. **Delta respecto a una línea base.** El resultado útil es `Δ` por término, por actor y por
   ejercicio, no un total aislado.
4. **Nada de doble cómputo.** Reglas que el validador tiene que imponer:
   - una retención o un pago a cuenta **no** es carga adicional: minora la cuota diferencial y ya
     está dentro del IRPF calculado;
   - el IVA **repercutido y recuperable** no es carga del actor que lo soporta: es flujo;
   - el ahorro en el Impuesto sobre Sociedades **no es fijo**: depende de base, BIN, límites y tipos.
5. **Separación de conceptos.** `validate_recommendation` ya exige todos los términos del enum `Tax`
   presentes; falta que impuestos, cotizaciones, recargos e intereses no se agreguen en un único
   número sin desglose, y que el esfuerzo de gestión se publique como **ordinal** (coste de
   cumplimiento relativo), nunca como euros inventados.
6. **Procedencia honesta.** Impuesto sobre Sociedades e ISD entran hoy como `parametrico` o
   `fuera_de_alcance`, y no por el estado de fusión: `engine/total_burden.py` solo admite procedencia
   `catala` para el IRPF estatal y autonómico (`CATALA_AVAILABLE`) y, además, un término `catala` exige
   `validado_aeat` y casos de contraste al céntimo, que hoy no tiene **ningún** módulo. Que W5-ISD-04
   esté fusionado y `auditado` no mueve esa puerta: integrar no es validar.

### 5.6 Piezas que faltan para comparar la carga marginal de la sociedad y de la persona física

La comparación que el caso necesita no es «cuota de un ejercicio», sino **cuánto sube la carga total
de los dos contribuyentes por la última unidad de renta, por ejercicio y por actor**. Hoy no se puede
publicar ese número. Lo que falta, en orden:

1. **Base imponible y devengo del Impuesto sobre Sociedades.** Sin W4-IS-07 no hay base del art. 10
   ni imputación del art. 11. El contrato que lo impedía está corregido desde el 2026-12-15 (ADR 038 y
   §5.6.1): la renta entra separada de la contraprestación (`operation_rent` frente a
   `total_consideration`), la imputación se ancla en los vencimientos y no en los cobros y el importe
   que se publica es el del período, como diferencia de dos acumulados. Lo que falta ahora es la
   **implementación**: mientras no esté, el Impuesto sobre Sociedades sigue entrando como
   `parametrico` y el motor no puede dar la cifra marginal.
2. **Tipo marginal efectivo de la sociedad.** No es el 25 %: depende de la escala del art. 29 y su
   DT 44.ª, del art. 101, del BIN disponible del art. 26 y de los límites de los arts. 16 y 26. Con
   el tipo como parámetro se puede **declarar** un escenario, no calcularlo.
3. **Tipo marginal de la persona física.** Exige la escala estatal y la gallega como funciones, la
   separación base general / base del ahorro, el mínimo personal y familiar y el orden de integración
   y compensación de los arts. 44 a 49. Las piezas de IRPF están `auditado`, pero el caso necesita la
   **derivada** (cuánto sube la cuota por el siguiente tramo), no la cuota de un perfil cerrado.
4. **Doble imposición sociedad → socio.** La comparación «salario frente a dividendo» necesita la
   carga del socio sobre el dividendo (base del ahorro) y la retención, además del gasto deducible en
   la sociedad y la cotización. Sin ese puente, el resultado se lee como si el dividendo no tributara.
5. **Carga social marginal.** RETA y Régimen General: `ss_reta_contribution`, `ss_reta_annual_regularisation`,
   `ss_reta_reduced_quota` y `ss_autonomo_societario` siguen en esqueleto. Cambiar nómina por factura
   mueve la cotización del socio y la deducibilidad en la sociedad, y hoy solo se puede suponer.
6. **Coste del aplazamiento.** Sin el interés de demora (W6-LGT-01, bloqueado por el art. 68) y sin
   el coste de caja de cada opción, el pago diferido se compara como si el tiempo no costara nada.
7. **Desglose por actor y por ejercicio en el motor.** `engine/total_burden.py` valida un informe de
   términos, no dos contribuyentes con bases y escalas distintas, y `engine/optimizer.py` solo elige
   el menor de los escenarios evaluados. Falta la función objetivo de carga marginal y el `Δ` por
   término, actor y ejercicio.
8. **Reglas anti doble cómputo verificadas.** La retención no es carga adicional (ya está en la
   cuota), el IVA repercutido y recuperable no es carga del que lo soporta y el ahorro en Sociedades
   no es un tipo fijo. El validador debe **rechazar** el informe que las incumpla, no solo
   documentarlas.

Ninguna de estas piezas se sustituye por una estimación: mientras falte una, el escenario se publica
desglosado y con el hueco marcado `fuera_de_alcance`, sin orden óptimo.

### 5.6.1 El contrato de W4-IS-07: qué estaba mal, qué se recongeló y qué queda

El 2026-12-15, el Planner, en papel independiente y sobre el texto fijado de los arts. 10, 11 y 28 LIS,
recongeló la spec de `W4-IS-07` en `docs/wave4_backlog/sociedades.json` con la huella
`e01b3ecfe4271bda1a4a6472c8da2c8eb5276daf0ac20d3d3a6c5d056bab8545` y razonó la decisión en
`docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md`. La huella vigente incorpora la revisión r2 del
mismo día (revisión GitHub `6350916191`). El diagnóstico, en corto:

| Defecto | Por qué importaba |
| :--- | :--- |
| `imputable_income = total_consideration × collected_share` y `collected_share = Σ cobros ÷ total_consideration` | Los factores se cancelan: el contrato publicaba **la suma de cobros**, no la renta. Solo coincidía con coste cero, que es el caso que ninguna prueba de las entregas cubría |
| Importe acumulado sin período | Sumado ejercicio a ejercicio **duplica** la renta |
| Entrada `collected_instalments: list of money` | Ni siquiera era lo que el precepto manda —«sean **exigibles** los correspondientes cobros»— y, sin fechas, no permitía repartir por períodos |
| Una sola fecha (`accrual_date`) | Confundía el devengo de la operación (art. 11.4, párrafo segundo) con el devengo del impuesto (art. 28) |
| El ordinal 2.º del art. 11.3.1.º, fuera | Gasto devengado antes y contabilizado después, ingreso al revés, cuentas de reservas, prueba de no tributación inferior y período correcto no cabían |
| Deterioro como resta | Restaba un importe de crédito a un importe de deterioro, dos magnitudes de distinta naturaleza |

Lo que se recongeló: la renta entra por `operation_rent` separada de `total_consideration`; la
imputación se ancla en los vencimientos (`instalments` con importe y fecha); el importe publicado es el
del período, calculado como diferencia de dos acumulados (sin doble cómputo y con conservación exacta
por telescopaje); la opción por el devengo es un hecho explícito con su criterio publicado; el endoso,
descuento o cobro anticipado imputa toda la renta pendiente en su fecha; el deterioro se reparte
proporcionalmente con `total_receivable_amount` como divisor; y el ordinal 2.º entra con tres registros
contables, las dos direcciones asimétricas de la excepción y la prueba de no tributación inferior como
hecho del llamador. `LisTaxableBase` y el bloque de reversión **conservan** nombre y tipo: su lectura no
tenía defecto.

La revisión r2 (GitHub `6350916191`) corrigió cinco huecos del primer recongelado, sin cerrar ninguna
duda jurídica: la renta a plazos entra en la base por su **delta fiscal-contable**
(`tax_adjustment_amount` = renta fiscal del período − renta ya contabilizada en el período; con
resultado contable de 400 en Y y 0 en Y+1 y renta fiscal de 200 + 200, los ajustes son −200 y +200); el
calendario de vencimientos se **valida** con `deferred_price_input_status` y dejar de ser coherente
bloquea el resultado en vez de esconderse tras el tope del 100 %; y la prueba de no tributación inferior
distingue la prueba negativa de la **no disponible** (`LisLowerTaxationProof`). El importe del crédito
del párrafo cuarto **no** se cablea a `pending_rent_not_integrated`, y la lectura del reparto sigue en
O-2.

Lo que **no** está resuelto, y este documento no disimula:

1. **La implementación.** No hay módulo: el fichero de `src/` sigue siendo el esqueleto con la spec
   recongelada. Las entregas de #14 y #15 están anuladas por la spec y las dos PR siguen abiertas.
2. **Cuatro cuestiones interpretativas abiertas**, que el ADR 038 §12 documenta y **no aprueba**: el
   alcance de la proporcionalidad sobre el componente financiero del aplazamiento (D-7 en el backlog),
   la magnitud sobre la que se mide el «importe no integrado» del párrafo cuarto (D-8), la forma y
   irrevocabilidad de la opción por el devengo (D-9) y la renta que se entiende obtenida en un anticipo
   **parcial** (O-4). Las cuatro **bloquean `validado_aeat`**, no el modelado. Ninguna se rebaja de
   severidad para que una suite salga en verde, y **no se autoriza ninguna recomendación de escenario
   que dependa de ellas** mientras falten la firma jurídica o la evidencia: el escenario se publica
   desglosado y con el hueco marcado, sin orden óptimo.
3. **Un ticket sucesor**, `W4-IS-09` (`Lis_accounting_policy_change`, art. 11.3.2.º), congelado y con
   `needs_adr: true`: escrito para que no se pierda, pero **no se lanza**. El alta en la cola es del
   Integrador; la revisión r2 no lo desbloquea.
4. **La prueba de no tributación inferior no se automatiza**, y es deliberado: comparar las cuotas de
   dos períodos exige la liquidación completa de los dos y el tipo del art. 29 con su DT 44.ª. Entra
   como hecho del llamador con evidencia, igual que la prueba de precio entre partes independientes del
   art. 37.1.b) LIRPF en W1-08, y con tres estados: `ProvenNoLowerTaxation`, `ProvenLowerTaxation` y
   `ProofNotAvailable`. El desconocido no se confunde con la prueba negativa y no autoriza la excepción.

El plan de migración de las dos entregas y los encargos separados del Coder nuevo y del Oracle ciego
nuevo están en `docs/reports/W4-IS-07_recongelado_migracion.md`.

## 6. Dependencias de la ruta vertical

```
                    (IRPF ya auditado: W1-01..W1-20, W2-GA-01/02/15)
                                   │
W4-IS-01 (arts. 12-13) ──┐         │
W4-IS-02 (art. 14)     ──┤         │
W4-IS-03 (art. 15)     ──┼──► W4-IS-07 (arts. 10 y 11) ──► base imponible del IS
W4-IS-04 (arts. 16-18) ──┤            │
W4-IS-05 (art. 26)     ──┘            │
                                      ▼
W4-IS-06 (art. 29) ──► tipo de gravamen ──► cuota del IS
                                      │
                                      ▼
W5-ISD-01 ─► W5-ISD-02 ─► W5-ISD-03 ─► W5-ISD-04 ─► W5-ISD-05 ─► W5-ISD-GA-05 ─► W5-ISD-GA-06
                                        ▲
                              W5-ISD-GA-01 (art. 8 gallego)
                                      │
W6-LGT-07 (art. 68) ─► W6-LGT-01 (art. 26) ─► escenario de regularización completo
```

Consecuencias prácticas:

- **W4-IS-07 es el cuello de botella del caso, y el bloqueo ha cambiado de naturaleza.** Sin él no
  hay base imponible ni imputación temporal en la sociedad, así que ni el ahorro marginal ni el pago
  diferido son calculables. Sus dependencias (IS-01, IS-02, IS-03, IS-04 y IS-05) están implementadas y
  **las cinco cuentan**: el backlog fija
  `depends_on: ["W4-IS-01", "W4-IS-02", "W4-IS-03", "W4-IS-04", "W4-IS-05"]` y no hay ninguna lectura en
  la que IS-07 sea independiente de IS-04: sus arts. 16 a 18 producen correcciones que entran en
  `tax_adjustments` y su diferencia de valoración no se mezcla con el delta de imputación (§4 bis del
  ADR 038). Hasta el 2026-12-15 lo que bloqueaba era el **contrato congelado**; desde el recongelado de
  ese día lo que falta es la **implementación y un Oracle ciego nuevos** (§5.6.1).
- **W5-ISD-04 está fusionado**, no escalado: el recongelado de ADR 031 ya está en `main` con el
  parentesco del art. 20.6 como entrada y las dos entregas cruzadas en verde. Su estado sigue en
  `pendiente` porque el último veredicto de auditor es un rechazo anterior al ADR y exige una pasada
  nueva independiente.
- **W6-LGT-01 depende de W6-LGT-07**, que está en verificación: el interés de demora se calcula
  sobre el período que fija el art. 68.
- W4-IS-08 (pagos fraccionados) **no** es dependencia de este caso: entra solo si el escenario mueve
  un pago a cuenta del IS.

## 7. Criterios de aceptación (lo que hay que poder enseñar)

Se aceptan por impuesto y por escenario, con evidencia ejecutada, no con un informe del autor:

1. **Golden oficial por impuesto, con la fuente archivada.** Caso tomado de un documento oficial
   (Manual Práctico de Renta para el IRPF; para Sociedades e ISD, el manual o los casos publicados
   del impuesto correspondiente), con URL, sección, ejercicio de la fuente y **verificación de que
   los parámetros del ejercicio de la fuente coinciden con el texto fijado** del ejercicio modelado.
   Formato: `tests/golden_aeat/schema.json`. Estado actual: 8 casos, **todos de IRPF** —siete del
   Manual de Renta 2025 con `source_exercise: 2025` y parámetros revalidados contra el texto fijado
   de 2026, y uno construido desde el art. 57 LIRPF—. **No hay ningún golden de Sociedades ni de
   ISD**, y por tanto ninguno de los módulos de P0 puede pasar a `validado_aeat` todavía.
2. **Prueba ciega.** El Oracle calcula a mano desde el texto fijado, sin ver el código del Coder, y
   el cruce se ejecuta con `scripts/cross_check_wave2.py`. Una discrepancia no se ajusta: se escala.
3. **Fronteras.** Cuatro puntos por umbral (`0`, `u-0,01`, `u`, `u+0,01`) y las `edge_classes` del
   ticket (`negative_money`, `zero_divisor`, `empty_and_singleton_list`, `boundary_dates`), con
   `scripts/check_boundaries.py` en verde.
4. **Escenarios sintéticos del caso, versionados.** Un juego de perfiles sintéticos por escenario
   (S1 a S7) con sus entradas completas, incluidos los datos que faltan declarados como faltantes.
   El resultado se publica **desglosado** por actor, impuesto, ejercicio y procedencia.
5. **Evidencia ejecutable.** `python3 scripts/check_repo.py`, `clerk typecheck` y `clerk test` en los
   tres backends con `scripts/clerk_slot.sh`, `python3 scripts/collect_reports.py --strict` sin
   dudas que exijan ADR ni comprobaciones en rojo, y `python3 scripts/run_golden_aeat.py
   --require-all` con todas las casillas ejecutadas. Un caso documental no cuenta como pasado.
6. **Informe de carga total.** Valida contra `engine/total_burden.py`: todos los términos del enum
   presentes (lo no cuantificado como `fuera_de_alcance`, no omitido), desglose por procedencia
   cuando la recomendación mezcle `catala` y `parametrico`, y palanca nombrada.
7. **Nada de esto se declara «validado AEAT» sin Wave Gate 3**: ≥ 15 golden, fuzzing y diferencial.
   Hoy no hay ningún módulo en ese estado y este documento no cambia esa cifra.

## 8. Huecos de fuentes, años y normas

- **Año.** Todo el modelo está fijado en la redacción vigente en 2026 (`sources/…/2026/`), con
  instantáneas `pre2027/` donde la reforma entra en el cuerpo del precepto. Dos trampas concretas
  del caso: la **DT 44.ª del art. 29 LIS** es transitoria (los tipos de 2026 no son los de 2027 ni
  2028) y los **goldens** son del Manual de Renta **2025**. Nada de esto se extrapola: un ejercicio
  distinto exige su propia instantánea de fuente y su propio golden.
- **Manuales.** `sources/MANIFEST.json` fija el BOE consolidado y las normas forales, pero **no**
  incluye un manual práctico de Sociedades ni de ISD: los goldens de P0 exigen localizar la fuente
  oficial, archivarla con su SHA-256 y decidir si entra en el `MANIFEST` (fuente nueva = ADR).
- **Reducciones especiales.** Las reducciones autonómicas de ISD que el caso no activa siguen en
  `pendiente` a propósito: implementarlas no acerca el caso y consume la misma flota.
- **Régimen foral.** El perfil es residente en Galicia y sociedad con domicilio en territorio común;
  si cualquiera de los dos fuera foral, el modelo no aplica y hay que decirlo, no aproximarlo.
- **ISD mortis causa, ITPAJD y seguros** están fuera de alcance por diseño (ADR 012): si el caso
  deriva en sucesión, el motor no lo cubre.

## 9. Estado operativo de la cola (2026-12-15)

**Hechos verificados hoy, no heredados del informe anterior.** En la pasada del recongelado se
comprobó, sobre la máquina y sin tocar nada: (a) `ps` no muestra ningún proceso de
`run_wave2_queue.py`, `wave2c_scheduler.py` ni `orchestrate_wave2.py`, así que **no hay scheduler
vivo**; (b) el checkout compartido está en `41010366` —el mismo commit que `origin/main` al abrir este
trabajo— con el árbol de trabajo limpio y su `_target/wave_state_dev.json` en su sitio; (c) las PR #14
y #15 siguen **abiertas y en borrador**. Lo que sigue siendo histórico, y así se marca, es lo que
afirma el informe de la tanda: que el scheduler corrió con `--no-launch`, es decir, que recupera y
fusiona entregas pero no lanza agentes. Ese modo no se ha vuelto a ejecutar desde aquí y no se afirma
como estado actual más allá de lo comprobado en (a).

El checkout compartido, los worktrees del pool y el estado de la cola no se han editado en este
trabajo: la cola se reconcilia solo para entregas realmente fusionadas y con evidencia aceptada, con el
procedimiento soportado, y nunca marcando `MERGED` lo que no lo está.

Resultado de la tanda del 2026-12-15, por ticket:

| Ticket | Entrega | PR | Estado tras la tanda |
| :--- | :--- | :-: | :--- |
| W4-IS-01 | Coder 64 y Oracle 119, operador estricto del art. 13.1.a) | #17 | fusionado; sigue `pendiente` porque la auditoría no es independiente |
| W4-IS-07 | Coder 26 y Oracle 42 | #14, #15 | **anuladas por la spec recongelada** (ADR 038) y abiertas como evidencia; el ticket sigue `pendiente` y sin módulo |
| W5-ISD-04 | Coder 40 y Oracle 46 sobre el puerto de ADR 031 | #16 | fusionado y `auditado` con auditoría independiente nueva; sin shard de fuzzing para la Wave Gate 3 |

Las prioridades de la cola no cambian de orden por esta tanda. Lo que cambia son las causas de
bloqueo:

| Causa | Tarea | Qué la desbloquea |
| :--- | :--- | :--- |
| ~~Contrato de `LisDeferredPriceOperation` sin base de renta ni importes por período~~ | `W4-IS-07:planner` | **Resuelta el 2026-12-15**: ADR 038 y spec recongelada (huella `e01b3ecf…`, revisión r2 incluida) |
| ~~Art. 11.3.1.º, párrafo segundo, sin entradas de período contable, reservas ni juicio de tributación inferior~~ | `W4-IS-07:planner` | **Resuelta el 2026-12-15** en la misma spec; el art. 11.3.2.º pasa al sucesor `W4-IS-09` |
| Implementación y Oracle ciego sobre la spec nueva, porque las entregas anteriores están anuladas | `W4-IS-07:coder/oracle` | Encargo nuevo desde `docs/reports/W4-IS-07_recongelado_migracion.md`; cruce con `scripts/cross_check_wave2.py` |
| Cuatro cuestiones interpretativas abiertas (componente financiero, importe no integrado del deterioro, forma de la opción por el devengo y anticipo parcial); las dos primeras con severidad `alta` | `W4-IS-07:revisor` | Firma de un revisor jurídico y, para el anticipo parcial, la fuente o la decisión sobre el reparto; bloquean `validado_aeat` y toda recomendación de escenario afectada, no el modelado (ADR 038 §12). Con las severidades originales, `collect_reports --strict` y `check_repo` quedan en rojo: el ticket no se puede cerrar |
| Auditoría de W4-IS-01 firmada por el mismo agente que corrigió el módulo | `W4-IS-01:auditor` | Pasada nueva de un auditor que no haya escrito ni corregido el módulo |
| `tests/fuzzing/` sin shard ni invariantes para `isd_2026` | `W5-ISD-04:fuzz` | Escribir el shard; sin él no hay Wave Gate 3 para ISD |

## 10. Limitaciones de este plan

- No fija cifras, ni tipos efectivos, ni ahorros: eso lo producirá el motor con datos reales y
  fuentes fijadas.
- No declara ninguna pieza validada: `auditado` es el techo actual de toda la ruta y `validado_aeat`
  sigue en cero.
- No decide las dudas jurídicas abiertas (art. 13.1.a) del ISD y parentesco del art. 20.6): esas van a
  ADR firmado, no a una nota de este documento. Las del art. 11.4 LIS están **documentadas y no
  aprobadas** en el ADR 038 §12 (componente financiero del aplazamiento, magnitud del «importe no
  integrado» del deterioro, forma de la opción por el devengo y renta del anticipo parcial): el ADR fija
  la lectura que se implementa, deja escrita la alternativa y su efecto, y no la cierra por silencio.
  Las cuatro bloquean
  `validado_aeat`.
- No afirma que el motor esté listo para este caso: `W4-IS-07` no tiene módulo, su spec está
  recongelada y sin implementar, y el ISD sigue sin Wave Gate 3. Mientras tanto, Sociedades e ISD solo
  pueden entrar como `parametrico` o `fuera_de_alcance`.
- Deja anotada una contradicción de código que no se toca aquí por no ser documental:
  `engine/total_burden.py` mantiene `SPEC_ONLY = {IMPUESTO_SOCIEDADES, ISD}` con el comentario «sin
  módulo», y desde el 2026-12-15 varios módulos de ISD y de IS están implementados y fusionados. La
  puerta que decide es `CATALA_AVAILABLE` (y `validado_aeat`), no `SPEC_ONLY`, así que la etiqueta no
  cambia ningún resultado, pero el comentario miente y toca corregirlo al tocar el motor.
- No convierte el motor en asesoramiento: publica cálculos con su procedencia y sus huecos, y la
  calificación jurídica de los hechos la fija el asesor, no el optimizador.
