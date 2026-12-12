> Module LaRioja_tax_liability
> Using Fiscal_types

# W2-LR-16 — Cuota líquida autonómica: mínimo autonómico, deducciones del art. 77 y suelo del art. 32.16 (LIRPF 56.3, 73 y 77)

Cierre de la capa autonómica de La Rioja. `LaRiojaTaxLiability` publica las cinco magnitudes con las
que la Comunidad entrega su cuota al Modelo 100: el ajuste del mínimo personal y familiar del art. 56.3
LIRPF —la diferencia entre el mínimo autonómico del art. 31 bis de la Ley 10/2017 y el mínimo estatal
antes de la modulación—, las dos cuotas íntegras del art. 73 LIRPF con su suma, y la cuota líquida
autonómica del art. 77 LIRPF, que disminuye la cuota íntegra en el 50 por ciento de las deducciones de
los apartados 2, 3, 4 y 5 del art. 68 y en las deducciones autonómicas del art. 32 de la Ley 10/2017,
con el suelo del art. 77.2 LIRPF y el del art. 32.16 de la norma riojana.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006,
de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas) y de
`sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (`BOE-A-2017-13750`, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`, fijado en `sources/MANIFEST.json`): Ley 10/2017, de 27 de
octubre, por la que se consolidan las disposiciones legales de la Comunidad Autónoma de La Rioja en
materia de impuestos propios y tributos cedidos. Ninguno de los artículos 56, 73 y 77 LIRPF figura
entre los preceptos con redacción de efectos 1 de enero de 2027 que enumera `sources/README.md`, y la
norma riojana fijada no lleva ninguna anotación de 2027: la redacción de los ficheros de `2026/` es la
vigente durante el ejercicio 2026. Las notas de consolidación del BOE se transcriben como notas
`<small>` sin el `>` inicial con que el propio BOE las cita, porque Catala lee cualquier `>` al
principio de línea como directiva de módulo.

La cuota íntegra autonómica no se recalcula aquí: la publica `LaRioja_scale`, que aplica la escala del
art. 31 de la Ley 10/2017 y los arts. 56.2 y 73 a 76 LIRPF en `LaRiojaGrossTax` (W2-LR-01). Este
*scope* recibe esas dos cuotas ya calculadas —son los `consumes` congelados del ticket, que enlazan
cada entrada con la salida homónima de `LaRiojaGrossTax`—, las publica por separado y sumadas, y añade
lo que falta para cerrar la comunidad: la diferencia de mínimos del art. 56.3 y las dos restas del
art. 77.1 con sus dos suelos.

Las decisiones de modelado que la letra de los preceptos no cierra están razonadas al final, en
«Notas de modelado».

## 1. Texto literal del BOE

### Artículo 56 LIRPF — mínimo personal y familiar

Aplica el apartado 3, que modula el mínimo «a efectos de cálculo del gravamen autonómico»; los
apartados 1 y 2 se transcriben con él porque el apartado 3 no se lee sin ellos y porque el reparto del
mínimo entre las dos bases es el que `LaRioja_scale` ya resolvió al calcular las dos cuotas que este
módulo recibe.

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2100-2115}

#### Artículo 56. Mínimo personal y familiar.

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

- <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

### Artículo 73 LIRPF — cuota íntegra autonómica

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2630-2633}

#### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

### Artículo 77 LIRPF — cuota líquida autonómica

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2704-2723}

#### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

- <small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

- <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

- <small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5</small>

### Artículo 32.16 de la Ley 10/2017 — límite a las deducciones de los apartados 14 y 15

Es el precepto que remite el suelo de la cuota líquida autonómica a las dos deducciones de mecenazgo y
de patrimonio histórico, que llegan ya acotadas por `LaRiojaPatronageDeductionsLimit` (W2-LR-11).

{sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md, líneas 737-742}

#### 16. Límite a las deducciones de los apartados 14 y 15 anteriores e incompatibilidad.

La cuota líquida autonómica no podrá arrojar un resultado negativo como consecuencia del resultado de las operaciones derivadas de la aplicación de las deducciones recogidas en los apartados 14 y 15 de este artículo.

Las deducciones establecidas en este artículo resultarán incompatibles con el crédito fiscal a que se refiere la Ley de Mecenazgo de la Comunidad Autónoma de La Rioja, en tanto el referido crédito fiscal permanezca vigente.

## 2. El `scope` del ticket

Es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/la_rioja.json`, ticket
`W2-LR-16`; artículos: LIRPF 56.3, LIRPF 73, LIRPF 77), con su huella
`6d8238003f4dd4aa948d72770b305b4dba6d743fc8e9c37c0fb352e338c4b97a`, reproducida completa y sin
cambios. El ticket no declara sub-*scopes*: las dos cuotas íntegras del art. 73 LIRPF entran como
entradas, tal y como las enlaza el `consumes` congelado con las salidas de `LaRiojaGrossTax`.

```catala-metadata
declaration scope LaRiojaTaxLiability:
  # Arts. 73 y 74.1 LIRPF: cuota íntegra autonómica de cada tipo de renta, que calcula
  # LaRioja_scale (W2-LR-01).
  input general_base_regional_gross_tax content money
  input savings_base_regional_gross_tax content money
  # Art. 56.3 LIRPF: mínimo personal y familiar autonómico y estatal, para el ajuste del art. 56.3.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68».
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del art. 32 de la Ley 10/2017 que el contribuyente
  # aplica, cada una ya con sus límites y con las incompatibilidades resueltas por quien llama.
  input regional_deductions content list of money
  # Art. 32.16: la cuota líquida autonómica no puede resultar negativa por las deducciones de los
  # apartados 14 y 15, que llegan ya acotadas por LaRiojaPatronageDeductionsLimit (W2-LR-11).
  input patronage_and_heritage_deductions_total content money
  internal half_of_article_68_2_to_68_5_deductions content decimal
  internal regional_deductions_total content decimal
  internal regional_net_tax_liability_before_floor content decimal
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
  output regional_net_tax_liability content money
```

## 3. Implementación

```catala
scope LaRiojaTaxLiability:
  # Art. 73 LIRPF: la cuota íntegra autonómica no se recalcula aquí. La publican el art. 31 de la Ley
  # 10/2017 y los arts. 56.2 y 73 a 76 LIRPF en `LaRioja_scale.LaRiojaGrossTax` (W2-LR-01), que
  # recibe las dos bases liquidables, el mínimo autonómico y los dos datos del art. 75; las dos
  # cuantías que devuelve llegan aquí como entradas. Cada cuota se publica por separado porque el
  # art. 80.2 LIRPF las necesita para diferenciar el tipo de gravamen de cada tipo de renta
  # (ADR 003 §3.e.5).
  definition regional_general_gross_tax equals
    general_base_regional_gross_tax

  definition regional_savings_gross_tax equals
    savings_base_regional_gross_tax

  # Art. 73 LIRPF: «la suma de las cuantías resultantes de aplicar los tipos de gravamen [...] a la
  # base liquidable general y del ahorro, respectivamente». Es la suma de dos importes ya redondeados
  # al céntimo por la escala, así que la suma es exacta y no hay segundo redondeo (ADR 003 §3.c.2).
  definition regional_gross_tax equals
    general_base_regional_gross_tax + savings_base_regional_gross_tax

  # Art. 56.3 LIRPF: los mínimos de los arts. 57 a 60 LIRPF se forman «incrementados o disminuidos a
  # efectos de cálculo del gravamen autonómico en los importes que [...] hayan sido aprobados por la
  # Comunidad Autónoma». El ajuste es la diferencia con su signo y sin recorte: el art. 31 bis de la
  # Ley 10/2017 es esa aprobación y `LaRioja_minimum` (W2-LR-02) es quien la cuantifica.
  definition regional_allowance_adjustment equals
    regional_personal_and_family_allowance - state_personal_and_family_allowance

  # Art. 77.1.a): «El 50 por ciento del importe total de las deducciones previstas en los apartados
  # 2, 3, 4 y 5 del artículo 68 de esta Ley». Una deducción es una minoración: el agregado se acota
  # en $0 para que un importe fuera de dominio no la aumente (ADR 003 §4.1), y la mitad se arrastra
  # en `decimal` porque el medio céntimo no se redondea aquí: entra en el único redondeo de la cuota
  # líquida (ADR 003 §3.d.1, ADR 004 §9). El otro 50 % lo resta el art. 67.1.b) a la cuota íntegra
  # estatal (State_deductions, W1-16).
  definition half_of_article_68_2_to_68_5_deductions equals
    (decimal of (Money.max of $0, (article_68_2_to_68_5_deductions))) * 50%

  # Art. 77.1.b): «El importe de las deducciones establecidas por la Comunidad Autónoma». Cada sumando
  # se acota en $0 por la misma razón: una deducción negativa no resta de las demás ni sube la cuota
  # (ADR 003 §4.1). La lista llega con las incompatibilidades del art. 32 de la Ley 10/2017 ya
  # resueltas por el llamador (ADR 004 §2) y sin prorratear nada, porque cada *scope* de deducción ya
  # repartió su importe entre los contribuyentes con derecho (ADR 007 §18). Los apartados 14 y 15 no
  # van en esta lista: llegan aparte en `patronage_and_heritage_deductions_total`.
  definition regional_deductions_total equals
    decimal of (Money.sum of (map each amount among regional_deductions to
      (Money.max of $0, amount)))

  # Art. 77.1 LIRPF: «disminuir la cuota íntegra autonómica en la suma de: a) [...] b) [...]», con la
  # suma de los apartados 14 y 15 del art. 32 de la Ley 10/2017 —acotada ya por el 30 % de la cuota
  # íntegra y por el suelo del art. 32.16 en `LaRiojaPatronageDeductionsLimit` (W2-LR-11)— como tercer
  # sumando. Toda la cadena se arrastra en `decimal` para que la cuota líquida tenga un solo redondeo
  # (ADR 003 §3.d.1).
  definition regional_net_tax_liability_before_floor equals
    (decimal of regional_gross_tax)
      - half_of_article_68_2_to_68_5_deductions
      - regional_deductions_total
      - (decimal of (Money.max of $0, (patronage_and_heritage_deductions_total)))

  # Art. 77.1 LIRPF: la cuota líquida autonómica. La conversión a `money` es la única de la cadena y
  # se hace una sola vez, sobre el resultado ya acotado (ADR 003 §3.d.1).
  label regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability equals
    $1.00 * regional_net_tax_liability_before_floor

  # Art. 77.2 LIRPF: «El resultado de las operaciones a que se refiere el apartado anterior no podrá
  # ser negativo». El suelo se aplica en `decimal`, antes de convertir a `money`, y con una excepción
  # encadenada a la regla del apartado 1, nunca con una condición negativa que la silencie
  # (AGENTS.md §1.2).
  label non_negative_rule_art_77_2
  exception regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability
  under condition regional_net_tax_liability_before_floor < 0.00
  consequence equals $0.00
```

## 4. Notas de modelado

1. **La cuota íntegra no se recalcula: llega calculada.** El ticket congela las dos cuotas del art. 73
   LIRPF como entradas y su `consumes` las enlaza con `LaRiojaGrossTax.regional_general_gross_tax` y
   `LaRiojaGrossTax.regional_savings_gross_tax` de W2-LR-01. El *scope* no declara sub-*scope* de la
   escala y no aplica ninguna tabla: así no hay dos escalas que puedan divergir ni dos redondeos del
   mismo importe (ADR 003 §3.d.1).
2. **Art. 73: dos cuotas y su suma.** Cada cuota se publica por separado porque el art. 80.2 LIRPF las
   necesita para diferenciar el tipo de gravamen de cada tipo de renta (ADR 003 §3.e.5), y la suma es
   la cuota íntegra autonómica del precepto. Sumar dos importes legales ya redondeados al céntimo es
   exacto: no hay producto ni división encadenados sobre `money` (ADR 003 §3.c.2).
3. **Art. 56.3: el ajuste es la diferencia, con su signo y sin recorte.** El precepto no acota el
   ajuste ni lo hace depender de que la Comunidad suba el mínimo: un mínimo autonómico menor que el
   estatal devuelve un ajuste negativo, que es lo que el precepto llama «disminuidos» (ADR 003 §4.1 no
   rige aquí: no es una deducción, es una magnitud con signo).
4. **Art. 77.1.a): la mitad, acotada en `$0` y arrastrada en `decimal`.** «El 50 por ciento del importe
   total» se aplica una sola vez sobre el agregado del art. 68 ya acotado en cero. La mitad se lleva en
   `decimal` —la spec congelada declara el interno así— para que un agregado impar no pierda el medio
   céntimo antes de la resta: la invariante del ADR 004 §9 exige que la mitad autonómica más la estatal
   no se separen más de un céntimo del 50 por ciento legal.
5. **Art. 77.1.b): la lista llega resuelta y sin prorrateos pendientes.** El art. 32 de la Ley 10/2017
   declara incompatibilidades entre sus deducciones (arts. 32.11.3, 32.12.4.º, 32.14.f y 32.16, y la
   disposición adicional segunda) y el cierre no conoce las circunstancias que las excluyen: el
   llamador entrega la lista de las que el contribuyente aplica, con `$0` en las que no (ADR 004 §2).
   Tampoco divide entre contribuyentes con derecho: cada *scope* de deducción ya publicó su importe
   repartido (ADR 007 §18) y volver a dividir repartiría dos veces.
6. **Art. 32.16: el suelo llega aplicado y el *scope* solo lo obedece.** Las deducciones de los
   apartados 14 y 15 del art. 32 no van dentro de `regional_deductions`; entran en su propio campo,
   que `LaRiojaPatronageDeductionsLimit` (W2-LR-11) publica ya acotado por el 30 % de la cuota íntegra
   y por la cuota líquida disponible, que es exactamente lo que ordena el art. 32.16. Tenerlo aparte
   evita contarlo dos veces y deja el suelo donde el precepto lo pone. Aun así se acota en `$0` antes
   de restar, por la regla del suelo por sumando del ADR 003 §4.1.
7. **Art. 77.2: el suelo se modela con `label` y `exception`.** La regla del apartado 1 calcula la
   cuota líquida y la del apartado 2 la recorta a `$0` cuando el resultado sería negativo. La excepción
   se encadena a la regla con su `label` y su `under condition`, sin `not (…)` ni condición negativa
   que silencie un `Conflict` (AGENTS.md §1.2). La comparación se hace en `decimal`, antes de convertir
   a `money`, para que el punto exacto `$0.00` quede fuera de la excepción y un céntimo menos entre
   en ella.
8. **Redondeo único (ADR 003 §3.d.1, ADR 004 §10, ADR 007 §18).** Toda la cadena de la cuota líquida
   —la mitad del art. 68, la suma de la lista autonómica y el subtotal de los apartados 14 y 15— se
   arrastra en `decimal` en los tres internos que declara la spec, y la única conversión a `money` es
   la del último paso (`$1.00 * …`). Un interno en `money` entre dos operaciones redondearía dos veces
   y el Auditor lo rechazaría.
9. **Sin divisores.** El art. 77 no prorratea nada y la lista de deducciones llega ya repartida, así
   que no hay cociente que blindar con `Integer.max of (…, 1)`; los ceros que colapsan las restas son
   el de la cuota íntegra y el de cada deducción, y se prueban todos.
10. **Precondiciones del llamador (ADR 003 §4.4).** Las dos cuotas del art. 73 vienen de la escala, que
    no grava por debajo de `$0`, y el agregado del art. 68 es el de los apartados 2, 3, 4 y 5 ya con
    los límites de los arts. 69 y 70 LIRPF que cita el art. 77.1.a). Un mínimo autonómico negativo o
    un importe no redondeado al céntimo son errores de quien llama y no se corrigen aquí: el módulo
    solo acota lo que podría aumentar la cuota (notas 4, 5 y 6) y lo que la ley manda acotar (nota 7).
11. **Salidas.** `regional_allowance_adjustment`, `regional_general_gross_tax`,
    `regional_savings_gross_tax`, `regional_gross_tax` y `regional_net_tax_liability` son la interfaz
    de la comunidad: el ajuste lo consume `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11) y
    las cuatro magnitudes de cuota, `Filing_obligation_and_modelo100.ModeloStateReturn` (W1-20). Los
    tres campos `internal` no se exportan.
12. **Transcripción literal.** Los bloques de texto del ticket
    (`minimo_autonomico_56_3`, `cuota_integra_73`, `cuota_liquida_77`) apuntan, en el fragmento
    congelado, a párrafos que no son los de sus artículos —el de 56.3 es el art. 54.2 LIRPF, el de 73
    cae en los arts. 69 y 70 LIRPF y el de 77 en el art. 72 LIRPF—, así que el texto se transcribe de
    los preceptos que el *scope* implementa, con la ruta y las líneas de su bloque, como manda el
    contrato de los módulos autonómicos. Queda como duda del cierre.
