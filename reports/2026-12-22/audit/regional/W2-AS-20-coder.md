Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Catala Coder**.
Ticket `W2-AS-20` — comunidad `asturias` — artículos: LIRPF 56.3, LIRPF 73, LIRPF 77.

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

Norma fijada de la comunidad (el único texto admisible): `sources/ccaa/2026/asturias/BOE-A-2015-945.md (BOE-A-2015-945, commit f5bc52e42410dd553485148208fe2b952c8d15cc)`.
Son 129 líneas exactas de `sources/`, sacadas de los `source_lines`
del ticket (techo 450). Pégalo **intacto**: `scripts/check_legal_text.py`
compara párrafo a párrafo contra `sources/`; prohibido resumir o parafrasear. Si te hace
falta un párrafo que no está aquí, ábrelo en `sources/` con la ruta y las líneas de su bloque.

Ninguna de las 21 línea(s) de este extracto que empiezan
por `>` es una directiva de módulo: son notas del BOE (`> <small>…</small>`). Al
copiarlas a un `.catala_en.md`, **quita el `>` inicial** o sangra la línea: Catala
trata cualquier `>` inicial como directiva (`> Module`, `> Using`, `> Include`) y rompe
el `typecheck` global.

### cuota_integra_autonomica_art_73 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2620–2680

```text
c) Que en el año siguiente a aquel en el cual se produce la situación a que se refiere el párrafo a) anterior, o en el siguiente, vuelva a tener su residencia habitual en el territorio de la Comunidad Autónoma en la que residió con anterioridad al cambio.

4\. Las personas físicas residentes en territorio español, que no permanezcan en dicho territorio más de 183 días durante el año natural, se considerarán residentes en el territorio de la Comunidad Autónoma en que radique el núcleo principal o la base de sus actividades o de sus intereses económicos.

5\. Las personas físicas residentes en territorio español por aplicación de la presunción prevista en el último párrafo del apartado 1 del artículo 9 de esta ley, se considerarán residentes en el territorio de la Comunidad Autónoma en que residan habitualmente el cónyuge no separado legalmente y los hijos menores de edad que dependan de ellas.

### CAPÍTULO III. Cálculo del gravamen autonómico

#### Sección 1.ª Determinación de la cuota íntegra autonómica

###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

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

###### Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

> <small>Se modifica, con efectos de 3 de abril de 2025, por la disposición final 14.3 de la Ley Orgánica 1/2025, de 2 de enero. [Ref. BOE-A-2025-76#df-14](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-76)</small>

> <small>Se modifica por el art. 1.50 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

> <small>Se modifica por la disposición final 2.10 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

###### Artículo 76. Tipo de gravamen del ahorro.

La parte de base liquidable del ahorro que exceda, en su caso, del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, será gravada de la siguiente forma:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |
```

### cuota_liquida_autonomica_art_77 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2700–2760

```text
> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

#### Sección 2.ª Determinación de la cuota líquida autonómica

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

###### Artículo 78. Tramo autonómico de la deducción por inversión en vivienda habitual.

**(Suprimido)**

> <small>Se suprime, con efectos desde el 1 de enero de 2013, por el art. 1.6 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

> <small>Se modifica por la disposición final 2.13 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

## TÍTULO VIII. Cuota diferencial

###### Artículo 79. Cuota diferencial.

La cuota diferencial será el resultado de minorar la cuota líquida total del impuesto, que será la suma de las cuotas líquidas, estatal y autonómica, en los siguientes importes:

a) La deducción por doble imposición internacional prevista en el artículo 80 de esta Ley.

b) Las deducciones a que se refieren el artículo 91.10 y el artículo 92.4 de esta Ley.

c) Las retenciones a que se refiere el apartado 11 del artículo 99 de esta Ley.

d) Cuando el contribuyente adquiera su condición por cambio de residencia, las retenciones e ingresos a cuenta a que se refiere el apartado 8 del artículo 99 de esta Ley, así como las cuotas satisfechas del Impuesto sobre la Renta de no Residentes y devengadas durante el período impositivo en que se produzca el cambio de residencia.

e) Las retenciones, los ingresos a cuenta y los pagos fraccionados previstos en esta Ley y en sus normas reglamentarias de desarrollo.

> <small>Se modifica por el art. 1.53 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

> <small>Se modifica, con efectos desde el 1 de enero de 2008 por el art. 1.1 del Real Decreto-Ley 2/2008, de 21 de abril. [Ref. BOE-A-2008-6994](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-6994)</small>

###### Artículo 80. Deducción por doble imposición internacional.

1\. Cuando entre las rentas del contribuyente figuren rendimientos o ganancias patrimoniales obtenidos y gravados en el extranjero, se deducirá la menor de las cantidades siguientes:

a) El importe efectivo de lo satisfecho en el extranjero por razón de un impuesto de naturaleza idéntica o análoga a este impuesto o al Impuesto sobre la Renta de no Residentes sobre dichos rendimientos o ganancias patrimoniales.

b) El resultado de aplicar el tipo medio efectivo de gravamen a la parte de base liquidable gravada en el extranjero.
```

### minimo_art_56_3 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2104–2110

```text
2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.
```

## Spec congelada por el Planner (no la cambies)

Esta es la `catala-metadata` congelada del ticket, con su huella
`6cec928d31003dcf4a94f49abe737e16e64cf9d94ec8e6ef9a2e961d434a212c`.
Si crees que está mal, **no la edites**: cierra el ticket con la duda en `open_doubts`.
Tu módulo ya existe como esqueleto en `main`, con la interfaz pública de esta spec. Si el
esqueleto lleva líneas de sub-scope comentadas (`# [sub-scope de la spec congelada; …]`), sustituye
su bloque `catala-metadata` por la spec de aquí **completa y sin cambios** al escribir el bloque
`catala` que define las entradas de esos sub-scopes.

```catala-metadata
declaration scope AsturiasTaxLiability:
  # Art. 56.3 LIRPF y arts. 2 bis a 2 quinquies del Decreto Legislativo 2/2014: el mínimo
  # autonómico y el mínimo estatal antes de la modulación; su diferencia es el ajuste del
  # art. 56.3 que consume `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11).
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en
  # los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el
  # art. 67.1.b) a la cuota íntegra estatal (`State_deductions`, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: las deducciones autonómicas del capítulo I del título I del Decreto
  # Legislativo 2/2014 que el contribuyente aplica, cada una ya con sus límites y resueltas
  # por quien llama las incompatibilidades de los arts. 14 bis.7, 14 duodecies.5, 14
  # septies.4 y 14 octies.5.
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content decimal
  internal regional_deductions_total content decimal
  internal regional_net_tax_liability_before_floor content decimal
  gross_tax_scope scope Asturias_scale.AsturiasGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```

Scopes obligatorios:
- AsturiasTaxLiability

Umbrales de frontera del backlog (los válidos son los del texto legal; cada umbral `u` lleva tests
en `u-0.01`, `u` y `u+0.01`, y `$0` en `$0` y `$0.01`): 50 %

## ADR que aplican a este ticket (solo los apartados que lo mencionan)

No los leas enteros: aquí está lo que un ADR dice de tus artículos, y manda sobre tu lectura.

Son 4 apartados elegidos porque nombran esta comunidad (ninguno cita el ticket por su nombre). Lista completa de ADR, solo
para consulta si ninguno resuelve tu duda: `docs/ADR/001-territorio-fiscal.md`, `docs/ADR/002-umbrales-de-edad.md`, `docs/ADR/003-convenciones-de-modelado.md`, `docs/ADR/004-dudas-planner-oleada-2a.md`, `docs/ADR/005-dudas-planner-oleada-2b-canario.md`, `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md`, `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md`.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §5 (Asturias)

**Pregunta.** Dos tramos de la escala autonómica tienen cuota con fracción de céntimo (5.257,20 × 12,00 % = 630,864 y 16.592,80 × 21,50 % = 3.567,452). La columna «Cuota íntegra» del BOE solo cierra con el cálculo acumulado exacto redondeado una vez (11.377,616 → 11.377,62), mientras que `Fiscal_math.ProgressiveScale` suma los productos ya redondeados y da 11.377,61. ¿Qué manda: la columna publicada o el cálculo por tramos?

**Texto fijado** (`sources/ccaa/2026/asturias/BOE-A-2015-945.md:172-187`):

> ###### Artículo 2. Escala autonómica aplicable a la base liquidable general.
>
> La escala autonómica aplicable a la base liquidable general del impuesto sobre la renta de las personas físicas será la siguiente:
>
> | Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
> | --- | --- | --- | --- |
> | – | 0,00 | 12 450,00 | 9,00 |
> | 12 450,00 | 1 120,50 | 5 257,20 | 12,00 |
> | 17 707,20 | 1 751,36 | 15 300,00 | 14,00 |
> | 33 007,20 | 3 893,36 | 20 400,00 | 19,20 |
> | 53 407,20 | 7 810,16 | 16 592,80 | 21,50 |
> | 70 000,00 | 11 377,62 | 20 000,00 | 22,50 |
> | 90 000,00 | 15 877,62 | 85 000,00 | 25,00 |
> | 175 000,00 | 37 127,62 | En adelante | 26,00 |

**Manual de la AEAT.** Sin cita: el Manual no reproduce la escala autonómica ni sus cuotas acumuladas. No hay página que desempate.

**Lo que ya está decidido en el repo, y por qué manda aquí.** Las escalas ya integradas —Andalucía (art. 23) y Madrid (art. 1)— se modelan con `Fiscal_math.ProgressiveScale` y **la columna «Cuota íntegra» no se guarda**: `docs/wave2_backlog/madrid.json`, `scale.brackets`, dice literalmente «la columna «Cuota íntegra» del BOE no se guarda: se contrasta en los tests», y `src/core/fiscal_math.catala_en.md` §2 lo razona («guardarla permitiría que la tabla se contradijera a sí misma»). El tipo `ScaleBracket` tiene tres campos —`bracket_floor`, `bracket_width`, `applicable_rate`— y no tiene cuota. Madrid sí tiene amplitudes con céntimos (13.362,22 / 5.642,41 / 16.421,05 / 21.894,72) y su columna cierra igual por los dos caminos, así que ninguna de las dos comunidades se topó con este caso: **la misma cuestión no estaba resuelta en ningún sitio y se resuelve aquí para toda la oleada.**

Por otro lado, `src/core/fiscal_math.catala_en.md` §4.3 previó exactamente este supuesto y fijó la respuesta: «Amplitudes con céntimos impares podrían desviar hasta un céntimo por tramo. … Ninguna norma de `sources/` fija ese redondeo y `AGENTS.md` §1.1 prohíbe inventarlo, así que no se corrige: se documenta y se fija con un caso en los tests.»

**Decisión.** Se usa **el cálculo por tramos de `Fiscal_math.ProgressiveScale`**, y **no** la cuota acumulada publicada. La cuota de la escala del art. 2 es la suma de los productos ya redondeados, un único redondeo por tramo (ADR 003 §3.c.2: un `money` intermedio es legítimo cuando el importe intermedio es él mismo un importe legal, y el producto de un tramo lo es). Consecuencias, todas verificadas:

| Base liquidable general | Modelo (`ProgressiveScale`) | Columna del BOE | Diferencia |
| --- | ---: | ---: | ---: |
| 12.450,00 | 1.120,50 | 1.120,50 | 0,00 |
| 17.707,20 | 1.751,36 | 1.751,36 | 0,00 |
| 33.007,20 | 3.893,36 | 3.893,36 | 0,00 |
| 53.407,20 | 7.810,16 | 7.810,16 | 0,00 |
| 70.000,00 | 11.377,61 | 11.377,62 | −0,01 |
| 90.000,00 | 15.877,61 | 15.877,62 | −0,01 |
| 175.000,00 | 37.127,61 | 37.127,62 | −0,01 |

La divergencia **no** se limita a los límites publicados: aparece en cualquier base en la que las fracciones de céntimo de los tramos se acumulen (con 20.000,00 la suma de tramos da 2.072,35 y el acumulado exacto 2.072,36). Es un artefacto de redondeo de la escala genérica, no un error del Coder ni del Oracle.

Se descarta la otra salida —añadir la cuota acumulada a `ScaleBracket` o un scope de escala propio que acumule en `decimal`—: cambiaría un tipo del núcleo que usan las 15 comunidades y la Oleada 1 (`AGENTS.md` §5.1 y `docs/CATALA_1X_SPEC.md` §7 prohíben reimplementar la aritmética), contradeciría el ADR 003 §1.2.2 y dejaría la tabla del BOE como fuente de un importe que la propia tabla contradice en los tramos interiores. Si en el futuro se fija una regla de redondeo de escala en `sources/`, este apartado pasa a «Reemplazado» y se reescribe `Fiscal_math`.

**Caso de control numérico** (`W2-AS-01`, obligatorio para el Coder y para el Oracle). Entrada: `general_taxable_base = $70,000.00`, mínimo autonómico `$0` y sin anualidades por alimentos:

| Tramo | Base del tramo | Tipo | Producto | Redondeo |
| --- | ---: | ---: | ---: | ---: |
| 0,00 – 12.450,00 | 12.450,00 | 9,00 % | 1.120,50 | 1.120,50 |
| 12.450,00 – 17.707,20 | 5.257,20 | 12,00 % | 630,864 | 630,86 |
| 17.707,20 – 33.007,20 | 15.300,00 | 14,00 % | 2.142,00 | 2.142,00 |
| 33.007,20 – 53.407,20 | 20.400,00 | 19,20 % | 3.916,80 | 3.916,80 |
| 53.407,20 – 70.000,00 | 16.592,80 | 21,50 % | 3.567,452 | 3.567,45 |
| **Suma** | | | | **11.377,61** |

Resultado: **`regional_general_gross_tax = $11,377.61`** con `general_taxable_base = $70,000.00`, frente a los 11.377,62 de la columna del BOE: el Oracle **debe esperar 11.377,61** y no puede deducir el caso de la columna publicada. En `base_amount = $53,407.20` el modelo coincide con el BOE (**`$7,810.16`**), que es el caso que fija que la divergencia es de redondeo y no de escala.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §6 (Asturias)

**Pregunta.** El art. 14.3 fija el importe máximo en «1.000 euros por contribuyente» y el art. 14.4 manda prorratear «la deducción» por partes iguales entre los contribuyentes con derecho sobre los mismos bienes. ¿Se acota primero en 1.000 euros y se prorratea después, o cada copropietario aplica su propio tope sobre su parte de inversión?

**Texto fijado** (`sources/ccaa/2026/asturias/BOE-A-2015-945.md:431` y `:433`):

> 3\. La deducción se aplicará en el ejercicio en que se obtenga la certificación de la gestión forestal sostenible y el importe máximo será de 1.000 euros por contribuyente.
>
> 4\. Cuando exista más de un contribuyente con derecho a la aplicación de la deducción en relación con los mismos bienes y aquéllos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-principado-asturias/certificacion-gestion-forestal-sostenible.html>), «Cuantía y límite máximo de la deducción» y «Condiciones y otros requisitos»:

> La deducción se aplicará en el ejercicio en que se obtenga la certificación de la gestión forestal sostenible y el importe máximo será de 1.000 euros por contribuyente.
>
> Cuando exista más de un contribuyente con derecho a la aplicación de la deducción en relación con los mismos bienes y aquellos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.
>
> Se entenderá por los mismos bienes, a efectos de aplicar el prorrateo de la deducción, los montes … que constituyan una finca o parcela independiente, con referencia catastral que la identifique delimitando su ámbito espacial, pertenecientes a varios dueños pro indiviso o en régimen de copropiedad.

El Manual repite las dos reglas sin conciliarlas, pero su tercera frase decide el objeto: lo que se reparte es **una deducción referida a los montes**, es decir a una certificación y a una inversión comunes, no a una inversión por cabeza.

**Decisión.** **Acotar primero, prorratear después**: `min(30 % × (inversión − subvenciones); 1.000,00) ÷ número de contribuyentes con derecho`. Es la única lectura que hace operativo el apartado 4 —si cada uno calculara sobre su parte de inversión, el prorrateo no tendría nada que repartir— y la única en la que la suma de lo deducido por todos los copropietarios no supera el importe máximo del apartado 3. El tope «por contribuyente» se cumple por construcción, porque cada parte es menor o igual que el total acotado. Toda la cadena (base, 30 %, tope y reparto) se arrastra en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1).

**Caso de control numérico** (`W2-AS-17`). Entradas: `investment_amount = $5,000.00`, `public_subsidies_for_certification = $0.00`, `taxpayers_sharing_deduction = 3`. Cálculo a mano: `30 % × 5.000,00 = 1.500,00`; tope `1.000,00`; `1.000,00 ÷ 3 = 333,3333…` → **`forest_certification_deduction = $333.33`** por contribuyente (un solo redondeo). Segundo caso, sin tope: `investment_amount = $2,000.00`, dos copropietarios → `600,00 ÷ 2 =` **`$300.00`**. Bajo la lectura «cada uno sobre su parte de inversión», con una inversión de 5.000,00 repartida en tercios, cada uno deduciría `min(30 % × 1.666,66; 1.000) = 499,998 → 500,00` y la suma sería 1.500,00: el caso discrimina.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §7 (Asturias)

**Pregunta.** El umbral de 28.000 euros de base imponible de la deducción por gastos vitales no distingue entre tributación individual y conjunta, a diferencia de las demás deducciones personales del fragmento, que tienen un par 35.000 / 45.000. ¿Es un umbral único por declaración?

**Texto fijado** (`sources/ccaa/2026/asturias/BOE-A-2015-945.md:767`):

> 1\. Los contribuyentes de hasta 35 años de edad cuya base imponible no resulte superior a 28.000 euros anuales, podrán deducirse el importe de las cantidades satisfechas en concepto de: …

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-principado-asturias/gastos-vitales-que-incurran-contribuyentes-anos.html>), «Requisitos y otras condiciones para la aplicación de la deducción»:

> Que la suma de las bases imponibles general y del ahorro, casillas [0435] y [0460] de la declaración, no supere los 28.000 euros anuales.

Y la misma página, «Precisiones»:

> En el supuesto de tributación conjunta, cuando varios miembros de la unidad familiar cumplan los requisitos para la aplicación de la deducción el límite anterior se aplicará para cada uno de ellos y no por declaración.

**Decisión.** Se confirma la lectura congelada y el Manual la respalda en los dos sentidos: el umbral de 28.000 es **uno solo, por declaración**, medido sobre la suma de las bases imponibles general y del ahorro de la declaración (las casillas [0435] y [0460] que el Manual nombra son las de la declaración, no las de cada miembro), y no hay umbral de 45.000 para la conjunta porque el precepto no lo fija y añadirlo sería inventar una regla; el tope de la deducción, en cambio, **sí** es por contribuyente en la conjunta («el límite anterior se aplicará para cada uno de ellos y no por declaración»), que es lo que ya modela `maximum_deduction` con `youngest_completed_age_in_period`. La consecuencia se documenta y se acepta: en tributación conjunta la unidad familiar puede perder la deducción por la base agregada de uno solo de sus miembros, y es exactamente lo que el Manual describe.

**Caso de control numérico** (`W2-AS-15`). Entradas: `general_tax_base = $26,000.00`, `savings_tax_base = $2,000.00` (suma 28.000,00, en el límite), `vital_expenses = $3,000.00`, `youngest_completed_age_in_period = 27` → tope del tramo 26-30: `1.500,00`; la deducción es el importe de los gastos acotado por el tope: **`vital_expenses_deduction = $1,500.00`**. Frontera superior: `general_tax_base = $26,000.01` y `savings_tax_base = $2,000.00` → **`$0.00`**. Y en conjunta con dos miembros de 27 y 40 años y bases agregadas de 40.000,00: **`$0.00`** para toda la declaración, sin umbral de 45.000 que la salve.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §8 (Asturias)

**Pregunta.** El párrafo segundo del art. 11.1 equipara a la categoría general «las familias que a fecha de devengo del impuesto estén constituidas por uno o dos ascendientes con dos hijos» y añade el límite de base imponible «en este supuesto». ¿El límite alcanza a una familia numerosa con título cuya unidad tenga dos hijos —por ejemplo, porque uno de ellos tiene una discapacidad—?

**Texto fijado** (`sources/ccaa/2026/asturias/BOE-A-2015-945.md:377-383`):

> 1\. Los contribuyentes que formen parte de una unidad familiar que, a fecha de devengo del impuesto, ostente el título de familia numerosa expedido por la autoridad competente en materia de servicios sociales, tendrán derecho a una deducción de:
>
> a) 1000 euros para familias numerosas de categoría general.
>
> b) 2000 euros para familias numerosas de categoría especial.
>
> Se equiparan a familia numerosa de categoría general, a los efectos de la presente deducción, las familias que a fecha de devengo del impuesto estén constituidas por uno o dos ascendientes con dos hijos, sean o no comunes. En este supuesto solo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35 000 euros en tributación individual ni a 45 000 euros en tributación conjunta.

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-principado-asturias/familias-numerosas.html>), «Cuantía de la deducción»:

> Se equiparan a familia numerosa de categoría general, a los efectos de la presente deducción, las familias que a fecha de devengo del impuesto estén constituidas por uno o dos ascendientes con dos hijos, sean o no comunes. En este supuesto sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35.000 euros en tributación individual ni a 45.000 euros en tributación conjunta.

Reproduce el texto palabra por palabra y **no resuelve** el caso de la unidad con dos hijos y título: no hay cita que desempate.

**Decisión.** Se **confirma** la lectura congelada. El límite de 35.000 / 45.000 alcanza **solo** a la unidad que tiene derecho a la deducción **por la equiparación** del párrafo segundo, es decir, la que no ostenta el título y está constituida por uno o dos ascendientes con dos hijos. La unidad que ostenta el título de familia numerosa entra por el párrafo primero y no tiene límite de base imponible, tenga los hijos que tenga. Razones, en orden:

1. «En este supuesto» sigue inmediatamente a la frase que crea la equiparación («Se equiparan a familia numerosa de categoría general, a los efectos de la presente deducción, las familias…»): el supuesto es el de la equiparación. Quien ya ostenta el título no necesita equipararse a nada; su derecho nace del párrafo primero, que no contiene límite alguno. Extender el límite a ese párrafo es añadirle una condición que el párrafo primero no tiene (`AGENTS.md` §1.1).
2. La lectura contraria daría a una familia numerosa de categoría general con título y dos hijos un trato peor que a la de tres hijos con el mismo título, y haría depender el párrafo primero del segundo, que se presenta como una extensión («a los efectos de la presente deducción»), no como una restricción.
3. La entrada `two_children_household_without_title` no es una condición negativa del modelo (`AGENTS.md` §1.2 prohíbe `not` para silenciar un `Conflict`): es un hecho positivo que aporta el llamador, «la unidad accede a la deducción por la equiparación del párrafo segundo», y el modelo lo usa en una excepción positiva.

**Alcance.** Qué categoría tiene una unidad con título lo decide la Ley 40/2003, de 18 de noviembre, a la que remite el art. 11.2 y que **no está** en `sources/MANIFEST.json`: es un hecho del llamador (ADR 003 §4.2). Las tres precisiones del Manual sobre el prorrateo se mantienen.

**Cambio de spec.** Ninguno: `W2-AS-09` conserva su `catala-metadata` y su huella (`1e26924c…7bac`). [Nota del Integrador: el borrador de este ADR sustituía la lectura congelada; se revisó en la integración y se confirma la del Planner.]

**Caso de control numérico** (`W2-AS-09`, el que discrimina las dos lecturas). Entradas: `large_family_category = General`, `two_children_household_without_title = true`, `general_tax_base = $38,000.00`, `savings_tax_base = $2,000.00` (base imponible 40.000,00), `filing_mode = Individual`, `taxpayers_sharing_deduction = 1` → supera los 35.000 del párrafo segundo → **`large_family_deduction = $0.00`**. Misma unidad con 30.000,00 de base → **`$1,000.00`**. Unidad con título general y dos hijos (`two_children_household_without_title = false`) con 40.000,00 → **`$1,000.00`**: el límite no aplica (la otra lectura daba 0,00). Unidad con título especial y 40.000,00 → **`$2,000.00`**.

## Archivos que puedes crear o editar

- `src/ccaa/2026/asturias/asturias_tax_liability.catala_en.md` (tu módulo)
- `src/ccaa/tests/test_asturias_tax_liability.catala_en.md` (tus tests de frontera)
- `docs/ticket_reports/W2-AS-20__coder.json` (cierre JSON)
- `docs/glossary_proposals/W2-AS-20.md` (solo si propones un término nuevo para `docs/GLOSSARY.md`)

Cualquier otro cambio hace fallar `verify-scope`. **No escribas ni leas el fichero del Oracle**
(`src/ccaa/tests/test_asturias_tax_liability_oracle.catala_en.md`): sus casos son ciegos y verlos invalida la auditoría.

## Verificación (rápida: una sola sesión de `nix develop`)

Mientras escribes, itera **solo** con el intérprete: detecta el error de sintaxis o de contrato en
segundos y no compila los tres backends para nada (el cruce compilado lo corre
`cross_check_wave2.py` al fusionar tu rama con la del Oracle).

**Toda** llamada a `clerk` va dentro de `scripts/clerk_slot.sh`: la máquina admite como mucho dos
compilaciones a la vez (`flock`) y el script espera su plaza; no lo saltes ni lances `clerk` suelto.

- Iteración: `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk test --backend interpret src/ccaa/tests/test_asturias_tax_liability.catala_en.md'`

Puerta de cierre, en este orden y con **una sola** invocación a `nix develop`:

1. `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk typecheck && clerk test --backend interpret src/ccaa/tests/test_asturias_tax_liability.catala_en.md'`
   — el `typecheck` es del proyecto entero (siempre); el `test` es **solo de tu módulo**.
2. `python3 scripts/check_legal_text.py --file src/ccaa/2026/asturias/asturias_tax_liability.catala_en.md` — compara tu texto párrafo a párrafo
   contra `sources/` en 0,3 s. Si este checkout aún no tiene `--file` (llega con la fusión de
   `Pipe 3/4` y responde «unrecognized arguments»), corre `python3 scripts/check_legal_text.py` sin
   argumentos (~58 s) y espera: no lo omitas.
3. `python3 scripts/check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures && python3 scripts/check_contracts.py && python3 scripts/check_boundaries.py && python3 scripts/orchestrate_wave2.py verify-scope W2-AS-20 --role coder`
   — el texto legal ya lo comprobó el paso 2 (de ahí `--skip-legal-text`) y el índice de símbolos y la
   puerta de cierres los completa el Integrador al fusionar. `check_boundaries.py` es la puerta de
   las fronteras: cada umbral `u` en `u-0.01`, `u` y `u+0.01`, y la evidencia de las clases de borde
   que declara el ticket; si tu fichero no la cubre, el cruce automático no puede dar verde.

No corras `clerk test` de otros módulos ni `--backend ocaml|python|c`: son de sus tickets y del cruce.

## Cierre JSON obligatorio

Escribe `docs/ticket_reports/W2-AS-20__coder.json` con el esquema de `docs/ticket_reports/schema.json`:
`thresholds_verified`, `edge_classes_verified` (solo las cuatro clases cerradas), `decisions`
(con `adr` cuando la decisión se apoye en un ADR), `open_doubts` y `checks_run` con `status` y
`duration_seconds` medidos.
**No uses ficheros compartidos en `/tmp`** (copias de seguridad, sondas, borradores): otros agentes trabajan en paralelo y se pisan. Usa un directorio propio creado con `mktemp -d` o uno dentro de tu worktree que no commitees. Antes de commitear, comprueba que tu fichero empieza por `> Using` de TU módulo y que sus scopes llevan TU prefijo.

**Ninguna otra línea de tu fichero puede empezar por `>`**: fuera de las directivas Catala (`> Module`, `> Using`, `> Include`), Catala lee cualquier `>` inicial como directiva de módulo y el `typecheck` global rompe. Las notas del BOE tipo `> <small>…</small>` que copies del extracto van **sin el `>` inicial** o sangradas.
Commits en español en la rama del worktree; sin push ni PR.


## Nota del orquestador (lanzamiento anticipado)
Este cierre se lanza antes de que estén integrados todos los tickets de los que depende: algunos módulos de tu comunidad pueden ser todavía el esqueleto cableado con su `catala-metadata` congelada. Trabaja **solo** contra esa interfaz congelada (los `scope` y campos declarados), no toques ningún otro módulo ni test y no supongas comportamientos que la spec no fije. Si un test no puede ejecutarse porque un módulo del que dependes aún es esqueleto, déjalo escrito, anótalo en tu cierre JSON como check `skipped` con el motivo, y entrega igualmente: el cruce se hará cuando se integren las dependencias.
