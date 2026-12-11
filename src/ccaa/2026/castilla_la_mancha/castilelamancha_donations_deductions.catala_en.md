> Module CastileLaMancha_donations_deductions
> Using Fiscal_types

# W2-CM-08 — Deducciones por donaciones: cooperación internacional, investigación y desarrollo, y patrimonio cultural (arts. 10, 11 y 11 bis)

Las tres deducciones de la cuota íntegra autonómica de Castilla-La Mancha que giran alrededor de las
donaciones: la del art. 10 por las cantidades donadas a entidades sin fines lucrativos de la Ley
49/2002 dedicadas a la cooperación internacional, la lucha contra la pobreza y la ayuda a personas
con discapacidad y la exclusión social —el 15 por 100 de las donaciones, con la base acotada al 10
por 100 de la base liquidable del contribuyente—, la del art. 11 por las donaciones a la
Administración de la Junta y sus organismos y a entidades sin fines lucrativos con fines de
investigación, desarrollo científico e innovación empresarial —el 15 por 100, «hasta el límite del 10
por ciento de dicha cuota»— y la del art. 11 bis por las donaciones de bienes del patrimonio cultural,
las cantidades destinadas a su conservación, reparación y restauración y las cantidades donadas para
fines culturales del plan de mecenazgo cultural —el 15 por 100 de cada una, con la suma de las tres
bases acotada al 10 por 100 de la base liquidable y con una incompatibilidad expresa frente al
crédito fiscal de la Ley de Mecenazgo Cultural—.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`
(norma `CCAA_CASTILLA_LA_MANCHA` del `sources/MANIFEST.json`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`): líneas 405 a 413 para el art. 10, 415 a 423 para el art.
11 y 425 a 445 para el art. 11 bis. Son los bloques `source_lines` del ticket
(`donaciones_cooperacion_art_10`, `donaciones_investigacion_art_11` y
`donaciones_patrimonio_cultural_art_11_bis`). Se omiten las dos notas `<small>` de consolidación del
art. 11 bis (líneas 447 y 449) porque no forman parte del texto articulado y el intérprete de Catala
1.3.2 no admite líneas que empiecen por `>` fuera de los bloques de código: se citan aquí, como manda
`sources/README.md`, y no se reproducen.

`docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §9 se refiere a esta comunidad, pero resuelve el
art. 12 bis (residencia habitual en zonas rurales) y la exclusión del cuarto supuesto del Manual, que
no es ninguno de los artículos de este ticket: aquí mandan el texto de los arts. 10, 11 y 11 bis, las
convenciones generales del ADR 003 y el fragmento congelado por el Planner.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-08`, huella
`7db1405d6df870f1a7896133c1a7b7579efeea87a8b143e2c969ebb1b5062e01`), y se reproduce aquí completa y
sin cambios. El esqueleto no traía sub-scopes comentados.

```catala-metadata
declaration scope CastileLaManchaDevelopmentCooperationDonationsDeduction:
  # Art. 10.1: el 15 por 100 de las donaciones dinerarias efectuadas a fundaciones, ONG,
  # asociaciones de ayuda a personas con discapacidad y otras entidades sin fines lucrativos de
  # los arts. 2 y 3 de la Ley 49/2002, inscritas en los registros de Castilla-La Mancha.
  input donations_amount content money
  # Art. 10.4: «la base de la deducción [...] no podrá exceder del 10 por ciento de la base
  # liquidable del contribuyente», que el Manual de Renta 2025 identifica con la base
  # liquidable general y la del ahorro.
  input general_taxable_base content money
  input savings_taxable_base content money
  internal combined_taxable_base content money
  internal maximum_base content money
  internal limited_base content money
  internal deduction_coefficient content decimal
  output development_cooperation_donations_deduction content money

declaration scope CastileLaManchaResearchDonationsDeduction:
  # Art. 11.1: el 15 por 100 de las donaciones dinerarias a la Administración de la Junta y sus
  # organismos, o a entidades sin fines lucrativos, con fines de investigación, desarrollo
  # científico e innovación empresarial, «hasta el límite del 10 por ciento de dicha cuota».
  input donations_amount content money
  # Art. 11.1: la cuota sobre la que se mide el límite es la cuota íntegra autonómica
  # (casilla [0546] según el Manual de Renta 2025), que publica W2-CM-01.
  input regional_gross_tax content money
  internal maximum_deduction content money
  internal deduction_coefficient content decimal
  output research_donations_deduction content money

declaration scope CastileLaManchaCulturalHeritageDonationsDeduction:
  # Art. 11 bis.1: el 15 por 100 de las donaciones puras y simples de bienes del patrimonio
  # cultural de Castilla-La Mancha inscritos en el Inventario.
  input cultural_goods_donations_amount content money
  # Art. 11 bis.2: el 15 por 100 de las cantidades destinadas a la conservación, reparación y
  # restauración de esos bienes.
  input conservation_amounts_paid content money
  # Art. 11 bis.3: el 15 por 100 de las cantidades donadas para fines culturales del plan de
  # mecenazgo cultural de Castilla-La Mancha.
  input cultural_patronage_donations_amount content money
  # Art. 11 bis.4: la suma de las bases de los tres apartados no puede exceder del 10 por 100 de
  # la base liquidable del contribuyente (general y del ahorro, según el Manual de Renta 2025).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 11 bis.5: las deducciones son incompatibles con el crédito fiscal de la Ley de
  # Mecenazgo Cultural de Castilla-La Mancha mientras esté vigente y se haya aplicado.
  input cultural_patronage_tax_credit_applied content boolean
  internal combined_taxable_base content money
  internal total_bases content money
  internal maximum_base content money
  internal limited_bases content money
  internal deduction_coefficient content decimal
  internal cultural_heritage_deduction_before_credit content money
  output cultural_heritage_donations_deduction content money
```

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **El 15 por 100 es un producto único sobre la base ya acotada.** Los tres artículos aplican un
   solo tipo del 15 por 100 a una base que la ley nombra —las donaciones del art. 10, las del art. 11
   y cada una de las tres bases del art. 11 bis—, de modo que hay un único producto y un único
   redondeo al céntimo (ADR 003 §3.d.1). El coeficiente se arrastra en `decimal`
   (`deduction_coefficient`) y no se convierte a `money` antes de multiplicar.
2. **El tope del 10 por 100 de los arts. 10.4 y 11 bis.4 recae sobre la base, no sobre la
   deducción.** El art. 10.4 dice «la base de la deducción a la que refieren los apartados
   anteriores [...] no podrá exceder del 10 por ciento de la base liquidable del contribuyente» y el
   art. 11 bis.4 habla de «la suma de las bases de las deducciones establecidas en los apartados 1, 2
   y 3»: en los dos casos lo que se acota es la cantidad que se toma como base del 15 por 100, no el
   importe de la deducción ya calculado. El art. 11.1, en cambio, dice «el 15 por ciento, hasta el
   límite del 10 por ciento de dicha cuota», y ahí el tope cierra el importe de la deducción (nota
   5).
3. **La comparación con el 10 por 100 se hace en `decimal` (ADR 003 §3.a).** Es una condición del
   tipo «X supera el N % de Y» —«no podrá exceder»— y compararla en `money` desplazaría el umbral un
   céntimo, porque el producto `base liquidable × 10%` redondea antes de comparar. El importe que se
   aplica cuando el tope muerde es, eso sí, el 10 por 100 en `money` (`maximum_base`), que es una
   magnitud legal en euros (ADR 003 §3.b).
4. **La base liquidable del contribuyente es la suma de la general y la del ahorro.** El art. 10.4 y
   el art. 11 bis.4 hablan de «la base liquidable del contribuyente», y el Manual de Renta 2025
   concreta el límite sobre la base liquidable general y la del ahorro; el fragmento congelado
   recibe las dos por separado y las suma en `combined_taxable_base`. La suma es exacta en `money`,
   sin redondeo intermedio (ADR 003 §3.b), y conserva el signo de una base negativa (arts. 48.a y
   50.3 LIRPF, ADR 003 §4.1): una base liquidable negativa no genera un tope negativo, porque el tope
   se acota en `$0`.
5. **«Dicha cuota» es la cuota íntegra autonómica completa (art. 73 LIRPF).** El art. 11.1 abre la
   frase con «de la cuota íntegra autonómica del impuesto» y cierra el importe «hasta el límite del 10
   por ciento de dicha cuota», así que el tope se mide sobre la cuota íntegra autonómica entera —la
   que publica `CastileLaManchaGrossTax` de W2-CM-01 como `regional_gross_tax`—, no sobre una base
   liquidable ni sobre una cuota líquida. Los dos lados del tope son importes legales en `money`, de
   modo que se comparan con `Money.min` y no en `decimal` (ADR 003 §3.b), igual que en el art. 110-6
   aragonés.
6. **Suelo en `$0` en la salida, no en la base (ADR 003 §4.1).** Una deducción en cuota es una
   minoración y su importe nunca es negativo, pero el suelo recae sobre la deducción y no sobre la
   base: «afecta a la deducción, no a la base» (ADR 003 §4.1, que remite a la conservación del signo
   de los arts. 48.a y 50.3 LIRPF). Por eso las tres bases del art. 11 bis se suman con su signo
   algebraico —una base negativa es dato fuera de dominio del llamador, ADR 003 §4.4, y compensa a
   las otras dos, como una base liquidable negativa compensa a la positiva— y la acotación en `$0`
   se aplica una sola vez, al importe de la deducción (y al tope, que tampoco puede ser negativo).
7. **El art. 11 bis.4 se comprueba sobre la suma de las tres bases.** El precepto lo dice con todas
   las letras («la suma de las bases [...] no podrá exceder»), y por eso las tres se acumulan en
   `total_bases` antes de aplicar el tope. Como los tres apartados aplican el mismo 15 por 100, el
   importe es el mismo que el de repartir el tope a prorrata entre las tres: `15 % × min(suma; tope)`
   coincide con `15 % × suma` recortado en la misma proporción, y la lectura de un solo producto
   ahorra un segundo redondeo (ADR 003 §3.d.1). El módulo no necesita por eso un factor de reparto.
8. **La incompatibilidad del art. 11 bis.5 se modela como regla base más excepción positiva.** La
   deducción del artículo se concede en la regla base y el crédito fiscal aplicado la retira en una
   excepción cuya condición es positiva (`cultural_patronage_tax_credit_applied`), sin ningún `not`
   delante del hecho del llamador (AGENTS.md §1.2 y ADR 003 §4.3). El crédito de la Ley de Mecenazgo
   Cultural no es una deducción del IRPF: no puede expresarse como `incompatibilities` —que exige
   `<scope>.<salida>`—, así que entra como hecho acreditado y el módulo no lo reconstruye. La nota del
   backlog pide además que «en tanto el referido crédito fiscal permanezca vigente» no se modele: la
   vigencia del crédito es del llamador, que declara `true` solo cuando lo ha aplicado.
9. **La calificación de la entidad donataria y el período impositivo son datos del llamador.** La
   condición de entidad sin fines lucrativos de los arts. 2 y 3 de la Ley 49/2002, la inscripción en
   los registros de Castilla-La Mancha, el depósito de cuentas en el Registro de Fundaciones del art.
   10.2, los fines de investigación o culturales y la certificación acreditativa de la efectividad de
   la aportación de los arts. 10.3 y 11.2 son hechos del expediente, no importes: el llamador declara
   en cada entrada de donaciones solo las cantidades que ya los cumplen (ADR 003 §4.2). Que la
   donación se haya efectuado «durante el período impositivo» viaja en el mismo hecho acreditado.
10. **El módulo no divide: no hay divisor que proteger.** Los tres artículos no prorratean la
    deducción entre cotitulares, no la reparten por meses ni por miembros de una unidad familiar, así
    que no hace falta la guarda `Integer.max of (…, 1)` ni la acotación de ninguna fracción en `[0,
    1]` (ADR 003 §3.e.2). Los ceros que pueden colapsar los productos son los de las bases de la
    deducción y la del tope del art. 11.1, y los dos se prueban.
11. **Los tres *scopes* se calculan por separado.** Los arts. 10, 11 y 11 bis no se declaran
    incompatibles entre sí —la única incompatibilidad del bloque es la del art. 11 bis.5 con el
    crédito fiscal, que no es una deducción del IRPF—, y el art. 13.3 de la Ley 8/2013 no los
    alcanza: cada *scope* publica su importe y la articulación entre deducciones autonómicas es del
    ticket de cierre de la comunidad (ADR 003 §4.3).
12. **Los dos tipos son umbrales de frontera, no importes fijos.** El 15 por 100 y el 10 por 100 se
    prueban en el céntimo en que el producto cruza su importe redondo y en el céntimo en que el tope
    empieza a morder; los importes que no se comparan (las donaciones, las bases) solo se prueban en
    `$0` y `$0.01`.

## Texto literal

###### Artículo 10. Deducción por cantidades donadas para la cooperación internacional al desarrollo y a las entidades para la lucha contra la pobreza, la exclusión social y la ayuda a personas con discapacidad.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica el 15 por ciento de las donaciones dinerarias efectuadas durante el período impositivo, destinadas a fundaciones, organizaciones no gubernamentales, asociaciones de ayuda a personas con discapacidad y otras entidades, siempre que estas tengan la consideración de entidades sin fines lucrativos de conformidad con lo establecido en los artículos 2 y 3 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, que dentro de sus fines principales estén la cooperación internacional, la lucha contra la pobreza y la ayuda a personas con discapacidad y la exclusión social y que se hallen inscritas en los registros correspondientes de la Comunidad Autónoma de Castilla-La Mancha.

2\. En el caso de las fundaciones, será preciso que además de su inscripción en el Registro de Fundaciones de Castilla-La Mancha, rindan cuentas al órgano de Protectorado correspondiente y que este haya ordenado su depósito en el Registro de Fundaciones.

3\. La efectividad de la aportación efectuada deberá acreditarse mediante certificación del órgano competente de la entidad donataria.

4\. La base de la deducción a la que refieren los apartados anteriores del presente artículo, no podrá exceder del 10 por ciento de la base liquidable del contribuyente.

###### Artículo 11. Deducción por donaciones con finalidad en investigación y desarrollo científico e innovación empresarial.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica del impuesto el 15 por ciento, hasta el límite del 10 por ciento de dicha cuota, de las donaciones dinerarias efectuadas durante el período impositivo a favor de cualquiera de las siguientes entidades:

a) La Administración de la Junta de Comunidades de Castilla-La Mancha y los organismos y entidades públicas dependientes de la misma cuya finalidad sea la investigación y el desarrollo científico y la innovación empresarial.

b) Las entidades sin fines lucrativos a que se refieren los artículos 2 y 3 de la Ley 49/2002, de 23 de diciembre, siempre que entre sus fines principales se encuentren la investigación y el desarrollo científico y la innovación empresarial y se hallen inscritas en los registros correspondientes de la Comunidad Autónoma de Castilla-La Mancha.

2\. La efectividad de la aportación efectuada deberá acreditarse mediante certificación de la entidad donataria.

###### Artículo 11 bis. Deducciones por donaciones de bienes culturales y contribuciones a favor de la conservación, reparación y restauración de bienes pertenecientes al patrimonio cultural de Castilla-La Mancha, y para fines culturales, incluidos en el plan de mecenazgo cultural de Castilla-La Mancha.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica del impuesto, el 15% de las donaciones puras y simples efectuadas durante el período impositivo de bienes que, formando parte del patrimonio cultural de Castilla-La Mancha, se encuentren inscritos en el Inventario del Patrimonio Cultural de Castilla-La Mancha, de acuerdo con la Ley 4/2013, de 16 de mayo, de Patrimonio Cultural de Castilla-La Mancha, siempre que se realicen a favor de cualquiera de las siguientes entidades:

a) La Junta de Comunidades de Castilla-La Mancha y las Corporaciones Locales de la Región, así como las Entidades Públicas de carácter cultural dependientes de cualquiera de ellas.

b) Las universidades que desarrollen su actividad docente e investigadora en el territorio de la Región, los Centros de Investigación y los Centros Superiores de Enseñanzas Artísticas de la Región.

c) Las Entidades sin fines lucrativos reguladas en los apartados a) y b) del artículo 2 de la Ley 49/2002, de 23 de diciembre, de Régimen Fiscal de las Entidades sin Fines Lucrativos y de los Incentivos Fiscales al Mecenazgo, siempre que persistan fines de naturaleza exclusivamente cultural y se hallen inscritas en los correspondientes registros de Castilla-La Mancha.

2\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica del impuesto, el 15 por ciento de las cantidades destinadas a la conservación, reparación y restauración de bienes pertenecientes al patrimonio cultural de Castilla-La Mancha, inscritos en el Inventario del Patrimonio Cultural de Castilla-La Mancha.

3\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica del impuesto, el 15 por ciento de las cantidades donadas para fines culturales establecidos en la Ley de Mecenazgo Cultural de Castilla-La Mancha, realizadas a las entidades que se establecen en el artículo 3.1 de dicha ley, incluidos en el plan de mecenazgo cultural de Castilla-La Mancha.

4\. La suma de las bases de las deducciones establecidas en los apartados 1, 2 y 3 no podrá exceder del 10 por ciento de la base liquidable del contribuyente.

5\. Las deducciones establecidas en este artículo resultarán incompatibles con el crédito fiscal a que se refiere la Ley de Mecenazgo Cultural de Castilla-La Mancha, en tanto el referido crédito fiscal permanezca vigente.

Las dos notas de consolidación que acompañan al art. 11 bis en el texto fijado —su adición por la
disposición final 1.1 de la Ley 9/2019, de 13 de diciembre, y sus efectos para los períodos
impositivos que se inicien a partir del 1 de enero de 2020— son historial de reformas y no texto
articulado, así que se excluyen citándolas (`sources/README.md`, notas 8 y 12).

## Implementación

```catala
scope CastileLaManchaDevelopmentCooperationDonationsDeduction:
  # Art. 10.1: el 15 por 100 de las donaciones dinerarias (nota 1). El coeficiente se queda en
  # `decimal` hasta el producto final.
  definition deduction_coefficient equals 15%

  # Art. 10.4: «la base liquidable del contribuyente» es la suma de la general y la del ahorro
  # (nota 4). Suma exacta en `money` (ADR 003 §3.b), sin redondeo intermedio y con el signo de una
  # base negativa conservado (arts. 48.a y 50.3 LIRPF).
  definition combined_taxable_base equals
    general_taxable_base + savings_taxable_base

  # Art. 10.4: el 10 por 100 de la base liquidable es un importe legal en `money` (ADR 003 §3.b),
  # acotado en `$0` porque una base liquidable negativa no puede generar un tope negativo (nota 6).
  definition maximum_base equals
    Money.max of $0, (combined_taxable_base * 10%)

  # Art. 10.1 y 10.4: la base de la deducción es la donación y «no podrá exceder del 10 por ciento de
  # la base liquidable». La comparación se hace en `decimal` (ADR 003 §3.a y nota 3) y, cuando el
  # tope muerde, la base aplicada es el 10 por 100 ya redondeado al céntimo (nota 2). El suelo en
  # `$0` deja en cero una donación negativa, que no puede restar de la cuota (ADR 003 §4.1).
  definition limited_base equals
    if (decimal of donations_amount) > ((decimal of combined_taxable_base) * 10%) then
      maximum_base
    else Money.max of $0, donations_amount

  # Art. 10.1: el 15 por 100 de la base acotada, un solo producto y un solo redondeo al céntimo
  # (ADR 003 §3.d.1 y nota 1); la deducción es una minoración y nunca negativa (ADR 003 §4.1).
  definition development_cooperation_donations_deduction equals
    Money.max of $0, (limited_base * deduction_coefficient)
```

```catala
scope CastileLaManchaResearchDonationsDeduction:
  # Art. 11.1: el 15 por 100 de las donaciones dinerarias a las entidades de las letras a) y b)
  # (nota 1).
  definition deduction_coefficient equals 15%

  # Art. 11.1: «hasta el límite del 10 por ciento de dicha cuota». «Dicha cuota» es la cuota íntegra
  # autonómica completa del art. 73 LIRPF (nota 5); el límite es un importe legal en `money` y se
  # acota en `$0` porque una cuota negativa está fuera de dominio del llamador y no puede producir un
  # tope negativo (ADR 003 §4.1 y §4.4).
  definition maximum_deduction equals
    Money.max of $0, (regional_gross_tax * 10%)

  # Art. 11.1: el 15 por 100 de la donación, un solo producto y un solo redondeo (ADR 003 §3.d.1), y
  # el importe cerrado «hasta el límite» del 10 por 100 de la cuota. Los dos lados del tope son
  # importes de la ley y se comparan en `money` con `Money.min` (ADR 003 §3.b y nota 5); la deducción
  # nunca es negativa (ADR 003 §4.1).
  definition research_donations_deduction equals
    Money.max of $0,
      (Money.min of (donations_amount * deduction_coefficient), (maximum_deduction))
```

```catala
scope CastileLaManchaCulturalHeritageDonationsDeduction:
  # Art. 11 bis.1 a 11 bis.3: el mismo 15 por 100 para las tres bases del artículo (nota 1).
  definition deduction_coefficient equals 15%

  # Art. 11 bis.4: «la base liquidable del contribuyente» del tope es la suma de la general y la del
  # ahorro (nota 4), en `money` y sin redondeo intermedio (ADR 003 §3.b).
  definition combined_taxable_base equals
    general_taxable_base + savings_taxable_base

  # Art. 11 bis.1 a 11 bis.3: la suma algebraica de las tres bases, con el signo de una base negativa
  # conservado (arts. 48.a y 50.3 LIRPF). El suelo en `$0` del ADR 003 §4.1 recae sobre la deducción,
  # no sobre la base, así que no se acota ningún sumando (nota 6).
  definition total_bases equals
    cultural_goods_donations_amount
    + conservation_amounts_paid
    + cultural_patronage_donations_amount

  # Art. 11 bis.4: el 10 por 100 de la base liquidable, importe legal en `money` y acotado en `$0`
  # (ADR 003 §3.b y §4.1).
  definition maximum_base equals
    Money.max of $0, (combined_taxable_base * 10%)

  # Art. 11 bis.4: «la suma de las bases [...] no podrá exceder del 10 por ciento de la base
  # liquidable»; la comprobación se hace sobre la suma (nota 7) y en `decimal` (ADR 003 §3.a y nota
  # 3), y la base aplicada cuando muerde es el 10 por 100 ya en `money`.
  definition limited_bases equals
    if ((decimal of total_bases)) > ((decimal of combined_taxable_base) * 10%) then
      maximum_base
    else total_bases

  # Art. 11 bis.1 a 11 bis.4: el 15 por 100 de la suma de bases acotada, con un solo producto y un
  # solo redondeo (ADR 003 §3.d.1 y nota 7), y nunca negativo (ADR 003 §4.1).
  definition cultural_heritage_deduction_before_credit equals
    Money.max of $0, (limited_bases * deduction_coefficient)

  # Art. 11 bis.1 a 11 bis.4: regla base de la deducción, antes de la incompatibilidad del apartado
  # 5 (nota 8).
  label cultural_heritage_deductions_art_11_bis
  definition cultural_heritage_donations_deduction equals
    cultural_heritage_deduction_before_credit

  # Art. 11 bis.5: «resultarán incompatibles con el crédito fiscal [...] en tanto el referido crédito
  # fiscal permanezca vigente». El hecho es del llamador y entra con una condición positiva, sin
  # ningún `not` (AGENTS.md §1.2 y ADR 003 §4.3): aplicado el crédito, la deducción autonómica del
  # artículo es cero.
  label cultural_patronage_tax_credit_incompatibility_art_11_bis_5
  exception cultural_heritage_deductions_art_11_bis
  definition cultural_heritage_donations_deduction
  under condition cultural_patronage_tax_credit_applied
  consequence equals $0
```
