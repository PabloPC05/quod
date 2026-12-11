> Module Galicia_empty_dwelling_deductions

# Decreto Legislativo 1/2011 (Galicia) — Artículos 5.Veintidós y 5.Veintitrés

Las dos deducciones de la cuota íntegra autonómica gallega que premian poner en arrendamiento una
vivienda que estaba vacía: la del art. 5.Veintidós, que devuelve el 15 % de lo gastado en adecuar el
inmueble, y la del art. 5.Veintitrés, que entrega 500 euros por vivienda en el primer período en que
se arrienda. Las dos comparten los requisitos de vacancia previa, parentesco del arrendatario y
número máximo de viviendas, y las dos prohíben que la deducción deje la cuota autonómica negativa.

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **Los dos topes de la base del art. 5.Veintidós son el mismo techo en dos horizontes.** El
   apartado 2 fija «la base máxima ... 9.000 euros por vivienda» y el apartado 3 «la base máxima
   anual ... 3.000 euros por vivienda»; el Manual práctico de Renta 2025 de la AEAT (capítulo
   «Comunidad Autónoma de Galicia», epígrafe «Por gastos derivados de la adecuación de un inmueble
   vacío con destino al arrendamiento como vivienda», «Cuantía y base máxima de la deducción»)
   reproduce tal cual los dos importes y añade que el exceso sobre la base máxima anual «podrá
   deducirse con el mismo límite en los 2 ejercicios siguientes». 3.000 × 3 ejercicios = 9.000: en
   un período impositivo solo puede morder el tope anual y el de 9.000 euros se agota en el
   arrastre, que es del llamador (ADR 003 §4.2). Leído al revés —9.000 como tope del período— la
   deducción máxima del ejercicio se multiplicaría por tres, de 450 a 1.350 euros; los tests de
   8.999,99, 9.000,00 y 9.000,01 euros de base con una sola vivienda fijan 450,00 euros.
2. **El tope del apartado 5 es total y anual, no por vivienda.** El texto eleva «hasta 6.000 euros
   la base máxima total anual» cuando convivan en el tiempo la deducción «para dos o para las tres
   viviendas»: con dos o tres viviendas el tope del ejercicio es 6.000 euros, no 3.000 por cada una
   (que darían 6.000 y 9.000). El test de tres viviendas con 7.000,00 euros de base fija los 900,00
   euros de deducción máxima que produce ese tope. Los dos importes son iguales «tanto en
   tributación individual como en tributación conjunta» —lo dice el propio apartado 3 y lo repite el
   Manual—, de modo que la modalidad de declaración no duplica el tope y el contrato congelado no la
   recibe.
3. **Sin vivienda arrendada en el período no hay base.** El apartado 1 limita la deducción al
   «periodo impositivo en que se constituya el arrendamiento» y el apartado 5 solo eleva el tope
   «para dos o para las tres viviendas»: con cero viviendas no hay arrendamiento constituido y el
   tope vale `$0`, de modo que la deducción es nula sin una segunda regla ni una condición negativa
   sobre `requirements_met` (AGENTS.md §1.2).
4. **Redondeo único (AGENTS.md §5.4 y ADR 003 §3.d.1).** En el art. 5.Veintidós la base se acota con
   `Money.min` —una comparación exacta entre importes (ADR 003 §3.b)— y el 15 % se aplica después
   con un solo producto sobre `money`, sin cadena que arrastrar en `decimal`. En el art. 5.Veintitrés
   la suma de las cuantías legales (500 euros por vivienda, un entero por 500 sin fracción de
   céntimo) es exacta en `money`, y el único redondeo de la cadena es el producto por el porcentaje
   de participación: el `money` intermedio `deduction_before_share` es legítimo porque es él mismo
   un importe legal (ADR 003 §3.c.2) y la conversión de la cadena se hace una sola vez. El
   porcentaje que prorratea el apartado 2 es el «porcentaje de participación en la propiedad del
   inmueble», que el Manual concreta en «el porcentaje de participación en la plena propiedad o en
   el usufructo del inmueble»: el usufructuario también prorratea, y por eso el dato entra como
   entrada `decimal` que el llamador calcula con el título que corresponda.
5. **Los requisitos son derecho a la deducción, no datos del cálculo.** Los del apartado 4 del
   art. 5.Veintidós y los del apartado 3 del art. 5.Veintitrés —salvo la letra b)— deciden si hay
   deducción y no un tramo de su importe: se modelan con una regla general de importe `$0` y una
   `exception` con el hecho acreditado, sin condiciones negativas en la regla general (AGENTS.md
   §1.2 y ADR 003 §4.3). Una sola excepción por `scope` basta porque ninguno de los dos artículos
   establece prelación entre sus requisitos: se exigen todos a la vez. En ese hecho entran los
   presupuestos que el módulo no puede comprobar y que el llamador acredita (ADR 003 §4.2): la
   vacancia de al menos un año anterior al inicio de las obras o a la formalización del contrato,
   la conclusión de las obras en dos años, el arrendamiento en seis meses, el valor de referencia
   del inmueble sin superar 250.000 euros, el parentesco del arrendatario hasta el tercer grado, el
   máximo de tres viviendas, la duración mínima de tres años y su interrupción.
6. **La letra b) del art. 5.Veintitrés.3 sí se compara en el módulo.** El contrato congelado recibe
   `monthly_rent` en lugar de agregarla en `requirements_met`: «no supere los 700 euros» es
   `<= $700` (ADR 003 §1.1) y el Manual precisa que el precio es «la renta mensual pactada
   inicialmente en el contrato entre el contribuyente y el inquilino, sin tener en cuenta las
   actualizaciones anuales previstas en las cláusulas del mismo». Los anexos que el texto incluye
   en el precio los agrega el llamador.
7. **El suelo de la cuota autonómica lo manda el texto.** Los apartados 1 y 7 del art. 5.Veintidós y
   el 5 del art. 5.Veintitrés prohíben que la deducción deje la cuota autonómica negativa, así que
   el importe legal se acota con `Money.min of (…, regional_gross_tax)`. Encima se aplica la regla
   de las deducciones de la Oleada 2 —nunca un importe negativo— con `Money.max of $0, …`
   (ADR 003 §4.1), de modo que una base fuera de dominio negativa no devuelve un importe que la
   cuota líquida tuviera que sumar.
8. **El arrastre a ejercicios siguientes y el orden entre las dos deducciones son del llamador.**
   El art. 5.Veintidós.3, 5 y 7 y el art. 5.Veintitrés.5 permiten deducir en los dos o en los cuatro
   ejercicios siguientes las cantidades no deducidas, y el Manual añade que, cuando concurren las
   dos deducciones en el mismo período, «se aplicará en primer lugar aquella cuyo importe sea
   inferior y a continuación la restante hasta alcanzar el total de la cuota íntegra autonómica».
   El módulo no guarda historial ni elige entre deducciones (ADR 003 §4.2 y ADR 004 §2): la
   aplicación a la cuota líquida y su suma son del ticket de cierre `W2-GA-15`.
9. **`regional_gross_tax` es la cuota íntegra autonómica disponible para la deducción.** El Manual
   ordena aplicarla «siempre que exista cuota íntegra autonómica suficiente, una vez practicadas la
   parte autonómica de las deducciones estatales y el resto de las deducciones autonómicas del
   ejercicio»; el campo recibe la cuota sobre la que se aplica la minoración, cuyo reparto entre
   deducciones resuelve el llamador. Los dos `scope` la reciben porque el texto prohíbe
   expresamente que la deducción la deje negativa, y no como criterio del módulo.
10. **La base del art. 5.Veintidós llega atribuida por vivienda.** El apartado 3 limita la base
    anual a 3.000 euros «por vivienda» y el apartado 5 eleva a 6.000 euros la base máxima total
    anual cuando concurren dos o las tres; el contrato congelado recibe un solo importe agregado y
    el número de viviendas, de modo que el llamador aporta la suma de las bases de cada vivienda
    —cada una ya acotada en sus 3.000 euros del período— y el módulo aplica el tope total. Sin ese
    reparto previo el tope por vivienda no se puede comprobar: dos viviendas con 5.500 y 500 euros
    de obras darían 900,00 euros en lugar de los 525,00 que resultan de acotar la primera en 3.000.
    Es la duda 1 del cierre del ticket.

## Los dos `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/galicia.json`, ticket
`W2-GA-12`, huella `fb443f2a9a138f44a85ffce0246e0834affe014f98150f952d2cf57dfbb137e0`). No se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope GaliciaEmptyDwellingRefurbishmentDeduction:
  # Art. 5.Veintidós.1: «el 15 % de las cantidades satisfechas por las obras de reparación
  # y conservación [...] en el periodo impositivo en que se constituya el arrendamiento».
  input works_deduction_base content money
  # Art. 5.Veintidós.3 y 5: base máxima anual de 3.000 euros por vivienda, ampliable a
  # 6.000 euros cuando convivan en el tiempo dos o tres viviendas.
  input dwellings_leased_in_period content integer
  # Art. 5.Veintidós.4: vacía durante al menos un año, obras concluidas en dos años,
  # arrendada en seis meses, valor no superior a 250.000 euros, arrendatario no pariente
  # hasta el tercer grado y un máximo de tres viviendas.
  input requirements_met content boolean
  # Art. 5.Veintidós.1 y 7: «La aplicación de la deducción no podrá dar como resultado una
  # cuota autonómica negativa». El suelo se aplica con `Money.min` sobre la cuota.
  input regional_gross_tax content money
  internal maximum_deduction_base content money
  internal coefficient content decimal
  internal deduction_before_quota_limit content money
  output empty_dwelling_refurbishment_deduction content money

declaration scope GaliciaEmptyDwellingLeaseDeduction:
  # Art. 5.Veintitrés.1: «podrán deducir 500 euros por vivienda de la cuota íntegra
  # autonómica del primer período impositivo en que pongan en arrendamiento la vivienda».
  input vacant_dwellings_leased content integer
  # Art. 5.Veintitrés.2: «El importe de la deducción se prorrateará en función del
  # porcentaje de participación en la propiedad del inmueble».
  input ownership_share content decimal
  # Art. 5.Veintitrés.3.b): «el precio mensual del alquiler [...] no supere los 700 euros».
  input monthly_rent content money
  # Art. 5.Veintitrés.3: vacía un año antes, arrendatario no pariente hasta el tercer
  # grado y un máximo de tres viviendas.
  input requirements_met content boolean
  # Art. 5.Veintitrés.5: la deducción no puede generar una cuota autonómica negativa.
  input regional_gross_tax content money
  internal deduction_before_share content money
  output empty_dwelling_lease_deduction content money
```

## Artículo 5.Veintidós. Deducción por gastos derivados de la adecuación de un inmueble vacío con destino al arrendamiento como vivienda.

Veintidós. Deducción por gastos derivados de la adecuación de un inmueble vacío con destino al arrendamiento como vivienda.

1\. Los contribuyentes podrán deducir de la cuota autonómica el 15 % de las cantidades satisfechas por las obras de reparación y conservación, así como cualquier otro gasto necesario para que un inmueble radicado en Galicia se encuentre en condiciones de ser arrendado como vivienda, incluidas la obtención del certificado de eficiencia energética y la formalización del contrato de arrendamiento, en el periodo impositivo en que se constituya el arrendamiento. La aplicación de la deducción no podrá dar como resultado una cuota autonómica negativa.

2\. La base máxima de esta deducción ascenderá a 9.000 euros por vivienda y estará constituida por las cantidades justificadas con factura, que deberá cumplir todas las condiciones establecidas en el Reglamento por el que se regulan las obligaciones de facturación aprobado por el Real decreto 1619/2012, de 30 de noviembre. La factura recibida por el contribuyente deberá conservarse durante el plazo de prescripción.

3\. La base máxima anual de esta deducción será de 3.000 euros por vivienda, tanto en tributación individual como en tributación conjunta. Las cantidades satisfechas no deducidas por exceder la base este máximo podrán deducirse con el mismo límite en los dos ejercicios siguientes.

4\. La deducción solo resultará aplicable para los inmuebles en que se constituya el arrendamiento de vivienda previsto en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, y quedará sujeta al cumplimiento de los siguientes requisitos:

a) El bien inmueble deberá llevar vacío durante, por lo menos, un año anterior al inicio de las obras. A estos efectos, se entenderá que un inmueble se encuentra vacío cuando no esté habitado, arrendado, en uso, ni afecto a actividades económicas.

b) Las obras deberán concluir en el plazo máximo de dos años. La fecha de finalización se acreditará mediante la fecha de la factura expedida por las obras.

c) El bien inmueble deberá estar arrendado en un plazo máximo de seis meses desde la fecha de finalización de las obras.

d) El valor del bien inmueble no podrá superar los 250.000 euros. A estos efectos, se tomará como valor del bien inmueble el valor de referencia previsto en la normativa reguladora del catastro inmobiliario, en la fecha de devengo del impuesto en el periodo impositivo en que finalicen las obras. En caso de que no exista el valor de referencia o cuando este no pueda ser certificado por la Dirección General del Catastro, se tomará como valor el valor de mercado.

e) La persona arrendataria de la vivienda no podrá ser el cónyuge ni un pariente, por consanguinidad o por afinidad, hasta el tercer grado inclusive, del contribuyente.

f) El contribuyente deberá declarar el número de identificación fiscal de la persona o personas prestadoras de los servicios y el importe total satisfecho a cada una de ellas.

g) Que el contribuyente sea propietario de un máximo de tres viviendas, con independencia de donde estén estas radicadas, que puedan ser destinadas al arrendamiento, excluidos garajes y trasteros y sin tener en cuenta su vivienda habitual.

5\. En caso de que convivan en el tiempo la deducción regulada en este artículo para dos o para las tres viviendas, a los efectos del límite señalado en el apartado 3, se elevará hasta 6.000 euros la base máxima total anual, y las cantidades satisfechas no deducidas por exceder este importe se podrán deducir con el mismo límite en los cuatro ejercicios siguientes.

6\. No se perderá el derecho a la deducción en caso de que la duración del arrendamiento sea inferior a tres años, siempre que la vivienda pase a estar en situación de expectativa de alquiler y vuelva a ser objeto de un nuevo contrato de arrendamiento de vivienda dentro del plazo máximo de seis meses desde la finalización del anterior contrato, y que la suma de los períodos de duración de ambos contratos de arrendamiento sea igual o superior a tres años.

7\. La aplicación de la deducción no podrá dar como resultado una cuota autonómica negativa. Si, a consecuencia de ello, el contribuyente no pudiera aplicar la deducción en su totalidad, podrá deducirse la cantidad no deducida en los cuatro ejercicios siguientes hasta su agotamiento, siempre que la vivienda continúe arrendada durante ese período con los mismos requisitos del apartado 4, a excepción del recogido en el párrafo a).

Siete apartados con tres reglas de importe: el 15 % de las cantidades satisfechas en el período
(apartado 1), la base acotada por los dos topes del apartado 2 y del apartado 3 —elevado el segundo
a 6.000 euros por el apartado 5— y el suelo de la cuota autonómica de los apartados 1 y 7. Los
requisitos del apartado 4 deciden si hay derecho a la deducción (nota 5). La base se acota antes del
porcentaje y el producto es único (nota 4); el tope del apartado 2 se agota en el arrastre (nota 1);
el del apartado 5 es total y anual (nota 2); sin vivienda arrendada el tope vale `$0` (nota 3).

```catala
scope GaliciaEmptyDwellingRefurbishmentDeduction:
  # Art. 5.Veintidós.1: «el 15 % de las cantidades satisfechas por las obras de reparación y
  # conservación, así como cualquier otro gasto necesario para que un inmueble radicado en Galicia
  # se encuentre en condiciones de ser arrendado como vivienda».
  definition coefficient equals 15%

  # Art. 5.Veintidós.3 y 5: «La base máxima anual de esta deducción será de 3.000 euros por
  # vivienda» y, «en caso de que convivan en el tiempo la deducción [...] para dos o para las tres
  # viviendas, [...] se elevará hasta 6.000 euros la base máxima total anual» (nota 2). El tope de
  # 9.000 euros por vivienda del apartado 2 es el mismo techo agotado en los tres ejercicios del
  # arrastre, no un tope del período (nota 1). Sin vivienda arrendada en el período no hay
  # arrendamiento constituido y la base máxima vale `$0` (nota 3).
  definition maximum_deduction_base equals
    if dwellings_leased_in_period >= 2 then $6,000
    else (if dwellings_leased_in_period = 1 then $3,000 else $0)

  # Art. 5.Veintidós.1 y 3: el 15 % de la base acotada. `Money.min` entre dos importes es una
  # comparación exacta y el producto es único, de modo que la cadena redondea una sola vez al
  # céntimo (nota 4). El paréntesis fija la precedencia de `Money.min` sobre el producto
  # (docs/CATALA_1X_SPEC.md §6).
  definition deduction_before_quota_limit equals
    (Money.min of works_deduction_base, maximum_deduction_base) * coefficient

  # Regla general del art. 5.Veintidós: la deducción exige los requisitos del apartado 4 —y del
  # apartado 6 para la duración del arrendamiento— que el llamador resume en `requirements_met`
  # (nota 5). Sin ellos no hay deducción y la condición no se niega en ninguna otra rama
  # (AGENTS.md §1.2).
  label no_right_to_empty_dwelling_refurbishment_deduction_art_5_veintidos
  definition empty_dwelling_refurbishment_deduction equals $0

  # Art. 5.Veintidós.1 y 7: «La aplicación de la deducción no podrá dar como resultado una cuota
  # autonómica negativa». El suelo se aplica con `Money.min` sobre la cuota (nota 7) y la deducción
  # se mantiene no negativa con `Money.max of $0, …` (ADR 003 §4.1). Los paréntesis fijan la
  # precedencia de las dos funciones sobre la aritmética (docs/CATALA_1X_SPEC.md §6).
  label empty_dwelling_refurbishment_deduction_art_5_veintidos
  exception no_right_to_empty_dwelling_refurbishment_deduction_art_5_veintidos
  definition empty_dwelling_refurbishment_deduction
  under condition requirements_met
  consequence equals
    Money.max of $0, (Money.min of deduction_before_quota_limit, regional_gross_tax)
```

## Artículo 5.Veintitrés. Deducción por el arrendamiento de viviendas vacías.

Veintitrés. Deducción por el arrendamiento de viviendas vacías.

1\. Los contribuyentes propietarios o usufructuarios de viviendas vacías podrán deducir 500 euros por vivienda de la cuota íntegra autonómica del primer período impositivo en que pongan en arrendamiento la vivienda. La cuantía señalada se aplicará por cada uno de los bienes inmuebles radicados en Galicia que se destinen al arrendamiento de vivienda previsto en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos.

2\. El importe de la deducción se prorrateará en función del porcentaje de participación en la propiedad del inmueble.

3\. La deducción solo resultará de aplicación para los inmuebles en los que se constituya el arrendamiento de vivienda previsto en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, y quedará sujeta al cumplimiento de los siguientes requisitos:

a) El bien inmueble deberá llevar vacío durante, por lo menos, un año anterior a la formalización del contrato de arrendamiento de vivienda. A estos efectos, se entenderá que un inmueble se encuentra vacío cuando no esté habitado, arrendado, en uso, ni afecto a actividades económicas.

b) Que el precio mensual del alquiler de la vivienda, incluidos sus anexos, no supere los 700 euros.

c) El arrendatario de la vivienda no podrá ser el cónyuge ni un pariente, por consanguinidad o por afinidad, hasta el tercer grado inclusive, del contribuyente.

d) Que el contribuyente sea propietario o usufructuario de un máximo de tres viviendas, con independencia de donde estén estas radicadas, que puedan ser destinadas al arrendamiento, excluidos garajes y trasteros y sin tener en cuenta su vivienda habitual.

4\. No se perderá el derecho a la deducción en caso de que el contrato de arrendamiento tenga una duración inferior a tres años, siempre que dicho inmueble pase a estar en situación de expectativa de alquiler y vuelva a ser objeto de un nuevo contrato de arrendamiento de vivienda dentro del plazo de seis meses desde la finalización del anterior contrato, y que la suma de los períodos de duración de ambos contratos de arrendamiento sea igual o superior a tres años.

5\. La aplicación de la deducción no podrá dar como resultado una cuota autonómica negativa. Si, como consecuencia de ello, el contribuyente no pudiera aplicar la deducción en su totalidad, podrá deducirse la cantidad no deducida en los cuatro ejercicios siguientes hasta su agotamiento, siempre que la vivienda continúe arrendada durante ese período con los mismos requisitos del apartado 3, a excepción de lo recogido en el párrafo a).

Cinco apartados con dos reglas de importe: 500 euros por vivienda en el primer período en que se
arrienda (apartado 1), prorrateados por el porcentaje de participación en la propiedad (apartado 2) y
acotados por la cuota autonómica (apartado 5). Los requisitos del apartado 3 deciden si hay derecho a
la deducción y su letra b) —los 700 euros de renta mensual— se compara en el módulo (notas 5 y 6).
La cadena tiene un solo redondeo (nota 4) y el importe nunca es negativo (nota 7).

```catala
scope GaliciaEmptyDwellingLeaseDeduction:
  # Art. 5.Veintitrés.1: «podrán deducir 500 euros por vivienda [...] por cada uno de los bienes
  # inmuebles radicados en Galicia que se destinen al arrendamiento de vivienda». La suma de cuantías
  # legales es exacta en `money` —un entero por 500, sin fracción de céntimo— y es el importe que el
  # apartado 2 manda prorratear (nota 4).
  # El número de viviendas se acota en `0` —una cuenta negativa está fuera de contrato— antes de
  # multiplicarlo por los 500 euros (ADR 003 §4.1 y §4.4).
  definition deduction_before_share equals $500.00 * (decimal of (Integer.max of (vacant_dwellings_leased, 0)))

  # Regla general del art. 5.Veintitrés: la deducción exige los requisitos del apartado 3 —y del
  # apartado 4 para la duración del arrendamiento— que el llamador acredita en `requirements_met`
  # (nota 5) y, además, que «el precio mensual del alquiler de la vivienda, incluidos sus anexos, no
  # supere los 700 euros» de la letra b), que el módulo sí compara (nota 6). «No supere» es `<=`
  # (ADR 003 §1.1) y la comparación entre importes es exacta en `money` (ADR 003 §3.b). Sin los
  # requisitos no hay deducción y la condición no se niega en ninguna otra rama (AGENTS.md §1.2).
  label no_right_to_empty_dwelling_lease_deduction_art_5_veintitres
  definition empty_dwelling_lease_deduction equals $0

  # Art. 5.Veintitrés.1, 2 y 5: «El importe de la deducción se prorrateará en función del porcentaje
  # de participación en la propiedad del inmueble» y la aplicación «no podrá dar como resultado una
  # cuota autonómica negativa». El producto por el porcentaje es el único redondeo de la cadena
  # (nota 4), el suelo se aplica con `Money.min` sobre la cuota (nota 7) y `Money.max of $0, …`
  # mantiene no negativa la deducción (ADR 003 §4.1). Los paréntesis fijan la precedencia de las dos
  # funciones y del producto (docs/CATALA_1X_SPEC.md §6).
  label empty_dwelling_lease_deduction_art_5_veintitres
  exception no_right_to_empty_dwelling_lease_deduction_art_5_veintitres
  definition empty_dwelling_lease_deduction
  under condition requirements_met and monthly_rent <= $700
  consequence equals
    Money.max of $0,
      (Money.min of (
         (deduction_before_share
          * (Decimal.min of 1.0, (Decimal.max of ownership_share, 0.0))),
         regional_gross_tax))
```
