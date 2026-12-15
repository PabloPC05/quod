# Matriz de huecos de la ruta vertical (Pazos)

Generado por `python3 engine/vertical_cli.py gaps --markdown`. No editar a mano: el test
`tests/engine/test_vertical_contract.py` compara este texto con el fichero.

| Hueco | Tema | Tickets | Estado de la fuente | Bloquea | Qué hace la ruta | Qué lo desbloquea |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| G-01 | Base imponible y renta por período del Impuesto sobre Sociedades | W4-IS-07 | `pendiente` | impuesto_sociedades | el término entra por `UnavailableCompanyTaxPort` con el hueco del contrato; nunca como un tipo fijo del 25 % | ADR con base de renta separada y una entrada por período, recongelado de la `catala-metadata` y Oracle nuevo ciego |
| G-02 | Cuota del ISD de una donación genuina | W5-ISD-01, W5-ISD-02, W5-ISD-03, W5-ISD-04, W5-ISD-GA-01 | `pendiente` | isd | la donación se cae por admisibilidad si el acto no es separable; si lo es, la cuota va por `UnavailableGiftTaxPort` y el parentesco del art. 20.6 no se supone | cerrar W5-ISD-02 y la reducción gallega W5-ISD-GA-01, más una pasada de auditor independiente nueva sobre W5-ISD-04 |
| G-03 | Interés de demora de la regularización | W6-LGT-01, W6-LGT-07 | `pendiente` | regularizacion | S6 se admite como escenario, pero su coste completo no se publica: sin interés no hay comparación con los demás | W6-LGT-07 en verificación y después el cálculo del art. 26 LGT |
| G-04 | Reparto por períodos de la renta del art. 14.2.d) | W1-01 | `auditado` | irpf_estatal, irpf_autonomico | `TemporalImputation` publica la condición del aplazamiento y la fecha de imputación, pero no el importe de cada período: la ruta no prorratea por su cuenta | una salida de renta imputable por período en el contrato del art. 14.2.d) o el reparto declarado como hecho con su prueba |
| G-05 | Cotizaciones sociales marginales (RETA y Régimen General) | W4-SS-02, W4-SS-03, W4-SS-07 | `pendiente` | cotizaciones_ss | la cotización aplicada al hecho entra como gasto del trabajo ya dentro del rendimiento neto; la cuota marginal no se estima | cerrar `ss_reta_contribution`, `ss_reta_annual_regularisation` y `ss_autonomo_societario` |
| G-06 | Puerta de procedencia del contrato de carga total | ADR-010 | `no declarado en docs/COVERAGE.md` | carga_total | `total_burden` solo admite `catala` con `validado_aeat`; la ruta no rebaja la puerta: el adaptador se niega a publicar y lista lo que falta | cerrar la Wave Gate 3 del IRPF (≥ 15 golden, fuzzing y diferencial) o un ADR que cambie la puerta, cosa que esta ruta no hace |
| G-07 | IVA deducible y criterio de caja del canal factura | W4-IVA-04, W4-IVA-08 | `pendiente` | iva | el IVA repercutido recuperable se publica como flujo, nunca como coste; el canal factura queda condicionado a su módulo | cerrar `iva_deduction_right` y `iva_cash_basis_accrual` |
| G-08 | Golden oficial de Sociedades y de ISD | W4-IS-06, W5-ISD-05 | `auditado` | impuesto_sociedades, isd | sin golden del impuesto no hay `validado_aeat` y, por G-06, tampoco término `catala` en el informe de carga total | localizar el manual o los casos publicados del impuesto, archivarlos con su SHA-256 y decidir si entran en `sources/MANIFEST.json` |
| G-09 | Coste de caja del aplazamiento | W6-LGT-01 | `no declarado en docs/COVERAGE.md` | orden | S1 y S3 tienen el mismo resultado económico con distinto reparto temporal: la ruta publica la diferencia y **no ordena** mientras el tiempo no cueste nada | tipo de descuento declarado como hecho o interés de demora del art. 26 LGT |
| G-10 | Carga de la sociedad en dividendos, reducción de capital y autocartera | W4-LSC-03, W4-LSC-04, W4-LSC-07 | `auditado` | irpf_estatal, impuesto_sociedades | S7 no entra: sin hechos de caja por dividendos y sin la carga de la sociedad no hay resultado económico equivalente que comparar | cerrar los módulos de LSC y la base del IS de G-01 |

Los estados se leen de `docs/COVERAGE.md` en el momento de generar la tabla: `auditado` es
el techo actual y ninguna fila está en `validado_aeat`. Un hueco no se cierra bajando la
puerta de procedencia, sino con el módulo auditado y su *golden*.
