# Ejecución conjunta por actor y ejercicio (persona física, sociedad y donante)

Registro generado por `engine/vertical_joint_actors.py`. **Nada de esto es evidencia fiscal ni una declaración ante la AEAT**: el perfil es sintético, ningún módulo está en `validado_aeat` y la ejecución no ordena ni recomienda.

## 1. Qué se compara

La **misma operación** —retribución real del trabajo más donación genuina y separable del
ascendiente— declarada en los dos ejercicios del horizonte y publicada por actor y ejercicio:

| Actor | Tipo | Residencia |
| :--- | :--- | :--- |
| `socio_a` | persona_fisica | GA |
| `sociedad_x` | sociedad | comun |
| `donante_d` | persona_fisica | GA |

Ejercicios: 2026, 2027; con instantánea normativa fijada: 2026 (`sources/MANIFEST.json`); con hechos declarados para liquidar: 2026 (`DECLARED_FACT_EXERCISES`). La instantánea habilita el ejercicio; los hechos lo liquidan.

Devengo declarado de la donación: 2026-06-30 (art. 24.2 ISD). La fila de 2027 de la caja repite la misma operación en el horizonte —no es una segunda donación— y el término `isd` solo se liquida en el ejercicio de su devengo.

No hay dos opciones del mismo hecho: el eje es `(actor, ejercicio)` y por eso no hay nada que ordenar.

## 2. Huellas de la ejecución

| Dato | Valor |
| :--- | :--- |
| *commit* | `9a403ed2b958c0847494aa8a1df7514911bcbeba` |
| backend | `python` |
| *build* | `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk build` |
| `sha256` de `Galicia_isd_ordinary_liquidation` | `1c55734c9ab71e78f38bb1cf421d1b25e794f14d51f3fd710f2298f90810bfc1` |
| `sha256` de `Lis_gross_tax` | `2bea872f634c741e67512c1f9901e4539aa48f7412fa18eaf57f3daacd184fcf` |
| `sha256` de `Lis_net_tax` | `d7a5059f24710ab64cb5cc3d262408f59db4aaf04e369266988965d7daca5d7e` |
| `sha256` de `Lis_tax_rate` | `557d75c876354f969cd64edbd45e81d26eec51544c626457f0e377641f5e77ad` |
| `sha256` de `Lis_taxable_base` | `92917b7e9450eb6cde8c70af68bcf8a6e8f51f8dd1765b9d134f18a33fc2317a` |

## 3. Caja declarada y su valor actual neto

Tipo de descuento **declarado**: 3/50 (flujo al cierre del ejercicio, base 2026). Es un supuesto del perfil sintético, no un tipo del BOE. Aritmética exacta y un solo redondeo al final, a céntimos.

| Actor | Ejercicio | Concepto | Importe | Signo |
| :--- | :---: | :--- | ---: | :--- |
| `socio_a` | 2026 | `salario_bruto` | 40.000,00 | entra |
| `sociedad_x` | 2026 | `salario_y_cotizacion` | 42.000,00 | sale |
| `donante_d` | 2026 | `donacion_entregada` | 40.000,00 | sale |
| `socio_a` | 2027 | `salario_bruto` | 40.000,00 | entra |
| `sociedad_x` | 2027 | `salario_y_cotizacion` | 42.000,00 | sale |
| `donante_d` | 2027 | `donacion_entregada` | 40.000,00 | sale |

| Actor | 2026 | 2027 | NVP (caja) | Estado |
| :--- | ---: | ---: | ---: | :--- |
| `socio_a` | 40.000,00 | 40.000,00 | 77.735,85 | `determined` |
| `sociedad_x` | -42.000,00 | -42.000,00 | -81.622,64 | `determined` |
| `donante_d` | -40.000,00 | -40.000,00 | -77.735,85 | `determined` |

La NVP se calcula solo si la caja de **todos** los ejercicios del horizonte está declarada;
una serie incompleta no produce número. La caja no incluye cuotas: las cuotas son la otra
serie y no se restan de aquí.

## 4. NVP de la carga: por qué no se publica

| Actor | NVP (carga) | Estado | Motivo |
| :--- | ---: | :--- | :--- |
| `socio_a` | — | `unavailable` | sin NVP de la carga: falta el valor de 2026, 2027 en el horizonte; un hueco no se descuenta como cero |
| `sociedad_x` | — | `unavailable` | sin NVP de la carga: falta el valor de 2026, 2027 en el horizonte; un hueco no se descuenta como cero |
| `donante_d` | — | `unavailable` | sin NVP de la carga: falta el valor de 2026, 2027 en el horizonte; un hueco no se descuenta como cero |

La serie de carga es el **total** por ejercicio: mientras el total no se publique (perímetro
parcial), la NVP de la carga tampoco, y no se sustituye por la suma de lo determinado.

## 5. Términos por actor y ejercicio

| Actor | Ejercicio | Impuesto | Estado | Importe | Evidencia |
| :--- | :---: | :--- | :--- | ---: | :--- |
| `socio_a` | 2026 | irpf_estatal | `determined` | 3.983,50 | `src/lirpf/2026/state_gross_tax.catala_en.md.StateGrossTax.state_gross_tax` (auditado); `src/lirpf/2026/state_deductions.catala_en.md.StateNetTaxLiability.state_net_tax_liability` (auditado) |
| `socio_a` | 2026 | irpf_autonomico | `determined` | 3.842,15 | `src/ccaa/2026/galicia/galicia_tax_liability.catala_en.md.GaliciaTaxLiability.regional_general_gross_tax` (auditado); `src/ccaa/2026/galicia/galicia_tax_liability.catala_en.md.GaliciaTaxLiability.regional_net_tax_liability` (auditado) |
| `socio_a` | 2026 | isd | `determined` | 2.000,00 | `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md.GaliciaIsdOrdinaryLiquidation.taxable_base` (pendiente); `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md.GaliciaIsdOrdinaryLiquidation.taxable_base_after_reductions` (pendiente); `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md.GaliciaIsdOrdinaryLiquidation.gross_tax` (pendiente); `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md.GaliciaIsdOrdinaryLiquidation.tax_liability` (pendiente); `src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md.GaliciaIsdOrdinaryLiquidation.multiplier_coefficient` (pendiente) |
| `sociedad_x` | 2026 | impuesto_sociedades | `determined` | 23.750,00 | `src/lis/2026/lis_taxable_base.catala_en.md.LisTaxableBase.outcome.base_status` (pendiente); `src/lis/2026/lis_taxable_base.catala_en.md.LisTaxableBase.outcome.amounts.taxable_base` (pendiente); `src/lis/2026/lis_tax_rate.catala_en.md.LisTaxRate.single_tax_rate` (auditado); `src/lis/2026/lis_gross_tax.catala_en.md.LisGrossTax.outcome.gross_tax` (pendiente); `src/lis/2026/lis_net_tax.catala_en.md.LisNetTax.outcome.net_tax` (pendiente) |
| `donante_d` | 2026 | isd | `not_applicable` | — | hechos del caso: donación de dinero del ascendiente al socio; devengo declarado de la donación: 2026-06-30 |
| `socio_a` | 2027 | irpf_estatal | `unavailable` | — | el modelo de Catala fijado en `sources/MANIFEST.json` es la redacción de 2026: no hay *scopes* del ejercicio 2027, así que no se ejecuta la ley de 2026 como si fuera la de 2027 ni se copia la cifra del ejercicio anterior |
| `socio_a` | 2027 | irpf_autonomico | `unavailable` | — | el modelo de Catala fijado en `sources/MANIFEST.json` es la redacción de 2026: no hay *scopes* del ejercicio 2027, así que no se ejecuta la ley de 2026 como si fuera la de 2027 ni se copia la cifra del ejercicio anterior |
| `socio_a` | 2027 | isd | `unavailable` | — | el modelo de Catala fijado en `sources/MANIFEST.json` es la redacción de 2026: no hay *scopes* del ejercicio 2027, así que no se ejecuta la ley de 2026 como si fuera la de 2027 ni se copia la cifra del ejercicio anterior |
| `sociedad_x` | 2027 | impuesto_sociedades | `unavailable` | — | el modelo de Catala fijado en `sources/MANIFEST.json` es la redacción de 2026: no hay *scopes* del ejercicio 2027, así que no se ejecuta la ley de 2026 como si fuera la de 2027 ni se copia la cifra del ejercicio anterior |
| `donante_d` | 2027 | isd | `unavailable` | — | el modelo de Catala fijado en `sources/MANIFEST.json` es la redacción de 2026: no hay *scopes* del ejercicio 2027, así que no se ejecuta la ley de 2026 como si fuera la de 2027 ni se copia la cifra del ejercicio anterior |

## 6. Subtotal y total

| Actor | Ejercicio | Subtotal (solo lo determinado) | Total | Bloqueos | Nota |
| :--- | :---: | ---: | ---: | :--- | :--- |
| `socio_a` | 2026 | 9.825,65 | — | el perímetro es parcial: falta la instantánea normativa del ejercicio 2027, cuota líquida mínima del art. 30 bis y bonificaciones y deducciones del art. 30.2, pagos a cuenta y retenciones del IS (cuota a ingresar), cuota marginal de Seguridad Social (RETA y Régimen General), IVA, deducciones y bonificaciones del ISD (la cuota tributaria a ingresar), IP/ITSGF, ITPAJD y tributos locales; el subtotal no es la carga total | — |
| `sociedad_x` | 2026 | 23.750,00 | — | el perímetro es parcial: falta la instantánea normativa del ejercicio 2027, cuota líquida mínima del art. 30 bis y bonificaciones y deducciones del art. 30.2, pagos a cuenta y retenciones del IS (cuota a ingresar), cuota marginal de Seguridad Social (RETA y Régimen General), IVA, deducciones y bonificaciones del ISD (la cuota tributaria a ingresar), IP/ITSGF, ITPAJD y tributos locales; el subtotal no es la carga total | — |
| `donante_d` | 2026 | 0,00 | — | el perímetro es parcial: falta la instantánea normativa del ejercicio 2027, cuota líquida mínima del art. 30 bis y bonificaciones y deducciones del art. 30.2, pagos a cuenta y retenciones del IS (cuota a ingresar), cuota marginal de Seguridad Social (RETA y Régimen General), IVA, deducciones y bonificaciones del ISD (la cuota tributaria a ingresar), IP/ITSGF, ITPAJD y tributos locales; el subtotal no es la carga total | no hay ningún término determinado: el 0,00 del subtotal no es una cuota cero, es la ausencia de términos sumables |
| `socio_a` | 2027 | 0,00 | — | irpf_estatal de socio_a en 2027: unavailable; irpf_autonomico de socio_a en 2027: unavailable; isd de socio_a en 2027: unavailable; el perímetro es parcial: falta la instantánea normativa del ejercicio 2027, cuota líquida mínima del art. 30 bis y bonificaciones y deducciones del art. 30.2, pagos a cuenta y retenciones del IS (cuota a ingresar), cuota marginal de Seguridad Social (RETA y Régimen General), IVA, deducciones y bonificaciones del ISD (la cuota tributaria a ingresar), IP/ITSGF, ITPAJD y tributos locales; el subtotal no es la carga total | no hay ningún término determinado: el 0,00 del subtotal no es una cuota cero, es la ausencia de términos sumables |
| `sociedad_x` | 2027 | 0,00 | — | impuesto_sociedades de sociedad_x en 2027: unavailable; el perímetro es parcial: falta la instantánea normativa del ejercicio 2027, cuota líquida mínima del art. 30 bis y bonificaciones y deducciones del art. 30.2, pagos a cuenta y retenciones del IS (cuota a ingresar), cuota marginal de Seguridad Social (RETA y Régimen General), IVA, deducciones y bonificaciones del ISD (la cuota tributaria a ingresar), IP/ITSGF, ITPAJD y tributos locales; el subtotal no es la carga total | no hay ningún término determinado: el 0,00 del subtotal no es una cuota cero, es la ausencia de términos sumables |
| `donante_d` | 2027 | 0,00 | — | isd de donante_d en 2027: unavailable; el perímetro es parcial: falta la instantánea normativa del ejercicio 2027, cuota líquida mínima del art. 30 bis y bonificaciones y deducciones del art. 30.2, pagos a cuenta y retenciones del IS (cuota a ingresar), cuota marginal de Seguridad Social (RETA y Régimen General), IVA, deducciones y bonificaciones del ISD (la cuota tributaria a ingresar), IP/ITSGF, ITPAJD y tributos locales; el subtotal no es la carga total | no hay ningún término determinado: el 0,00 del subtotal no es una cuota cero, es la ausencia de términos sumables |

El **total** es `Absent` (`None`) mientras el perímetro no esté cerrado o quede un término sin
cifra: un hueco no es un cero y la suma de lo presente no es la carga total. El **subtotal**
suma solo lo determinado y no se presenta como carga.

La columna «Nota» publica el `BurdenPosition.note` de cada fila: un subtotal de 0,00 sin ningún
término determinado lo dice ahí, para que no se lea como una cuota cero.

## 7. Delta contra el baseline real de `main`

Baseline: `engine/vertical_joint_smoke.py` (alternativas A y B), ejecutado tal cual.

| Dato | Valor |
| :--- | :--- |
| ref de `main` usada | `origin/main` |
| *commit* de `main` | `6a076f2ffcbe2ed5121dc0840d36d3fdd8596275` |
| *blob* local de `engine/vertical_joint_smoke.py` | `5d4f4027cea07f4d70c92b1c60c9cfaae098ed59` |
| *blob* en `main` | `5d4f4027cea07f4d70c92b1c60c9cfaae098ed59` |
| ¿baseline sin cambios desde `main`? | sí |
| ficheros de `engine/` distintos de `main` | `engine/vertical_joint_actors.py` |

| Actor | Ejercicio | Impuesto | Baseline | Baseline (A/B) | Conjunta | Δ | Estado |
| :--- | :---: | :--- | :--- | ---: | ---: | ---: | :--- |
| `socio_a` | 2026 | irpf_estatal | A | 3.983,50 | 3.983,50 | 0,00 | `determined` |
| `socio_a` | 2026 | irpf_autonomico | A | 3.842,15 | 3.842,15 | 0,00 | `determined` |
| `socio_a` | 2026 | isd | B | 2.000,00 | 2.000,00 | 0,00 | `determined` |
| `sociedad_x` | 2026 | impuesto_sociedades | A | 23.750,00 | 23.750,00 | 0,00 | `determined` |
| `donante_d` | 2026 | isd | — | — | — | — | `unavailable` |
| `socio_a` | 2027 | irpf_estatal | — | — | — | — | `unavailable` |
| `socio_a` | 2027 | irpf_autonomico | — | — | — | — | `unavailable` |
| `socio_a` | 2027 | isd | — | — | — | — | `unavailable` |
| `sociedad_x` | 2027 | impuesto_sociedades | — | — | — | — | `unavailable` |
| `donante_d` | 2027 | isd | — | — | — | — | `unavailable` |

El Δ es `None` cuando falta un lado, y su estado es `unavailable` con el motivo: un término
que el baseline no publica no es un Δ de cero.

## 8. Perímetro: parcial a propósito

| Pieza fuera del perímetro | Por qué no está |
| :--- | :--- |
| la instantánea normativa del ejercicio 2027 | `sources/MANIFEST.json` fija la redacción de 2026 y ningún módulo publica la de 2027, así que el segundo ejercicio del horizonte se queda sin cuota: G-04 |
| cuota líquida mínima del art. 30 bis y bonificaciones y deducciones del art. 30.2 | la ruta solo publica la líquida ordinaria cuando el hecho acredita que no procede ninguna bonificación ni deducción y que la entidad no tributa al art. 30 bis |
| pagos a cuenta y retenciones del IS (cuota a ingresar) | arts. 40 y 41 LIS: el pago fraccionado —deuda tributaria en el art. 40.5— y la deducción de las retenciones, ingresos a cuenta y pagos fraccionados de la cuota líquida (art. 41) no tienen *scope*, así que la cuota líquida determinada no es la cuota a ingresar; el art. 17 LIS regula la valoración de las transmisiones lucrativas y societarias, no la liquidación del impuesto |
| cuota marginal de Seguridad Social (RETA y Régimen General) | W4-SS-02, W4-SS-03 y W4-SS-07 siguen `pendiente`; la cotización acreditada está en la caja de la sociedad y en el rendimiento neto del trabajo, y de quién es —trabajador o empresa— es justo el punto que «Límites» declara bloqueado |
| IVA | el perímetro no contiene entregas de bienes ni prestaciones de servicios del socio y los módulos de deducción siguen en esqueleto |
| deducciones y bonificaciones del ISD (la cuota tributaria a ingresar) | el adaptador gallego publica la cuota tributaria del art. 22 ISD —la cuota íntegra del art. 21 ISD, ya con la tarifa aplicable, por el coeficiente multiplicador— y no practica ninguna deducción ni bonificación: la deducción por doble imposición internacional (art. 23.1 ISD), las deducciones y bonificaciones que la comunidad puede aprobar (art. 23.2 ISD) y la bonificación del art. 23 bis ISD no tienen *scope*, así que la cuota publicada no es la cuota a ingresar; la ley del impuesto no prevé retenciones ni usa los términos «cuota líquida» y «cuota diferencial», que son del IRPF (art. 79 LIRPF) |
| IP/ITSGF, ITPAJD y tributos locales | los hechos no acreditan patrimonio, inmuebles ni actividad sujeta a esos tributos |

## 9. Límites

- ningún módulo está en `validado_aeat`: el estado que se publica es el de `docs/COVERAGE.md` del ejercicio, leído en el momento, y `auditado` es el techo
- el ejercicio 2027 no tiene instantánea normativa en este repositorio: sus términos fiscales son `unavailable`, también los del donante, porque afirmar una no sujeción en 2027 exige leer la ley de 2027
- el perímetro es parcial: los pagos a cuenta y las retenciones del IS (arts. 40 y 41), las deducciones y bonificaciones del ISD (arts. 23 y 23 bis) y la cuota marginal de Seguridad Social no están modelados, así que el subtotal no es la carga y el total no se publica
- el IRPF del donante queda fuera del perímetro y sin afirmar: el art. 5.b ISD sostiene que no es contribuyente del ISD, pero de la donación de dinero `sources/` no excluye ninguna ganancia —ninguna letra del art. 33.3 LIRPF cubre una entrega de dinero «inter vivos» y el art. 33.5.c LIRPF descarta la **pérdida**, no la ganancia—; ADR 012 §2 y ADR 024 deciden que el donante sí tiene ganancia patrimonial (arts. 33.1, 34.1.a y 36 LIRPF) salvo en la donación del art. 20.6 ISD, que es la excepción del art. 33.3.c LIRPF, y esa magnitud no tiene *scope* en esta ruta, así que la afirmación que se publicaba («no le genera ganancia patrimonial») se retira en vez de sostenerse sin fuente
- el devengo de la donación es un hecho declarado del perfil (`GIFT_ACCRUAL_DATE`, 2026-06-30, art. 24.2 ISD) y **el puerto no lo recibe**: `GiftTaxFacts` no tiene fecha y `PortRequest` solo lleva actor, ejercicio y hechos sueltos, así que la cadena gallega liquida la cuota sin comprobar la fecha; el ISD no conoce «ejercicios» —solo la fecha de devengo—, de modo que asignar el acto a su año es del llamador, y aquí se hace con `GIFT_EXERCISE` y se publica con el término
- la cotización de 2.000,00 del hecho es la misma que la cadena del IRPF recibe como gasto deducible del trabajo del socio (art. 19.2.a LIRPF) y la que sale de la caja de la sociedad (§3 del contrato congelado): `sources/` transcribe el art. 19.2.a sin decir si esas cotizaciones son las del trabajador o las de la empresa, el reparto se remite a la LPGE (LGSS art. 145.1) y ADR 016 lo trata como parámetro del llamador, así que la titularidad queda **bloqueada** y no se corrige ninguno de los dos lados —cambiar la caja cruzaría el contrato congelado y el esperado del Oracle ciego; quitar la deducción cambiaría los términos del IRPF y rompería el Δ=0 contra el baseline de `main`—
- la NVP se calcula sobre la caja declarada con un tipo de descuento que es un supuesto del perfil sintético (`DISCOUNT_RATE`), no un tipo del BOE; no se descuenta ningún hueco como si fuera cero
- la corrección del IS es una entrada de prueba, no la salida de su ticket `W4-IS-03`
- el perfil es sintético y genérico: no hay datos de personas ni de sociedades reales
- no se emite ninguna `Recommendation` y `ordering_allowed` es `False`: la ejecución compara la misma operación en dos ejercicios, no dos opciones del mismo hecho

## 10. Cómo se regenera

```bash
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk build
LD_LIBRARY_PATH= nix develop --command python3 engine/vertical_joint_actors.py doc --write
```

El contrato congelado de esta ejecución —lo que el Oracle ciego lee— está en
[`JOINT_ACTORS_CONTRACT.md`](JOINT_ACTORS_CONTRACT.md).
