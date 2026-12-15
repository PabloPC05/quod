# Contrato del puerto del ISD de una donación genuina (W5-ISD-04)

Puerto de `engine/vertical_ports.py`. Un puerto recibe **hechos ya calificados** y devuelve o
una cifra con evidencia, o el hueco con su ticket. Nunca un tipo fijo ni un importe sin
procedencia: mientras el módulo no esté auditado, el término se publica `unavailable` y no se
suma.

- Ticket de referencia: `W5-ISD-04`
- Módulo: `src/isd/2026/isd_donation_reductions.catala_en.md`
- Estado de la fuente: fusionado en `main` y sin auditoría independiente nueva
- *Scopes* implicados: `Isd_transfer_and_taxable_event`, `Isd_donation_taxpayer`, `Isd_donation_taxable_base`, `IsdDonationTaxableBaseReductions`, `Isd_state_tariff_and_tax`, `Galicia_isd_tariff`, `Galicia_isd_multiplier_coefficient`, `Galicia_isd_donation_reduction_rules`

## 1. Entradas que la ruta necesita

- empobrecimiento y ánimo de liberalidad separables del negocio (arts. 618 y 619 CC)
- parentesco y edad del donante (arts. 20 y 21 ISD)
- valor de los bienes donados y cargas deducibles
- reducciones estatales y gallegas aplicables y su competencia (art. 48 Ley 22/2009)

## 2. Salidas exigidas al puerto

- base imponible y base liquidable
- tarifa estatal y tarifa gallega
- coeficiente multiplicador autonómico
- cuota íntegra, líquida y diferencial del ISD

## 3. Hueco actual

el parentesco del art. 20.6 entra como supuesto (`donee_relationship_within_allowed_degrees`) y el cierre de auditor vigente es un rechazo anterior al ADR 031

## 4. Qué lo desbloquea

pasada de auditor independiente nueva sobre W5-ISD-04 y la cadena estatal 01-03

## 5. Cómo se comporta la ruta mientras tanto

El término se publica `unavailable` con el ticket en `blocked_by`, sin importe, y el orden de
escenarios se rechaza (`Ordering.allowed` es `False`). El adaptador de `engine/vertical_total_burden.py` **no** convierte ese término en `parametrico` ni sube su
estado de cobertura: si el módulo está en `auditado`, la puerta de ADR 010 §6 sigue cerrada.
