# Dudas y lecturas — Principado de Asturias (Renta 2026)

Documento propio de la comunidad; no modifica `DUDAS.md` ni `README.md`.
Los importes se expresan en céntimos (`c`; 100 c = 1 €). La fuente fijada es
`sources/ccaa/2026/asturias/BOE-A-2015-945.md`, SHA-256
`7caf36926a2d1d13cb06ac72640a33dfc854814d48353e7c7771113c9daff1fe`.

## 1. Vigencia de la redacción aplicable

La cabecera del fichero declara `last_updated: "2026-01-01"`,
`source_updated_at: "2026-02-09T12:51:35Z"`, `status: "in_force"` y
`consolidation_status: "Finalizado"`. Incorpora la Ley 3/2025 (escala y mínimos)
y la Ley 5/2025, de Presupuestos Generales para 2026 (BOE-A-2026-2888).

La disposición final tercera de la Ley 5/2025 dice que entra en vigor el
1-01-2026, «salvo los apartados uno a diecisiete del artículo 39, que entrarán
en vigor el mismo día de su publicación en el [BOPA]». El preámbulo, apartado 17,
añade que «todas las medidas que afectan al Impuesto sobre la Renta de las
Personas Físicas resultarán de aplicación desde el 1 de enero de 2025». La ley se
publicó en el BOPA el 31-12-2025 y en el BOE el 09-02-2026.

- **Lectura adoptada:** en el devengo 31-12-2026 están en vigor tanto la escala
  y los mínimos de la Ley 3/2025 como las modificaciones del art. 39 de la Ley
  5/2025. La posible diferencia entre entrada en vigor y efectos no excluye
  ninguna de ellas en 2026. Efecto de esa distinción sobre estas declaraciones:
  **0 c**.
- **Sensibilidad hipotética si se usara la cuantía anterior de 500 € del art. 14
  duodecies:** la deducción bruta sería 10.000 c menor por descendiente. En P3-A y
  P3-B bajaría 10.000 c; en P3-conjunta, 20.000 c; en P4, 10.000 c; y en P5,
  30.000 c. El efecto neto en la cuota diferencial sería respectivamente +10.000 c
  en P3-A, 0 c en P3-B por CI 0, +20.000 c en P3-conjunta y 0 c en P4/P5 mientras
  el tope de cuota siga siendo vinculante. No es la lectura adoptada: el texto
  operativo vigente y el Manual AEAT fijan 600 € por cada descendiente.
- No se aplican cambios posteriores no incorporados a la fuente. El Manual
  utilizado como criterio interpretativo es el de **Renta 2025**, con páginas
  actualizadas en 2026; no se ha localizado un Manual de Renta 2026. Esta es una
  limitación de contraste, no una fuente para sustituir la ley fijada.

## 2. Escala: discrepancia de un céntimo en la tabla publicada

El art. 2 publica en el tramo que empieza en 53.407,20 € una cuota de 7.810,16 €,
un resto de 16.592,80 € y un tipo del 21,50 %; en el siguiente tramo, que empieza
en 70.000 €, publica una cuota de **11.377,62 €**. La recomposición es:

`7.810,16 + 21,50 % × 16.592,80 = 11.377,612 €`,
que redondea a **11.377,61 €**, no a 11.377,62 €.

- **Lectura primaria adoptada:** conservar las cuotas publicadas de la tabla,
  incluida 1.137.762 c en el tramo de índice JSON 4 (el quinto tramo, que comienza en 70.000 €), conforme a la convención v2. No se cambia
  el tipo ni la cuota para hacer pasar el verificador.
- **Lectura acumulativa alternativa:** usar 1.137.761 c en ese techo. La
  diferencia es **1 c** en la frontera de 70.000 €. Ninguno de los ocho perfiles
  llega a esa base (la mayor BLG es 39.214,37 € en P8), por lo que el efecto en
  los resultados entregados es **0 c**.
- **Adaptación imprescindible de `verificar.py`:** el cheque original exigía que
  todas las cuotas publicada coincideran con la recomposición y rechazaba la
  tabla legal. Se ha añadido una excepción declarada en
  `parametros/asturias.json` (`desviaciones_cadena_admitidas`) con tramo, cuota recalculada,
  cuota publicada y motivo. El verificador solo la acepta cuando esos tres
  valores coinciden exactamente; cualquier alteración del dato vuelve a fallar.
  No se ha relajado ninguna otra comprobación ni se ha editado `README.md` ni
  `DUDAS.md`.

Como comprobación separada, la acumulación desde cero produce una diferencia de
**1 c** en P5 (CI publicada 169.333 c frente a 169.332 c acumuladas). Se mantiene
la cuota publicada, no el acumulativo.

## 3. Mínimos propios aplicados

Los arts. 2 bis a 2 quinquies sustituyen las cuantías estatales para el gravamen
autonómico. Los importes usados son: contribuyente 610.500 c; descendientes
264.000/297.000/440.000/495.000 c; menor de 3 años +308.000 c; ascendiente
126.500 c y >75 +154.000 c; discapacidad 330.000 c o 990.000 c y asistencia
+330.000 c.

| Perfil | Cálculo | Mínimo autonómico |
|---|---|---:|
| P1, P2, P6, P7, P8 | contribuyente | 610.500 c |
| P3 individual | 610.500 + 264.000/2 + 297.000/2 | 891.000 c |
| P3 conjunta | 610.500 + 264.000 + 297.000 | 1.171.500 c |
| P4 | 610.500 + 264.000 + 308.000 | 1.182.500 c |
| P5 | 610.500 + 264.000 + 297.000 + 440.000 + 126.500 + 154.000 + 330.000 | 2.222.000 c |

En P3 individual se redondea cada prorrateo por descendiente por separado. En P5
no se añade asistencia porque el perfil declara que el abuelo no necesita ayuda
de terceras personas; su discapacidad es del 45 %, no del 65 %.

## 4. Duda principal: acumulación del art. 14 sexdecies con deducciones específicas

**Texto literal (art. 14 sexdecies.1):** los contribuyentes de hasta 35 años con
BI no superior a 28.000 € «podrán deducirse el importe de las cantidades
satisfechas en concepto de: a) Gastos de vivienda y suministros asociados a la
misma. b) Gastos educativos. [...]». El apartado 3 exige factura o cualquier otro
medio admitido en Derecho. No contiene una cláusula de incompatibilidad con los
arts. 7, 12, 14 bis o 14 duodecies.

El Manual AEAT de Renta 2025, página actualizada el 17-03-2026, interpreta los
gastos en sentido amplio y admite expresamente «tanto los gastos realizados con
la vivienda en propiedad como los derivados del arrendamiento de vivienda», además
de los gastos educativos:
https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-principado-asturias/gastos-vitales-que-incurran-contribuyentes-anos.html

- **Lectura primaria adoptada:** acumulación literal. No se ha encontrado una
  incompatibilidad expresa y el Manual admite las categorías de gasto; por eso
  P4 computa la guardería como gasto educativo y P6 el alquiler como gasto de
  vivienda, además de sus deducciones específicas. Los hechos `ast_acumula_14_sexdecies=1`
  hacen visible esa opción en los JSON.
- **Lectura restrictiva alternativa:** no reutilizar la misma factura en una
  deducción general y otra específica. Es una interpretación de evitar doble
  beneficio, no un precepto localizado. Sus efectos netos, ya con el tope de
  cuota, son los siguientes.

### P4: cuatro combinaciones posibles

La CI autonómica es 137.749 c. La deducción 14 bis alternativa es
15 % × 341.200 = 51.180 c, topada a 50.000 c; la 14 duodecies es 60.000 c; la
monoparental es 50.000 c; y la de gastos vitales es 100.000 c.

| Lectura | Deducciones calculadas | Aplicadas por el tope | Exceso sin efecto | Cuota líquida autonómica | Cuota diferencial |
|---|---:|---:|---:|---:|---:|
| **Primaria: 14 duodecies + 14 sexdecies** | 210.000 c | 137.749 c | 72.251 c | 0 c | **−318.396 c** |
| 14 duodecies, sin 14 sexdecies | 110.000 c | 110.000 c | 0 c | 27.749 c | −290.647 c |
| 14 bis + 14 sexdecies | 200.000 c | 137.749 c | 62.251 c | 0 c | −318.396 c |
| 14 bis, sin 14 sexdecies | 100.000 c | 100.000 c | 0 c | 37.749 c | −280.647 c |

Por tanto, elegir 14 bis en lugar de 14 duodecies cambia el cálculo bruto en
**10.000 c**, pero su efecto neto es **0 c** cuando también se aplica 14 sexdecies
porque el tope sigue siendo vinculante; sin 14 sexdecies, el efecto neto es **+10.000 c**.
Eliminar la acumulación de 14 sexdecies en la lectura primaria aumenta la cuota
diferencial en **27.749 c**, no en los 100.000 c brutos, por el tope.

### P6: alquiler y gastos vitales

La CI autonómica es 178.562 c. El art. 7 da 30 % × 840.000 = 252.000 c, topado a
150.000 c; el art. 14 sexdecies da otros 150.000 c por el límite de edad de 29 años.

| Lectura | Deducciones calculadas | Aplicadas | Exceso | Cuota líquida autonómica | CD criterio A | CD criterio B |
|---|---:|---:|---:|---:|---:|---:|
| **Primaria: art. 7 + 14 sexdecies** | 300.000 c | 178.562 c | 121.438 c | 0 c | **−31.980 c** | **−115.980 c** |
| Sin reutilizar el alquiler en 14 sexdecies | 150.000 c | 150.000 c | 0 c | 28.562 c | −3.418 c | −87.418 c |

La alternativa restrictiva aumenta la cuota diferencial en **28.562 c** en ambos
criterios. Si se eligiera solo 14 sexdecies en lugar de solo el art. 7, el total
sería el mismo (150.000 c), por lo que la duda material es la acumulación, no la
etiqueta de la deducción conservada.

## 5. Incompatibilidad 14 bis / 14 duodecies y cuantía por descendiente

**Texto literal (art. 14 bis.7 y 14 duodecies.5):** cada una declara la
incompatibilidad con la otra. El Manual AEAT precisa que la incompatibilidad se
determina «por contribuyente» y «respecto de los mismos descendientes»:
https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-principado-asturias/gastos-descendientes-centros-cero-tres-anos.html
y
https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-principado-asturias/cuidado-descendientes-adoptados-hasta-25-edad.html

El preámbulo de la Ley 5/2025 menciona el paso de 500 a 600 € «para el primer
descendiente», mientras el art. 14 duodecies.1 operativo dice «600 euros por cada
descendiente». El Manual reproduce esta última regla.

- **Lectura primaria adoptada:** 600 € por cada descendiente y, en P4, opción
expresa por 14 duodecies (60.000 c) frente a 14 bis (50.000 c). La opción está
representada por `ast_opcion_14_bis=0`; si se cambia a 1, el árbol apaga 14
duodecies y enciende 14 bis, sin permitir ambas a la vez.
- **Efecto:** el cambio de opción tiene el efecto bruto y neto detallado en la
  tabla de P4 del apartado 4. En P3 y P5 no hay guardería de 0 a 3 años que active
  la incompatibilidad; se aplican 60.000 c por descendiente antes del prorrateo.

## 6. Tope de la cuota líquida autonómica y excesos

**Texto literal (art. 77.2 LIRPF):** «El resultado de las operaciones a que se
refiere el apartado anterior no podrá ser negativo».

**Lectura adoptada:** se suman las deducciones calculadas y después se aplica
`max(0, CI autonómica − deducciones)`. No se crea un arrastre para los arts. 7,
11, 12, 14 bis, 14 duodecies o 14 sexdecies: no se ha localizado una cláusula que
lo conceda. El art. 6 sí tiene un arrastre expreso de tres ejercicios, pero no es
aplicable a ningún perfil por no existir vivienda protegida.

| Declaración | Deducciones calculadas | CI autonómica | Aplicadas | Exceso sin efecto en 2026 |
|---|---:|---:|---:|---:|
| P3-A | 110.000 c | 219.835 c | 110.000 c | 0 c |
| P3-B | 110.000 c | 0 c | 0 c | 110.000 c |
| P3-conjunta | 220.000 c | 387.645 c | 220.000 c | 0 c |
| P4 | 210.000 c | 137.749 c | 137.749 c | 72.251 c |
| P5 | 330.000 c | 169.333 c | 169.333 c | 160.667 c |
| P6-A y P6-B | 300.000 c | 178.562 c | 178.562 c | 121.438 c |
| P7 | 67.800 c | 402.594 c | 67.800 c | 0 c |
| P8 | 13.000 c | 374.549 c | 13.000 c | 0 c |

Esto no significa que todas las deducciones calculadas se hayan aplicado
efectivamente: la entrega final separa esas tres magnitudes. No se ha ajustado el
resultado para evitar un exceso.

## 7. P3: familia equiparada y prorrateo

**Texto literal (art. 11.1):** se equiparan a familia numerosa general «las
familias que a fecha de devengo [...] estén constituidas por uno o dos
ascendientes con dos hijos», con límite de BI de 35.000 € individual y 45.000 €
conjunta. El apartado 3 exige convivencia y prorratea en individual cuando hay
más de un contribuyente con derecho.

P3 cumple la composición y los límites en las tres modalidades. Se aplica una
vez 100.000 c por unidad: 50.000 c en cada individual y 100.000 c en conjunta.
El art. 14 duodecies añade 60.000 c por cada uno de los dos hijos antes del
prorrateo: 60.000 c por individual y 120.000 c en conjunta. El Manual de familias
numerosas indica que el número de personas con derecho se determina sin atender
a si su BI permite aplicar efectivamente la deducción:
https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-principado-asturias/familias-numerosas.html

No se aplica el art. 12 por convivir los cónyuges, ni 14 sexdecies por las edades
de 41 y 39 años, ni 14 quater/10 por no existir nacimiento en 2026. Los gastos de
libros son 0 por no declararse facturas; no se inventan.

## 8. P4 y P5: monoparentalidad y descendientes

**Texto literal (art. 12.1):** la deducción de 500 € exige no convivir con otra
persona ajena a los descendientes, «salvo que se trate de ascendientes que
generen el derecho a la aplicación del mínimo por ascendientes». El apartado 5
limita BI + anualidades exentas a 45.000 € y el 6 excluye la custodia compartida.

- **P4:** se declaran expresamente ausencia de custodia compartida, convivencia
  solo con el hijo y anualidades exentas 0. Se aplican 50.000 c del art. 12,
  60.000 c del 14 duodecies y 100.000 c del 14 sexdecies con la lectura acumulativa
  del apartado 4. El total queda limitado por la CI, como se muestra arriba.
- **P5:** el abuelo de 78 años y pensión de 7.200 € genera el mínimo por
  ascendientes, por lo que su convivencia no rompe la monoparentalidad. Se
  declaran ausencia de custodia compartida y anualidades 0. Se aplican 50.000 c
  del art. 12, 100.000 c del art. 11 por el título general y 180.000 c del art.
  14 duodecies por tres hijos. El total también queda limitado por la CI.
- **Sensibilidad de hechos, no lectura jurídica oculta:** si no se acreditara la
  excepción del abuelo en P5, se perderían 50.000 c brutos del art. 12, pero el
  efecto neto sería 0 c mientras el total siguiera por encima de la CI. Si se
  perdieran los 180.000 c del art. 14 duodecies, el total bajaría a 150.000 c y la
  cuota diferencial aumentaría **19.333 c**.

## 9. P6: requisitos del alquiler y otras deducciones de vivienda

El art. 7.3 aplica el 30 % con máximo de 1.500 € a jóvenes de hasta 35 años, con
BI <= 35.000 € individual. P6 tiene 29 años, BI 2.187.654 c, es titular del
contrato y ocupa la vivienda habitual todo el año; se aplican 150.000 c. El
Manual menciona también el año en que se cumplen 36 años, extremo que no se
necesita aquí y que no se ha usado para extender la ley (efecto en P6: **0 c**).

Se descartan con motivo expreso: 14 terdecies (no hay primera emancipación en
2026; contrato desde 01-09-2024), 14 decies (no hay adquisición/rehabilitación),
14 quindecies (es arrendatario, no arrendador) y 6 (no hay vivienda protegida).
La acumulación con 14 sexdecies y su alternativa están cuantificadas en §4.

## 10. P7 y P8: DT 18.ª y donativos

En el TR no se ha localizado un porcentaje general propio para el tramo
autonómico de la DT 18.ª. Se aplica el **7,5 % supletorio** del art. 78.2.a)
LIRPF en redacción de 2012: 67.800 c sobre la base limitada a 904.000 c. Cada
punto porcentual alternativo cambiaría P7 en **9.040 c**; un porcentaje 0 la
aumentaría en **67.800 c**. Los arts. 6 y 14 decies son 0: vivienda no protegida,
47 años, BI 3.655.944 c y adquisición en 2011, sin una nueva adquisición en 2026.

En P8 el art. 8 de donación de fincas rústicas está **suprimido**. No se ha
encontrado otra deducción autonómica asturiana aplicable al donativo del perfil;
se conserva solo la parte autonómica de la deducción general del art. 68.3:
**13.000 c**. No se aplica 14 sexdecies por tener 52 años.

## 11. Matriz completa de revisión de deducciones asturianas

| Precepto | Revisión frente a los perfiles | Resultado |
|---|---|---|
| 3, acogimiento de mayores | P5 roza al abuelo | 0 c: es su padre y existe parentesco excluido; no hay acogimiento no remunerado. |
| 4, vivienda por discapacidad | P5/P7 | 0 c: no discapacidad >= 65 % ni adquisición/adecuación acreditada. |
| 5, vivienda con familiares con discapacidad | Todos | Suprimido. |
| 6, vivienda protegida | P6/P7 | 0 c: no adquisición/rehabilitación protegida; P7 declara vivienda no protegida. |
| 7, arrendamiento | P6 | **150.000 c** por 30 % y tope; resto de perfiles no declara alquiler. |
| 8, donación de fincas rústicas | P8 | Suprimido; 0 c autonómicos adicionales. |
| 9, adopción internacional | P3/P4/P5 | 0 c: no hay adopción internacional. |
| 10, partos múltiples | P3/P4/P5 | 0 c: no hay parto múltiple. |
| 11, familias numerosas | P3/P5 | P3: 50.000 c por individual/100.000 c conjunta por equiparación; P5: **100.000 c** por título general. |
| 12, monoparental | P3/P4/P5 | P3: 0 c por convivencia conyugal; P4/P5: **50.000 c** cada una con los hechos expresos. |
| 13, acogimiento de menores | P3/P4/P5 | 0 c: no hay acogimiento familiar. |
| 14, certificación forestal | Ninguno | No activada: no hay montes ni certificación. |
| 14 bis, centros 0-3 | P4 | 0 c en la primaria por opción incompatible por 14 duodecies; alternativa 50.000 c documentada. |
| 14 ter, libros/material | P3/P4/P5 | 0 c: no hay gastos/facturas; P5 además supera la BI máxima. |
| 14 quater, nacimiento en concejos en riesgo | P3/P4/P5 | 0 c: no nacimiento en 2026 y/o no residencia en concejo en riesgo; P4 es el primer hijo. |
| 14 quinquies, nueva actividad autónoma | Ninguno | No activada: todos son trabajadores por cuenta ajena y no inicia actividad en concejo en riesgo. |
| 14 sexies, transporte en concejos en riesgo | Ninguno | No activada: no residencia en concejo en riesgo ni abonos declarados. |
| 14 septies/14 octies, formación y traslado laboral | Ninguno | No activada: no se declaran los supuestos de I+D ni traslado de domicilio fiscal. |
| 14 nonies, ayudas COVID | Ninguno | Declarado inconstitucional y nulo; no se aplica. |
| 14 decies, vivienda para colectivos | P6/P7 | 0 c: no adquisición/rehabilitación en 2026; P7 además edad/BI fuera de límite. |
| 14 undecies, vehículo eléctrico | Ninguno | No activada: no hay compra de vehículo; el precepto incluye 2026. |
| 14 duodecies, cuidado de descendientes | P3/P4/P5 | P3: 60.000 c por individual/120.000 c conjunta; P4: **60.000 c**; P5: **180.000 c**, antes del tope de CI. |
| 14 terdecies, emancipación | P6 | 0 c: no primera emancipación en 2026. |
| 14 quaterdecies, ayudas ELA | Ninguno | No activada: no hay ayuda integrada en la base. |
| 14 quindecies, gastos de arrendador | P6 | 0 c: el perfil es arrendatario, no arrendador. |
| 14 sexdecies, gastos vitales | P1/P2/P3/P4/P5/P6/P7/P8 | P4: **100.000 c** y P6: **150.000 c** en lectura acumulativa; resto 0 c por edad, BI o ausencia de gastos/facturas. |
| 14 septendecies, fallecimiento por accidente laboral | P3/P4/P5 | 0 c: hay descendientes, pero no se declara el fallecimiento del otro progenitor por accidente laboral. |
| 14 octodecies, inversión en nuevas entidades | P8 y revisión general | 0 c: no hay inversión declarada. |
| 14 novodecies, enfermedad celíaca | P5 y revisión general | 0 c: no diagnóstico ni informe oficial; el precepto está vigente desde la Ley 5/2025. |

## 12. Doble cálculo

Las 11 declaraciones se calcularon por (i) las especificaciones jurídicas y el
generador `Decimal` y (ii) un segundo script independiente (fuera del repositorio), que reproduce
proceduralmente la cadena desde `hechos` sin evaluar los árboles `calculo`.
El segundo camino termina con **0 errores** en los pasos comprobados y en los
resultados finales. La única nota de escala es la de P5 señalada en §2; se adopta
la cuota publicada. `python3 tests/declaraciones_tipo/2026/verificar.py` pasa con
la excepción de tabla expresamente documentada.
