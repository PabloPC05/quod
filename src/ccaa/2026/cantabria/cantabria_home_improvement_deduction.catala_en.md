> Module Cantabria_home_improvement_deduction
> Using Fiscal_types

# W2-CB-09 — Deducción por obras de mejora en viviendas (art. 2.3)

Deducción de la cuota íntegra autonómica cántabra por las obras de mejora realizadas en viviendas o
en el edificio en que se encuentran: el 15 por 100 de las cantidades satisfechas, con el límite
anual de 1.000 euros en tributación individual y 1.500 en conjunta, incrementado en 500 euros por el
contribuyente con un grado de discapacidad igual o superior al 65 %. El `scope` calcula y publica el
importe de la deducción del período; su aplicación a la cuota líquida autonómica y el arrastre a los
dos ejercicios siguientes son del ticket de cierre de la comunidad y del llamador.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), líneas 146 a 165: los seis párrafos del apartado 3 del
art. 2, con las cuatro letras de los fines de las obras, la exclusión de las viviendas afectas a
actividad económica y elementos análogos, la regla de la base, el límite anual con su incremento y
la incompatibilidad con la deducción estatal y con las subvenciones. Se omiten las notas `<small>`
de consolidación (historial de reformas), que no forman parte del texto articulado
(`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los fines de las letras a) a d), la exclusión de las viviendas afectas y la regla de la base
   son acotaciones de la base, no datos del importe.** El apartado exige que las obras persigan uno
   de los cuatro fines, que se realicen en viviendas no afectas a una actividad económica ni en
   plazas de garaje, jardines, parques, piscinas o instalaciones deportivas, y que las cantidades
   estén justificadas con factura y satisfechas por medios distintos del efectivo. La
   `catala-metadata` congelada no lleva ninguna de esas entradas: `qualifying_works_expenses_paid`
   llega ya atribuida al declarante titular de la vivienda y depurada de esos conceptos, que el
   llamador resuelve contra la calificación de la Dirección General de Vivienda y contra el medio de
   pago (ADR 003 §4.2).
2. **El 15 por 100 se compone en `decimal` y se convierte a `money` una sola vez.** El porcentaje
   sobre la base se arrastra exacto en `deduction_before_cap` y la conversión ocurre en el único
   producto de la cadena (ADR 003 §3.c.1 y §3.d.1): la AEAT redondea al céntimo una sola vez al
   final y encadenar redondeos de `money` se aparta de la cifra oficial.
3. **El límite anual es un importe legal y se aplica en `money` con `Money.min`.** Tanto el tope de
   1.000 y 1.500 euros como su incremento de 500 euros son importes que la ley nombra, así que el
   tope se compara contra la deducción ya convertida (ADR 003 §3.b). El resultado se acota además en
   `$0`, la regla de las deducciones en cuota del ADR 003 §4.1: una base negativa, que es un dato
   fuera de dominio del llamador, nunca produce una deducción negativa.
4. **El incremento de 500 euros en tributación individual es disyuntivo y no se multiplica.** El
   párrafo cuarto lo condiciona a que «el contribuyente sea una persona con discapacidad y acredite
   un grado de discapacidad igual o superior al 65 %», es decir, a que haya al menos un declarante
   con ese grado; una sola persona física presenta la declaración individual, de modo que el
   contador se lee como una existencia —al menos un declarante con el grado— y no se multiplica:
   un dato inconsistente de quien llama no duplica el incremento.
5. **En tributación conjunta el incremento es de 500 euros por cada contribuyente con el grado.**
   El párrafo cuarto usa aquí un criterio de cuenta, no de existencia, y el Manual práctico de Renta
   2025 precisa que se toman en consideración todos los miembros de la unidad familiar que tengan el
   grado exigido «con independencia de que tengan o no rentas y de si han satisfecho o no cantidades
   que les den derecho a la deducción». Por eso la entrada es un contador y no un booleano, y se
   acota por abajo en `0` para que un contador negativo no reste del límite.
6. **El grado del 65 % lo acredita el llamador, y el contador lo refleja.** El porcentaje no entra
   como dato numérico en el `scope` porque la ley no lo usa para calcular el importe: solo decide
   quién suma los 500 euros de incremento. `declarants_with_disability_at_least_65` cuenta los
   declarantes que acreditan el grado del art. 60.3 LIRPF, y su valor de frontera es 0 frente a 1.
7. **El límite es anual y el arrastre no se acumula en el `scope`.** El párrafo cuarto permite
   deducir en los dos ejercicios siguientes las cantidades satisfechas y no deducidas por exceder
   del límite anual, y el Manual práctico precisa que la deducción pendiente de ejercicios anteriores
   se aplica antes que la del ejercicio. Ese arrastre es del llamador: este `scope` calcula la
   deducción del período y no acumula ejercicios.
8. **Las incompatibilidades del párrafo sexto acotan la base.** No dan derecho las cantidades por
   las que el contribuyente tenga derecho a practicarse alguna deducción estatal ni las que
   provengan de subvenciones no sujetas o exentas del Impuesto. Son exclusiones de la base que el
   llamador aplica antes de entregar `qualifying_works_expenses_paid` (ADR 003 §4.2); el `scope` no
   las reconstruye ni las consulta.

## Texto literal

### Artículo 2. Deducciones sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas. Apartado 3.

3\. Por obras de mejora en viviendas.

El contribuyente se podrá deducir un 15 por ciento de las cantidades satisfechas en obras realizadas, durante el ejercicio fiscal, en cualquier vivienda o viviendas de su propiedad, siempre que esté situada en la Comunidad de Cantabria, o en el edificio en la que la vivienda se encuentre, y que tengan por objeto:

a) Una rehabilitación calificada como tal por la Dirección General de Vivienda del Gobierno de Cantabria.

b) La mejora de la eficiencia energética, la higiene, la salud y protección del medio ambiente y la accesibilidad a la vivienda o al edificio en que se encuentra.

c) La utilización de energías renovables, la seguridad y la estanqueidad y, en particular, la sustitución de instalaciones de electricidad, agua, gas o calefacción.

d) Obras de instalación de infraestructuras de telecomunicación que permitan el acceso a Internet y a servicios de televisión digital en la vivienda del contribuyente.

No darán derecho a practicar esta deducción las obras que se realicen en viviendas afectadas a una actividad económica, plazas de garaje, jardines, parques, piscinas e instalaciones deportivas y otros elementos análogos.

La base de esta deducción estará constituida por las cantidades justificadas con factura y satisfechas mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que realicen tales obras. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

La deducción tendrá un límite anual de 1.000 euros en tributación individual y 1.500 en tributación conjunta. Estos límites se incrementarán en 500 euros en tributación individual cuando el contribuyente sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 %. En el caso de tributación conjunta el incremento será de 500 euros por cada contribuyente con dicha discapacidad. Las cantidades satisfechas en el ejercicio y no deducidas por exceder del límite anual, podrán deducirse en los dos ejercicios siguientes.

En ningún caso darán derecho a la aplicación de esta deducción, las cantidades satisfechas por las que el contribuyente tenga derecho a practicarse alguna deducción estatal o que provengan de subvenciones no sujetas o exentas del impuesto sobre la renta de las personas físicas que, en su caso, se hubieran percibido o estuvieran asociadas a la realización de dichas obras.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-09`, huella `d5ea1d1a9c684b14279b4ce0637c4e99629ea7ddeda236111e20c311d4294667`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CantabriaHomeImprovementDeduction:
  # Art. 2.3: «El contribuyente se podrá deducir un 15 por ciento de las cantidades satisfechas en
  # obras realizadas, durante el ejercicio fiscal, en cualquier vivienda o viviendas de su
  # propiedad, siempre que esté situada en la Comunidad de Cantabria» y que persigan alguno de los
  # fines de las letras a) a d).
  input qualifying_works_expenses_paid content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 2.3, párrafo cuarto: «La deducción tendrá un límite anual de 1.000 euros en tributación
  # individual y 1.500 en tributación conjunta. Estos límites se incrementarán en 500 euros en
  # tributación individual cuando el contribuyente sea una persona con discapacidad y acredite un
  # grado de discapacidad igual o superior al 65 %. En el caso de tributación conjunta el
  # incremento será de 500 euros por cada contribuyente con dicha discapacidad».
  input declarants_with_disability_at_least_65 content integer
  internal applicable_cap content money
  internal deduction_before_cap content decimal
  output home_improvement_deduction content money
```

## Implementación

```catala
scope CantabriaHomeImprovementDeduction:
  # Art. 2.3, párrafo primero: «un 15 por ciento de las cantidades satisfechas en obras realizadas».
  # El producto se arrastra en `decimal` y se convierte a `money` una sola vez al aplicar el tope
  # (ADR 003 §3.c.1 y §3.d.1); el tipo es exacto, sin redondeo intermedio.
  definition deduction_before_cap equals
    (decimal of qualifying_works_expenses_paid) * 15%

  # Art. 2.3, párrafo cuarto: «un límite anual de 1.000 euros en tributación individual y 1.500 en
  # tributación conjunta. Estos límites se incrementarán en 500 euros en tributación individual
  # cuando el contribuyente sea una persona con discapacidad y acredite un grado de discapacidad
  # igual o superior al 65 %. En el caso de tributación conjunta el incremento será de 500 euros por
  # cada contribuyente con dicha discapacidad». En individual el incremento es disyuntivo —basta el
  # contribuyente con el grado, y en una declaración individual no hay más—, así que el contador se
  # lee como una existencia (`>= 1`) y no se multiplica; en conjunta es una cuenta y se acota por
  # abajo en `0` para que un dato negativo no reste del límite. Los dos topes y el incremento son
  # importes legales en `money` y las sumas son exactas al céntimo (ADR 003 §3.b).
  definition applicable_cap equals
    if filing_mode = Individual then
      if declarants_with_disability_at_least_65 >= 1 then $1,500.00 else $1,000.00
    else
      $1,500.00
      + ($500.00 * (decimal of (Integer.max of (declarants_with_disability_at_least_65, 0))))

  # Art. 2.3, párrafos primero y cuarto: 15 por 100 de las cantidades satisfechas, con el límite
  # anual incrementado y el suelo en `$0` para una base negativa (ADR 003 §4.1). La conversión
  # desde `deduction_before_cap` es la única de la cadena: el tope y el suelo se aplican después,
  # sobre el importe ya en céntimos.
  definition home_improvement_deduction equals
    Money.max of ($0, (Money.min of (applicable_cap, ($1.00 * deduction_before_cap))))
```
