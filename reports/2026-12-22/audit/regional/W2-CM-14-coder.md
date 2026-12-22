Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Catala Coder**.
Ticket `W2-CM-14` — comunidad `castilla_la_mancha` — artículos: LIRPF 73, LIRPF 77.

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

Norma fijada de la comunidad (el único texto admisible): `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md (BOE-A-2014-1368, commit 48d5294f256160c6c3bca73b014a17696f623da0)`.
Son 25 líneas exactas de `sources/`, sacadas de los `source_lines`
del ticket (techo 450). Pégalo **intacto**: `scripts/check_legal_text.py`
compara párrafo a párrafo contra `sources/`; prohibido resumir o parafrasear. Si te hace
falta un párrafo que no está aquí, ábrelo en `sources/` con la ruta y las líneas de su bloque.

Ninguna de las 6 línea(s) de este extracto que empiezan
por `>` es una directiva de módulo: son notas del BOE (`> <small>…</small>`). Al
copiarlas a un `.catala_en.md`, **quita el `>` inicial** o sangra la línea: Catala
trata cualquier `>` inicial como directiva (`> Module`, `> Using`, `> Include`) y rompe
el `typecheck` global.

### cuota_integra_autonomica_art_73 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2630–2632

```text
###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.
```

### cuota_liquida_autonomica_art_77 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2704–2720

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
```

### minimo_art_56_3 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2112–2116

```text
> <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

###### Artículo 57. Mínimo del contribuyente.
```

## Spec congelada por el Planner (no la cambies)

Esta es la `catala-metadata` congelada del ticket, con su huella
`adf0bfede80c0758f1069cde5159af86e86a0a289af3e9b8871c0548c401d85e`.
Si crees que está mal, **no la edites**: cierra el ticket con la duda en `open_doubts`.
Tu módulo ya existe como esqueleto en `main`, con la interfaz pública de esta spec. Si el
esqueleto lleva líneas de sub-scope comentadas (`# [sub-scope de la spec congelada; …]`), sustituye
su bloque `catala-metadata` por la spec de aquí **completa y sin cambios** al escribir el bloque
`catala` que define las entradas de esos sub-scopes.

```catala-metadata
declaration scope CastileLaManchaTaxLiability:
  # Arts. 56.3 y 57 a 60 LIRPF: mínimo personal y familiar a efectos autonómicos y mínimo estatal.
  # La Ley 8/2013 no aprueba importes propios, así que el llamador entrega el mismo importe en
  # las dos entradas y el ajuste del art. 56.3 resulta $0.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el art. 67.1.b)
  # a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas de los arts. 1 a 12 nonies que el contribuyente
  # aplica, cada una ya con sus límites y con la elección entre las incompatibles del art. 13.3
  # resuelta por quien llama (ADR 004 §2).
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope CastileLaMancha_scale.CastileLaManchaGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```

Scopes obligatorios:
- CastileLaManchaTaxLiability

Umbrales de frontera del backlog (los válidos son los del texto legal; cada umbral `u` lleva tests
en `u-0.01`, `u` y `u+0.01`, y `$0` en `$0` y `$0.01`): $0

## ADR que aplican a este ticket (solo los apartados que lo mencionan)

No los leas enteros: aquí está lo que un ADR dice de tus artículos, y manda sobre tu lectura.

Son 7 apartados elegidos porque nombran esta comunidad (ninguno cita el ticket por su nombre). Lista completa de ADR, solo
para consulta si ninguno resuelve tu duda: `docs/ADR/001-territorio-fiscal.md`, `docs/ADR/002-umbrales-de-edad.md`, `docs/ADR/003-convenciones-de-modelado.md`, `docs/ADR/004-dudas-planner-oleada-2a.md`, `docs/ADR/005-dudas-planner-oleada-2b-canario.md`, `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md`, `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md`.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §9 (Castilla-La Mancha)

**Pregunta.** El fichero fijado enumera tres supuestos (zonas de intensa despoblación, de extrema despoblación y en riesgo de despoblación) con seis porcentajes. El Manual de Renta 2025 añade un cuarto supuesto —zonas rurales intermedias con predominio de la actividad agrícola, al 15 %— y lo apoya en la disposición adicional sexta de la Ley 2/2021 y en la disposición adicional segunda de la Ley 8/2013. ¿Se modela ese cuarto supuesto?

**Texto fijado** (`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:457-475`):

> ###### Artículo 12 bis. Deducción por residencia habitual en zonas rurales.
>
> 1\. Los contribuyentes que teniendo su residencia habitual en alguno de los municipios incluidos en las zonas a que se refieren los artículos 12 y 13 de la Ley 2/2021, de 7 de mayo, de Medidas Económicas, Sociales y Tributarias frente a la Despoblación y para el Desarrollo del Medio Rural en Castilla-La Mancha, cumplan además el requisito de estancia efectiva en el mismo en los términos previstos en el artículo 5 de la ley antes citada, podrán aplicarse en la cuota íntegra autonómica la que corresponda de las siguientes deducciones:
>
> a) Por residencia habitual en un municipio incluido en una zona de intensa despoblación: …
>
> b) Por residencia habitual en un municipio incluido en una zona de extrema despoblación: …
>
> c) Por residencia habitual en un municipio incluido en una zona en riesgo de despoblación: …

La disposición adicional segunda de la propia Ley 8/2013, que el Manual cita como apoyo, sí está fijada, y regula algo distinto (`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:1186-1188`):

> A efectos de aplicación de las deducciones previstas en los artículos 12 bis, 12 ter y 12 quater se tomará como población de los municipios la que, conforme a su respectivo padrón municipal, tuvieran a 1 de enero de cada año.
>
> No obstante, a los efectos indicados en el párrafo anterior no se tomarán en consideración las variaciones de población respecto al padrón municipal de 2021 que supongan una minoración o inaplicación de las deducciones que conforme al mismo resultasen procedentes. …

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-castilla-mancha/residencia-habitual-zonas-rurales.html>), «Cuantía de la deducción»:

> D) Residencia habitual en municipios incluido de una de las zonas rurales intermedias con predominio de la actividad agrícola a que se refiere la disposición adicional sexta de la Ley 2/2021: El 15 por 100 de la cuota íntegra autonómica, si se trata de un municipio de una zona rural intermedia con predominio de la actividad agrícola, con población inferior a 2.000 habitantes, que hayan perdido población durante los cinco años anteriores a 1 de enero de 2021.

**Decisión.** **No se modela.** El texto fijado del art. 12 bis tiene tres letras y su apartado 1 remite solo a «los artículos 12 y 13 de la Ley 2/2021»: el supuesto de las zonas rurales intermedias no está en el precepto. La regla del protocolo es que una norma que no está en `sources/` no se modela (ADR 003 §4.2, `AGENTS.md` §1.1), y aquí ni siquiera hace falta la norma ausente para decidir: el porcentaje del 15 % y la definición de la zona tampoco están en el texto fijado, así que modelarlos sería escribir en el módulo un supuesto y un tipo que ley fijada no contiene.

Dos comprobaciones refuerzan la decisión y quedan anotadas:

1. **El Manual no es coherente consigo mismo.** Su letra D) apoya el supuesto en la **disposición adicional sexta** de la Ley 2/2021, pero su propio apartado de requisitos define las zonas rurales intermedias con el **artículo 14** de la misma ley («aquellas agrupaciones de municipios o núcleos de población, con una densidad de población superior a 20 habitantes por km2 e inferior a 50 habitantes por km2…»). Ninguna de las dos está fijada.
2. **La disposición adicional segunda de la Ley 8/2013 que el Manual cita no crea ningún supuesto:** solo fija qué padrón se toma como población y que no se aplican las minoraciones respecto del padrón de 2021. Ese contenido ya está modelado como dato del llamador (`municipality_population`).

El supuesto queda fuera del fragmento (`out_of_scope`, entrada ya existente) y no entra como `input` del llamador: una entrada que solo sirviera para inyectar un tipo que la ley fijada no fija trasladaría al llamador una decisión que es de la norma. Si en una oleada posterior se fija la Ley 2/2021 en `sources/MANIFEST.json`, se abre la duda otra vez, se añade el cuarto supuesto con su 15 % y se recongela `W2-CM-10`.

**Caso de control numérico** (`W2-CM-10`). Entradas: `regional_gross_tax = $2,207.00`, `municipality_population = 1500`, `intense_depopulation_zone = true` (los otros dos booleanos en `false`) → `20 % × 2.207,00 =` **`rural_residence_deduction = $441.40`**. Y el caso que fija la exclusión: municipio de 1.500 habitantes de una zona rural intermedia con predominio de la actividad agrícola, con los tres booleanos en `false` → **`$0.00`**; el 15 % que el Manual publica para ese supuesto serían `0,15 × 2.207,00 = 331,05`, importe que el modelo no produce y no debe producir.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §10 (Castilla-La Mancha)

Cruce de W2-AS-14. La spec congelada reunía en un único booleano, `enhanced_percentage_condition_met`, dos hechos que el precepto separa: ser «contribuyente de hasta 35 años» y ser «miembro de familia numerosa o monoparental». Dentro de los concejos en riesgo de despoblamiento o en crisis demográfica (apartado 1) cualquiera de los dos eleva el porcentaje del 5 al 10 %; fuera de ellos (apartado 2) **solo** la edad da derecho, al 5 % y con el límite de 250.000 euros de valor. Con un único booleano, un contribuyente de 40 años de familia numerosa que compra fuera de un concejo obtendría el 5 % que el apartado 2 no le concede. **Decisión:** se recongela `AsturiasCollectiveHousingDeduction` con `taxpayer_up_to_35_years` y `large_or_single_parent_family_member` en lugar de `enhanced_percentage_condition_met`. La edad incluye el año en que se cumplen 36 (Manual práctico de Renta 2025) y la resuelve el llamador. **Casos de control** (base de 10.000,00, sin reparto, renta dentro del límite): 40 años, familia numerosa, fuera de concejo: **0,00**; el mismo dentro de concejo: **1.000,00**; 30 años, fuera de concejo, valor 250.000,00: **500,00**.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §11 (Castilla-La Mancha)

Cruce de W2-IB-03 (cola de Luffy). Dos dudas del Oracle:

- **`landlord_requirements_met` (art. 3.4, párrafo segundo):** los requisitos a) a d) se exigen «cuando […] el contribuyente sea el arrendador de la vivienda». **Decisión:** el booleano significa «se cumplen los requisitos del arrendador, o no son exigibles porque el contribuyente invierte en su propia vivienda habitual». El llamador entrega `true` cuando no es arrendador. Con `false` la deducción es 0,00, como ya prueban los dos ficheros.
- **Tipo de interés variable (art. 3 quater.1):** que el préstamo sea «con tipo de interés variable» delimita el supuesto de la deducción, igual que la condición 1.ª (vivienda habitual), que ya acredita el llamador. **Decisión:** es precondición del llamador, que solo invoca `BalearicIslandsVariableMortgageInterestDeduction` para préstamos a tipo variable; el contrato del `scope` lo documenta.

No cambia la `catala-metadata` congelada: los dos puntos se resuelven por la semántica de las entradas, y los casos del Oracle siguen valiendo.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §12 (Castilla-La Mancha)

Cruce de W2-IB-08 (cola de Luffy). El texto fija «el límite de la deducción aplicable es de 660 euros por ejercicio» y añade que, si la cesión de uso o el comodato dura menos de un año, «esta deducción se debe prorratear en función del número de días del periodo anual», sin decir si el prorrateo alcanza al límite. El Coder prorratea el importe ya acotado y el Oracle prorrateaba la cuantía y mantenía el límite entero. **Decisión:** se sigue el Manual práctico de la AEAT, que en estas cesiones prorratea «el límite máximo» por los días del periodo, igual que la base. Las dos formas de escribirlo coinciden: `min(15 % × A, 660) × días ÷ 365` es igual que `min(15 % × A × días ÷ 365, 660 × días ÷ 365)`. Vale también para el límite de 1.200 euros del proyecto propio de la Administración y para el mecenazgo deportivo del art. 5 ter.

**Casos de control** (`A = 30.000,00`, 182 días): **329,10** (y no 660,00). Proyecto propio con `A = 4.800,00` y 182 días: rama del 15 % **329,10**, rama del 25 % **598,36**.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §13 (Castilla-La Mancha)

Cruce de W2-IB-12 (cola de Luffy). El apartado 3 da a quien supera los límites de renta «el 50 % de la deducción correspondiente» y el apartado 4, cuando concurren dos progenitores que no optan por la conjunta, fija para cada uno «el 50% de este importe». El Oracle preguntaba si las dos mitades se componen o prevalece una sola. **Decisión:** se componen en el orden del texto. Primero se determina la deducción que corresponde al contribuyente, ya reducida a la mitad por el exceso de renta (apartado 3), y después el apartado 4 reparte ese importe entre los progenitores. Ninguno de los dos apartados excluye al otro, y «este importe» remite a la deducción que corresponda, no a la cuantía bruta del apartado 1. Las dos fracciones se aplican en `decimal` y el resultado se convierte a `money` una sola vez (ADR 003 §3.d). Vale igual para el art. 6 quater, que reproduce la misma estructura.

**Casos de control** (primer hijo, 900,00): renta por encima del límite y dos progenitores en declaraciones separadas: **225,00** (900 × ½ × ½); solo el exceso de renta: **450,00**; solo los dos progenitores: **450,00**; ninguna de las dos: **900,00**.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §14 (Castilla-La Mancha)

Cruce de W2-IB-14 (cola de Luffy). El apartado 5 reduce un 30 % los límites del apartado 3 en Mallorca y los incrementa un 30 % en Formentera solo para «los contribuyentes mencionados en el apartado 2» (Policía Nacional y Guardia Civil con destino efectivo en las islas). La `catala-metadata` congelada no tiene una entrada que distinga a esos contribuyentes de los perceptores del complemento de difícil cobertura del apartado 1: `destination_island` es la única señal. **Decisión:** `destination_island` significa «isla a efectos del ajuste del apartado 5». El llamador entrega `Mallorca` o `Formentera` solo para los contribuyentes del apartado 2 destinados en esas islas, y `OtherIsland` para todos los perceptores del complemento del apartado 1, estén en la isla que estén, y para los del apartado 2 destinados en Menorca, Ibiza o Cabrera. Con `OtherIsland` los límites de 2.000 y 1.000 euros se aplican sin ajuste. El prorrateo por días de destino en varias islas (apartado 5, párrafo segundo) sigue siendo del llamador, igual que la condición de destino durante más de la mitad del periodo.

**Casos de control** (base imponible individual de 30.000,00, gastos de 10.000,00): perceptor del complemento del apartado 1 en Mallorca (`OtherIsland`): **2.000,00**; guardia civil destinado en Mallorca: **1.400,00**; destinado en Formentera: **2.600,00**.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §15 (Castilla-La Mancha)

Cruce de W2-CL-11 (cola de Luffy). El art. 8.4 de la ley de Castilla y León extiende la deducción por fomento del emprendimiento a la aportación de capital a sociedades que cumplan sus letras a) y b) («también será de aplicación»), y la spec congelada reúne esas condiciones en `holding_company_requirements_met` sin una entrada que distinga a la sociedad de aportación de la sociedad operativa del apartado 1. Es la misma forma que §11 resolvió para `landlord_requirements_met`. **Decisión:** se generaliza §11. Cuando la `catala-metadata` congelada reúne en un booleano requisitos que el texto exige solo en uno de los supuestos del precepto, el booleano significa «se cumplen esos requisitos, o no son exigibles porque el contribuyente no está en ese supuesto»: el llamador entrega `true` fuera del supuesto, y `false` solo cuando está en él y no los cumple, con resultado 0,00. No se recongela la spec, y los casos del Oracle construidos con `false` siguen valiendo. En W2-CL-11, una sociedad del apartado 1 entra con `holding_company_requirements_met = true`.

**Caso de control** (W2-CL-11, inversión de 5.000,00, 10 % del capital, 3 años): sociedad de aportación que no cumple el 8.4 (`false`): **0,00**.

## Archivos que puedes crear o editar

- `src/ccaa/2026/castilla_la_mancha/castilelamancha_tax_liability.catala_en.md` (tu módulo)
- `src/ccaa/tests/test_castilelamancha_tax_liability.catala_en.md` (tus tests de frontera)
- `docs/ticket_reports/W2-CM-14__coder.json` (cierre JSON)
- `docs/glossary_proposals/W2-CM-14.md` (solo si propones un término nuevo para `docs/GLOSSARY.md`)

Cualquier otro cambio hace fallar `verify-scope`. **No escribas ni leas el fichero del Oracle**
(`src/ccaa/tests/test_castilelamancha_tax_liability_oracle.catala_en.md`): sus casos son ciegos y verlos invalida la auditoría.

## Verificación (rápida: una sola sesión de `nix develop`)

Mientras escribes, itera **solo** con el intérprete: detecta el error de sintaxis o de contrato en
segundos y no compila los tres backends para nada (el cruce compilado lo corre
`cross_check_wave2.py` al fusionar tu rama con la del Oracle).

**Toda** llamada a `clerk` va dentro de `scripts/clerk_slot.sh`: la máquina admite como mucho dos
compilaciones a la vez (`flock`) y el script espera su plaza; no lo saltes ni lances `clerk` suelto.

- Iteración: `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk test --backend interpret src/ccaa/tests/test_castilelamancha_tax_liability.catala_en.md'`

Puerta de cierre, en este orden y con **una sola** invocación a `nix develop`:

1. `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk typecheck && clerk test --backend interpret src/ccaa/tests/test_castilelamancha_tax_liability.catala_en.md'`
   — el `typecheck` es del proyecto entero (siempre); el `test` es **solo de tu módulo**.
2. `python3 scripts/check_legal_text.py --file src/ccaa/2026/castilla_la_mancha/castilelamancha_tax_liability.catala_en.md` — compara tu texto párrafo a párrafo
   contra `sources/` en 0,3 s. Si este checkout aún no tiene `--file` (llega con la fusión de
   `Pipe 3/4` y responde «unrecognized arguments»), corre `python3 scripts/check_legal_text.py` sin
   argumentos (~58 s) y espera: no lo omitas.
3. `python3 scripts/check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures && python3 scripts/check_contracts.py && python3 scripts/check_boundaries.py && python3 scripts/orchestrate_wave2.py verify-scope W2-CM-14 --role coder`
   — el texto legal ya lo comprobó el paso 2 (de ahí `--skip-legal-text`) y el índice de símbolos y la
   puerta de cierres los completa el Integrador al fusionar. `check_boundaries.py` es la puerta de
   las fronteras: cada umbral `u` en `u-0.01`, `u` y `u+0.01`, y la evidencia de las clases de borde
   que declara el ticket; si tu fichero no la cubre, el cruce automático no puede dar verde.

No corras `clerk test` de otros módulos ni `--backend ocaml|python|c`: son de sus tickets y del cruce.

## Cierre JSON obligatorio

Escribe `docs/ticket_reports/W2-CM-14__coder.json` con el esquema de `docs/ticket_reports/schema.json`:
`thresholds_verified`, `edge_classes_verified` (solo las cuatro clases cerradas), `decisions`
(con `adr` cuando la decisión se apoye en un ADR), `open_doubts` y `checks_run` con `status` y
`duration_seconds` medidos.
**No uses ficheros compartidos en `/tmp`** (copias de seguridad, sondas, borradores): otros agentes trabajan en paralelo y se pisan. Usa un directorio propio creado con `mktemp -d` o uno dentro de tu worktree que no commitees. Antes de commitear, comprueba que tu fichero empieza por `> Using` de TU módulo y que sus scopes llevan TU prefijo.

**Ninguna otra línea de tu fichero puede empezar por `>`**: fuera de las directivas Catala (`> Module`, `> Using`, `> Include`), Catala lee cualquier `>` inicial como directiva de módulo y el `typecheck` global rompe. Las notas del BOE tipo `> <small>…</small>` que copies del extracto van **sin el `>` inicial** o sangradas.
Commits en español en la rama del worktree; sin push ni PR.


## Nota del orquestador (lanzamiento anticipado)
Este cierre se lanza antes de que estén integrados todos los tickets de los que depende: algunos módulos de tu comunidad pueden ser todavía el esqueleto cableado con su `catala-metadata` congelada. Trabaja **solo** contra esa interfaz congelada (los `scope` y campos declarados), no toques ningún otro módulo ni test y no supongas comportamientos que la spec no fije. Si un test no puede ejecutarse porque un módulo del que dependes aún es esqueleto, déjalo escrito, anótalo en tu cierre JSON como check `skipped` con el motivo, y entrega igualmente: el cruce se hará cuando se integren las dependencias.
