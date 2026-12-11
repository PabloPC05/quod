> Module Cantabria_sport_and_environment_deductions
> Using Fiscal_types

# W2-CB-17 — Deducción para fomentar el ejercicio físico y la práctica deportiva y deducción por compromiso medioambiental (arts. 2.18 y 2.20)

Las dos deducciones de la cuota íntegra autonómica cántabra que la Ley 5/2026 añadió con efectos
desde el 1 de mayo de 2026: la del art. 2.18, que abona el 30 % de los gastos en servicios de
ejercicio físico y práctica deportiva con un tope de 150 euros anuales, y la del art. 2.20, que
abona la tasa municipal de recogida y tratamiento de residuos con un tope de 100 euros y con la
exigencia de acreditar la actuación medioambiental. Cada `scope` calcula y publica su propio
importe; la aplicación a la cuota líquida autonómica, el reparto entre declarantes en la
declaración y la suma con el resto de deducciones son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), líneas 450 a 473 para el art. 2.18 y 496 a 516 para el
art. 2.20. Se reproducen las notas `<small>` de consolidación que acompañan al bloque del art. 2.20
porque las dos deducciones se añadieron en la misma reforma (`art. 2.1 a 8 de la Ley 5/2026, de 28
de abril`) y son las que datan su entrada en vigor. El Manual práctico de Renta 2025 no publica
ninguna de las dos —el índice de la comunidad lista las vigentes en 2025 y no figuran—, de modo que
porcentajes, topes y requisitos se toman del texto fijado y no de una lectura administrativa.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El requisito de base liquidable del art. 2.18 es supuesto del derecho, no dato del importe.**
   «Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea
   inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta»
   condiciona la deducción entera, así que el `scope` declara una regla general de `$0` y una
   `exception` con la condición positiva `income_limit_met` (AGENTS.md §1.2 y ADR 003 §4.3). No se
   escribe `not income_limit_met` en ninguna parte: la regla general es un `label` propio, el
   derecho a la deducción es la única `exception`, y no hay dos supuestos legales que puedan
   concurrir sobre la misma definición.
2. **«Inferior a» es `<` en los dos límites (ADR 003 §1.1).** Los 22.946 euros en tributación
   individual y los 31.485 en conjunta quedan fuera del derecho: solo la base liquidable
   estrictamente menor lo abre. La modalidad de tributación elige el límite y se recibe como
   `Fiscal_types.FilingMode`; el `scope` no convierte una base individual en conjunta ni al revés.
3. **El prorrateo del art. 2.18 alcanza a las dos magnitudes de la cadena.** «Las cantidades
   satisfechas y el límite de la misma se prorratearán por partes iguales» significa que tanto el
   gasto como el tope se dividen entre los contribuyentes con derecho, de modo que dividir el gasto
   y el tope por el mismo número es equivalente a calcular la deducción conjunta y repartirla, y
   además deja el redondeo en un solo punto (ADR 003 §3.d.1). El tope de 150 euros es anual y por
   contribuyente, y por eso se prorratea con el gasto.
4. **Un solo redondeo por deducción (ADR 003 §3.d.1).** El porcentaje, el tope y el reparto se
   componen en `decimal` —`prorated_deduction`— y la conversión a `money` es única, al final.
   Encadenar `money * decimal` y después `/ decimal` redondearía dos veces: con 1.000 euros y siete
   contribuyentes el tope repartido es 21,428571 y la respuesta legal es 21,43, no el 21,42 que deja
   el truncamiento.
5. **Suelo en `$0` en las dos deducciones (ADR 003 §4.1).** Un gasto o una tasa negativos son datos
   fuera de dominio del llamador (ADR 003 §4.4) y la deducción en cuota nunca es negativa, así que
   la salida se acota con `Decimal.max of 0.0, …` antes de la conversión única a `money`.
6. **Divisores a salvo de cero con `Integer.max of (n, 1)`.** `taxpayers_with_right_to_the_deduction`
   tiene precondición `>= 1` en las dos deducciones y su contrato lo dice; el suelo en 1 evita que un
   divisor imposible convierta la cadena en una división por cero, y no inventa un reparto distinto
   del que la ley describe.
7. **El art. 2.20 tiene límite doble y ningún porcentaje.** «El límite de esta deducción será el
   importe satisfecho por la citada tasa, con un máximo de 100 euros»: la base es la tasa
   efectivamente satisfecha, el tope es su importe y, además, 100 euros —que el párrafo primero
   expresa como máximo «por realización de actuaciones medioambientales»—. Modelar los dos topes de
   una vez con `Decimal.min of (tasa, 100.0)` y prorratear después el resultado es lo mismo que
   prorratear cada tope por separado, y deja una sola cadena y un solo redondeo.
8. **Los requisitos que no son un importe se entregan resueltos.** La lista cerrada de servicios del
   art. 2.18 —gimnasios e instalaciones deportivas, entidades inscritas en el Registro de entidades
   deportivas de Cantabria, clases y licencias federativas—, la exigencia de que los servicios «estén
   originados en el periodo impositivo y sean realizados en el ámbito territorial de Cantabria», la
   factura y el medio de pago distinto del efectivo, y en el art. 2.20 la condición de propietario o
   arrendatario de la vivienda habitual en Cantabria y el certificado de participación en la actuación
   medioambiental son supuestos del derecho que el llamador depura antes de entregar la base
   (ADR 003 §4.2 y §4.4): el `scope` recibe solo importes ya admitidos y no reconstruye ninguno de
   esos hechos, que además no están en `sources/` como datos del contribuyente.

## Texto literal

### Artículo 2. Apartado 18. Deducción para fomentar el ejercicio físico y la práctica deportiva.

18\. Deducción para fomentar el ejercicio físico y la práctica deportiva.

El contribuyente se podrá deducir el 30 % de los gastos del contribuyente, del cónyuge y de aquellas personas que den derecho a la aplicación del mínimo personal y familiar en servicios relativos al ejercicio físico y la práctica deportiva.

El límite máximo de esta deducción será 150 euros anuales.

Cuando varios contribuyentes tengan derecho a la aplicación de esta deducción, las cantidades satisfechas y el límite de la misma se prorratearán por partes iguales.

Exclusivamente darán derecho a esta deducción las cantidades desembolsadas por los siguientes servicios relativos al ejercicio físico y la práctica deportiva:

a) Los prestados en gimnasios e instalaciones deportivas.

b) Los prestados por las entidades inscritas en el Registro de entidades deportivas de Cantabria.

c) Las clases para la práctica del deporte o la educación física.

d) Las licencias federativas emitidas por una federación deportiva de Cantabria.

Asimismo, será necesario que los servicios estén originados en el periodo impositivo y sean realizados en el ámbito territorial de Cantabria.

Requisito para la deducción: Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.

La base de esta deducción estará constituida por las cantidades justificadas con factura y satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que presten los servicios. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

### Artículo 2. Apartado 20. Deducción por compromiso medioambiental.

20\. Deducción por compromiso medioambiental.

El contribuyente podrá deducirse hasta un máximo de 100 euros por realización de actuaciones medioambientales tales como la adhesión a programas voluntarios de compostaje doméstico o comunitario o de separación y recogida separada de materia orgánica separable, la participación en recogidas separadas para la posterior preparación para la reutilización y reciclado, aportaciones a puntos limpios o cualquier otra que reduzca la generación de residuos domésticos por el ciudadano.

El contribuyente deberá ser propietario o arrendatario de una vivienda, que constituya su residencia habitual, en el territorio de la Comunidad Autónoma de Cantabria por la que pague la tasa municipal por la prestación del servicio de recogida y tratamiento de los residuos. El límite de esta deducción será el importe satisfecho por la citada tasa, con un máximo de 100 euros. En el caso de que varios propietarios o arrendatarios de la vivienda tuviesen derecho a la deducción se prorrateará entre todos ellos.

Para la aplicación de esta deducción deberá aportarse documento acreditativo del pago de la tasa municipal por la prestación del servicio de recogida y tratamiento de los residuos y el certificado de la participación en las actuaciones medioambientales que dan lugar a la deducción expedido por un Ayuntamiento, Mancomunidad, empresa pública, o asociación, fundación u otra institución cuya finalidad sea reducir la generación de residuos en origen, con los que el Gobierno de Cantabria haya firmado el oportuno convenio.

- <small>Se modifican los apartados 1.a), 7, 10, 14, 15 y se añaden los apartados 18 a 20 por el art. 2.1 a 8 de la Ley 5/2026, de 28 de abril. [Ref. BOE-A-2026-10431](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-10431)</small>

- <small>Se modifica el apartado 11 y se añaden los apartados 15, 16 y 17 por el art. 3.1 a 4 de la Ley 3/2024, de 23 de diciembre. [Ref. BOE-A-2025-643](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-643)</small>

- <small>Se modifica por el art. 3.2 a 9 de la Ley 3/2023, de 26 de diciembre de 2023. [Ref. BOE-A-2024-1373](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1373)</small>

- <small>Se modifican los apartados 5, 11 y se añade el 13, por el art. 4.1 y 2 y la disposición adicional 4.7 de la Ley 11/2022, de 28 de diciembre. [Ref. BOE-A-2023-3297](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3297)</small>

- <small>Se deroga el apartado 11.1.2 por el art. 2.2 de la Ley 11/2021, de 23 de diciembre. [Ref. BOE-A-2022-2180](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-2180)</small>

- <small>Téngase en cuenta que esta derogación entra en vigor el 31 de diciembre de 2021, según establece la disposición final 3 de la citada Ley.</small>

- <small>Se modifica el apartado 11.1.2 y se deja sin efecto el apartado 11.4 por el art. 2.1 y 2 de la Ley 12/2020, de 28 de diciembre. [Ref. BOE-A-2021-842](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-842)</small>

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-17`, huella `dfab9ac7ca869b0837a1154913e20667fab8c839e748c10a078a2526a2e9aeb1`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CantabriaSportDeduction:
  # Art. 2.18: «El contribuyente se podrá deducir el 30 % de los gastos del contribuyente, del
  # cónyuge y de aquellas personas que den derecho a la aplicación del mínimo personal y familiar
  # en servicios relativos al ejercicio físico y la práctica deportiva. El límite máximo de esta
  # deducción será 150 euros anuales».
  input sport_and_physical_activity_expenses_paid content money
  # Art. 2.18: «Cuando varios contribuyentes tengan derecho a la aplicación de esta deducción, las
  # cantidades satisfechas y el límite de la misma se prorratearán por partes iguales».
  # Precondición: >= 1.
  input taxpayers_with_right_to_the_deduction content integer
  # Art. 2.18, párrafo final: «Que la base liquidable del periodo, después de las reducciones por
  # mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485
  # euros en tributación conjunta».
  input taxpayer_income_minus_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal prorated_deduction content decimal
  output sport_deduction content money

declaration scope CantabriaEnvironmentalCommitmentDeduction:
  # Art. 2.20: «El contribuyente podrá deducirse hasta un máximo de 100 euros por realización de
  # actuaciones medioambientales [...]. El límite de esta deducción será el importe satisfecho por
  # la citada tasa, con un máximo de 100 euros. En el caso de que varios propietarios o
  # arrendatarios de la vivienda tuviesen derecho a la deducción se prorrateará entre todos ellos».
  input waste_collection_fee_paid content money
  # Art. 2.20: número de propietarios o arrendatarios de la vivienda con derecho a la deducción,
  # que es el divisor del prorrateo. Precondición: >= 1.
  input taxpayers_with_right_to_the_deduction content integer
  internal prorated_deduction content decimal
  output environmental_commitment_deduction content money
```

## Implementación

```catala
scope CantabriaSportDeduction:
  # Art. 2.18, párrafo final: «Que la base liquidable del periodo, después de las reducciones por
  # mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485
  # euros en tributación conjunta». «Inferior a» es `<` en los dos límites (ADR 003 §1.1): los
  # 22.946 y los 31.485 euros exactos quedan fuera del derecho. La modalidad de tributación elige
  # el límite y llega como `Fiscal_types.FilingMode`; la base se compara tal como entra, con su
  # signo, porque el artículo no manda recortarla y el ADR 003 §4.1 solo admite el suelo en la
  # deducción misma.
  definition income_limit_met equals
    taxpayer_income_minus_allowance <
      (if filing_mode = Joint then $31,485 else $22,946)

  # Art. 2.18, párrafos primero a tercero: el 30 % de los gastos, con el tope de 150 euros anuales
  # y el prorrateo «por partes iguales» de «las cantidades satisfechas y el límite de la misma»
  # entre los contribuyentes con derecho (nota 3). Dividir el gasto y el tope por el mismo número
  # deja la misma cuota por contribuyente que repartir la deducción conjunta.
  #
  # ADR 003 §3.d.1: porcentaje, tope y reparto se componen en `decimal` y el redondeo a céntimos es
  # único, al convertir la salida a `money`; encadenar `money * decimal` y después dividir
  # redondearía dos veces. Art. 2.18 y ADR 003 §4.1: un gasto negativo es un dato fuera de dominio
  # (ADR 003 §4.4) y el suelo se aplica en la salida, no aquí, para no perder el signo antes del
  # tope. El divisor tiene precondición `>= 1` en el contrato y se acota a 1 para no dividir por
  # cero si el llamador la incumple.
  definition prorated_deduction equals
    Decimal.min of
      (((decimal of sport_and_physical_activity_expenses_paid) * 30%
        / (decimal of (Integer.max of (taxpayers_with_right_to_the_deduction, 1)))),
       (150.00 / (decimal of (Integer.max of (taxpayers_with_right_to_the_deduction, 1)))))

  # Art. 2.18, párrafo octavo: sin cumplir el requisito de base liquidable no hay deducción. Es la
  # regla general del `scope`; el derecho es la única `exception` y lleva condición positiva
  # (AGENTS.md §1.2 y ADR 003 §4.3).
  label no_right_to_sport_deduction_art_2_18
  definition sport_deduction equals $0

  # Art. 2.18, párrafos primero a tercero y ADR 003 §3.d.1: el 30 % del gasto prorrateado, con el
  # tope de 150 euros también prorrateado, ya en `decimal`. La conversión a `money` es única y el
  # suelo en `$0` cubre un gasto negativo fuera de dominio, porque una deducción en cuota nunca es
  # negativa (ADR 003 §4.1).
  label sport_deduction_art_2_18
  exception no_right_to_sport_deduction_art_2_18
  definition sport_deduction
  under condition income_limit_met
  consequence equals $1.00 * (Decimal.max of 0.0, prorated_deduction)
```

```catala
scope CantabriaEnvironmentalCommitmentDeduction:
  # Art. 2.20, párrafo segundo: «El límite de esta deducción será el importe satisfecho por la
  # citada tasa, con un máximo de 100 euros» y «se prorrateará entre todos ellos» cuando varios
  # propietarios o arrendatarios tengan derecho. El límite es doble —la tasa efectivamente
  # satisfecha y 100 euros— y se compone con `Decimal.min` antes de repartirlo, que es equivalente
  # a repartir cada tope por separado y deja una sola cadena con un solo redondeo (ADR 003 §3.d.1).
  # Una tasa negativa es un dato fuera de dominio (ADR 003 §4.4) y el suelo se aplica en la salida
  # (ADR 003 §4.1). El divisor tiene precondición `>= 1` en el contrato y se acota a 1 para no
  # dividir por cero si el llamador la incumple.
  definition prorated_deduction equals
    (Decimal.min of ((decimal of waste_collection_fee_paid), 100.00))
    / (decimal of (Integer.max of (taxpayers_with_right_to_the_deduction, 1)))

  # Art. 2.20, párrafo primero y segundo: la tasa municipal de recogida y tratamiento de residuos
  # con el tope de 100 euros, prorrateada entre los propietarios o arrendatarios con derecho. La
  # conversión a `money` es la única de la cadena y el suelo en `$0` impide que una tasa negativa
  # devuelva una deducción negativa (ADR 003 §4.1).
  definition environmental_commitment_deduction equals
    $1.00 * (Decimal.max of 0.0, prorated_deduction)
```
