# Smoke conjunto de dos hechos sintéticos (IS-07 y donación gallega)

Registro generado por `engine/vertical_joint_smoke.py`. **Nada de esto es evidencia fiscal ni
una declaración ante la AEAT**: el perfil es sintético, los módulos siguen en `pendiente` o
`auditado` y ningún término está en `validado_aeat`.

## 1. Qué se ejecuta y con qué huella

| Módulo | `sha256` del `.catala_en.md` |
| :--- | :--- |
| `Lis_taxable_base` | `92917b7e9450eb6cde8c70af68bcf8a6e8f51f8dd1765b9d134f18a33fc2317a` |
| `Lis_tax_rate` | `557d75c876354f969cd64edbd45e81d26eec51544c626457f0e377641f5e77ad` |
| `Lis_gross_tax` | `2bea872f634c741e67512c1f9901e4539aa48f7412fa18eaf57f3daacd184fcf` |
| `Lis_net_tax` | `d7a5059f24710ab64cb5cc3d262408f59db4aaf04e369266988965d7daca5d7e` |
| `Galicia_isd_ordinary_liquidation` | `1c55734c9ab71e78f38bb1cf421d1b25e794f14d51f3fd710f2298f90810bfc1` |

Backend: `python` del build de Catala (`_target/python`). Comandos:

```bash
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk build
LD_LIBRARY_PATH= nix develop --command python3 engine/vertical_joint_smoke.py doc --write
```

Módulos que la ejecución toca: `Lis_taxable_base` (`LisTaxableBase`), `Lis_tax_rate`
(`LisTaxRate`), `Lis_gross_tax` (`LisGrossTax`) y `Lis_net_tax` (`LisNetTax`) en el IS, y
`Galicia_isd_ordinary_liquidation` (`GaliciaIsdOrdinaryLiquidation`), que a su vez encadena
los *scope* del ISD estatal y gallego ya fusionados.

## 2. Dos hechos distintos, no dos opciones del mismo hecho

A y B **no** son alternativas equivalentes ni opciones recomendadas: son dos hechos distintos
que este registro compara para publicar qué determina cada uno. En A la sociedad retribuye
trabajo real (canal nómina): paga salario y cotización, y el socio declara rendimiento del
trabajo en el IRPF. En B hay una liberalidad de un ascendiente (canal donación): la sociedad
no paga nada y el socio tributa por el ISD de la donación. Cambia quién entrega el dinero,
cambia la caja de la sociedad y cambia el impuesto que grava la renta. Nada de esto es una
recomendación: el registro no ordena y no emite `Recommendation`.

| Id | Nombre | Vehículo | Hecho que cambia |
| :--- | :--- | :--- | :--- |
| A | Retribución real del trabajo | la sociedad paga al socio un rendimiento del trabajo por funciones efectivas | retribución del trabajo de 40.000,00 |
| B | Donación genuina y separable del ascendiente | el ascendiente del socio le dona el mismo importe en escritura pública | donación genuina de 40.000,00 |

## 3. Términos por alternativa

| Alternativa | Actor | Ejercicio | Impuesto | Estado | Importe | Evidencia |
| :--- | :--- | :---: | :--- | :--- | ---: | :--- |
| A | sociedad_x | 2026 | impuesto_sociedades | `determined` | 20.609,99 | `Lis_taxable_base.LisTaxableBase.outcome.base_status` (pendiente); `Lis_taxable_base.LisTaxableBase.outcome.amounts.taxable_base` (pendiente); `Lis_tax_rate.LisTaxRate.single_tax_rate` (auditado); `Lis_gross_tax.LisGrossTax.outcome.gross_tax` (pendiente); `Lis_net_tax.LisNetTax.outcome.net_tax` (pendiente) |
| A | socio_a | 2026 | irpf_autonomico | `determined` | 3.742,78 | `Galicia_tax_liability.GaliciaTaxLiability.regional_general_gross_tax` (auditado); `Galicia_tax_liability.GaliciaTaxLiability.regional_net_tax_liability` (auditado) |
| A | socio_a | 2026 | irpf_estatal | `determined` | 3.883,59 | `State_gross_tax.StateGrossTax.state_gross_tax` (auditado); `State_deductions.StateNetTaxLiability.state_net_tax_liability` (auditado) |
| A | socio_a | 2026 | isd | `not_applicable` | — | hechos del caso: retribución del trabajo, sin liberalidad (hecho) |
| B | sociedad_x | 2026 | impuesto_sociedades | `determined` | 33.750,00 | `Lis_taxable_base.LisTaxableBase.outcome.base_status` (pendiente); `Lis_taxable_base.LisTaxableBase.outcome.amounts.taxable_base` (pendiente); `Lis_tax_rate.LisTaxRate.single_tax_rate` (auditado); `Lis_gross_tax.LisGrossTax.outcome.gross_tax` (pendiente); `Lis_net_tax.LisNetTax.outcome.net_tax` (pendiente) |
| B | socio_a | 2026 | irpf_autonomico | `determined` | 0,00 | `Galicia_tax_liability.GaliciaTaxLiability.regional_general_gross_tax` (auditado); `Galicia_tax_liability.GaliciaTaxLiability.regional_net_tax_liability` (auditado) |
| B | socio_a | 2026 | irpf_estatal | `determined` | 0,00 | `State_gross_tax.StateGrossTax.state_gross_tax` (auditado); `State_deductions.StateNetTaxLiability.state_net_tax_liability` (auditado) |
| B | socio_a | 2026 | isd | `determined` | 2.000,00 | `Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation.taxable_base` (pendiente); `Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation.taxable_base_after_reductions` (pendiente); `Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation.gross_tax` (pendiente); `Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation.tax_liability` (pendiente); `Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation.multiplier_coefficient` (pendiente) |

Flujos de caja que **no** se suman a la carga (`counted_in_burden = False`):

| Alternativa | Actor | Ejercicio | Concepto | Importe | Detalle |
| :--- | :--- | :---: | :--- | ---: | :--- |
| A | socio_a | 2026 | cotizacion_ss | 2.540,04 | art. 19.2.a LIRPF: la aportación del trabajador ya está dentro del rendimiento neto del trabajo (base del art. 148 de 3333.33 con la tabla declarada (NO oficial): tabla sintética del perfil: la tabla oficial de bases y tipos de 2026 no está en sources/ (ADR 016 §1)) |
| A | sociedad_x | 2026 | cotizacion_ss | 12.560,04 | art. 145.1 LGSS: aportación del empresario; es coste de la sociedad y no carga del socio (base del art. 148 de 3333.33 con la tabla declarada (NO oficial): tabla sintética del perfil: la tabla oficial de bases y tipos de 2026 no está en sources/ (ADR 016 §1)) |

El coste real de la Seguridad Social se cuenta **una sola vez**: en A la aportación del
empresario es coste de la sociedad y la del trabajador ya está dentro del rendimiento neto
del trabajo (art. 19.2.a LIRPF). Las dos las calculan `Ss_general_regime_contribution_base`
y `Ss_contribution_quota` con los hechos del perfil y su tabla declarada; el flujo existe
para que la caja se vea, no para sumarse otra vez.

La aportación del empresario **no está dentro de la caja declarada** de la sociedad.
La firma económica del hecho declara el salario y no la cuota —es la caja que compara
la sección 7—, porque la cuota la calculan los módulos y su importe no es un dato de
la firma. Se paga **además** del salario bruto: en A
el coste en caja de la sociedad es 40.000,00 de salario más
12.560,04 de aportación patronal, 52.560,04 en total, y no el salario solo. Es coste
de la sociedad y no carga del socio, así que no entra en el subtotal ni en el total
de la sección 5; y como gasto de personal contabilizado del ejercicio baja la base
imponible del IS (sección 4), donde se cuenta una sola vez.

## 4. Magnitudes determinadas que no son una cuota

| Alternativa | Magnitud | Estado | Importe o tasa |
| :--- | :--- | :--- | ---: |
| A | impuesto_sociedades.cuota_integra | `determined` | 20.609,99 |
| A | impuesto_sociedades.cuota_liquida | `determined` | 20.609,99 |
| A | impuesto_sociedades.single_tax_rate | `determined` | 1/4 |
| A | impuesto_sociedades.taxable_base | `determined` | 82.439,96 |
| B | impuesto_sociedades.cuota_integra | `determined` | 33.750,00 |
| B | impuesto_sociedades.cuota_liquida | `determined` | 33.750,00 |
| B | impuesto_sociedades.single_tax_rate | `determined` | 1/4 |
| B | impuesto_sociedades.taxable_base | `determined` | 135.000,00 |
| B | isd.gross_tax | `determined` | 2.000,00 |
| B | isd.multiplier_coefficient | `determined` | 1 |
| B | isd.tax_liability | `determined` | 2.000,00 |
| B | isd.taxable_base | `determined` | 40.000,00 |
| B | isd.taxable_base_after_reductions | `determined` | 40.000,00 |

La base imponible, la cuota íntegra del art. 30.1 y la cuota líquida ordinaria del art. 30.2
están determinadas en las dos alternativas, porque el hecho sintético acredita el caso nulo de
bonificaciones y deducciones. Sumar estas magnitudes a una carga sería contar una base como si
fuera un impuesto, y contar la líquida ordinaria como la cuota a ingresar: la diferencial y los
pagos a cuenta no están publicados. Las tasas de la
tabla (`*.single_tax_rate`, `*.applicable_scale.*_rate` y `*.multiplier_coefficient`) son
fracciones: no tienen Δ en céntimos y por eso no aparecen en la comparación de magnitudes.
Con una cifra de negocios de 1.200.000,00 la escala del art. 29.1 no entra
(el umbral del millón es estricto) y el tipo único del 25 por ciento es el del ejercicio, no
un valor testigo.

La base del art. 10 no se publica sin decir de dónde sale. El hecho declara el resultado
contable del ejercicio **antes** de la aportación patronal, porque la cuota la calculan los
módulos de cotización y no es un dato de la firma; la ruta la contabiliza como gasto de
personal devengado en el mismo ejercicio y la resta antes de las correcciones (arts. 10.3,
11.1 y 11.3.1.º LIS). No está en ninguna letra de la lista cerrada de no deducibles del
art. 15 LIS, así que baja la base:

| Alternativa | Resultado contable declarado (antes de la cuota patronal) | Aportación patronal contabilizada | Correcciones certificadas (W4-IS-03) | Base del art. 10 |
| :--- | ---: | ---: | ---: | ---: |
| A | 90.000,00 | -12.560,04 | 5.000,00 | 82.439,96 |
| B | 130.000,00 | — | 5.000,00 | 135.000,00 |

Es el mismo importe que la fila de caja de la sección 3: la cuota se cuenta una vez como
gasto —que minora la base— y ninguna vez más como término de carga. Si no se contabilizara,
la base del art. 10 sería mayor y el coste que el registro publica como flujo no habría
entrado en el impuesto; por eso la composición va entera y el registro la comprueba
aritméticamente al ejecutarse (`_check_company_base_composition`).

## 5. Subtotal y total

| Alternativa | Subtotal (solo lo determinado) | Total | Motivos de la ausencia de total |
| :--- | ---: | ---: | :--- |
| A | 28.236,36 | — | el perímetro es parcial: faltan cuota líquida mínima del art. 30 bis y bonificaciones y deducciones del art. 30.2, cuota diferencial del IS, pagos a cuenta y retenciones, cuota marginal de Seguridad Social (RETA y Régimen General), IVA, el donante como contribuyente, cuota líquida y cuota diferencial del ISD, IP/ITSGF, ITPAJD y tributos locales; el subtotal no es la carga total |
| B | 35.750,00 | — | el perímetro es parcial: faltan cuota líquida mínima del art. 30 bis y bonificaciones y deducciones del art. 30.2, cuota diferencial del IS, pagos a cuenta y retenciones, cuota marginal de Seguridad Social (RETA y Régimen General), IVA, el donante como contribuyente, cuota líquida y cuota diferencial del ISD, IP/ITSGF, ITPAJD y tributos locales; el subtotal no es la carga total |

El **total** es `Absent` (`None`) mientras el perímetro no esté cerrado o quede un término
sin cifra: un hueco no es un cero y una suma de lo presente no es la carga total. El
**subtotal** suma solo lo determinado, se llama subtotal y **no es comparable
entre alternativas**: cada una determina un impuesto distinto (el IRPF en A, el ISD en B) y
la cuota diferencial del IS falta en las dos.

## 6. Perímetro: parcial a propósito

Este smoke **no** mide la carga completa del caso y no la presenta como si lo fuera. Lo que
queda fuera, y por qué el total no se publica:

| Pieza fuera del perímetro | Por qué no está |
| :--- | :--- |
| cuota líquida mínima del art. 30 bis y bonificaciones y deducciones del art. 30.2 | la ruta solo publica la líquida ordinaria cuando el hecho acredita que no procede ninguna bonificación ni deducción y que la entidad no tributa al art. 30 bis; el resto del art. 30.2 no está modelado |
| cuota diferencial del IS, pagos a cuenta y retenciones | arts. 17, 40 y 41: ningún *scope* los publica, así que la cuota líquida determinada no es la cuota a ingresar y no se suma como si lo fuera |
| cuota marginal de Seguridad Social (RETA y Régimen General) | W4-SS-02, W4-SS-03 y W4-SS-07 siguen `pendiente`: la cuota marginal de una revisión de la base no se calcula. Lo que ya está determinado no es un término de carga y por eso tampoco entra en el subtotal: la aportación del trabajador está dentro del rendimiento neto del trabajo y la del empresario es coste de la sociedad, que se publica como flujo, se paga además del salario bruto y baja la base del art. 10 LIS (sección 4) |
| IVA | el perímetro del smoke no contiene entregas de bienes ni prestaciones de servicios, y los módulos de deducción siguen en esqueleto |
| el donante como contribuyente | el donante del hecho B no es actor de este perímetro: el smoke no le liquida el ISD ni declara por él |
| cuota líquida y cuota diferencial del ISD | el adaptador gallego no aplica deducciones ni retenciones propias del impuesto |
| IP/ITSGF, ITPAJD y tributos locales | los hechos no acreditan patrimonio, inmuebles ni actividad sujeta a esos tributos |

## 7. Comparación

Equivalencia económica **por hechos**: no.

- caja de sociedad_x en 2026: -40.000,00 en A frente a 0,00 en B
- el canal del dinero no coincide: nomina frente a donacion

La caja de la sociedad que compara esta sección es la **declarada** en la firma del hecho:
el salario. En A la sociedad paga además la aportación
patronal que calculan los módulos (12.560,04), que no forma parte de
esa firma. El flujo de caja de la sociedad es -52.560,04,
no -40.000,00: esa parte es coste de la sociedad y no carga del socio, y no se
cuenta dos veces. Ese coste tampoco queda fuera del impuesto: baja la base del art. 10
(sección 4), y por eso la diferencia de base entre las dos alternativas es el coste en
caja completo de la sociedad y no el salario.

| Impuesto | Actor | Ejercicio | A | B | Δ | Estado | Motivo cuando no hay Δ |
| :--- | :--- | :---: | ---: | ---: | ---: | :--- | :--- |
| impuesto_sociedades | sociedad_x | 2026 | 20.609,99 | 33.750,00 | 13.140,01 | `determined` |  |
| irpf_autonomico | socio_a | 2026 | 3.742,78 | 0,00 | -3.742,78 | `determined` |  |
| irpf_estatal | socio_a | 2026 | 3.883,59 | 0,00 | -3.883,59 | `determined` |  |
| isd | socio_a | 2026 | — | 2.000,00 | — | `unavailable` | sin Δ de cuota porque falta un importe en A: not_applicable; una ausencia no se lee como cero |

| Magnitud determinada | A | B | Δ |
| :--- | ---: | ---: | ---: |
| impuesto_sociedades.cuota_integra | 20.609,99 | 33.750,00 | 13.140,01 |
| impuesto_sociedades.cuota_liquida | 20.609,99 | 33.750,00 | 13.140,01 |
| impuesto_sociedades.taxable_base | 82.439,96 | 135.000,00 | 52.560,04 |
| isd.gross_tax | — | 2.000,00 | — |
| isd.tax_liability | — | 2.000,00 | — |
| isd.taxable_base | — | 40.000,00 | — |
| isd.taxable_base_after_reductions | — | 40.000,00 | — |

El orden no procede: `Ordering.allowed` es `False` en las dos alternativas, y la comparación
no declara equivalencia entre dos hechos distintos.

## 8. Límites

- ningún módulo está en `validado_aeat`: el smoke publica el estado de `docs/COVERAGE.md` tal cual
- la cuota íntegra del IS (art. 30.1) y la líquida ordinaria del art. 30.2 se publican solo en el caso acreditado nulo de bonificaciones y deducciones; las bonificaciones, las deducciones, la cuota líquida mínima del art. 30 bis, la cuota diferencial y los pagos a cuenta no están modelados, así que la líquida publicada no es la cuota a ingresar
- el perímetro es **deliberadamente parcial**: faltan la cuota diferencial del IS, los pagos a cuenta, la cuota marginal de Seguridad Social, el IVA, el donante como contribuyente del ISD y la cuota líquida del ISD, así que el total de cada alternativa es `Absent` aunque todos los términos presentes estén determinados, y el subtotal no es la carga completa
- la cuota del ISD es la del adaptador gallego con el sujeto pasivo del art. 5.b) como hecho; `W5-ISD-02` sigue `pendiente` y no se usa como acreditación del contribuyente
- la corrección del IS es una entrada de prueba, no la salida de su ticket `W4-IS-03`
- el coste real de la Seguridad Social se cuenta una sola vez: la aportación del empresario es coste de la sociedad, se paga además del salario bruto —la caja declarada de la firma del hecho no la contiene— y baja la base del art. 10 LIS como gasto de personal devengado y contabilizado en el ejercicio (arts. 10.3 y 11.3.1.º LIS, con el art. 15 como lista cerrada de no deducibles), y la del trabajador ya está dentro del rendimiento neto (art. 19.2.a LIRPF); ninguna de las dos se suma otra vez como término de carga
- el resultado contable que declara el hecho es posterior al salario y anterior a la aportación patronal, que la calculan los módulos: la composición de la base imponible —resultado declarado, cuota patronal contabilizada y correcciones— se publica entera en la sección 4 para que ninguna de esas piezas se lea como el resultado contable formal del ejercicio
- el perfil es sintético y genérico; no hay datos de personas ni sociedades reales
- el smoke no emite una `Recommendation`, no ordena y no presenta A y B como alternativas equivalentes: son dos hechos distintos (retribución de trabajo frente a liberalidad de un ascendiente), con caja y canal distintos
