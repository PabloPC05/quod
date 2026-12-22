Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Catala Coder**.
Ticket `W2-MU-18` — comunidad `murcia` — artículos: LIRPF 73, LIRPF 77.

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

Norma fijada de la comunidad (el único texto admisible): `sources/ccaa/2026/murcia/BOE-A-2011-10542.md (BOE-A-2011-10542, commit 902fb303105ff498f4a69fb57d09f814e1c0e1d5)`.
Son 46 líneas exactas de `sources/`, sacadas de los `source_lines`
del ticket (techo 450). Pégalo **intacto**: `scripts/check_legal_text.py`
compara párrafo a párrafo contra `sources/`; prohibido resumir o parafrasear. Si te hace
falta un párrafo que no está aquí, ábrelo en `sources/` con la ruta y las líneas de su bloque.

Ninguna de las 11 línea(s) de este extracto que empiezan
por `>` es una directiva de módulo: son notas del BOE (`> <small>…</small>`). Al
copiarlas a un `.catala_en.md`, **quita el `>` inicial** o sangra la línea: Catala
trata cualquier `>` inicial como directiva (`> Module`, `> Using`, `> Include`) y rompe
el `typecheck` global.

### cuota_integra_art_73 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2630–2633

```text
###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

```

### cuota_liquida_art_77 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2704–2723

```text
###### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

> <small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

> <small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

> <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

> <small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5</small>

```

### escala_y_minimo_art_74 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2634–2655

```text
###### Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.

> <small>Se modifica el apartado 1, con efectos desde 1 de enero de 2011, por el art. 62.2 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).</small>

> <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2010 por el art. 68.2 de la Ley 26/2009, de 23 de diciembre. [Ref. BOE-A-2009-20765](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20765)</small>

> <small>Se modifica por la disposición final 2.9 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

> <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2009 por el art. 67.2 de la Ley 2/2008, de 23 de diciembre. [Ref. BOE-A-2008-20744](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-20744)</small>

> <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2008 por el art. 67.2 de la Ley 51/2007, de 28 de diciembre. [Ref. BOE-A-2007-22295](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-22295)</small>

```

## Spec congelada por el Planner (no la cambies)

Esta es la `catala-metadata` congelada del ticket, con su huella
`f1ab541bdd5a16762f8a3033dbb8e53731c051bc2dcc542ee6f83136b40b0388`.
Si crees que está mal, **no la edites**: cierra el ticket con la duda en `open_doubts`.
Tu módulo ya existe como esqueleto en `main`, con la interfaz pública de esta spec. Si el
esqueleto lleva líneas de sub-scope comentadas (`# [sub-scope de la spec congelada; …]`), sustituye
su bloque `catala-metadata` por la spec de aquí **completa y sin cambios** al escribir el bloque
`catala` que define las entradas de esos sub-scopes.

```catala-metadata
declaration scope MurciaTaxLiability:
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 56.3 LIRPF: el mínimo autonómico de la Región de Murcia es el estatal, porque la
  # Comunidad no ha aprobado incrementos ni disminuciones.
  input state_personal_and_family_allowance content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en
  # los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % lo resta el
  # art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I del Decreto
  # Legislativo 1/2010 y de su disposición transitoria única que el contribuyente aplica,
  # cada una ya con sus límites y con las incompatibilidades resueltas por quien llama.
  input regional_deductions content list of money
  internal article_68_half_of_deductions content decimal
  internal regional_deductions_total content decimal
  internal total_deductions content decimal
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope Murcia_scale.MurciaGrossTax
  output regional_personal_and_family_allowance content money
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
  # Art. 77.2 LIRPF: «El resultado de las operaciones a que se refiere el apartado anterior
  # no podrá ser negativo».
  output regional_net_tax_liability content money
```

Scopes obligatorios:
- MurciaTaxLiability

Umbrales de frontera del backlog (los válidos son los del texto legal; cada umbral `u` lleva tests
en `u-0.01`, `u` y `u+0.01`, y `$0` en `$0` y `$0.01`): (no aplica)

## ADR que aplican a este ticket (solo los apartados que lo mencionan)

No los leas enteros: aquí está lo que un ADR dice de tus artículos, y manda sobre tu lectura.

Son 2 apartados elegidos porque nombran esta comunidad (ninguno cita el ticket por su nombre). Lista completa de ADR, solo
para consulta si ninguno resuelve tu duda: `docs/ADR/001-territorio-fiscal.md`, `docs/ADR/002-umbrales-de-edad.md`, `docs/ADR/003-convenciones-de-modelado.md`, `docs/ADR/004-dudas-planner-oleada-2a.md`, `docs/ADR/005-dudas-planner-oleada-2b-canario.md`, `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md`, `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md`.

### `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §7 (Murcia)

**Pregunta.** «El importe de la deducción por hijo a cargo se calculará de forma proporcional al número de días trabajados», sin fijar el denominador ni si la cuantía de 400 euros por persona dependiente a cargo del apartado 1 entra en el prorrateo.

**Texto fijado** (`sources/ccaa/2026/murcia/BOE-A-2011-10542.md:477`): «4. El importe de la deducción por hijo a cargo se calculará de forma proporcional al número de días trabajados.», con las cuantías del apartado 1 en `:463-471`: «– 300 euros si se trata del primer hijo. – 350 euros si se trata del segundo hijo. – 400 euros si se trata del tercer hijo o sucesivos. – 400 euros por persona dependiente a su cargo.»

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-region-murcia/mujeres-trabajadoras.html>, «Página actualizada: 17/marzo/2026»): «El importe de la deducción por cada hijo menor de 18 años o persona dependiente a su cargo se calculará de forma proporcional al número de días trabajados durante el período impositivo.»

**Decisión.** El texto admite dos lecturas sobre el alcance («por hijo a cargo» frente a «la deducción» del apartado 1) y **el Manual desempata**: el prorrateo alcanza a **todas las cuantías del apartado 1**, también a los 400 euros por persona dependiente a cargo. El denominador es el **número de días del período impositivo** —365 en 2026, 366 en un año bisiesto—, que aporta el llamador, y la proporción se compone en `decimal` con un único redondeo por sumando (ADR 003 §3.d.1). Los días de alta parcial cuentan **enteros**: el texto habla de «días trabajados» y un día se trabaja o no se trabaja, así que el llamador entrega un entero y no hay fracción de día que prorratear. Con `days_worked = 0` la deducción es 0,00 y con `days_worked = days_in_tax_period` es la cuantía íntegra (las dos fronteras del umbral).

**Caso de control.** Entradas: primer hijo (300,00), segundo hijo (350,00) y una persona dependiente a cargo (400,00); `days_worked = 182`; `days_in_tax_period = 365`; base imponible general 19.999,99 y del ahorro 0,00 (≤ 20.000 en individual). Cálculo a mano: proporción = 182 ÷ 365 = 0,4986301369…; 300,00 × … = 149,589041 → 149,59; 350,00 × … = 174,520548 → 174,52; 400,00 × … = 199,452055 → 199,45; **total 523,56** (sin prorratear la persona dependiente serían 324,11). Fronteras: `days_worked = 0` → **0,00**; `days_worked = 365` → **1.050,00**.

### `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §8 (Murcia)

**Pregunta.** El apartado 4 de la disposición transitoria remite el tramo autonómico de la deducción por inversión en vivienda habitual de las inversiones anteriores a 1-1-2013 a «la normativa estatal reguladora del régimen transitorio». El art. 78.2.a) de la LIRPF a 31-12-2012 da el 7,5 % «si la Comunidad Autónoma no hubiese aprobado los porcentajes», y `sources/` no fija la norma murciana anterior a 2013 que permitiría comprobar si Murcia aprobó otro porcentaje.

**Texto fijado** (`sources/ccaa/2026/murcia/BOE-A-2011-10542.md:1902`): «4. La aplicación del tramo autonómico de la deducción por inversión en vivienda habitual para los contribuyentes que hubiesen invertido en ésta con anterioridad a 1 de enero de 2013, se realizará en los términos y condiciones que establezca la normativa estatal reguladora del régimen transitorio aplicable a la citada deducción.» Y `sources/aux/2012/BOE-A-2006-20764.pre2013-898f5be7b355.md:2157-2167`, art. 78: «1. El tramo autonómico de la deducción por inversión en vivienda habitual regulada en el artículo 68.1 de esta Ley será el resultado de aplicar a la base de la deducción, de acuerdo con los requisitos y circunstancias previstas en el mismo, los porcentajes que, conforme a lo dispuesto en la Ley 22/2009 […] hayan sido aprobados por la Comunidad Autónoma. 2. Si la Comunidad Autónoma no hubiese aprobado los porcentajes a que se refiere el apartado anterior, serán de aplicación los siguientes: a) Con carácter general el 7,5 por ciento.»

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-region-murcia/regimen-transitorio-deduccion-inversion-vivienda-habitual.html>, «Página actualizada: 29/septiembre/2026»): la página solo tiene dos epígrafes, «Contribuyentes que practicaron la deducción en los ejercicios 2001 a 2012» y «Contribuyentes que practicaron la deducción en los ejercicios 1998 a 2000», y no publica ningún porcentaje del tramo autonómico de la deducción estatal. Añade, eso sí: «Importante: el régimen transitorio de la deducción por inversión en vivienda habitual resulta compatible con la aplicación de la deducción autonómica “Por adquisición de nueva vivienda habitual o ampliación de la vivienda habitual actual por familias numerosas”.» **No resuelve** el porcentaje, porque esa página no lo trata.

**Decisión.** Se aplica el **7,5 % del art. 78.2.a) LIRPF**, con la base máxima de 9.040 euros del art. 68.1.1.º en su redacción de 2012, sobre las cantidades satisfechas por el contribuyente. El art. 78.1 solo admite un porcentaje propio de la Comunidad si lo ha «aprobado» para ese tramo, y el texto fijado de Murcia no lo hace: la deducción del art. 1.Uno (el 5 % para menores de 40 años) es una deducción autonómica propia, con requisitos propios —edad, base imponible y base del ahorro— y se aplica junto al tramo estatal, como confirma el hecho de que su disposición transitoria primera.2 remita a ella por separado; y el propio apartado 4 remite el tramo a la normativa estatal en lugar de cuantificarlo. No hace falta fijar en `sources/` la norma murciana anterior a 2013 para decidir el 7,5 %: si Murcia hubiera aprobado un porcentaje del art. 78, el texto refundido lo conservaría o lo citaría en su disposición transitoria, y no lo hace. **Riesgo documentado:** si un contraste con Renta WEB o con la norma anterior a 2013 mostrara otro porcentaje, este apartado pasa a «Reemplazado» y se recongela W2-MU-03.

**Caso de control.** Entradas: cantidades invertidas en la vivienda con anterioridad a 1-1-2013, satisfechas en 2026, 12.000,00; un solo contribuyente; requisitos del régimen transitorio cumplidos. Cálculo a mano: base = `Money.min of 12.000,00, 9.040,00` = 9.040,00; deducción = 7,5 % × 9.040,00 = **678,00**. Con 5.000,00 satisfechos: 7,5 % × 5.000,00 = **375,00**.

## Archivos que puedes crear o editar

- `src/ccaa/2026/murcia/murcia_tax_liability.catala_en.md` (tu módulo)
- `src/ccaa/tests/test_murcia_tax_liability.catala_en.md` (tus tests de frontera)
- `docs/ticket_reports/W2-MU-18__coder.json` (cierre JSON)
- `docs/glossary_proposals/W2-MU-18.md` (solo si propones un término nuevo para `docs/GLOSSARY.md`)

Cualquier otro cambio hace fallar `verify-scope`. **No escribas ni leas el fichero del Oracle**
(`src/ccaa/tests/test_murcia_tax_liability_oracle.catala_en.md`): sus casos son ciegos y verlos invalida la auditoría.

## Verificación (rápida: una sola sesión de `nix develop`)

Mientras escribes, itera **solo** con el intérprete: detecta el error de sintaxis o de contrato en
segundos y no compila los tres backends para nada (el cruce compilado lo corre
`cross_check_wave2.py` al fusionar tu rama con la del Oracle).

**Toda** llamada a `clerk` va dentro de `scripts/clerk_slot.sh`: la máquina admite como mucho dos
compilaciones a la vez (`flock`) y el script espera su plaza; no lo saltes ni lances `clerk` suelto.

- Iteración: `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk test --backend interpret src/ccaa/tests/test_murcia_tax_liability.catala_en.md'`

Puerta de cierre, en este orden y con **una sola** invocación a `nix develop`:

1. `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk typecheck && clerk test --backend interpret src/ccaa/tests/test_murcia_tax_liability.catala_en.md'`
   — el `typecheck` es del proyecto entero (siempre); el `test` es **solo de tu módulo**.
2. `python3 scripts/check_legal_text.py --file src/ccaa/2026/murcia/murcia_tax_liability.catala_en.md` — compara tu texto párrafo a párrafo
   contra `sources/` en 0,3 s. Si este checkout aún no tiene `--file` (llega con la fusión de
   `Pipe 3/4` y responde «unrecognized arguments»), corre `python3 scripts/check_legal_text.py` sin
   argumentos (~58 s) y espera: no lo omitas.
3. `python3 scripts/check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures && python3 scripts/check_contracts.py && python3 scripts/check_boundaries.py && python3 scripts/orchestrate_wave2.py verify-scope W2-MU-18 --role coder`
   — el texto legal ya lo comprobó el paso 2 (de ahí `--skip-legal-text`) y el índice de símbolos y la
   puerta de cierres los completa el Integrador al fusionar. `check_boundaries.py` es la puerta de
   las fronteras: cada umbral `u` en `u-0.01`, `u` y `u+0.01`, y la evidencia de las clases de borde
   que declara el ticket; si tu fichero no la cubre, el cruce automático no puede dar verde.

No corras `clerk test` de otros módulos ni `--backend ocaml|python|c`: son de sus tickets y del cruce.

## Cierre JSON obligatorio

Escribe `docs/ticket_reports/W2-MU-18__coder.json` con el esquema de `docs/ticket_reports/schema.json`:
`thresholds_verified`, `edge_classes_verified` (solo las cuatro clases cerradas), `decisions`
(con `adr` cuando la decisión se apoye en un ADR), `open_doubts` y `checks_run` con `status` y
`duration_seconds` medidos.
**No uses ficheros compartidos en `/tmp`** (copias de seguridad, sondas, borradores): otros agentes trabajan en paralelo y se pisan. Usa un directorio propio creado con `mktemp -d` o uno dentro de tu worktree que no commitees. Antes de commitear, comprueba que tu fichero empieza por `> Using` de TU módulo y que sus scopes llevan TU prefijo.

**Ninguna otra línea de tu fichero puede empezar por `>`**: fuera de las directivas Catala (`> Module`, `> Using`, `> Include`), Catala lee cualquier `>` inicial como directiva de módulo y el `typecheck` global rompe. Las notas del BOE tipo `> <small>…</small>` que copies del extracto van **sin el `>` inicial** o sangradas.
Commits en español en la rama del worktree; sin push ni PR.


## Nota del orquestador (lanzamiento anticipado)
Este cierre se lanza antes de que estén integrados todos los tickets de los que depende: algunos módulos de tu comunidad pueden ser todavía el esqueleto cableado con su `catala-metadata` congelada. Trabaja **solo** contra esa interfaz congelada (los `scope` y campos declarados), no toques ningún otro módulo ni test y no supongas comportamientos que la spec no fije. Si un test no puede ejecutarse porque un módulo del que dependes aún es esqueleto, déjalo escrito, anótalo en tu cierre JSON como check `skipped` con el motivo, y entrega igualmente: el cruce se hará cuando se integren las dependencias.
