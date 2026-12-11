> Module Galicia_energy_deductions

# Decreto Legislativo 1/2011 (Galicia) — Artículos 5.Trece y 5.Dieciocho. Deducción por climatización con energías renovables y por obras de mejora de eficiencia energética

Las dos deducciones de la cuota íntegra autonómica gallega que dependen de una inversión en la
vivienda: la instalación de climatización y/o agua caliente sanitaria con energías renovables
(art. 5.Trece) y las obras de mejora de la eficiencia energética (art. 5.Dieciocho). Cada `scope`
calcula y publica su propio importe; la aplicación a la cuota líquida autonómica, la elección entre
las dos —que el art. 5.Dieciocho.5 declara incompatibles— y su suma son del ticket de cierre
`W2-GA-15` (ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **Los requisitos son derecho a la deducción, no datos del cálculo.** El art. 5.Trece.3 y 4
   —registro de la instalación por el instalador habilitado en la OVI, aportación de la
   documentación a través de la OVI y código de la instalación en la declaración— y el
   art. 5.Dieciocho.1, párrafos finales, y sus números 3 y 4 —salto de letra, certificado inscrito
   en el Registro gallego, facturas, justificantes de pago y número de inscripción en la
   declaración— condicionan la deducción entera y no un tramo de su importe. Se modelan con una
   regla general de importe `$0` y una `exception` con la conjunción de los requisitos, sin
   condiciones negativas en la regla general (AGENTS.md §1.2 y ADR 003 §4.3). Una sola excepción
   por `scope` basta porque ninguno de los dos artículos establece prelación entre sus requisitos:
   se exigen todos a la vez. En el mismo dato entran los presupuestos que el módulo no puede
   comprobar y que la ley exige para el derecho: que la instalación se haga «en la vivienda
   habitual» y esté destinada «exclusivamente al autoconsumo» (art. 5.Trece, rúbrica y párrafo
   primero) y que las obras sean de mejora de la eficiencia energética de «inmuebles de uso
   residencial vivienda» (art. 5.Dieciocho.1 y sus letras a) y b) del párrafo de definición).
2. **El tope de 280 euros del art. 5.Trece es un límite por sujeto pasivo y se aplica al importe
   del propio contribuyente, después del prorrateo.** El párrafo primero concede la deducción «con
   un límite de 280 euros por sujeto pasivo» y el párrafo tercero permite a cada propietario
   aplicarla «individualmente en el porcentaje que le corresponda en la comunidad de propietarios».
   El Manual práctico de Renta 2025 de la AEAT, apartado «Por inversión en instalaciones de
   climatización y/o agua caliente sanitaria que empleen energías renovables en la vivienda
   habitual y destinadas exclusivamente al autoconsumo», lee el precepto como un tope «de 280 euros
   por contribuyente» que se aplica al importe resultante de la cuota del contribuyente. Por eso el
   porcentaje y la cuota de participación se componen en `coefficient` y el tope acota el producto
   ya prorrateado: topar antes de repartir limitaría a cada propietario a 280 euros multiplicados
   por su cuota, que no es lo que dice «por sujeto pasivo».
3. **Redondeo único en el art. 5.Trece.** El 5 % y la cuota de participación se componen en
   `decimal` y sobre la base hay un solo producto, con la conversión a `money` una sola vez
   (AGENTS.md §5.4 y ADR 003 §3.c.1 y §3.d.1). El único importe legal en `money` es el tope de 280
   euros, que entra en la misma cadena en `decimal`.
4. **Los 9.000 euros del art. 5.Dieciocho.1.a) limitan la base, no la deducción.** El precepto dice
   que «la base de la deducción tendrá como límite 9.000 € por sujeto pasivo», de modo que la
   deducción máxima de la letra a) son 1.350 euros (el 15 % de 9.000). Leerlo como un tope del
   importe dejaría la base sin acotar y permitiría deducir 9.000 euros.
5. **Los dos importes del art. 5.Dieciocho.1 se redondean por separado y luego se suman.** Las
   letras a) y b) describen dos magnitudes que la ley nombra por separado —el porcentaje de la
   inversión y el coste de honorarios y tasas—, no una sola cadena de operaciones: cada una tiene su
   conversión a `money` (ADR 003 §3.c.2, que admite un `money` intermedio cuando es él mismo un
   importe legal) y la suma de dos importes de dos decimales es exacta. Encadenarlas en una sola
   expresión obligaría a redondear la suma de dos magnitudes antes de acotarlas.
6. **El tope de 150 euros y el importe de los honorarios se prorratean los dos.** El Manual de ayuda
   de Renta 2025 de la AEAT (apartado 10.11.16, «Por obras de mejora de eficiencia energética en
   edificios de viviendas o en viviendas unifamiliares») concreta la letra b): «Tanto este límite
   como el importe de los honorarios han de prorratearse en función del porcentaje de titularidad en
   la vivienda». El Manual práctico añade que el límite «es único por certificado e inscripción» y
   que, si el certificado es de un edificio de viviendas, los 150 euros «deberá prorratearse entre
   todos los comuneros en función del porcentaje de titularidad». Por eso el mínimo entre el coste y
   los 150 euros se toma antes de multiplicar por la cuota de titularidad: el contribuyente deduce
   su parte del gasto dentro de su parte del límite. En una vivienda unifamiliar el llamador aporta
   `ownership_share` = 1.0.
7. **El porcentaje de titularidad no prorratea la letra a).** El art. 5.Dieciocho prorratea solo el
   límite de la letra b); la base de la letra a) son «las cantidades efectivamente satisfechas»
   (número 2) por el contribuyente, que ya son suyas, y su tope de 9.000 euros es «por sujeto
   pasivo». El módulo no inventa un prorrateo que el texto no manda y el llamador aporta el importe
   que el contribuyente satisfizo. Ver la duda 2 del cierre.
8. **La incompatibilidad del art. 5.Dieciocho.5 no se modela con `label`.** La elección entre esta
   deducción y la del art. 5.Trece —y la del art. 5.Veinte, que su propio texto declara
   incompatible— es del contribuyente: cada `scope` calcula la suya y el llamador aporta `$0` en la
   base de las que no practique (ADR 004 §2). No hay prelación que resolver y por eso no hay
   `exception`.
9. **Deducción nunca negativa.** El importe de una deducción en cuota es una minoración y no puede
   ser negativo: si una entrada fuera de dominio —una cantidad satisfecha negativa— diera un
   resultado menor que cero, la salida se acota en `$0` (ADR 003 §4.1). La acotación se hace en la
   misma cadena `decimal`, sin añadir un redondeo.

## Los dos `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/galicia.json`, huella
`2473a371ea80184518959e41ea9468955a6d67fc1c0ab3d80dcef78f6665b22b`). No se modifica sin pasar por
el Planner.

```catala-metadata
declaration scope GaliciaRenewableClimatizationDeduction:
  # Art. 5.Trece.1: «el 5 % de las cantidades satisfechas en el ejercicio por la
  # instalación en la vivienda habitual [...] con un límite de 280 euros por sujeto
  # pasivo».
  input installation_deduction_base content money
  # Art. 5.Trece.1, párrafo tercero: en propiedad horizontal, cada propietario aplica la
  # deducción «en el porcentaje que le corresponda en la comunidad de propietarios».
  input ownership_share content decimal
  # Art. 5.Trece.3 y 4: registro en la OVI y código de la instalación en la declaración.
  input requirements_met content boolean
  internal coefficient content decimal
  output renewable_climatization_deduction content money

declaration scope GaliciaEnergyEfficiencyWorksDeduction:
  # Art. 5.Dieciocho.1.a): «el 15 % de las cantidades totales invertidas» con una base
  # máxima de 9.000 € por sujeto pasivo.
  input works_deduction_base content money
  # Art. 5.Dieciocho.1.b): «el coste de los honorarios para la obtención del certificado
  # [...] así como las tasas [...] con un límite único de 150 € que será prorrateado en
  # función del porcentaje de titularidad de la vivienda».
  input certificate_fees_and_rates content money
  input ownership_share content decimal
  # Art. 5.Dieciocho.1, párrafos finales, y números 3 y 4: salto de letra, certificado
  # inscrito, facturas y número de inscripción en la declaración.
  input requirements_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  internal prorated_certificate_fees content money
  output energy_efficiency_works_deduction content money
```

## Artículo 5.Trece. Deducción por inversión en instalaciones de climatización y/o agua caliente sanitaria que empleen energías renovables en la vivienda habitual y destinadas exclusivamente al autoconsumo.

Trece. Deducción por inversión en instalaciones de climatización y/o agua caliente sanitaria que empleen energías renovables en la vivienda habitual y destinadas exclusivamente al autoconsumo.

1\. Los contribuyentes podrán deducir en la cuota íntegra autonómica el 5 % de las cantidades satisfechas en el ejercicio por la instalación en la vivienda habitual de sistemas de climatización y/o agua caliente sanitaria en las edificaciones que empleen fuentes de energía renovables, y con un límite de 280 euros por sujeto pasivo.

Se entiende por energías renovables aquellas a las que se refiere el artículo 2 de la Directiva 2009/28/CE del Parlamento Europeo y del Consejo, de 23 de abril de 2009, relativa al fomento del uso de energía procedente de fuentes renovables y por la que se modifican y se derogan las directivas 2001/77/CE y 2003/30/CE.

En caso de edificios de viviendas en régimen de propiedad horizontal que sean de nueva construcción o en los que se proceda a la sustitución de los equipos de generación térmica por otros que empleen energías renovables, esta deducción podrá aplicarla cada uno de los propietarios individualmente en el porcentaje que le corresponda en la comunidad de propietarios.

2\. La base de esta deducción estará constituida por las cantidades efectivamente satisfechas en la totalidad de la instalación, esto es, sistema de generación, sistema de emisión térmica y sistema de captación, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a los instaladores habilitados que realicen la instalación. En ningún caso darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero de curso legal.

3\. Solo se podrá practicar la deducción si se cumplen los siguientes requisitos:

a) La instalación debe estar debidamente registrada por el instalador, que debe estar habilitado para el efecto, en la Oficina Virtual de Industria (OVI), según lo establecido en el Reglamento de instalaciones térmicas en edificios aprobado por Real decreto 1027/2007, de 20 de julio. Se le remitirá al titular o empresa que registró la instalación un código de verificación de esta.

b) Posteriormente, y siempre antes de que expire el plazo para presentar la autoliquidación correspondiente al período impositivo en el que se sufragó la instalación, será necesario aportar a través de la OVI la siguiente documentación:

– El presupuesto analizado de la instalación.

– La factura o facturas emitida/s por el instalador habilitado.

– Lo/s justificante/s de pago por la totalidad del coste de la instalación.

– En el caso de efectuarse la inversión por una comunidad de propietarios, deberá aportarse un certificado, emitido por su representante legal, de las aportaciones económicas correspondientes a cada comunero.

En caso de que la instalación se realice en una vivienda unifamiliar, esta documentación será aportada por el sujeto pasivo. Si se tratase de edificios en régimen de propiedad horizontal, será aportada por el representante legal de la comunidad de propietarios o por persona autorizada para el efecto.

4\. Para poder practicarse esta deducción debe constar en la declaración tributaria del sujeto pasivo la referencia al código de la instalación proporcionado por la OVI en el certificado de registro de la instalación.

El 5 % de las cantidades satisfechas por el contribuyente en la instalación, ponderado por la cuota
de participación que le corresponda en la comunidad de propietarios, con el tope de 280 euros por
sujeto pasivo y condicionado a los requisitos de los números 3 y 4.

```catala
scope GaliciaRenewableClimatizationDeduction:
  # Art. 5.Trece.1 y párrafo tercero: el 5 % de las cantidades satisfechas y, en propiedad
  # horizontal, «el porcentaje que le corresponda en la comunidad de propietarios». Porcentaje y
  # cuota de participación se componen en `decimal` para que sobre la base haya un solo producto
  # (nota 3).
  # La cuota de titularidad es un porcentaje y no puede pasar del 100 %: se acota en `[0, 1]` para
  # que un dato fuera de dominio no eleve la deducción por encima de su tope legal (ADR 003 §4.4).
  definition coefficient equals
    5% * (Decimal.min of 1.0, (Decimal.max of ownership_share, 0.0))

  # Regla general del art. 5.Trece: sin los requisitos de los números 3 y 4 no hay deducción
  # (nota 1).
  label no_right_to_climatization_deduction_art_5_trece
  definition renewable_climatization_deduction equals $0

  # Art. 5.Trece.3 y 4: registro en la OVI, documentación aportada a través de ella y código de la
  # instalación en la declaración.
  label climatization_deduction_art_5_trece
  exception no_right_to_climatization_deduction_art_5_trece
  definition renewable_climatization_deduction
  under condition requirements_met
  # Art. 5.Trece.1: «con un límite de 280 euros por sujeto pasivo» sobre la deducción ya prorrateada
  # del contribuyente (nota 2). El tope y el producto se combinan en `decimal` y la conversión a
  # `money` es única; la acotación inferior en `$0` recoge la regla de las deducciones del ADR 003
  # §4.1 (nota 9).
  consequence equals
    $1.00 * (Decimal.max of 0.0,
               (Decimal.min of
                  ((decimal of $280.00),
                   ((decimal of installation_deduction_base) * coefficient))))
```

## Artículo 5.Dieciocho. Deducción en la cuota íntegra autonómica por obras de mejora de eficiencia energética en edificios de viviendas o en viviendas unifamiliares.

Dieciocho. Deducción en la cuota íntegra autonómica por obras de mejora de eficiencia energética en edificios de viviendas o en viviendas unifamiliares.

1\. Los contribuyentes podrán deducir de la cuota íntegra autonómica en el ejercicio en que se finalice la obra de mejora de eficiencia energética de los inmuebles de uso residencial vivienda:

a) El 15 % de las cantidades totales invertidas. La base de la deducción tendrá como límite 9.000 € por sujeto pasivo.

b) El coste de los honorarios para la obtención del certificado que justifique el salto de letra en la calificación energética del inmueble, así como las tasas relacionadas con su inscripción en el Registro de Certificados de Eficiencia Energética de Edificios de la Comunidad Autónoma de Galicia, con un límite único de 150 € que será prorrateado en función del porcentaje de titularidad de la vivienda.

A estos efectos, se considerarán obras de mejora de eficiencia energética las que cumplan los siguientes requisitos:

a) Que dispongan de los permisos, autorizaciones o títulos habilitantes correspondientes.

b) Que mejoren el comportamiento energético de las edificaciones reduciendo la demanda energética, mejorando el rendimiento de las instalaciones térmicas y/o incorporando equipos que utilicen fuentes de energía renovable y que tengan por objeto principal subir una letra en la escala de calificación energética de emisiones de CO2 y en la escala de consumo de energía primaria no renovable.

2\. En relación con la letra a) del número 1, la base de esta deducción estará constituida por las cantidades efectivamente satisfechas en las obras de mejora de eficiencia energética en edificios de viviendas o en viviendas unifamiliares, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito. En ningún caso darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero de curso legal.

3\. Para tener derecho a esta deducción deberá presentarse, antes de que expire el plazo para presentar la autoliquidación correspondiente al período impositivo en que se finalice la obra de mejora energética objeto de deducción, a través de la plataforma electrónica del Registro de Eficiencia Energética de Edificios de la Comunidad Autónoma de Galicia:

a) Certificado de eficiencia energética del edificio, una vez ejecutadas las obras que dan lugar a esta deducción, que debe estar inscrito en el Registro de Certificados de Eficiencia Energética de Edificios de la Comunidad Autónoma de Galicia mediante el procedimiento establecido a tal fin.

b) Informe firmado por un técnico competente que justifique el salto de letra conseguido con las mejoras, según el modelo que conste en el Registro de Certificados de Eficiencia Energética de Edificios de la Comunidad Autónoma de Galicia.

c) La totalidad de las facturas correspondientes a las obras de mejora de eficiencia energética objeto de deducción, así como las relativas a la obtención del certificado de eficiencia energética.

d) Los justificantes de pago de estas facturas.

En caso de que la inversión se realice en una vivienda unifamiliar, esta documentación será aportada por el sujeto pasivo. En el caso de edificios en régimen de propiedad horizontal, será aportada por el representante legal de la comunidad de propietarios, que, además, deberá adjuntar un certificado de las aportaciones económicas correspondientes a cada comunero.

4\. Para poder practicarse esta deducción deberá constar en la declaración tributaria del sujeto pasivo el número de inscripción del certificado de eficiencia energética tras la reforma en el Registro de Certificados de Eficiencia Energética de Edificios de la Comunidad Autónoma de Galicia, proporcionado por el propio Registro en la etiqueta de eficiencia energética del inmueble.

5\. La deducción prevista en este número es incompatible con la prevista por inversión en instalaciones de climatización y/o agua caliente sanitaria que empleen energías renovables en la vivienda habitual y destinada exclusivamente al autoconsumo.

El 15 % de las cantidades invertidas, con la base acotada en 9.000 euros por sujeto pasivo, más el
coste de los honorarios del certificado y de las tasas con el tope de 150 euros prorrateado por el
porcentaje de titularidad, y todo ello condicionado a los requisitos del párrafo final del número 1 y
de los números 3 y 4.

```catala
scope GaliciaEnergyEfficiencyWorksDeduction:
  # Art. 5.Dieciocho.1.a): «La base de la deducción tendrá como límite 9.000 € por sujeto pasivo».
  # Es un tope de la base y no del importe (nota 4).
  definition maximum_deduction_base equals $9,000.00

  # Art. 5.Dieciocho.1.a): «el 15 % de las cantidades totales invertidas».
  definition coefficient equals 15%

  # Art. 5.Dieciocho.1.b): honorarios y tasas con «un límite único de 150 € que será prorrateado en
  # función del porcentaje de titularidad de la vivienda». El límite y el importe se prorratean los
  # dos (nota 6): el mínimo se toma antes de multiplicar por la cuota de titularidad y el producto se
  # hace en `decimal`, con una sola conversión a `money`.
  # El prorrateo de los honorarios usa la misma cuota acotada en `[0, 1]`: un porcentaje de
  # titularidad fuera de dominio no puede superar el tope de 150 euros (ADR 003 §4.4).
  definition prorated_certificate_fees equals
    $1.00 * (Decimal.max of 0.0,
               ((Decimal.min of
                   ((decimal of $150.00),
                    (decimal of certificate_fees_and_rates)))
                * (Decimal.min of 1.0, (Decimal.max of ownership_share, 0.0))))

  # Regla general del art. 5.Dieciocho: sin los requisitos del párrafo final del número 1 y de los
  # números 3 y 4 no hay deducción (nota 1).
  label no_right_to_energy_efficiency_deduction_art_5_dieciocho
  definition energy_efficiency_works_deduction equals $0

  # Art. 5.Dieciocho.1, párrafos finales, y números 3 y 4: salto de letra, certificado inscrito,
  # facturas, justificantes de pago y número de inscripción en la declaración.
  label energy_efficiency_deduction_art_5_dieciocho
  exception no_right_to_energy_efficiency_deduction_art_5_dieciocho
  definition energy_efficiency_works_deduction
  under condition requirements_met
  # Las dos letras del número 1 son dos importes que la ley nombra por separado y cada uno lleva su
  # propio redondeo final (nota 5): el 15 % de la base acotada a 9.000 euros y los honorarios y tasas
  # ya prorrateados. La suma de dos importes de dos decimales es exacta.
  consequence equals
    ($1.00 * ((decimal of
                 (Money.max of $0,
                    (Money.min of works_deduction_base,
                               maximum_deduction_base)))
              * coefficient))
    + prorated_certificate_fees
```
