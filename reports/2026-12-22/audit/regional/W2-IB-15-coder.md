Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Catala Coder**.
Ticket `W2-IB-15` — comunidad `illes_balears` — artículos: LIRPF 73, LIRPF 77.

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

Norma fijada de la comunidad (el único texto admisible): `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md (BOE-A-2014-6925, commit 7662a9e5c3e3b2220359bd58185c68a1ce678915)`.
Son 24 líneas exactas de `sources/`, sacadas de los `source_lines`
del ticket (techo 450). Pégalo **intacto**: `scripts/check_legal_text.py`
compara párrafo a párrafo contra `sources/`; prohibido resumir o parafrasear. Si te hace
falta un párrafo que no está aquí, ábrelo en `sources/` con la ruta y las líneas de su bloque.

Ninguna de las 5 línea(s) de este extracto que empiezan
por `>` es una directiva de módulo: son notas del BOE (`> <small>…</small>`). Al
copiarlas a un `.catala_en.md`, **quita el `>` inicial** o sangra la línea: Catala
trata cualquier `>` inicial como directiva (`> Module`, `> Using`, `> Include`) y rompe
el `typecheck` global.

### cuota_integra — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2630–2633

```text
###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

```

### cuota_liquida — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2704–2723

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

## Spec congelada por el Planner (no la cambies)

Esta es la `catala-metadata` congelada del ticket, con su huella
`077b5a7853d6503977980ac418565d3030f0e2b7a57e4ecc8e22c04d7fb1c961`.
Si crees que está mal, **no la edites**: cierra el ticket con la duda en `open_doubts`.
Tu módulo ya existe como esqueleto en `main`, con la interfaz pública de esta spec. Si el
esqueleto lleva líneas de sub-scope comentadas (`# [sub-scope de la spec congelada; …]`), sustituye
su bloque `catala-metadata` por la spec de aquí **completa y sin cambios** al escribir el bloque
`catala` que define las entradas de esos sub-scopes.

```catala-metadata
declaration scope BalearicIslandsTaxLiability:
  # Art. 56.3 LIRPF y art. 2 del Decreto Legislativo 1/2014: el mínimo autonómico y el mínimo
  # estatal antes de la modulación; su diferencia es el ajuste del art. 56.3.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % lo resta el art. 67.1.b) a
  # la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I del Decreto
  # Legislativo 1/2014 que el contribuyente aplica, cada una con sus límites y con las
  # incompatibilidades resueltas por quien llama. El orden lo fija el texto: las deducciones por
  # nacimiento (art. 6 ter.7) y por adopción (art. 6 quater.6) se aplican en primer lugar.
  input regional_deductions content list of money
  # Art. 6 ter.1 y 6 quater.1: «La aplicación de estas deducciones no puede dar como resultado
  # una cuota líquida negativa». Art. 77.2 LIRPF: la cuota líquida autonómica no puede ser
  # negativa.
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope BalearicIslands_scale.BalearicIslandsGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```

Scopes obligatorios:
- BalearicIslandsTaxLiability

Umbrales de frontera del backlog (los válidos son los del texto legal; cada umbral `u` lleva tests
en `u-0.01`, `u` y `u+0.01`, y `$0` en `$0` y `$0.01`): $0

## ADR que aplican a este ticket (solo los apartados que lo mencionan)

No los leas enteros: aquí está lo que un ADR dice de tus artículos, y manda sobre tu lectura.

Son 1 apartados elegidos porque nombran el ticket o sus artículos. Lista completa de ADR, solo
para consulta si ninguno resuelve tu duda: `docs/ADR/001-territorio-fiscal.md`, `docs/ADR/002-umbrales-de-edad.md`, `docs/ADR/003-convenciones-de-modelado.md`, `docs/ADR/004-dudas-planner-oleada-2a.md`, `docs/ADR/005-dudas-planner-oleada-2b-canario.md`, `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md`, `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md`.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §4 (Illes Balears)

**Pregunta.** ¿El mínimo general del contribuyente se incrementa en el 10 % del art. 2? La página del Manual dedicada a Illes Balears dice 6.105 euros «por importe del mínimo por contribuyente general», el cuadro comparativo del mismo Manual dice 5.550 euros y la enumeración del art. 2 no incluye el mínimo general.

**Texto fijado** (`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:226-236`):

> ###### Artículo 2. Incremento del mínimo personal y familiar.
>
> Se incrementan en un 10 % los importes correspondientes a los mínimos del contribuyente, por descendientes y por discapacidad, que forman parte del mínimo personal y familiar, siguientes:
>
> a) El mínimo del contribuyente mayor de sesenta y cinco años y mayor de setenta y cinco años.
>
> b) El mínimo por el segundo, el mínimo por el tercero y el mínimo por el cuarto y siguientes descendientes.
>
> c) El mínimo por ascendientes.
>
> d) El mínimo por discapacidad.

El mínimo general no incrementado es el del art. 57.1 LIRPF (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2118`):

> 1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

**Manual de la AEAT.** Se contradice a sí mismo, y las dos páginas se han descargado enteras:

- «Comunidad Autónoma de las Illes Balears: Importes de los mínimos del contribuyente, por descendientes y por discapacidad» (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c14-adecuacion-impuesto-circunstancias-personales/minimo-autonomico-personal-familiar/comunidad-autonoma-illes-balears.html>), bajo el epígrafe «Mínimo del contribuyente mayor de 65 años»: «6.105 euros anuales por importe del mínimo por contribuyente general / Más 1.265 euros anuales por contribuyente mayor de 65 años. / Adicionalmente 1.540 euros anuales por contribuyente mayor de 75 años.»
- «Cuadro comparativo de los importes de los mínimos personales y familiares, estatal y autonómicos para 2025» (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c14-adecuacion-impuesto-circunstancias-personales/minimo-autonomico-personal-familiar/cuadro-minimos-personales-familiares-estatal-autonomicos.html>), fila «C.A Illes Balears»: «5.550 euros anuales, en general. / 6.105 euros anuales si tiene más de 65 años / + 1.265 euros anuales, mayor de 65 años / + 1.540 euros anuales adicionales, mayor de 75 años.»

**El Manual no desempata; el texto fijado sí.** El art. 2 cierra su enumeración con «siguientes:» y la letra a) nombra solo «el mínimo del contribuyente mayor de sesenta y cinco años y mayor de setenta y cinco años»: es una lista cerrada y el mínimo general no está en ella. Los 6.105 euros de la primera página son, además, el mínimo general de **Asturias** (art. 2 bis.1 del Decreto Legislativo 2/2014, `sources/ccaa/2026/asturias/BOE-A-2015-945.md:197`), y la página balear reproduce literalmente las tres primeras líneas de la página asturiana del mismo Manual: es un error de copia, no una segunda lectura. La cifra 6.105 es también exactamente 5.550 × 1,1, de modo que quien lea el art. 2 como un incremento general obtiene la misma cifra por otra vía; el texto, la enumeración cerrada y el cuadro comparativo («5.550 euros anuales, en general») dicen lo contrario.

**Decisión.** El mínimo general del contribuyente en Illes Balears es **5.550,00 euros** y **no se incrementa**. El 10 % alcanza solo a los cuatro supuestos enumerados: el incremento por mayor de 65 años (1.265,00), el incremento adicional por mayor de 75 años (1.540,00), el segundo, tercero y cuarto y siguientes descendientes (2.970,00 / 4.400,00 / 4.950,00), los ascendientes (1.265,00 más 1.540,00) y el mínimo por discapacidad (3.300,00 / 9.900,00 más 3.300,00). El primer descendiente (2.400,00) y el aumento por menor de tres años (2.800,00) quedan en la cuantía estatal.

**Caso de control numérico** (`W2-IB-02`). Entradas: `taxpayer_birth_date = 1960-03-15`, `accrual_date = 2026-12-31` → 66 años cumplidos a la fecha de devengo (arts. 57 y 61.3.ª LIRPF y ADR 002), sin descendientes, ascendientes ni discapacidad. Cálculo a mano: `5.550,00 + 1.265,00 =` **`regional_taxpayer_personal_allowance = $6,815.00`**. Bajo la lectura que incrementa el mínimo general serían `6.105,00 + 1.265,00 = 7.370,00`, 555,00 euros más de mínimo. Y el ajuste del art. 56.3 LIRPF que publica el cierre (`W2-IB-15`) es `6.815,00 − (5.550,00 + 1.150,00) =` **`$115.00`**.

## Archivos que puedes crear o editar

- `src/ccaa/2026/illes_balears/balearicislands_tax_liability.catala_en.md` (tu módulo)
- `src/ccaa/tests/test_balearicislands_tax_liability.catala_en.md` (tus tests de frontera)
- `docs/ticket_reports/W2-IB-15__coder.json` (cierre JSON)
- `docs/glossary_proposals/W2-IB-15.md` (solo si propones un término nuevo para `docs/GLOSSARY.md`)

Cualquier otro cambio hace fallar `verify-scope`. **No escribas ni leas el fichero del Oracle**
(`src/ccaa/tests/test_balearicislands_tax_liability_oracle.catala_en.md`): sus casos son ciegos y verlos invalida la auditoría.

## Verificación (rápida: una sola sesión de `nix develop`)

Mientras escribes, itera **solo** con el intérprete: detecta el error de sintaxis o de contrato en
segundos y no compila los tres backends para nada (el cruce compilado lo corre
`cross_check_wave2.py` al fusionar tu rama con la del Oracle).

**Toda** llamada a `clerk` va dentro de `scripts/clerk_slot.sh`: la máquina admite como mucho dos
compilaciones a la vez (`flock`) y el script espera su plaza; no lo saltes ni lances `clerk` suelto.

- Iteración: `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk test --backend interpret src/ccaa/tests/test_balearicislands_tax_liability.catala_en.md'`

Puerta de cierre, en este orden y con **una sola** invocación a `nix develop`:

1. `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk typecheck && clerk test --backend interpret src/ccaa/tests/test_balearicislands_tax_liability.catala_en.md'`
   — el `typecheck` es del proyecto entero (siempre); el `test` es **solo de tu módulo**.
2. `python3 scripts/check_legal_text.py --file src/ccaa/2026/illes_balears/balearicislands_tax_liability.catala_en.md` — compara tu texto párrafo a párrafo
   contra `sources/` en 0,3 s. Si este checkout aún no tiene `--file` (llega con la fusión de
   `Pipe 3/4` y responde «unrecognized arguments»), corre `python3 scripts/check_legal_text.py` sin
   argumentos (~58 s) y espera: no lo omitas.
3. `python3 scripts/check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures && python3 scripts/check_contracts.py && python3 scripts/check_boundaries.py && python3 scripts/orchestrate_wave2.py verify-scope W2-IB-15 --role coder`
   — el texto legal ya lo comprobó el paso 2 (de ahí `--skip-legal-text`) y el índice de símbolos y la
   puerta de cierres los completa el Integrador al fusionar. `check_boundaries.py` es la puerta de
   las fronteras: cada umbral `u` en `u-0.01`, `u` y `u+0.01`, y la evidencia de las clases de borde
   que declara el ticket; si tu fichero no la cubre, el cruce automático no puede dar verde.

No corras `clerk test` de otros módulos ni `--backend ocaml|python|c`: son de sus tickets y del cruce.

## Cierre JSON obligatorio

Escribe `docs/ticket_reports/W2-IB-15__coder.json` con el esquema de `docs/ticket_reports/schema.json`:
`thresholds_verified`, `edge_classes_verified` (solo las cuatro clases cerradas), `decisions`
(con `adr` cuando la decisión se apoye en un ADR), `open_doubts` y `checks_run` con `status` y
`duration_seconds` medidos.
**No uses ficheros compartidos en `/tmp`** (copias de seguridad, sondas, borradores): otros agentes trabajan en paralelo y se pisan. Usa un directorio propio creado con `mktemp -d` o uno dentro de tu worktree que no commitees. Antes de commitear, comprueba que tu fichero empieza por `> Using` de TU módulo y que sus scopes llevan TU prefijo.

**Ninguna otra línea de tu fichero puede empezar por `>`**: fuera de las directivas Catala (`> Module`, `> Using`, `> Include`), Catala lee cualquier `>` inicial como directiva de módulo y el `typecheck` global rompe. Las notas del BOE tipo `> <small>…</small>` que copies del extracto van **sin el `>` inicial** o sangradas.
Commits en español en la rama del worktree; sin push ni PR.


## Nota del orquestador (lanzamiento anticipado)
Este cierre se lanza antes de que estén integrados todos los tickets de los que depende: algunos módulos de tu comunidad pueden ser todavía el esqueleto cableado con su `catala-metadata` congelada. Trabaja **solo** contra esa interfaz congelada (los `scope` y campos declarados), no toques ningún otro módulo ni test y no supongas comportamientos que la spec no fije. Si un test no puede ejecutarse porque un módulo del que dependes aún es esqueleto, déjalo escrito, anótalo en tu cierre JSON como check `skipped` con el motivo, y entrega igualmente: el cruce se hará cuando se integren las dependencias.
