# Plan técnico: IRPF 2025 estatal, Galicia y Madrid

**Fase:** 1.3 de [PLAN.md](PLAN.md). **Objetivo:** una ruta vertical para el ejercicio 2025, con contraste al céntimo frente a Renta WEB Open 2025, evidencia reproducible para la Wave Gate y entrada para solve_in_production. Este documento no certifica módulos ni sustituye los cierres de Planner, Coder, Oracle y Auditor.

## 1. Estado de evidencia y diferencias por ejercicio

### 1.1 Punto de partida verificable

- El código vigente está en src/lirpf/2026/ y src/ccaa/2026/{galicia,madrid}/; no hay módulos de 2025.
- sources/MANIFEST.json fija LIRPF_35_2006, RIRPF_439_2007, CCAA_GALICIA y CCAA_MADRID para 2026, pero no fija ninguna de esas cuatro normas para 2025. Las normas estatales 2026 tienen además instantáneas pre2027 para los preceptos reformados con efectos en 2027. Una nota 2026 no demuestra la redacción de 2025.
- quod-bench/data/aeat-2025/manifest.json identifica el Manual Práctico IRPF 2025 por URL y SHA-256 02c6e8300a7f56c8c24aa947d4c39c5657c9a9eda6f5d727d44b4112d7de15d4. Su conjunto no reemplaza el BOE fijado en sources/ ni es una fuente para copiar texto legal.
- Los datos de quod-bench son ficticios. El README del conjunto diferencia referencias del Manual, simulaciones de Renta WEB Open y material conservado para investigación. Al promover un caso a golden se conservarán origen, captura, huella y casillas, y se verificará su procedencia; el carácter “oficial” se atribuye al cálculo AEAT, no a hechos de un contribuyente real.

### 1.2 Inventario comparativo

La tabla distingue diferencias comprobables de la información pendiente de congelación normativa. “Mismo valor” se refiere al parámetro legal; no autoriza a copiar prosa 2026 como texto vigente en 2025. La comparación completa debe repetirse con fuentes BOE fijadas antes de declarar un módulo idéntico.

| Área | 2025 frente a 2026 | Evidencia y trabajo para cerrar |
| --- | --- | --- |
| Escala general estatal, arts. 63–64 | Sin cambio en la escala estatal de territorio común. Los seis tipos y cortes de 2026 (9,5/12/15/18,5/22,5/24,5 % en 0, 12.450, 20.200, 35.200, 60.000, 300.000 €) coinciden con data/aeat-2025/scales.json y data/aeat-2025/cuotas.jsonl. | Comparar el BOE art. 63 vigente en 2025 con el fijado en 2026; el parámetro puede compartirse. El cálculo de art. 64 también se debe conservar como regla común y probar en el test 2025. |
| Escala estatal del ahorro, art. 66.1 | Sí cambia frente a 2024; no cambia de 2025 a 2026. Desde 1-1-2025 el tramo superior a 300.000 € es 15 % (cuota acumulada 35.940 €); la tabla 2026 reproduce el mismo tramo. quod-bench contiene ambas tablas estatal y autonómica del ahorro 2025. | Mantener el 15 % para ambos ejercicios y añadir caso de frontera en 300.000/300.000,01 €. No reutilizar la tabla 2024 (14 % superior). |
| Escala de ahorro de residentes en el extranjero, art. 66.2 | La estructura de 2026 llega a 30 % sobre 300.000 €; el cambio 2025 del art. 66 también debe aplicarse al supuesto correspondiente. | Congelar el art. 66 de 2025 y crear prueba específica: el JSONL actual de cuotas no cubre esta escala. |
| Reducción de rendimientos del trabajo, art. 20 | Los valores visibles en Employment_net (neto menor de 19.747,50 €, otras rentas hasta 6.500 €, máximos 7.302 € y fórmula por encima de 14.852 €) corresponden a la subida del RDL 4/2024 y son los usados en IRPF 2025; no aparece un cambio 2026 en esos parámetros. | Acreditar la vigencia año a año con la LIRPF fijada. Añadir frontera en 14.852, 19.747,50 y 6.500 €; comparar la reducción y el rendimiento neto reducido, no solo el resultado final. |
| Reducción por alquiler de vivienda, art. 23.2 | El régimen porcentual introducido para contratos comprendidos desde 26-5-2023 (90/70/60/50 %, con reglas de transición para contratos anteriores) sigue siendo relevante en los dos ejercicios. | Las fechas, tipo de contrato, municipio tensionado, edad, renta inicial y régimen transitorio hacen variar el resultado. Congelar el BOE 2025 y diseñar casos por cada etiqueta; evitar resumirlo a un único porcentaje anual. |
| Mínimos estatales, arts. 57–60 | Los importes de Minimo_personal (contribuyente 5.550 €, incrementos por edad; descendientes, ascendientes y discapacidad) coinciden con los resultados 2025 del banco en los casos disponibles; no hay indicio de cambio de cuantías 2025→2026. | Contrastar todas las cuantías y reglas de reparto con fuente 2025. El conjunto Renta WEB actual cubre edad/mínimos en 14 filas familiares, pero no todos los tipos de mínimo ni fallecimiento, prorrateo y convivencia. |
| Obligación de declarar, art. 96 | El código 2026 recoge límites de 22.000/15.876 €, umbral de 1.500 € para segundos pagadores y una regla que enlaza el límite reducido con la reducción de trabajo. No se debe inferir el texto 2025 desde el fichero 2026: hubo modificaciones y prórrogas alrededor de la obligación de los perceptores de desempleo. | Bloqueo de spec hasta resolver vigencia 2025 en BOE y normativa de rango legal, incluida la situación de desempleo, y documentar el resultado en el cierre Planner. Casos de frontera para cada límite y supuesto, más un caso de contribuyente que no declara pero solicita devolución. |
| Retenciones y pagos a cuenta | Withholdings incluye tablas de umbrales de exclusión y reglas del RIRPF, y las entradas de anualidad, mínimos y retribución pueden cambiar el tipo. Los datos 2025 de Renta WEB no cubren la nómina de retención con detalle suficiente. | Fijar LIRPF/RIRPF históricos 2025 y comparar cada tabla y porcentaje aplicable. La retención del trabajo se calcula con el algoritmo AEAT 2025 como referencia independiente; Renta WEB Open solo valida el Modelo 100, no el algoritmo del pagador. No deducir identidad por la coincidencia del resultado anual. |
| Escala autonómica de Galicia | Los cortes y tipos publicados en data/aeat-2025/scales.json coinciden con Galicia_scale 2026: 0/12.985,35/21.068,60/35.200/60.000 € y 9/11,65/14,9/18,4/22,5 %. | Los parámetros de escala son iguales según la tabla de 2025; congelar la versión gallega 2025 y validar también las reglas de cuota y ahorro. |
| Mínimo autonómico de Galicia | Los 14 casos de familia.jsonl comparan mínimo estatal y autonómico, pero no constituyen una tabla exhaustiva de todas las reglas gallegas. | Copiar solo después de comprobar el Decreto Legislativo 1/2011 y sus modificaciones vigentes a 31-12-2025. Crear casos de mínimo autonómico por descendientes, edad y discapacidad; mantener reglas y valores con su fuente anual. |
| Deducciones autonómicas de Galicia | No puede declararse identidad global: las deducciones dependen de altas, derogaciones, fechas, límites de renta e inversión. El módulo 2026 incluye nuevos bloques y material con vigencia iniciada en 2025/2026. | Inventariar artículo a artículo los scopes actuales frente al texto 2025. Excluir expresamente lo que entró en vigor en 2026; no portar literalmente las deducciones 2026. |
| Escala autonómica de Madrid | Los cinco tramos de data/aeat-2025/scales.json coinciden con Madrid_regional_gross_tax 2026: 0/13.362,22/19.004,63/35.425,68/57.320,40 € y 8,5/10,7/12,8/17,4/20,5 %. | Fijar y verificar el texto madrileño de 2025. La escala general se puede compartir como dato solo una vez superado ese cotejo. |
| Mínimos autonómicos de Madrid | Las filas Renta WEB existentes incluyen varios resultados regionales (p. ej. 5.956,65 € con mínimo estatal 5.550 €), pero no cubren todo el articulado. | Comparar cada mínimo 2025 con los cuatro scopes de mínimo madrileño y crear casos por ascendientes, descendientes, discapacidad y límites de renta. |
| Deducciones autonómicas de Madrid | La colección de 2025 cubre algunos casos salariales sin dependientes y ciertos escenarios generales; no prueba identidad de las deducciones 2026. | Diferenciar las medidas incorporadas o modificadas por normas autonómicas de 2026. Congelar artículos y requisitos 2025 antes de cablear deducciones a Modelo 100. |

### 1.3 Reutilización sin afirmar identidad falsa

No se ha demostrado que ningún módulo Catala completo de src/lirpf/2026/ sea 100 % idéntico para 2025. Cada fichero contiene texto literal y referencia a una ruta anual 2026; aunque su fórmula no cambie, su prosa y trazabilidad no se pueden reutilizar literalmente. La reutilización permitida en la arquitectura recomendada es de la lógica común que se extraiga y audite contra ambos años.

Los candidatos de lógica estable son:

1. Fiscal_math.ProgressiveScale y los tipos Fiscal_types: aritmética y representación, sin parámetros anuales; mantenerlos en src/core/.
2. Fórmulas y contratos de los módulos de rentas, integración de bases, mínimos, reducciones, deducciones, cuota y Modelo 100 cuyo artículo no cambió en 2025/2026, una vez comprobado el texto histórico. Su lista concreta se resuelve en tickets, no por el nombre del módulo.
3. Las tablas general estatal, ahorro, Galicia y Madrid son datos anuales aunque sus cifras coincidan. Cada paquete anual debe llevar su conjunto de datos y su fuente; una futura capa común podrá recibir la tabla como entrada Catala si los dos años verifican exactamente el mismo contrato.

## 2. Arquitectura multi-ejercicio (Catala 1.3.2)

### Opción A: árbol src/lirpf/<año>/ y targets por ejercicio

Crear lirpf_2025 y ccaa_2025, con nombres Catala no colisionables dentro de los targets; retener lirpf_2026 y ccaa_2026. Los módulos anuales declaran sus propias transcripciones y parámetros. Mover progresivamente lógica realmente común a src/core/ o a módulos compartidos sin cifras y sin texto anual. Mantener el mismo contrato de entrada de la ruta para que Python pueda seleccionar paquete por case.exercise.

### Opción B: scopes parametrizados o módulos anuales de parámetros

Mantener una implementación Catala compartida que recibe año/tablas como entradas, o módulos de parámetros importados por cada ejercicio. La ventaja es evitar duplicación de fórmulas, pero Catala 1.3.2 resuelve > Using y módulos estáticamente al compilar: no hay import dinámico por tax_year. Cada target necesitaría su wiring estático y el verificador de texto y registro de fuentes tendría que asociar cada scope con más de una norma/año. Un scope compartido cuyo texto literal sea de una sola versión también dificulta probar el requisito de transcripción literal anual.

### Recomendación

Adoptar A para los módulos legales y targets, con extracción gradual de lógica común sin texto anual. No crear un único State_gross_tax global que contenga tablas de varios ejercicios mediante condiciones; mantener State_gross_tax_2025 y State_gross_tax_2026 o los nombres únicos equivalentes y concentrar cálculo genérico de tramos en Fiscal_math.ProgressiveScale.

Esto se deriva de las puertas actuales:

- clerk.toml compila módulos enumerados explícitamente en lirpf_2026 y ccaa_2026; Catala Module names deben poder coexistir en un build. Los targets lirpf_2025/ccaa_2025 deben listarse en default_targets tras añadirse.
- scripts/check_legal_text.py identifica CCAA con CCAA_MODULE_RE = ^src/ccaa/2026/<ccaa>/ y resuelve norma autonómica por el slug de 2026. El cambio mínimo de soporte es generalizar la ruta a src/ccaa/(?P<year>20\d{2})/<ccaa>/, y elegir fuente tax_year == year en el MANIFEST. Para estatales debe aceptar y validar las carpetas anuales LIRPF/RIRPF y el origen de cada texto, incluidas snapshots históricas; no se debe permitir citar una fuente de 2026 desde un fichero 2025 por coincidencia de contenido.
- scripts/check_repo.py comprueba inventario de módulos, registro/backlog, cobertura, símbolos y huellas; un archivo 2025 no basta. Se necesitarán entradas nuevas de clerk.toml, filas de docs/COVERAGE.md, referencias de ticket, y prueba de que cada módulo se clasifica contra su fuente anual. Este plan no toca esos archivos.
- engine/bridge.py define PACKAGES y LIRPF = "lirpf_2026"; evaluate() llama a ensure(LIRPF). La lectura de ABI desde los .h evita hardcodear campos, pero la elección de paquete sí es fija. Hacerla explícita por año (mapa cerrado 2025→lirpf_2025, 2026→lirpf_2026) en bridge y el backend de la ruta; usar ccaa_2025 para la parte autonómica. Rechazar años sin paquete. El compilado C debe incluir y cargar el target correspondiente, sin degradar a lirpf_2026 cuando falte 2025.
- Los contratos de la ruta (vertical_irpf) ya pasan case.exercise como tax_year, pero sus constantes de paquete siguen apuntando a 2026. El ticket de engine cambia la selección, no los hechos ni las fórmulas del puente.

Condición para extender a 2024–2022: la primera implementación debe demostrar selección de target y cobertura anual end-to-end con 2025/2026; después añadir tres pares de targets y sus fuentes. No introducir if tax_year == ... dispersos en cada regla Catala.

## 3. Contraste Renta WEB Open y casos

### 3.1 Inventario actual de quod-bench

Lectura de los archivos de PabloPC05/quod-bench (rama consultada el 23-12-2026; fijar el commit concreto en el ticket antes de promover golden):

| Archivo | Filas | Cobertura declarada |
| --- | ---: | --- |
| data/aeat-2025/cuotas.jsonl | 4 | Escalas estatal/autonómica y casillas 0545/0546; 6 claves de casilla distintas. |
| data/aeat-2025/deducciones.jsonl | 9 | Empleo, donativos, vivienda, alquiler, rehabilitación y doble imposición; 14 claves. |
| data/aeat-2025/familia.jsonl | 14 | Seis hogares y modalidades; mínimo general/autonómico, 2 claves. |
| data/aeat-2025/resultado.jsonl | 9 | Maternidad, guardería, discapacidad, anticipos y resultado; 5 claves. |
| data/aeat-2025/web.jsonl | 15 | Renta WEB Open, Galicia y Madrid; 29 claves de resumen por fila, 435 celdas si se cuentan ceros y subtotales. |
| data/aeat-2025/supplement.jsonl | 25 | Casos auxiliares del Manual y escenarios de investigación; 67 claves agregadas. Revisar meta caso a caso antes de aceptar como golden. |
| data/web-2025.jsonl | 50 | Casos anteriores de resumen con 7 claves por fila: 350 celdas; aportan principalmente base/reducción/cuota para Madrid. |
| data/manual-2025.jsonl | 2 | Casos de Manual; 5 claves agregadas. |

El README de data/aeat-2025/ declara 54 escenarios y 557 campos en su conjunto principal documentado (54 resultados que incluyen 3 de IS), y marca siete escenarios como revisión/investigación. Ese total no suma las 25 filas de supplement.jsonl ni los dos JSONL históricos en raíz. Las 15 capturas de web.jsonl son 7 de Galicia y 8 de Madrid (IDs web-galicia-*, web-madrid-*). El manifiesto de bench señala WEB.cached: false; la evidencia pública no declara caché reproducible de Renta WEB. Guardar capturas nuevas y huellas normalizadas en caché local versionada por ejercicio, sin sobrescribir los ficheros upstream.

### 3.2 Casos adicionales por palanca

La puerta actual de solve_in_production lee la cobertura del repositorio y no recomienda si un módulo Catala carece de estado validado_aeat con golden_cases acreditados (docs/COVERAGE.md, sección “Producción”). Las capturas actuales no cubren las ocho palancas de engine/levers.py; cada nueva captura debe incluir entrada, casillas intermedias, resultado, territorio y modalidad. Por palanca, capturar con renta-open-cli un neutro, un valor aplicado y el punto de ruptura legal (o ambas ramas discretas); diseñar al menos 3 casos diferenciados por palanca, compartiendo casos solo cuando el input activa ambas sin ambigüedad.

| Palanca (engine/levers.py) | Cobertura que falta generar en Renta WEB Open |
| --- | --- |
| joint_filing | Misma unidad familiar y hechos, declaración individual frente a conjunta; incluir reducción art. 84 y saldo final. Bench familiar trae modalidades, pero se debe reconfirmar entrada completa en RWO. |
| minimum_allocation | Misma persona dependiente repartida entre uno/dos contribuyentes y distintas proporciones de derecho; observar mínimos estatal y autonómico. |
| loss_compensation_choice | Compensación de base general/ahorro, pérdidas pendientes y compensación cruzada hasta el 25 %; incluir año de origen pendiente. |
| reinvestment_exemption | Ganancia por vivienda habitual con reinversión total, parcial y nula dentro del plazo; comparar ganancia exenta, base del ahorro y cuota. |
| pension_plan_contribution | Aportación 0, límite individual de 1.500 € y límite/incremento que corresponda a empleo o autónomo; probar la deducción en base y el coste de liquidez fuera de la cifra fiscal. |
| flexible_compensation | Seguro médico, seguro de persona con discapacidad y transporte colectivo; importe bajo/igual/sobre los límites exentos de art. 42.3.c/e. |
| pre2013_mortgage_amortization | Vivienda habitual con derecho transitorio, sin aportación, hasta la base anual 9.040 € y exceso; comparar base de deducción y cuota diferencial. |
| tax_loss_harvesting | Venta con pérdida, recompra dentro/fuera de 2 meses o 1 año según activo, integración pendiente y tope de compensación cruzada. Confirmar que RWO representa la operación antes de usarla como evidencia. |

El generador/cache debe usar una especificación versionada (entrada exacta, fecha de consulta, versión/ejercicio de RWO, salida normalizada, SHA-256 y operador); repetir casos no debe requerir una sesión manual. Mantener el JSON de captura separado del JSONL de fixtures hasta revisión. Una captura comparada con el motor no puede haber sido usada para ajustar a ciegas la implementación: el Oracle calcula desde la fuente y el Auditor revisa BOE.

### 3.3 Cierre de validación

1. Convertir casos aceptados a tests/golden_aeat/ con un adaptador que preserve céntimos enteros y compare todas las casillas disponibles, no solo la cuota final.
2. Cubrir cada umbral en 0, u−0,01, u, u+0,01 y las edge_classes del ticket. Ejecutar fuzzing en perfil requerido y sin ConflictError.
3. Conservar evidencia de dos o más casos del Manual AEAT o Renta WEB Open por módulo/cadena que se marque validado_aeat. El criterio global de AGENTS.md añade contraste al céntimo de casillas intermedias y resultado final contra al menos dos casos.
4. Solo la Wave Gate actualiza las filas del Modelo 100 y de Galicia/Madrid en docs/COVERAGE.md. Los casos sintéticos adicionales aumentan cobertura, pero no se rotulan como casos oficiales si no proceden de una salida AEAT verificable.
5. Corregir el módulo ante discrepancia; nunca retocar el esperado. Si la fuente, la salida de RWO y el caso divergen, elevar open_doubts y escalar con ADR según corresponda.

## 4. Tickets atómicos y dependencias

Nombres propuestos; el Planner de cada ticket debe congelar artículo, scope, umbrales, edge_classes y texto con huella. Los tickets de código tendrán su propio worktree y límites de archivos. T00 precede a cualquier ticket Catala.

| Orden | Ticket | Alcance / salida | Depende de |
| ---: | --- | --- | --- |
| 0 | IR25-00 fuentes y matriz temporal | Fijar en sources/MANIFEST.json BOE LIRPF, RIRPF y normas Galicia/Madrid vigentes para 2025; incluir snapshots si se necesita separar reformas posteriores. Crear matriz de artículos/parámetros 2025↔2026 y SHA-256; decidir expresamente art. 96, art. 20, art. 23.2, retenciones, mínimos y deducciones autonómicas. | — |
| 1 | IR25-01 soporte anual de fuentes | Generalizar check_legal_text.py a rutas CCAA y estatal por año y norma seleccionada desde MANIFEST; añadir tests de selección correcta y de rechazo de fuente 2026 para módulo 2025. | IR25-00 |
| 2 | IR25-02 targets Catala anuales | Definir nombres Catala no colisionables y targets lirpf_2025/ccaa_2025; registrar módulos y tests, reglas de check_repo.py, matriz COVERAGE y coverage build. Mantener aislamiento de src/core. | IR25-01 |
| 3 | IR25-03 cuota estatal 2025 | Scale scopes estatales: general, ahorro, residentes fuera; validar reducción por mínimo y progresividad por exentas/anualidades. Compartir la tabla general solo con prueba de identidad. | IR25-00, IR25-02 |
| 4 | IR25-04 empleo, mínimos y declaración | Fijar y portar art. 20, arts. 57–61 y art. 96; fronteras y conflicto de supuestos de varios pagadores/desempleo/solicitud de devolución. | IR25-00, IR25-02 |
| 5 | IR25-05 rentas y reducción alquiler | Contratos de arrendamiento por transición y reducciones de art. 23; integrar ingresos netos sin cambiar redondeo único. | IR25-00, IR25-02 |
| 6 | IR25-06 retenciones 2025 | Transcribir/fijar arts. 99–101 LIRPF y RIRPF aplicables 2025, incluyendo tablas y porcentajes; contraponer algoritmo AEAT 2025. | IR25-00, IR25-02 |
| 7 | IR25-GA-01 Galicia escala y mínimos | Escala, escala de ahorro aplicada, reparto de mínimos y mínimos autonómicos; replicar primero las 7 filas Galicia RWO y añadir umbrales. | IR25-00, IR25-02, IR25-03, IR25-04 |
| 8 | IR25-MA-01 Madrid escala y mínimos | Escala, cuota, reglas y mínimos autonómicos; replicar primero las 8 filas Madrid RWO y añadir umbrales. | IR25-00, IR25-02, IR25-03, IR25-04 |
| 9 | IR25-GA-02 Galicia deducciones | Deducciones individuales con vigencia 2025 y puente a liquidación; frontera de requisitos, límites y cuota disponible. | IR25-00, IR25-02, IR25-GA-01 |
| 10 | IR25-MA-02 Madrid deducciones | Deducciones individuales con vigencia 2025 y puente a liquidación; frontera de requisitos, límites y cuota disponible. | IR25-00, IR25-02, IR25-MA-01 |
| 11 | IR25-07 cadena Modelo 100 estatal | Cablear scopes anuales en la ruta vertical, comparativo año→target y salida por casilla estatal; no mutar los contratos de 2026. | IR25-03–IR25-06 |
| 12 | IR25-08 cadena vertical autonómica | Cablear Galicia/Madrid por residencia, año y modalidad; propagar mínimos/deducciones hasta cuota líquida y resultado. | IR25-07, IR25-GA-01/02, IR25-MA-01/02 |
| 13 | IR25-09 bridge C multi-año | Cambiar mapa explícito de paquetes y asegurar evaluate()/vertical_irpf cargan lirpf_2025 o _2026; incluir C target para Galicia/Madrid y error cerrado en años no soportados. | IR25-02, IR25-07, IR25-08 |
| 14 | IR25-10 capturas RWO cacheadas | Añadir cache reproducible y casos faltantes de las ocho palancas; conservar salida/captura y sus hashes, fixtures revisados y correspondencia con casillas. | IR25-00, contrato de entrada de IR25-08 |
| 15 | IR25-11 oracle y golden | Tests Oracle calculados a mano desde BOE y golden aceptados (≥2 casos oficiales por módulo, fronteras, casillas intermedias y final). Ejecutar cruces ciegos y cero conflictos de fuzz. | IR25-03–IR25-10 |
| 16 | IR25-12 auditoría y Wave Gate | Auditoría literal y redondeos desde sources/; reparar hallazgos; cierres JSON de roles, collect_reports --strict, suites y contraste de ≥2 casos oficiales; solo entonces proponer validado_aeat. | IR25-11 |
| 17 | IR25-13 enganche producción | Tras Wave Gate, verificar que solve_in_production recibe ejercicios 2025 y referencias golden con todos los módulos Catala de la cadena en validado_aeat; comprobar el fallo cerrado antes del cierre y VerifiedRecommendation después. | IR25-12 |

Los tickets 3–10 admiten paralelismo solo después de congelar fuentes y preparar los nombres/targets; tickets de glosario, símbolos, backlog, registro y coverage se integran serialmente. El puente y la ruta dependen de los contratos anuales, no deben empezar contra interfaces supuestas.

## 5. Criterio de terminado de Fase 1.3

La fase queda lista para Wave Gate cuando la ruta 2025 estatal + Galicia/Madrid ejecuta en Catala para OCaml/Python/C; se compara al céntimo cada casilla prometida con casos RWO/Manual verificables; se conserva un cache rastreable; no hay conflictos en fuzzing; existen cierres por rol y scripts/check_repo.py, contratos, fronteras y clerk pasan; y la evidencia permite que solve_in_production devuelva una recomendación verificada únicamente después de que la matriz marque la cadena completa validado_aeat. La extensión a 2024, 2023 y 2022 reutiliza este proceso y los módulos comunes validados, pero añade sus propias fuentes, parámetros, fronteras, goldens y estados de cobertura.

