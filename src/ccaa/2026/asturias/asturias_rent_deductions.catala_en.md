> Module Asturias_rent_deductions
> Using Fiscal_types

# W2-AS-07 — Arrendamiento de la vivienda habitual y gastos derivados del arrendamiento de viviendas (arts. 7 y 14 quindecies)

Las dos deducciones de la cuota íntegra autonómica asturiana que recaen sobre el arrendamiento: la del
arrendatario de su vivienda habitual del art. 7, con sus tres supuestos y el prorrateo del apartado 7,
y la del arrendador de viviendas destinadas a vivienda habitual del arrendatario a precios con
sostenibilidad social del art. 14 quindecies.

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma
`CCAA_ASTURIAS` de `sources/MANIFEST.json`: Decreto Legislativo 2/2014, de 22 de octubre, por el que se
aprueba el texto refundido de las disposiciones legales del Principado de Asturias en materia de
tributos cedidos por el Estado; commit `f5bc52e42410dd553485148208fe2b952c8d15cc`, SHA-256
`7caf36926a2d1d13cb06ac72640a33dfc854814d48353e7c7771113c9daff1fe`), líneas 323 a 347 y 757 a 763. Las
notas `<small>` de consolidación se transcriben como notas, porque solo reproducen el historial de
reformas de los apartados y no forman parte del texto articulado (`sources/README.md`); la redacción
transcrita es la vigente en 2026 y la norma no contiene ninguna redacción con efectos 1 de enero de 2027
para estos preceptos (`AGENTS.md` §5.10).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **Los tres supuestos del art. 7 van en un solo `scope` con `label`/`exception` encadenadas (ADR 003
   §4.3).** El art. 7.1 fija la regla general (10 por 100 con un máximo de 500 euros), el art. 7.2 la
   incrementa para los concejos en riesgo de despoblamiento o en crisis demográfica y el art. 7.3 la
   incrementa para los jóvenes de hasta 35 años, familias numerosas, familias monoparentales y mujeres
   víctimas de violencia de género: 30 por 100 con el límite de 1.500 euros en los dos casos. Cada
   supuesto es una excepción positiva del anterior, nunca una condición negativa de la regla general
   (`AGENTS.md` §1.2). Los supuestos de los apartados 2 y 3 pueden concurrir y producen el mismo importe,
   de modo que la cadena no deja ningún `Conflict` abierto.
2. **«No exceda de» es `<=` (ADR 003 §1.1).** La base imponible de los tres supuestos es la suma de la
   base imponible general y de la base imponible del ahorro (arts. 101 y 102 LIRPF), y 35.000,00 euros en
   individual y 45.000,00 euros en conjunta dan derecho: el céntimo de más lo retira. Una base imponible
   general negativa (arts. 48.a y 50.3 LIRPF) se conserva con su signo y la suma baja, así que el límite
   se cumple igual (ADR 003 §4.1).
3. **El art. 7.7 prorratea el importe máximo, y se acota antes de repartir.** El precepto dice que «el
   importe máximo de la deducción se prorrateará entre ellos por partes iguales», así que primero se
   aplica el tope del supuesto que corresponda y después se divide entre los contribuyentes con derecho;
   es la misma prelación que el ADR 007 §6 fija para el art. 14.3 de la misma norma. Toda la cadena
   —porcentaje, tope y reparto— se arrastra en `decimal` y se convierte a `money` una sola vez (ADR 003
   §3.d.1).
4. **La cuota de cada contribuyente es una fracción en `[0, 1]` (ADR 003 §3.e.2).** `sharing_share` es
   `1 ÷ número de contribuyentes`, con el divisor acotado a 1 con `Integer.max`: un cero es un dato fuera
   de contrato del llamador y no puede dividir por cero (ADR 003 §4.4, clase `zero_divisor`).
5. **Las dos salidas se acotan en `$0` (ADR 003 §4.1, regla de las deducciones en cuota).** Una cantidad
   satisfecha o un gasto negativo es un dato fuera de dominio que no puede producir una deducción
   negativa; el suelo de cada sumando va por separado.
6. **El art. 14 quindecies no prorratea y su límite es global.** El precepto fija «un límite de deducción
   de 500 euros anuales» sin reparto entre contribuyentes, y el Manual práctico de Renta 2025 precisa que
   el límite es global e independiente del número de inmuebles y que en tributación conjunta cada miembro
   de la unidad familiar que realice la inversión con sus propios ingresos aplica su propio límite de 500
   euros. El reparto de los gastos entre los miembros lo hace el llamador antes de entregar la entrada
   (ADR 003 §4.2).
7. **El precio con sostenibilidad social es un hecho del llamador.** El párrafo segundo del art. 14
   quindecies remite a «la normativa del Principado de Asturias a estos efectos», que no está en
   `sources/MANIFEST.json`; mientras no existan precios de referencia autonómicos el Manual práctico de
   Renta 2025 aplica supletoriamente el sistema estatal de índices de referencia del precio del alquiler.
   El módulo recibe el hecho ya resuelto en `social_sustainability_price_lease` y no reconstruye el
   índice (ADR 003 §4.2). Lo mismo vale para la residencia en concejo en riesgo de despoblamiento
   (`residence_in_depopulation_risk_council`, art. 9 LIRPF y Decreto 83/2025) y para la condición
   subjetiva del art. 7.3 (`enhanced_rate_condition_met`), que el llamador mide a la fecha de devengo e
   incluye el año en que el contribuyente cumple los 36 años, según el Manual práctico de Renta 2025.

## `catala-metadata` congelada por el Planner

Spec del ticket `W2-AS-07` de `docs/wave2_backlog/asturias.json`, pegada completa y sin cambios (huella
`5959f33fbe8f0aad19a8b3c487422e479f4efa7ce12b2071ead9f055e43b1c95`).

```catala-metadata
declaration scope AsturiasRentDeduction:
  # Art. 7.1: 10 por ciento de las cantidades satisfechas en el período por arrendamiento
  # de la vivienda habitual, con un máximo de 500 euros. Art. 7.2: 30 por ciento con el
  # límite de 1.500 euros para los contribuyentes con residencia habitual en concejos en
  # riesgo de despoblamiento o en crisis demográfica, clasificados por el Decreto 83/2025.
  # Art. 7.3: 30 por ciento con el límite de 1.500 euros para los jóvenes de hasta 35 años,
  # familias numerosas, familias monoparentales y mujeres víctimas de violencia de género.
  # Los tres supuestos exigen que la base imponible no exceda de 35.000 euros en
  # tributación individual ni de 45.000 en tributación conjunta. Art. 7.7: prorrateo por
  # partes iguales entre los contribuyentes con derecho por los mismos bienes.
  # El Manual práctico de Renta 2025 precisa que el porcentaje y el límite incrementados se
  # aplican asimismo en el año en que el contribuyente cumple los 36 años: ese hecho entra
  # en `enhanced_rate_condition_met` y en `residence_in_depopulation_risk_council`, que el
  # llamador resuelve con el art. 9 LIRPF y el Decreto 83/2025.
  input rent_paid content money
  input residence_in_depopulation_risk_council content boolean
  input enhanced_rate_condition_met content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal deduction_percentage content decimal
  internal annual_cap content money
  internal deduction_before_sharing content decimal
  internal sharing_share content decimal
  output rent_deduction content money

declaration scope AsturiasLeaseManagementExpensesDeduction:
  # Art. 14 quindecies: el importe de las cantidades satisfechas en el ejercicio por gastos
  # de conservación y reparación, formalización de contratos de arrendamiento, primas de
  # seguros por daños e impagos y obtención de certificados de eficiencia energética
  # vinculados a arrendamientos de vivienda habitual retribuidos a precios con
  # sostenibilidad social, con un límite de deducción de 500 euros anuales.
  # El Manual práctico de Renta 2025 precisa que es un límite global, independiente del
  # número de inmuebles, y que en tributación conjunta cada miembro que realice la
  # inversión con sus propios ingresos aplica su propio límite de 500 euros: no hay
  # prorrateo, y el reparto de los gastos entre los miembros lo hace el llamador.
  input eligible_lease_expenses content money
  input social_sustainability_price_lease content boolean
  output lease_management_expenses_deduction content money
```

## `AsturiasRentDeduction` — artículo 7

```catala
scope AsturiasRentDeduction:
  # Arts. 7.1, 7.2 y 7.3: «siempre que la base imponible no exceda de 35.000 euros en tributación
  # individual ni de 45.000 euros en tributación conjunta». La base imponible es la suma de la base
  # imponible general y de la base imponible del ahorro. «No exceda» es `<=` (ADR 003 §1.1): los dos
  # umbrales dan derecho en su valor exacto. Una base imponible general negativa se conserva con su signo
  # (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la suma baja y el límite se cumple igual.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $35,000.00
    else (general_tax_base + savings_tax_base) <= $45,000.00

  # Art. 7.1: «El contribuyente podrá deducirse el 10 por ciento de las cantidades satisfechas en el
  # período impositivo por arrendamiento de la vivienda habitual». Regla general del `scope`.
  label deduction_percentage_art_7_1
  definition deduction_percentage equals 10%

  # Art. 7.1: «con un máximo de 500 euros». Es el límite del importe deducible, no una cota de la base.
  label annual_cap_art_7_1
  definition annual_cap equals $500.00

  # Art. 7.2: «el porcentaje de deducción será del 30 por ciento […] en caso de arrendamiento de vivienda
  # habitual por contribuyentes con residencia en concejos en riesgo de despoblamiento o en crisis
  # demográfica, así clasificados según lo dispuesto en el Decreto 83/2025». Es una excepción positiva de
  # la regla general, no una condición negativa (AGENTS.md §1.2); el hecho lo aporta el llamador.
  label deduction_percentage_art_7_2
  exception deduction_percentage_art_7_1
  definition deduction_percentage
  under condition residence_in_depopulation_risk_council
  consequence equals 30%

  # Art. 7.2: «con el límite de 1.500 euros» en ese supuesto.
  label annual_cap_art_7_2
  exception annual_cap_art_7_1
  definition annual_cap
  under condition residence_in_depopulation_risk_council
  consequence equals $1,500.00

  # Art. 7.3: «El porcentaje de deducción será del 30 por ciento […] en caso de arrendamiento de vivienda
  # habitual por jóvenes de hasta 35 años, familias numerosas, familias monoparentales y mujeres víctimas
  # de violencia de género, cualquiera que sea la ubicación del inmueble». Los cuatro colectivos entran
  # por el hecho `enhanced_rate_condition_met` que resuelve el llamador (nota 7).
  label deduction_percentage_art_7_3
  exception deduction_percentage_art_7_2
  definition deduction_percentage
  under condition enhanced_rate_condition_met
  consequence equals 30%

  # Art. 7.3: «con el límite de 1.500 euros» en ese supuesto.
  label annual_cap_art_7_3
  exception annual_cap_art_7_2
  definition annual_cap
  under condition enhanced_rate_condition_met
  consequence equals $1,500.00

  # Arts. 7.1 a 7.3: el porcentaje del supuesto que corresponda aplicado a «las cantidades satisfechas en
  # el período impositivo por arrendamiento de la vivienda habitual», acotado por el tope del supuesto.
  # La comparación y el producto se hacen en `decimal` para no redondear dos veces —el tope es un importe
  # legal en `money` y el porcentaje un `decimal`— (ADR 003 §3.c.1 y §3.d.1). El suelo en `0.0` cubre una
  # cantidad satisfecha negativa, dato fuera de dominio del llamador (ADR 003 §4.1, nota 5).
  definition deduction_before_sharing equals
    Decimal.max of 0.0,
      (Decimal.min of
        ((decimal of rent_paid) * deduction_percentage, (decimal of annual_cap)))

  # Art. 7.7: «el importe máximo de la deducción se prorrateará entre ellos por partes iguales». El divisor
  # es el número de contribuyentes con derecho y se acota a 1 para que un valor fuera de contrato no
  # divida por cero (ADR 003 §4.4, clase `zero_divisor`); así la fracción queda en `[0, 1]` (ADR 003
  # §3.e.2).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Arts. 7.1 a 7.3: con la base imponible por encima del límite de la modalidad no hay derecho a la
  # deducción en ninguno de los tres supuestos.
  label no_right_to_rent_deduction_art_7
  definition rent_deduction equals $0

  # Art. 7.1 a 7.3 y 7.7 con el límite de renta cumplido: el importe acotado, repartido por partes
  # iguales. La cadena se compone en `decimal` y la conversión a `money` es única (ADR 003 §3.c.1 y
  # §3.d.1); el suelo en `0.0` es el de la salida de la deducción (ADR 003 §4.1).
  label rent_deduction_art_7
  exception no_right_to_rent_deduction_art_7
  definition rent_deduction
  under condition income_limit_met
  consequence equals
    $1.00 * (Decimal.max of (0.0, (deduction_before_sharing * sharing_share)))
```

### Artículo 7 de la norma asturiana

###### Artículo 7. Deducción por arrendamiento de vivienda habitual.

1\. El contribuyente podrá deducirse el 10 por ciento de las cantidades satisfechas en el período impositivo por arrendamiento de la vivienda habitual, con un máximo de 500 euros y siempre que la base imponible no exceda de 35.000 euros en tributación individual ni de 45.000 euros en tributación conjunta.

2\. Siempre que la base imponible no exceda de 35.000 euros en tributación individual ni de 45.000 euros en tributación conjunta, el porcentaje de deducción será del 30 por ciento con el límite de 1.500 euros en caso de arrendamiento de vivienda habitual por contribuyentes con residencia en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias.

3\. El porcentaje de deducción será del 30 por ciento con el límite de 1.500 euros en caso de arrendamiento de vivienda habitual por jóvenes de hasta 35 años, familias numerosas, familias monoparentales y mujeres víctimas de violencia de género, cualquiera que sea la ubicación del inmueble, siempre que la base imponible no exceda de 35.000 euros en tributación individual ni de 45.000 euros en tributación conjunta.

4\. **(Suprimido)**

5\. Las condiciones necesarias para la consideración de familia numerosa y su clasificación por categorías se determinarán con arreglo a lo establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

6\. A los efectos de la presente deducción, se consideran miembros de familias monoparentales a las unidades familiares que cumplan los requisitos previstos en el artículo 12.

7\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos bienes para un mismo período impositivo, el importe máximo de la deducción se prorrateará entre ellos por partes iguales, aplicándose el beneficio fiscal únicamente en la declaración de aquéllos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

- <small>Se modifica el apartado 2 y se suprime el 4 por el art. 39.2 y 3 de la Ley 5/2025, de 31 de diciembre. [Ref. BOE-A-2026-2888](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2888)</small>

- <small>Se modifica por el 39.1 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>

- <small>Se modifica por el art. 39.4 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

- <small>Se modifica por el art. 38.3 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

- <small>Se modifica por el art. 39.2 de la Ley 3/2020, de 30 de diciembre. [Ref. BOE-A-2021-905](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-905)</small>

## `AsturiasLeaseManagementExpensesDeduction` — artículo 14 quindecies

```catala
scope AsturiasLeaseManagementExpensesDeduction:
  # Art. 14 quindecies: la deducción exige que el arrendamiento «corresponda a arrendamientos
  # retribuidos a precios con sostenibilidad social», hecho que resuelve el llamador (nota 7). Sin ese
  # requisito no hay deducción.
  label no_right_to_lease_management_expenses_deduction_art_14_quindecies
  definition lease_management_expenses_deduction equals $0

  # Art. 14 quindecies: «podrán deducirse el importe de las cantidades satisfechas en el ejercicio por
  # gastos de conservación y reparación, la formalización de contratos de arrendamiento, primas de
  # seguros por daños e impagos y la obtención de certificados de eficiencia energética vinculados con
  # tales arrendamientos, con un límite de deducción de 500 euros anuales». El importe es el gasto
  # acotado por el tope y no se prorratea (nota 6); el suelo en `$0` cubre un gasto negativo, dato fuera
  # de dominio del llamador (ADR 003 §4.1, nota 5). Paréntesis en el segundo argumento de `Money.min`
  # (docs/CATALA_1X_SPEC.md §6).
  label lease_management_expenses_deduction_art_14_quindecies
  exception no_right_to_lease_management_expenses_deduction_art_14_quindecies
  definition lease_management_expenses_deduction
  under condition social_sustainability_price_lease
  consequence equals
    Money.max of $0,
      (Money.min of eligible_lease_expenses, $500.00)
```

### Artículo 14 quindecies de la norma asturiana

###### Artículo 14 quindecies. Deducción por gastos derivados del arrendamiento de viviendas.

Los contribuyentes que obtengan rendimientos del capital inmobiliario por el arrendamiento de viviendas, cuando su destino sea el de vivienda habitual del arrendatario, siempre y cuando correspondan a arrendamientos retribuidos a precios con sostenibilidad social, podrán deducirse el importe de las cantidades satisfechas en el ejercicio por gastos de conservación y reparación, la formalización de contratos de arrendamiento, primas de seguros por daños e impagos y la obtención de certificados de eficiencia energética vinculados con tales arrendamientos, con un límite de deducción de 500 euros anuales.

Se considerará que el arrendamiento de vivienda habitual se retribuye a precios con sostenibilidad en virtud de lo previsto en la normativa del Principado de Asturias a estos efectos.

- <small>Se añade por el 39.5 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>
