Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Catala Coder**.
Ticket `W2-CA-18` — comunidad `canarias` — artículos: LIRPF 56.3, LIRPF 73, LIRPF 77.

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

Norma fijada de la comunidad (el único texto admisible): `sources/ccaa/2026/canarias/BOC-j-2009-90008.md (BOC-j-2009-90008, commit 7951aeec6dd13c96af46133e271ba20e790e01e2)`.
Son 109 líneas exactas de `sources/`, sacadas de los `source_lines`
del ticket (techo 450). Pégalo **intacto**: `scripts/check_legal_text.py`
compara párrafo a párrafo contra `sources/`; prohibido resumir o parafrasear. Si te hace
falta un párrafo que no está aquí, ábrelo en `sources/` con la ruta y las líneas de su bloque.

Ninguna de las 14 línea(s) de este extracto que empiezan
por `>` es una directiva de módulo: son notas del BOE (`> <small>…</small>`). Al
copiarlas a un `.catala_en.md`, **quita el `>` inicial** o sangra la línea: Catala
trata cualquier `>` inicial como directiva (`> Module`, `> Using`, `> Include`) y rompe
el `typecheck` global.

### cuota_liquida_autonomica — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2704–2723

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

### cuota_integra_autonomica — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2630–2633

```text
###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

```

### minimo_art_56_3 — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2100–2115

```text
###### Artículo 56. Mínimo personal y familiar.

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

> <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

```

### minimo_autonomico — `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` líneas 831–877

```text
###### Artículo 18 quater. Mínimo del contribuyente y por descendientes, ascendientes y discapacidad.

Uno. Mínimo del contribuyente.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo del contribuyente en sustitución de los establecidos en el artículo 57 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

a) El mínimo del contribuyente será, con carácter general, de 5.606 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.162 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.414 euros anuales.

Dos. Mínimo por descendientes.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo por descendientes en sustitución de los establecidos en el artículo 58 de la Ley 35/2006, de 28 de noviembre:

a) 2.424 euros anuales por el primer descendiente que genere derecho a la aplicación del mínimo por descendientes.

b) 2.727 euros anuales por el segundo.

c) 4.040 euros anuales por el tercero.

d) 4.545 euros anuales por el cuarto y siguientes.

Cuando el descendiente sea menor de 3 años, la cuantía que corresponda al mínimo por descendientes, de las indicadas en este artículo, se aumentará en 2.828 euros anuales.

Tres. Mínimo por ascendientes.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo por ascendientes en sustitución de los establecidos en el artículo 59 de la Ley 35/2006, de 28 de noviembre:

a) 1.162 euros anuales por cada ascendiente que genere derecho a la aplicación del mínimo por ascendientes.

b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere la letra anterior se aumentará en 1.414 euros anuales.

Cuatro. Mínimo por discapacidad.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo por discapacidad en sustitución de los establecidos en el artículo 60 de la Ley 35/2006, de 28 de noviembre:

a) El mínimo por discapacidad del contribuyente será de 3.030 euros anuales cuando sea una persona que acredite un grado de discapacidad igual o superior al 33 % y 9.090 euros anuales cuando sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 %.

b) Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.030 euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 %.

c) El mínimo por discapacidad de ascendientes o descendientes será de 3.030 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo al que se refieren los artículos 58 y 59 de la Ley 35/2006, de 28 de noviembre, que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.090 euros anuales, por cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 %.

d) Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.030 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 %.

> <small>Se añade, con efectos desde el 1 de enero de 2024, por la disposición final 10.24 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

> <small>Redactado conforme al apartado tercero de la corrección de errores publicada en el BOC núm. 38, de 24 de febrero de 2025. [Ref. BOE-A-2025-5521](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-5521)</small>
```

### limites — `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` líneas 775–791

```text
###### Artículo 18. Límites.

1\. La suma de las deducciones previstas en este capítulo aplicadas sobre la cuota íntegra autonómica en ningún caso podrá superar el importe de la misma.

2\. Sobre un mismo bien, por parte de un mismo contribuyente, no se podrá aplicar más de una de las deducciones previstas en el presente capítulo.

3\. Las bases de las deducciones a la cuota íntegra autonómica reguladas en el presente texto refundido, se minorarán en el importe de las ayudas concedidas por las Administraciones Públicas en el periodo impositivo de que se trate, que cubran la totalidad o parte de los gastos que dan derecho a la deducción.

Lo establecido en este apartado será aplicable cuando la ayuda tenga la consideración de renta exenta a los efectos del Impuesto sobre la Renta de las Personas Físicas.

> <small>Se modifica, con efectos desde el 1 de enero de 2024, por el art. 1.4 del Decreto-ley 1/2025, de 3 de febrero. [Ref. BOE-A-2025-7592](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7592)</small>

> <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.22 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

> <small>Se modifica por el art. 45.11 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

> <small>Esta modificación tiene efectos desde el 1 de enero de 2012, según establece la disposición final 9.2.</small>
```

### limite_conjunto_art_14_quater — `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` líneas 573–577

```text
###### Artículo 14 quater. Límite en las deducciones de los artículos 6, 14, 14-bis y 14-ter.

El importe de las deducciones previstas en los artículos 6, 14, 14-bis y 14-ter del presente texto refundido no podrá superar el 15 por 100 de la cuota íntegra autonómica.

> <small>Se añade, con efectos desde el 1 de enero de 2017, por la disposición final 8.12 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>
```

## Spec congelada por el Planner (no la cambies)

Esta es la `catala-metadata` congelada del ticket, con su huella
`31317c5bf536c64c3dbcb4b3fb4827379c38a70a575b26d05d8ad17e40e1d7d5`.
Si crees que está mal, **no la edites**: cierra el ticket con la duda en `open_doubts`.
Tu módulo ya existe como esqueleto en `main`, con la interfaz pública de esta spec. Si el
esqueleto lleva líneas de sub-scope comentadas (`# [sub-scope de la spec congelada; …]`), sustituye
su bloque `catala-metadata` por la spec de aquí **completa y sin cambios** al escribir el bloque
`catala` que define las entradas de esos sub-scopes.

```catala-metadata
declaration scope CanariasTaxLiability:
  # Art. 56.3 LIRPF y art. 18 quater: mínimo personal y familiar autonómico y mínimo estatal
  # antes de la modulación; su diferencia es el ajuste del art. 56.3.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en
  # los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el art.
  # 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 14 quater: deducciones de los arts. 6, 14, 14 bis y 14 ter, en ese orden, con sus
  # propios límites ya aplicados por sus módulos.
  input housing_deductions content list of money
  # Art. 77.1.b) LIRPF: el resto de deducciones autonómicas del capítulo I del título II que
  # el contribuyente aplica, cada una con sus límites y con las incompatibilidades resueltas
  # por quien llama.
  input other_regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal applied_housing_deductions_total content money
  internal regional_deductions content list of money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope Canarias_scale.CanariasGrossTax
  housing_cap_scope scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
  total_limit_scope scope Canarias_deduction_limits.CanariasDeductionsTotalLimit
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
  output regional_net_tax_liability content money
```

Scopes obligatorios:
- CanariasTaxLiability

Umbrales de frontera del backlog (los válidos son los del texto legal; cada umbral `u` lleva tests
en `u-0.01`, `u` y `u+0.01`, y `$0` en `$0` y `$0.01`): $0, 15 %

## ADR que aplican a este ticket (solo los apartados que lo mencionan)

No los leas enteros: aquí está lo que un ADR dice de tus artículos, y manda sobre tu lectura.

Son 4 apartados elegidos porque nombran esta comunidad (ninguno cita el ticket por su nombre). Lista completa de ADR, solo
para consulta si ninguno resuelve tu duda: `docs/ADR/001-territorio-fiscal.md`, `docs/ADR/002-umbrales-de-edad.md`, `docs/ADR/003-convenciones-de-modelado.md`, `docs/ADR/004-dudas-planner-oleada-2a.md`, `docs/ADR/005-dudas-planner-oleada-2b-canario.md`, `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md`, `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md`.

### `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §3 (Canarias)

**Pregunta.** Dos deducciones del 20 % recaen sobre las mismas cuotas a la Seguridad Social de la persona empleada del hogar, cada una con un tope de 500 euros. El capítulo no las declara incompatibles y el art. 18.2 se refiere a «un mismo bien»: no está claro si pueden aplicarse las dos sobre las mismas cuotas ni si el tope de 500 euros es uno o dos.

**Texto fijado** (`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:737`): «4. Asimismo, cuando se acredite que las personas con discapacidad necesitan ayuda de terceras personas y generen derecho a la aplicación del mínimo en concepto de gastos de asistencia, conforme a la normativa estatal reguladora del impuesto sobre la renta de las personas físicas, el contribuyente podrá deducirse de la cuota íntegra autonómica la cantidad resultante de aplicar el 20% de las cantidades satisfechas en el periodo impositivo por las cuotas a la Seguridad Social de un trabajador incluido en el Sistema Especial del Régimen General de la Seguridad Social de Empleados del Hogar, con el límite de 500 euros anuales por contribuyente.»

`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:751` y `:753`: «1. Los contribuyentes podrán deducir un 20 % de las cantidades satisfechas en el periodo impositivo por las cuotas a la Seguridad Social de un trabajador incluido en el Sistema Especial para Empleados del Hogar del Régimen General de la Seguridad Social, correspondiente a la cotización anual de un empleado o empleada del hogar familiar, que constituya la vivienda habitual del empleador o empleadora.» / «El importe máximo de la deducción no podrá superar los 500 euros anuales, con independencia del número de personas contratadas.»

Y `:779` (art. 18.2): «Sobre un mismo bien, por parte de un mismo contribuyente, no se podrá aplicar más de una de las deducciones previstas en el presente capítulo.», con el límite del apartado 1 en `:777`: «La suma de las deducciones previstas en este capítulo aplicadas sobre la cuota íntegra autonómica en ningún caso podrá superar el importe de la misma.»

**Manual de la AEAT, art. 16 quater** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-canarias/familiares-dependientes-discapacidad.html>, «Página actualizada: 29/septiembre/2026»): «Consecuentemente, de cumplirse los requisitos seguidamente indicados el contribuyente podrá aplicar simultáneamente por un mismo ascendiente o descendiente las deducciones previstas en los apartados a) y b).» **Manual de la AEAT, art. 16 quinquies** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-canarias/cuotas-satisfechas-seguridad-social-contratacion-hogar.html>, misma fecha): «El importe máximo de la deducción no podrá superar los 500 euros anuales, con independencia del número de personas contratadas.» y «En caso de tributación conjunta cada contribuyente aplicará su límite individual y se sumarán las deducciones correspondientes a cada uno de ellos.» **Manual de la AEAT, «Límites comunes»** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-canarias/limites-comunes-obligaciones-formales-aplicar-deducciones.html>, «Página actualizada: 17/marzo/2026») concreta el art. 18.2 en un bien material: «no pueden aplicarse simultáneamente las deducciones autonómicas por inversión en vivienda habitual y por obras de adecuación de la vivienda habitual cuando los importes que las originan estén referidos a una misma vivienda, aunque las cantidades invertidas sean diferentes». **La comparación entre las dos deducciones sobre las cuotas de la Seguridad Social no está en ninguna página del Manual.**

**Decisión.** Las dos deducciones son **compatibles** y cada una lleva su propio tope de 500 euros por contribuyente: no se comparten. Cada *scope* calcula el 20 % de las mismas cuotas y lo acota con su tope; ambos importes se aplican y su suma queda sujeta al límite de la cuota íntegra autonómica del art. 18.1, que es el único que el texto fija para el conjunto del capítulo. Razones: (i) el legislador canario declara las incompatibilidades allí donde las quiere —arts. 4 ter.3, 14 bis.6, 15 ter.6 y 18.2— y aquí no lo hace; (ii) el art. 18.2 habla de «un mismo bien» y las cuotas a la Seguridad Social no son un bien, y el Manual lo aplica solo a la vivienda; (iii) el Manual admite expresamente la acumulación dentro del art. 16 quater y enuncia el tope de 500 euros como «por contribuyente» en cada apartado. No hay elección del contribuyente que modelar: no es una incompatibilidad, así que no se invoca el ADR 004 §2. **Pendiente de contraste** con Renta WEB, porque la acumulación sobre las mismas cuotas no tiene ejemplo publicado.

**Caso de control.** Entradas: cuotas a la Seguridad Social de la empleada del hogar 3.000,00; persona dependiente con discapacidad ≥ 65 % que necesita ayuda de terceras personas y genera el mínimo por ese concepto; contribuyente con derecho al mínimo por descendientes y con rendimientos del trabajo; rentas totales 30.000,00 (≤ 46.455); cuota íntegra autonómica 5.000,00. Cálculo a mano: art. 16 quater.4 = 20 % × 3.000,00 = 600,00 → tope 500,00; art. 16 quinquies.1 = 20 % × 3.000,00 = 600,00 → tope 500,00; **total 1.000,00** (con un tope compartido serían 500,00). Frontera del tope: con cuotas de 2.499,95 el 20 % son 499,99 y con 2.500,00 son 500,00.

### `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §4 (Canarias)

**Pregunta.** El límite conjunto del 15 % abarca las deducciones de los arts. 6, 14, 14 bis y 14 ter, pero ni la ley ni el Manual dicen cómo se reparte el exceso cuando la suma lo supera: ¿a prorrata, por orden de prelación, anulando la última?

**Texto fijado** (`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:575`): «El importe de las deducciones previstas en los artículos 6, 14, 14-bis y 14-ter del presente texto refundido no podrá superar el 15 por 100 de la cuota íntegra autonómica.»

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-canarias/inversion-vivienda-habitual.html>, «Página actualizada: 29/septiembre/2026»), bajo el epígrafe «Límite conjunto de la deducción»: «La suma del importe de esta deducción junto con el de las deducciones autonómicas “Por cantidades destinadas por sus titulares a la restauración, rehabilitación o reparación de bienes inmuebles declarados de Interés Cultural”, “Por obras de rehabilitación energética de la vivienda habitual" y “Por obras de adecuación de la vivienda habitual por personas con discapacidad" no podrá exceder el 15 por 100 de la cuota íntegra autonómica, casilla [0546] de la declaración.» **No resuelve el reparto**: reproduce el límite, identifica la casilla y no publica ningún ejemplo con la suma por encima del tope.

**Decisión.** El tope recae sobre **la suma** y, cuando la supera, el recorte se reparte **a prorrata**: factor = límite ÷ suma, calculado en `decimal`; el importe aplicado de cada deducción es su importe × factor, con un único redondeo por sumando; el céntimo que deje el redondeo se asigna a la deducción de mayor importe aplicado y, si hay empate, a la del artículo de número menor, de modo que `Σ aplicadas = límite` exactamente. El tope de 15 % se calcula sobre la cuota íntegra autonómica en `decimal` (ADR 003 §3.a) y el límite es `Money.max of $0, (…)` (ADR 003 §4.1). No se admite «anular la última» ni el orden de prelación: el precepto no establece ninguno y el legislador canario sí sabe declarar qué deducción cede cuando lo quiere (arts. 14 bis.6 y 15 ter.6); repartir a prorrata es la única lectura que no inventa un orden. Es la misma técnica que el techo del art. 69.1 LIRPF en `State_deductions.DonationsDeduction` (`base_scale_factor`, ADR 003 §3.d.1). **Pendiente de contraste** con Renta WEB.

**Caso de control.** Entradas: cuota íntegra autonómica 800,00; deducciones del bloque: art. 6 = 60,00, art. 14 = 10,00, art. 14 bis = 40,00 y art. 14 ter = 20,00 (suma 130,00). Cálculo a mano: límite = 15 % × 800,00 = 120,00; factor = 120,00 ÷ 130,00 = 0,923076923…; art. 6 = 60,00 × 0,923076923… = 55,384615 → 55,38; art. 14 = 10,00 × … = 9,230769 → 9,23; art. 14 bis = 40,00 × … = 36,923077 → 36,92; art. 14 ter = 20,00 × … = 18,461538 → 18,46; suma de los cuatro redondeos 119,99, céntimo residual a la mayor (art. 6) → 55,39; **total aplicado 120,00**. Frontera: con una suma de 120,00 exactos (cuota 800,00) no hay recorte y las cuatro se aplican íntegras.

### `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §5 (Canarias)

**Pregunta.** «La base de la deducción […] no podrá exceder del 10 % de la base liquidable del contribuyente»: no dice si la base liquidable es solo la general o la suma de la general y la del ahorro. El art. 17 de la misma norma define «renta» como la base imponible general y del ahorro, pero no dice nada de la base liquidable.

**Texto fijado** (`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:199`): «2. La base de la deducción a la que se refiere este artículo no podrá exceder del 10% de la base liquidable del contribuyente. La base de la deducción será la definida en la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo.» Y `:771` (art. 17): «las referencias contenidas a la expresión “renta” en las normas reguladoras de las mismas deberán entenderse hechas a la base imponible general y del ahorro definida en la Ley 35/2006».

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-canarias/donaciones-entidades-sin-animo-lucro.html>, «Página actualizada: 29/septiembre/2026»), bajo «Base máxima de la deducción»: «La base de la deducción, no podrá exceder del 10 por 100 de la base liquidable del contribuyente.» **No interpreta** el término ni publica ejemplo.

**Decisión.** «La base liquidable del contribuyente» es **la suma de la base liquidable general y de la base liquidable del ahorro** (arts. 50 y 51 LIRPF): la LIRPF no define una base liquidable única distinta de esa suma y el art. 17 confirma que, cuando la norma canaria quiere una magnitud agregada, agrega las dos. Es además la lectura ya fijada para la misma expresión del art. 69.1 LIRPF en `State_deductions.DonationsDeduction` (`src/lirpf/2026/state_deductions.catala_en.md:240-241`), y la más simple de modelar. El 10 % se compara en `decimal` (ADR 003 §3.a) y, cuando recorta, el exceso se reparte entre entidades con el `base_scale_factor` en `decimal` que ya usa ese *scope*.

**Caso de control.** Entradas: donativo a una sola entidad 3.000,00 sin reiteración; base liquidable general 20.000,00; base liquidable del ahorro 5.000,00. Cálculo a mano: límite = 10 % × (20.000,00 + 5.000,00) = 2.500,00; base acotada 2.500,00 (factor 2.500,00 ÷ 3.000,00 = 0,833333…); deducción = 20 % × 150,00 + 15 % × 2.350,00 = 30,00 + 352,50 = **382,50**. Si solo se contara la base general (2.000,00 de límite) serían 30,00 + 277,50 = 307,50.

### `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md` §6 (Canarias)

**Pregunta.** «La cuantía de la deducción prevista en la letra a) será de 1.920 euros para los contribuyentes cuya base liquidable sea inferior a 37.062 euros»: no dice si la base liquidable es la general, la del ahorro o su suma, ni si en tributación conjunta se mide en individual.

**Texto fijado** (`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:239`): «La cuantía de la deducción prevista en la letra a) será de 1.920 euros para los contribuyentes cuya base liquidable sea inferior a 37.062 euros.»

**Manual de la AEAT** (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-canarias/gastos-estudios-educacion-superior.html>, «Página actualizada: 29/septiembre/2026»): «La cuantía anterior será de 1.920 euros si la base liquidable del contribuyente es inferior a 37.062 euros.» **No la interpreta**: reproduce el precepto sin decir qué base se toma ni cómo se mide en conjunta.

**Decisión.** La base liquidable comparada es **la suma de la base liquidable general y de la base liquidable del ahorro de la declaración** —en tributación conjunta, la de la declaración conjunta, porque la norma que quiere la medida individual lo dice («en régimen de tributación individual», art. 14 del mismo texto, y así lo hace el art. 7.2 con sus dos umbrales de renta)—, y el umbral se compara con `<`, que es lo que dice «inferior a» (ADR 003 §1.1): 37.062,00 exactos no conceden la cuantía incrementada. Es la misma lectura del apartado 5 y la más simple de modelar: el *scope* recibe la base liquidable ya agregada.

**Caso de control.** Entradas: un descendiente que cursa estudios superiores fuera de su isla de residencia, resto de requisitos del art. 7 cumplidos, cuota íntegra autonómica 6.000,00 (su 40 % son 2.400,00 y no recorta). Con base liquidable general 30.000,00 y del ahorro 7.062,00 (suma 37.062,00) la cuantía es **1.800,00**; con base liquidable general 30.000,00 y del ahorro 7.061,99 (suma 37.061,99) es **1.920,00**. La frontera vale 120,00 euros y se mide en el céntimo.

## Archivos que puedes crear o editar

- `src/ccaa/2026/canarias/canarias_tax_liability.catala_en.md` (tu módulo)
- `src/ccaa/tests/test_canarias_tax_liability.catala_en.md` (tus tests de frontera)
- `docs/ticket_reports/W2-CA-18__coder.json` (cierre JSON)
- `docs/glossary_proposals/W2-CA-18.md` (solo si propones un término nuevo para `docs/GLOSSARY.md`)

Cualquier otro cambio hace fallar `verify-scope`. **No escribas ni leas el fichero del Oracle**
(`src/ccaa/tests/test_canarias_tax_liability_oracle.catala_en.md`): sus casos son ciegos y verlos invalida la auditoría.

## Verificación (rápida: una sola sesión de `nix develop`)

Mientras escribes, itera **solo** con el intérprete: detecta el error de sintaxis o de contrato en
segundos y no compila los tres backends para nada (el cruce compilado lo corre
`cross_check_wave2.py` al fusionar tu rama con la del Oracle).

**Toda** llamada a `clerk` va dentro de `scripts/clerk_slot.sh`: la máquina admite como mucho dos
compilaciones a la vez (`flock`) y el script espera su plaza; no lo saltes ni lances `clerk` suelto.

- Iteración: `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk test --backend interpret src/ccaa/tests/test_canarias_tax_liability.catala_en.md'`

Puerta de cierre, en este orden y con **una sola** invocación a `nix develop`:

1. `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk typecheck && clerk test --backend interpret src/ccaa/tests/test_canarias_tax_liability.catala_en.md'`
   — el `typecheck` es del proyecto entero (siempre); el `test` es **solo de tu módulo**.
2. `python3 scripts/check_legal_text.py --file src/ccaa/2026/canarias/canarias_tax_liability.catala_en.md` — compara tu texto párrafo a párrafo
   contra `sources/` en 0,3 s. Si este checkout aún no tiene `--file` (llega con la fusión de
   `Pipe 3/4` y responde «unrecognized arguments»), corre `python3 scripts/check_legal_text.py` sin
   argumentos (~58 s) y espera: no lo omitas.
3. `python3 scripts/check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures && python3 scripts/check_contracts.py && python3 scripts/check_boundaries.py && python3 scripts/orchestrate_wave2.py verify-scope W2-CA-18 --role coder`
   — el texto legal ya lo comprobó el paso 2 (de ahí `--skip-legal-text`) y el índice de símbolos y la
   puerta de cierres los completa el Integrador al fusionar. `check_boundaries.py` es la puerta de
   las fronteras: cada umbral `u` en `u-0.01`, `u` y `u+0.01`, y la evidencia de las clases de borde
   que declara el ticket; si tu fichero no la cubre, el cruce automático no puede dar verde.

No corras `clerk test` de otros módulos ni `--backend ocaml|python|c`: son de sus tickets y del cruce.

## Cierre JSON obligatorio

Escribe `docs/ticket_reports/W2-CA-18__coder.json` con el esquema de `docs/ticket_reports/schema.json`:
`thresholds_verified`, `edge_classes_verified` (solo las cuatro clases cerradas), `decisions`
(con `adr` cuando la decisión se apoye en un ADR), `open_doubts` y `checks_run` con `status` y
`duration_seconds` medidos.
**No uses ficheros compartidos en `/tmp`** (copias de seguridad, sondas, borradores): otros agentes trabajan en paralelo y se pisan. Usa un directorio propio creado con `mktemp -d` o uno dentro de tu worktree que no commitees. Antes de commitear, comprueba que tu fichero empieza por `> Using` de TU módulo y que sus scopes llevan TU prefijo.

**Ninguna otra línea de tu fichero puede empezar por `>`**: fuera de las directivas Catala (`> Module`, `> Using`, `> Include`), Catala lee cualquier `>` inicial como directiva de módulo y el `typecheck` global rompe. Las notas del BOE tipo `> <small>…</small>` que copies del extracto van **sin el `>` inicial** o sangradas.
Commits en español en la rama del worktree; sin push ni PR.


## Nota del orquestador (lanzamiento anticipado)
Este cierre se lanza antes de que estén integrados todos los tickets de los que depende: algunos módulos de tu comunidad pueden ser todavía el esqueleto cableado con su `catala-metadata` congelada. Trabaja **solo** contra esa interfaz congelada (los `scope` y campos declarados), no toques ningún otro módulo ni test y no supongas comportamientos que la spec no fije. Si un test no puede ejecutarse porque un módulo del que dependes aún es esqueleto, déjalo escrito, anótalo en tu cierre JSON como check `skipped` con el motivo, y entrega igualmente: el cruce se hará cuando se integren las dependencias.
