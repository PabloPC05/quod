> Module BalearicIslands_cultural_and_research_donations_deductions
> Using Fiscal_types

# W2-IB-08 — Deducciones por donaciones a la investigación, al mecenazgo cultural y al mecenazgo deportivo

Las tres deducciones de la cuota íntegra autonómica de las Illes Balears que premian el mecenazgo: el
25 por 100 de las donaciones dinerarias destinadas a financiar la investigación, el desarrollo
científico o tecnológico o la innovación, con el tope del 15 por 100 de la cuota íntegra autonómica
(art. 5); el 15 por 100 de las donaciones, cesiones de uso, comodatos y convenios de colaboración
empresarial de la Ley 3/2015, con el tope de 660 euros y el límite de base imponible, más el 25 por
100 de esos mismos conceptos cuando el proyecto es propio de la Administración autonómica, con el
tope de 1.200 euros y sin límite de base imponible (art. 5 bis); y el 15 por 100 del mecenazgo
deportivo de la Ley 6/2015, con el tope de 660 euros y el mismo límite de base imponible
(art. 5 ter).

Texto literal copiado sin modificar de `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md`
(`CCAA_ILLES_BALEARS`, `BOE-A-2014-6925`, commit `7662a9e5c3e3b2220359bd58185c68a1ce678915`, fijado en
`sources/MANIFEST.json`), líneas 504 a 559: Decreto Legislativo 1/2014, de 6 de junio, por el que se
aprueba el Texto Refundido de las disposiciones legales de la Comunidad Autónoma de las Illes Balears
en materia de tributos cedidos por el Estado. Se reproduce el articulado con sus notas de
consolidación, que no forman parte del texto articulado (`sources/README.md`).

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-08`, huella
`aa193c8a85c6db3526a395608a484e4ccdbc4eaab68433ee075601b2c1e8599d`) y se reproduce aquí completa y
sin cambios:

```catala-metadata
declaration scope BalearicIslandsResearchDonationsDeduction:
  # Art. 5.1: «una deducción del 25% de las donaciones dinerarias que se realicen durante el
  # periodo impositivo, hasta el límite del 15% de la cuota íntegra autonómica, destinadas a
  # financiar la investigación, el desarrollo científico o tecnológico, o la innovación», a
  # favor de la Administración de la comunidad autónoma y sus entidades instrumentales, la
  # Universidad de las Illes Balears, las entidades sin finalidad lucrativa de los arts. 2 y 3
  # de la Ley 49/2002 y las entidades parcialmente exentas del art. 9.3 de la LIS.
  input research_donations_amount content money
  # Cuota íntegra autonómica (salida `regional_gross_tax` de BalearicIslandsGrossTax,
  # W2-IB-01); en la tanda paralela entra como dato del llamador.
  input regional_gross_tax content money
  # Art. 5.2: certificado de la entidad donataria y, para la letra c), resolución de la
  # consejería competente: hechos del llamador.
  input requirements_met content boolean
  internal donation_deduction content decimal
  internal gross_tax_cap content decimal
  output research_donations_deduction content money

declaration scope BalearicIslandsCulturalPatronageDeduction:
  # Art. 5 bis.1: «una deducción del 15 % de las cuantías en que se valoren las donaciones, las
  # cesiones de uso o los contratos de comodato, y de las cuantías satisfechas en virtud de
  # convenios de colaboración empresarial», con el límite de 660 euros por ejercicio: «El
  # límite de 660 euros anuales es único y global para el conjunto de donaciones, las cesiones
  # de uso o los contratos de comodato, y cuantías satisfechas en virtud de convenios»
  # (Manual de la AEAT).
  input cultural_patronage_amount content money
  # Art. 5 bis.2: si la cesión de uso o el comodato dura menos de un año, la deducción se
  # prorratea «en función del número de días del periodo anual».
  input contract_days content integer
  # Art. 5 bis.3: «la base imponible total del contribuyente no exceda de la cuantía de 33.000
  # euros en el caso de tributación individual y de 52.800 euros en el caso de tributación
  # conjunta». No se aplica a la rama del 25 % del apartado 4.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 5 bis.4: «una deducción del 25% ... cuando el beneficiario del mecenazgo sea la
  # Administración de la comunidad autónoma ... y el proyecto o la actividad cultural objeto del
  # mecenazgo constituya un proyecto propio de la Administración»; «no serán aplicables los
  # límites relativos a la base imponible» y «el límite máximo de la deducción aplicable será de
  # 1.200 euros por ejercicio».
  input own_project_of_the_administration content boolean
  internal income_limit_met content boolean
  internal generic_deduction content decimal
  internal own_project_deduction content decimal
  output cultural_patronage_deduction content money
  output cultural_patronage_own_project_deduction content money

declaration scope BalearicIslandsSportsPatronageDeduction:
  # Art. 5 ter.1: «una deducción del 15% de las cuantías en que se valoren las donaciones, las
  # cesiones de uso o los contratos de comodato, y de las cuantías satisfechas en virtud de
  # convenios de colaboración» de la Ley 6/2015, con el límite de 660 euros por ejercicio, que
  # es «único y global para el conjunto» (Manual de la AEAT).
  input sports_patronage_amount content money
  # Art. 5 ter.2: prorrateo «en función del número de días del periodo anual» si la cesión de
  # uso o el comodato dura menos de un año.
  input contract_days content integer
  # Art. 5 ter.3: límite de renta de 33.000 / 52.800 euros.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deduction_amount content decimal
  output sports_patronage_deduction content money
```

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **El porcentaje de cada deducción y su tope son una sola cadena en `decimal`.** El 25 por 100
   de la donación (art. 5.1), el 15 por 100 de las cuantías del mecenazgo cultural (art. 5 bis.1) y
   deportivo (art. 5 ter.1) y el 25 por 100 de los proyectos propios (art. 5 bis.4) se componen sobre
   `decimal of` de la entrada, el tope se aplica en la misma cadena y la conversión a `money` ocurre
   una única vez, en la salida (ADR 003 §3.c.1 y §3.d.1). Los campos intermedios que la spec
   congelada declara como `decimal` —`donation_deduction`, `gross_tax_cap`, `generic_deduction`,
   `own_project_deduction` y `deduction_amount`— son justamente la cadena sin redondear, y la
   conversión a `money` la hace el producto por `$1.00`.
2. **Los topes acotan la deducción ya calculada, no la base de la deducción.** El 15 por 100 de la
   cuota íntegra autonómica (art. 5.1), los 660 euros por ejercicio (arts. 5 bis.2 y 5 ter.2) y los
   1.200 euros por ejercicio (art. 5 bis.4) cierran el importe resultante: el 25 por 100 o el 15 por
   100 se calculan sobre la cuantía entera y el tope recorta el resultado (ADR 003 §3.b). Los tres
   topes del mecenazgo son constantes en euros y se comparan dentro de la cadena `decimal` con
   `Decimal.min`, porque después los escala la parte del año (nota 5); el tope del art. 5.1 se
   compara ya en `money` con `Money.min`, porque el 15 por 100 de la cuota y el 25 por 100 de la
   donación son dos importes que la ley manda calcular por separado (ADR 003 §3.c.2).
3. **El tope de 660 euros es único y global por ejercicio.** El Manual de la AEAT lo declara «único y
   global para el conjunto» de las donaciones, cesiones de uso, comodatos y convenios, de modo que la
   entrada `cultural_patronage_amount` y `sports_patronage_amount` son la suma de todas las cuantías
   del ejercicio y el tope se aplica una sola vez, no por cada donación (nota del fragmento del
   Planner).
4. **El prorrateo por días solo actúa cuando la cesión de uso o el comodato dura menos de un año.**
   La parte del año es `días / 365`, en `decimal`, acotada en `[0, 1]` (ADR 003 §3.e.2 y §2.1: el
   plazo se cuenta sobre el año natural de 365 días). El divisor es la constante 365 del precepto y
   no puede ser cero; el numerador es el único que puede venir fuera de dominio, y se acota en 0 por
   abajo y en 365 por arriba. La cadena se multiplica en `decimal` y se redondea una sola vez al
   convertir a `money`.
5. **La parte del año escala la deducción ya acotada.** El art. 5 bis.2 fija primero el límite
   —«El límite de la deducción aplicable es de 660 euros por ejercicio»— y dice después que, si la
   duración es inferior al año, «esta deducción se debe prorratear en función del número de días del
   periodo anual»; el art. 5 ter.2 repite la estructura. De ahí que el tope acote el porcentaje y la
   parte del año escale el importe ya acotado: los 660 euros son un techo anual que ninguna cesión
   parcial alcanza. La lectura contraria —prorratear el producto y aplicar después el tope íntegro—
   daría los 660,00 euros completos por una cesión de uso de diez días sobre una cuantía de un
   millón, con lo que el prorrateo sería letra muerta justo en los casos en que importa. Con cuantías
   pequeñas las dos lecturas coinciden; el test `Test_W2IB08_Cultural_Prorrateo_Del_Tope` fija la
   elegida.
6. **Las dos ramas del art. 5 bis son sumandos independientes, cada uno con su tope.** El apartado 1
   concede el 15 por 100 con el límite de 660 euros y el apartado 4 añade el 25 por 100 con el límite
   de 1.200 euros «sin perjuicio del resto de las condiciones del apartado 2». Por eso el *scope*
   publica los dos importes por separado —`cultural_patronage_deduction` y
   `cultural_patronage_own_project_deduction`— y cada uno con su tope: la composición de las dos
   ramas y la incompatibilidad del art. 5 quater.3 se resuelven en el ticket de cierre de la
   comunidad, no aquí (nota de `rounding_notes` del fragmento del Planner).
7. **El límite de la base imponible solo condiciona la rama del 15 por 100.** El art. 5 bis.3 y el
   art. 5 ter.3 exigen que «la base imponible total del contribuyente no exceda» de 33.000 euros en
   tributación individual y 52.800 euros en conjunta, y el art. 5 bis.4 declara que en los proyectos
   propios «no serán aplicables los límites relativos a la base imponible del apartado 3». La base
   imponible total es la general más la del ahorro, se compara en `money` (ADR 003 §3.b) y el
   umbral es un «no exceda», es decir `<=` (ADR 003 §1.1).
8. **La base imponible no se acota y la deducción sí.** Una base negativa es un importe legal que se
   conserva (ADR 003 §4.1) y, al ser menor que el umbral, cumple el límite de renta; en cambio las
   deducciones son minoraciones y se acotan en `$0` una por una, también cada sumando por separado.
   Una donación negativa, una cuota íntegra autonómica negativa, unas cuantías de mecenazgo negativas
   o unos días negativos son datos fuera de dominio del llamador (ADR 003 §4.4) y dan `$0.00`.
9. **El certificado y la resolución son hechos del llamador.** El art. 5.2 exige el certificado de la
   entidad donataria y, para la letra c), la resolución de la consejería competente en materia de
   investigación: son condiciones del expediente, no importes, y llegan en `requirements_met`. Que la
   entidad sea de las letras a) a d) del art. 5.1 es la calificación con la que el llamador rellena
   `research_donations_amount` (ADR 003 §4.2).
10. **Sin `label` ni `exception`.** Los tres artículos tienen una sola regla de cálculo cada uno y
    ninguna hipótesis alternativa que pueda concurrir sobre la misma salida: no hay excepciones que
    encadenar ni condición negativa alguna que silencie un `Conflict` (AGENTS.md §1.2). Las
    condiciones del art. 5.2 y del art. 5 bis.3 son requisitos de la deducción, no excepciones que
    corrijan una regla general.
11. **El mínimo personal y familiar del art. 2 no entra aquí.** El ADR 007 §4 fija el mínimo general
    del contribuyente de Illes Balears en 5.550,00 euros sin incremento del 10 por 100; este ticket
    solo modela tres deducciones de la cuota íntegra y ninguna de ellas se mide sobre el mínimo.

## Artículo 5. Deducción autonómica por donaciones a determinadas entidades destinadas a la investigación, el desarrollo científico o tecnológico, o la innovación.

1\. Se establece una deducción del 25% de las donaciones dinerarias que se realicen durante el periodo impositivo, hasta el límite del 15% de la cuota íntegra autonómica, destinadas a financiar la investigación, el desarrollo científico o tecnológico, o la innovación, a favor de cualquiera de las siguientes entidades:

a) La Administración de la comunidad autónoma de las Illes Balears o las entidades instrumentales que dependen de la misma cuya finalidad esencial sea la investigación, el desarrollo científico o tecnológico, o la innovación.

b) La Universidad de las Illes Balears.

c) Las entidades sin finalidad lucrativa a que hacen referencia los artículos 2 y 3 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, siempre y cuando el fin exclusivo o principal que persigan sea la investigación, el desarrollo científico o tecnológico, o la innovación, en el territorio de las Illes Balears y estén inscritas en el Registro Único de Fundaciones de las Illes Balears.

d) Las entidades parcialmente exentas del impuesto sobre sociedades a que se refiere el artículo 9.3 de la Ley 27/2014, de 27 de noviembre, del impuesto sobre sociedades.

2\. La efectividad de las citadas donaciones en cada periodo impositivo deberá acreditarse mediante un certificado de la entidad donataria.

Asimismo, en los casos de la letra c) del apartado anterior, la aplicación de la deducción exige que la consejería competente en materia de investigación, desarrollo científico o tecnológico, o innovación, declare, mediante una resolución, que la entidad donataria verifica los requisitos que establece la citada letra c).

- <small>Se modifica el apartado 1 por la disposición final 2.6 de la Ley 13/2017, de 29 de diciembre. [Ref. BOE-A-2018-929](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-929)</small>

- <small>Se modifica por la disposición final 2.3 y 4 de la Ley 12/2015, de 29 de diciembre. [Ref. BOE-A-2016-824](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-824).</small>

- <small>Se modifica por la disposición final 2.10 de la Ley 13/2014, de 29 de diciembre. [Ref. BOE-A-2015-1059](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1059).</small>

## Artículo 5 bis. Deducción autonómica por donaciones, cesiones de uso o contratos de comodato y convenios de colaboración empresarial, relativos al mecenazgo cultural, científico y de desarrollo tecnológico y al consumo cultural.

1\. Se establece una deducción del 15 % de las cuantías en que se valoren las donaciones, las cesiones de uso o los contratos de comodato, y de las cuantías satisfechas en virtud de convenios de colaboración empresarial efectuados de acuerdo con lo que dispone la Ley 3/2015, de 23 de marzo, por la que se regula el consumo cultural y el mecenazgo cultural, científico y de desarrollo tecnológico, y se establecen medidas tributarias.

2\. El límite de la deducción aplicable es de 660 euros por ejercicio. En caso de que la cesión de uso o el contrato de comodato tenga una duración inferior a un año, esta deducción se debe prorratear en función del número de días del periodo anual. Si la duración es superior a un año, la deducción no se puede aplicar a más de tres ejercicios.

3\. La aplicación de esta deducción exige que la base imponible total del contribuyente no exceda de la cuantía de 33.000 euros en el caso de tributación individual y de 52.800 euros en el caso de tributación conjunta.

4\. Asimismo, se establece una deducción del 25% de las cuantías de las donaciones dinerarias o del valor del resto de donaciones y modalidades a que se refieren el apartado 1 del presente artículo y el artículo 3 de la mencionada Ley 3/2015, cuando el beneficiario del mecenazgo sea la Administración de la comunidad autónoma de las Illes Balears o cualquiera de las entidades instrumentales a que hace referencia la letra b) del artículo 4.1 de la misma Ley 3/2015 y el proyecto o la actividad cultural objeto del mecenazgo constituya un proyecto propio de la Administración de la comunidad autónoma o de sus entidades instrumentales.

En estos casos no serán aplicables los límites relativos a la base imponible del apartado 3 anterior, y el límite máximo de la deducción aplicable será de 1.200 euros por ejercicio, sin perjuicio del resto de las condiciones del apartado 2 de este mismo artículo.

- <small>Se modifican los apartados 2 y 3 por la diposición final 4.10 de la Ley 11/2022, de 28 de diciembre. [Ref. BOE-A-2023-2980](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-2980)</small>

- <small>Se modifica el apartado 3 por la disposición final 2.7 del Decreto-ley 4/2022, de 30 de marzo de 2022. [Ref. BOE-A-2022-9389#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-9389)</small>

- <small>Se añade el apartado 4 por la disposición final 2.1 de la Ley 19/2019, de 30 de diciembre. [Ref. BOE-A-2020-850](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-850)</small>

- <small>Se añade por la disposición final 2.1 de la Ley 3/2015, de 23 de marzo. [Ref. BOE-A-2015-4331#dfsegunda-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-4331).</small>

## Artículo 5 ter. Deducción autonómica por donaciones, cesiones de uso o contratos de comodato y convenios de colaboración, relativos al mecenazgo deportivo.

1\. Se establece una deducción del 15% de las cuantías en que se valoren las donaciones, las cesiones de uso o los contratos de comodato, y de las cuantías satisfechas en virtud de convenios de colaboración efectuados de acuerdo con lo dispuesto en la Ley 6/2015, de 30 de marzo, por la que se regula el mecenazgo deportivo y se establecen medidas tributarias.

2\. El límite de la deducción aplicable es de 660 euros por ejercicio. En caso de que la cesión de uso o el contrato de comodato tenga una duración inferior a un año, esta deducción se prorrateará en función del número de días del período anual. Si la duración es superior a un año, la deducción no se puede aplicar a más de tres ejercicios.

3\. La aplicación de esta deducción exige que la base imponible total del contribuyente no exceda de la cuantía de 33.000 euros en el caso de tributación individual y de 52.800 euros en el caso de tributación conjunta.

- <small>Se modifican los apartados 2 y 3 por la disposición final 4.11 de la Ley 11/2022, de 28 de diciembre. [Ref. BOE-A-2023-2980](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-2980)</small>

- <small>Se modifica el apartado 3 por la disposición final 2.8 del Decreto-ley 4/2022, de 30 de marzo de 2022. [Ref. BOE-A-2022-9389#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-9389)</small>

- <small>Se añade por la disposición final 1.1 de la Ley 6/2015, de 30 de marzo. [Ref. BOE-A-2015-4791](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-4791).</small>

Los tres artículos fijan dos porcentajes y cuatro topes —el 15 por 100 de la cuota íntegra
autonómica, los 660 euros por ejercicio y los 1.200 euros por ejercicio—, el prorrateo por días de
las cesiones de uso y comodatos inferiores al año y el límite de base imponible de 33.000 y 52.800
euros (notas 1 a 8). La calificación de la entidad o del proyecto y el certificado son datos del
llamador (nota 9).

```catala
scope BalearicIslandsResearchDonationsDeduction:
  # Art. 5.1: «una deducción del 25% de las donaciones dinerarias ... hasta el límite del 15% de la
  # cuota íntegra autonómica». Un solo producto sobre la donación ya calificada, arrastrado en
  # `decimal` para que el redondeo al céntimo ocurra una única vez al convertir a `money`
  # (ADR 003 §3.d.1, notas 1 y 2). El art. 5.2 exige el certificado de la entidad donataria y, para
  # la letra c), la resolución de la consejería competente: sin esos requisitos no nace el derecho a
  # deducir, de modo que la donación no computa (nota 9). La acotación en 0.0 protege el suelo de la
  # deducción frente a una donación negativa, que es un dato fuera de dominio del llamador
  # (ADR 003 §4.1 y §4.4).
  definition donation_deduction equals
    (if requirements_met
     then Decimal.max of 0.0, (25% * (decimal of research_donations_amount))
     else 0.0)

  # Art. 5.1: «hasta el límite del 15% de la cuota íntegra autonómica», que entra como
  # `regional_gross_tax` desde `BalearicIslandsGrossTax` (W2-IB-01). Un solo producto en `decimal`
  # y el suelo en 0.0 para una cuota negativa (ADR 003 §3.b, §4.1).
  definition gross_tax_cap equals
    Decimal.max of 0.0, (15% * (decimal of regional_gross_tax))

  # Art. 5.1: la deducción es el 25 por 100 de la donación y el tope del 15 por 100 de la cuota la
  # recorta; el menor de los dos importes legales, cada uno convertido a `money` una sola vez, es
  # la deducción del contribuyente (notas 1 a 3 y 8).
  definition research_donations_deduction equals
    Money.max of $0,
      (Money.min of ($1.00 * donation_deduction), ($1.00 * gross_tax_cap))

scope BalearicIslandsCulturalPatronageDeduction:
  # Art. 5 bis.3: «la base imponible total del contribuyente no exceda de la cuantía de 33.000
  # euros en el caso de tributación individual y de 52.800 euros en el caso de tributación
  # conjunta». La base imponible total es la general más la del ahorro y el umbral es un «no
  # exceda», es decir `<=` (ADR 003 §1.1 y §3.b, nota 7).
  definition income_limit_met equals
    match filing_mode with pattern
    -- Individual: (general_tax_base + savings_tax_base) <= $33,000.00
    -- Joint: (general_tax_base + savings_tax_base) <= $52,800.00

  # Art. 5 bis.1 y 5 bis.2: el 15 por 100 de las cuantías del mecenazgo cultural, con el tope de
  # 660 euros por ejercicio y el prorrateo «en función del número de días del periodo anual» cuando
  # la cesión de uso o el comodato dura menos de un año (notas 3, 4 y 5). Todo se arrastra en
  # `decimal` y la conversión a `money` es única: el tope acota el 15 por 100 y la parte del año
  # escala después el importe ya acotado, de modo que los 660 euros siguen siendo un techo anual que
  # ninguna cesión parcial supera. La parte del año es días / 365 acotada en [0, 1]: el divisor es
  # la constante del precepto y no puede ser cero, y el numerador se acota en 0 por abajo
  # (ADR 003 §3.e.2). El límite de renta del apartado 3 es la puerta de entrada (nota 7).
  definition generic_deduction equals
    (if income_limit_met
     then
       (Decimal.min of (15% * (decimal of cultural_patronage_amount)), (660.0))
         * (Decimal.min of 1.0,
              (Decimal.max of 0.0,
                 ((decimal of (Integer.max of (contract_days, 0))) / 365.0)))
     else 0.0)

  # Art. 5 bis.4: el 25 por 100 de las cuantías cuando el proyecto es propio de la Administración
  # autonómica, con el tope de 1.200 euros por ejercicio y el mismo prorrateo del apartado 2 —«sin
  # perjuicio del resto de las condiciones del apartado 2»—, y sin el límite de base imponible del
  # apartado 3 (notas 5 a 7). La cadena es la misma que la de la rama del 15 por 100, con su propio
  # tope.
  definition own_project_deduction equals
    (if own_project_of_the_administration
     then
       (Decimal.min of (25% * (decimal of cultural_patronage_amount)), (1200.0))
         * (Decimal.min of 1.0,
              (Decimal.max of 0.0,
                 ((decimal of (Integer.max of (contract_days, 0))) / 365.0)))
     else 0.0)

  # Art. 5 bis.2: la deducción del 15 por 100 ya acotada en 660 euros y prorrateada se convierte a
  # `money` una sola vez, con el suelo en $0 de toda minoración (ADR 003 §3.d.1 y §4.1). El tope de
  # 660 euros es «único y global para el conjunto» de las modalidades (Manual de la AEAT, nota 3).
  definition cultural_patronage_deduction equals
    Money.max of $0, ($1.00 * generic_deduction)

  # Art. 5 bis.4: la deducción del 25 por 100 de los proyectos propios, acotada en 1.200 euros y
  # prorrateada, con la misma conversión única; es un sumando independiente del anterior, con su
  # propio tope (notas 5 y 6).
  definition cultural_patronage_own_project_deduction equals
    Money.max of $0, ($1.00 * own_project_deduction)

scope BalearicIslandsSportsPatronageDeduction:
  # Art. 5 ter.3: el mismo límite de base imponible total que el art. 5 bis.3, con la base general
  # más la del ahorro y el umbral como «no exceda» (ADR 003 §1.1 y §3.b).
  definition income_limit_met equals
    match filing_mode with pattern
    -- Individual: (general_tax_base + savings_tax_base) <= $33,000.00
    -- Joint: (general_tax_base + savings_tax_base) <= $52,800.00

  # Art. 5 ter.1 y 5 ter.2: el 15 por 100 de las cuantías del mecenazgo deportivo, con el tope de
  # 660 euros por ejercicio y el prorrateo por días de las cesiones de uso y comodatos inferiores al
  # año, en `decimal` y con la parte del año acotada en [0, 1] (ADR 003 §3.e.2, notas 1, 4 y 5).
  # El tope acota el 15 por 100 y la parte del año escala el importe ya acotado.
  definition deduction_amount equals
    (if income_limit_met
     then
       (Decimal.min of (15% * (decimal of sports_patronage_amount)), (660.0))
         * (Decimal.min of 1.0,
              (Decimal.max of 0.0,
                 ((decimal of (Integer.max of (contract_days, 0))) / 365.0)))
     else 0.0)

  # Art. 5 ter.2: la deducción ya acotada en 660 euros —«único y global para el conjunto» (Manual de
  # la AEAT)— y prorrateada se convierte a `money` una sola vez, con el suelo en $0 de toda
  # minoración (ADR 003 §3.d.1 y §4.1).
  definition sports_patronage_deduction equals
    Money.max of $0, ($1.00 * deduction_amount)
```
