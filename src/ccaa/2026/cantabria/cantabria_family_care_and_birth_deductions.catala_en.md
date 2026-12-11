> Module Cantabria_family_care_and_birth_deductions
> Using Fiscal_types

# W2-CB-04 — Deducción por cuidado de familiares y deducción por nacimiento o adopción de hijos (arts. 2.2 y 2.10)

Las dos deducciones cántabras de la cuota íntegra autonómica que giran alrededor del cuidado de
los hijos: la del art. 2.2, que abona 100 euros por cada familiar que reúne los requisitos, y la
del art. 2.10, que abona 1.400 euros por cada nacimiento o adopción —1.600 si el hijo tiene un
grado de discapacidad igual o superior al 33 %— durante el ejercicio del hecho y los dos
siguientes, prorrateada por mitad en declaración individual. Cada `scope` calcula y publica su
propio importe; la aplicación a la cuota líquida autonómica, el reparto entre declarantes y la
suma con el resto de deducciones son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), líneas 136 a 145 para el art. 2.2 y 250 a 257 para el
art. 2.10. Se omiten las notas `<small>` de consolidación (historial de reformas), que no forman
parte del texto articulado (`sources/README.md`). El art. 2.10 está en la redacción del art. 2.Tres
de la Ley de Cantabria 5/2026: el Manual práctico de Renta 2025 ya publica la cuantía de 1.400 euros
y el prorrateo por mitad, pero no el incremento hasta 1.600 euros por discapacidad del hijo, que es
nuevo del ejercicio 2026.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los requisitos del art. 2.2 son derecho a la deducción, no datos del importe.** La convivencia
   de más de ciento ochenta y tres días —con la excepción de los menores de tres años—, el límite
   de rentas brutas anuales de 6.000 euros y su versión de 1,5 veces el IPREM en los supuestos de
   discapacidad, la edad menor de tres años, la edad mayor de setenta y el grado del 65 % se
   entregan ya depurados: los tres contadores entran netos de los familiares que no los cumplen
   (ADR 003 §4.2). El IPREM del ejercicio no está fijado en `sources/`, y las edades y los grados
   son circunstancias personales que el art. 61.3.ª LIRPF ancla al devengo: por eso aquí no se
   reconstruye ninguno de los cinco umbrales, y el contrato de cada entrada dice con qué cita los
   resuelve el llamador.
2. **Las tres cuantías de 100 euros se suman sin acumular supuestos.** Cada contador aporta una
   cuantía fija por familiar y nadie resta: un descendiente menor de tres años con un grado igual o
   superior al 65 % computa en los dos contadores y genera las dos cuantías, la del menor y la de la
   discapacidad, como concreta el Manual 2025 («procederá aplicar una deducción de 100 euros por
   descendiente y otros 100 euros por discapacidad»). El `scope` no deshace esa acumulación.
3. **El suelo en `$0` se aplica a cada contador por separado (ADR 003 §4.1).** Un contador negativo
   es un dato fuera de dominio del llamador (ADR 003 §4.4): se acota con `Integer.max of (…, 0)` en
   lugar de recortar la suma, de modo que un contador imposible no minora la cuantía de los otros
   dos y la deducción nunca resulta negativa.
4. **La cuantía fija se suma en `money` sin redondeos intermedios.** Cien euros por familiar es un
   importe legal con dos decimales y la suma de importes legales es exacta (ADR 003 §3.b): no hay
   cadena que arrastrar en `decimal` ni tope que aplicar.
5. **El incremento del art. 2.10 es una cuantía por hijo, no un porcentaje.** El hijo con grado
   igual o superior al 33 % aporta 1.600 euros y el resto 1.400 (ADR 003 §3.b), de modo que el
   importe por hijo se elige con el dato booleano que el llamador entrega ya resuelto contra el
   baremo del grado de discapacidad.
6. **El período de la deducción lo resuelve el llamador.** «En el ejercicio en que se produzca y los
   dos siguientes» es la pertenencia a la lista de hijos, no una condición que este `scope` vuelva a
   comprobar: quien llama entrega solo los hijos cuyo nacimiento o adopción devenga la deducción en
   el ejercicio, según el contrato del tipo `CantabriaBirthOrAdoption` que congela la spec.
7. **Una sola conversión a `money` (ADR 003 §3.d.1).** Las cuantías por hijo, su suma y el prorrateo
   se componen en `decimal` y se convierten a `money` una única vez, al final. Encadenar productos
   sobre `money` redondearía dos veces y desviaría un céntimo el importe que la AEAT calcula de una
   sola vez.
8. **La fracción de reparto se acota en `[0, 1]` por los dos extremos (ADR 003 §3.e.2 y §4.1).**
   Por abajo con `Decimal.max of 0.0, …`, que es además el suelo del resultado; por arriba con un
   `if` explícito, porque la biblioteca estándar de Catala 1.3.2 solo documenta `Decimal.max`, no
   `Decimal.min` (`docs/CATALA_1X_SPEC.md` §2). Una fracción de 1,5 no duplica la deducción y una
   negativa deja el importe en 0,00.
9. **La incompatibilidad con el art. 2.2 y la compatibilidad con la deducción estatal no se
   condicionan entre `scope`.** El art. 2.2, párrafo último, excluye de su cómputo a los hijos a los
   que se aplica la deducción del apartado 10 —salvo los ascendientes mayores de setenta y los
   familiares con el grado del 65 %, para los que la incompatibilidad no existe—, y esa depuración
   entra en los contadores. El art. 2.10, párrafo último, declara la deducción «compatible con la
   regulada por el Estado», así que no se declara incompatibilidad alguna con el art. 81 LIRPF.

## Texto literal

### Artículo 2. Deducciones sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas. Apartado 2.

2\. Por cuidado de familiares.

El contribuyente podrá deducir 100 euros por cada descendiente menor de tres años, por cada ascendiente mayor de setenta, y por cada ascendiente, descendiente, cónyuge o hermano con discapacidad física, psíquica o sensorial que tenga un grado de discapacidad igual o superior al 65 por ciento de acuerdo con el baremo a que se refiere el artículo 367 del texto refundido de la Ley General de la Seguridad Social, aprobado por Real Decreto Legislativo 8/2015, de 30 de octubre. Se tendrá derecho a la deducción, aunque el parentesco lo sea por afinidad. Para dar lugar a la deducción, el descendiente, ascendiente o familiar con discapacidad deberá, además, reunir los siguientes requisitos:

a) Convivir más de ciento ochenta y tres días del año natural con el contribuyente. Se exceptúa del cumplimiento de este requisito a los menores de tres años.

b) No tener rentas brutas anuales superiores a 6.000 euros. En los supuestos de discapacidad el límite será de 1,5 veces el IPREM.

Esta deducción será incompatible con la de los hijos a los que sea aplicable la deducción por nacimiento o adopción de hijo, prevista en el apartado 10. En ningún caso existirá esta incompatibilidad para los ascendientes mayores de setenta años o para ascendientes, descendientes, cónyuge o hermanos con el grado de discapacidad regulado en el primer párrafo de este apartado.

### Artículo 2. Apartado 10. Deducción por nacimiento o adopción de hijos.

10\. Deducción por nacimiento o adopción de hijos.

El contribuyente se podrá deducir 1.400 euros por nacimiento o adopción de hijos, en el ejercicio en que se produzca y los dos siguientes, prorrateándose por mitad a cada progenitor o adoptante en caso de declaración individual. Esta deducción será aplicable a los nacimientos y adopciones que se produzcan desde el 1 de enero de 2024.

La deducción se incrementará hasta 1.600 euros en el caso del nacimiento o la adopción de un hijo con un grado de discapacidad igual o superior al 33 %.

Esta deducción será compatible con la regulada por el Estado.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-04`, huella `de433e601c860976dfb1f04f50f1cebe21113beef67fc2a580528a50a2d98994`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CantabriaFamilyCareDeduction:
  # Art. 2.2: «El contribuyente podrá deducir 100 euros por cada descendiente menor de tres años,
  # por cada ascendiente mayor de setenta, y por cada ascendiente, descendiente, cónyuge o
  # hermano con discapacidad física, psíquica o sensorial que tenga un grado de discapacidad igual
  # o superior al 65 por ciento».
  # El Manual 2025 concreta que un descendiente menor de tres años con ese grado genera las dos
  # cuantías: «procederá aplicar una deducción de 100 euros por descendiente y otros 100 euros por
  # discapacidad», de modo que se suma en el contador de discapacidad y en el del menor de tres.
  input descendants_under_three content integer
  input ascendants_over_seventy content integer
  input relatives_with_disability_at_least_65 content integer
  internal family_members_count content integer
  output family_care_deduction content money

declaration structure CantabriaBirthOrAdoption:
  # Art. 2.10: hijo cuyo nacimiento o adopción genera la deducción en el período (el del
  # nacimiento o adopción y los dos siguientes): «en el ejercicio en que se produzca y los dos
  # siguientes».
  data child_with_disability_at_least_33 content boolean

declaration scope CantabriaBirthOrAdoptionDeduction:
  # Art. 2.10: «El contribuyente se podrá deducir 1.400 euros por nacimiento o adopción de hijos,
  # en el ejercicio en que se produzca y los dos siguientes, prorrateándose por mitad a cada
  # progenitor o adoptante en caso de declaración individual». «La deducción se incrementará hasta
  # 1.600 euros en el caso del nacimiento o la adopción de un hijo con un grado de discapacidad
  # igual o superior al 33 %».
  input children content list of CantabriaBirthOrAdoption
  # Art. 2.10: la mitad de la cuantía en declaración individual. La fracción se acota en [0, 1]
  # (ADR 003 §4.1 y §3.e.2). El Manual 2025 precisa que la mitad se aplica aunque el otro
  # progenitor no tenga derecho a la deducción.
  input prorated_share content decimal
  internal deduction_amount content decimal
  output birth_or_adoption_deduction content money
```

## Implementación

```catala
scope CantabriaFamilyCareDeduction:
  # Art. 2.2, párrafo primero: «100 euros por cada descendiente menor de tres años, por cada
  # ascendiente mayor de setenta, y por cada ascendiente, descendiente, cónyuge o hermano con
  # discapacidad física, psíquica o sensorial que tenga un grado de discapacidad igual o superior
  # al 65 por ciento». Los tres contadores entran ya netos: el llamador excluye a los familiares
  # que no conviven más de ciento ochenta y tres días del año natural —salvo los menores de tres
  # años, que están exentos de ese requisito—, a los que superan el límite de rentas brutas
  # anuales de 6.000 euros o de 1,5 veces el IPREM en los supuestos de discapacidad (ADR 003
  # §4.2), a los que no tienen la edad exigida y a los que no alcanzan el grado del 65 %. La
  # incompatibilidad con el art. 2.10, salvo para los ascendientes mayores de setenta y para los
  # familiares con el grado del 65 %, también viene resuelta: los hijos a los que se aplica la
  # deducción del apartado 10 no están en el contador del menor de tres años, y el menor de tres
  # años con el grado del 65 % sí está en los dos contadores, porque genera las dos cuantías
  # (Manual 2025: «100 euros por descendiente y otros 100 euros por discapacidad»).
  #
  # Art. 2.2 y ADR 003 §4.1: el suelo en `$0` se pone en cada sumando por separado, así que un
  # contador negativo —dato fuera de dominio del llamador, ADR 003 §4.4— no minora las cuantías de
  # los otros dos y la suma es, por construcción, no negativa.
  definition family_members_count equals
    Integer.max of (descendants_under_three, 0)
    + Integer.max of (ascendants_over_seventy, 0)
    + Integer.max of (relatives_with_disability_at_least_65, 0)

  # Art. 2.2: la cuantía es fija de 100 euros por familiar y la suma de importes legales se hace en
  # `money`, que es exacta y no redondea aquí (ADR 003 §3.b): no hay producto ni división que
  # encadenar ni tope legal que aplicar.
  definition family_care_deduction equals
    $100.00 * (decimal of family_members_count)
```

```catala
scope CantabriaBirthOrAdoptionDeduction:
  # Art. 2.10, párrafo primero y párrafo segundo: 1.400 euros «por nacimiento o adopción de hijos»
  # y 1.600 «en el caso del nacimiento o la adopción de un hijo con un grado de discapacidad igual
  # o superior al 33 %». Son dos cuantías por hijo, no un porcentaje (ADR 003 §3.b): el incremento
  # se elige con el dato booleano que el llamador entrega ya resuelto contra el baremo del grado de
  # discapacidad, y la lista solo trae los hijos cuyo nacimiento o adopción devenga la deducción
  # «en el ejercicio en que se produzca y los dos siguientes» (contrato del tipo que congela la
  # spec).
  #
  # Art. 2.10: «prorrateándose por mitad a cada progenitor o adoptante en caso de declaración
  # individual». La fracción se acota en [0, 1] por los dos extremos (ADR 003 §3.e.2): por abajo
  # con `Decimal.max of 0.0, …` y por arriba con un `if`, porque Catala 1.3.2 solo documenta
  # `Decimal.max` (`docs/CATALA_1X_SPEC.md` §2). El Manual 2025 precisa que la mitad se aplica
  # aunque el otro progenitor no tenga derecho, de modo que la fracción es un dato del llamador y
  # no se recalcula aquí.
  #
  # ADR 003 §3.d.1: las cuantías por hijo, su suma y el prorrateo se componen en `decimal` y la
  # conversión a `money` es única, al final; dos productos encadenados sobre `money` redondearían
  # dos veces.
  definition deduction_amount equals
    (Decimal.sum of
      (map each child among children to
        (if child.child_with_disability_at_least_33 then 1600.00 else 1400.00)))
    * (Decimal.max of 0.0, (if prorated_share > 1.0 then 1.0 else prorated_share))

  # Art. 2.10: el único redondeo de la cadena, al convertir el importe ya prorrateado a `money`.
  # El suelo en `$0` cubre una fracción negativa fuera de dominio (ADR 003 §4.1): la deducción en
  # cuota nunca es negativa y se queda en 0,00.
  definition birth_or_adoption_deduction equals
    $1.00 * (Decimal.max of 0.0, deduction_amount)
```
