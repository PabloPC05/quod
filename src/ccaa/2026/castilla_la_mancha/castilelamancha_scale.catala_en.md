> Module CastileLaMancha_scale
> Using Fiscal_types
> Using Fiscal_math

# Ley 8/2013 (Castilla-La Mancha) art. 13 bis y Ley 35/2006 (LIRPF) arts. 56.2, 73 a 76. Cuota íntegra autonómica

Cuatro *scope* determinan la cuota íntegra autonómica del IRPF en Castilla-La Mancha:
`CastileLaManchaMinimumAllocation` reparte el mínimo personal y familiar autonómico entre las dos bases
liquidables conforme al art. 56.2 LIRPF; `CastileLaManchaGeneralScale` aplica la escala del art. 13 bis
de la Ley 8/2013 a la base liquidable general, con la minoración del art. 74.1.2.º LIRPF, la
especialidad de las anualidades por alimentos del art. 75 LIRPF y el tipo medio del art. 74.2 LIRPF;
`CastileLaManchaSavingsScale` aplica la escala del ahorro del art. 76 LIRPF, que no es competencia
autonómica y se transcribe del texto estatal fijado; y `CastileLaManchaGrossTax` suma las dos cuotas por
el art. 73 LIRPF.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`
(Ley 8/2013, de 21 de noviembre, de medidas tributarias, de simplificación administrativa y en materia de
función pública de Castilla-La Mancha, texto consolidado fijado en `sources/MANIFEST.json`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`) y de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`
(Ley 35/2006, de 28 de noviembre). Ninguno de los artículos 56, 73, 74, 75 y 76 LIRPF figura entre los
preceptos con reforma de efectos 1-1-2027 que enumera `sources/README.md`, y el art. 13 bis fijado no
lleva ninguna anotación de 2027: la redacción de los ficheros de `2026/` es la vigente durante el
ejercicio 2026. Las notas de consolidación (`<small>`) que el BOE cuelga de cada artículo se excluyen
como notas, conforme a `sources/README.md`; el texto transcrito es el vigente en el ejercicio 2026.

Las escalas de este módulo no se declaran aquí: se aplican con `Fiscal_math.ProgressiveScale`, que
recibe la tabla de tramos (`Fiscal_math.ScaleBracket`) y la base y devuelve la cuota. Lo que aporta el
módulo son la tabla del art. 13 bis y las reglas de reparto del mínimo y de minoración de los arts. 56.2 y
73 a 76 LIRPF.

## 1. Texto literal del BOE

### Artículo 13 bis de la Ley 8/2013

{sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md, líneas 701-712}

###### Artículo 13 bis. Escala autonómica del Impuesto sobre la Renta de las Personas Físicas.

La escala autonómica del Impuesto sobre la Renta de las Personas Físicas aplicable a la base liquidable general es la siguiente:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0 | 0 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
| 35.200,00 | 4.362,75 | 24.800,00 | 18,50 |
| 60.000,00 | 8.950,75 | En adelante | 22,50 |

El bloque del ticket abarca las líneas 701-714; la línea 714 es la nota de consolidación que añade el
precepto (Ley 9/2014) y se excluye como nota. La columna «Cuota íntegra» de la tabla cierra al céntimo en
cada límite y esa es la prueba aritmética de que el límite de cada tramo pertenece al tramo inferior
(`docs/ADR/003-convenciones-de-modelado.md` §1.2): 12.450,00 × 9,50 % = 1.182,75; 7.750,00 × 12,00 % =
930,00 y 1.182,75 + 930,00 = 2.112,75; 15.000,00 × 15,00 % = 2.250,00 y 2.112,75 + 2.250,00 = 4.362,75;
24.800,00 × 18,50 % = 4.588,00 y 4.362,75 + 4.588,00 = 8.950,75. Todos los productos son exactos en
céntimos, así que la suma por tramos coincide con el BOE sin desviación de redondeo.

### Artículo 56.2 LIRPF

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2104-2110}

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

### Artículo 73 LIRPF

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2630-2632}

###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

### Artículo 74 LIRPF

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2634-2642}

###### Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.

### Artículo 75 LIRPF

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2656-2658}

###### Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

### Artículo 76 LIRPF

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2668-2682}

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

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable del ahorro correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, la escala prevista en el número 1.º anterior.

La tabla del art. 76.1.º cierra igual al céntimo en cada límite: 6.000,00 × 9,5 % = 570,00; 44.000,00 ×
10,5 % = 4.620,00 y 570,00 + 4.620,00 = 5.190,00; 150.000,00 × 11,5 % = 17.250,00 y 5.190,00 + 17.250,00
= 22.440,00; 100.000,00 × 13,5 % = 13.500,00 y 22.440,00 + 13.500,00 = 35.940,00.

## 2. Decisiones de modelado

1. **Art. 13 bis — la tabla es del tipo común de escala.** Se transcribe tramo a tramo con sus cuatro
   columnas y se declara como `list of Fiscal_math.ScaleBracket` que consume
   `Fiscal_math.ProgressiveScale`; no se declara ningún tipo de escala propio ni se repite la aritmética
   de tramos (`AGENTS.md` §1.3). Cada límite pertenece al tramo inferior por la comprobación de la
   columna «Cuota íntegra» (§1 y ADR 003 §1.2), que es también el contrato que `Fiscal_math` exige a la
   lista de tramos.
2. **Art. 74.1.1.º y 74.1.2.º — cuota de la base menos cuota del mínimo.** La cuota de la base liquidable
   general es `escala(base) − escala(parte de la base correspondiente al mínimo)`, literalmente el número
   1.º seguido del número 2.º. No se simplifica a `escala(base − mínimo)` aunque el resultado coincida para
   una escala progresiva: el texto manda aplicar la escala dos veces y la diferencia es lo que
   `Fiscal_math.ProgressiveScale` devuelve en cada aplicación, con su redondeo por tramo.
3. **Art. 56.2 — un solo reparto continuo del mínimo.** Regla general (el mínimo forma parte de la base
   liquidable general), excepción cuando el mínimo supera la base general (entra por el importe de esta y
   el resto va al ahorro) y el párrafo tercero como caso de base cero, cubierto por la misma excepción.
   Una base general negativa (arts. 48.a y 50.3 LIRPF) es el supuesto del párrafo tercero y la parte del
   mínimo se acota en `$0` con `Money.max`, no con una condición negativa (`AGENTS.md` §1.2).
4. **Art. 56.2 y 76.2.º — el resto del mínimo tampoco puede exceder la base del ahorro.** La parte que va
   al ahorro se recorta por arriba con la base y por abajo con `$0`: un resto negativo o una base del
   ahorro negativa no pueden convertir la minoración del art. 76 en una suma (ADR 003 §4.1).
5. **Art. 75 — anualidades por alimentos.** La especialidad exige tres hechos: que se satisfagan
   anualidades del art. 7.k por importe positivo, que los hijos no tengan derecho al mínimo por
   descendientes del art. 58 y que el importe de las anualidades sea **inferior** a la base liquidable
   general (`<`, ADR 003 §1.1). El mínimo de la minoración se incrementa en 1.980 euros y se recorta a la
   base; la cláusula de no negatividad se aplica con `Money.max` sobre la cuota resultante.
6. **Art. 74.2 — tipo medio de gravamen.** Se divide la cuota del apartado 1 por la base liquidable
   general y se expresa el cociente como fracción en `[0, 1]` con cuatro decimales de fracción
   (`Decimal.round_to_decimal`): los dos decimales del porcentaje que pide el precepto son cuatro de la
   fracción (`10,185 %` = `0.1019`), de modo que el resultado es el mismo y la unidad es la única que usa
   el proyecto (ADR 003 §3.e.2, divergencia D-4). El cociente no existe con base cero y la ley no fija
   entonces ningún tipo medio, así que la salida es `optional of decimal` con `Absent` en ese caso y en el
   de base negativa (ADR 003 §3.e.4, divergencia D-5).
7. **Redondeo único.** Todas las cuotas se obtienen de `Fiscal_math.ProgressiveScale` y su redondeo es el
   nativo de `money` en Catala 1.3.2: cada producto redondea al céntimo. La cuota autonómica es la resta
   de dos importes de escala y la suma del art. 73 de dos cuotas; las tres operaciones son exactas sobre
   importes ya redondeados, así que no hay cadena en `decimal` que arrastrar (ADR 003 §3.c.2 y §3.d.1). El
   único redondeo propio del módulo es el del tipo medio (decisión 6), que es un tipo y no un importe.
8. **Art. 73 — la cuota de cada tipo de renta.** Además de la suma, `CastileLaManchaGrossTax` publica la
   cuota de la base liquidable general y la de la del ahorro, que son las que el art. 80.2 necesita para
   diferenciar el tipo de gravamen de cada tipo de renta (ADR 003 §3.e.5) y las que consume
   `CastileLaMancha_tax_liability` (W2-CM-15).
9. **Art. 76 — la escala del ahorro no se modula por Comunidad.** Se transcribe la tabla del texto estatal
   fijado; la única intervención autonómica en la base del ahorro es la parte del mínimo autonómico que el
   art. 56.2 le atribuye, y esa parte entra como `input` ya repartida.
10. **No hay mínimo autonómico propio.** La Ley 8/2013 no aprueba importes del art. 56.3 LIRPF, así que
    `regional_personal_and_family_allowance` es el mínimo estatal que publica la Oleada 1
    (`Minimo_personal`, W1-11) sin incremento ni disminución. Este módulo no lo recalcula ni comprueba su
    cuantía: es contrato del llamador (ADR 003 §4.4).
11. **Los arts. 13 bis y 56.2 a 76 son la única norma que interviene.** La tabla es propia de la Comunidad;
    todo lo demás —el reparto del mínimo, la escala del ahorro, la minoración del mínimo y la suma final—
    es LIRPF de aplicación directa y no admite variación autonómica.

## 3. Espacios de nombres

```catala-metadata
declaration scope CastileLaManchaMinimumAllocation:
  # Art. 56.2 LIRPF: el mínimo personal y familiar forma parte primero de la base liquidable
  # general y, por el resto, de la del ahorro (el párrafo tercero es el caso de base general
  # cero).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Arts. 56.3 y 57 a 60 LIRPF: mínimo personal y familiar a efectos del gravamen autonómico.
  # La Ley 8/2013 no regula un mínimo autonómico propio, así que el llamador entrega el mínimo
  # estatal de `Minimo_personal` (W1-11) sin incremento ni disminución del art. 56.3.
  input regional_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope CastileLaManchaGeneralScale:
  # Art. 13 bis de la Ley 8/2013: escala autonómica de la base liquidable general (9,50 % a
  # 22,50 %). Art. 74.1.1.º LIRPF: se aplican los tipos aprobados por la Comunidad.
  input general_taxable_base content money
  # Arts. 56.3 y 57 a 60 LIRPF: mínimo personal y familiar autonómico (sin importes propios de
  # Castilla-La Mancha).
  input regional_personal_and_family_allowance content money
  # Art. 74.1.2.º LIRPF: parte de la base liquidable general correspondiente al mínimo.
  input regional_minimum_in_general_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k) y derecho de los
  # hijos al mínimo por descendientes del art. 58.
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal art_75_applies content boolean
  # Art. 75 LIRPF: «incrementado en 1.980 euros anuales».
  internal food_annuities_allowance_increase content money
  internal art_75_minimum_subtraction_base content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  food_annuities_scale scope Fiscal_math.ProgressiveScale
  remaining_general_base_scale scope Fiscal_math.ProgressiveScale
  art_75_minimum_scale scope Fiscal_math.ProgressiveScale
  # La cuota es la resta de dos importes de escala ya redondeados al céntimo por
  # `Fiscal_math.ProgressiveScale`, sin cadena en `decimal` (ADR 003 §3.c.2).
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio general autonómico «se expresará con dos decimales», como
  # fracción en [0, 1] (ADR 003 §3.e.2) y `Absent` si la base liquidable general es cero
  # (ADR 003 §3.e.4).
  output regional_general_average_tax_rate content optional of decimal

declaration scope CastileLaManchaSavingsScale:
  # Art. 76 LIRPF: la escala del ahorro no es competencia autonómica; se aplica la del texto
  # estatal fijado (9,5 % a 15 %), modulada por el mínimo del art. 56.3.
  input savings_taxable_base content money
  # Arts. 56.2 y 76 LIRPF: parte de la base liquidable del ahorro correspondiente al mínimo
  # autonómico.
  input regional_minimum_in_savings_base content money
  internal regional_savings_scale_tax content money
  internal regional_savings_minimum_tax content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  output regional_savings_scale content list of Fiscal_math.ScaleBracket
  output regional_savings_gross_tax content money

declaration scope CastileLaManchaGrossTax:
  # Art. 73 LIRPF: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías
  # resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76
  # de esta Ley, a la base liquidable general y del ahorro, respectivamente».
  input general_taxable_base content money
  input savings_taxable_base content money
  # Arts. 56.3 y 57 a 60 LIRPF: mínimo personal y familiar autonómico.
  input regional_personal_and_family_allowance content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  minimum_allocation_scope scope CastileLaManchaMinimumAllocation
  general_scale_scope scope CastileLaManchaGeneralScale
  savings_scale_scope scope CastileLaManchaSavingsScale
  # Parte de cada base que corresponde al mínimo autonómico (art. 56.2), tal como la reparte
  # `CastileLaManchaMinimumAllocation`, para alimentar las dos escalas.
  internal regional_minimum_in_general_base content money
  internal regional_minimum_in_savings_base content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```

## 4. Implementación

```catala
scope CastileLaManchaMinimumAllocation:
  # Contrato de las entradas:
  # -- general_taxable_base: money. Art. 56.2 LIRPF: base liquidable general. Llega de
  #    `TaxableBases` (W1-14) y puede ser negativa (arts. 48.a y 50.3 LIRPF), que es el supuesto
  #    del párrafo tercero.
  # -- savings_taxable_base: money. Art. 56.2 LIRPF: base liquidable del ahorro, también de
  #    `TaxableBases` (W1-14).
  # -- regional_personal_and_family_allowance: money. Arts. 56.3 y 57 a 60 LIRPF: mínimo personal
  #    y familiar autonómico. Castilla-La Mancha no aprueba importes propios, así que el llamador
  #    entrega el mínimo estatal de `Minimo_personal` (W1-11) sin ajuste del art. 56.3.

  # Art. 56.2, párrafo primero: cuando la base liquidable general es superior al
  # importe del mínimo personal y familiar, el mínimo forma parte de ella.
  label regional_minimum_in_general_base_rule_art_56_2
  definition regional_minimum_in_general_base equals
    regional_personal_and_family_allowance

  # Art. 56.2, párrafo segundo: cuando la base liquidable general es inferior al
  # mínimo, este forma parte de la base general solo por el importe de la base. El
  # párrafo tercero (sin base liquidable general) es el caso de base cero y queda
  # cubierto por esta misma regla: el mínimo íntegro pasa al ahorro.
  label regional_minimum_in_general_base_limited_by_general_base_art_56_2
  exception regional_minimum_in_general_base_rule_art_56_2
  definition regional_minimum_in_general_base
  under condition regional_personal_and_family_allowance > general_taxable_base
  # Una base liquidable general negativa (arts. 48.a y 50.3 LIRPF) es el supuesto del
  # párrafo tercero, «cuando no exista base liquidable general»: el mínimo no puede
  # formar parte de ella por un importe negativo y pasa íntegro al ahorro.
  consequence equals Money.max of $0, general_taxable_base

  # Art. 56.2, párrafo segundo: «y de la base liquidable del ahorro por el resto».
  definition minimum_not_in_general_base equals
    regional_personal_and_family_allowance - regional_minimum_in_general_base

  # El resto no puede exceder de la base a la que se aplica: si el mínimo supera
  # también la base del ahorro, la parte correspondiente al mínimo es toda la base.
  # Es el mismo recorte que aplica `StateGrossTax` al mínimo estatal. El suelo de $0
  # cierra los dos flancos: la parte del mínimo nunca es negativa —ni cuando el resto
  # lo es, por un mínimo autonómico fuera de dominio, ni cuando la base del ahorro
  # llega negativa— y nunca supera la base positiva a la que se aplica (ADR 003 §4.1).
  definition regional_minimum_in_savings_base equals
    Money.max of ($0,
                  (Money.min of minimum_not_in_general_base, savings_taxable_base))
```

```catala
scope CastileLaManchaGeneralScale:
  # Contrato de las entradas:
  # -- general_taxable_base: money. Art. 74.1 LIRPF: base liquidable general (`TaxableBases`,
  #    W1-14).
  # -- regional_personal_and_family_allowance: money. Arts. 56.3 y 57 a 60 LIRPF: mínimo personal
  #    y familiar autonómico; en Castilla-La Mancha es el mínimo estatal de `Minimo_personal`
  #    (W1-11), sin importes propios (decisión 10).
  # -- regional_minimum_in_general_base: money. Art. 74.1.2.º LIRPF: «la parte de la base
  #    liquidable general correspondiente al mínimo personal y familiar», tal como la reparte
  #    `CastileLaManchaMinimumAllocation` por el art. 56.2.
  # -- food_annuities_to_children: money. Art. 75 LIRPF y art. 7.k) LIRPF: importe de las
  #    anualidades por alimentos a favor de los hijos satisfechas por el contribuyente. Es dato
  #    del llamador, que entrega el importe ya calificado como anualidad del art. 7.k).
  # -- children_entitled_to_descendants_allowance: boolean. Arts. 58 y 75 LIRPF: true si los
  #    hijos tienen derecho a la aplicación del mínimo por descendientes, porque el art. 75 exige
  #    que se satisfagan las anualidades «sin derecho a la aplicación por estos últimos del mínimo
  #    por descendientes».

  # Art. 13 bis: la tabla, tramo a tramo, tal como figura en la Ley 8/2013 y con el
  # límite de cada tramo en el tramo inferior (ADR 003 §1.2).
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Absent -- applicable_rate: 22.5% }
  ]

  # Art. 75: satisfacen anualidades por alimentos a sus hijos, los hijos no tienen
  # derecho al mínimo por descendientes y el importe de las anualidades es inferior a
  # la base liquidable general. Las tres condiciones son literales del precepto; la
  # segunda se escribe como negación porque el art. 75 exige «sin derecho a la
  # aplicación por estos últimos del mínimo por descendientes», no porque exista un
  # supuesto anterior que se silencie.
  definition art_75_applies equals
    food_annuities_to_children > $0
    and not (children_entitled_to_descendants_allowance)
    and food_annuities_to_children < general_taxable_base

  # Art. 75: el mínimo personal y familiar se incrementa en 1.980 euros anuales.
  definition food_annuities_allowance_increase equals $1,980.00

  # Art. 75: parte de la base liquidable general correspondiente al mínimo
  # incrementado. No puede exceder de la propia base, por el mismo motivo por el que
  # el art. 74.1.2.º solo alcanza a «la parte de la base liquidable general
  # correspondiente al mínimo».
  definition art_75_minimum_subtraction_base equals
    Money.min of
      (regional_personal_and_family_allowance + food_annuities_allowance_increase),
      (Money.max of $0, general_taxable_base)

  # Art. 74.1.1.º: la escala sobre toda la base liquidable general.
  definition base_scale.scale_brackets equals regional_general_scale
  definition base_scale.base_amount equals general_taxable_base

  # Art. 74.1.2.º: la escala sobre la parte de la base correspondiente al mínimo.
  definition minimum_scale.scale_brackets equals regional_general_scale
  definition minimum_scale.base_amount equals regional_minimum_in_general_base

  # Art. 75: la escala sobre el importe de las anualidades.
  definition food_annuities_scale.scale_brackets equals regional_general_scale
  definition food_annuities_scale.base_amount equals food_annuities_to_children

  # Art. 75: la escala sobre el resto de la base liquidable general.
  definition remaining_general_base_scale.scale_brackets equals regional_general_scale
  definition remaining_general_base_scale.base_amount equals
    general_taxable_base - food_annuities_to_children

  # Art. 75: la escala sobre la parte de la base correspondiente al mínimo
  # incrementado en 1.980 euros.
  definition art_75_minimum_scale.scale_brackets equals regional_general_scale
  definition art_75_minimum_scale.base_amount equals art_75_minimum_subtraction_base

  # Art. 74.1.1.º y 2.º: cuota de la escala sobre la base, minorada en la cuota de la
  # escala sobre la parte de la base que corresponde al mínimo personal y familiar.
  # La cuota es la resta de dos importes de escala, ambos ya redondeados al céntimo
  # por `Fiscal_math.ProgressiveScale`: no hay cadena en `decimal` que arrastrar
  # (ADR 003 §3.c.2).
  label regional_general_gross_tax_rule_art_74_1
  definition regional_general_gross_tax equals
    base_scale.scale_gross_tax - minimum_scale.scale_gross_tax

  # Art. 75: escala aplicada separadamente a las anualidades y al resto de la base
  # liquidable general, con minoración del mínimo incrementado en 1.980 euros y «sin
  # que pueda resultar negativa como consecuencia de tal minoración».
  label food_annuities_specialty_art_75
  exception regional_general_gross_tax_rule_art_74_1
  definition regional_general_gross_tax
  under condition art_75_applies
  consequence equals
    Money.max of $0,
      (food_annuities_scale.scale_gross_tax
        + remaining_general_base_scale.scale_gross_tax
        - art_75_minimum_scale.scale_gross_tax)

  # Art. 74.2: tipo medio de gravamen general autonómico, «se expresará con dos
  # decimales». Se devuelve como fracción en [0, 1] —dos decimales del porcentaje son
  # cuatro de la fracción—, que es la única representación del tipo en el proyecto
  # (ADR 003 §3.e.2, divergencia D-4). El cociente no existe cuando no hay base
  # liquidable general, y el precepto no define entonces ningún tipo medio: se devuelve
  # `Absent` en lugar de inventar un valor (ADR 003 §3.e.4, divergencia D-5).
  definition regional_general_average_tax_rate equals
    if general_taxable_base <= $0 then Absent
    else
      Present content
        (Decimal.round_to_decimal of
          ((decimal of regional_general_gross_tax) / (decimal of general_taxable_base)), 4)
```

```catala
scope CastileLaManchaSavingsScale:
  # Contrato de las entradas:
  # -- savings_taxable_base: money. Art. 76 LIRPF: base liquidable del ahorro
  #    (`TaxableBases`, W1-14).
  # -- regional_minimum_in_savings_base: money. Arts. 56.2 y 76 LIRPF: «la parte de la base
  #    liquidable del ahorro correspondiente al mínimo personal y familiar», tal como la reparte
  #    `CastileLaManchaMinimumAllocation`.

  # Art. 76, número 1.º: la tabla, tramo a tramo, tal como figura en el texto estatal
  # fijado.
  definition regional_savings_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $6,000.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000.00 -- bracket_width: Present content $44,000.00 -- applicable_rate: 10.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 11.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $100,000.00 -- applicable_rate: 13.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 15% }
  ]

  # Art. 76, número 1.º: la escala sobre toda la base liquidable del ahorro.
  definition base_scale.scale_brackets equals regional_savings_scale
  definition base_scale.base_amount equals savings_taxable_base

  # Art. 76, número 2.º: la escala sobre la parte de la base correspondiente al
  # mínimo.
  definition minimum_scale.scale_brackets equals regional_savings_scale
  definition minimum_scale.base_amount equals regional_minimum_in_savings_base

  # Art. 76, número 1.º: cuota de la escala sobre toda la base del ahorro.
  definition regional_savings_scale_tax equals base_scale.scale_gross_tax

  # Art. 76, número 2.º: cuota de la escala sobre la parte correspondiente al mínimo.
  definition regional_savings_minimum_tax equals minimum_scale.scale_gross_tax

  # Art. 76, números 1.º y 2.º: cuota de la base del ahorro, minorada en la cuota de
  # la escala sobre la parte correspondiente al mínimo. La resta es exacta sobre dos
  # importes de escala ya redondeados (ADR 003 §3.c.2).
  label regional_savings_gross_tax_rule_art_76_1
  definition regional_savings_gross_tax equals
    regional_savings_scale_tax - regional_savings_minimum_tax
```

```catala
scope CastileLaManchaGrossTax:
  # Contrato de las entradas:
  # -- general_taxable_base: money. Art. 73 LIRPF: base liquidable general (`TaxableBases`,
  #    W1-14).
  # -- savings_taxable_base: money. Art. 73 LIRPF: base liquidable del ahorro (`TaxableBases`,
  #    W1-14).
  # -- regional_personal_and_family_allowance: money. Arts. 56.3 y 57 a 60 LIRPF: mínimo personal
  #    y familiar autonómico, que en Castilla-La Mancha es el estatal de `Minimo_personal` (W1-11).
  # -- food_annuities_to_children: money. Arts. 7.k) y 75 LIRPF: anualidades por alimentos a favor
  #    de los hijos, ya calificadas por el llamador.
  # -- children_entitled_to_descendants_allowance: boolean. Arts. 58 y 75 LIRPF: true si los hijos
  #    tienen derecho al mínimo por descendientes.

  # Art. 56.2: reparto del mínimo entre las dos bases liquidables.
  definition minimum_allocation_scope.general_taxable_base equals general_taxable_base
  definition minimum_allocation_scope.savings_taxable_base equals savings_taxable_base
  definition minimum_allocation_scope.regional_personal_and_family_allowance equals
    regional_personal_and_family_allowance

  definition regional_minimum_in_general_base equals
    minimum_allocation_scope.regional_minimum_in_general_base
  definition regional_minimum_in_savings_base equals
    minimum_allocation_scope.regional_minimum_in_savings_base

  # Art. 74.1 y art. 75 sobre la base liquidable general.
  definition general_scale_scope.general_taxable_base equals general_taxable_base
  definition general_scale_scope.regional_personal_and_family_allowance equals
    regional_personal_and_family_allowance
  definition general_scale_scope.regional_minimum_in_general_base equals
    regional_minimum_in_general_base
  definition general_scale_scope.food_annuities_to_children equals
    food_annuities_to_children
  definition general_scale_scope.children_entitled_to_descendants_allowance equals
    children_entitled_to_descendants_allowance

  # Art. 76 sobre la base liquidable del ahorro.
  definition savings_scale_scope.savings_taxable_base equals savings_taxable_base
  definition savings_scale_scope.regional_minimum_in_savings_base equals
    regional_minimum_in_savings_base

  # Art. 73: la cuota íntegra autonómica es la suma de las cuantías resultantes de
  # aplicar los tipos de los arts. 74 y 76 a las bases liquidables general y del
  # ahorro, respectivamente.
  definition regional_general_gross_tax equals
    general_scale_scope.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    savings_scale_scope.regional_savings_gross_tax

  label regional_gross_tax_rule_art_73
  definition regional_gross_tax equals
    regional_general_gross_tax + regional_savings_gross_tax
```
