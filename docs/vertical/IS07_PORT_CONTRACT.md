# Contrato del puerto del Impuesto sobre Sociedades (W4-IS-07)

Puerto de `engine/vertical_ports.py`. Un puerto recibe **hechos ya calificados** y devuelve o
una cifra con evidencia, o el hueco con su ticket. Nunca un tipo fijo ni un importe sin
procedencia: mientras el módulo no esté auditado, el término se publica `unavailable` y no se
suma.

- Ticket de referencia: `W4-IS-07`
- Módulo: `src/lis/2026/lis_taxable_base.catala_en.md`
- Estado de la fuente: contrato congelado bloqueado: no expresa renta por período
- *Scopes* implicados: `LisTaxableBase`, `LisDeferredPriceOperation`, `LisAccountingImputation`

## 1. Entradas que la ruta necesita

- contraprestación total y coste de los elementos transmitidos
- cobros exigibles por período (fecha e importe), no un porcentaje acumulado
- gastos y ajustes extracontables del período
- base imponible negativa pendiente y su año de generación (art. 26)
- cifra de negocios del período anterior y régimen del art. 29 con la DT 44.ª

## 2. Salidas exigidas al puerto

- renta fiscal del período (no acumulada)
- base imponible previa y tras compensar BIN
- tipo aplicable del ejercicio, con su tramo
- cuota íntegra y cuota diferencial del IS

## 3. Hueco actual

`LisDeferredPriceOperation` publica `total_consideration * collected_share`: con coste distinto de cero eso no es la renta fiscal proporcional y, al ser acumulado, se duplica si se suma ejercicio a ejercicio

## 4. Qué lo desbloquea

('ADR del Planner con una base de renta separada y una entrada por período, recongelado de la `catala-metadata` y Oracle nuevo ciego',)

## 5. Cómo se comporta la ruta mientras tanto

El término se publica `unavailable` con el ticket en `blocked_by`, sin importe, y el orden de
escenarios se rechaza (`Ordering.allowed` es `False`). El adaptador de `engine/vertical_total_burden.py` **no** convierte ese término en `parametrico` ni sube su
estado de cobertura: si el módulo está en `auditado`, la puerta de ADR 010 §6 sigue cerrada.
