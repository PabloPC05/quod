# Hoja de ruta vigente (2027-01-01)

Quod avanza por perfiles de contribuyente, de uno en uno y de extremo a extremo. Un perfil está
terminado cuando una persona real de ese perfil puede preparar su declaración completa y el resultado
es correcto.

## Cómo se mide el avance

El indicador es el número de **declaraciones tipo completas y correctas**, por comunidad. El recuento
de módulos de [`COVERAGE.md`](COVERAGE.md) describe qué reglas están escritas y auditadas. No mide
cuántas personas pueden declarar.

Una regla pasa por tres estados y solo el tercero cuenta:

1. **Escrita.** Existe el módulo Catala, auditado.
2. **Conectada.** El usuario aporta el dato y la cadena lo usa. Un cero, un `Absent` o un `false` fijos
   en `engine/` no conectan una regla.
3. **Comprobada.** El resultado coincide al céntimo con una referencia independiente.

## Reglas de trabajo

- Solo se escriben reglas nuevas si las necesita la fase en curso.
- El caso de referencia se prepara antes que el código. Se prefieren los ejemplos de la AEAT. Si no
  existen, el resultado se calcula a mano desde la ley y se etiqueta como tal.
- Un hecho que el motor no admite detiene el cálculo o genera un aviso visible. Nunca se omite en
  silencio.
- No empieza una fase hasta que la anterior cumple su criterio de cierre. Las excepciones las decide
  Pablo y constan aquí.
- [`quod-bench`](https://github.com/PabloPC05/quod-bench) se amplía con los módulos de la fase en curso.

## Fases

| Fase | Alcance | Criterio de cierre |
| :--- | :--- | :--- |
| **0 · Correcciones** | Errores hallados al contrastar 44 ejemplos oficiales de Renta y Patrimonio 2025 | Los ejemplos afectados cuadran al céntimo y son pruebas permanentes. Las diferencias ajenas al motor quedan documentadas |
| **1 · Asalariados, Renta 2026** | 15 comunidades de régimen común, con familia, vivienda habitual y deducciones | Las 120 declaraciones tipo de la fase 1 |
| **2 · Ahorro e inmuebles, Renta 2026** | Alquileres cobrados, segunda vivienda, acciones, fondos y venta de inmuebles | Declaraciones tipo con esas rentas en las 15 comunidades |
| **3 · Validación de Renta 2026** | Contraste con Renta WEB Open 2026 cuando se publique, vía guiada y XML | Las declaraciones de las fases 1 y 2 cuadran al céntimo y la sede de la AEAT admite el XML |
| **4 · Autónomos** | IRPF de actividades, RETA, IVA y pagos a cuenta | Un autónomo cierra su año completo |
| **5 · Sociedades** | Modelo 200 de una pyme y reparto a sus socios | Una pyme sencilla completa su declaración |

La revisión de Renta 2025 en las comunidades distintas de Madrid y Galicia va después de la fase 3.
Gipuzkoa, los demás territorios forales, el optimizador y los impuestos de Patrimonio, Sucesiones y
Donaciones conservan lo que ya tienen y no se amplían hasta entonces.

## Fase 1 · Asalariados, Renta 2026

### Punto de partida (`df4f4022`)

`POST /v1/irpf/2026/liquidar` calcula nómina, ahorro y mínimos familiares en las 15 comunidades. Estas
piezas existen o hacen falta, pero no llegan al resultado:

| Pieza | Estado |
| :--- | :--- |
| 186 deducciones autonómicas de `engine/irpf_ccaa.py` | Escritas. `engine/vertical_irpf.py` no se las pasa a `evaluate` |
| Maternidad, familia numerosa y personas con discapacidad a cargo (arts. 81 y 81 bis) | Escritas en `Differential_deductions`. La cadena recibe cero |
| Deducción por obtención de rendimientos del trabajo (DA 61.ª) | **Sin escribir**, tampoco para 2025. En 2026 alcanza a salarios inferiores a 20.048,45 € y llega a 590,89 €. Su redacción de 2026 está en la instantánea `pre2027` |
| Obligación de declarar y varios pagadores (art. 96) | Escrita en `FilingObligation`. La cadena no la ejecuta |
| Límite de previsión social (arts. 51 y 52) | Escrito. La ruta pide la reducción ya calculada |
| Vivienda habitual anterior a 2013 (DT 18.ª) | Escrita. La API no la ofrece y la cadena usa lo pagado como base máxima, sin el tope de 9.040 € |
| Pensión compensatoria y anualidades por alimentos (arts. 55, 64 y 75) | Escritas. La cadena recibe cero |
| Cuotas sindicales, colegios profesionales y defensa jurídica (art. 19.2) | Escritas. La cadena recibe cero |
| Retribución en especie y rendimientos irregulares (arts. 18, 42 y 43) | Escritos. Conexión parcial |
| Eficiencia energética, vehículo eléctrico y autoconsumo (DA 50.ª, 58.ª y 62.ª) | Las dos primeras solo se restan si llega el importe. La DA 62.ª hay que escribirla |

### Bloques, en orden

| Bloque | Trabajo | Depende de |
| :--- | :--- | :--- |
| **1A · Casos** | Redactar las declaraciones tipo con sus hechos y resultados esperados, sin ver el código | Nada |
| **1B · Cuota y reducciones estatales** | DA 61.ª y DA 62.ª. Conectar arts. 81 y 81 bis, previsión social, pensiones y alimentos | Fase 0 |
| **1C · Trabajo** | Varios pagadores, obligación de declarar, gastos deducibles, especie e irregulares | Fase 0 |
| **1D · Deducciones autonómicas** | Recoger los hechos de las 186 deducciones, comprobar incompatibilidades y avisar de las que puedan corresponder. Cinco tandas de tres comunidades | 1B |
| **1E · Entrada única** | Un solo esquema para la API y la terminal. Lo que no se admite se rechaza con su motivo | 1B, 1C y 1D |
| **1F · Cierre** | Ejecutar las 120 declaraciones en Python y C, e incorporarlas a la CI | Todos |

Los bloques 1B, 1C y 1D tocan `engine/vertical_irpf.py`. Se integran de uno en uno.

### Declaraciones tipo

Ocho perfiles en cada una de las 15 comunidades:

| Perfil | Qué prueba |
| :--- | :--- |
| P1 · Persona sola con sueldo medio | Cadena básica y retenciones |
| P2 · Sueldo bajo y dos pagadores | DA 61.ª, reducción del trabajo y obligación de declarar |
| P3 · Pareja con dos hijos | Mínimos, individual frente a conjunta y deducciones familiares |
| P4 · Madre trabajadora con un menor de tres años | Maternidad, guardería y deducciones por nacimiento |
| P5 · Familia numerosa con una persona con discapacidad | Arts. 60 y 81 bis y deducciones autonómicas |
| P6 · Joven en alquiler | Deducción autonómica por alquiler, con sus límites de renta |
| P7 · Hipoteca anterior a 2013 | DT 18.ª y su tramo autonómico |
| P8 · Plan de pensiones, donativos e hijos con alimentos | Reducciones, límites y escala separada |

Renta WEB Open 2026 no está publicado. Hasta la fase 3, el resultado esperado se calcula desde la ley. Las
capturas de 2025 sirven de contraste adicional solo donde la norma no haya cambiado. La fase 1 cierra con
120 declaraciones **correctas según la ley**. La coincidencia con la AEAT se acredita en la fase 3.

## Decisiones cerradas de diciembre de 2026

- Se detiene el compilador basado en expresiones regulares sin LLM sobre BOE libre tras obtener 0/40 artículos completos en el ensayo ciego [P40](https://github.com/PabloPC05/quod/pull/122).
- La formalización horizontal artículo a artículo sin un productor aguas arriba queda cerrada. Los tickets se eligen por lo que requiere una cadena vertical. [Ensayo A20](https://github.com/PabloPC05/quod/blob/4d0af9e0/docs/ensayos-2026/A20/INFORME.md).
- Catala es la única formalización. El DSL propio queda archivado en [`boe-dsl`](https://github.com/PabloPC05/boe-dsl).
- Del Código Civil y las leyes auxiliares se incorporan los preceptos de uso efectivo en el cálculo fiscal. Los regímenes forales quedan pospuestos hasta cerrar territorio común. Bizkaia, Navarra y Álava se integraron después, entre el 26 y el 28 de diciembre.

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
