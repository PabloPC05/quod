# Smoke conjunto de dos alternativas sintéticas (IS-07 y donación gallega)

Registro generado por `engine/vertical_joint_smoke.py`. **Nada de esto es evidencia fiscal ni
una declaración ante la AEAT**: el perfil es sintético, los módulos siguen en `pendiente` o
`auditado` y ningún término está en `validado_aeat`.

## 1. Qué se ejecuta y con qué huella

| Módulo | `sha256` del `.catala_en.md` |
| :--- | :--- |
| `Lis_taxable_base` | `fc358a99464bc72c5d4c4f16e58d49ea99e5dc241ff8bd18c60ba9831141a774` |
| `Lis_tax_rate` | `557d75c876354f969cd64edbd45e81d26eec51544c626457f0e377641f5e77ad` |
| `Galicia_isd_ordinary_liquidation` | `1c55734c9ab71e78f38bb1cf421d1b25e794f14d51f3fd710f2298f90810bfc1` |

Backend: `python` del build de Catala (`_target/python`). Comandos:

```bash
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk build
LD_LIBRARY_PATH= nix develop --command python3 engine/vertical_joint_smoke.py doc --write
```

Módulos que la ejecución toca: `Lis_taxable_base` (`LisTaxableBase`), `Lis_tax_rate`
(`LisTaxRate`) y `Galicia_isd_ordinary_liquidation` (`GaliciaIsdOrdinaryLiquidation`), que a
su vez encadena los *scope* del ISD estatal y gallego ya fusionados.

## 2. Alternativas

| Id | Nombre | Vehículo | Hecho que cambia |
| :--- | :--- | :--- | :--- |
| A | Retribución real del trabajo | la sociedad paga al socio un rendimiento del trabajo por funciones efectivas | retribución del trabajo de 40.000,00 |
| B | Donación genuina y separable del ascendiente | el ascendiente del socio le dona el mismo importe en escritura pública | donación genuina de 40.000,00 |

## 3. Términos por alternativa

| Alternativa | Actor | Ejercicio | Impuesto | Estado | Importe | Evidencia |
| :--- | :--- | :---: | :--- | :--- | ---: | :--- |
| A | sociedad_x | 2026 | impuesto_sociedades | `unavailable` | — | `Lis_taxable_base.LisTaxableBase.outcome.base_status` (pendiente); `Lis_taxable_base.LisTaxableBase.outcome.amounts.taxable_base` (pendiente); `Lis_tax_rate.LisTaxRate.single_tax_rate` (auditado) |
| A | socio_a | 2026 | irpf_autonomico | `determined` | 3.842,15 | `Galicia_tax_liability.GaliciaTaxLiability.regional_general_gross_tax` (auditado); `Galicia_tax_liability.GaliciaTaxLiability.regional_net_tax_liability` (auditado) |
| A | socio_a | 2026 | irpf_estatal | `determined` | 3.983,50 | `State_gross_tax.StateGrossTax.state_gross_tax` (auditado); `State_deductions.StateNetTaxLiability.state_net_tax_liability` (auditado) |
| A | socio_a | 2026 | isd | `not_applicable` | — | hechos del caso: retribución del trabajo, sin liberalidad (hecho) |
| B | sociedad_x | 2026 | impuesto_sociedades | `unavailable` | — | `Lis_taxable_base.LisTaxableBase.outcome.base_status` (pendiente); `Lis_taxable_base.LisTaxableBase.outcome.amounts.taxable_base` (pendiente); `Lis_tax_rate.LisTaxRate.single_tax_rate` (auditado) |
| B | socio_a | 2026 | irpf_autonomico | `determined` | 0,00 | `Galicia_tax_liability.GaliciaTaxLiability.regional_general_gross_tax` (auditado); `Galicia_tax_liability.GaliciaTaxLiability.regional_net_tax_liability` (auditado) |
| B | socio_a | 2026 | irpf_estatal | `determined` | 0,00 | `State_gross_tax.StateGrossTax.state_gross_tax` (auditado); `State_deductions.StateNetTaxLiability.state_net_tax_liability` (auditado) |
| B | socio_a | 2026 | isd | `determined` | 2.000,00 | `Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation.taxable_base` (pendiente); `Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation.taxable_base_after_reductions` (pendiente); `Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation.gross_tax` (pendiente); `Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation.tax_liability` (pendiente); `Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation.multiplier_coefficient` (pendiente) |

## 4. Magnitudes determinadas que no son una cuota

| Alternativa | Magnitud | Estado | Importe o tasa |
| :--- | :--- | :--- | ---: |
| A | impuesto_sociedades.single_tax_rate | `determined` | 1/4 |
| A | impuesto_sociedades.taxable_base | `determined` | 95.000,00 |
| B | impuesto_sociedades.single_tax_rate | `determined` | 1/4 |
| B | impuesto_sociedades.taxable_base | `determined` | 135.000,00 |
| B | isd.gross_tax | `determined` | 2.000,00 |
| B | isd.multiplier_coefficient | `determined` | 1 |
| B | isd.tax_liability | `determined` | 2.000,00 |
| B | isd.taxable_base | `determined` | 40.000,00 |
| B | isd.taxable_base_after_reductions | `determined` | 40.000,00 |

La base y el tipo del IS están determinados; la cuota no, porque ningún *scope* la publica.
Sumar estas magnitudes a una carga sería contar una base como si fuera un impuesto. Las dos
tasas de la tabla (`*.single_tax_rate` y `*.multiplier_coefficient`) son fracciones: no
tienen Δ en céntimos y por eso no aparecen en la comparación de magnitudes.

## 5. Totales

| Alternativa | Subtotal (solo lo determinado) | Total | Motivos de la ausencia de total |
| :--- | ---: | ---: | :--- |
| A | 7.825,65 | — | impuesto_sociedades de sociedad_x en 2026: unavailable |
| B | 2.000,00 | — | impuesto_sociedades de sociedad_x en 2026: unavailable |

`Total` es `Absent` mientras quede un término sin cifra: el subtotal suma solo lo
determinado y **no es comparable entre alternativas**, porque cada una determina un impuesto
distinto (el IRPF en A, el ISD en B) y la cuota del IS falta en las dos.

## 6. Comparación

Equivalencia económica **por hechos**: no.

- caja de sociedad_x en 2026: -40.000,00 en A frente a 0,00 en B
- el canal del dinero no coincide: nomina frente a donacion

| Impuesto | Actor | Ejercicio | A | B | Δ | Estado | Motivo cuando no hay Δ |
| :--- | :--- | :---: | ---: | ---: | ---: | :--- | :--- |
| impuesto_sociedades | sociedad_x | 2026 | — | — | — | `unavailable` | sin Δ de cuota porque falta un importe en A: unavailable; B: unavailable; una ausencia no se lee como cero |
| irpf_autonomico | socio_a | 2026 | 3.842,15 | 0,00 | -3.842,15 | `determined` |  |
| irpf_estatal | socio_a | 2026 | 3.983,50 | 0,00 | -3.983,50 | `determined` |  |
| isd | socio_a | 2026 | — | 2.000,00 | — | `unavailable` | sin Δ de cuota porque falta un importe en A: not_applicable; una ausencia no se lee como cero |

| Magnitud determinada | A | B | Δ |
| :--- | ---: | ---: | ---: |
| impuesto_sociedades.taxable_base | 95.000,00 | 135.000,00 | 40.000,00 |
| isd.gross_tax | — | 2.000,00 | — |
| isd.tax_liability | — | 2.000,00 | — |
| isd.taxable_base | — | 40.000,00 | — |
| isd.taxable_base_after_reductions | — | 40.000,00 | — |

El orden no procede: `Ordering.allowed` es `False` en las dos alternativas.

## 7. Límites

- ningún módulo está en `validado_aeat`: el smoke publica el estado de `docs/COVERAGE.md` tal cual
- la cuota del IS no se calcula: no hay *scope* que multiplique la base por el tipo y aquí no se hace en Python
- la cuota del ISD es la del adaptador gallego con el sujeto pasivo del art. 5.b) como hecho; `W5-ISD-02` sigue `pendiente` y no se usa como acreditación del contribuyente
- la corrección del IS es una entrada de prueba, no la salida de su ticket `W4-IS-03`
- el perfil es sintético y genérico; no hay datos de personas ni sociedades reales
- el smoke no emite una `Recommendation` ni ordena las dos alternativas
