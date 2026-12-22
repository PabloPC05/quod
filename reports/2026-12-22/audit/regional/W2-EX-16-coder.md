Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Catala Coder**.
Ticket `W2-EX-16` — comunidad `extremadura` — artículos: LIRPF 73, LIRPF 77, Extremadura 12.

## Chuleta de reglas duras (Catala 1.3.2) — incumplirlas deja el repo en rojo
- Dinero con `$`, **nunca** `€` (no parsea en `catala_en`), y dos decimales como mucho.
- Booleanos `and` / `or`; la negación `not (…)`, **con paréntesis**.
- Contrato de cada entrada en un comentario: `-- campo: valor` (qué entrega el llamador y con qué cita).
- `Money.min` / `Money.max` con paréntesis en el segundo argumento: `Money.max of $0, (a - b)`.
- `Decimal.truncate` / `integer of` truncan hacia cero en **unidades**, no en céntimos: para dos
  decimales, multiplica por 100, trunca a `integer` y divide por 10.000 (ADR 003 §3.e).
- `label` / `exception` para las excepciones legales: prohibido `not cond_B` para silenciar un
  `Conflict` (`AGENTS.md` §1.2); encadena excepciones, nunca hermanas.
- Redondeo único (ADR 003 §3.d): la cadena en `decimal` y una sola conversión a `money`, nunca dos
  productos o divisiones encadenados sobre `money`.
- Suelo `$0` en toda deducción y en **cada sumando** por separado (ADR 003 §4.1).
- Cuotas de titularidad, porcentajes y fracciones que prorratean se acotan en `[0, 1]` (ADR 003 §3.e.2).
- Divisores a salvo de cero con `Integer.max of (n, 1)`.
- En una escala el límite es del tramo inferior y la «cuota íntegra» del BOE cierra la comprobación
  (ADR 003 §1.2).
- Un test por frontera: cada umbral `u` en `u-0.01`, `u` y `u+0.01`; `$0` en `$0` y `$0.01`.
- Nunca una línea que empiece por `>` fuera de una directiva Catala (`> Module`, `> Using`,
  `> Include`): Catala lee cualquier `>` inicial como directiva de módulo. Las notas del BOE
  tipo `> <small>…</small>` se copian **sin el `>` inicial** (o sangradas), o el `typecheck`
  global rompe y el ticket entero se para.
- Prohibido un `/tmp` fijo: `mktemp -d` o un directorio del worktree sin commitear.
- Los ADR mandan: el de abajo resuelve tus artículos y tu módulo lo cumple; si la spec congelada
  contradice el BOE, ábrelo como duda, no lo cambies.

## Texto literal fijado del BOE (listo para copiar byte a byte)

Norma fijada de la comunidad (el único texto admisible): `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md (BOE-A-2018-8159, commit 63d32a0bcea7b274aeb235759cbe7879c99d2eb1)`.
Son 19 líneas exactas de `sources/`, sacadas de los `source_lines`
del ticket (techo 450). Pégalo **intacto**: `scripts/check_legal_text.py`
compara párrafo a párrafo contra `sources/`; prohibido resumir o parafrasear. Si te hace
falta un párrafo que no está aquí, ábrelo en `sources/` con la ruta y las líneas de su bloque.

Ninguna de las 4 línea(s) de este extracto que empiezan
por `>` es una directiva de módulo: son notas del BOE (`> <small>…</small>`). Al
copiarlas a un `.catala_en.md`, **quita el `>` inicial** o sangra la línea: Catala
trata cualquier `>` inicial como directiva (`> Module`, `> Using`, `> Include`) y rompe
el `typecheck` global.

### cuota_integra_autonomica — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2630–2632

```text
###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.
```

### cuota_liquida_autonomica — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2704–2716

```text
###### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

> <small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

> <small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>
```

### cuota_liquida_no_negativa — `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` líneas 701–703

```text
> <small>Se modifica por el art. 45.4 de la Ley 5/2022, de 25 de noviembre. [Ref. BOE-A-2022-21019#a4-7](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-21019)</small>

> <small>Este artículo será de aplicación a los hechos imponibles que se devengen a partir del 1 de enero de 2022, según establece la disposición final 4.2 de la citada Ley.</small>
```

## Spec congelada por el Planner (no la cambies)

Esta es la `catala-metadata` congelada del ticket, con su huella
`bf971514540dee9bdfba4cc3b1b8d4de61c7014a23934af9958d067d23fdf2b7`.
Si crees que está mal, **no la edites**: cierra el ticket con la duda en `open_doubts`.
Tu módulo ya existe como esqueleto en `main`, con la interfaz pública de esta spec. Si el
esqueleto lleva líneas de sub-scope comentadas (`# [sub-scope de la spec congelada; …]`), sustituye
su bloque `catala-metadata` por la spec de aquí **completa y sin cambios** al escribir el bloque
`catala` que define las entradas de esos sub-scopes.

```catala-metadata
declaration scope ExtremaduraTaxLiability:
  # Art. 73 LIRPF: cuota íntegra autonómica de la base liquidable general y de la del ahorro, que
  # publica Extremadura_scale (W2-EX-01) con la escala del art. 1 y la del art. 76 LIRPF.
  input regional_general_gross_tax content money
  input regional_savings_gross_tax content money
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el art. 67.1.b)
  # a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I del texto refundido
  # que el contribuyente aplica, cada una ya con sus límites y con las incompatibilidades
  # resueltas por quien llama.
  input regional_deductions content list of money
  internal regional_gross_tax content money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  # Art. 77.2 LIRPF y art. 12.2 del texto refundido: la parte autonómica de la cuota líquida no
  # puede ser negativa.
  output regional_net_tax_liability content money
```

Scopes obligatorios:
- ExtremaduraTaxLiability

Umbrales de frontera del backlog (los válidos son los del texto legal; cada umbral `u` lleva tests
en `u-0.01`, `u` y `u+0.01`, y `$0` en `$0` y `$0.01`): (no aplica)

## ADR que aplican a este ticket (solo los apartados que lo mencionan)

No los leas enteros: aquí está lo que un ADR dice de tus artículos, y manda sobre tu lectura.

Son 3 apartados elegidos porque nombran esta comunidad (ninguno cita el ticket por su nombre). Lista completa de ADR, solo
para consulta si ninguno resuelve tu duda: `docs/ADR/001-territorio-fiscal.md`, `docs/ADR/002-umbrales-de-edad.md`, `docs/ADR/003-convenciones-de-modelado.md`, `docs/ADR/004-dudas-planner-oleada-2a.md`, `docs/ADR/005-dudas-planner-oleada-2b-canario.md`, `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md`, `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md`.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §1 (Extremadura)

**Pregunta.** La deducción es «el importe que resulte de aplicar los tipos medios de gravamen a la cuantía de la subvención o ayuda que se integre en la base liquidable». El plural «los tipos medios de gravamen» no identifica qué tipos: el medio general estatal (art. 63.2 LIRPF), el general autonómico (art. 74.2 LIRPF) o la suma de los dos. El importe cambia con cada lectura.

**Texto fijado** (`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:623`):

> Los contribuyentes que hubiesen integrado en la base imponible general el importe correspondiente a una subvención o cualquier otra ayuda pública otorgada por la Comunidad Autónoma de Extremadura a enfermos de Esclerosis Lateral Amiotrófica, podrán deducirse de la cuota íntegra el importe que resulte de aplicar los tipos medios de gravamen a la cuantía de la subvención o ayuda que se integre en la base liquidable.

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-extremadura/obtencion-ayudas-subvenciones-personas-enfermedad-amiotrofica.html>), «Cuantía y requisito para la aplicación de la deducción»:

> El importe de esta deducción será el resultado de aplicar los tipos medios de gravamen a la cuantía de la subvención o ayuda que se integre en la base liquidable.

Reproduce el precepto y **no interpreta**: no dice qué tipo medio ni publica ningún ejemplo numérico. La página no desempata.

**Decisión.** El tipo es **el tipo medio de gravamen general autonómico del art. 74.2 LIRPF**, aplicado a la cuantía de la subvención integrada en la base liquidable general. Tres razones, en este orden:

1. La deducción se practica «de la cuota íntegra», y en una ley de tributos cedidos eso es la cuota íntegra **autonómica**: el tipo que mide la carga que esa ayuda soporta en la cuota que se minora es el del art. 74.2.
2. El precepto integra la ayuda en la **base imponible general** y la mide sobre «la cuantía … que se integre en la base liquidable» general, no sobre la del ahorro.
3. Es la lectura que el ADR 005 §9 fijó para la misma fórmula («los tipos medios de gravamen») en el art. 612-13 de Cataluña y la que el Planner de Asturias congeló para el art. 14 quaterdecies. Modelar dos veces las mismas palabras produciría dos importes distintos del mismo precepto.

La suma «estatal + autonómica» queda descartada: el texto dice «los tipos medios de gravamen» en plural como fórmula genérica (la misma que el art. 74.2 usa en singular para su propio tipo), y ningún precepto del tramo autonómico permite minorar la cuota autonómica en un importe calculado con el tipo estatal.

**Contrato.** El scope recibe el tipo como `optional of decimal` en `[0, 1]` (fracción, ADR 003 §3.e.2), con `Absent` cuando la base liquidable general es cero (ADR 003 §3.e.4); `Absent` resuelve en `$0`, porque sin base liquidable general no hay ayuda integrada que pueda soportar cuota. La deducción se acota en `$0` (ADR 003 §4.1) y el producto se hace en `decimal` con un único redondeo.

**Caso de control numérico** (`W2-EX-13`). Entradas: `als_subsidy_in_taxable_base = $6,000.00`, `regional_general_average_tax_rate = 0.1046` (10,46 %, el tipo del art. 74.2 que publica `W2-EX-01`). Cálculo a mano: `6.000,00 × 0,1046 = 627,60`. Resultado: **`als_subsidy_deduction = $627.60`**. Caso con fracción de céntimo, para fijar el redondeo único: `als_subsidy_in_taxable_base = $4,738.55` y el mismo tipo: `4.738,55 × 0,1046 = 495,6523…` → **`$495.65`**. Bajo la lectura «estado + autonomía» (0,1046 + 0,1490 = 0,2508) la deducción del primer caso sería 1.504,80: el caso discrimina.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §2 (Extremadura)

**Pregunta.** El art. 11 nonies es nuevo del ejercicio 2026. Fija un máximo de 100 euros por declaración «incrementándose hasta un máximo de 200 euros cuando los gastos estén vinculados a la tenencia de perros de asistencia». ¿Los 200 euros son el tope de toda la deducción o solo de la parte de gastos de perros de asistencia, de modo que con un animal de compañía y un perro de asistencia se deduzcan hasta 300 euros?

**Texto fijado** (`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:663-665`):

> 1\. Los contribuyentes podrán aplicar una deducción del 30 % de las cantidades satisfechas en el período impositivo en concepto de gastos por servicios veterinarios derivados de la tenencia de animales de compañía o de perros de asistencia.
>
> El importe máximo de la deducción será de 100 euros por declaración, incrementándose hasta un máximo de 200 euros cuando los gastos estén vinculados a la tenencia de perros de asistencia.

**Manual de la AEAT.** Sin cita. El índice del Manual práctico de Renta 2025 para Extremadura (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-extremadura.html>, descargado el 2026-12-11 y comprobado entero) no incluye ninguna página de gastos veterinarios: el precepto se añadió por la disposición final 2.14 de la Ley 2/2026, de 3 de agosto, y el Manual cubre el ejercicio 2025.

**Decisión.** **Un único tope**, que vale 200 euros cuando existen gastos vinculados a perros de asistencia y 100 euros en el resto de los casos, aplicado a la deducción del 30 % de la **suma** de los dos tipos de gasto. El sujeto de la frase es «el importe máximo de la deducción» —uno solo— y el verbo es «se incrementa»: la norma eleva el techo del mismo importe, no crea un segundo tramo. Un tramo adicional habría dicho «adicionales» (como el art. 5.Tres.2.b) de Galicia, ADR 004 §1) o habría descrito dos deducciones; la única deducción del artículo es el 30 % de las cantidades satisfechas. Es además la lectura más simple de modelar: un tope y un hecho del llamador, sin reparto de la base entre dos bloques.

**Contrato.** Entradas `companion_animal_veterinary_expenses` y `assistance_dog_veterinary_expenses` (art. 11 nonies.1 y 2.b), el umbral de base imponible del art. 11 nonies.3 (`30.000` individual / `55.000` conjunta) y el tope del apartado 1. La base es la suma y el tope se aplica después del producto, ya en `money`.

**Caso de control numérico** (`W2-EX-14`). Entradas: `companion_animal_veterinary_expenses = $600.00`, `assistance_dog_veterinary_expenses = $200.00`, bases imponibles por debajo del umbral. Cálculo a mano: base `600,00 + 200,00 = 800,00`; `30 % × 800,00 = 240,00`; tope con perro de asistencia, `200,00`; `240,00 > 200,00` → **`veterinary_expenses_deduction = $200.00`**. Con la lectura sumable serían 240,00 (el 30 % no llegaría ni a agotar los dos topes) y con 1.000 euros de gasto serían 300,00; el modelo da 200,00 en los dos casos. Segundo caso, solo animal de compañía: `companion_animal_veterinary_expenses = $400.00`, `assistance_dog_veterinary_expenses = $0.00` → `120,00` con tope `100,00` → **`$100.00`**.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §3 (Extremadura)

**Pregunta.** El art. 3 bis, nuevo del ejercicio 2026, da 500 euros «por el primer hijo», 1.000 «por el segundo» y 1.200 «por el tercero y siguientes», deducibles en el año del nacimiento o adopción y en los dos siguientes. No dice si el ordinal se cuenta entre todos los hijos del contribuyente, entre los nacidos en el período o entre los que generan deducción ese año, ni si con dos gemelos se aplican los ordinales primero y segundo.

**Texto fijado** (`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:173-181`):

> ###### Artículo 3 bis. Deducción en la cuota íntegra autonómica por nacimiento o adopción de descendientes.
>
> 1\. Por cada hijo nacido o adoptado en el período impositivo, los contribuyentes podrán deducir de la cuota íntegra autonómica de dicho año y de los dos siguientes:
>
> a) 500 euros por el primer hijo.
>
> b) 1.000 euros por el segundo hijo.
>
> c) 1.200 euros por el tercero y siguientes.

**Manual de la AEAT.** Sin cita. El índice del Manual de Renta 2025 para Extremadura (misma URL que en §2, comprobado entero) no incluye ninguna página del art. 3 bis: se añadió por la disposición final 2.3 de la Ley 2/2026, de 3 de agosto, y el Manual cubre el ejercicio 2025.

**Decisión.** El ordinal es **la posición del hijo entre todos los hijos del contribuyente** (no entre los nacidos en el período ni entre los que generan deducción ese año), y dos gemelos ocupan los ordinales primero y segundo. La escala 500 / 1.000 / 1.200 crece con el tamaño de la familia, igual que la escala de cuantías del mínimo por descendientes de los arts. 58.1 LIRPF y 2 ter de Asturias («por el primero», «por el segundo», «por el tercero»), que se cuenta por la posición del descendiente en la unidad familiar; contar solo los nacidos en el ejercicio convertiría el ordinal en un número de parto y dejaría sin sentido «el tercero y siguientes» para un matrimonio que lleva tres hijos tenidos en tres años distintos.

**Contrato.** La entrada es `birth_or_adoption_ordinals`, la lista de ordinales de los hijos **cuya deducción corresponde al ejercicio** (el año del nacimiento o adopción y los dos siguientes); la ventana temporal la controla el llamador, que solo incluye los hijos que dan derecho, y el prorrateo del art. 3 bis.3 se aplica después, con la base imponible del art. 3 bis.2.

**Caso de control numérico** (`W2-EX-03`). Tercer hijo nacido el 2026 en una unidad con dos hijos anteriores, base imponible 25.000 euros (por debajo de los 30.000 del art. 3 bis.2), un solo contribuyente con derecho: `birth_or_adoption_ordinals = [3]` → **`birth_or_adoption_deduction = $1,200.00`**, el mismo importe en 2026, 2027 y 2028. Mellizos como hijos primero y segundo: `birth_or_adoption_ordinals = [1, 2]` → `500,00 + 1.000,00 =` **`$1,500.00`**, y con dos contribuyentes que conviven con ellos (`taxpayers_sharing_deduction = 2`), `1.500,00 ÷ 2 =` **`$750.00`** cada uno.

## Archivos que puedes crear o editar

- `src/ccaa/2026/extremadura/extremadura_tax_liability.catala_en.md` (tu módulo)
- `src/ccaa/tests/test_extremadura_tax_liability.catala_en.md` (tus tests de frontera)
- `docs/ticket_reports/W2-EX-16__coder.json` (cierre JSON)
- `docs/glossary_proposals/W2-EX-16.md` (solo si propones un término nuevo para `docs/GLOSSARY.md`)

Cualquier otro cambio hace fallar `verify-scope`. **No escribas ni leas el fichero del Oracle**
(`src/ccaa/tests/test_extremadura_tax_liability_oracle.catala_en.md`): sus casos son ciegos y verlos invalida la auditoría.

## Verificación (rápida: una sola sesión de `nix develop`)

Mientras escribes, itera **solo** con el intérprete: detecta el error de sintaxis o de contrato en
segundos y no compila los tres backends para nada (el cruce compilado lo corre
`cross_check_wave2.py` al fusionar tu rama con la del Oracle).

**Toda** llamada a `clerk` va dentro de `scripts/clerk_slot.sh`: la máquina admite como mucho dos
compilaciones a la vez (`flock`) y el script espera su plaza; no lo saltes ni lances `clerk` suelto.

- Iteración: `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk test --backend interpret src/ccaa/tests/test_extremadura_tax_liability.catala_en.md'`

Puerta de cierre, en este orden y con **una sola** invocación a `nix develop`:

1. `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk typecheck && clerk test --backend interpret src/ccaa/tests/test_extremadura_tax_liability.catala_en.md'`
   — el `typecheck` es del proyecto entero (siempre); el `test` es **solo de tu módulo**.
2. `python3 scripts/check_legal_text.py --file src/ccaa/2026/extremadura/extremadura_tax_liability.catala_en.md` — compara tu texto párrafo a párrafo
   contra `sources/` en 0,3 s. Si este checkout aún no tiene `--file` (llega con la fusión de
   `Pipe 3/4` y responde «unrecognized arguments»), corre `python3 scripts/check_legal_text.py` sin
   argumentos (~58 s) y espera: no lo omitas.
3. `python3 scripts/check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures && python3 scripts/check_contracts.py && python3 scripts/check_boundaries.py && python3 scripts/orchestrate_wave2.py verify-scope W2-EX-16 --role coder`
   — el texto legal ya lo comprobó el paso 2 (de ahí `--skip-legal-text`) y el índice de símbolos y la
   puerta de cierres los completa el Integrador al fusionar. `check_boundaries.py` es la puerta de
   las fronteras: cada umbral `u` en `u-0.01`, `u` y `u+0.01`, y la evidencia de las clases de borde
   que declara el ticket; si tu fichero no la cubre, el cruce automático no puede dar verde.

No corras `clerk test` de otros módulos ni `--backend ocaml|python|c`: son de sus tickets y del cruce.

## Cierre JSON obligatorio

Escribe `docs/ticket_reports/W2-EX-16__coder.json` con el esquema de `docs/ticket_reports/schema.json`:
`thresholds_verified`, `edge_classes_verified` (solo las cuatro clases cerradas), `decisions`
(con `adr` cuando la decisión se apoye en un ADR), `open_doubts` y `checks_run` con `status` y
`duration_seconds` medidos.
**No uses ficheros compartidos en `/tmp`** (copias de seguridad, sondas, borradores): otros agentes trabajan en paralelo y se pisan. Usa un directorio propio creado con `mktemp -d` o uno dentro de tu worktree que no commitees. Antes de commitear, comprueba que tu fichero empieza por `> Using` de TU módulo y que sus scopes llevan TU prefijo.

**Ninguna otra línea de tu fichero puede empezar por `>`**: fuera de las directivas Catala (`> Module`, `> Using`, `> Include`), Catala lee cualquier `>` inicial como directiva de módulo y el `typecheck` global rompe. Las notas del BOE tipo `> <small>…</small>` que copies del extracto van **sin el `>` inicial** o sangradas.
Commits en español en la rama del worktree; sin push ni PR.


## Nota del orquestador (lanzamiento anticipado)
Este cierre se lanza antes de que estén integrados todos los tickets de los que depende: algunos módulos de tu comunidad pueden ser todavía el esqueleto cableado con su `catala-metadata` congelada. Trabaja **solo** contra esa interfaz congelada (los `scope` y campos declarados), no toques ningún otro módulo ni test y no supongas comportamientos que la spec no fije. Si un test no puede ejecutarse porque un módulo del que dependes aún es esqueleto, déjalo escrito, anótalo en tu cierre JSON como check `skipped` con el motivo, y entrega igualmente: el cruce se hará cuando se integren las dependencias.
