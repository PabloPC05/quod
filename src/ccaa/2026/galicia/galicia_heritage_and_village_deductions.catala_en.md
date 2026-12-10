> Module Galicia_heritage_and_village_deductions

# Decreto Legislativo 1/2011 (Galicia) — Artículos 5.Catorce y 5.Veinte

Deducciones de la cuota íntegra autonómica gallega por la rehabilitación de inmuebles situados en
centros históricos —con un tope de 9.000 euros sobre la deducción— y por la adquisición o
rehabilitación de viviendas en los proyectos de aldeas modelo —con una base máxima que depende del
destino de la vivienda—.

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`).

Decisiones de modelado que la letra de los dos epígrafes no cierra y que se aplican aquí:

1. **El límite de 9.000 euros del art. 5.Catorce acota la deducción, no la base.** El precepto
   concede el 15 % de las cantidades invertidas «con un límite de 9.000 euros» y no dice, como sí
   dice el art. 5.Veinte.1 de su base, que lo acotado sean las cantidades invertidas. El Manual de
   ayuda de Renta de la AEAT, en su apartado de deducciones autonómicas de Galicia titulado «Por
   rehabilitación de bienes inmuebles situados en centros históricos», lo lee igual: el límite
   máximo es el de la deducción. Leído como tope de la base, la deducción máxima sería de 1.350
   euros en lugar de 9.000.
2. **El art. 5.Veinte.1 acota la base, y su tope depende del destino de la vivienda.** El párrafo
   tercero fija 9.000 euros anuales «para el caso de construcciones destinadas a constituir la
   vivienda habitual de los contribuyentes» y 4.500 «en otro caso». El `scope` recibe ese destino
   como `housing_is_habitual_residence`, que es el hecho del que depende cuál de los dos topes se
   aplica; con el 15 %, la deducción máxima es de 1.350 euros y de 675 euros respectivamente.
3. **Redondeo único (AGENTS.md §5.4 y ADR 003 §3.d.1).** Las dos deducciones son un porcentaje
   sobre una base acotada: la acotación se hace en `money` —el tope es un importe legal y la
   comparación entre importes es exacta (ADR 003 §3.b)— y el 15 % se aplica después con un único
   producto, sin cadena que arrastrar en `decimal`. El paréntesis del tope y del producto evita la
   precedencia de `Money.min` y `Money.max` sobre la aritmética (docs/CATALA_1X_SPEC.md §6).
4. **La deducción no es negativa (ADR 003 §4.1).** Las dos deducciones minoran la cuota íntegra
   autonómica y su importe nunca es negativo: si una base fuera de dominio llegara negativa, la
   salida se acota en `$0` con `Money.max of $0, …`. Es la regla de las deducciones de la Oleada 2
   y no una excepción a la conservación del signo de las bases de los arts. 48.a y 50.3 LIRPF.
5. **Los requisitos de las letras y del número 2 entran como hecho acreditado.** El art. 5.Catorce
   exige que las obras «cumplan los siguientes requisitos» —los permisos y autorizaciones
   administrativas de la letra a) y la reconstrucción del inmueble con un coste global que exceda
   del 25 % del precio de adquisición o del valor de mercado de la letra b)—, y el art. 5.Veinte.1
   exige sus letras a) y b) y el número 2 exige los mismos requisitos de obra. El Planner los
   congela en un `requirements_met` por `scope`: son hechos que el llamador acredita —la
   pertenencia del bien al centro histórico delimitado por orden, el descuento de la parte
   proporcional del suelo y el cómputo de los dos años inmediatamente anteriores al inicio de las
   obras— y que el módulo no vuelve a calcular (ADR 003 §4.2 y §3.a).
6. **La incompatibilidad del último párrafo del art. 5.Veinte la resuelve el llamador (ADR 004
   §2).** La deducción por aldeas modelo es incompatible, para las mismas inversiones, con las
   previstas en los números trece y dieciocho del artículo, y la elección entre ellas es del
   contribuyente: cada `scope` calcula la suya y el llamador aporta `$0` en la base de las que no
   practique. No hay `label` ni `exception` porque el texto no impone prelación alguna, sino que
   deja elegir. El art. 5.Catorce no declara incompatibilidad propia en el texto fijado.
7. **Qué es frontera y qué no.** Los 9.000 euros del art. 5.Catorce son frontera de la deducción y
   se alcanzan con una base de 60.000 euros, así que la frontera se prueba en los 60.000,00 euros
   de base y en sus dos céntimos vecinos; los 9.000 y los 4.500 euros del art. 5.Veinte.1 son
   frontera de la base y se prueban en su importe exacto y en los dos céntimos vecinos de cada uno.
   El 15 % no es un umbral de comparación, sino un coeficiente que se prueba por el importe que
   produce, y el importe `$0` se prueba en `$0` y en `$0.01`. El 25 % y los dos años de las letras
   b) no pueden llevar frontera propia en estos `scope`: la spec congelada los agrega en
   `requirements_met` y el módulo no los compara (nota 5).

## Los `scope` del ticket

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/galicia.json`, ticket `W2-GA-11`,
huella `c5136097953c856d2d31b262b5aabdb0df27ae99487e077a8bb786d9bce3f973`) declara los dos `scope`
del módulo, uno por epígrafe:

```catala-metadata
declaration scope GaliciaHistoricCentreRehabilitationDeduction:
  # Art. 5.Catorce: «el 15 % de las cantidades invertidas en el ejercicio en la
  # rehabilitación de inmuebles situados en los centros históricos [...] con un límite de
  # 9.000 euros».
  input rehabilitation_deduction_base content money
  # Art. 5.Catorce, letras a) y b): permisos y autorizaciones y coste global de las
  # operaciones superior al 25 % del precio de adquisición o del valor de mercado.
  input requirements_met content boolean
  internal coefficient content decimal
  output historic_centre_rehabilitation_deduction content money

declaration scope GaliciaModelVillageHousingDeduction:
  # Art. 5.Veinte.1: «el 15 % de las cantidades satisfechas en el ejercicio para la
  # adquisición o rehabilitación de viviendas» en proyectos de aldeas modelo.
  input acquisition_deduction_base content money
  # Art. 5.Veinte.1, párrafo tercero: base máxima de 9.000 euros anuales si la vivienda es
  # la habitual del contribuyente y de 4.500 euros anuales en otro caso.
  input housing_is_habitual_residence content boolean
  # Art. 5.Veinte.1.a) y b) y número 2: terreno integrado en el proyecto, destino a
  # residencia y requisitos de las obras de rehabilitación.
  input requirements_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output model_village_housing_deduction content money
```

## Artículo 5.Catorce. Deducción por rehabilitación de bienes inmuebles situados en centros históricos.

Catorce. Deducción por rehabilitación de bienes inmuebles situados en centros históricos.

Los contribuyentes podrán deducir de la cuota íntegra autonómica el 15 % de las cantidades invertidas en el ejercicio en la rehabilitación de inmuebles situados en los centros históricos que mediante orden se determinen, con un límite de 9.000 euros.

A estos efectos, se considerarán rehabilitación las obras que cumplan los siguientes requisitos:

a) Que dispongan de los permisos y autorizaciones administrativas correspondientes.

b) Que tengan por objeto principal la reconstrucción del inmueble mediante la consolidación y el tratamiento de las estructuras, fachadas o cubiertas y otras obras análogas, siempre que el coste global de las operaciones de rehabilitación exceda del 25 % ciento del precio de adquisición, si se efectuó esta durante los dos años inmediatamente anteriores al comienzo de las obras de rehabilitación, o, en otro caso, del valor de mercado que tenga el inmueble en el momento de dicho inicio. A estos efectos, se descontará del precio de adquisición o del valor de mercado del inmueble la parte proporcional correspondiente al suelo. Cuando no se conozca el valor del suelo, este se calculará prorrateando el coste de adquisición satisfecho o el valor de mercado entre los valores catastrales del suelo y de la construcción de cada año.

En la orden que delimite los centros históricos se establecerá la justificación documental necesaria que acredite la pertenencia del bien a dicho centro.

Un solo apartado con dos reglas: el 15 % de las cantidades invertidas y el tope de 9.000 euros, que
acota la deducción y no la base (nota 1). Los requisitos de las letras a) y b) deciden si hay
derecho a la deducción (nota 5). El tope de 9.000 euros se lee en `money` y el producto es único
(nota 3).

```catala
scope GaliciaHistoricCentreRehabilitationDeduction:
  # Art. 5.Catorce: «el 15 % de las cantidades invertidas en el ejercicio en la rehabilitación de
  # inmuebles situados en los centros históricos».
  definition coefficient equals 15%

  # Regla general del art. 5.Catorce: la deducción alcanza solo a las obras que «cumplan los
  # siguientes requisitos», las de las letras a) y b) que el llamador resume en `requirements_met`
  # (nota 5). Sin ellos no hay deducción y la condición no se niega en ninguna otra rama
  # (AGENTS.md §1.2).
  label no_right_to_historic_centre_rehabilitation_deduction_art_5_catorce
  definition historic_centre_rehabilitation_deduction equals $0

  # Art. 5.Catorce: «el 15 % de las cantidades invertidas [...] con un límite de 9.000 euros». El
  # tope acota la deducción y no la base (nota 1): el producto se calcula entero y se acota después
  # con `Money.min`, un único redondeo sobre la base sin acotar y otro sobre el importe legal del
  # tope (nota 3). `Money.max of $0, …` mantiene no negativa toda deducción en cuota (nota 4). Los
  # paréntesis fijan la precedencia de `Money.min` y `Money.max`
  # (docs/CATALA_1X_SPEC.md §6).
  label historic_centre_rehabilitation_deduction_art_5_catorce
  exception no_right_to_historic_centre_rehabilitation_deduction_art_5_catorce
  definition historic_centre_rehabilitation_deduction
  under condition requirements_met
  consequence equals
    Money.max of
      $0,
      (Money.min of ($9,000, (rehabilitation_deduction_base * coefficient)))
```

## Artículo 5.Veinte. Deducción por adquisición y rehabilitación de viviendas en los proyectos de aldeas modelo.

Veinte. Deducción por adquisición y rehabilitación de viviendas en los proyectos de aldeas modelo.

1\. Los contribuyentes podrán deducir en la cuota íntegra autonómica el 15 % de las cantidades satisfechas en el ejercicio para la adquisición o rehabilitación de viviendas, siempre que:

a) Las viviendas se sitúen en terrenos que se integren en proyectos de aldeas modelo, de conformidad con lo previsto en la Ley 11/2021, de 14 de mayo, de recuperación de la tierra agraria de Galicia.

b) Las viviendas estén destinadas a residencia de los contribuyentes que las adquieran o rehabiliten, ya sea con carácter habitual o esporádico.

La base de esta deducción no podrá exceder de 9.000 euros anuales para el caso de construcciones destinadas a constituir la vivienda habitual de los contribuyentes. En otro caso, la base de la deducción no podrá exceder de 4.500 euros anuales.

La base de la deducción estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente, y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo décimo noveno de la Ley 36/2003, de 11 de noviembre, de medidas de reforma económica, y demás gastos de ella derivados. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se aminorarán en las cantidades obtenidas por la aplicación del citado instrumento.

2\. A los efectos de la presente deducción, tendrán la consideración de obras de rehabilitación aquellas que cumplan los siguientes requisitos:

a) Que dispongan de los permisos y autorizaciones administrativas correspondientes.

b) Que tengan por objeto principal la reconstrucción de la vivienda mediante la consolidación y el tratamiento de las estructuras, fachadas o cubiertas y otras obras análogas, siempre que el coste global de las operaciones de rehabilitación exceda del 25 % del precio de adquisición, si se efectuó esta durante los dos años inmediatamente anteriores al inicio de las obras de rehabilitación, o, en otro caso, del valor de mercado que tenga el inmueble en el momento de dicho inicio. A estos efectos, se descontará del precio de adquisición o del valor de mercado del inmueble la parte proporcional correspondiente al suelo. Cuando no se conozca el valor del suelo, este se calculará prorrateando el coste de adquisición satisfecho o el valor de mercado entre los valores catastrales del suelo y de la construcción de cada año.

Esta deducción resultará incompatible, para las mismas inversiones, con las previstas en los números trece y dieciocho.

Un solo apartado con tres reglas: el 15 % de las cantidades satisfechas en el ejercicio, la base
máxima según el destino de la vivienda (nota 2) y los requisitos de las letras del número 1 y del
número 2, que deciden si hay derecho a la deducción (nota 5). La base se acota antes del porcentaje
y el producto es único (nota 3).

```catala
scope GaliciaModelVillageHousingDeduction:
  # Art. 5.Veinte.1, párrafo tercero: la base de la deducción no puede exceder de 9.000 euros
  # anuales si la vivienda está destinada a constituir la vivienda habitual del contribuyente y de
  # 4.500 euros anuales «en otro caso» (nota 2). Son los dos importes legales que el texto nombra,
  # no un coeficiente.
  definition maximum_deduction_base equals
    if housing_is_habitual_residence then $9,000 else $4,500

  # Art. 5.Veinte.1: «el 15 % de las cantidades satisfechas en el ejercicio para la adquisición o
  # rehabilitación de viviendas».
  definition coefficient equals 15%

  # Regla general del art. 5.Veinte: la deducción exige que la vivienda se sitúe en terrenos
  # integrados en un proyecto de aldea modelo, que esté destinada a residencia del contribuyente y,
  # cuando las cantidades correspondan a obras, que estas cumplan los requisitos del número 2, que
  # el llamador resume en `requirements_met` (nota 5). Sin ellos no hay deducción.
  label no_right_to_model_village_housing_deduction_art_5_veinte
  definition model_village_housing_deduction equals $0

  # Art. 5.Veinte.1, párrafo tercero: «La base de esta deducción no podrá exceder de 9.000 euros
  # anuales [...] En otro caso, la base de la deducción no podrá exceder de 4.500 euros anuales». La
  # base acotada se multiplica una sola vez, de modo que el producto sobre `money` redondea un único
  # céntimo (nota 3), y la deducción se mantiene no negativa (nota 4). Los paréntesis fijan la
  # precedencia de `Money.min` y `Money.max` (docs/CATALA_1X_SPEC.md §6).
  label model_village_housing_deduction_art_5_veinte
  exception no_right_to_model_village_housing_deduction_art_5_veinte
  definition model_village_housing_deduction
  under condition requirements_met
  consequence equals
    Money.max of
      $0,
      ((Money.min of acquisition_deduction_base, maximum_deduction_base) * coefficient)
```
