> Module Murcia_energy_and_electric_vehicle_deductions
> Using Fiscal_types

# W2-MU-08 — Deducciones por instalaciones de energías renovables y por adquisición de vehículos eléctricos

Las dos deducciones de la cuota íntegra autonómica murciana que comparten una misma tabla de tramos por
base imponible y el mismo tope de 7.000 euros: la del art. 1.Cinco, por la inversión en instalaciones
de recursos energéticos renovables, y la del art. 1.Diecinueve, por los gastos de adquisición de un
vehículo eléctrico. La primera mueve los umbrales de 35.000, 45.000 y 60.000 euros en la declaración
individual y los de 50.000, 75.000 y 95.000 en la conjunta, con los tipos del 50, el 37,50 y el 25 por
100; la segunda usa los mismos umbrales con el 30, el 22,50 y el 15 por 100 y añade un techo propio de
la base según el tipo de vehículo.

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (norma
`CCAA_MURCIA` del `sources/MANIFEST.json`, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`,
SHA-256 `8569e361abe5c359b06d124775c08a99a31c327210edb36f215849c74a8917f0`), líneas 241 a 293 (art.
1.Cinco) y 553 a 611 (art. 1.Diecinueve). El fichero fijado no contiene ninguna redacción con efectos
1 de enero de 2027 para estos preceptos —cero coincidencias de «2027» en la norma murciana—, así que
no hay que excluir ninguna (`AGENTS.md` §5.10).

## `catala-metadata` congelada por el Planner

Spec del ticket `W2-MU-08` de `docs/wave2_backlog/murcia.json`, pegada completa y sin cambios
(huella `ccdd94c770c590f846fa70d65a5f13d7d6190629c94e8968d017aa297c27eb8c`).

```catala-metadata
declaration structure MurciaElectricVehicleKind:
  # Art. 1.Diecinueve.1.b) y 2: turismos (categoría M1), motocicletas (L3e, L4e y L5e) y
  # ciclomotores (L1e); el límite de la base por vehículo depende del tipo.
  data vehicle_category content MurciaElectricVehicleCategory
  data eight_or_nine_seat_bev content boolean

declaration enumeration MurciaElectricVehicleCategory:
  -- PassengerCar
  -- Motorcycle
  -- Moped

declaration scope MurciaRenewableEnergyInstallationDeduction:
  # Art. 1.Cinco.4: base = «la totalidad del coste de la instalación, con exclusión de las
  # ayudas y subvenciones percibidas para esta finalidad».
  input installation_amounts content money
  input public_subsidies_amount content money
  # Art. 1.Cinco.5: el porcentaje depende de «la cantidad resultante de la suma de la base
  # imponible general y de la base imponible del ahorro»: 50 por 100 por debajo de 35.000
  # euros en declaración individual, 37,50 por 100 desde 35.000, 25 por 100 desde 45.000 y
  # sin derecho desde 60.000; en conjunta, 50, 37,50 y 25 por 100 con los umbrales de
  # 50.000, 75.000 y 95.000 euros.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Cinco.5, párrafo final: «el importe y el límite máximo de la citada deducción se
  # prorrateará en la declaración de cada uno de ellos en proporción a la cantidad
  # invertida».
  input invested_share content decimal
  # Art. 1.Cinco.4: «En ningún caso el importe de la deducción podrá superar los 7.000
  # euros».
  internal total_income content money
  internal maximum_deduction_base content money
  internal maximum_deduction content money
  internal coefficient content decimal
  output renewable_energy_installation_deduction content money

declaration scope MurciaElectricVehiclePurchaseDeduction:
  # Art. 1.Diecinueve.3: el 30, el 22,50 o el 15 por 100 de la base según la suma de las
  # bases imponibles, sin derecho desde 60.000 euros en declaración individual y desde
  # 95.000 en conjunta.
  input vehicle_acquisition_value content money
  input public_subsidies_amount content money
  input vehicle_kind content MurciaElectricVehicleKind
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Diecinueve.2: límites de la base por vehículo de 45.000 euros (53.000 en los
  # BEV de 8 o 9 plazas), 10.000 en motocicletas y 3.000 en ciclomotores.
  # Art. 1.Diecinueve.3: «en ningún caso podrá superar los 7.000 euros por vehículo».
  # Manual 2025: el prorrateo entre los dos titulares del contrato alcanza al importe, al
  # límite de 7.000 euros y a la base máxima (duda D-10).
  input taxpayers_sharing_deduction content integer
  internal total_income content money
  internal maximum_deduction_base content money
  internal maximum_deduction content money
  internal coefficient content decimal
  output electric_vehicle_purchase_deduction content money
```

## Decisiones de modelado que la letra de los dos preceptos no cierra y que se aplican aquí

1. **Los dos artículos comparten la tabla de tramos, pero no el extremo inferior.** La letra a) del
   art. 1.Cinco.5 abre con «es inferior a 35.000 euros» y la letra a) del art. 1.Diecinueve.3, para el
   mismo importe, con «no supera los 35.000 euros»: el primero es `<` y el segundo `<=` (ADR 003
   §1.1), de modo que los 35.000,00 euros exactos ya tributan al 37,50 por 100 en renovables y
   todavía al 30 por 100 en vehículos. Los tramos siguientes de las dos tablas se enuncian igual
   —«igual o superior a … e inferior a …»—, así que solo ese umbral cambia de extremo.

2. **El último tramo no es un tipo, es la falta de derecho, y se declara como tal.** Las cuatro
   letras de cierre de las dos tablas dicen que «no habrá derecho a la deducción». El módulo escribe
   una regla base de importe cero rotulada (`label`) y concede la deducción como `exception` de ella
   bajo la condición positiva de que la tabla asigne un tipo —`coefficient > 0.0`—, sin ningún `not`
   (AGENTS.md §1.2 y ADR 003 §4.3). Los tres tramos restantes de cada tabla viajan en el interno
   `coefficient`.

3. **El art. 1.Cinco.4 no fija techo de base; su único tope es el del importe.** El apartado 4 define
   la base con la totalidad del coste menos las ayudas y subvenciones percibidas, y el límite de
   7.000 euros recae sobre «el importe de la deducción». Por eso `maximum_deduction_base` publica aquí
   la base de la deducción —cantidades satisfechas menos subvenciones, acotada en `$0`— y
   `maximum_deduction` el tope de 7.000,00 euros. En el art. 1.Diecinueve la simetría se invierte:
   `maximum_deduction_base` es el techo de base por vehículo y `maximum_deduction` el tope del importe.

4. **El techo de base del vehículo depende de las dos hojas de la estructura (art. 1.Diecinueve.2).**
   El precepto limita la base a 45.000 euros en los turismos, 53.000 «si se trata de vehículos BEV de 8
   o 9 plazas», 10.000 en motocicletas y 3.000 en ciclomotores.
   `MurciaElectricVehicleKind` lleva la categoría —`PassengerCar`, `Motorcycle`, `Moped`— y el booleano
   `eight_or_nine_seat_bev`, que acredita el llamador; la enumeración no tiene un cuarto constructor
   porque el texto no nombra otro tipo de vehículo, y el límite de 53.000 euros no se extiende a los
   BEV de menos plazas ni al resto de categorías.

5. **El reparto alcanza al importe y al tope.** En renovables, el párrafo final del art. 1.Cinco.5
   prorratea el importe y el límite máximo en proporción a la cantidad invertida; en vehículos, el
   Manual práctico de Renta 2025 precisa que el reparto entre los titulares alcanza también al tope de
   7.000 euros y a la base máxima por vehículo (duda D-10 del Planner). Como el factor de reparto es el
   mismo para los dos —la cuota `invested_share` o el número de titulares—, repartir el importe ya
   acotado y repartir el producto y el tope por separado dan el mismo céntimo, y el módulo aplica el
   factor una sola vez sobre el mínimo.

6. **Las fracciones y los divisores se acotan antes de usarse.** `invested_share` es una cuota de
   titularidad que prorratea y va acotada en `[0, 1]` (ADR 003 §3.e.2); el número de titulares del
   vehículo se acota en 1 antes de dividir, de modo que el cero nunca llega al denominador
   (`Integer.max of (n, 1)`, ADR 003 §4.4), que es la clase `zero_divisor` del ticket.

7. **Un solo redondeo por deducción (ADR 003 §3.d.1 y AGENTS.md §5.4).** La cadena completa —base,
   tipo, tope y reparto— se arrastra en `decimal` y se convierte a `money` una sola vez, con
   `$1.00 * (…)`, al cerrar la salida. Ningún paso intermedio es un importe que el texto nombre: la
   base acotada y el tope son céntimos exactos y el tipo es una fracción propia.

8. **Suelo en `$0` en la base y en la deducción (ADR 003 §4.1).** Unas subvenciones mayores que el coste
   de la instalación o que el valor del vehículo dejan la base en `$0` en lugar de restar, y una
   deducción en cuota nunca es negativa. La base imponible general negativa del contribuyente (arts.
   48.a y 50.3 LIRPF) sí se conserva con su signo: solo baja la suma y el tramo se cumple igual.

9. **Los requisitos no cuantitativos son del llamador (ADR 003 §4.2).** La declaración responsable
   ante el órgano competente, la factura del instalador habilitado, el pago por tarjeta, transferencia,
   cheque nominativo o ingreso en cuenta —nunca mediante entregas de dinero de curso legal—, la
   condición de vivienda habitual o de vivienda arrendada sin actividad económica, la radicación en la
   Región de Murcia, el domicilio fiscal murciano, el contrato de compraventa, leasing o renting, la
   antigüedad de los vehículos de demostración y el mantenimiento de la titularidad durante cinco años
   son hechos que acredita el llamador; el módulo recibe las cantidades ya calificadas.

10. **Los remanentes de los apartados 6 quedan fuera de alcance.** El art. 1.Cinco.6 permite aplicar el
    exceso en los dos periodos impositivos posteriores y el art. 1.Diecinueve.6 en los tres; el orden
    de prelación frente a las demás deducciones autonómicas del art. 1.Cinco.6 también es del
    llamador. El módulo devuelve la deducción del ejercicio en que se realiza la inversión.

## Artículo 1.Cinco. Deducción por inversión en instalaciones de recursos energéticos renovables.

Cinco. Deducción por inversión en instalaciones de recursos energéticos renovables.

1\. De acuerdo con lo establecido en el artículo 46.1.c) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las comunidades autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se establece una deducción en la cuota íntegra autonómica por la inversión en instalación de sistemas destinados al aprovechamiento de energías renovables, de acuerdo con las siguientes condiciones:

2\. Solo darán derecho a la deducción las inversiones en la adquisición e instalación en la vivienda habitual de sistemas que empleen energías renovables destinadas exclusivamente al autoconsumo para las que se haya presentado la declaración responsable ante el órgano competente, cuando esta venga exigida por la normativa aplicable.

En el caso del sistema de aprovechamiento de energía fotovoltaica, la deducción no será aplicable a la modalidad con excedentes no acogida a compensación.

El concepto de vivienda habitual será el contemplado en la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas.

Se entiende por energías renovables aquellas a las que se refiere el artículo 2.a) de la Directiva (UE) 2018/2001 del Parlamento Europeo y del Consejo, de 11 de diciembre de 2018, relativa al fomento del uso de energía procedente de fuentes renovables.

3\. También resultará de aplicación esta deducción a las inversiones realizadas en viviendas destinadas al arrendamiento, siempre que este arrendamiento no tenga la consideración de actividad económica, según lo establecido en el artículo 27.2 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

4\. La base de deducción estará constituida por las cantidades satisfechas por el contribuyente durante el ejercicio por la totalidad del coste de la instalación, con exclusión de las ayudas y subvenciones percibidas para esta finalidad.

En ningún caso el importe de la deducción podrá superar los 7.000 euros.

El gasto de instalación energética se deberá justificar a través de factura emitida por instalador habilitado que debe cumplir todas las condiciones establecidas en el Reglamento por el que se regulan las obligaciones de facturación aprobado por el Real Decreto 1619/2012, de 30 de noviembre.

Las cantidades satisfechas a los instaladores que realicen la instalación deberán realizarse mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito. En ningún caso darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero de curso legal.

5\. El importe de la deducción será el siguiente:

a) En caso de declaración individual:

1.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es inferior a 35.000 euros, el 50 por 100 de la base de deducción.

2.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es igual o superior a 35.000 euros e inferior a 45.000 euros, el 37,50 por 100 de la base de deducción.

3.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es igual o superior a 45.000 euros e inferior a 60.000 euros, el 25 por 100 de la base de deducción.

4.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es igual o superior a 60.000 euros, no habrá derecho a la deducción.

b) En caso de declaración conjunta:

1.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es inferior a 50.000 euros, el 50 por 100 de la base de deducción.

2.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es igual o superior a 50.000 euros e inferior a 75.000 euros, el 37,50 por 100 de la base de deducción.

3.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es igual o superior a 75.000 euros e inferior 95.000 euros, el 25 por 100 de la base de deducción.

4.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es igual o superior a 95.000 euros, no habrá derecho a la deducción.

Cuando exista más de un contribuyente con derecho a practicar la deducción por una misma vivienda, el importe y el límite máximo de la citada deducción se prorrateará en la declaración de cada uno de ellos en proporción a la cantidad invertida.

6\. En el caso de que esta deducción concurra con otras deducciones autonómicas, ésta se aplicará en último lugar.

Si el importe de la deducción no pudiera aplicarse en su totalidad en el periodo impositivo de la realización de la inversión, por insuficiencia de la cuota íntegra autonómica, la cantidad restante podrá ser aplicada, como máximo, en los dos periodos impositivos posteriores.

7\. En el caso de que la inversión se realice a través de una Comunidad de Propietarios, para tener acceso a la deducción por parte de los comuneros será necesario acreditar dicha inversión por medio de certificado emitido por el representante legal de la Comunidad, en el que se indique el coeficiente de participación y las aportaciones económicas que corresponda a cada comunero. La deducción podrá aplicarla cada uno de los propietarios individualmente en el porcentaje que le corresponda en la comunidad de propietarios.

8\. La deducción solo será aplicable a las inversiones realizadas en viviendas radicadas en la Región de Murcia.

```catala
scope MurciaRenewableEnergyInstallationDeduction:
  # Art. 1.Cinco.5: el tramo se elige con «la cantidad resultante de la suma de la base imponible
  # general y de la base imponible del ahorro». Las dos son importes legales y se suman en `money`,
  # donde la comparación con los umbrales del precepto es exacta al céntimo (ADR 003 §3.b). Una base
  # imponible general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la
  # suma baja y el tramo se cumple igual.
  definition total_income equals general_tax_base + savings_tax_base

  # Art. 1.Cinco.4: «La base de deducción estará constituida por las cantidades satisfechas por el
  # contribuyente durante el ejercicio por la totalidad del coste de la instalación, con exclusión de
  # las ayudas y subvenciones percibidas para esta finalidad». El apartado no fija techo de base —el
  # único tope del artículo es el de 7.000 euros del importe (nota 3)—, así que este interno publica
  # la base de la deducción ya neta de subvenciones. El suelo en `$0` cubre un coste negativo o unas
  # subvenciones mayores que el coste, que no pueden restar (ADR 003 §4.1).
  definition maximum_deduction_base equals
    Money.max of $0, (installation_amounts - public_subsidies_amount)

  # Art. 1.Cinco.4: «En ningún caso el importe de la deducción podrá superar los 7.000 euros».
  definition maximum_deduction equals $7,000.00

  # Art. 1.Cinco.5.a) y b): el tipo sobre la base de deducción. En la declaración individual la letra
  # a) usa «inferior a» en los tres umbrales (35.000, 45.000 y 60.000 euros) y en la conjunta la letra
  # b) hace lo mismo con 50.000, 75.000 y 95.000: `<` en los seis, de modo que el importe exacto del
  # umbral ya pertenece al tramo siguiente (ADR 003 §1.1). El cierre de las dos tablas —«no habrá
  # derecho a la deducción»— da el tipo nulo que activa la regla base de la salida (nota 2).
  definition coefficient equals
    if filing_mode = Individual then
      if total_income < $35,000.00 then 50%
      else if total_income < $45,000.00 then 37.5%
      else if total_income < $60,000.00 then 25%
      else 0.0
    else
      if total_income < $50,000.00 then 50%
      else if total_income < $75,000.00 then 37.5%
      else if total_income < $95,000.00 then 25%
      else 0.0

  # Art. 1.Cinco.5, párrafo final, y art. 1.Cinco.4: sin tipo no hay deducción. Es la regla base del
  # importe y la concede la excepción positiva de abajo, sin ningún `not` (AGENTS.md §1.2 y ADR 003
  # §4.3).
  label no_right_to_renewable_energy_installation_deduction_art_1_cinco
  definition renewable_energy_installation_deduction equals $0

  # Art. 1.Cinco.4 y 5 con un tipo asignado: el importe es el tipo sobre la base de deducción, acotado
  # en el tope de 7.000 euros, y el resultado se prorratea «en proporción a la cantidad invertida»
  # —el importe y el límite máximo a la vez (nota 5)—. La cuota de titularidad se acota en `[0, 1]`
  # (ADR 003 §3.e.2) y toda la cadena va en `decimal`, con una sola conversión a `money` (ADR 003
  # §3.d.1); el mínimo y el producto ya no pueden ser negativos porque la base y la cuota lo son.
  label renewable_energy_installation_deduction_art_1_cinco
  exception no_right_to_renewable_energy_installation_deduction_art_1_cinco
  definition renewable_energy_installation_deduction
  under condition coefficient > 0.0
  consequence equals
    let share equals Decimal.min of 1.0, (Decimal.max of 0.0, invested_share) in
    $1.00 * (Decimal.min of
               ((decimal of maximum_deduction_base) * coefficient * share,
                ((decimal of maximum_deduction) * share)))
```

## Artículo 1.Diecinueve. Deducción por gastos en la adquisición de vehículos eléctricos.

Diecinueve. Deducción por gastos en la adquisición de vehículos eléctricos.

1\. Los contribuyentes podrán aplicar una deducción por la adquisición de un vehículo eléctrico, con las siguientes condiciones:

a) A los efectos de la presente deducción, se considerarán vehículos eléctricos los siguientes: Vehículos eléctricos puros (BEV), vehículos eléctricos de autonomía extendida (EREV), vehículos híbridos “enchufables” (PHEV), vehículos eléctricos de células de combustible (FCV) y vehículos eléctricos híbridos de células de combustible (FCHV), según la definición de los mismos que se establece en el Real Decreto 266/2021, de 13 de abril, por el que se aprueba la concesión directa de ayudas a las comunidades autónomas y a las ciudades de Ceuta y Melilla para la ejecución de programas de incentivos ligados a la movilidad eléctrica (MOVES III) en el marco del Plan de Recuperación, Transformación y Resiliencia Europeo.

b) Darán derecho a la presente deducción los siguientes tipos de vehículos:

– Turismos (categoría M1).

– Motocicletas (categorías L3e, L4e y L5e) de motor eléctrico, con una potencia del motor igual o superior a 3 kW, y una autonomía mínima de 70 km.

– Ciclomotores (categoría L1e).

c) Dicho vehículo no debe estar afecto a ninguna actividad económica y podrá ser adquirido de forma directa o por medio de operaciones de leasing o renting.

d) Deberá tratarse de vehículos nuevos o de importación, matriculados por primera vez en España a nombre del beneficiario, salvo en el caso de renting, en los que podrá estar matriculado a nombre de la empresa de renting.

También dará derecho a la aplicación de la presente deducción la adquisición de vehículos de demostración con hasta dieciocho meses de antigüedad, contada desde su primera matriculación hasta la fecha de la factura de compraventa o del contrato de renting, siempre que el concesionario o punto de venta hubiera adquirido el vehículo del fabricante o importador como vehículo nuevo.

2\. La base de deducción estará constituida por el valor de adquisición del vehículo, incluidos los gastos y tributos inherentes a la misma y minorado en las subvenciones o ayudas públicas percibidas por la citada adquisición, con los límites siguientes:

– 45.000 euros en caso de turismos (53.000 euros si se trata de vehículos BEV de 8 o 9 plazas).

– 10.000 euros en caso de motocicletas.

– 3.000 euros en caso de ciclomotores.

3\. El importe de la deducción, que en ningún caso podrá superar los 7.000 euros por vehículo, será el siguiente:

a) En caso de declaración individual:

1.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supera los 35.000 euros, el 30 por 100 de la base de deducción.

2.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es igual o superior a 35.000 euros e inferior a 45.000 euros, el 22,50 por 100 de la base de deducción.

3.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es igual o superior a 45.000 euros e inferior a 60.000 euros, el 15 por 100 de la base de deducción.

4.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es igual o superior a 60.000 euros, no habrá derecho a la deducción.

b) En caso de declaración conjunta:

1.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es inferior a los 50.000 euros, el 30 por 100 de la base de deducción.

2.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es igual o superior a 50.000 euros e inferior a 75.000 euros, el 22,50 por 100 de la base de deducción.

3.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es igual o superior a 75.000 euros e inferior a 95.000 euros, el 15 por 100 de la base de deducción.

4.º) Si la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro es igual o superior a 95.000 euros, no habrá derecho a la deducción.

4\. Esta deducción solo será aplicable a los contribuyentes que tengan su domicilio fiscal en la Región de Murcia en el ejercicio de adquisición del vehículo.

5\. Para la aplicación de la presente deducción el contribuyente deberá disponer del correspondiente contrato de compraventa, leasing o renting.

En el supuesto de compraventa de vehículos en régimen de gananciales la deducción podrá prorratearse a partes iguales por ambos cónyuges aun cuando la factura se emita únicamente a nombre de uno de ellos.

El contribuyente deberá mantener la titularidad del vehículo durante al menos cinco años, salvo fallecimiento del contribuyente o siniestro total del vehículo. En el caso de adquisición del vehículo mediante una operación de renting, el contrato deberá mantenerse al menos dos años desde la fecha de su entrada en vigor.

6\. En el caso de que el importe de la deducción no pueda aplicarse en su totalidad en el periodo impositivo de la realización de la inversión, por insuficiencia de la cuota íntegra autonómica, la cantidad restante podrá ser aplicada, como máximo, en los tres periodos impositivos posteriores.

```catala
scope MurciaElectricVehiclePurchaseDeduction:
  # Art. 1.Diecinueve.3: el tramo se elige con «la cantidad resultante de la suma de la base imponible
  # general y de la base imponible del ahorro», sumada en `money` (ADR 003 §3.b). Una base imponible
  # general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1).
  definition total_income equals general_tax_base + savings_tax_base

  # Art. 1.Diecinueve.2: «con los límites siguientes» —45.000 euros en los turismos, 53.000 si se
  # trata de vehículos BEV de 8 o 9 plazas, 10.000 en motocicletas y 3.000 en ciclomotores—. Las dos
  # hojas de `MurciaElectricVehicleKind` eligen el límite (nota 4): el de 53.000 euros solo alcanza a
  # los BEV de 8 o 9 plazas y el resto de turismos se queda en 45.000.
  definition maximum_deduction_base equals
    if vehicle_kind.vehicle_category = PassengerCar then
      if vehicle_kind.eight_or_nine_seat_bev then $53,000.00 else $45,000.00
    else if vehicle_kind.vehicle_category = Motorcycle then $10,000.00
    else $3,000.00

  # Art. 1.Diecinueve.3: «en ningún caso podrá superar los 7.000 euros por vehículo».
  definition maximum_deduction equals $7,000.00

  # Art. 1.Diecinueve.3.a) y b): el tipo sobre la base de deducción. La letra a) abre con «no supera
  # los 35.000 euros», que es `<=` (ADR 003 §1.1) y es el único extremo que no coincide con la tabla
  # del art. 1.Cinco (nota 1); los umbrales 45.000 y 60.000 de la individual y 50.000, 75.000 y 95.000
  # de la conjunta se enuncian con «igual o superior a … e inferior a …», es decir `<` sobre el
  # superior. El cierre de las dos tablas da el tipo nulo que activa la regla base de la salida.
  definition coefficient equals
    if filing_mode = Individual then
      if total_income <= $35,000.00 then 30%
      else if total_income < $45,000.00 then 22.5%
      else if total_income < $60,000.00 then 15%
      else 0.0
    else
      if total_income < $50,000.00 then 30%
      else if total_income < $75,000.00 then 22.5%
      else if total_income < $95,000.00 then 15%
      else 0.0

  # Art. 1.Diecinueve.3, cierre de las dos letras: «no habrá derecho a la deducción» desde 60.000 euros
  # en la declaración individual y desde 95.000 en la conjunta. Regla base de importe cero y excepción
  # positiva, sin ningún `not` (AGENTS.md §1.2 y ADR 003 §4.3).
  label no_right_to_electric_vehicle_purchase_deduction_art_1_diecinueve
  definition electric_vehicle_purchase_deduction equals $0

  # Art. 1.Diecinueve.2 y 3 con un tipo asignado: la base son las cantidades satisfechas minoradas en
  # las subvenciones y acotadas en el límite del tipo de vehículo —con suelo en `$0` (ADR 003 §4.1)—;
  # el importe es el tipo sobre esa base, acotado en el tope de 7.000 euros, y se reparte entre los
  # titulares del contrato (nota 5). El divisor se acota en 1 antes de dividir, de modo que el cero
  # nunca llega al denominador (`Integer.max of (n, 1)`, ADR 003 §4.4, clase `zero_divisor` del
  # ticket), y toda la cadena va en `decimal` con una sola conversión a `money` (ADR 003 §3.d.1).
  label electric_vehicle_purchase_deduction_art_1_diecinueve
  exception no_right_to_electric_vehicle_purchase_deduction_art_1_diecinueve
  definition electric_vehicle_purchase_deduction
  under condition coefficient > 0.0
  consequence equals
    let eligible_base equals
      Money.max of $0,
        (Money.min of (vehicle_acquisition_value - public_subsidies_amount),
           maximum_deduction_base) in
    let taxpayers equals Integer.max of (taxpayers_sharing_deduction, 1) in
    $1.00 * ((Decimal.min of
                ((decimal of eligible_base) * coefficient,
                 (decimal of maximum_deduction)))
             / (decimal of taxpayers))
```
