> Module Cantabria_rent_deductions
> Using Fiscal_types

# W2-CB-02 — Deducción por arrendamiento de la vivienda habitual y su variante en municipios en riesgo de despoblamiento (arts. 2.1 y 2.11.1)

Las dos deducciones de la cuota íntegra autonómica cántabra que recaen sobre el alquiler de la
vivienda habitual: la regla general del art. 2.1, con los requisitos de las letras a) y b) y el
límite que distingue la tributación individual de la conjunta, y la deducción reforzada del
art. 2.11.1 para el arrendatario de una vivienda situada en un municipio afectado por riesgo de
despoblamiento. Cada `scope` calcula y publica su propio importe; la aplicación de los dos a la
cuota líquida autonómica y su suma son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), líneas 124 a 135 para el art. 2.1, 258 a 265 para el
chapeau del art. 2.11 y 266 a 269 para el art. 2.11.1. Se omiten las notas `<small>` de
consolidación (historial de reformas), que no forman parte del texto articulado
(`sources/README.md`). La letra a) del art. 2.1 está en la redacción del art. 2.Uno de la Ley de
Cantabria 5/2026, de 28 de abril, vigente desde el 1 de mayo de 2026: añade la alternativa de los
cuarenta años con dos o más hijos en el mínimo familiar y convierte la discapacidad en exoneración
del requisito de edad en lugar de una tercera alternativa. El Manual práctico de Renta 2025 sigue
describiendo la redacción anterior; manda el texto fijado y la discrepancia queda anotada como duda
de documento, no como cambio de cálculo.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los requisitos de las letras a) y b) son derecho a la deducción, no datos del importe.** Se
   modelan con una regla general de `$0` y una sola `exception` encadenada, sin condiciones
   negativas en la regla general (`AGENTS.md` §1.2 y ADR 003 §4.3): un único supuesto de hecho, los
   dos requisitos, no dos supuestos alternativos que pudieran concurrir y provocar un `Conflict`.
2. **Las tres alternativas de la letra a) son disyuntivas y no se acumulan.** Basta una —menos de
   treinta y seis años, menos de cuarenta con dos o más hijos en el mínimo familiar, o sesenta y
   cinco o más— y la segunda exige las dos cosas a la vez, la edad y los hijos. Nada se suma por
   cumplir dos alternativas, y la discapacidad del párrafo final no es una cuarta alternativa sino
   una exoneración del requisito entero.
3. **«Excedan del 10 por ciento» es una desigualdad estricta y se evalúa en `decimal`.** El
   producto del 10 por 100 de la renta se hace con `decimal of` sobre los dos importes para que el
   redondeo a céntimos de `money * decimal` no desplace el umbral hasta un céntimo (ADR 003 §3.a).
   Las tres alternativas de edad usan la desigualdad literal del texto: «menos de» es `<` y «o más»
   es `>=` (ADR 003 §1.1).
4. **La edad se computa a la fecha de devengo del Impuesto.** El art. 61.3.ª LIRPF toma la fecha de
   devengo como referencia de las circunstancias personales; el `scope` recibe las dos fechas y
   calcula los años cumplidos con `Fiscal_types.CompletedAge`, que es también la única
   implementación de la frontera del aniversario (ADR 001 y ADR 003 §1.3).
5. **El grado del 65 % es el del art. 60.3 LIRPF, no un porcentaje suelto.** Se recibe como
   `Fiscal_types.DisabilityLevel` y la exoneración se activa con `AtLeast65`; `Between33And65` y
   `None` no exoneran. Así el umbral no se puede pasar por un dato numérico fuera de la escala
   legal.
6. **Una sola conversión a `money` por deducción (ADR 003 §3.c.1 y §3.d.1).** El porcentaje sobre
   las cantidades satisfechas se compone en `decimal` (`deduction_before_cap`) y se convierte a
   `money` una única vez al aplicar el tope, que es un importe legal y por eso va en `money` con
   `Money.min` (ADR 003 §3.b). Solo entonces se acota el resultado con `Money.max of ($0, …)`, la
   regla de las deducciones en cuota del ADR 003 §4.1: una cantidad satisfecha negativa, que es un
   dato fuera de dominio del llamador, nunca produce una deducción negativa.
7. **El límite se elige por modalidad de tributación, no se reparte.** El párrafo segundo del
   art. 2.1 fija 300 euros en la declaración individual y 600 en la conjunta, y el art. 2.11.1 fija
   600 y 1.200 con el mismo criterio: el tope es de la declaración. La exigencia de que «al menos
   uno de los declarantes» reúna los requisitos entra como hecho ya depurado por el llamador, que
   entrega los datos personales del declarante que los cumple.
8. **La incompatibilidad del art. 2.11.1 con el art. 2.1 no se condiciona entre los dos `scope`.**
   El párrafo segundo la declara «para la misma vivienda» y la elección es del contribuyente: el
   llamador entrega `$0` en la deducción que no aplica y los dos `scope` se calculan por separado,
   sin que ninguno mire el resultado del otro.
9. **La base de la deducción la depura el llamador.** Los dos preceptos la limitan a las cantidades
   justificadas con factura o recibo y satisfechas por medios distintos del efectivo, y la
   residencia habitual del art. 2.11 remite al art. 72 LIRPF y a la orden autonómica de delimitación
   de municipios: nada de eso se reconstruye aquí (ADR 003 §4.2). `rent_amounts_paid` llega ya
   atribuida al declarante titular del contrato y `dwelling_in_depopulation_municipality` llega ya
   resuelto contra la orden vigente.

## Texto literal

### Artículo 2. Deducciones sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas. Apartado 1.

1\. Por arrendamiento de vivienda habitual.

El contribuyente podrá deducir el 10 por ciento, hasta un límite de 300 euros anuales de las cantidades satisfechas en el periodo impositivo por el arrendamiento de su vivienda habitual si reúne los siguientes requisitos:

a) Tener menos de treinta y seis años, o menos de cuarenta años y tener dos o más hijos incluidos en su mínimo familiar, o tener sesenta y cinco o más años. El contribuyente con discapacidad física, psíquica o sensorial que tenga la consideración legal de persona con discapacidad con un grado de disminución igual o superior al 65 % está exonerado de cumplir este requisito para poder aplicarse esa deducción.

b) Que las cantidades satisfechas en concepto de alquiler excedan del 10 por ciento de la renta del contribuyente.

En el caso de tributación conjunta, el importe máximo de la deducción será de 600 euros, pero al menos uno de los declarantes deberá reunir los requisitos enunciados anteriormente para tener derecho a gozar de esta deducción.

La base de esta deducción estará constituida por las cantidades justificadas con factura o recibo satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que sean arrendadores de la vivienda. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

### Artículo 2. Apartado 11. Chapeau y apartado 11.1.

11\. Deducciones aplicables a contribuyentes que tengan su residencia habitual en municipios afectados por riesgo de despoblamiento en Cantabria.

Se entenderá por municipios afectados por riesgo de despoblamiento en Cantabria los municipios incluidos en la orden por la que se aprueba la delimitación de municipios afectados por riesgo de despoblamiento en Cantabria aprobada por la Consejería competente en materia de despoblamiento.

Para determinar el concepto de residencia habitual se estará en los dispuesto en el artículo 72 de la Ley del Impuesto sobre la Renta de las Personas Físicas.

La base de las deducciones contempladas en los apartados 11.1, 11.2, 11.3 y 11.4 estará constituida por las cantidades justificadas con facturas o recibos y satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito a las personas o entidades que presten los servicios. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

11.1 Por contratos de arrendamiento de viviendas situadas en municipios afectados por riesgo de despoblamiento y que constituyan o vayan a constituir la vivienda habitual del arrendatario.

El arrendatario podrá deducir el 20 por ciento, hasta un límite de 600 euros anuales en tributación individual y 1.200 euros en tributación conjunta de las cantidades satisfechas en el periodo impositivo por el arrendamiento de su vivienda habitual. Esta deducción es incompatible con la aplicación de la deducción por arrendamiento de vivienda habitual prevista en el apartado 1 de este artículo.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-02`, huella `7c0e0f3af3d27a979e918e1fbb636527680de7d09d31980882aaba38d1dc256c`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CantabriaPrimaryResidenceRentDeduction:
  # Art. 2.1: «El contribuyente podrá deducir el 10 por ciento, hasta un límite de 300 euros
  # anuales de las cantidades satisfechas en el periodo impositivo por el arrendamiento de su
  # vivienda habitual», con los requisitos de las letras a) y b).
  input rent_amounts_paid content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 2.1.a): «Tener menos de treinta y seis años, o menos de cuarenta años y tener dos o más
  # hijos incluidos en su mínimo familiar, o tener sesenta y cinco o más años». Redacción de la
  # Ley 5/2026, vigente desde el 1-5-2026 (el Manual de Renta 2025 describe la anterior).
  input taxpayer_birth_date content date
  input children_in_taxpayer_personal_and_family_allowance content integer
  # Art. 2.1.a): la edad se mide a la fecha de devengo del Impuesto (art. 61.3.ª LIRPF).
  input accrual_date content date
  # Art. 2.1.a): «El contribuyente con discapacidad física, psíquica o sensorial que tenga la
  # consideración legal de persona con discapacidad con un grado de disminución igual o superior
  # al 65 % está exonerado de cumplir este requisito».
  input disability_level content Fiscal_types.DisabilityLevel
  # Art. 2.1.b): «Que las cantidades satisfechas en concepto de alquiler excedan del 10 por ciento
  # de la renta del contribuyente».
  input taxpayer_income content money
  internal taxpayer_age content integer
  internal age_requirement_met content boolean
  internal disability_exonerates_from_age_requirement content boolean
  internal rent_exceeds_ten_percent_of_income content boolean
  # Art. 2.1, párrafo segundo: 300 euros anuales en tributación individual y 600 en conjunta.
  internal applicable_cap content money
  internal deduction_before_cap content decimal
  output primary_residence_rent_deduction content money

declaration scope CantabriaDepopulationRentDeduction:
  # Art. 2.11.1: «El arrendatario podrá deducir el 20 por ciento, hasta un límite de 600 euros
  # anuales en tributación individual y 1.200 euros en tributación conjunta de las cantidades
  # satisfechas en el periodo impositivo por el arrendamiento de su vivienda habitual».
  input rent_amounts_paid content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 2.11 y 2.11.1: vivienda situada en un municipio afectado por riesgo de despoblamiento
  # delimitado por la Consejería competente (Orden PRE/1/2025) que constituya o vaya a constituir
  # la vivienda habitual del arrendatario. La base es la del art. 2.11, párrafo tercero.
  input dwelling_in_depopulation_municipality content boolean
  # Art. 2.11.1, párrafo segundo: es incompatible con la deducción del art. 2.1 para la misma
  # vivienda; la elección es del contribuyente, que entrega $0 en la que no aplica.
  internal applicable_cap content money
  internal deduction_before_cap content decimal
  output depopulation_rent_deduction content money
```

## Implementación

```catala
scope CantabriaPrimaryResidenceRentDeduction:
  # Art. 2.1.a) y art. 61.3.ª LIRPF: la edad se computa en años cumplidos a la fecha de devengo
  # del Impuesto, que el llamador entrega ya resuelta en `accrual_date` (ADR 001 y ADR 003 §1.3).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 2.1.a): las tres alternativas se leen con la desigualdad literal del texto —«menos de
  # treinta y seis años», «menos de cuarenta años y tener dos o más hijos incluidos en su mínimo
  # familiar», «sesenta y cinco o más años»— y no se acumulan: basta una (ADR 003 §1.1). La
  # segunda exige la edad y los hijos a la vez, y exige dos o más.
  definition age_requirement_met equals
    taxpayer_age < 36
    or (taxpayer_age < 40 and children_in_taxpayer_personal_and_family_allowance >= 2)
    or taxpayer_age >= 65

  # Art. 2.1.a), último inciso: el grado «igual o superior al 65 %» exonera del requisito de
  # edad; no lo rebaja ni lo sustituye por otra circunstancia. Es el grado del art. 60.3 LIRPF
  # que modela `Fiscal_types.DisabilityLevel` `AtLeast65`, no un porcentaje suelto.
  definition disability_exonerates_from_age_requirement equals
    disability_level = AtLeast65

  # Art. 2.1.b): el alquiler ha de «exceder» del 10 por 100 de la renta, desigualdad estricta. El
  # producto se hace en `decimal` para que el redondeo a céntimos de `money` no desplace el umbral
  # (ADR 003 §3.a).
  definition rent_exceeds_ten_percent_of_income equals
    (decimal of rent_amounts_paid) > 10% * (decimal of taxpayer_income)

  # Art. 2.1, párrafo segundo: 300 euros anuales en tributación individual y 600 en conjunta. El
  # párrafo exige además que al menos uno de los declarantes reúna los requisitos de la letra a),
  # hecho que el llamador entrega ya depurado en los datos personales del declarante.
  definition applicable_cap equals
    if filing_mode = Individual then $300 else $600

  # Art. 2.1, párrafo primero: el 10 por 100 de las cantidades satisfechas, arrastrado en `decimal`
  # hasta la conversión única a `money` (ADR 003 §3.c.1 y §3.d.1).
  definition deduction_before_cap equals
    (decimal of rent_amounts_paid) * 10%

  # Art. 2.1: sin el requisito de la letra a) —o la exoneración del último inciso— y sin el de la
  # letra b) no hay derecho a la deducción.
  label no_right_to_rent_deduction_art_2_1
  definition primary_residence_rent_deduction equals $0

  # Art. 2.1: 10 por 100 de las cantidades satisfechas, con el tope de 300 euros —600 en
  # tributación conjunta—, cuando concurre alguno de los supuestos de la letra a) y el alquiler
  # excede del 10 por 100 de la renta. El tope es un importe legal, en `money` y con `Money.min`
  # (ADR 003 §3.b); la conversión desde el `decimal` es la única de la cadena y el suelo en `$0`
  # cumple la regla de las deducciones en cuota del ADR 003 §4.1.
  label rent_deduction_art_2_1
  exception no_right_to_rent_deduction_art_2_1
  definition primary_residence_rent_deduction
  under condition
    (age_requirement_met or disability_exonerates_from_age_requirement)
    and rent_exceeds_ten_percent_of_income
  consequence equals
    Money.max of ($0, (Money.min of (applicable_cap, ($1.00 * deduction_before_cap))))
```

```catala
scope CantabriaDepopulationRentDeduction:
  # Art. 2.11.1: 600 euros anuales en tributación individual y 1.200 en conjunta, el mismo
  # criterio de tope por declaración que el art. 2.1 (ADR 003 §3.b).
  definition applicable_cap equals
    if filing_mode = Individual then $600 else $1,200

  # Art. 2.11.1: el 20 por 100 de las cantidades satisfechas, en `decimal` hasta la conversión
  # única a `money` (ADR 003 §3.c.1 y §3.d.1).
  definition deduction_before_cap equals
    (decimal of rent_amounts_paid) * 20%

  # Arts. 2.11 y 2.11.1: la deducción exige que la vivienda arrendada esté situada en un municipio
  # afectado por riesgo de despoblamiento —el llamador lo resuelve contra la orden de delimitación
  # y el art. 72 LIRPF, ADR 003 §4.2— y constituya o vaya a constituir la vivienda habitual del
  # arrendatario. La incompatibilidad con el art. 2.1 se declara en el párrafo segundo «para la
  # misma vivienda» y la elección es del contribuyente: este `scope` no condiciona ni consulta el
  # resultado del art. 2.1, y el llamador entrega `$0` en la deducción que no aplica.
  label no_right_to_depopulation_rent_deduction_art_2_11_1
  definition depopulation_rent_deduction equals $0

  # Art. 2.11.1: 20 por 100 de las cantidades satisfechas, con el tope de 600 euros —1.200 en
  # tributación conjunta—, y el suelo en `$0` para una cantidad satisfecha negativa (ADR 003 §4.1).
  label depopulation_rent_deduction_art_2_11_1
  exception no_right_to_depopulation_rent_deduction_art_2_11_1
  definition depopulation_rent_deduction
  under condition dwelling_in_depopulation_municipality
  consequence equals
    Money.max of ($0, (Money.min of (applicable_cap, ($1.00 * deduction_before_cap))))
```
