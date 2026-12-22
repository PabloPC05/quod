# ADR-013: Fin de la expansión autonómica; prioridad a IVA (4C), cotizaciones y pagos a cuenta (4A), LGT (6A) y Ley de Sociedades de Capital

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (decisión de Pablo, ejecutada por el Opus integrador)
- **Ámbito:** `docs/PLAN.md` §1 (principio de alcance) y §2 (orden de oleadas); Oleadas 2C, 4A,
  4C, 5B (capa de Galicia) y 6A; nueva Oleada 4D (Ley de Sociedades de Capital).
- **Relacionados:** ADR 010 (congelación de la 2C y carga total), ADR 011 y 012 (specs de 4B y
  5B), ADR 014 a 020 (dudas de los Planners de este ADR).

## Contexto

Quod ya cubre el IRPF estatal (20 módulos) y la capa autonómica de las 15 comunidades de régimen
común (246 módulos). La Oleada 2C (forales) quedó congelada por el ADR 010.

Seguir comunidad por comunidad no amplía la función objetivo de la Oleada 7. Lo que la amplía son
los impuestos y cargas estatales que cruzan las palancas de una pyme o de un autónomo:

- el IVA y sus regímenes especiales;
- las cotizaciones a la Seguridad Social, en especial las del RETA por ingresos reales;
- los pagos a cuenta;
- los recargos, intereses y sanciones de la LGT, que son el coste de equivocarse o de regularizar;
- las reglas mercantiles que fijan qué se puede repartir como dividendo y cómo se retribuye al
  administrador, que deciden la alternativa entre nómina y dividendos junto con el IS.

## Decisión

### 1. Se deja de abarcar todas las comunidades autónomas

- **Régimen común.** Las 15 comunidades ya integradas en `main` se quedan como están (`auditado`)
  y se mantienen. No se abren capas autonómicas nuevas en ninguna oleada.
- **Forales.** La 2C sigue congelada sin fecha de reanudación. Las ramas `wave-2c/navarra` y
  `wave-2c/bizkaia` se conservan sin integrar. Gipuzkoa y Álava no se empiezan.
- **Capa gallega del ISD.** ~~Los tickets `W5-ISD-GA-01` a `W5-ISD-GA-06` salen de la cola.~~
  Enmendado el mismo día (§1 bis): vuelven a la cola junto con la parte estatal.
- **IVA, cotizaciones, LGT y LSC** son normas estatales: sus oleadas no tienen capa autonómica.
  Lo que una comunidad pudiera fijar (recargos sobre tributos cedidos, por ejemplo) queda fuera de
  alcance.

### 1 bis. Enmienda (2026-12-12): alcance autonómico fijado en Galicia y Madrid

Para todo impuesto cedido (ISD, IP, ITPAJD cuando lleguen) solo se modelan **Galicia y Madrid**;
el resto de comunidades queda congelado en el estado de `main` y no recibe capas nuevas. En la 5B
entran a la cola los `W5-ISD-GA-*` y una capa nueva de Madrid (`docs/wave5_backlog/isd_donaciones_madrid.json`,
tickets `W5-ISD-MD-*`, ADR 021), sobre el Decreto Legislativo 1/2010 de la Comunidad de Madrid ya
fijado (`CCAA_MADRID`, cap. III).

### 2. Orden nuevo

| Prioridad | Oleada | Contenido | Norma fijada en `sources/` |
| :--- | :--- | :--- | :--- |
| 1 | **4C · IVA** | Núcleo (base, tipos, deducciones y prorrata, liquidación de los Modelos 303/390) y regímenes especiales (simplificado, agricultura, ganadería y pesca, recargo de equivalencia, criterio de caja) | `LIVA_37_1992`, `RIVA_1624_1992` |
| 2 | **4A · Cotizaciones y pagos a cuenta** | Cotización del RETA por rendimientos netos (tramos y bases) y del Régimen General; pagos fraccionados del Modelo 131 y retenciones de los Modelos 111, 115, 180 y 190 que no cubra ya W1-18 | `LGSS_8_2015`, `RDL_13_2022_COTIZACION_AUTONOMOS`, `LETA_20_2007`, más el RIRPF ya fijado |
| 3 | **6A · LGT computacional** | Intereses de demora, recargos de los arts. 27 y 28, prescripción y plazos, cuantificación de sanciones y sus reducciones; calificación, conflicto en la aplicación de la norma y simulación (arts. 13, 15 y 16) como scopes de clasificación | `LGT_58_2003`, `RGR_939_2005`, `RGAT_1065_2007` |
| 4 | **4D · Ley de Sociedades de Capital** (nueva) | Solo los preceptos calculables con efecto en la carga fiscal (ver §3) | `LSC_1_2010` |
| 5 | 4B y 5B | Implementación de las specs ya congeladas (ADR 011 y 012), solo la parte estatal | ya fijadas |

5A (IP e ITSGF) y la ITPAJD de la 5B van después. 4B pasa por detrás de 4C, 4A y 6A porque su spec
ya está congelada y no bloquea a los Planners nuevos.

### 3. Enmienda del principio de alcance (`PLAN.md` §1): la LSC entra con límite

`PLAN.md` §1 admitía solo normas tributarias. Se amplía así: **entran también los preceptos
mercantiles calculables que determinan un importe con efecto directo en la carga fiscal**. Son,
de la LSC:

- la reserva legal;
- los límites al reparto de dividendos y las reservas indisponibles;
- el régimen de la retribución de los administradores que condiciona su deducibilidad en el IS
  (art. 15.e) LIS);
- el capital mínimo;
- los umbrales de pérdidas que obligan a disolver o a reducir capital;
- los límites de la autocartera.

El resto de la LSC (gobierno corporativo, procedimiento, impugnación) es `no_computacional` y no
se modela. Cada artículo que entre necesita una cita de la norma fiscal con la que se encadena.

### 4. Método

- **Planners primero.** Cada oleada empieza por un Planner que fija la spec, con el mismo contrato
  que la 4B y la 5B: ADR de dudas, fragmento de backlog con la `catala-metadata` congelada y su
  SHA-256, filas `pendiente` en `docs/COVERAGE.md`, propuestas de glosario y cierres JSON.
- **Siete Planners en paralelo,** todos DeepSeek:

  | Planner | Fragmento | Tickets | ADR |
  | :--- | :--- | :--- | :--- |
  | IVA, núcleo | `docs/wave4_backlog/iva_nucleo.json` | `W4-IVA-*` | 014 |
  | IVA, regímenes especiales | `docs/wave4_backlog/iva_regimenes.json` | `W4-IVR-*` | 015 |
  | Cotizaciones | `docs/wave4_backlog/cotizaciones.json` | `W4-SS-*` | 016 |
  | Pagos fraccionados y retenciones | `docs/wave4_backlog/pagos_a_cuenta.json` | `W4-PF-*` | 017 |
  | LGT, deuda | `docs/wave6_backlog/lgt_deuda.json` | `W6-LGT-*` | 018 |
  | LGT, sanciones y calificación | `docs/wave6_backlog/lgt_sanciones.json` | `W6-SAN-*` | 019 |
  | LSC | `docs/wave4_backlog/lsc.json` | `W4-LSC-*` | 020 |

- **Implementación después.** Con las specs congeladas, los tickets pasan a la cola continua de
  Coder y Oracle (9 agentes DeepSeek), con la puerta de fronteras ampliada a los fragmentos de
  las oleadas 4 a 6.

## Consecuencias

- `docs/PLAN.md` §1 y §2 registran la enmienda y el orden nuevo sin reescribir el histórico.
- `engine/total_burden.py` no cambia: IVA, cotizaciones y Sociedades siguen siendo `parametrico`
  hasta que su oleada cierre la Wave Gate.
- Las normas reglamentarias que faltan en `legalize-es` y aparezcan como remisión (entre ellas el
  Reglamento de sanciones, RD 2063/2004) son entradas del llamador hasta que haya fuente oficial.
