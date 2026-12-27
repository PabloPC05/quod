# ADR 079 — Sucesiones, ITPAJD e IIVTNU del patrimonio familiar

**27 de diciembre de 2026 · Decisión del Planner · Ejercicio 2026**

## 1. Contratos y procedencia

El perfil es una familia que hereda, anticipa una sucesión en Galicia o transmite bienes.
La unidad de cálculo es un adquirente, una convención o un terreno y su período de generación.
Los tres fragmentos de `docs/wave7_backlog/` fijan siete interfaces. Cada ticket identifica de
uno a tres artículos principales. Las remisiones en `additional_articles` precisan las condiciones
de entrada, las salvedades y la conexión entre impuestos. No implican cobertura íntegra de esos artículos.

Cada rol recibe los mismos bytes de su `catala_metadata`, la decisión correspondiente y los
rangos de `source_lines`. El resumen del fragmento une los bloques en `module_order` con dos LF
y sin salto final. Ambas huellas son SHA-256 sobre UTF-8. El Oracle calcula sus propios resultados
sin consultar la implementación ni los tests del Coder. Las dependencias de compilación son módulos
de la Oleada 5 ya integrados. Dentro de cada tanda las conexiones de `consumes` se resuelven al
integrar, sin importar la rama de otro ticket. Un origen nulo identifica un dato externo documentado.

**Fuentes.** Las versiones de LISD, LIRPF, IP, DL 1/2011 de Galicia y Ley 22/2009 son las de
`sources/MANIFEST.json`. En la base `17d4d276e` faltan las cinco copias siguientes.
Se han consultado y verificado fuera del árbol de trabajo. Cada enlace fija el original de
`legalize-dev/legalize-es` por commit. Los campos `source` y `companion_sources` dan la ruta de
destino, el identificador, el commit completo y la huella de cada fichero.

| ID para el manifiesto | Versión exacta | Aplicación |
| --- | --- | --- |
| `RISD_1629_1991` | [BOE-A-1991-27678](https://raw.githubusercontent.com/legalize-dev/legalize-es/49ace2fc0ab7db17ab5b021ca6a01091798203b7/es/53/BOE-A-1991-27678.md) | Art. 34, ajuar |
| `ITPAJD_1_1993` | [BOE-A-1993-25359](https://raw.githubusercontent.com/legalize-dev/legalize-es/c2cc9ecb6242d1373af936120148aeb96a6d8b77/es/d1/BOE-A-1993-25359.md) | Texto anterior al art. 45.I.B.38, eficaz el 25-01-2027 |
| `LEY_2_1994` | [BOE-A-1994-7556](https://raw.githubusercontent.com/legalize-dev/legalize-es/0c7309796e823dace8d4069f79549ea7bd812e64/es/75/BOE-A-1994-7556.md) | Arts. 1 y 9, novación |
| `TRLRHL_2_2004` | [BOE-A-2004-4214](https://raw.githubusercontent.com/legalize-dev/legalize-es/5ff27c7b74a8837d591657e8813cc924725c55bf/es/0f/BOE-A-2004-4214.md) | Arts. 104 a 109, incluidas las dos tablas del art. 107.4 |
| `TRLRHL_2_2004_ENE2026` | [BOE-A-2004-4214, instantánea de enero](https://raw.githubusercontent.com/legalize-dev/legalize-es/c66771591f14bfcb220e0b73d59c19bdc3cfac87/es/0f/BOE-A-2004-4214.md) | Solo art. 107.4 para devengos de 1 a 27 de enero |

**Integración pendiente.** El Integrador debe incorporar esos bytes al manifiesto y a las rutas
declaradas antes de transcribir el BOE. La instantánea de enero se vincula a la principal como
`snapshot_of`. Debe registrar también el directorio de la oleada en `scripts/backlog_fragments.py`
y cablear los módulos y tests. En esta revisión `check_repo.py` no descubre el directorio nuevo.
La verificación directa usa `docs/wave_backlog_schema.json`, las funciones de validación de nombres,
rutas y huellas de `check_repo.py` y las de interfaz y lanzamiento de `wire_wave2.py` y
`orchestrate_wave2.py`. La congelación no acredita auditoría ni validación oficial.

**Dominio y pruebas.** Los porcentajes son fracciones decimales. Las valoraciones, gastos,
períodos y saldos consumidos se aportan no negativos. Se conserva el signo del caudal neto,
la base imponible sucesoria y el incremento real. Rechazar combinaciones imposibles y datos
obligatorios desconocidos en la entrada conforme a ADR 003 §4.4. No sustituirlos por cero.
Cada frontera monetaria exige 0, un céntimo por debajo, igualdad y un céntimo por encima.
Probar también los límites de las fracciones, los vecinos de períodos enteros, el cambio de día
y cada clase declarada, incluida la entrada monetaria negativa. Las excepciones concurrentes se
encadenan con `label` y `exception`. Las cifras de presentación nunca alimentan un segundo
producto monetario. Rige ADR 003 §3.d para cada magnitud legal.

## Sucesiones y pactos gallegos

### 2. W7-SUC-01 — Caudal, ajuar y base individual

El inventario común excluye el propio ajuar, seguros, adiciones y atribuciones singulares.
El llamador aporta `household_effects_basis` como parte del caudal susceptible de uso personal o
familiar. Quedan fuera dinero, valores y activos que por su naturaleza o destino no puedan integrar
el ajuar. Se aplica el criterio de las STS 342/2020 y 499/2020 recogido por la
[DGT V1213-25](https://petete.tributos.hacienda.gob.es/consultas/?num_consulta=V1213-25).
El art. 34.3 RISD excluye además adiciones, donaciones acumuladas y seguros.

1. Presumir el 3 % de esa base. Una declaración superior lo aumenta. Una prueba fehaciente
   permite un importe inferior, incluido cero. Rechazar la concurrencia de declaración superior
   y prueba contradictoria. Una mera declaración inferior mantiene la presunción.
2. Si hay entrega legal al supérstite, deducir el mayor entre el 3 % del valor catastral de
   la vivienda habitual matrimonial y el valor superior acreditado. El ajuar incorporado tiene
   mínimo cero. Sin derecho a la entrega, la minoración es cero.
3. Sumar inventario, ajuar neto y adiciones comunes. Restar cargas, deudas y gastos deducibles.
   Multiplicar el resultado por la participación hereditaria y añadir las adiciones exclusivas
   y el seguro acumulable del art. 9.1.c. Una atribución singular se calcula por separado con su
   valor neto y sin duplicarla en la masa común. Un pacto con entrega presente no genera ajuar
   presunto ni gastos funerarios.

La prueba y atribución de cada partida preceden a la suma. En el art. 11 se distinguen la
pertenencia en el año anterior, la adquisición desmembrada en tres años, la reserva de derecho
vitalicio en cuatro y los endosos pendientes. Aplicar las salvedades de cada letra. Una oposición
pendiente de resolución definitiva deja el bien fuera de la base. El eventual crédito por ITPAJD
del art. 11.3 pertenece a la cuota y queda fuera de esta base. Los arts. 12 a 14 permiten cargas que
disminuyan el valor, deuda acreditada sin acreedores excluidos, tributos y Seguridad Social pagados
por los legitimados, litigio común documentado, última enfermedad y sepelio justificados. Excluir
administración ordinaria, garantías sin deuda deducible y gastos funerarios desproporcionados.

### 3. W7-SUC-02 — Reducciones estatales

El grupo lo acredita el llamador mediante `Isd_state_tariff_and_tax.IsdRelationshipGroup`,
como en ADR 012 §8. La edad es la cumplida al devengo y el grado usa
`Fiscal_types.DisabilityLevel`. Publicar importes por concepto y la alternativa estatal con
base liquidable igual al máximo entre cero y la base imponible menos la suma aplicable.

| Concepto del art. 20.2 LISD | Regla por adquirente |
| --- | --- |
| Grupo I | Menor de 21 años. El menor de 47.858,59 € y 15.956,87 € más 3.990,72 € por año que falte para 21 |
| Grupos II, III y IV | 15.956,87 €, 7.993,46 € y cero, respectivamente |
| Discapacidad adicional | Desde 33 % hasta antes de 65 %, 47.858,59 €. Desde 65 %, 150.253,03 € |
| Seguro ordinario | 100 % hasta 9.195,49 € entre todos los contratos elegibles de la persona. Excluir si tiene derecho a la DT cuarta |
| Seguro por terrorismo o misión cualificada | 100 % sin tope ni requisito de parentesco, separado del ordinario |
| Vivienda habitual del causante | Menor de 95 % del valor individual y 122.606,47 €. Probar también el entorno de 122.606,47 / 0,95 |
| Empresa, negocio, participaciones y derechos admisibles | 95 % del valor cubierto por el art. 4.Ocho IP, sin el límite de vivienda |

Para seguro ordinario se exige cónyuge, ascendiente, descendiente, adoptante o adoptado respecto
del contratante fallecido o del asegurado en pólizas colectivas o empresariales. Para vivienda,
exigir vínculo directo o conyugal o, en colaterales, edad superior a 65 años y convivencia durante
al menos los dos años anteriores. En empresa, incluir cónyuge, descendientes y adoptados.
A falta de descendientes o adoptados se admiten ascendientes, adoptantes y colaterales hasta
tercer grado. En ambos bienes el mantenimiento es de diez años salvo fallecimiento anterior del
adquirente. El llamador declara el compromiso vigente o su cumplimiento. El reintegro por
incumplimiento, patrimonio histórico y transmisiones sucesivas del art. 20.3 quedan fuera.

### 4. W7-SUC-03 — Título sucesorio y liquidación gallega

`GaliciaSuccessionTitle` recibe un título gratuito y civilmente eficaz. En herencia y mejora
diferida, `accrual_date` es el fallecimiento o la firmeza de su declaración. Mientras viva el
causante queda ausente y no se liquida. En mejora con entrega de presente y apartación, el art. 24.1
LISD fija el día del acuerdo. Solo estas dos variantes dan `present_transfer` verdadero.
La fecha de pacto es obligatoria en las tres variantes contractuales y no puede ser posterior
al fallecimiento. Las condiciones suspensivas del art. 24.3 requieren calificación separada.

Cuando se produce la transmisión sucesoria, el art. 33.3.b LIRPF determina la **inexistencia de
ganancia o pérdida** del transmitente. La salida de exclusión solo es cierta al producirse esa
transmisión. El criterio de la [DGT V2717-23](https://petete.tributos.hacienda.gob.es/consultas/?num_consulta=V2717-23)
alcanza a la mejora con entrega presente y recoge el tratamiento de la apartación. Una donación
ordinaria no entra por esta vía. En una venta del beneficiario anterior al quinto aniversario del
pacto o al fallecimiento si es previo, el art. 36 LIRPF impone subrogación en valor y fecha del
causante cuando su valor fuera inferior. Esa venta pertenece a otra liquidación.

**Cálculo para un adquirente identificado y sujeto a normativa gallega**

1. Partir de la base imponible individual. Incorporar el seguro elegible y las demás reducciones
   acreditadas compatibles una vez, sin sumar la base ya reducida estatal. Las mejoras del art.
   6.Uno sustituyen parentesco y discapacidad estatales. El art. 7 exige comprobar la elección
   objetiva por bien. La cuantificación de sus beneficios propios se aporta ya resuelta.
2. Grupo I recibe 1.000.000 € más 100.000 € por año hasta los 21, máximo 1.500.000 €.
   Grupo II recibe 1.000.000 €, III recibe 25.000 € y IV cero. Para discapacidad de 33 % a
   menos de 65 % corresponden 150.000 €. Desde 65 %, grupos I y II con patrimonio previo
   hasta 3.000.000 € inclusive reciben el 100 % de la base positiva. En los demás casos
   desde 65 % corresponden 300.000 €.
3. Aplicar [art. 6.Cinco, añadido por Ley 5/2025](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-3385#a3)
   a las adquisiciones del art. 3.1.a. Por cada concepto publicar el saldo disponible,
   máximo entre cero y derecho actual menos lo efectivamente consumido entre esas mismas
   personas. El historial procede de las liquidaciones anteriores. Nunca registrar como consumida
   la parte que no se pudo aplicar. La base liquidable actual tiene mínimo cero.
4. Sumar a esa base las bases liquidables anteriores acumulables del art. 30 LISD. El llamador
   selecciona los actos entre las mismas personas dentro de tres años para un pacto presente o
   hasta cuatro años para la sucesión por fallecimiento. Los saldos del paso 3 se computan
   independientemente de estas ventanas.
5. Pasar la base teórica a `GaliciaIsdTariff` con el indicador de escritura de donación falso.
   Esto selecciona art. 9.a para I y II y 9.c para III y IV. Contrastar todas las filas publicadas.
   `gross_tax` es la cuota íntegra teórica. Multiplicar por el coeficiente del art. 10 que publica
   `GaliciaIsdMultiplierCoefficient`. Cada extremo superior pertenece al tramo inferior. Rige
   ADR 031 §4.5 sobre el exceso estatal.
6. Con base teórica positiva, la cuota actual es la teórica multiplicada por la fracción
   base actual / base teórica. Sin acumulación la fracción es uno. Si ambas bases son cero,
   devolver cero antes de dividir. Deducir el 99 % de la cuota actual solo en grupo I (art. 11).
   `net_tax` es la diferencia calculada en decimal. El perfil excluye otras deducciones de cuota.

## Transmisiones patrimoniales y actos jurídicos documentados

### 5. W7-ITP-01 — Compraventas y tipo autonómico

Para la compraventa onerosa entre vivos, la actuación empresarial del transmitente o la sujeción
a IVA desplazan TPO. El art. 7.5 vuelve a sujetar las entregas inmobiliarias con exención efectiva
de IVA y los inmuebles incluidos en la transmisión empresarial no sujeta a IVA allí prevista.
La renuncia eficaz elimina la exención de IVA. Una exención propia de TPO deja a salvo la sujeción
que consume AJD. Excluir ventas mixtas sin reparto del precio y reglas especiales de valoración.

`asset_value` es el mayor entre el precio, el valor declarado si existe y la magnitud legal de
comparación. Esta última es el valor de referencia certificable al devengo si el bien es inmueble
y existe tal valor. En los demás casos se usa mercado. No incorporar simultáneamente mercado y
referencia. La base deduce solo cargas que hayan reducido efectivamente el valor y no se hayan
computado ya. Rechazar cargas superiores al valor. En el perfil ordinario base liquidable e
imponible coinciden. Sin sujeción, publicar el valor del bien y base, tipo y cuota cero.
Con exención total, conservar base y tipo y anular la cuota.

El art. 49 de la Ley 22/2009 habilita los tipos autonómicos. Para TPO y AJD se aporta el tipo
proporcional vigente para la operación. `Present 0` conserva el cero aprobado. `Absent` significa
que se ha comprobado la ausencia de tipo autonómico aplicable. Solo entonces rige el 6 % para
inmuebles o 4 % para muebles y semovientes en TPO, y el 0,50 % en AJD. Si falta identificar la
normativa territorial o hay una escala que exige cálculo propio, detener la integración de ese caso.

### 6. W7-ITP-02 — Cuotas de una escritura y su operación societaria

Procesar cada convención separadamente conforme al art. 4 y cobrar una vez el papel del documento.
El bloque de cuotas agrupa los arts. 26, 31 y 45. Los arts. 19 a 25 y 28 a 30 determinan la clase,
el sujeto y el importe que alimentan esas cuotas.

- **OS.** Fuera de OS, todas las salidas son falsas o cero. Distinguir las no sujeciones del
  art. 19.2, incluida la ampliación con cargo exclusivo a la reserva por prima de emisión, de la
  constitución y ampliación sujetas y exentas del art. 45.I.B.11. Estas conservan la base de
  aportación y excluyen la gradual. En reducción y disolución, aplicar el 1 % a lo efectivamente
  entregado a cada socio según el art. 10, sin deducir gastos ni deudas. La reducción sin
  restitución sigue sujeta con cuota cero.
- **AJD fija.** Matriz, copias autorizadas y testimonio devengan 0,30 € por pliego o 0,15 € por
  folio según elección única del fedatario. Cero para copia simple o ausencia de documento.
  Las exenciones del art. 45 no alcanzan esta cuota (apartado II).
- **AJD gradual.** Solo primera copia de escritura o acta con objeto valuable, inscribible y
  ajeno a ISD, TPO y OS. Sin sujeción, base, beneficio, tipo y cuota graduales quedan a cero.
  Si hay sujeción, tomar el valor declarado o comprobado con el mínimo inmobiliario del art. 10
  cuando corresponda. En la constitución de préstamo hipotecario prevalece la responsabilidad
  garantizada expresa, incluidos accesorios. En su defecto usar capital más tres años de intereses.
  El prestamista es sujeto pasivo en las escrituras de préstamo con garantía hipotecaria. Las
  exenciones subjetivas se sujetan a la restricción del art. 45.II.
- **Vivienda.** La habitualidad por sí sola no exime. En vivienda protegida con calificación
  definitiva, la primera transmisión del art. 45.I.B.12.c exime toda la base gradual. Para la
  letra d se exige constitución de préstamo para adquisición exclusiva de vivienda protegida y
  anejos inseparables, con precio dentro del máximo legal. Si el principal no supera el precio,
  queda cubierta toda la garantía. Si lo supera, exigir la parte acreditada de responsabilidad
  correspondiente al principal protegido. Sin desglose, excluir el supuesto del cálculo.
  La protección autonómica debe cumplir además los parámetros estatales de superficie,
  precio e ingresos. Los beneficios provisionales para terrenos y construcción quedan fuera.
- **Cancelación y novación.** El art. 45.I.B.18 cubre la cancelación hipotecaria. El
  [art. 9 de la Ley 2/1994](https://www.boe.es/buscar/act.php?id=BOE-A-1994-7556#a9)
  cubre la novación modificativa de préstamo hipotecario acordada con acreedor del art. 1 que
  cambia interés, plazo o ambos. Calificar aparte cada convención adicional y su importe valuable.
  No extender la exención por el mero nombre del documento.

`variable_taxable_base` recoge la base previa al beneficio. `exempt_variable_base` señala la parte
cubierta y `variable_duty_exempt` la exención total si procede el beneficio y cubre la base
completa. Gravar solo la diferencia. `notarial_duty` suma fija y gradual. La cuota de OS se
presenta aparte, y su indicador de sujeción pasa al segundo scope incluso con cuota cero.

## Plusvalía municipal

### 7. W7-PLV-01 — Sujeción e incremento real

En un municipio que haya establecido el tributo, exigir terreno urbano o de características
especiales a efectos del IBI y transmisión de propiedad o constitución o transmisión de derecho
real de goce limitativo. Aplicar las exclusiones de los apartados 3 y 4 del art. 104 antes del
apartado 5. Las exenciones del art. 105 se comprueban fuera del perfil.

En adquisición y transmisión, elegir por separado el mayor del título y el comprobado, si consta.
En el extremo lucrativo sustituir el título por lo declarado en ISD antes de la comparación.
Excluir gastos e impuestos. Para suelo sin edificación usar fracción 1. Para finca edificada usar
suelo / total al devengo, una sola vez sobre la diferencia de valores. Los dos valores deben
corresponder al mismo ámbito de propiedad. Con total cero, devolver fracción e incremento ausentes
sin dividir. Una proporción imposible o un valor catastral aún pendiente de determinación impiden
liquidar con datos ficticios.

`real_increase_exact` conserva los euros decimales con signo. `evidence_complete` exige declaración,
ambos títulos y un incremento determinable. `no_increase_established` exige además incremento
menor o igual que cero. En tal caso no hay sujeción. Sin prueba, la estimación negativa no elimina
por sí sola el hecho imponible. Esta acreditación no requiere la opción del art. 107.5.

### 8. W7-PLV-02 — Períodos y máximos del método objetivo

La versión depende del devengo del art. 109. Desde el 1 de enero se aplica el
[art. 18 del RDL 16/2025](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-26458#a1-10).
Desde la publicación del [acuerdo de derogación](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2024)
el 28 de enero se recupera la tabla anterior. El RDL 26/2026 fue
[derogado](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20526) antes de surtir efecto la
actualización. Desde el 1 de diciembre rige el [art. 10 del RDL 29/2026](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20823#a1-2).
Se rechazan devengos de otros ejercicios.

| Período | 01-01 a 27-01 | 28-01 a 30-11 | 01-12 a 31-12 |
| --- | ---: | ---: | ---: |
| <1 año | 0,16 | 0,15 | 0,17 |
| 1 año | 0,15 | 0,15 | 0,16 |
| 2 años | 0,15 | 0,14 | 0,16 |
| 3 años | 0,15 | 0,14 | 0,17 |
| 4 años | 0,16 | 0,16 | 0,17 |
| 5 años | 0,18 | 0,18 | 0,19 |
| 6 años | 0,20 | 0,19 | 0,21 |
| 7 años | 0,22 | 0,20 | 0,23 |
| 8 años | 0,23 | 0,19 | 0,24 |
| 9 años | 0,21 | 0,15 | 0,25 |
| 10 años | 0,16 | 0,12 | 0,22 |
| 11 años | 0,13 | 0,10 | 0,18 |
| 12 años | 0,11 | 0,09 | 0,14 |
| 13 años | 0,10 | 0,09 | 0,12 |
| 14 años | 0,10 | 0,09 | 0,11 |
| 15 años | 0,10 | 0,09 | 0,11 |
| 16 años | 0,10 | 0,10 | 0,11 |
| 17 años | 0,12 | 0,13 | 0,11 |
| 18 años | 0,16 | 0,17 | 0,13 |
| 19 años | 0,22 | 0,23 | 0,20 |
| 20 años o más | 0,35 | 0,40 | 0,30 |

El llamador entrega meses completos desde la adquisición computable, conservando el período previo
en los casos de continuidad del art. 107.4 y reiniciándolo tras una adquisición no sujeta por el
art. 104.5 cuando este lo dispone. Descartar fracciones de mes. `generation_years` es el entero
de meses / 12 con máximo 20. Seleccionar el máximo anual de la fila. El coeficiente aplicable es
el menor entre el municipal y ese máximo. Para menos de doce meses multiplicarlo después por
meses completos / 12. Cero meses da cero. El máximo legal no sustituye un coeficiente municipal
desconocido.

Para dominio pleno tomar el valor del suelo a efectos del IBI. El art. 107.2.a permite reductor
local de hasta el 15 %. En el art. 107.2.b aplicar la fracción del derecho valorada según
ITPAJD. Para la reducción del art. 107.3 exigir revisión colectiva general, año de eficacia 1 a 5,
tipo de hasta el 60 % y valor nuevo no inferior al anterior. Aplicarla sobre el valor resultante
del apartado 2 y respetar el suelo del valor anterior en la misma proporción del derecho. Si el
apartado 3 no es aplicable, mantener el valor del apartado 2. La base objetiva es ese valor
ajustado por el coeficiente aplicable. Usar decimal hasta publicar cada salida.

### 9. W7-PLV-02 — Comparación, cuota y ordenanza

Si falta sujeción, poner a cero las bases y cuotas y desactivar la elección real. En los demás
casos comparar ambos métodos antes de redondear. `minimum_base` publica el menor automático entre
la objetiva y la parte positiva del incremento real disponible, o solo la objetiva si el real es
indeterminado. Es una simulación. Para `taxable_base` el art. 107.5 exige instancia del sujeto
pasivo, acreditación completa e incremento estrictamente inferior a la objetiva. En empate,
sin prueba o sin solicitud se aplica la objetiva. Un incremento acreditado no positivo ya
habrá producido no sujeción en el primer ticket.

Aplicar el tipo municipal del período, máximo 30 %. El art. 108.4 habilita una bonificación de
hasta el 95 % de la íntegra si la ordenanza la establece para transmisión lucrativa por causa
de muerte a descendientes o adoptados, cónyuge, ascendientes o adoptantes. Comprobar requisitos
locales y exigir vivienda habitual únicamente cuando la ordenanza lo pida. Sin beneficio aprobado
la bonificación es cero. Rechazar tipo o bonificación superiores al límite, a diferencia del
coeficiente anual para el que el art. 107.4 ordena aplicar directamente el nuevo máximo.
La líquida resulta de aplicar a la íntegra sin redondear el complemento de la bonificación.
Probar el cambio de método con una diferencia inferior al céntimo, un devengo sin beneficio,
la misma vivienda con y sin requisito local y la transmisión a un pariente excluido.
