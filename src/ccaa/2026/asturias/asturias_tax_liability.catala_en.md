> Module Asturias_tax_liability
> Using Fiscal_types
> Using Asturias_scale

# W2-AS-20 — Cierre de la comunidad: cuota líquida autonómica y ajuste del mínimo (LIRPF 56.3, 73 y 77)

Cierre de la capa autonómica del Principado de Asturias, con la misma forma que el de
`Andalucia_tax_liability` (W2-AN-12) y el de `Galicia_tax_liability` (W2-GA-15). El *scope* publica
las cuatro magnitudes con las que la comunidad entrega su cuota al Modelo 100: el ajuste del mínimo
personal y familiar del art. 56.3 LIRPF —la diferencia entre el mínimo autonómico de los arts. 2 bis a
2 quinquies del Decreto Legislativo 2/2014 y el mínimo estatal antes de la modulación—, las dos cuotas
íntegras del art. 73 LIRPF y la cuota líquida autonómica del art. 77 LIRPF, que disminuye la cuota
íntegra en el 50 por ciento de las deducciones de los apartados 2, 3, 4 y 5 del art. 68 y en el importe
de las deducciones autonómicas del capítulo I del título I del Decreto Legislativo 2/2014, con el suelo
del art. 77.2.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006,
de 28 de noviembre, norma `LIRPF_35_2006` del `sources/MANIFEST.json`, commit
`688dc2066620c95c604b1d2673bcc8e1b8c5386b`, SHA-256
`37c43499c50d45cb82a18330281d91de82840cc4073a2faac854fadf1db07347`). Ninguno de los arts. 56.3, 73 y
77 figura entre los ocho preceptos que `sources/README.md` declara con redacción de efectos 1 de enero
de 2027, así que la redacción de `2026/` es la vigente durante el ejercicio 2026. Los tres bloques se
transcriben enteros, con los párrafos que cierran cada rango fijado —el apartado 2.c) del art. 72, los
arts. 74 a 76 y los arts. 78 a 80—, porque los `source_lines` del ticket los fijan así y
`scripts/check_legal_text.py` compara párrafo a párrafo contra `sources/`. Las notas de consolidación
`<small>` se transcriben como citas con viñeta (`- <small>…</small>`) y no entran en el modelo: no
abren línea con el signo de directiva, que Catala leería como una directiva de módulo y rompería el
`typecheck` global.

La cuota íntegra autonómica no se recalcula aquí: la publican el art. 2 del Decreto Legislativo 2/2014
y los arts. 56.2 y 73 a 76 LIRPF en `Asturias_scale.AsturiasGrossTax` (W2-AS-01), que este *scope*
invoca como sub-*scope* con las dos bases liquidables, el mínimo autonómico y los datos del art. 75. El
ajuste del art. 56.3 lo consume `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11) y las tres
magnitudes de cuota son `input` de `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20).

La escala que aplica el sub-*scope* es la del art. 2 del Decreto Legislativo 2/2014 y su cuota se
calcula por tramos con `Fiscal_math.ProgressiveScale`, de modo que desde la base liquidable general de
70.000,00 euros el modelo se separa un céntimo de la columna «Cuota íntegra» del BOE (11.377,61 frente
a 11.377,62). El ADR 007 §5 resuelve la divergencia a favor del cálculo por tramos para toda la
oleada, y los importes esperados de los tests de este ticket salen de ese cálculo y no de la columna
publicada.

## Decisiones de modelado

1. **El 50 por ciento del art. 77.1.a) se lleva en `decimal` y se redondea una sola vez.** La
   `catala-metadata` congelada declara la mitad, el total de las deducciones autonómicas y la cuota
   líquida previa al suelo como `decimal`, así que la cadena del art. 77.1 se compone entera en
   `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1 y `AGENTS.md` §5.4). La
   consecuencia, que los tests fijan, es que el medio céntimo de un agregado impar no se redondea
   antes de restar: una deducción de un céntimo —mitad 0,005— no minora la cuota (11.377,61 euros se
   quedan en 11.377,61) y una de tres céntimos —mitad 0,015— la minora un céntimo (11.377,60). Es la
   lectura de `Madrid_regional_settlement` (W2-M-18), la otra capa que lleva la mitad en `decimal`
   según el ADR 004 §9; `State_deductions` (W1-16) la lleva en `money`, y con un agregado impar las
   dos mitades practicadas pueden separarse un céntimo del importe legal, dentro de la cota
   `|mitad estatal + mitad autonómica − mitad legal| <= 0,01` que ese ADR fija.

2. **El suelo del art. 77.2 se modela con `label` y `exception`.** «El resultado de las operaciones a
   que se refiere el apartado anterior no podrá ser negativo» es un supuesto de hecho con su propia
   consecuencia y no una condición negativa de la regla del apartado 1: la regla base lleva
   `label regional_net_tax_liability_rule_art_77_1`, el apartado 2 la exceptúa cuando el resultado
   previo es negativo y la consecuencia es `$0`. Es la forma de `Andalucia_tax_liability` (W2-AN-12) y
   de `Galicia_tax_liability` (W2-GA-15), y `AGENTS.md` §1.2 prohíbe el `not` sobre la regla base para
   silenciar el conflicto. El resultado coincide con un acotado en `$0` porque la única consecuencia
   legal del apartado 2 es cero.

3. **Ninguna deducción fuera de dominio puede subir la cuota líquida (ADR 003 §4.1).** Los dos
   sumandos del art. 77.1 llegan del llamador: el agregado de las deducciones de los apartados 2 a 5
   del art. 68 se acota en `$0` antes de aplicarle el porcentaje, para que una mitad negativa no
   aumente la cuota, y cada elemento de `regional_deductions` se acota en `$0` por separado, para que
   una deducción negativa no reste de las demás. El acotado es por sumando y no sobre el total porque
   el precepto suma deducciones y una deducción negativa no existe; el único recorte que la ley ordena
   sobre la cuota es el suelo del apartado 2.

4. **El ajuste del art. 56.3 es una diferencia con signo y sin recorte.** El art. 56.3 forma el mínimo
   personal y familiar con los mínimos de los arts. 57 a 60 LIRPF «incrementados o disminuidos a
   efectos de cálculo del gravamen autonómico en los importes que [...] hayan sido aprobados por la
   Comunidad Autónoma», y los arts. 2 bis a 2 quinquies del Decreto Legislativo 2/2014 son esa
   aprobación. `Minimo_personal.TotalPersonalAndFamilyAllowance` publica la suma del mínimo estatal más
   este ajuste, de modo que el ajuste tiene que ser la diferencia entre el mínimo autonómico y el
   estatal para que esa suma devuelva el mínimo autonómico. El precepto admite las dos direcciones y no
   tiene cláusula de no negatividad para la diferencia, así que no se acota en `$0` (ADR 003 §4.1:
   solo se acota donde la ley lo dice); los dos sumandos son importes legales ya redondeados y la
   diferencia no encadena redondeos (ADR 003 §3.c.2).

5. **Contrato del sub-*scope*: los cuatro mínimos.** La spec congelada entrega a este cierre el mínimo
   autonómico ya sumado (`regional_personal_and_family_allowance`) y le encomienda el sub-*scope*
   `Asturias_scale.AsturiasGrossTax`, que lo recibe descompuesto en los cuatro conceptos del Decreto
   Legislativo 2/2014 (arts. 2 bis a 2 quinquies). Ese sub-*scope* los usa una sola vez, sumándolos
   para formar el mínimo total, y todas sus cuotas se calculan sobre esa suma; la descomposición no
   interviene en ningún otro cálculo. El cierre entrega por tanto el total recibido en el mínimo del
   contribuyente y `$0` en los mínimos por descendientes, ascendientes y discapacidad: conserva la suma
   al céntimo y deja las cuatro salidas idénticas a las de la descomposición real. Queda anotado como
   duda de interfaz en el cierre del ticket, porque alinear las dos interfaces congeladas —los cuatro
   mínimos como entradas del cierre— es un cambio de spec que corresponde al Planner.

6. **La lista `regional_deductions` entra con las incompatibilidades resueltas (ADR 004 §2).** Las
   deducciones autonómicas del capítulo I del título I del Decreto Legislativo 2/2014 son incompatibles
   entre sí en varios supuestos —arts. 14 bis.7, 14 duodecies.5, 14 septies.4 y 14 octies.5— y la
   elección es del contribuyente: el llamador aporta la lista de las que aplica, con `$0` en las que no
   y con los importes ya prorrateados donde la ley reparte, y este *scope* solo suma el importe del
   art. 77.1.b). No puede elegir entre incompatibles por su cuenta porque no conoce las circunstancias
   que las excluyen.

7. **Precondiciones del llamador (ADR 003 §4.4).** Las dos bases liquidables son las de los arts. 50.1
   y 50.2 LIRPF (W1-14) y la general puede llegar negativa (arts. 48.a y 50.3): el sub-*scope* la acota
   en el reparto del mínimo del art. 56.2 y `Fiscal_math.ProgressiveScale` no grava por debajo de `$0`,
   de modo que una base negativa da cuota cero y el suelo del art. 77.2 deja la cuota líquida en `$0`.
   Un mínimo autonómico negativo, un agregado de deducciones fuera de contrato o una lista con importes
   no redondeados son errores de quien llama y no se corrigen aquí: el módulo solo acota lo que podría
   aumentar la cuota (decisión 3) y lo que la ley manda acotar (decisión 2).

## Bloque fijado del art. 56.2 y 56.3 LIRPF

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

## Bloque fijado de los arts. 72 a 76 LIRPF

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

- <small>Se modifica el apartado 1, con efectos desde 1 de enero de 2011, por el art. 62.2 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).</small>

- <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2010 por el art. 68.2 de la Ley 26/2009, de 23 de diciembre. [Ref. BOE-A-2009-20765](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20765)</small>

- <small>Se modifica por la disposición final 2.9 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

- <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2009 por el art. 67.2 de la Ley 2/2008, de 23 de diciembre. [Ref. BOE-A-2008-20744](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-20744)</small>

- <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2008 por el art. 67.2 de la Ley 51/2007, de 28 de diciembre. [Ref. BOE-A-2007-22295](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-22295)</small>

###### Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

- <small>Se modifica, con efectos de 3 de abril de 2025, por la disposición final 14.3 de la Ley Orgánica 1/2025, de 2 de enero. [Ref. BOE-A-2025-76#df-14](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-76)</small>

- <small>Se modifica por el art. 1.50 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica por la disposición final 2.10 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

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

## Bloque fijado de los arts. 77 a 80 LIRPF

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

#### Sección 2.ª Determinación de la cuota líquida autonómica

###### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

- <small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

- <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

- <small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5</small>

###### Artículo 78. Tramo autonómico de la deducción por inversión en vivienda habitual.

**(Suprimido)**

- <small>Se suprime, con efectos desde el 1 de enero de 2013, por el art. 1.6 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

- <small>Se modifica por la disposición final 2.13 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

## TÍTULO VIII. Cuota diferencial

###### Artículo 79. Cuota diferencial.

La cuota diferencial será el resultado de minorar la cuota líquida total del impuesto, que será la suma de las cuotas líquidas, estatal y autonómica, en los siguientes importes:

a) La deducción por doble imposición internacional prevista en el artículo 80 de esta Ley.

b) Las deducciones a que se refieren el artículo 91.10 y el artículo 92.4 de esta Ley.

c) Las retenciones a que se refiere el apartado 11 del artículo 99 de esta Ley.

d) Cuando el contribuyente adquiera su condición por cambio de residencia, las retenciones e ingresos a cuenta a que se refiere el apartado 8 del artículo 99 de esta Ley, así como las cuotas satisfechas del Impuesto sobre la Renta de no Residentes y devengadas durante el período impositivo en que se produzca el cambio de residencia.

e) Las retenciones, los ingresos a cuenta y los pagos fraccionados previstos en esta Ley y en sus normas reglamentarias de desarrollo.

- <small>Se modifica por el art. 1.53 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2008 por el art. 1.1 del Real Decreto-Ley 2/2008, de 21 de abril. [Ref. BOE-A-2008-6994](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-6994)</small>

###### Artículo 80. Deducción por doble imposición internacional.

1\. Cuando entre las rentas del contribuyente figuren rendimientos o ganancias patrimoniales obtenidos y gravados en el extranjero, se deducirá la menor de las cantidades siguientes:

a) El importe efectivo de lo satisfecho en el extranjero por razón de un impuesto de naturaleza idéntica o análoga a este impuesto o al Impuesto sobre la Renta de no Residentes sobre dichos rendimientos o ganancias patrimoniales.

b) El resultado de aplicar el tipo medio efectivo de gravamen a la parte de base liquidable gravada en el extranjero.

## El `scope` del ticket

La `catala-metadata` es la spec congelada por el Planner (`docs/wave2_backlog/asturias.json`,
ticket `W2-AS-20`, huella
`6cec928d31003dcf4a94f49abe737e16e64cf9d94ec8e6ef9a2e961d434a212c`) y se reproduce aquí
completa y sin cambios, con la línea del sub-*scope* que el esqueleto traía comentada.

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

```catala
scope AsturiasTaxLiability:
  # Art. 73 LIRPF: la cuota íntegra autonómica es la que calculan el art. 2 del Decreto
  # Legislativo 2/2014 y los arts. 56.2 y 73 a 76 LIRPF en Asturias_scale.AsturiasGrossTax
  # (W2-AS-01), que recibe las dos bases liquidables, el mínimo autonómico y los dos datos
  # del art. 75.
  definition gross_tax_scope.general_taxable_base equals
    general_taxable_base
  definition gross_tax_scope.savings_taxable_base equals
    savings_taxable_base

  # Art. 56.3 LIRPF: el mínimo personal y familiar autonómico es la suma de los cuatro
  # conceptos de los arts. 2 bis a 2 quinquies. Este cierre recibe la suma ya hecha y el
  # sub-scope la recibe descompuesta; solo la suma interviene en las cuotas, así que el total
  # entra por el mínimo del contribuyente y los otros tres conceptos a $0, que conserva la
  # suma al céntimo (decisión 5 y nota 1).
  definition gross_tax_scope.regional_taxpayer_minimum equals
    regional_personal_and_family_allowance
  definition gross_tax_scope.regional_ascendants_minimum equals $0
  definition gross_tax_scope.regional_descendants_minimum equals $0
  definition gross_tax_scope.regional_disability_minimum equals $0

  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k) y derecho de los
  # hijos al mínimo por descendientes del art. 58. La especialidad se dispara en el sub-scope
  # de la escala, no aquí.
  definition gross_tax_scope.food_annuities_to_children equals
    food_annuities_to_children
  definition gross_tax_scope.children_entitled_to_descendants_allowance equals
    children_entitled_to_descendants_allowance

  # Art. 73: «la suma de las cuantías resultantes de aplicar los tipos de gravamen [...] a la
  # base liquidable general y del ahorro, respectivamente». Cada cuota se publica por separado
  # porque el art. 80.2 LIRPF las necesita para diferenciar el tipo de cada tipo de renta
  # (ADR 003 §3.e.5).
  definition regional_general_gross_tax equals
    gross_tax_scope.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    gross_tax_scope.regional_savings_gross_tax

  # Art. 56.3 LIRPF y arts. 2 bis a 2 quinquies: el mínimo personal y familiar del gravamen
  # autonómico se «incrementa o disminuye» respecto del estatal en los importes que aprueba la
  # Comunidad Autónoma. El ajuste es la diferencia, con su signo y sin recorte (ADR 003 §4.1).
  definition regional_allowance_adjustment equals
    regional_personal_and_family_allowance - state_personal_and_family_allowance

  # Art. 77.1.a): «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». La mitad se compone en `decimal`, como
  # fija la spec congelada, y no se redondea todavía: el medio céntimo entra en el único
  # redondeo de la cuota líquida (ADR 003 §3.d.1). El agregado es una entrada de fuera de
  # dominio y se acota en `$0`, porque una deducción negativa aumentaría la cuota en lugar de
  # disminuir la cuota íntegra (ADR 003 §4.1). El otro 50 % lo resta el art. 67.1.b) a la cuota
  # íntegra estatal (State_deductions, W1-16).
  definition regional_half_of_article_68_deductions equals
    (decimal of (Money.max of $0, (article_68_2_to_68_5_deductions))) * 50%

  # Art. 77.1.b): «El importe de las deducciones establecidas por la Comunidad Autónoma». Cada
  # sumando se acota en `$0` por la misma razón: una deducción negativa no resta de las demás ni
  # sube la cuota (ADR 003 §4.1). La suma es exacta sobre céntimos ya redondeados y se arrastra
  # en `decimal` para el único redondeo de la cuota (ADR 003 §3.c.2 y §3.d.1). La lista llega
  # con las incompatibilidades del capítulo I del título I del Decreto Legislativo 2/2014 ya
  # resueltas por el llamador (ADR 004 §2).
  definition regional_deductions_total equals
    decimal of
      (Money.sum of (map each amount among regional_deductions to
        (Money.max of $0, amount)))

  # Art. 77.1: «disminuir la cuota íntegra autonómica en la suma de: a) [...] b) [...]». La
  # resta se hace entera en `decimal`, sobre la cuota íntegra completa del art. 73.
  definition regional_net_tax_liability_before_floor equals
    (decimal of gross_tax_scope.regional_gross_tax)
      - regional_half_of_article_68_deductions
      - regional_deductions_total

  # Art. 77.1: la cuota líquida autonómica. La cadena se convierte a `money` una sola vez
  # (ADR 003 §3.d.1).
  label regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability equals
    $1.00 * regional_net_tax_liability_before_floor

  # Art. 77.2: «El resultado de las operaciones a que se refiere el apartado anterior no podrá
  # ser negativo».
  label non_negative_rule_art_77_2
  exception regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability
  under condition regional_net_tax_liability_before_floor < 0.00
  consequence equals $0
```

## Notas de modelado

1. **Contrato del sub-*scope* y de las salidas.** `gross_tax_scope` recibe las ocho entradas de
   `Asturias_scale.AsturiasGrossTax`: las dos bases liquidables (W1-14), los cuatro mínimos
   autonómicos (de los que este cierre solo conoce la suma) y los dos datos del art. 75 LIRPF. No se le
   pasa el mínimo estatal: el art. 56.3 no modula el mínimo que grava la escala autonómica, solo
   explica la diferencia entre las dos cuantías, que es lo que publica `regional_allowance_adjustment`.
   La magnitud que la cuota líquida disminuye es `gross_tax_scope.regional_gross_tax` —la suma del
   art. 73—, de modo que la resta del art. 77.1 se hace una sola vez sobre la cuota íntegra completa.
   Las cuatro salidas son la interfaz de la comunidad: las tres de cuota son `input` de
   `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20) y el ajuste lo es de
   `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11); los tres campos internos no se exportan.

2. **Redondeo del resto de la cadena (ADR 003 §3.c.2).** Las dos cuotas íntegras y el ajuste son sumas
   y restas de importes legales que el sub-*scope* devuelve al céntimo por tramo, y por tanto no
   encadenan redondeos. El único punto de redondeo de este módulo es la conversión final de
   `regional_net_tax_liability_before_floor`, que absorbe el medio céntimo del art. 77.1.a).

3. **Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0,00` exacto
   (`Test_W2AS20_Coder_Suelo_Cero_Art_77_2`), un céntimo por encima
   (`Test_W2AS20_Coder_Suelo_Cero_Un_Centimo_Por_Encima`) y un céntimo por debajo
   (`Test_W2AS20_Coder_Suelo_Cero_Por_Debajo`); el punto inferior no es una cuota líquida, sino el
   supuesto que el apartado 2 recorta.

4. **Frontera del 50 por ciento del art. 77.1.a).** El porcentaje se fija con tres casos en los que la
   mitad del agregado vale un céntimo menos que 1.000,00 euros, exactamente 1.000,00 y un céntimo más
   (`Test_W2AS20_Coder_Cincuenta_Por_Ciento_Menos_Un_Centimo`, `..._Exacto`, `..._Mas_Un_Centimo`):
   solo la mitad, y no el agregado entero, minora la cuota íntegra.

5. **Medio céntimo.** `0,01 × 50 % = 0,005` entra en el único redondeo de la cuota líquida y no minora
   nada (`Test_W2AS20_Coder_Medio_Centimo_Art_77_1_a`), mientras que `0,03 × 50 % = 0,015` minora un
   céntimo (`Test_W2AS20_Coder_Medio_Centimo_Un_Centimo_Art_77_1_a`). Es la frontera que distingue la
   cadena en `decimal` de la que redondea la mitad en `money` (ADR 004 §9).

6. **Clases de entrada del ticket.** `negative_money`: el agregado del art. 68, una deducción autonómica
   y la base liquidable general se prueban negativos. `zero_divisor`: la base liquidable general y la
   del ahorro se prueban a `$0,00`, que es el cero anticuota del reparto del art. 56.2 y del suelo del
   art. 77.2. `empty_and_singleton_list`: `regional_deductions` se prueba vacía y con un solo importe.

7. **Art. 75 encadenado.** El dato de las anualidades por alimentos entra al sub-*scope* de la escala y
   la especialidad se dispara allí: `Test_W2AS20_Coder_Anualidades_Art_75` fija la cuota de 1.698,30
   euros que resulta de aplicar la escala a las anualidades y al resto de la base con la minoración del
   mínimo incrementado en 1.980 euros, frente a los 2.072,35 de la regla general que fija
   `Test_W2AS20_Coder_Base_Dos_Mil_Sin_Anualidades`.
