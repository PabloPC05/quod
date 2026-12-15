# Contrato del puerto del Impuesto sobre Sociedades (W4-IS-07)

Puerto de `engine/vertical_ports.py`. Un puerto recibe **hechos ya calificados** y devuelve o
una cifra con evidencia, o el hueco con su ticket. Nunca un tipo fijo ni un importe sin
procedencia: mientras el módulo no esté auditado, el término se publica `unavailable` y no se
suma.

- Ticket de referencia: `W4-IS-07`
- Módulo: `src/lis/2026/lis_taxable_base.catala_en.md`
- Estado de la fuente: módulo fusionado en `main` y ejecutado por `CatalaCompanyTaxPort`: publica la base del art. 10 y el tipo del art. 29 (W4-IS-06); la cuota del IS sigue sin *scope*
- *Scopes* implicados: `LisTaxableBase`, `LisDeferredPriceOperation`, `LisAccountingImputation`, `LisTaxRate`

## 1. Entradas que la ruta necesita

- resultado contable del ejercicio y agregado de correcciones con su procedencia
- certificación del agregado: completo o incompleto, con la reversión de los arts. 11.5 y 11.6 declarada si al período le corresponde
- importe compensado del art. 26.1 ya acotado por su dueño (W4-IS-05) y su acreditación
- cifra de negocios del período anterior y régimen del art. 29 con la DT 44.ª

## 2. Salidas exigidas al puerto

- renta del período antes de compensar: la publica `LisTaxableBase` como `income_before_loss_offset`
- base imponible tras compensar BIN: la publica `LisTaxableBase` como `taxable_base`
- tipo aplicable del ejercicio: lo publica `LisTaxRate`; la escala del art. 29 y la DT 44.ª va en `applicable_scale`
- cuota íntegra y cuota diferencial del IS: ningún *scope* las publica todavía

## 3. Hueco actual

ningún *scope* de `src/lis/` multiplica la base por el tipo para publicar la cuota íntegra, y el puerto no hace esa multiplicación en Python: el término del IS se publica `unavailable` con la base y el tipo determinados

## 4. Qué lo desbloquea

('un *scope* que publique la cuota íntegra y diferencial del IS a partir de la base y el tipo, con su recongelado y su Oracle ciego',)

## 5. Cómo se comporta la ruta mientras tanto

El término `impuesto_sociedades` se publica `unavailable` con `W4-IS-07 (cuota íntegra)` en `blocked_by` y **con** las magnitudes determinadas (`taxable_base`, `single_tax_rate`) en `determinations`, cada una con su `sha256` y el estado de `docs/COVERAGE.md`. El total de la ruta es `Absent`; el subtotal no incluye ninguna de esas magnitudes. El adaptador de `engine/vertical_total_burden.py` no convierte el término en `parametrico` ni sube su estado de cobertura: si el módulo está en `auditado`, la puerta de ADR 010 §6 sigue cerrada.
