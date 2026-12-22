Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Test & Oracle**.
Ticket `W2-CB-18` — comunidad `cantabria` — artículos: LIRPF 73, LIRPF 77 — módulo `Cantabria_tax_liability`.

Eres el Oracle ciego de este ticket. **No leas ni abras el módulo del Coder ni sus tests**: no
forman parte de tu material y no se te dan sus rutas a propósito. Tu valor es que tus casos se
deduzcan del texto legal y de la spec, no de la implementación: si un caso falla, el hallazgo es
que el módulo o la spec están mal, y se escala con el cierre JSON.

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

Norma fijada de la comunidad (el único texto admisible): `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md (BOCT-c-2008-90028, commit b0a707d5bcda0b0fbd8c44276ecee5cce047b603)`.
Son 17 líneas exactas de `sources/`, sacadas de los `source_lines`
del ticket (techo 450). Pégalo **intacto**: `scripts/check_legal_text.py`
compara párrafo a párrafo contra `sources/`; prohibido resumir o parafrasear. Si te hace
falta un párrafo que no está aquí, ábrelo en `sources/` con la ruta y las líneas de su bloque.

### cuota_integra_autonomica_art_73 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2630–2632

```text
###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.
```

### cuota_liquida_autonomica_art_77 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2704–2712

```text
###### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.
```

### minimo_art_56_3 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2106–2110

```text
Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.
```

## Spec congelada por el Planner (material de trabajo, no la edites)

Huella `cbeac71987621e86f3bd16f32c9ad4aa320b9f722e622a87f21b47c416d9363c`.
Si contradice el BOE, no la cambies: ábrelo como duda.

```catala-metadata
declaration scope CantabriaTaxLiability:
  # Art. 56.3 LIRPF: el mínimo personal y familiar se incrementa o disminuye «en los importes que
  # [...] hayan sido aprobados por la Comunidad Autónoma». Cantabria no ha aprobado importes
  # propios, así que el mínimo autonómico coincide con el estatal y el ajuste del art. 56.3 es
  # cero; la salida existe para cerrar la interfaz de `Minimo_personal` (W1-11).
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el art. 67.1.b) a
  # la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones del art. 2 del Decreto Legislativo 62/2008 que el contribuyente
  # aplica, cada una ya con sus límites y con la incompatibilidad resuelta por quien llama.
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope Cantabria_scale.CantabriaGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```

## ADR que aplican a este ticket (solo los apartados que lo mencionan)

No los leas enteros: aquí está lo que un ADR dice de tus artículos, y manda sobre tu lectura.

Ningún apartado de los ADR menciona este ticket ni sus artículos. Si te surge una
duda, consulta solo el que corresponda: `docs/ADR/001-territorio-fiscal.md`, `docs/ADR/002-umbrales-de-edad.md`, `docs/ADR/003-convenciones-de-modelado.md`, `docs/ADR/004-dudas-planner-oleada-2a.md`, `docs/ADR/005-dudas-planner-oleada-2b-canario.md`, `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md`, `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md`.

## Qué escribes

Un fichero `.catala_en.md` de tests con escenarios `#[test]` independientes y valores esperados
**deducidos del texto legal a mano** (no de una ejecución). Tu fichero: `src/ccaa/tests/test_cantabria_tax_liability_oracle.catala_en.md`.
Cubre, como mínimo:

- Las fronteras de cada umbral declarado: `u-0.01`, `u` y `u+0.01` de cada importe y el valor
  exacto de los umbrales en años o porcentajes. Umbrales del backlog: $0.
- Las clases de entrada declaradas: empty_and_singleton_list, negative_money. Cada clase necesita su evidencia: un importe
  negativo literal, un divisor a `$0`/`0`, una lista vacía y otra de un solo elemento, y una fecha
  de fin de mes o un 29 de febrero bisiesto.
- Los tramos de la escala autonómica en sus límites (el límite pertenece al tramo inferior,
  ADR 003 §1.2) y la coherencia de la columna «cuota íntegra» del cuadro del BOE.
- La cadena de excepciones: cada `label` que el texto haga prevalecer sobre otro.

## Comprobaciones y cierre

**Toda** llamada a `clerk` va dentro de `scripts/clerk_slot.sh`: la máquina admite como mucho dos
compilaciones a la vez (`flock`) y el script espera su plaza; no lo saltes ni lances `clerk` suelto.

1. `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk typecheck'` (una sola
   sesión de `nix develop`; el `typecheck` es del proyecto entero).
2. **Tu puerta es `clerk typecheck` en verde**, que prueba que tus tests encajan con la
   `catala-metadata` congelada. NO ejecutes `clerk test` como criterio de entrega: trabajas en
   paralelo al Coder sobre un esqueleto sin lógica y tus aserciones fallarían por construcción.
   El cruce de tus tests contra la implementación lo hace la auditoría *streaming* al juntar las
   dos ramas.
3. `python3 scripts/orchestrate_wave2.py verify-scope W2-CB-18 --role oracle`: solo puedes
   haber tocado `src/ccaa/tests/test_cantabria_tax_liability_oracle.catala_en.md` y `docs/ticket_reports/W2-CB-18__oracle.json`.
4. `python3 scripts/check_boundaries.py`: es la puerta de las fronteras de tu fichero. Cada umbral
   `u` del ticket necesita `u-0.01`, `u` y `u+0.01`, y cada clase de borde declarada su evidencia
   (importe negativo literal, divisor a `$0`/`0`, lista vacía y lista de un solo elemento, y fecha de
   fin de mes o 29 de febrero bisiesto). Si falta alguna, el cruce automático no puede dar verde.
5. Escribe `docs/ticket_reports/W2-CB-18__oracle.json` con `docs/ticket_reports/schema.json`, con
   `open_doubts` para cada discrepancia entre la spec congelada y el texto legal (severidad
   `alta` y `needs_adr: true` si la spec contradice el BOE).

**No uses ficheros compartidos en `/tmp`** (copias de seguridad, sondas, borradores): otros agentes trabajan en paralelo y se pisan. Usa un directorio propio creado con `mktemp -d` o uno dentro de tu worktree que no commitees. Antes de commitear, comprueba que tu fichero empieza por `> Using` de TU módulo y que sus scopes llevan TU prefijo.

**Ninguna otra línea de tu fichero puede empezar por `>`**: fuera de las directivas Catala (`> Module`, `> Using`, `> Include`), Catala lee cualquier `>` inicial como directiva de módulo y el `typecheck` global rompe. Las notas del BOE tipo `> <small>…</small>` que copies del extracto van **sin el `>` inicial** o sangradas.
Commits en español en la rama del worktree; sin push ni PR. En el informe, di qué casos escribiste,
con el cálculo a mano de cada valor esperado desde el BOE, para que la auditoría *streaming* los
cruce con la implementación.


## Nota del orquestador (lanzamiento anticipado)
Este cierre se lanza antes de que estén integrados todos los tickets de los que depende: algunos módulos de tu comunidad pueden ser todavía el esqueleto cableado con su `catala-metadata` congelada. Trabaja **solo** contra esa interfaz congelada (los `scope` y campos declarados), no toques ningún otro módulo ni test y no supongas comportamientos que la spec no fije. Si un test no puede ejecutarse porque un módulo del que dependes aún es esqueleto, déjalo escrito, anótalo en tu cierre JSON como check `skipped` con el motivo, y entrega igualmente: el cruce se hará cuando se integren las dependencias.
