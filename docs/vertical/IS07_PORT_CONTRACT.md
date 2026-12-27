# Contrato del puerto del Impuesto sobre Sociedades (W4-IS-07)

Puerto de `engine/vertical_ports.py`. Un puerto recibe **hechos ya calificados** y devuelve o
una cifra con evidencia, o el hueco con su ticket. Nunca un tipo fijo ni un importe sin
procedencia: mientras el módulo no esté auditado, el término se publica `unavailable` y no se
suma.

- Ticket de referencia: `W4-IS-07`
- Módulo: `src/lis/2026/lis_taxable_base.catala_en.md`
- Estado de la fuente: módulos fusionados en `main` y ejecutados por `CatalaCompanyTaxPort`: la base del art. 10 (W4-IS-07), el régimen de tipos del art. 29 (W4-IS-06), la cuota íntegra del art. 30.1 (W4-IS-30) y la cuota líquida ordinaria del art. 30.2 en el caso acreditado nulo (`Lis_net_tax`) y los pagos fraccionados de W4-IS-08 con hechos declarados
- *Scopes* implicados: `LisTaxableBase`, `LisDeferredPriceOperation`, `LisAccountingImputation`, `LisTaxRate`, `LisGrossTax`, `LisNetTax`, `LisInstalmentPaymentObligation`, `LisPriorPeriodInstalmentPayment`, `LisPeriodInstalmentPayment`

## 1. Entradas que la ruta necesita

- resultado contable del ejercicio y agregado de correcciones con su procedencia: sin ellos declarados el puerto no ejecuta la base y publica `unavailable` con los hechos que faltan
- certificación del agregado declarada explícitamente (completo o incompleto): el valor por defecto es «no consta», no «completo»
- presencia o ausencia de la reversión de los arts. 11.5 y 11.6 declarada por los hechos: `None` impide certificar el agregado, y declararla aplicable con el agregado completo es una contradicción
- importe compensado del art. 26.1 ya acotado por su dueño (W4-IS-05) y su acreditación declarada, no presumida
- cifra de negocios del período anterior y régimen del art. 29 con la DT 44.ª
- cierre e inicio del período impositivo acreditados, no un número de días tecleado: `tax_period_days` los cuenta inclusive y el art. 27 LIS admite 366 días si el período contiene el 29 de febrero
- art. 30.1, párrafo segundo: si la entidad aplica la reserva de nivelación del art. 105 declarada por los hechos; `None` impide la cuota íntegra, porque la base de la cuota no sería la del art. 10
- art. 30.2 y art. 30 bis: acreditación declarada de que no procede ninguna bonificación ni deducción sobre la cuota íntegra y de que la entidad no está obligada a la tributación mínima; sin esos dos hechos la cuota líquida no se publica y la íntegra sí
- para la diferencial, `payments_on_account` declara retenciones e ingresos a cuenta anuales, cifra de negocios de doce meses, exclusión y opción del art. 40 y lista completa de pagos acreditados en orden con los datos del art. 40.2 o 40.3. Una lista vacía acredita ausencia de pagos

## 2. Salidas exigidas al puerto

- renta del período antes de compensar: la publica `LisTaxableBase` como `income_before_loss_offset`
- base imponible tras compensar BIN: la publica `LisTaxableBase` como `taxable_base`
- régimen de tipos del ejercicio, distinguido: cuando `single_tax_rate_applies` es cierto, el tipo único del art. 29.1 (`single_tax_rate`); cuando `scale_applies` es cierto, la escala real de `applicable_scale` tramo a tramo, y **no** el `single_tax_rate` testigo del 25 %
- cuota íntegra del art. 30.1: la publica `LisGrossTax` como `impuesto_sociedades.cuota_integra`, con la base negativa, la base no determinada, el art. 105 y el régimen de tipos indeterminado distinguidos por estado
- cuota líquida ordinaria del art. 30.2: la publica `LisNetTax` como `impuesto_sociedades.cuota_liquida` y es el importe del término, solo en el caso acreditado nulo de bonificaciones y deducciones y con la entidad no sujeta al art. 30 bis
- `impuesto_sociedades.cuota_diferencial` concilia la líquida con las retenciones e ingresos a cuenta y los pagos fraccionados contrastados con `Lis_instalment_payment`

## 3. Hueco actual

la diferencial es una conciliación de importes con evidencia de sus componentes. W4-IS-08 no cubre la DA 14.ª y la modalidad del art. 40.3 requiere un tipo único. Fuera del caso acreditado nulo, el resto del art. 30.2 (bonificaciones y deducciones) y la tributación mínima del art. 30 bis siguen sin módulo, y la líquida se declara ausente con su nombre en vez de aproximarse

## 4. Qué lo desbloquea

hechos completos y pagos coincidentes con W4-IS-08 y, para el resto del art. 30.2, los módulos de bonificaciones y deducciones y el de la tributación mínima; la líquida ordinaria no se sustituye por la íntegra ni al revés

## 5. Cómo se comporta la ruta mientras tanto

El término `impuesto_sociedades` es `determined` con la cuota líquida ordinaria cuando el llamador acredita el caso nulo del art. 30.2 y la entidad no tributa al art. 30 bis, con `cuota_diferencial_is` en `blocked_by` mientras falten los pagos acreditados. Cuando la cuota íntegra está determinada y la líquida no (ajustes presentes o no acreditados, art. 30 bis o falta `missing_net_tax_facts()`), el término es `unavailable` con `cuota_liquida_is` y **con** las magnitudes determinadas en `determinations`: `taxable_base`, el régimen de tipos y `cuota_integra`. Con base negativa la base se publica con su importe negativo, la cuota no existe (art. 26) y `blocked_by` va vacío: no falta ningún hecho, y ese estado no se confunde con la base sin determinar. Si `missing_facts()` no está vacío, el término es `unavailable` nombrando los hechos que faltan (y W4-IS-03, W4-IS-05, W4-IS-06, W4-IS-11 o el art. 105 en `blocked_by`) y no se publica ninguna magnitud. Cada magnitud lleva su `sha256` y el estado de `docs/COVERAGE.md`. El total de la ruta es `Absent`; el subtotal no incluye ninguna de esas magnitudes. El adaptador de `engine/vertical_total_burden.py` no convierte el término en `parametrico` ni sube su estado de cobertura: si el módulo está en `auditado`, la puerta de ADR 010 §6 sigue cerrada.
