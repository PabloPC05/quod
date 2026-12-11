> Module CastileLaMancha_assistance_dog_deduction
> Using Fiscal_types

# W2-CM-13 — Deducción por gastos veterinarios y vacunación de perros de asistencia (art. 12 nonies)

La deducción de la cuota íntegra autonómica de Castilla-La Mancha por los gastos veterinarios y de
vacunación derivados de la tenencia de un perro de asistencia: el 30 por 100 de las cantidades
satisfechas en el período impositivo, con un tope de 100 euros anuales por contribuyente y con el
requisito de base imponible del art. 13.2 al que remite la letra d) del apartado 5.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`
(norma `CCAA_CASTILLA_LA_MANCHA` del `sources/MANIFEST.json`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`): líneas 645 a 664 para el art. 12 nonies completo —los
apartados 1 a 5 con sus letras a) a d)— y 668 a 669 para el art. 13.2, que es el precepto al que
remite la letra d). Se omiten las dos notas `<small>` de consolidación del BOE (líneas 666 y 671)
porque no forman parte del texto articulado y el intérprete de Catala 1.3.2 no admite líneas que
empiecen por `>` fuera de los bloques de código.

`docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §9 se refiere a esta comunidad, pero resuelve el
art. 12 bis (residencia habitual en zonas rurales), que no es el artículo de este ticket: aquí mandan
el texto del art. 12 nonies, la remisión del apartado 5.d) al art. 13.2 y las convenciones generales
del ADR 003.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **El apartado 5.d) remite al art. 13.2 aunque el art. 13.2 no enumere el art. 12 nonies.** El
   apartado 2 del art. 13 limita su lista a «los artículos 1, 2, 2 bis, 3 bis, 4, 5 y 6», pero el
   art. 12 nonies.5.d) condiciona expresamente la deducción a «los importes previstos en el artículo
   13.2 relativos a la base imponible». La remisión del precepto propio prevalece y la deducción se
   condiciona a la base imponible: 27.000,00 euros en tributación individual y 36.000,00 en conjunta
   (`docs/wave2_backlog/castilla_la_mancha.json`, nota del ticket `W2-CM-13`).
2. **«No se superen» es `<=` (ADR 003 §1.1).** La base imponible —suma de la base imponible general y
   la del ahorro— se compara en `money` con el umbral: el importe exacto del umbral da derecho a la
   deducción y el céntimo siguiente la deja en cero. Una base negativa se conserva con su signo
   (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la suma se hace antes de comparar y el módulo no recorta
   ningún sumando a cero.
3. **El 30 por 100 es una fracción de `[0, 1]` en `decimal` (ADR 003 §3.e.2), no un importe.** El
   coeficiente `deduction_coefficient` vale `30%` —el literal de porcentaje de Catala, que es `0.3`—
   y se aplica una sola vez sobre los gastos, que es el único producto de la cadena: la conversión a
   `money` ocurre en ese producto y no hay dos productos ni divisiones encadenados sobre `money`
   (ADR 003 §3.d.1).
4. **El tope de 100 euros del apartado 2 se aplica después del porcentaje y con `Money.min`.** El
   apartado 2 acota el resultado del apartado 1 («el importe máximo de la deducción será de 100 euros
   anuales por contribuyente»), así que el orden del texto es primero el 30 por 100 y luego el límite;
   el tope es un importe legal y se expresa con `Money.min` sobre `money`, no con un `if` (ADR 003
   §3.b).
5. **El tope es por contribuyente y no por declaración.** El apartado 2 dice «100 euros anuales por
   contribuyente» y el apartado 1 concede la deducción a «los contribuyentes»: en tributación conjunta
   cada contribuyente agota su propio tope, y ese reparto entre los miembros de la unidad familiar es
   del llamador (`global_caps`, `scope: "contribuyente"`, nota del ticket `W2-CM-13`). El módulo
   modela la deducción de *un* contribuyente y su tope es el del apartado 2.
6. **Suelo en `$0` (ADR 003 §4.1).** Una deducción en cuota es una minoración y su importe nunca es
   negativo: la salida se acota con `Money.max of $0, (…)`. Unos gastos de `$0,00` o de `$0,01` —cuyo
   30 por 100 es `$0,003`, que redondea a `$0,00`— dan cero euros, y unos gastos negativos —dato fuera
   de contrato del llamador (ADR 003 §4.4)— dan cero y no un importe negativo.
7. **El apartado 4 fija qué gastos son deducibles y el llamador los entrega ya depurados.** Solo son
   deducibles «los relativos a vacunaciones, desparasitación, esterilización y demás tratamientos que
   resulten obligatorios», y solo si han sido «efectivamente satisfechos»: la entrada
   `veterinary_expenses_paid` es esa suma ya depurada, no el gasto veterinario total del animal.
8. **Los requisitos de las letras a), b) y c) del apartado 5 son hechos acreditados del llamador.** El
   reconocimiento de la unidad de vinculación por la Consejería competente, la factura del veterinario
   autorizado y la ausencia de subvención pública o privada son hechos que el módulo no reconstruye
   (ADR 003 §4.2 y nota del ticket `W2-CM-13`); la especificación congelada no los recibe como entrada
   y la deducción se calcula sobre unos gastos que el llamador ya declaró conformes.
9. **El concepto de «perro de asistencia» del apartado 3 tampoco se modela.** El precepto se remite a
   la letra cc) del art. 3 de la Ley 7/2023 y a los arts. 2.h) y 4 de la Ley 5/2018, normas que no
   están fijadas en `sources/MANIFEST.json`: modelar su definición sería escribir en el módulo un tipo
   que la ley fijada no contiene (ADR 003 §4.2). Que el animal sea un perro de asistencia en ese
   sentido es del llamador.
10. **Los importes fijos no son umbrales de comparación.** Los 100 euros del apartado 2 son un tope que
    el texto fija, no una frontera que se pueda cruzar: se prueba por su valor exacto y por el céntimo
    que lo rebasaría si el tope no existiera. Los dos únicos umbrales con céntimos de este artículo son
    27.000,00 y 36.000,00 euros, y el tercero del ticket es el tipo del 30 por 100, que se prueba por
    la frontera en la que el porcentaje alcanza justo el tope.

## Texto literal

###### Artículo 12 nonies. Deducción por gastos derivados de controles veterinarios y vacunación por la tenencia de perros de asistencia.

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del impuesto del 30 por ciento de las cantidades satisfechas en el periodo impositivo en concepto de gastos veterinarios y vacunación derivados de la tenencia de perros de asistencia.

2\. El importe máximo de la deducción será de 100 euros anuales por contribuyente y será aplicable durante todo el periodo de tenencia del animal por parte del contribuyente.

3\. A los efectos de este artículo, se entenderá por perros de asistencia, los definidos en la letra cc) del artículo 3 de la Ley 7/2023, de 28 de marzo, de protección de los derechos y el bienestar de los animales y en los artículos 2.h) y 4 de la Ley 5/2018, de 21 de diciembre, de acceso al entorno de las personas con discapacidad acompañadas de perros de asistencia.

4\. Tendrán la consideración de gastos deducibles siempre que hayan sido efectivamente satisfechos por el contribuyente, los relativos a vacunaciones, desparasitación, esterilización y demás tratamientos que resulten obligatorios conforme a la normativa específica aplicable a los perros de asistencia.

5\. La deducción solo será aplicable cuando concurran los siguientes requisitos:

a) Que se haya reconocido la unidad de vinculación entre el sujeto pasivo y el perro de asistencia por parte de la Consejería competente en materia de bienestar social, conforme a la Ley 5/2018, de 21 de diciembre, o por otra comunidad autónoma.

b) Que los gastos estén debidamente justificados mediante factura expedida por profesional o centro veterinario legalmente autorizado.

c) Que los gastos no hayan sido subvencionados por entidades públicas o privadas.

d) Que no se superen los importes previstos en el artículo 13.2 relativos a la base imponible.

###### Artículo 13. Normas comunes para la aplicación de las deducciones establecidas en los artículos anteriores.

2\. La aplicación de las deducciones a que se refieren los artículos 1, 2, 2 bis, 3 bis, 4, 5 y 6 de esta ley sólo podrá realizarse por aquellos contribuyentes cuya base imponible, entendiendo como tal la suma de la base imponible general y la del ahorro, no sea superior a 27.000 euros en tributación individual o a 36.000 euros en tributación conjunta.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_la_mancha.json`, ticket
`W2-CM-13`, huella `976e70f2d56a3b14079d1f65f4889d3e61598e3c7e21e69188161527d9254548`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileLaManchaAssistanceDogDeduction:
  # Art. 12 nonies.1: el 30 por 100 de las cantidades satisfechas en el período por gastos
  # veterinarios y vacunación derivados de la tenencia de perros de asistencia.
  input veterinary_expenses_paid content money
  # Art. 12 nonies.2: el importe máximo es de 100 euros anuales por contribuyente.
  # Art. 12 nonies.5.d): no se pueden superar los importes previstos en el art. 13.2 (27.000
  # euros en tributación individual y 36.000 en tributación conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal deduction_coefficient content decimal
  output assistance_dog_deduction content money
```

## Implementación

### Artículo 12 nonies. El 30 por 100 con el tope de 100 euros y el límite del art. 13.2

Los tres apartados que fijan la cuantía se encadenan en el orden del texto —el porcentaje del
apartado 1, el tope del apartado 2 y el requisito de base imponible del apartado 5.d)— y el módulo
devuelve cero en la regla base, con la concesión como excepción positiva.

```catala
scope CastileLaManchaAssistanceDogDeduction:
  # Art. 12 nonies.1: «el 30 por ciento de las cantidades satisfechas en el periodo impositivo». El
  # tipo es una fracción de `[0, 1]` y se escribe con el literal de porcentaje de Catala 1.3.2, que
  # vale `0.3` (ADR 003 §3.e.2 y `docs/CATALA_1X_SPEC.md` §2).
  definition deduction_coefficient equals 30%

  # Art. 12 nonies.2: «el importe máximo de la deducción será de 100 euros anuales por
  # contribuyente». Es un importe legal, no un umbral de comparación (nota 10), y se aplica después
  # del porcentaje y con `Money.min`, porque el apartado 2 acota el resultado del apartado 1 (nota 4).
  definition maximum_deduction equals $100.00

  # Art. 12 nonies.5.d) con el art. 13.2: «no se superen los importes previstos en el artículo 13.2
  # relativos a la base imponible», entendida como «la suma de la base imponible general y la del
  # ahorro». «No se superen» es `<=` (ADR 003 §1.1): el importe exacto del umbral da derecho a la
  # deducción. La suma se hace antes de comparar y ningún sumando se recorta a cero, de modo que una
  # base negativa conserva su signo (ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Joint
    then (general_tax_base + savings_tax_base) <= $36,000.00
    else (general_tax_base + savings_tax_base) <= $27,000.00

  # Art. 12 nonies.5.d): sin el requisito de base imponible la deducción no es aplicable. Es la regla
  # base del `scope` y la concesión es su excepción, de modo que el requisito no se escribe como una
  # condición negativa del llamador (AGENTS.md §1.2 y `docs/CATALA_1X_SPEC.md` §3.3). Los gastos de
  # cero euros y los negativos también dan cero por el suelo de la regla de concesión (nota 6).
  label assistance_dog_deduction_over_income_limit_art_12_nonies_5_d
  definition assistance_dog_deduction equals $0.00

  # Arts. 12 nonies.1, 12 nonies.2 y 12 nonies.5.d): con la base imponible dentro del límite, la
  # deducción es el 30 por 100 de los gastos satisfechos —el único producto de la cadena, de modo que
  # hay un solo redondeo al céntimo (ADR 003 §3.d.1)— acotado por abajo en `$0` (ADR 003 §4.1) y por
  # arriba en el tope de 100 euros del apartado 2 con `Money.min` (nota 4). Los gastos entran ya
  # depurados conforme al apartado 4 y a los requisitos a), b) y c) del apartado 5 (notas 7 y 8).
  label assistance_dog_deduction_art_12_nonies_1
  exception assistance_dog_deduction_over_income_limit_art_12_nonies_5_d
  definition assistance_dog_deduction
  under condition income_limit_met
  consequence equals
    Money.min of maximum_deduction,
      (Money.max of $0, (veterinary_expenses_paid * deduction_coefficient))
```
