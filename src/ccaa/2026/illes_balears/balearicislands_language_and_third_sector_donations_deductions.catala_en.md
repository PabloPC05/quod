> Module BalearicIslands_language_and_third_sector_donations_deductions
> Using Fiscal_types

# W2-IB-09 — Deducciones por donaciones al fomento de la lengua catalana y a entidades del tercer sector

Las dos deducciones de la cuota íntegra autonómica de las Illes Balears que premian la donación
dineraria sin contraprestación: el 15 por 100 de las donaciones destinadas a entidades cuyo objeto
sea el fomento de la lengua catalana, con el tope del 10 por 100 de la cuota íntegra autonómica y sin
límite de renta (art. 5 quater); y el 25 por 100 de las donaciones a entidades del tercer sector de
acción social inscritas en el registro de la consejería competente, aplicable sobre una base máxima
de 165 euros por ejercicio, de modo que la deducción no supera los 41,25 euros (art. 5 quinquies).

Texto literal copiado sin modificar de `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md`
(`CCAA_ILLES_BALEARS`, `BOE-A-2014-6925`, commit `7662a9e5c3e3b2220359bd58185c68a1ce678915`, fijado en
`sources/MANIFEST.json`), líneas 560 a 591: Decreto Legislativo 1/2014, de 6 de junio, por el que se
aprueba el Texto Refundido de las disposiciones legales de la Comunidad Autónoma de las Illes Balears
en materia de tributos cedidos por el Estado. Se reproduce el articulado con sus notas de
consolidación, que no forman parte del texto articulado (`sources/README.md`).

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-09`, huella
`83d029968391fb3e65b4be39833bc3318caf2195638a4d3cbe68ff3af87c9018`) y se reproduce aquí completa y
sin cambios:

```catala-metadata
declaration scope BalearicIslandsCatalanLanguageDonationsDeduction:
  # Art. 5 quater.1: «una deducción del 15 % de las donaciones dinerarias ..., hasta el límite
  # del 10 % de la cuota íntegra autonómica, a entidades que tengan por objeto el fomento de la
  # lengua catalana».
  input donations_amount content money
  # Cuota íntegra autonómica (salida `regional_gross_tax` de BalearicIslandsGrossTax,
  # W2-IB-01); en la tanda paralela entra como dato del llamador.
  input regional_gross_tax content money
  # Art. 5 quater.2: certificado de la entidad donataria y, para la letra c), resolución de la
  # consejería competente en materia de política lingüística: hechos del llamador.
  input requirements_met content boolean
  internal donation_deduction content decimal
  internal gross_tax_cap content decimal
  output catalan_language_donations_deduction content money

declaration scope BalearicIslandsThirdSectorDonationsDeduction:
  # Art. 5 quinquies.1: «una deducción del 25 %, aplicable sobre una base máxima de 165 euros, de
  # las donaciones dinerarias que se hagan durante el periodo impositivo, a favor de las
  # entidades sin ánimo de lucro a las que se refiere la Ley 3/2018 ... que, además, cumplan los
  # requisitos de los artículos 2 y 3 de la Ley 49/2002 ... o estén parcialmente exentas del
  # impuesto sobre sociedades de acuerdo con el artículo 9.3 de la Ley 27/2014».
  input donations_amount content money
  # Art. 5 quinquies.2: certificado de la entidad beneficiaria (hecho del llamador).
  input certificate_available content boolean
  internal deductible_base content decimal
  output third_sector_donations_deduction content money
```

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **El porcentaje y su tope son una sola cadena en `decimal`.** El 15 por 100 de la donación y el
   tope del 10 por 100 de la cuota íntegra autonómica (art. 5 quater.1) y el 25 por 100 de la base
   acotada (art. 5 quinquies.1) se componen sobre `decimal of` de las entradas, la comparación con los
   topes se hace en `decimal` y la conversión a `money` ocurre una única vez, en la salida
   (ADR 003 §3.a y §3.d.1). Los campos que la spec congelada declara como `decimal`
   —`donation_deduction`, `gross_tax_cap` y `deductible_base`— son justamente la cadena sin redondear,
   y la conversión a `money` la hace el producto por `$1.00`.
2. **El tope del art. 5 quater.1 acota la deducción ya calculada, no la base.** El precepto concede
   «una deducción del 15 % de las donaciones dinerarias ..., hasta el límite del 10 % de la cuota
   íntegra autonómica»: son dos importes que la ley manda calcular por separado —el 15 por 100 de la
   donación y el 10 por 100 de la cuota— y el menor de los dos es la deducción (ADR 003 §3.b). Con
   1.000,00 euros donados y una cuota de 1.400,00 euros el tope muerde y la deducción son 140,00
   euros; el test `Test_W2IB09_Quater_Tope_Muerde` fija esa lectura.
3. **El tope del art. 5 quinquies.1 es de base, no de cuota.** El precepto dice «una deducción del
   25 %, aplicable sobre una base máxima de 165 euros»: los 165 euros acotan la donación sobre la que
   se aplica el 25 por 100 —de ahí el campo `deductible_base`— y la deducción máxima es 41,25 euros,
   tal como lo recoge la nota de redondeo del fragmento del Planner. La lectura contraria —aplicar el
   25 por 100 a la donación entera y recortar después en 165 euros— daría 165,00 euros, cuatro veces
   más, y dejaría los 165 euros como un simple tope de cuota que el texto no dice.
4. **Los 165 euros son un máximo por ejercicio, no por donación.** El apartado 1 mide las «donaciones
   dinerarias que se hagan durante el periodo impositivo», así que `donations_amount` es la suma de
   todas las donaciones del ejercicio a entidades del tercer sector y la base se acota una sola vez
   (misma lectura que el tope «único y global» del art. 5 bis, W2-IB-08).
5. **Suelo en `$0` de cada deducción y base no negativa.** La base acotada se acota también por abajo
   con `Decimal.max of 0.0, (…)` y la deducción en cuota —que es una minoración— con
   `Money.max of $0, (…)`: una donación negativa o una cuota íntegra negativa son datos fuera de
   dominio del llamador (ADR 003 §4.1 y §4.4) y no pueden producir ni una base negativa ni una
   minoración mayor que cero. Es la clase de entrada `negative_money` del ticket.
6. **El certificado y la resolución son hechos del llamador.** El art. 5 quater.2 exige el
   certificado de la entidad donataria y, para la letra c) del apartado 1, una resolución de la
   consejería competente en materia de política lingüística; el art. 5 quinquies.2 exige el
   certificado de la entidad beneficiaria. Son condiciones del expediente, no importes, y llegan en
   `requirements_met` y `certificate_available`: sin ellas no nace el derecho a deducir y la donación
   no computa (ADR 003 §4.2). Que la entidad sea de las letras a) a d) del art. 5 quater.1 o de las
   de la Ley 3/2018 es la calificación con la que el llamador rellena `donations_amount`.
7. **La incompatibilidad del art. 5 quater.3 no se modela aquí.** El precepto declara la deducción
   «incompatible con la deducción regulada en el artículo 5 bis», que publica otro *scope* de esta
   misma comunidad: es una elección del contribuyente entre dos deducciones ya calculadas, no una
   regla de cálculo de este módulo. Se declara en `incompatibilities` del fragmento del Planner y la
   resuelve el ticket de cierre de la comunidad; por eso aquí no hay `label` ni `exception`, ni
   condición negativa alguna que silencie un `Conflict` (AGENTS.md §1.2).
8. **No hay divisores que proteger.** Ninguno de los dos artículos prorratea la deducción ni la
   reparte entre contribuyentes: el módulo no divide y no necesita la guarda
   `Integer.max of (…, 1)`.
9. **El mínimo personal y familiar del art. 2 no entra aquí.** El ADR 007 §4 fija el mínimo general
   del contribuyente de Illes Balears en 5.550,00 euros sin el incremento del 10 por 100; este ticket
   solo modela dos deducciones de la cuota íntegra y ninguna se mide sobre el mínimo.

## Artículo 5 quater. Deducción autonómica por donaciones a determinadas entidades que tengan por objeto el fomento de la lengua catalana.

1\. Se establece una deducción del 15 % de las donaciones dinerarias que se realicen durante el periodo impositivo, hasta el límite del 10 % de la cuota íntegra autonómica, a entidades que tengan por objeto el fomento de la lengua catalana, a favor de cualquiera de las siguientes entidades:

a) La Administración de la comunidad autónoma de las Illes Balears o las entidades instrumentales que dependen de ella cuya finalidad esencial sea el fomento de la lengua catalana.

b) La Universidad de las Illes Balears, los centros de investigación y los centros superiores de enseñanzas artísticas de la comunidad autónoma de las Illes Balears.

c) Las entidades sin finalidad lucrativa a las que se refieren los artículos 2 y 3 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin finalidades lucrativas y de los incentivos fiscales al mecenazgo, siempre que el fin exclusivo o principal que persigan sea en el territorio el fomento de la lengua catalana, y estén inscritas en el Registro de Fundaciones de la Administración de la comunidad autónoma de las Illes Balears.

d) Las entidades parcialmente exentas del impuesto sobre sociedades a que se refiere el artículo 9.3 de la Ley 27/2014, de 27 de noviembre, del Impuesto sobre Sociedades.

2\. La efectividad de dichas donaciones en cada periodo impositivo se deberá acreditar mediante un certificado de la entidad donataria.

Asimismo, en los casos de la letra c) del apartado anterior, la aplicación de la deducción exige que la consejería competente en materia de política lingüística declare, mediante una resolución, que la entidad donataria verifica los requisitos establecidos en la citada letra c).

3\. Esta deducción es incompatible con la deducción regulada en el artículo 5 bis del presente texto refundido.

- <small>Se añade la letra d) al apartado 1 por la disposición final 3.2 de la Ley 18/2016, de 29 de diciembre. [Ref. BOE-A-2017-558](https://www.boe.es/buscar/doc.php?id=BOE-A-2017-558).</small>

- <small>Se añade por la disposición final 2.5 de la Ley 12/2015, de 29 de diciembre. [Ref. BOE-A-2016-824](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-824).</small>

## Artículo 5 quinquies. Deducción por donaciones a entidades del tercer sector.

1\. Se establece una deducción del 25 %, aplicable sobre una base máxima de 165 euros, de las donaciones dinerarias que se hagan durante el periodo impositivo, a favor de las entidades sin ánimo de lucro a las que se refiere la Ley 3/2018, de 29 de mayo, del tercer sector de acción social, que estén inscritas en el registro correspondiente de la Consejería de Asuntos Sociales y Deportes, y que, además, cumplan los requisitos de los artículos 2 y 3 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, o estén parcialmente exentas del impuesto sobre sociedades de acuerdo con el artículo 9.3 de la Ley 27/2014, de 27 de noviembre, del impuesto sobre sociedades.

2\. La efectividad de la donación se ha de acreditar mediante la expedición, por parte de la entidad beneficiaria, del correspondiente certificado.

- <small>Se modifica el apartado 1 por la disposición final 4.12 de la Ley 11/2022, de 28 de diciembre. [Ref. BOE-A-2023-2980](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-2980)</small>

- <small>Se añade por la disposición final 2.2 de la Ley 14/2018, de 28 de diciembre. [Ref. BOE-A-2019-996](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-996)</small>

Los dos artículos fijan dos porcentajes y dos topes —el 10 por 100 de la cuota íntegra autonómica y
la base máxima de 165 euros— y dos requisitos de expediente: el certificado de la entidad donataria
(arts. 5 quater.2 y 5 quinquies.2) y, para la letra c) del art. 5 quater.1, la resolución de la
consejería competente en materia de política lingüística (nota 6). La deducción máxima del art. 5
quinquies es 41,25 euros y ninguna de las dos tiene límite de renta.

```catala
scope BalearicIslandsCatalanLanguageDonationsDeduction:
  # Art. 5 quater.1: «una deducción del 15 % de las donaciones dinerarias ... hasta el límite del
  # 10 % de la cuota íntegra autonómica». Un solo producto sobre la donación ya calificada,
  # arrastrado en `decimal` para que el redondeo al céntimo ocurra una única vez al convertir a
  # `money` (ADR 003 §3.d.1, notas 1 y 6). El art. 5 quater.2 exige el certificado de la entidad
  # donataria y, para la letra c), la resolución de la consejería competente: sin esos requisitos no
  # nace el derecho a deducir, de modo que la donación no computa (nota 6). La acotación en 0.0
  # protege el suelo de la deducción frente a una donación negativa, que es un dato fuera de dominio
  # del llamador (ADR 003 §4.1 y §4.4, nota 5).
  definition donation_deduction equals
    (if requirements_met
     then Decimal.max of 0.0, (15% * (decimal of donations_amount))
     else 0.0)

  # Art. 5 quater.1: «hasta el límite del 10 % de la cuota íntegra autonómica», que entra como
  # `regional_gross_tax` desde `BalearicIslandsGrossTax` (W2-IB-01). Un solo producto en `decimal`
  # y el suelo en 0.0 para una cuota negativa (ADR 003 §3.a, §3.b y §4.1, nota 2).
  definition gross_tax_cap equals
    Decimal.max of 0.0, (10% * (decimal of regional_gross_tax))

  # Art. 5 quater.1: la deducción es el 15 por 100 de la donación y el tope del 10 por 100 de la
  # cuota la recorta. El menor de los dos importes legales se decide en `decimal` y se convierte a
  # `money` una sola vez, con el suelo en $0 de toda minoración (ADR 003 §3.b, §3.d.1 y §4.1,
  # nota 2).
  definition catalan_language_donations_deduction equals
    Money.max of $0, ($1.00 * (Decimal.min of donation_deduction, gross_tax_cap))

scope BalearicIslandsThirdSectorDonationsDeduction:
  # Art. 5 quinquies.1: «una deducción del 25 %, aplicable sobre una base máxima de 165 euros». Los
  # 165 euros acotan la base —la donación del periodo impositivo— y no la cuota: la base se acota
  # por arriba en 165.0 y por abajo en 0.0, porque una donación negativa es un dato fuera de dominio
  # del llamador (ADR 003 §4.1 y §4.4, notas 3 y 5).
  definition deductible_base equals
    Decimal.min of (Decimal.max of 0.0, (decimal of donations_amount)), 165.0

  # Art. 5 quinquies.1 y 5 quinquies.2: el 25 por 100 de la base acotada, con el certificado de la
  # entidad beneficiaria como puerta de entrada —sin él la donación no computa (nota 6)— y la
  # conversión a `money` una sola vez, con el suelo en $0 (ADR 003 §3.d.1 y §4.1). La deducción
  # máxima del precepto son 41,25 euros.
  definition third_sector_donations_deduction equals
    (if certificate_available
     then Money.max of $0, ($1.00 * (25% * deductible_base))
     else $0)
```
