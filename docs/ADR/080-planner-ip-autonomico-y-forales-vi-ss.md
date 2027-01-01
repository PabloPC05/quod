# ADR 080 · Patrimonio autonómico 2026 y fuentes pendientes de IRPF foral e ISD

**27 de diciembre de 2026 · Decisión de planificación.** El [fragmento de IP](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/wave7_backlog/ip_autonomico.json)
congela 17 tickets y 40 scopes. Las quince comunidades tienen contrato para un residente
por obligación personal con el territorio ya resuelto. El devengo es el 31 de diciembre de 2026.
Se excluyen la opción del no residente, la obligación real y los regímenes forales.
Faltan implementación, Oracle, auditoría y contraste oficial. Ningún cierre de Planner acredita esos pasos.

Para esta ampliación, el límite territorial del [ADR 013 §1 bis](013-reorientacion-estatal-iva-cotizaciones-lgt-lsc.md)
se amplía a las quince comunidades de régimen común en la planificación del IP y en la hoja
de ruta del ISD. Se mantienen los contratos de W5, la prioridad de Galicia y Madrid para el
primer cruce con el ITSGF y el alcance de los demás impuestos.

## 1. Selección de la norma

El [MANIFEST](../../sources/MANIFEST.json) identifica los originales. El fragmento recoge sus
rutas y huellas y localiza cada precepto en `source_lines`. El Coder copiará el texto de esas
líneas sin notas editoriales. La LIP 19/1991 aporta los arts. 28 a 33 y 37. La [Ley 38/2022, art. 3](https://www.boe.es/buscar/act.php?id=BOE-A-2022-22684#a3)
recoge la prórroga de la DA 5.2 del RDL 8/2023 en la línea 280 del texto fijado. Se congela el
escenario de prórroga vigente. Antes de liquidar hay que comprobar las reformas hasta el devengo
y recongelar los preceptos afectados si cambia esa premisa. Que una persona tenga cuota cero de
ITSGF no desactiva una disposición ligada a la vigencia del impuesto.

Los números son los sufijos de `W7-IPC-`. «E» identifica la regla estatal supletoria y «A» una
decisión autonómica, incluso cuando reproduce un importe o una tarifa estatal. Los importes
son euros. En Cantabria y Cataluña los beneficios de cuota tienen ticket propio para mantener
el límite de tres preceptos por ticket.

| Ticket | Comunidad y preceptos | Mínimo ordinario | Escala | Regla específica |
|---|---|---:|---|---|
| 01 | Andalucía, 24 y DT 5 | 700.000 E | E | Desde 33 % de discapacidad, 1.250.000. Desde 65 %, 1.500.000. Quedan desplazados 25 y 25 bis. Diferencia opcional. |
| 02 | Aragón, 150-1 y 150-2 | 700.000 A | E | Patrimonio protegido al 99 %, límite de 300.000. |
| 03 | Asturias, 15 y 16 | 700.000 E | A | Patrimonio protegido al 99 %. |
| 04 | Illes Balears, 8, 9 y 9 bis | 3.000.000 A | A | Pleno dominio de bienes de consumo cultural al 90 %. |
| 05 | Canarias, 28, 29 y 29 bis | 700.000 A | E | Exención de bienes protegidos antes de calcular el neto. |
| 06 y 16 | Cantabria, 3 y 4, 4 bis y DA 3 | 700.000 A | A | 100 % hasta 3.000.000 de base liquidable inclusive. Después, diferencia opcional. |
| 07 | Castilla-La Mancha, LIP 28, 30 y 33.2 | 700.000 E | E | El capítulo I de la Ley 8/2013 fijada, líneas 125–1135, carece de bloque propio de IP. Solo beneficios estatales. |
| 08 | Castilla y León, 11 | 700.000 E | E | Exención previa del patrimonio protegido. |
| 09 y 17 | Cataluña, 621-1, 621-2 y DT 1, 622-1 y 622-2 | 500.000 A | A | DT 1 hasta 3,480 % desde 20 millones. Patrimonio protegido al 99 % y forestal al 95 %. |
| 10 | Comunitat Valenciana, 8, 9 y 9 bis | 2.000.000 A | A | Empresas emergentes al 100 % proporcional. La DT 4 solo cubre 2023 y 2024. |
| 11 | Extremadura, 14, 15 y 15 bis | 500.000 A | A | Desde 33, 50 y 65 %, mínimos de 600.000, 700.000 y 800.000 respectivamente. Bonificación general del 100 %. |
| 12 | Galicia, 13, 13 ter y DT 3 | 700.000 A | A | DT 3 sustituye a 13 bis y 13 quater. Último tipo del 3,50 % y ajuste del 50 % según §4. |
| 13 | La Rioja, 33, 33 bis y DA 4 | 700.000 A | E | Diferencia opcional en lugar del 100 %. El 33 ter está suprimido. |
| 14 | Madrid, 19, 20 y DT 7 | 700.000 A | E | Diferencia opcional en lugar del 100 %. |
| 15 | Murcia, 13, 13 Bis y DT 2 | 700.000 E | A | Tarifa desde 2025, proyectos y diferencia opcional. Los 3.700.000 de la DA 8 se limitan a 2023 y 2024. |

Cataluña usa `CCAA_CATALUNA_PRE2027_A` (14-07-2026). En la Comunitat Valenciana se toma el
cuerpo de los arts. 8, 9 y 9 bis de `CCAA_COMUNITAT_VALENCIANA` (11-08-2026). No se trasladan
notas de IRPF de 2027 al IP. Las fechas de una consolidación no sustituyen la comprobación
de los efectos de cada artículo.

## 2. De los activos a la cuota íntegra

1. Antes de `IpNetTaxableBase` (W5-IP-07), restar de `assets_and_rights_value` únicamente
   el valor regional todavía computado que se declare exento en 05 u 08. Excluir la deuda
   vinculada en la proporción que proceda según el art. 25 LIP. No trasladar automáticamente
   esta exención autonómica al ITSGF. El valor íntegro que exige el art. 37 se conserva aparte.
2. Enviar a `IpExemptMinimum` (W5-IP-16) los campos `regional_minimum_approved` y
   `regional_minimum_amount`. La ausencia se representa con falso y cero. En Andalucía se
   activa solo para discapacidad acreditada, con `Fiscal_types.DisabilityLevel`. En Extremadura
   hace falta la fracción exacta por el corte del 50 %. Resolver documentalmente el art. 14.3
   antes de llamar, sin asignar un grado ficticio a una incapacidad. El mínimo se resta una vez.
3. Enviar `regional_scale_approved` y `regional_scale_brackets` a `IpStateScale` (W5-IP-17).
   La ausencia usa falso y lista vacía. Las ocho tablas propias contienen 65 filas en total.
   Conservar suelos, amplitudes, cuotas y tipos publicados. El último ancho es `Absent`.
   Cada `RegionalGrossTax` recibe `IpLiquidableBase.liquidable_base` y elige para la base no
   negativa la fila con el mayor suelo alcanzado. Sumar a la cuota publicada el exceso sobre el
   suelo por el tipo marginal. En la primera fila asturiana la celda vacía equivale a cero.
   Aplicar ADR 003 §3.d en decimal y convertir una sola vez por resultado.
4. `Fiscal_math.ScaleBracket` carece de cuota acumulada. `ProgressiveScale` suma productos
   redondeados por tramo. Por ejemplo, para 5.347.998,03 en Asturias la suma de tramos da
   82.075,04 y la fila publicada indica 82.075,05. Comprobar cada
   escalón contra la columna publicada, incluida la igualdad. En escala propia se usa
   `regional_gross_tax` en los consumidores de cuota íntegra (W5-IP-18, 19 y 24 según
   ADR 067), y en la supletoria `IpGrossTax.gross_tax`. Una divergencia del camino genérico
   se registra antes de integrar, sin retocar la tabla ni las aserciones.

**Extremadura.** El [art. 15 fijado](../../sources/ccaa/2026/extremadura/BOE-A-2018-8159.md)
imprime 1.336.999,01. El suelo anterior más su amplitud da 1.336.999,51 y la fila cuestionada
terminaría en 2.673.998,51 frente al siguiente suelo de 2.673.999,01. El
[Manual AEAT 2025](https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-ayuda-presentacion/patrimonio-2025/4-cumplimentacion/4_3-liquidacion/4_3_3-cuota-integra/4_3_3_5-comunidad-autonoma-extremadura.html)
muestra 1.336.999,51. Se congela la columna de suelos del texto fijado como criterio reproducible
y se prueban ambos pares de cortes. La tabla literal incumple la continuidad exigida por
`ProgressiveScale`. Conservarla como dato de contraste y evitar su evaluación por esa ruta.
La validación de la tarifa requiere evidencia oficial del ejercicio que resuelva la divergencia,
aunque el art. 15 bis agote la cuota de IP. La cuota íntegra sigue importando para el límite conjunto.

## 3. Deducciones y bonificaciones

Sean P y S las cuotas íntegras tras los límites de `IpIrpfJointLimit` e `ItsgfJointLimit`
(W5-IP-19 y 24). Sea E la suma de la deducción por doble imposición y la bonificación de Ceuta
y Melilla de W5-IP-18, acotada a P. C = P − E es la cuota disponible tras los beneficios
estatales del art. 33.2. Se respetan las precondiciones del [ADR 067](067-alcance-limites-ip-itsgf-wave5.md).
Las entradas de importes de cuota, beneficios y valores elegibles tienen suelo cero.
Los importes regionales aplicados no pueden exceder C.

- En Andalucía, Madrid, La Rioja y Murcia, y en Cantabria solo por encima del umbral, la
  bonificación solicitada es la menor entre el saldo disponible y la parte positiva de P − S.
  En caso de renuncia es cero. En Cantabria comprobar 3.700.000 de neto equivalentes a 3.000.000
  de liquidable. Hasta ese punto se bonifica C íntegra. En Extremadura siempre se bonifica C
  positiva. Un IP de cero deja intacta la posible deuda estatal de ITSGF.
- En Murcia se filtra cada aportación dineraria certificada a un proyecto aprobado y vigente
  entre el 1 de enero y el 31 de diciembre del año siguiente al devengo, ambos incluidos. Sumar
  los importes admitidos y deducir hasta C antes de aplicar la diferencia. Si se desconoce el
  cumplimiento posterior, la liquidación con ese beneficio queda pendiente.
- En los beneficios proporcionales se utiliza la cuota minorada y el valor neto elegible sobre
  `IpNetTaxableBase.net_wealth`. Con divisor no positivo devolver cero. Limitar la fracción a
  [0,1] y aplicar el porcentaje antes de redondear. Aragón acota a 300.000 el patrimonio
  protegido que participa en el reparto, atendiendo a la exclusión del resto del patrimonio
  del art. 150-1. Probar también un valor superior al límite con una cuota inferior a él.
  Cataluña admite el patrimonio de la Ley 41/2003 o de la Ley catalana 25/2010 y exige ordenación
  forestal aprobada para el terreno y las construcciones de uso exclusivo. Verificar los títulos
  y la imputación de cada partida antes de agregar.
- Para 10, por operación, comprobar la condición de empresa emergente valenciana. En acciones
  o participaciones exigir tres años de permanencia y en préstamos tres años de vencimiento
  y amortización anual máxima del 40 % del principal. Sumar una vez los importes admitidos por
  clase. En 12, el art. 13 ter.Uno exige la deducción de IRPF y es incompatible con Dos y Cinco.
  El 75 % proporcional de Uno tiene tope de 4.000 por sujeto. Dos a Seis aplican el 100 %
  proporcional y excluyen bienes aun parcialmente exentos por el art. 4 LIP.
  Para Dos acreditar escritura, afectación y mantenimiento de cinco años desde el día siguiente,
  vencimiento mínimo de cinco años y amortización anual máxima del 20 % cuando proceda.
  Para Tres a Cinco comprobar medio año natural, registro, arrendamiento o delimitación oficial
  según el caso. Para Seis exigir inscripción y adscripción mínima de cinco años. Aportar valores
  ya atribuidos y netos de deuda cuando corresponda. Si falta evidencia, suspender la aplicación
  al supuesto afectado. El contrato de importes no certifica por sí solo esos hechos.

Pasar a `IpFilingObligation` (W5-IP-20) P y `deductions_and_bonuses_amount` igual a E más
las deducciones y bonificaciones autonómicas aplicadas. Para 05 y 08 solo se usa E. Conservar
el control independiente del valor de bienes y derechos superior a 2.000.000. En el ITSGF final
solo el IP efectivamente satisfecho entra en `ItsgfTaxDue.ip_tax_actually_paid` (W5-IP-25,
art. 3.Quince). No equiparar liquidación, obligación de declarar y pago.

## 4. Galicia y el cálculo provisional

La DT 3.Dos usa el importe **a pagar**, distinto de S. Se adopta la secuencia de la
[ayuda oficial de Patrimonio 2025, 4.3.9.8](https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-ayuda-presentacion/patrimonio-2025/4-cumplimentacion/4_3-liquidacion/4_3_9-bonificaciones-autonomicas/4_3_9_8-comunidad-autonoma-galicia.html)
y la cuota minorada indicada en el [Manual práctico 2025, pp. 90–91](https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/Practicos/Patrimonio/Patrimonio-2025/ManualPatrimonio2025_es_es.pdf#page=91).
Es una decisión de cálculo para contrastar con el modelo de 2026.

1. Calcular B = 50 % de C y D = deducciones elegibles del art. 13 ter hasta C. Obtener
   IP provisional = máximo de cero y C − D − B (casilla 55 inicial).
2. Leer T = `ItsgfTaxDue.quota_after_deductions` antes de deducir IP. Simular la casilla 205
   con ese IP provisional. El ITSGF provisional F es la parte positiva de T − IP provisional
   (casilla 210). Esta simulación no registra un pago.
3. Bonificación ajustada = máximo de cero y B − F. Deducción ajustada = máximo de cero y
   D − máximo(0, F − B). Aplicar primero la deducción y limitar la bonificación al saldo.
   Publicar ambos provisionales y los dos beneficios aplicados. Recalcular el IP una vez.
4. Para presentar el impuesto estatal usar el IP efectivamente ingresado. El resultado estatal
   definitivo no vuelve al paso 2. Contrastar F en cero, B y B + D y sus vecinos a un céntimo.

Las excepciones se implementarán con `label` y `exception`. Los cierres de Planner verifican
el inventario de fronteras y clases. Coder y Oracle ejecutarán por separado 0, u − 0,01, u y
u + 0,01 para cada corte monetario, puntos contiguos para grados, años y fechas y las clases
estrictas. Las listas de tramos son salidas constantes. Los casos de agregación vacía y unitaria
se verifican donde se agregan los justificantes. Ninguna decisión de este ADR sustituye el
contraste al céntimo de AGENTS.md §3.

## 5. IRPF de Álava y Gipuzkoa

**Pendientes de fijación.** En esta revisión faltan ambas carpetas de fuentes y ambas entradas
en el MANIFEST. Los enlaces permiten localizar originales y reformas. No se ha certificado
una consolidación completa de 2026 de ninguno de los dos territorios. Los identificadores y
rutas siguientes son propuestas de ingesta bajo el [ADR 008](008-fuentes-forales-oficiales.md).

| Territorio e ID previsto | Matriz y publicación original | Reglamento para remisiones y comprobaciones de vigencia |
|---|---|---|
| Álava · `CCAA_ALAVA` | NF 33/2013 de 27 de noviembre, [BOTHA 140 de 09-12-2013, anuncio 6138](https://www.araba.eus/botha/Boletines/2013/140/2013_140_06138.pdf), [corrección, BOTHA 50 de 27-04-2015](https://www.araba.eus/botha/Boletines/2015/050/2015_050_02013_C.pdf) | DF 40/2014 de 1 de agosto. Consultar el [índice de Hacienda Foral](https://web.araba.eus/es/hacienda/normativa/disposiciones-sobre-irpf) y el BOTHA posterior a la consolidación. |
| Gipuzkoa · `CCAA_GIPUZKOA` | NF 3/2014 de 17 de enero, [BOG 13 de 22-01-2014, anuncio 447](https://ssl4.gipuzkoa.net/castell/bog/2014/01/22/c1400447.pdf), [NF 18/2014 de correcciones, BOG 242](https://ssl4.gipuzkoa.net/castell/bog/2014/12/19/c1411389.pdf) | [DF 33/2014 de 14 de octubre, BOG 198 de 17-10-2014](https://ssl4.gipuzkoa.net/castell/bog/2014/10/17/c1409286.pdf). Localizadores históricos del [índice del Ministerio de Hacienda](https://www.hacienda.gob.es/sgfal/financiacionterritorial/autonomica/anual%202014.pdf). Confirmar el original en el [BOG](https://egoitza.gipuzkoa.eus/gao-bog/). |

En Álava contrastar al menos la [NF 23/2026, BOTHA 137](https://www.araba.eus/BOTHA/Boletines/2026/137/2026_137_03342_C.pdf)
por el art. 98.1 y sus efectos desde 2025, y separar por fecha de efectos los cambios de la
[NF 28/2026, BOTHA 148](https://www.araba.eus/BOTHA/Boletines/2026/148/2026_148_03706_C.pdf)
aunque el título mencione 2027. En Gipuzkoa localizar el texto de la NF 1/2025 de 9 de mayo
y sus efectos diferidos a 2026, advertidos por [Hacienda Foral](https://zergabidea.gipuzkoa.eus/WAS/HACI/HGFZergaBideaWEB/asistente/inicio/1498?locale=es_ES).
El acceso automatizado al BOG quedó bloqueado por el portal. El índice y la ayuda permiten
identificar documentos, pero únicamente el PDF oficial se admite para fijar texto.

1. Obtener la última consolidación oficial en castellano con fecha explícita. Si falta, reunir
   original de boletín, correcciones y todas las reformas. Revisar hasta el cierre del ejercicio
   las disposiciones con efectos en 2026, incluidas las retroactivas. Conservar como normas
   adicionales los modificadores necesarios y el reglamento cuando se utilice. Relacionar
   artículo, versión, vigencia y publicación sin recomponer manualmente una consolidación.
2. En `sources/ccaa/2026/alava/` guardar `NF-33-2013_consolidada_AAAA-MM-DD.pdf` y
   `NF-33-2013.md`. En `sources/ccaa/2026/gipuzkoa/`, `NF-3-2014_consolidada_AAAA-MM-DD.pdf`
   y `NF-3-2014.md`. La fecha será la de la consolidación real. Distinguir las publicaciones
   originales de boletín con nombres propios. Para cada PDF conservar los bytes exactos y
   derivar el Markdown con `python3 scripts/normalize_foral_pdf.py --pdf <pdf> <md>`.
   Repetir con `--check`, registrar versión de Poppler y cotejar visualmente columnas, lengua,
   tramos, cuotas y mínimos. Detener la ingesta si se altera la secuencia de palabras.
3. Replicar la ficha de `CCAA_BIZKAIA` con `source_kind: foral_official_pdf`, `id`, `ccaa`,
   `tax_year`, `title`, `publisher`, `official_journal`, `source_url`, `source_index_url`,
   `retrieved_at`, `source_last_modified`, `consolidated_as_of`, `original_path`,
   `original_sha256`, `original_bytes`, `local_path`, `sha256`, `bytes`, `extraction`,
   `commit: null` y `adr`. No inventar fechas ni huellas. Verificar con
   `scripts/fetch_norm.sh --verify` y `python3 scripts/check_repo.py`.
4. Solo entonces congelar por separado los fragmentos de `alava` y `gipuzkoa` en la oleada 2C.
   Documentar decisiones en `ADR_2C_gipuzkoa_alava.md`. Partir de la sujeción, residencia,
   unidad familiar y devengo, seguir por bases, reducciones, tarifas y deducciones y terminar
   en la cuota. Contrastar por separado con ejemplos oficiales de cada Hacienda Foral.

## 6. ISD de las otras trece comunidades

Galicia y Madrid son las dos líneas de partida de donaciones de W5. El plan abarca sucesiones
y donaciones de las otras trece comunidades. A09 conserva el núcleo estatal de sucesiones.
Antes de congelar cada adaptador se leerá su interfaz ya integrada y la de donaciones de W5.
Se reutilizarán base y cuota estatales cuando proceda y se mantendrán separados los puntos de
conexión, las fechas de adquisición y las dos modalidades. No se presupone que los dos primeros
territorios tengan sucesiones autonómicas completas.

El inventario usa los mismos identificadores del MANIFEST que IP. Los intervalos son bloques
de lectura que incluyen artículos intercalados, nunca el tamaño de un ticket. Hay que revisar
también las disposiciones comunes y transitorias según el devengo de cada adquisición.

| Tanda | Norma de 2026 | Bloque inicial de ISD | Primer contraste |
|---|---|---|---|
| 1 | CCAA_MURCIA | 3–5 | Beneficios separados por modalidad y tarifa |
| 1 | CCAA_CANTABRIA | 5–7 | Reducciones, tarifa y patrimonio preexistente |
| 1 | CCAA_CASTILLA_LA_MANCHA | 14–18 | Empresa, bonificación por modalidad y requisitos comunes |
| 1 | CCAA_COMUNITAT_VALENCIANA | 10–12 quáter | Reducción, tarifa, coeficiente, bonificación y parejas |
| 2 | CCAA_ANDALUCIA | 26–40 | Equiparaciones y cadena de cuota de 37–40 |
| 2 | CCAA_ASTURIAS | 17–24 | Empresa, discapacidad, tarifa y coeficientes |
| 2 | CCAA_CASTILLA_Y_LEON | 12–22 | Compatibilidad y bonificaciones de 17 bis y 20 bis |
| 2 | CCAA_LA_RIOJA | 34–43 | Incompatibilidades de 36 y 40 y deducciones de cuota |
| 2 | CCAA_CANARIAS | 19–27 bis | Parentesco de 24 ter y 26 sexies, plazos y condiciones |
| 3 | CCAA_ARAGON | 131-1–133-5 | Fiducia, reducciones alternativas y mantenimiento |
| 3 | CCAA_EXTREMADURA | 16–35 | Mejora estatal, reducciones propias y equiparaciones |
| 3 | CCAA_ILLES_BALEARS | 20–60 | Cuota corregida, bonificada y líquida, parejas estables |
| 3 | CCAA_CATALUNA_PRE2027_A | 631-1–634-5 | Tarifas general y reducida, multiplicadores y bonificación |

Para cada bloque, separar en tickets homogéneos de uno a tres artículos las reducciones
estatales mejoradas y las propias, las incompatibilidades, la tarifa, el coeficiente por
parentesco y patrimonio preexistente y las bonificaciones y deducciones. Resolver antes
la acumulación, la documentación y el mantenimiento que condicionen cada beneficio.
Congelar metadatos, huellas, consumos, salidas y pruebas de umbral por ticket. Coder y Oracle
trabajarán en paralelo y a ciegas antes de la auditoría. Comparar base imponible, base liquidable,
cuota íntegra, corregida y a ingresar. Registrar separadamente lo que carezca de ejemplo
oficial, sin elevar su estado de cobertura.

## 7. Comprobación del fragmento

La lista de directorios en `scripts/backlog_fragments.py` de esta revisión llega a W6.
La integración de W7 deberá añadir su descubrimiento. Hasta entonces se comprueba directamente
el fragmento con las mismas puertas de esquema, rutas, nombres y SHA-256 sin modificar scripts
ni considerar estos tickets implementados.

```bash
PYTHONPATH=scripts python3 - <<'PY'
from pathlib import Path
import check_repo

directory = Path("docs/wave7_backlog")
if directory not in check_repo.backlog_fragments.FRAGMENT_DIRS:
    check_repo.backlog_fragments.FRAGMENT_DIRS += (directory,)
errors, warnings = [], []
check_repo.check_planner_fragments(Path.cwd(), errors, warnings)
assert not errors, errors
assert not [w for w in warnings if "wave7_backlog" in w], warnings
PY
```
