> Module Galicia_assistance_and_internet_deductions
> Using Fiscal_types

# Decreto Legislativo 1/2011 (Galicia) — Artículos 5.Seis y 5.Ocho. Deducción por ayuda de terceras personas a mayores con discapacidad y deducción por nuevas tecnologías

Las dos deducciones de la cuota íntegra autonómica gallega que se apoyan en un gasto pagado a un
tercero: la ayuda que precisa un mayor de sesenta y cinco años con un grado de discapacidad del
65 % o más (art. 5.Seis) y la conexión a internet de alta velocidad del hogar (art. 5.Ocho). Cada
`scope` calcula y publica su propio importe; la aplicación a la cuota líquida autonómica, las
incompatibilidades del art. 5 y su suma son del ticket de cierre `W2-GA-15` (ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **Los requisitos condicionan el derecho entero, no un tramo del importe.** Cada `scope` lleva una
   regla general de importe `$0` y una sola `exception` con la conjunción de los requisitos de su
   artículo; el texto no establece prelación entre las letras, así que se exigen todas a la vez y la
   regla general no necesita condiciones negativas (AGENTS.md §1.2 y ADR 003 §4.3).
2. **Redondeo único en las dos cadenas.** El porcentaje se queda en `decimal`, sobre la base hay un
   solo producto, el tope legal entra con `Decimal.min` sobre esa misma cadena y la conversión a
   `money` es única (AGENTS.md §5.4, ADR 003 §3.c.1 y §3.d.1). Los dos importes legales del ticket
   —600 euros en el art. 5.Seis y 100 en el art. 5.Ocho— son topes del resultado, no umbrales que se
   comparen con nada: cortan el importe por arriba una sola vez. La misma cadena se acota por abajo
   con `Decimal.max of (0.0, …)`, de modo que el importe de la deducción nunca es negativo (ADR 003
   §4.1) y una base negativa del llamador no puede vencer al tope positivo del artículo.
3. **La edad y el grado se miden a la fecha de devengo.** `taxpayer_age` sale de
   `Fiscal_types.CompletedAge` sobre `taxpayer_birth_date` y `accrual_date` (art. 61.3.ª LIRPF y
   ADR 003 §1.3), de modo que «edad igual o superior a sesenta y cinco años» es `completed_age >= 65`
   y los 65 años exactos ya abren el derecho (ADR 003 §1.1). Una fecha de nacimiento posterior a la
   de devengo es un error del llamador, no un supuesto regulado por la norma (ADR 003 §4.4). «Grado
   de discapacidad igual o superior al 65 %» es `Fiscal_types.DisabilityLevel.AtLeast65`: el umbral
   vive en la enumeración del tipo y no se compara con ningún número del artículo.
4. **`requires_assistance_or_reduced_mobility` es la letra b).** El artículo exige que el
   contribuyente precise ayuda de terceras personas y que esa necesidad se acredite; el módulo no
   puede comprobar ninguna de las dos cosas y recibe el hecho ya resuelto por el llamador
   (ADR 003 §4.2). El nombre del contrato congelado añade la movilidad reducida, que la letra b) no
   nombra: el campo se lee como el requisito de la letra b) y no incorpora una condición material
   nueva.
5. **La base del art. 5.Seis.a) es la base imponible menos los mínimos personales y familiares.**
   Entra como `input` documentado y la modalidad de tributación decide el tope: 22.000 euros en
   individual y 31.000 en conjunta. «No exceda de» se traduce a `<=` (ADR 003 §1.1), así que el
   importe exacto del límite todavía tiene derecho. Una diferencia negativa no se acota a `$0` —el
   artículo no lo manda (ADR 003 §4.1)— y cumple el requisito. El suelo de `0` de la nota 2 alcanza
   al importe de la deducción, no a esta base: el artículo compara la diferencia con los mínimos tal
   cual llega y recortarla ocultaría un dato fuera de dominio del llamador.
6. **Las dos letras c) son exclusiones y se escriben negadas.** El art. 5.Seis.c) («no sea usuario de
   residencias públicas o concertadas») y el art. 5.Ocho.c) («No resultará de aplicación») niegan el
   supuesto en el propio BOE: la condición negativa es literal y por eso no es el atajo que prohíbe
   AGENTS.md §1.2.
7. **La letra c) del art. 5.Ocho agrupa dos exclusiones en una sola entrada.** El cambio de compañía
   con contrato anterior en otro ejercicio y el mantenimiento simultáneo de otras líneas contratadas
   en ejercicios anteriores comparten `provider_change_or_previous_lines`: el llamador pasa `true`
   cuando concurre cualquiera de los dos y el resultado es `$0` en ambos, como fija la nota del
   backlog.
8. **La letra b) del art. 5.Ocho entra en `line_for_sole_household_use`.** La entrada cubre las dos
   mitades de la letra —destino exclusivo del hogar y ausencia de vinculación a una actividad
   empresarial o profesional— porque el contrato congelado le da una sola entrada; separarlas
   exigiría cambiar la firma del `scope`.
9. **`contract_subscribed_in_period` es la letra a) y no necesita fecha.** El contrato se suscribe en
   el ejercicio y el módulo no recibe su fecha: el llamador resuelve el hecho contra el período
   impositivo y aporta el booleano (ADR 003 §4.2).
10. **La letra d) del art. 5.Ocho no añade cálculo.** El tope de 100 euros se aplica a todas las
    cantidades satisfechas en el ejercicio, con un solo contrato o con varios simultáneos;
    `internet_deduction_base` es ya esa suma y el tope corta una sola vez.

## Los dos `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/galicia.json`, huella
`05a1e6bb361c9611eaf5c7f4d327d01af7790c6b2399e3f7b7ed2608a32b54a9`). No se modifica sin pasar por
el Planner.

```catala-metadata
declaration scope GaliciaDisabledSeniorAssistanceDeduction:
  # Art. 5.Seis: «contribuyentes de edad igual o superior a sesenta y cinco años
  # afectados por un grado de discapacidad igual o superior al 65 %».
  input taxpayer_birth_date content date
  input accrual_date content date
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input requires_assistance_or_reduced_mobility content boolean
  # Art. 5.Seis: «el 10 % de las cantidades satisfechas a los terceros, con un límite
  # máximo de 600 euros».
  input third_party_assistance_deduction_base content money
  # Art. 5.Seis.a): límites de 22.000 euros en individual y 31.000 en conjunta.
  input tax_base_minus_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 5.Seis.c): «no sea usuario de residencias públicas o concertadas de la
  # Comunidad Autónoma de Galicia».
  input public_or_concerted_residence_user content boolean
  internal taxpayer_age content integer
  internal coefficient content decimal
  output disabled_senior_assistance_deduction content money

declaration scope GaliciaHighSpeedInternetDeduction:
  # Art. 5.Ocho: «el 30% de las cantidades satisfechas en concepto de cuota de alta y
  # cuotas mensuales, con un límite máximo de 100 euros».
  input internet_deduction_base content money
  # Art. 5.Ocho.a) y c): contrato suscrito en el ejercicio, uso exclusivo del hogar y no
  # ser un simple cambio de compañía ni convivir con otras líneas anteriores.
  input contract_subscribed_in_period content boolean
  input line_for_sole_household_use content boolean
  input provider_change_or_previous_lines content boolean
  internal coefficient content decimal
  output high_speed_internet_deduction content money
```

## Artículo 5.Seis. Deducción por sujetos pasivos discapacitados, de edad igual o superior a sesenta y cinco años, que precisen ayuda de terceras personas.

Los contribuyentes de edad igual o superior a sesenta y cinco años afectados por un grado de discapacidad igual o superior al 65 % y que precisen ayuda de terceras personas podrán deducir de la cuota íntegra autonómica el 10 % de las cantidades satisfechas a los terceros, con un límite máximo de 600 euros, siempre que:

a) La base imponible total menos los mínimos personal y familiar a efectos del IRPF no exceda de 22.000 euros en tributación individual o de 31.000 euros en tributación conjunta.

b) Se acredite la necesidad de la ayuda de terceras personas.

c) El contribuyente no sea usuario de residencias públicas o concertadas de la Comunidad Autónoma de Galicia.

Diez por ciento de lo pagado a terceras personas, cortado en 600 euros, con el derecho sujeto a
cinco hechos: los años cumplidos en el devengo (sesenta y cinco o más), el grado reconocido (65 % o
más), la necesidad de esa ayuda acreditada, la diferencia entre la base imponible y los mínimos
dentro del tope de la letra a) según la modalidad, y no ser usuario de una residencia pública o
concertada de Galicia (notas 1 a 6).

```catala
scope GaliciaDisabledSeniorAssistanceDeduction:
  # Art. 5.Seis, párrafo primero, con el art. 61.3.ª LIRPF: la edad se computa en años cumplidos a
  # la fecha de devengo y «edad igual o superior a sesenta y cinco años» es `>= 65` (nota 3,
  # ADR 002 y ADR 003 §1.3).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 5.Seis, párrafo primero: «el 10 % de las cantidades satisfechas a los terceros». El
  # porcentaje se queda en `decimal` hasta la única conversión a `money` (nota 2 y ADR 003 §3.c.1).
  definition coefficient equals 10%

  # Regla general del art. 5.Seis: sin los requisitos del párrafo primero y de las letras a) a c) no
  # hay deducción (nota 1).
  label no_right_to_disabled_senior_assistance_deduction_art_5_seis
  definition disabled_senior_assistance_deduction equals $0

  # Art. 5.Seis, párrafo primero y letras a) a c): sesenta y cinco años o más, grado de discapacidad
  # del 65 % o más, ayuda de terceras personas acreditada (letra b, nota 4), base imponible menos
  # mínimos dentro del tope de la letra a) según la modalidad (nota 5) y no ser usuario de
  # residencias públicas o concertadas de Galicia (letra c, nota 6; la condición negativa es literal
  # del BOE).
  label disabled_senior_assistance_deduction_art_5_seis
  exception no_right_to_disabled_senior_assistance_deduction_art_5_seis
  definition disabled_senior_assistance_deduction
  under condition
    taxpayer_age >= 65
    and taxpayer_disability_level = AtLeast65
    and requires_assistance_or_reduced_mobility
    and (if filing_mode = Individual
         then tax_base_minus_personal_and_family_allowance <= $22,000
         else tax_base_minus_personal_and_family_allowance <= $31,000)
    and not public_or_concerted_residence_user
  # El 10 % en un solo producto sobre `decimal`, el tope legal de 600 euros con `Decimal.min` sobre
  # esa misma cadena y el suelo de 0 en `Decimal.max` para que un importe fuera de dominio no genere
  # una deducción negativa ni venza al tope: una sola conversión a `money` (nota 2 y ADR 003 §3.d.1
  # y §4.1).
  consequence equals
    $1.00 * (Decimal.max of
               (0.0, Decimal.min of
                       (600.0, (decimal of third_party_assistance_deduction_base) * coefficient)))
```

## Artículo 5.Ocho. Deducción por gastos dirigidos al uso de nuevas tecnologías en los hogares gallegos.

Los contribuyentes que durante el ejercicio accedan a internet mediante la contratación de líneas de alta velocidad podrán deducir de la cuota íntegra autonómica el 30% de las cantidades satisfechas en concepto de cuota de alta y cuotas mensuales, con un límite máximo de 100 euros y según los requisitos siguientes:

a) Solo podrá aplicarse en el ejercicio en que se suscribe el contrato de conexión a líneas de alta velocidad.

b) La línea de alta velocidad contratada estará destinada al uso exclusivo del hogar y no estará vinculada al ejercicio de cualquier actividad empresarial o profesional.

c) No resultará de aplicación si el contrato de conexión supone simplemente un cambio de compañía prestadora del servicio y el contrato con la compañía anterior se realizó en otro ejercicio. Tampoco resultará de aplicación cuando se contrate la conexión a una línea de alta velocidad y el contribuyente mantenga, al mismo tiempo, otras líneas contratadas en ejercicios anteriores.

d) El límite máximo de la deducción se aplica respecto a todas las cantidades satisfechas durante el ejercicio, ya correspondan a un solo contrato de conexión, ya a varios que se mantengan simultáneamente.

Treinta por ciento de la cuota de alta y de las cuotas mensuales, cortado en 100 euros para el
conjunto del ejercicio, con el derecho sujeto a que el contrato se suscriba en el ejercicio, a que la
línea sea del hogar y no esté afecta a una actividad económica, y a que no sea un simple cambio de
compañía ni conviva con líneas anteriores (notas 1, 2 y 7 a 10).

```catala
scope GaliciaHighSpeedInternetDeduction:
  # Art. 5.Ocho, párrafo primero: «el 30% de las cantidades satisfechas en concepto de cuota de alta
  # y cuotas mensuales». El porcentaje se queda en `decimal` hasta la única conversión a `money`
  # (nota 2 y ADR 003 §3.c.1).
  definition coefficient equals 30%

  # Regla general del art. 5.Ocho: sin los requisitos de las letras a) a c) no hay deducción
  # (nota 1).
  label no_right_to_high_speed_internet_deduction_art_5_ocho
  definition high_speed_internet_deduction equals $0

  # Art. 5.Ocho, párrafo primero y letras a) a c): contrato suscrito en el ejercicio (letra a,
  # nota 9), línea de uso exclusivo del hogar y no vinculada a una actividad económica (letra b,
  # nota 8) y ausencia de las dos exclusiones de la letra c) —cambio de compañía con contrato
  # anterior en otro ejercicio y otras líneas anteriores que se mantienen, que comparten una única
  # entrada (nota 7); la condición negativa es literal del BOE—.
  label high_speed_internet_deduction_art_5_ocho
  exception no_right_to_high_speed_internet_deduction_art_5_ocho
  definition high_speed_internet_deduction
  under condition
    contract_subscribed_in_period
    and line_for_sole_household_use
    and not provider_change_or_previous_lines
  # El 30 % en un solo producto sobre `decimal`, el tope legal de 100 euros, único para todas las
  # cantidades del ejercicio (letra d, nota 10), con `Decimal.min` sobre esa misma cadena y el suelo
  # de 0 en `Decimal.max` para que un importe fuera de dominio no genere una deducción negativa ni
  # venza al tope: una sola conversión a `money` (nota 2 y ADR 003 §3.d.1 y §4.1).
  consequence equals
    $1.00 * (Decimal.max of
               (0.0, Decimal.min of
                       (100.0, (decimal of internet_deduction_base) * coefficient)))
```
