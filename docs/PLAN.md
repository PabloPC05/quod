# Hoja de ruta vigente (2026-12-23)

Quod avanza por perfiles fiscales de extremo a extremo. Para cada perfil, el motor debe evaluar los hechos con las reglas Catala del ejercicio, contrastar las casillas con evidencia oficial y usar `engine/` para revisar ejercicios no prescritos y comparar opciones futuras. La función objetivo combina los impuestos afectados y las cotizaciones, con un presupuesto de liquidez. El [ADR 010 §6](ADR/010-reordenacion-carga-fiscal-total.md) fija las condiciones para publicar una recomendación.

## Fase 1 · Particulares (prioridad actual)

IRPF de territorio común, con revisión de los ejercicios 2022–2025 que sigan abiertos y planificación para 2026 en adelante.

1. Completar [`engine/vertical_irpf.py`](../engine/vertical_irpf.py) para todas las CCAA con módulos terminados y todas las fuentes de renta de particulares, incluidos alquileres y ganancias patrimoniales. Cablear la comparación individual y conjunta y las deducciones estatales y autonómicas.
2. Conectar las ocho palancas de [`engine/levers.py`](../engine/levers.py) con la evaluación Catala y [`engine/solver.py`](../engine/solver.py), desde los datos de entrada hasta el informe.
3. Validar IRPF 2025 al céntimo, en casillas intermedias y resultado final, contra Renta WEB Open 2025 con [`quod-bench`](https://github.com/PabloPC05/quod-bench/tree/f36666db). Registrar el contraste oficial para que la cadena elegible pueda alcanzar `validado_aeat` y pasar la puerta de `solve_in_production`. Extender los parámetros a los ejercicios 2022–2024 y contrastar cada ejercicio con su propia referencia. Para IRPF 2026 se espera Renta WEB Open 2026.
4. Incorporar la revisión de declaraciones previas. La capa debe determinar la vía de rectificación aplicable (art. 120.3 LGT), los intereses y recargos de la regularización (arts. 26–27) y la prescripción, incluido su inicio y las interrupciones (arts. 66–68). [Ley General Tributaria consolidada](https://www.boe.es/buscar/act.php?id=BOE-A-2003-23186).
5. Añadir importación de Modelo 100 y datos fiscales, interfaz web e informe de revisión o planificación con trazabilidad por casilla.

## Fase 2 · Autónomos

Integrar IRPF de actividades económicas, RETA por ingresos reales, IVA y pagos a cuenta. El primer trabajo de esta fase ya priorizado es cablear el Modelo 303 de IVA 2026 y contrastarlo con los cinco casos oficiales preparados en el [artefacto de validación externa](https://github.com/PabloPC05/quod/tree/f2824b7e/paper/artifact/external_validation).

## Fase 3 · Socios de SL y alto patrimonio

Integrar el Impuesto sobre Sociedades (LIS), los preceptos calculables de la LSC que inciden en el reparto de dividendos y el RETA societario. Incorporar ISD e IP con prioridad autonómica en Galicia y Madrid según el [ADR 013](ADR/013-reorientacion-estatal-iva-cotizaciones-lgt-lsc.md). Añadir el nivel 3 multi-ejercicio en `solver.py` para decisiones que desplazan carga entre ejercicios.

## Decisiones cerradas de diciembre de 2026

- Se detiene el compilador basado en expresiones regulares sin LLM sobre BOE libre tras obtener 0/40 artículos completos en el ensayo ciego [P40](https://github.com/PabloPC05/quod/pull/122).
- La formalización horizontal artículo a artículo sin un productor aguas arriba queda cerrada. Los tickets se eligen por lo que requiere una cadena vertical. [Ensayo A20](https://github.com/PabloPC05/quod/blob/4d0af9e0/docs/ensayos-2026/A20/INFORME.md).
- Catala es la única formalización. El DSL propio queda archivado en [`boe-dsl`](https://github.com/PabloPC05/boe-dsl).
- Del Código Civil y las leyes auxiliares se incorporan los preceptos de uso efectivo en el cálculo fiscal. Los regímenes forales quedan pospuestos hasta cerrar territorio común.

## Histórico de oleadas (0–6)

| Oleada | Hitos integrados y pendientes |
| :--- | :--- |
| **0 · Cimientos** | Tipos fiscales compartidos, mínimo personal de referencia, glosario, comprobador del repositorio y entorno Catala 1.3.2. Fuentes LIRPF/RIRPF fijadas con huella e instantáneas de vigencia. [Manifiesto](../sources/MANIFEST.json). |
| **1 · IRPF estatal** | Gates 1 y 2 cerradas, Modelo 100 estatal y 21/21 módulos del alcance auditados. Los casos oficiales iniciales fijaron el criterio de edad y el redondeo único. La Gate 3 de validación oficial sigue pendiente. [Backlog](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/WAVE1_BACKLOG.json), [ADR 002](ADR/002-umbrales-de-edad.md), [ADR 003](ADR/003-convenciones-de-modelado.md) y [auditoría de 2026-12-14](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/AUDIT_2026-12-14.md). |
| **2 · IRPF territorial** | Piloto 2A de Galicia y Madrid, con su gate sobre `f4711ef`, y desarrollo 2B de régimen común. La matriz actual incluye tickets añadidos después del piloto. La 2C foral quedó congelada el 2026-12-12. [Backlog](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/WAVE2_BACKLOG.json), [ADR 008](ADR/008-fuentes-forales-oficiales.md), [ADR 009](ADR/009-dudas-auditoria-oleada-2c.md) y [ADR 010](ADR/010-reordenacion-carga-fiscal-total.md). |
| **3 · Evaluación vertical** | Puente C conectado a la cadena del IRPF estatal y Galicia. Cerradas las interfaces de la reducción del art. 18, modalidad de estimación y saldo depurado de ganancias y pérdidas. [Ruta vertical](vertical/README.md). |
| **4 · Autónomos, IVA y sociedades** | Integración parcial de cotizaciones y pagos a cuenta, LIS, IVA y preceptos calculables de la LSC. [Backlogs](https://github.com/PabloPC05/quod/tree/archive/2026-12/pre-limpieza-motor/docs/wave4_backlog), [ADR 011](ADR/011-dudas-planner-sociedades.md) y [ADR 013](ADR/013-reorientacion-estatal-iva-cotizaciones-lgt-lsc.md). |
| **5 · Patrimonio y transmisiones** | Módulos de ISD de donaciones integrados en parte. El alcance de IP/ITSGF incluye el límite conjunto IRPF e IP. [Backlogs](https://github.com/PabloPC05/quod/tree/archive/2026-12/pre-limpieza-motor/docs/wave5_backlog), [ADR 012](ADR/012-dudas-planner-isd-donaciones.md) y [ADR 055](ADR/055-dudas-planner-ip-itsgf.md). |
| **6 · LGT computacional** | Integración parcial de deuda y sanciones, con prescripción, intereses y recargos dentro del alcance. [Backlogs](https://github.com/PabloPC05/quod/tree/archive/2026-12/pre-limpieza-motor/docs/wave6_backlog), [ADR 018](ADR/018-dudas-planner-lgt-deuda.md) y [ADR 019](ADR/019-dudas-planner-lgt-sanciones.md). |

La [matriz de cobertura](COVERAGE.md) registra el estado por módulo. El [archivo](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/archive/README.md) conserva los handoffs y los informes puntuales y enlaza al plan de oleadas anterior.
