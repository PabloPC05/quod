# Contrato del puerto del Impuesto sobre Sociedades (W4-IS-07)

Puerto de `engine/vertical_ports.py`. Un puerto recibe **hechos ya calificados** y devuelve o
una cifra con evidencia, o el hueco con su ticket. Nunca un tipo fijo ni un importe sin
procedencia: mientras el módulo no esté auditado, el término se publica `unavailable` y no se
suma.

- Ticket de referencia: `W4-IS-07`
- Módulo: `src/lis/2026/lis_taxable_base.catala_en.md`
- Estado de la fuente: módulo fusionado en `main` y ejecutado por `CatalaCompanyTaxPort`: publica la base del art. 10 y el régimen de tipos del art. 29 (W4-IS-06), con los hechos declarados uno a uno (`None` es «no consta»); la cuota íntegra del art. 30.1 sigue sin *scope* propio
- *Scopes* implicados: `LisTaxableBase`, `LisDeferredPriceOperation`, `LisAccountingImputation`, `LisTaxRate`

## 1. Entradas que la ruta necesita

- resultado contable del ejercicio y agregado de correcciones con su procedencia: sin ellos declarados el puerto no ejecuta la base y publica `unavailable` con los hechos que faltan
- certificación del agregado declarada explícitamente (completo o incompleto): el valor por defecto es «no consta», no «completo»
- presencia o ausencia de la reversión de los arts. 11.5 y 11.6 declarada por los hechos: `None` impide certificar el agregado, y declararla aplicable con el agregado completo es una contradicción
- importe compensado del art. 26.1 ya acotado por su dueño (W4-IS-05) y su acreditación declarada, no presumida
- cifra de negocios del período anterior y régimen del art. 29 con la DT 44.ª
- cierre e inicio del período impositivo acreditados, no un número de días tecleado: `tax_period_days` los cuenta inclusive y el art. 27 LIS admite 366 días si el período contiene el 29 de febrero

## 2. Salidas exigidas al puerto

- renta del período antes de compensar: la publica `LisTaxableBase` como `income_before_loss_offset`
- base imponible tras compensar BIN: la publica `LisTaxableBase` como `taxable_base`
- régimen de tipos del ejercicio, distinguido: cuando `single_tax_rate_applies` es cierto, el tipo único del art. 29.1 (`single_tax_rate`); cuando `scale_applies` es cierto, la escala real de `applicable_scale` tramo a tramo, y **no** el `single_tax_rate` testigo del 25 %
- cuota íntegra del art. 30.1 y cuota diferencial del IS: ningún *scope* las publica todavía

## 3. Hueco actual

ningún *scope* de `src/lis/` multiplica la base por el tipo para publicar la cuota íntegra del art. 30.1, y el puerto no hace esa multiplicación en Python: el término del IS se publica `unavailable` con `cuota_integra_is` como hueco declarado y con la base y el régimen de tipos determinados. Ese *scope* propio va en una PR aparte y no se reimplementa aquí

## 4. Qué lo desbloquea

un *scope* propio que publique la cuota íntegra del art. 30.1 (y después la diferencial) a partir de la base y el régimen de tipos, con su recongelado y su Oracle ciego; no se cablea desde este puerto ni en Python

## 5. Cómo se comporta la ruta mientras tanto

El término `impuesto_sociedades` se publica `unavailable` con `cuota_integra_is` en `blocked_by` y **con** las magnitudes determinadas en `determinations`: `taxable_base` y, según el régimen, `single_tax_rate` (tipo único) o la escala real (`applicable_scale.first_bracket_limit`, `...first_bracket_rate`, `...second_bracket_rate`…), cada una con su `sha256` y el estado de `docs/COVERAGE.md`. Cuando la escala aplica, el `single_tax_rate` del *scope* es el 25 por ciento testigo y **no** se publica como tipo del ejercicio. Si `missing_facts()` no está vacío, el término es `unavailable` nombrando los hechos que faltan (y W4-IS-03, W4-IS-05, W4-IS-06 o W4-IS-11 en `blocked_by`) y no se publica ninguna magnitud. El total de la ruta es `Absent`; el subtotal no incluye ninguna de esas magnitudes. El adaptador de `engine/vertical_total_burden.py` no convierte el término en `parametrico` ni sube su estado de cobertura: si el módulo está en `auditado`, la puerta de ADR 010 §6 sigue cerrada.
