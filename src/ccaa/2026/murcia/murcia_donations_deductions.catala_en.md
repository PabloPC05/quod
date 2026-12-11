> Module Murcia_donations_deductions
> Using Fiscal_types

# W2-MU-05 — Deducciones por donativos al mecenazgo cultural, a la investigación biosanitaria y por donación de bienes del patrimonio cultural

Las tres deducciones del apartado Dos del artículo 1 del texto refundido murciano comparten forma:
un porcentaje único sobre una base que el propio precepto define. La donación dineraria al mecenazgo
cultural y la donación dineraria a la investigación biosanitaria van al 50 por 100, minorada la base
en lo que el contribuyente deduzca en la cuota estatal por el mismo donativo; la donación de bienes
inscritos en el Inventario del Patrimonio Cultural de la Región de Murcia va al 15 por 100 sobre el
valor contable del bien —o, en su defecto, el del Impuesto sobre el Patrimonio—, con el valor normal
en el mercado como techo. Las tres son incompatibles con el crédito fiscal del artículo 12 de la Ley
de Mecenazgo de la Región de Murcia mientras ese crédito esté vigente.

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md`
(`BOE-A-2011-10542`, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`, fijado en
`sources/MANIFEST.json`), líneas 159 a 211: Decreto Legislativo 1/2010, de 5 de noviembre, por el que
se aprueba el texto refundido de las disposiciones legales vigentes en la Región de Murcia en materia
de tributos cedidos y tasas regionales. Se copia el apartado Dos completo —sus cinco números— porque
el ticket lo fija entero; el apartado 5, sobre la certificación de la entidad beneficiaria, se
transcribe como contexto y no se modela (nota 7). `sources/README.md` confirma que el fichero está
consolidado a 2026-01-01 y el precepto no lleva redacción con efectos 1 de enero de 2027
(AGENTS.md §5.10).

Decisiones de modelado que la letra del apartado no cierra y que se aplican aquí:

1. **El 50 por 100 y el 15 por 100 son un producto único sobre la base de la deducción.** «El importe
   a deducir será el 50 % de las cantidades donadas» (números 1.a y 2.a) y «el 15 % de las donaciones
   puras y simples [...] de bienes» (número 3) describen una sola magnitud, de modo que cada *scope*
   multiplica una vez. El tipo entra como fracción `50%` / `15%`, en `[0, 1]` (ADR 003 §3.e.2), la
   cadena se arrastra en `decimal` y se convierte a `money` una sola vez con `$1.00 * (…)`
   (ADR 003 §3.c.1 y §3.d.1, AGENTS.md §5.4).

2. **La base de la deducción se minora en la base de la deducción estatal, y la minoración se hace en
   `money` antes de pasar a `decimal` (números 1.d y 2.d).** «La base de deducción autonómica se
   minorará en las cantidades que constituyan la base de deducción en aquellas»: son dos importes
   legales que se restan, y la resta `money − money` es exacta al céntimo (ADR 003 §3.b), sin
   redondeo que arrastrar. El resultado se acota en `$0` porque una base de deducción negativa —el
   contribuyente declara una base estatal mayor que lo donado— no deja cantidad que deducir
   (ADR 003 §4.1 y §4.4) y se convierte después a `decimal`, que es como la publica el contrato
   congelado. La minoración es del número 1.d y del 2.d, no del 3: el número 3 no remite a la
   deducción estatal por donativos.

3. **El valor del bien donado: valor contable y, «en su defecto», valor del Impuesto sobre el
   Patrimonio (número 3, párrafo segundo).** La base es «el valor contable que tuviesen los bienes
   donados en el momento de la transmisión y, en su defecto, el valor determinado conforme a las
   normas del impuesto sobre el patrimonio». El llamador entrega los dos valores y el módulo toma el
   contable cuando es positivo y el patrimonial cuando no lo es: el cero es la forma en que el
   llamador declara que no hay valor contable, porque `sources/` no fija ninguna regla de valoración
   contable que el módulo pueda aplicar (ADR 003 §4.2). Los dos se acotan en `$0` antes de elegir,
   para que un valor negativo fuera de dominio no elija una rama ni reste cuota (ADR 003 §4.1).

4. **El valor normal en el mercado es un techo de la base, no de la deducción (número 3, párrafo
   tercero).** «El valor determinado de acuerdo con lo dispuesto en el apartado anterior tendrá como
   límite máximo el valor normal en el mercado del bien o derecho transmitido». El techo acota la
   base antes de aplicar el 15 por 100, así que la comparación es `money` con `money` y se resuelve
   con `Money.min` (ADR 003 §3.b): son dos importes legales, no un importe frente a un porcentaje.

5. **La incompatibilidad con el crédito fiscal se resuelve con el hecho del llamador, sin `label` ni
   `exception` (número 4).** «Las deducciones establecidas en este artículo resultarán incompatibles
   con el crédito fiscal a que se refiere el artículo 12 de la Ley de Mecenazgo [...] en tanto el
   referido crédito fiscal permanezca vigente»: el crédito no es una deducción del Impuesto ni una
   magnitud de `sources/`, y el contrato congelado lo recibe como `regional_patronage_tax_credit_applied`.
   Cada *scope* devuelve `$0` cuando el contribuyente lo aplica y calcula la deducción cuando no. Es
   una condición positiva sobre la salida —no un `not cond_B` que silencie un `Conflict`
   (AGENTS.md §1.2)— y no hay dos reglas que puedan concurrir sobre la misma salida, así que no hay
   excepción que encadenar (ADR 003 §4.3).

6. **Suelo en `$0` en cada salida, por separado (ADR 003 §4.1).** Una donación negativa, una base
   estatal negativa, un valor contable negativo o un valor de mercado negativo están fuera de dominio
   del llamador y no pueden producir una minoración de cuota negativa: cada uno de los tres importes
   se acota en `$0` en su propio cálculo y la salida se acota otra vez tras el producto. La deducción
   es una minoración y nunca suma a la cuota.

7. **La calificación de la entidad, el destino de la donación y la certificación son hechos del
   llamador (números 1.b, 1.c, 2.b, 2.c, 3.a a 3.c y 5).** Las listas de entidades beneficiarias —los
   titulares de proyectos del artículo 3 de la Ley de Mecenazgo murciana, la Comunidad Autónoma y sus
   entidades dependientes y universidades públicas, las entidades sin fines lucrativos de los arts. 2
   y 3 de la Ley 49/2002 inscritas en los registros murcianos, las corporaciones locales, las
   universidades y centros de investigación de la región— y el destino de las cantidades a la
   protección del patrimonio cultural o a la investigación biosanitaria son condiciones del
   expediente, no importes: el llamador declara en cada entrada solo las donaciones que ya las
   cumplen (ADR 003 §4.2). El número 5 impone que la efectividad se justifique con una certificación
   de la entidad beneficiaria con unos datos tasados; es un deber de acreditación, no una magnitud de
   la deducción, y ningún precepto fijado convierte su falta en una reducción del importe: entra en
   el mismo hecho acreditado.

8. **Ninguno de los tres *scopes* divide, así que no hay divisor que blindar.** El apartado Dos no
   prorratea la deducción entre cotitulares, ni por meses, ni por miembros de la unidad familiar: no
   hace falta la guarda `Integer.max of (…, 1)`. Los ceros que pueden colapsar los productos son el de
   la base de la deducción (donación, o donación menos base estatal) y el del valor del bien, y los dos
   se prueban en `$0` y `$0.01`.

9. **Ninguna de las tres deducciones tiene tope en euros ni en porcentaje de la cuota.** El texto
   fijado del apartado Dos no fija límite a la deducción —el número 3 solo topa la base con el valor
   de mercado—, así que el módulo no inventa un límite (ADR 003 §4.2) y la aplicación a la cuota
   líquida autonómica, la suma con las demás deducciones y su límite son del ticket de cierre de la
   comunidad.

10. **Ningún apartado de ADR que nombra Murcia resuelve este apartado.** El ADR 006 §7 trata el
    prorrateo de la deducción por hijo a cargo del apartado Cuatro y el §8 el tramo autonómico de la
    deducción por inversión en vivienda habitual de la disposición transitoria cuarta; el apartado Dos
    no tiene ambigüedad propia y se modela con la letra del BOE y las convenciones del ADR 003.

## Los `scopes` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/murcia.json`, ticket
`W2-MU-05`, huella `e57f4d99ab2ae407549294d58f8d4eb17129d1f8406ead8ce4bc073b3fad267a`). No se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope MurciaCulturalPatronageDonationDeduction:
  # Art. 1.Dos.1.a): «El importe a deducir será el 50 % de las cantidades donadas» en
  # donaciones dinerarias puras y simples destinadas a la protección del patrimonio
  # cultural de la Región de Murcia o a la promoción de actividades culturales,
  # artísticas, sociales, científico-tecnológicas y medioambientales.
  input donations_to_cultural_patronage content money
  # Art. 1.Dos.1.d): la base se minora en las cantidades que constituyan base de la
  # deducción estatal por donativos del art. 68.3 LIRPF.
  input state_donation_deduction_base content money
  # Art. 1.Dos.4: la deducción es incompatible «con el crédito fiscal a que se refiere el
  # artículo 12 de la Ley de Mecenazgo de la Comunidad Autónoma de la Región de Murcia, en
  # tanto el referido crédito fiscal permanezca vigente». El crédito no es una deducción
  # del Impuesto: entra como hecho del llamador (duda D-9).
  input regional_patronage_tax_credit_applied content boolean
  internal deductible_base content decimal
  internal coefficient content decimal
  output cultural_patronage_donation_deduction content money

declaration scope MurciaBiosanitaryResearchDonationDeduction:
  # Art. 1.Dos.2.a): «El importe a deducir será el 50 % de las cantidades donadas» cuando
  # el destino sea la investigación biosanitaria a que se refiere la Ley 4/1994, de 26 de
  # julio, de Salud de la Región de Murcia.
  input donations_to_biosanitary_research content money
  # Art. 1.Dos.2.d): minoración por la base de la deducción estatal del art. 68.3 LIRPF.
  input state_donation_deduction_base content money
  # Art. 1.Dos.4: incompatibilidad con el crédito fiscal de la Ley de Mecenazgo.
  input regional_patronage_tax_credit_applied content boolean
  internal deductible_base content decimal
  internal coefficient content decimal
  output biosanitary_research_donation_deduction content money

declaration scope MurciaCulturalHeritageAssetDonationDeduction:
  # Art. 1.Dos.3: «el 15 % de las donaciones puras y simples efectuadas durante el período
  # impositivo de bienes» inscritos en el Inventario del Patrimonio Cultural de la Región
  # de Murcia. La base es «el valor contable que tuviesen los bienes donados en el momento
  # de la transmisión» y, en su defecto, el valor del Impuesto sobre el Patrimonio, con el
  # límite del valor normal en el mercado.
  input donated_asset_book_value content money
  input donated_asset_patrimonial_value content money
  input donated_asset_market_value content money
  # Art. 1.Dos.4: incompatibilidad con el crédito fiscal de la Ley de Mecenazgo.
  input regional_patronage_tax_credit_applied content boolean
  internal book_or_patrimonial_value content money
  internal deductible_base content money
  internal coefficient content decimal
  output cultural_heritage_asset_donation_deduction content money
```

## Artículo 1, apartado Dos — Deducciones por donaciones

Dos. Deducciones por donaciones.

1\. De acuerdo con lo establecido en el artículo 46.1.c) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se establece una deducción en la cuota íntegra autonómica por las donaciones dinerarias puras y simples efectuadas durante el período impositivo, de acuerdo con las siguientes condiciones:

a) El importe a deducir será el 50 % de las cantidades donadas.

b) Las donaciones deberán realizarse a favor de cualquiera de los titulares de los proyectos que reciben aportaciones del mecenas recogidos en el artículo 3 de la Ley de Mecenazgo de la Región de Murcia.

c) En todo caso, las cantidades donadas deberán tener como destino la protección del patrimonio cultural de la Región de Murcia o la promoción de actividades culturales, artísticas, sociales, científico-tecnológicas y medioambientales.

d) En el caso de que por las cantidades donadas el contribuyente aplique las deducciones estatales por donativos previstas en la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas, la base de deducción autonómica se minorará en las cantidades que constituyan la base de deducción en aquellas.

2\. De acuerdo con lo establecido en el artículo 46.1.c) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se establece una deducción en la cuota íntegra autonómica por las donaciones dinerarias puras y simples efectuadas durante el período impositivo, de acuerdo con las siguientes condiciones:

a) El importe a deducir será el 50 % de las cantidades donadas.

b) En todo caso, las cantidades donadas deberán tener como destino la investigación biosanitaria a que se refiere la Ley 4/1994, de 26 de julio, de Salud de la Región de Murcia.

c) Las donaciones deberán realizarse a favor de cualquiera de las siguientes entidades:

1.º) La Comunidad Autónoma de la Región de Murcia, así como las entidades dependientes del sector público autonómico que ejerzan la actividad reseñada en la letra b). A estos efectos, se incluye a las universidades públicas de la Comunidad Autónoma de la Región de Murcia.

2.º) Las entidades sin fines lucrativos a que se refieren los artículos 2 y 3 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, siempre que entre sus fines principales se encuentre alguno de los reseñados en la letra b) y se hallen inscritas en los registros correspondientes de la Comunidad Autónoma de la Región de Murcia.

d) En el caso en que por las cantidades donadas el contribuyente aplique las deducciones estatales por donativos previstas en la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas, la base de deducción autonómica se minorará en las cantidades que constituyan la base de deducción en aquellas.

3\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica del impuesto el 15 % de las donaciones puras y simples efectuadas durante el período impositivo de bienes que, formando parte del patrimonio cultural de la Comunidad Autónoma de la Región de Murcia, se encuentren inscritos en el Inventario del Patrimonio Cultural de la Comunidad Autónoma de la Región de Murcia, siempre que se realicen a favor de cualquiera de las siguientes entidades:

a) La Comunidad Autónoma de la Región de Murcia y las Corporaciones Locales de la Región, así como las Entidades Públicas de carácter cultural dependientes de cualquiera de ellas.

b) Las universidades que desarrollen su actividad docente e investigadora en el territorio de la región, los Centros de Investigación y los Centros Superiores de Enseñanzas Artísticas de la región.

c) Las entidades sin fines lucrativos reguladas en los apartados a) y b) del artículo 2 de la Ley 49/2002, de 23 de diciembre, de Régimen Fiscal de las Entidades sin Fines Lucrativos y de los Incentivos Fiscales al Mecenazgo, siempre que persistan fines de naturaleza exclusivamente cultural y se hallen inscritas en los correspondientes registros de la Comunidad Autónoma de la Región de Murcia.

La base de la deducción será el valor contable que tuviesen los bienes donados en el momento de la transmisión y, en su defecto, el valor determinado conforme a las normas del impuesto sobre el patrimonio.

El valor determinado de acuerdo con lo dispuesto en el apartado anterior tendrá como límite máximo el valor normal en el mercado del bien o derecho transmitido en el momento de su transmisión.

4\. Las deducciones establecidas en este artículo resultarán incompatibles con el crédito fiscal a que se refiere el artículo 12 de la Ley de Mecenazgo de la Comunidad Autónoma de la Región de Murcia, en tanto el referido crédito fiscal permanezca vigente.

5\. La efectividad de los donativos y aportaciones deducibles se justificará mediante certificación expedida por la entidad beneficiaria, que contenga los siguientes datos:

a) El número de identificación fiscal y los datos de identificación personal del donante y de la entidad donataria.

b) Mención expresa de que la entidad donataria se encuentra incluida en las reguladas en el artículo 3 de la Ley de Mecenazgo de la Región de Murcia.

c) Fecha e importe del donativo cuando este sea dinerario.

d) Documento público u otro documento auténtico que acredite la entrega del bien donado cuando no se trate de donativos en dinero. Cuando se trate de dinero la entrega del importe donado deberá realizarse necesariamente mediante transferencia bancaria, cuyos datos identificativos deberán asimismo constar en la certificación.

e) Destino que la entidad donataria dará al objeto donado en el cumplimiento de su finalidad específica.

f) Mención expresa del carácter irrevocable de la donación, sin perjuicio de lo establecido en las normas imperativas civiles que regulan la revocación de donaciones.

## El cálculo

Los números 1 y 2 comparten forma: el 50 por 100 sobre la donación minorada en la base de la
deducción estatal (notas 1, 2 y 6), y la salida pasa a `$0` cuando el contribuyente aplica el crédito
fiscal del número 4 (nota 5). El número 3 elige el valor del bien, lo topa con el valor normal en el
mercado y aplica el 15 por 100 (notas 1, 3, 4 y 6). Ninguno de los tres prorratea (nota 8) ni fija un
tope a la deducción (nota 9).

```catala
scope MurciaCulturalPatronageDonationDeduction:
  # Art. 1.Dos.1.a): «El importe a deducir será el 50 % de las cantidades donadas». El tipo entra
  # como fracción `50%`, que es 0,5 en `[0, 1]` (ADR 003 §3.e.2 y nota 1).
  definition coefficient equals 50%

  # Art. 1.Dos.1.d): «la base de deducción autonómica se minorará en las cantidades que constituyan
  # la base de deducción en aquellas». La resta es de dos importes legales y se hace en `money`, que
  # es exacta al céntimo (ADR 003 §3.b); se acota en `$0` porque una base menor que cero no deja nada
  # que deducir (ADR 003 §4.1 y §4.4) y se pasa a `decimal`, que es como la publica el contrato
  # congelado (nota 2).
  definition deductible_base equals
    Decimal.max of 0.0,
      (decimal of (Money.max of $0, (donations_to_cultural_patronage - state_donation_deduction_base)))

  # Art. 1.Dos.1.a) y 1.Dos.4: el 50 por 100 de la base se compone en `decimal` y se convierte a
  # `money` una sola vez (ADR 003 §3.c.1 y §3.d.1); la deducción se acota en `$0` (ADR 003 §4.1) y es
  # cero cuando el contribuyente aplica el crédito fiscal del artículo 12 de la Ley de Mecenazgo
  # (nota 5). Sin divisor que blindar y sin excepciones que encadenar (notas 5 y 8).
  definition cultural_patronage_donation_deduction equals
    if regional_patronage_tax_credit_applied then $0
    else Money.max of $0, ($1.00 * (coefficient * deductible_base))
```

```catala
scope MurciaBiosanitaryResearchDonationDeduction:
  # Art. 1.Dos.2.a): «El importe a deducir será el 50 % de las cantidades donadas» (nota 1).
  definition coefficient equals 50%

  # Art. 1.Dos.2.d): la misma minoración por la base de la deducción estatal del art. 68.3 LIRPF,
  # en `money` y acotada en `$0` antes de pasar a `decimal` (nota 2, ADR 003 §3.b y §4.1).
  definition deductible_base equals
    Decimal.max of 0.0,
      (decimal of (Money.max of $0, (donations_to_biosanitary_research - state_donation_deduction_base)))

  # Art. 1.Dos.2.a) y 1.Dos.4: un solo producto en `decimal`, una sola conversión a `money`, suelo en
  # `$0` y cero cuando se aplica el crédito fiscal del número 4 (notas 1, 5 y 6).
  definition biosanitary_research_donation_deduction equals
    if regional_patronage_tax_credit_applied then $0
    else Money.max of $0, ($1.00 * (coefficient * deductible_base))
```

```catala
scope MurciaCulturalHeritageAssetDonationDeduction:
  # Art. 1.Dos.3: «el 15 % de las donaciones puras y simples [...] de bienes» (nota 1).
  definition coefficient equals 15%

  # Art. 1.Dos.3, párrafo segundo: «el valor contable que tuviesen los bienes donados en el momento de
  # la transmisión y, en su defecto, el valor determinado conforme a las normas del impuesto sobre el
  # patrimonio». El cero del valor contable es la forma en que el llamador declara que no lo hay
  # (nota 3); los dos valores se acotan en `$0` antes de elegir (ADR 003 §4.1).
  definition book_or_patrimonial_value equals
    Money.max of $0,
      (if donated_asset_book_value > $0 then donated_asset_book_value
      else Money.max of $0, (donated_asset_patrimonial_value))

  # Art. 1.Dos.3, párrafo tercero: «tendrá como límite máximo el valor normal en el mercado del bien
  # o derecho transmitido en el momento de su transmisión». El techo acota la base, antes del 15 por
  # 100, y la comparación es `money` con `money` (ADR 003 §3.b y nota 4).
  definition deductible_base equals
    Money.max of $0, (Money.min of book_or_patrimonial_value, (donated_asset_market_value))

  # Art. 1.Dos.3 y 1.Dos.4: el 15 por 100 de la base se compone en `decimal` con una sola conversión a
  # `money`, la salida se acota en `$0` y es cero cuando se aplica el crédito fiscal del número 4
  # (ADR 003 §3.c.1, §3.d.1 y §4.1; notas 1, 5 y 6).
  definition cultural_heritage_asset_donation_deduction equals
    if regional_patronage_tax_credit_applied then $0
    else Money.max of $0, ($1.00 * (coefficient * (decimal of deductible_base)))
```

El número 5 —la certificación de la entidad beneficiaria con el número de identificación fiscal, la
mención de su inclusión en el artículo 3 de la Ley de Mecenazgo murciana, la fecha e importe del
donativo, el documento auténtico y la transferencia bancaria cuando sea dinerario, el destino del
objeto donado y el carácter irrevocable— no tiene *scope* propio: es un deber de acreditación que el
llamador resuelve antes de entregar la donación ya calificada (nota 7).
