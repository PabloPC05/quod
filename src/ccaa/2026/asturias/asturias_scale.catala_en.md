> Module Asturias_scale
> Using Fiscal_types
> Using Fiscal_math

# W2-AS-01 — Escala autonómica: cuota íntegra de la base general y del ahorro (arts. 2, LIRPF 74 y 76)

Cuatro *scope* determinan la cuota íntegra autonómica del IRPF en el Principado de Asturias:
`AsturiasMinimumAllocation` reparte el mínimo personal y familiar autonómico entre las dos bases
liquidables conforme al art. 56.2 LIRPF; `AsturiasGeneralScale` aplica la escala del art. 2 del
Decreto Legislativo 2/2014 a la base liquidable general con la minoración del art. 74.1.2.º LIRPF, la
especialidad de las anualidades por alimentos del art. 75 LIRPF y el tipo medio del art. 74.2 LIRPF;
`AsturiasSavingsScale` aplica la escala del ahorro del art. 76 LIRPF, que no es competencia
autonómica y se transcribe del texto estatal fijado; y `AsturiasGrossTax` suma por el art. 73 LIRPF
las dos cuotas y compone el mínimo personal y familiar autonómico que consumen las dos escalas.

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma
`CCAA_ASTURIAS` del `sources/MANIFEST.json`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`) y de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006, de 28 de noviembre, texto consolidado
fijado en el mismo `MANIFEST`). Se copia el texto articulado tal cual, sin resumir ni parafrasear:
`scripts/check_legal_text.py` compara párrafo a párrafo contra `sources/`. Se omiten las notas
`<small>` de consolidación que cierran cada artículo —el historial de las reformas que los
introdujeron—, que no forman parte del texto articulado, igual que en el resto de los módulos
autonómicos. La tabla del art. 2 es la que introdujo el art. único.1 de la Ley 3/2025, de 19 de
noviembre, con efectos desde el 1 de enero de 2026; ninguno de los preceptos de este ticket figura
entre los que `sources/README.md` declara con redacción de efectos 1 de enero de 2027.

Las escalas de este módulo no se declaran como tipo propio: se aportan como `list of
Fiscal_math.ScaleBracket` y se aplican con `Fiscal_math.ProgressiveScale`, que recibe la tabla de
tramos y la base y devuelve la cuota (`AGENTS.md` §1.3 y `docs/CATALA_1X_SPEC.md` §3). Lo que aporta
este módulo son la tabla del art. 2, la del art. 76 LIRPF y las reglas de reparto y minoración de los
arts. 56.2, 73, 74, 75 y 76 LIRPF.

## Artículo 2. Escala autonómica aplicable a la base liquidable general.

La escala autonómica aplicable a la base liquidable general del impuesto sobre la renta de las personas físicas será la siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| – | 0,00 | 12 450,00 | 9,00 |
| 12 450,00 | 1 120,50 | 5 257,20 | 12,00 |
| 17 707,20 | 1 751,36 | 15 300,00 | 14,00 |
| 33 007,20 | 3 893,36 | 20 400,00 | 19,20 |
| 53 407,20 | 7 810,16 | 16 592,80 | 21,50 |
| 70 000,00 | 11 377,62 | 20 000,00 | 22,50 |
| 90 000,00 | 15 877,62 | 85 000,00 | 25,00 |
| 175 000,00 | 37 127,62 | En adelante | 26,00 |

La tabla se transcribe con sus cuatro columnas —los importes con el espacio fino del BOE y la primera
celda de la columna «Base liquidable» con el guion largo que el texto usa para el tramo que arranca en
cero— y se declara tramo a tramo: el límite inferior de cada fila es el `bracket_floor` de su tramo y
la columna «Resto base liquidable» su `bracket_width`, salvo en el último, que es «En adelante». La
columna «Cuota íntegra» no se guarda: se contrasta en los tests, límite a límite, como manda
`src/core/fiscal_math.catala_en.md` §2.

El cierre de esa columna es aritmético y conviene dejarlo escrito, porque es el caso de control del
`ADR 007` §5: 12.450,00 × 9,00 % = 1.120,50; 5.257,20 × 12,00 % = 630,864 y 1.120,50 + 630,864 =
1.751,364; 15.300,00 × 14,00 % = 2.142,00 y 1.751,364 + 2.142,00 = 3.893,364; 20.400,00 × 19,20 % =
3.916,80 y 3.893,364 + 3.916,80 = 7.810,164; 16.592,80 × 21,50 % = 3.567,452 y 7.810,164 + 3.567,452 =
11.377,616; 20.000,00 × 22,50 % = 4.500,00 y 11.377,616 + 4.500,00 = 15.877,616; 85.000,00 × 25,00 % =
21.250,00 y 15.877,616 + 21.250,00 = 37.127,616. Los dos tramos con fracción de céntimo (630,864 y
3.567,452) hacen que la columna publicada solo cierre con el cálculo acumulado exacto redondeado una
vez, mientras que la cuota de este módulo es la suma de los productos ya redondeados tramo a tramo
(11.377,61 en la base de 70.000,00 y en la de 175.000,00, frente a los 11.377,62 y 37.127,62 de la
columna). Es la divergencia de un céntimo que el `ADR 007` §5 resuelve a favor del cálculo por tramos
de `Fiscal_math.ProgressiveScale`, y que desaparece donde los dos tramos irregulares no llegan a
aportar fracción. Los tests fijan los dos caminos con los importes esperados escritos a mano desde la
tabla.

## Artículo 2 bis. Mínimo del contribuyente.

1\. El mínimo del contribuyente será, con carácter general, de 6.105 euros anuales.

2\. Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.265 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.540 euros anuales.

La cuantía del mínimo del contribuyente no se calcula aquí: la publica `Asturias_taxpayer_and_ascendants_minimum`
(W2-AS-02) con los aumentos de edad del apartado 2 y entra en este módulo como un importe ya
resuelto. Se transcribe porque es la cuantía que el art. 56.3 LIRPF manda sustituir en el gravamen
autonómico y porque el ejemplo de 6.105 euros es el que usan los tests del reparto del art. 56.2.

## Artículo 56. Mínimo personal y familiar.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

## Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.

## Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

## Artículo 76. Tipo de gravamen del ahorro.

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

La escala del ahorro no es competencia del Principado: el art. 2 del Decreto Legislativo 2/2014 solo
fija la escala de la base liquidable general, así que este `scope` transcribe la del art. 76.1.º LIRPF
del texto estatal fijado. Su columna «Cuota íntegra» también cierra al céntimo con el cálculo por
tramos: 6.000,00 × 9,5 % = 570,00; 44.000,00 × 10,5 % = 4.620,00 y 570,00 + 4.620,00 = 5.190,00;
150.000,00 × 11,5 % = 17.250,00 y 5.190,00 + 17.250,00 = 22.440,00; 100.000,00 × 13,5 % = 13.500,00 y
22.440,00 + 13.500,00 = 35.940,00.

## Interfaz pública

Es la `catala-metadata` congelada por el Planner para el ticket `W2-AS-01`
(`docs/wave2_backlog/asturias.json`, huella
`b2e4351041a8d74a211ef20dd6050ae1d3c574108fddc83d42851dd696701598`), reproducida completa y sin
cambios: los diez sub-scope que el esqueleto traía comentados se declaran aquí.

```catala-metadata
declaration scope AsturiasMinimumAllocation:
  # Art. 56.2 LIRPF, aplicado al mínimo personal y familiar autonómico modulado por el
  # art. 56.3: el mínimo forma parte primero de la base liquidable general y, por el resto,
  # de la del ahorro (el párrafo tercero es el caso de base general cero).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Arts. 2 bis a 2 quinquies del Decreto Legislativo 2/2014: mínimo personal y familiar
  # autonómico, que es la suma de los cuatro mínimos que publican W2-AS-02, W2-AS-03 y
  # W2-AS-04 con las cuantías de la Ley 3/2025 (efectos 1-1-2026).
  input regional_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output regional_minimum_in_general_base content money
  output regional_minimum_in_savings_base content money

declaration scope AsturiasGeneralScale:
  # Art. 2 del Decreto Legislativo 2/2014: escala autonómica de la base liquidable general,
  # en la redacción del art. único.1 de la Ley 3/2025, de 19 de noviembre (efectos
  # 1-1-2026). Art. 74.1.1.º LIRPF: se aplican los tipos aprobados por la Comunidad.
  input general_taxable_base content money
  # Arts. 2 bis a 2 quinquies: mínimo personal y familiar autonómico total.
  input regional_personal_and_family_allowance content money
  # Art. 74.1.2.º LIRPF: parte de la base liquidable general correspondiente al mínimo.
  input regional_minimum_in_general_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k) y derecho de
  # los hijos al mínimo por descendientes del art. 58.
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
  # La cuota es la resta de dos importes de escala: dos importes legales ya redondeados al
  # céntimo por `Fiscal_math.ProgressiveScale`, sin cadena en `decimal` (ADR 003 §3.c.2).
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio de gravamen general autonómico, «se expresará con dos
  # decimales»; se devuelve como fracción en [0, 1] (ADR 003 §3.e.2) y `Absent` si la base
  # liquidable general es cero (ADR 003 §3.e.4).
  output regional_general_average_tax_rate content optional of decimal

declaration scope AsturiasSavingsScale:
  # Art. 76 LIRPF: la escala del ahorro no es competencia autonómica —el art. 2 del
  # Decreto Legislativo 2/2014 solo fija la escala de la base general—; se aplica la del
  # texto estatal fijado, modulada por el mínimo del art. 56.3.
  input savings_taxable_base content money
  # Art. 56.2 y 76.2.º LIRPF: parte de la base liquidable del ahorro correspondiente al
  # mínimo autonómico.
  input regional_minimum_in_savings_base content money
  internal regional_savings_scale_tax content money
  internal regional_savings_minimum_tax content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  output regional_savings_scale content list of Fiscal_math.ScaleBracket
  output regional_savings_gross_tax content money

declaration scope AsturiasGrossTax:
  # Art. 73 LIRPF: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías
  # resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y
  # 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente».
  input general_taxable_base content money
  input savings_taxable_base content money
  # Arts. 2 bis a 2 quinquies del Decreto Legislativo 2/2014: los cuatro mínimos
  # autonómicos, la misma suma que el art. 56.3 LIRPF hace con los estatales.
  input regional_taxpayer_minimum content money
  input regional_ascendants_minimum content money
  input regional_descendants_minimum content money
  input regional_disability_minimum content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  minimum_allocation_scope scope AsturiasMinimumAllocation
  general_scale_scope scope AsturiasGeneralScale
  savings_scale_scope scope AsturiasSavingsScale
  # Parte de cada base que corresponde al mínimo autonómico (art. 56.2), tal como la
  # reparte `AsturiasMinimumAllocation`, para alimentar las dos escalas.
  internal regional_minimum_in_general_base content money
  internal regional_minimum_in_savings_base content money
  output regional_personal_and_family_allowance content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```

## Decisiones de modelado

Las que la letra de los artículos no cierra y que se aplican en los bloques de abajo:

1. **Art. 56.2 — reparto continuo del mínimo.** Los tres párrafos son un solo reparto: el mínimo
   forma parte de la base general cuando esta es superior a su importe; cuando es inferior, forma
   parte de la base general por el importe de esta última y de la base del ahorro por el resto; y sin
   base liquidable general (párrafo tercero) pasa íntegro al ahorro, que es el caso extremo del
   segundo. Una base general negativa (arts. 48.a y 50.3 LIRPF) es el supuesto del párrafo tercero y
   la parte del mínimo se acota a `$0` con `Money.max`, sin condición negativa (`AGENTS.md` §1.2 y
   `ADR 003` §4.1).
2. **Art. 56.3 — el mínimo que llega es el autonómico.** `AsturiasGrossTax` suma los cuatro mínimos
   que publican W2-AS-02, W2-AS-03 y W2-AS-04, la misma suma que el art. 56.3 hace con los estatales,
   y publica `regional_personal_and_family_allowance`. El módulo no los recalcula ni comprueba que
   sean los del Decreto Legislativo 2/2014: es contrato del llamador (`ADR 003` §4.4).
3. **Art. 74.1.1.º y 2.º — cuota de la base menos cuota del mínimo.** La cuota de la base liquidable
   general es la escala aplicada a toda la base menos la escala aplicada a la parte de esa base que
   corresponde al mínimo autonómico, literalmente el número 1.º seguido del número 2.º. No se
   simplifica a la escala de la diferencia aunque el resultado coincida para una escala progresiva:
   el texto manda aplicar la escala dos veces. Los dos sumandos son importes de escala ya redondeados
   al céntimo por `Fiscal_math.ProgressiveScale`, de modo que la resta es exacta y no hay cadena en
   `decimal` (`ADR 003` §3.c.2).
4. **Art. 75 — anualidades por alimentos.** La especialidad exige tres hechos: anualidades del
   art. 7.k por importe positivo, hijos sin derecho al mínimo por descendientes del art. 58 e importe
   de las anualidades estrictamente inferior a la base liquidable general (`<`, `ADR 003` §1.1). El
   mínimo de la minoración se incrementa en 1.980 euros anuales y se recorta a la base, por la misma
   razón por la que el art. 74.1.2.º solo alcanza a «la parte de la base liquidable general
   correspondiente al mínimo». La cláusula «sin que pueda resultar negativa como consecuencia de tal
   minoración» se aplica con `Money.max of $0, (…)`, no con una condición negativa sobre otra regla.
5. **Art. 74.2 — tipo medio de gravamen.** Se divide la cuota del apartado 1 por la base liquidable
   general y se devuelve como fracción en `[0, 1]` con cuatro decimales (`Decimal.round_to_decimal`):
   los dos decimales del porcentaje que pide el precepto son cuatro de la fracción (`19,25 %` =
   `0.1925`), que es la única representación del tipo en el proyecto (`ADR 003` §3.e.2). El cociente
   no existe con base cero —ni con base negativa, donde tampoco hay cuota— y la ley no fija entonces
   ningún tipo medio: la salida es `optional of decimal` con `Absent` (`ADR 003` §3.e.4). El divisor
   está blindado con esa rama, que es la que fija la clase de entrada `zero_divisor` en los tests.
6. **Art. 75 y 74.2 — el mínimo que resta el art. 75 no altera el tipo medio.** El tipo medio se
   calcula sobre la cuota efectivamente publicada por el scope, que ya incorpora la especialidad
   cuando procede, igual que en `AndaluciaGeneralScale` y `StateGeneralScale`.
7. **Redondeo.** Todas las cuotas se obtienen de `Fiscal_math.ProgressiveScale` y su redondeo es el
   nativo de `money` en Catala 1.3.2, documentado en `src/core/fiscal_types.catala_en.md` §4: cada
   producto redondea al céntimo y la cuota es la suma de los productos ya redondeados. La cuota
   autonómica es la resta de dos importes de escala y la suma del art. 73 de dos cuotas; las tres
   operaciones son exactas sobre importes ya redondeados. La única desviación frente a la columna
   «Cuota íntegra» del art. 2 es la de un céntimo que fija el `ADR 007` §5 en las bases en que se
   acumulan las dos fracciones de céntimo de la tabla (70.000,00 → `$11,377.61` frente a 11.377,62).
8. **Art. 73 — la cuota de cada tipo de renta.** Además de la suma, `AsturiasGrossTax` publica la
   cuota de la base liquidable general y la de la del ahorro, que son las que el art. 80.2 necesita
   para diferenciar el tipo de gravamen de cada tipo de renta (`ADR 003` §3.e.5). El art. 73 no tiene
   cláusula de no negatividad y no se le añade ninguna.
9. **Sin tipos de escala propios.** La tabla se aporta como `list of Fiscal_math.ScaleBracket` y la
   aritmética es la de `Fiscal_math.ProgressiveScale`; el módulo no reimplementa ningún recorrido
   (`AGENTS.md` §1.3 y `docs/CATALA_1X_SPEC.md` §7).

Contrato de las entradas que no publica ningún ticket de la Oleada 1 ni de esta: el llamador entrega
`food_annuities_to_children` con el importe de las anualidades del art. 7.k ya calificado y
`children_entitled_to_descendants_allowance` con el hecho del art. 58 ya resuelto; los dos son datos
de la declaración, no importes que este módulo deduzca.

## 1. Reparto del mínimo personal y familiar autonómico (art. 56.2 LIRPF)

```catala
scope AsturiasMinimumAllocation:
  # Art. 56.2, párrafo primero: cuando la base liquidable general es superior al
  # importe del mínimo personal y familiar autonómico, el mínimo forma parte de ella.
  # Contrato: `general_taxable_base` es la base liquidable general del art. 50.1 LIRPF y
  # `regional_personal_and_family_allowance` el mínimo autonómico del art. 56.3.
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

  # El resto no puede exceder de la base a la que se aplica: si el mínimo supera también
  # la base del ahorro, la parte correspondiente al mínimo es toda la base. El suelo de
  # $0 cierra los dos flancos: la parte del mínimo nunca es negativa —ni cuando el resto
  # lo es, por un mínimo autonómico fuera de dominio, ni cuando la base del ahorro llega
  # negativa— y nunca supera la base positiva a la que se aplica (ADR 003 §4.1).
  definition regional_minimum_in_savings_base equals
    Money.max of ($0,
                  (Money.min of minimum_not_in_general_base, savings_taxable_base))
```

## 2. Escala del art. 2, minoración del mínimo, anualidades del art. 75 y tipo medio del art. 74.2

```catala
scope AsturiasGeneralScale:
  # Art. 2: la tabla, tramo a tramo, tal como figura en el texto fijado y con el límite de
  # cada tramo en el tramo inferior. La columna «Cuota íntegra» no se guarda: se contrasta
  # en los tests (ADR 007 §5).
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $5,257.20 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $17,707.20 -- bracket_width: Present content $15,300.00 -- applicable_rate: 14% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $33,007.20 -- bracket_width: Present content $20,400.00 -- applicable_rate: 19.2% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $53,407.20 -- bracket_width: Present content $16,592.80 -- applicable_rate: 21.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $70,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 22.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Present content $85,000.00 -- applicable_rate: 25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $175,000.00 -- bracket_width: Absent -- applicable_rate: 26% }
  ]

  # Art. 75: satisfacen anualidades por alimentos a sus hijos, los hijos no tienen derecho
  # al mínimo por descendientes y el importe de las anualidades es inferior a la base
  # liquidable general. La segunda condición se escribe como negación porque el art. 75
  # exige «sin derecho a la aplicación por estos últimos del mínimo por descendientes», no
  # porque exista un supuesto anterior que se silencie (AGENTS.md §1.2).
  definition art_75_applies equals
    food_annuities_to_children > $0
    and not children_entitled_to_descendants_allowance
    and food_annuities_to_children < general_taxable_base

  # Art. 75: el mínimo personal y familiar se incrementa en 1.980 euros anuales.
  definition food_annuities_allowance_increase equals $1,980.00

  # Art. 75: parte de la base liquidable general correspondiente al mínimo incrementado.
  # No puede exceder de la propia base, por el mismo motivo por el que el art. 74.1.2.º
  # solo alcanza a «la parte de la base liquidable general correspondiente al mínimo».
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

  # Art. 75: la escala sobre la parte de la base correspondiente al mínimo incrementado en
  # 1.980 euros.
  definition art_75_minimum_scale.scale_brackets equals regional_general_scale
  definition art_75_minimum_scale.base_amount equals art_75_minimum_subtraction_base

  # Art. 74.1.1.º y 2.º: cuota de la escala sobre la base, minorada en la cuota de la
  # escala sobre la parte de la base que corresponde al mínimo personal y familiar
  # autonómico. La resta es exacta sobre dos importes de escala ya redondeados al céntimo
  # (ADR 003 §3.c.2).
  label regional_general_gross_tax_rule_art_74_1
  definition regional_general_gross_tax equals
    base_scale.scale_gross_tax - minimum_scale.scale_gross_tax

  # Art. 75: escala aplicada separadamente a las anualidades y al resto de la base
  # liquidable general, con minoración del mínimo incrementado en 1.980 euros y «sin que
  # pueda resultar negativa como consecuencia de tal minoración».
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
  # (ADR 003 §3.e.2). El cociente no existe cuando no hay base liquidable general, y el
  # precepto no define entonces ningún tipo medio: se devuelve `Absent` en lugar de
  # inventar un valor (ADR 003 §3.e.4).
  definition regional_general_average_tax_rate equals
    if general_taxable_base <= $0 then Absent
    else
      Present content
        (Decimal.round_to_decimal of
          ((decimal of regional_general_gross_tax) / (decimal of general_taxable_base)), 4)
```

## 3. Escala del ahorro del art. 76 LIRPF

```catala
scope AsturiasSavingsScale:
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

  # Art. 76, número 2.º: la escala sobre la parte de la base correspondiente al mínimo.
  definition minimum_scale.scale_brackets equals regional_savings_scale
  definition minimum_scale.base_amount equals regional_minimum_in_savings_base

  # Art. 76, número 1.º: cuota de la escala sobre toda la base del ahorro.
  definition regional_savings_scale_tax equals base_scale.scale_gross_tax

  # Art. 76, número 2.º: cuota de la escala sobre la parte correspondiente al mínimo.
  definition regional_savings_minimum_tax equals minimum_scale.scale_gross_tax

  # Art. 76, números 1.º y 2.º: cuota de la base del ahorro, minorada en la cuota de la
  # escala sobre la parte correspondiente al mínimo. La resta es exacta sobre dos importes
  # de escala ya redondeados (ADR 003 §3.c.2).
  label regional_savings_gross_tax_rule_art_76_1
  definition regional_savings_gross_tax equals
    regional_savings_scale_tax - regional_savings_minimum_tax
```

## 4. Cuota íntegra autonómica del art. 73

```catala
scope AsturiasGrossTax:
  # Art. 56.3: el mínimo personal y familiar autonómico es la suma del mínimo del
  # contribuyente y de los mínimos por descendientes, ascendientes y discapacidad, con las
  # cuantías del Decreto Legislativo 2/2014. Cada concepto llega ya calculado por su
  # ticket (W2-AS-02, W2-AS-03 y W2-AS-04).
  definition regional_personal_and_family_allowance equals
    regional_taxpayer_minimum
    + regional_ascendants_minimum
    + regional_descendants_minimum
    + regional_disability_minimum

  # Art. 56.2: reparto del mínimo autonómico entre las dos bases liquidables.
  definition minimum_allocation_scope.general_taxable_base equals general_taxable_base
  definition minimum_allocation_scope.savings_taxable_base equals savings_taxable_base
  definition minimum_allocation_scope.regional_personal_and_family_allowance equals
    regional_personal_and_family_allowance

  definition regional_minimum_in_general_base equals
    minimum_allocation_scope.regional_minimum_in_general_base
  definition regional_minimum_in_savings_base equals
    minimum_allocation_scope.regional_minimum_in_savings_base

  # Arts. 74 y 75 sobre la base liquidable general.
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

  # Art. 73: la cuota íntegra autonómica es la suma de las cuantías resultantes de aplicar
  # los tipos de los arts. 74 y 76 a las bases liquidables general y del ahorro,
  # respectivamente.
  definition regional_general_gross_tax equals
    general_scale_scope.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    savings_scale_scope.regional_savings_gross_tax

  label regional_gross_tax_rule_art_73
  definition regional_gross_tax equals
    regional_general_gross_tax + regional_savings_gross_tax
```
