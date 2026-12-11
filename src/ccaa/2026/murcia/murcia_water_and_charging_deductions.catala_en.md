> Module Murcia_water_and_charging_deductions
> Using Fiscal_types

# W2-MU-07 — Deducciones por dispositivos domésticos de ahorro de agua y por instalación de infraestructuras de recarga

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md`
(`BOE-A-2011-10542`, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 5 de noviembre, por el que se aprueba el
Texto Refundido de las disposiciones legales vigentes en la Región de Murcia en materia de tributos
cedidos. Se copian las líneas 229 a 240 (art. 1.Cuatro) y 613 a 626 (art. 1.Veinte), que son el
cuerpo vigente en 2026. El fichero fijado no contiene redacción con efectos 1 de enero de 2027
(`AGENTS.md` §5.10) ni notas `<small>` dentro de estos dos bloques, así que no hay texto de
consolidación que excluir.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-07`, huella
`d10834109eaa2c3c65ea85d7cd759b08efc59cc508775939b3bdd4e19b442ede`) y se reproducen aquí completos
y sin cambios:

```catala-metadata
declaration scope MurciaWaterSavingDeviceDeduction:
  # Art. 1.Cuatro.1: «una deducción en el tramo autonómico del citado Impuesto del 20% de
  # las inversiones realizadas en dispositivos domésticos de ahorro de agua».
  input water_saving_device_investment content money
  # Art. 1.Cuatro.4: «La base máxima anual de esta deducción se establece en la cantidad de
  # 300 euros, sin que, en todo caso, el importe de la citada deducción pueda superar los
  # 60 euros anuales».
  # Art. 1.Cuatro.5: la deducción exige el reconocimiento previo de la Administración
  # regional (hecho acreditado del llamador).
  internal maximum_deduction_base content money
  internal maximum_deduction content money
  internal coefficient content decimal
  output water_saving_device_deduction content money

declaration scope MurciaElectricVehicleChargingPointDeduction:
  # Art. 1.Veinte.2: la base son las cantidades satisfechas para la instalación de la
  # infraestructura de recarga, «incluidos los gastos y tributos inherentes a la misma,
  # minorada con las subvenciones o ayudas públicas percibidas, con un límite máximo de
  # 4.000 euros». El texto fijado no fija el porcentaje; el Manual 2025, «Por gastos en la
  # instalación de infraestructuras de recarga de vehículos eléctricos», dice «El 100 por
  # 100 de la base definida en el punto siguiente» y «Se establece un límite máximo de
  # 4.000 euros por infraestructura de recarga y contribuyente» (duda D-6).
  input charging_point_installation_cost content money
  input public_subsidies_amount content money
  # Manual 2025, misma página: «Si hubiera más de un contribuyente que hubiera satisfecho
  # cantidades por la misma infraestructura procederá el prorrateo de la deducción, a
  # partes iguales en el caso de gananciales y según los pagos realizados en el resto de
  # supuestos».
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output electric_vehicle_charging_point_deduction content money
```

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **La base del art. 1.Cuatro es una cota de la base y el tope de 60 euros una cota del importe
   (art. 1.Cuatro.4).** El apartado 4 fija dos límites distintos: «La base máxima anual de esta
   deducción se establece en la cantidad de 300 euros» y «sin que, en todo caso, el importe de la
   citada deducción pueda superar los 60 euros anuales». Son dos techos de naturaleza distinta y el
   módulo los guarda en las dos internas congeladas: `maximum_deduction_base` acota la base y
   `maximum_deduction` acota la deducción. Con el 20 por 100 del apartado 1 los dos coinciden
   exactamente —el 20 por 100 de 300,00 euros son 60,00 euros—, así que el tope del importe nunca
   recorta nada por debajo del de la base; se implementa igualmente porque es texto legal y porque
   con otra redacción del porcentaje dejaría de ser redundante.
2. **El 20 por 100 se compone en `decimal` y se convierte a `money` una sola vez (art. 1.Cuatro.1).**
   La cadena es `coefficient * decimal of base acotada` y la conversión a `money` ocurre en
   `$1.00 * (…)`, como único redondeo; el tope se aplica después con `Money.min`, que es una
   comparación exacta entre importes en céntimos y no una segunda conversión (ADR 003 §3.d).
3. **La base del art. 1.Veinte es la cantidad satisfecha minorada en las subvenciones y acotada en
   4.000 euros (art. 1.Veinte.2).** El apartado 2 define «las cantidades satisfechas para la
   instalación de la citada infraestructura, incluidos los gastos y tributos inherentes a la misma,
   minorada con las subvenciones o ayudas públicas percibidas, con un límite máximo de 4.000 euros»:
   la resta la entrega el llamador ya resuelta en dos importes y el módulo la hace y acota la base.
   Es una cota de la base, no del importe, y por eso vive en `maximum_deduction_base`.
4. **El porcentaje del art. 1.Veinte es el 100 por 100 (duda D-6 del Planner).** El texto fijado no
   cuantifica el porcentaje de la deducción; el Manual de Renta 2025 de la AEAT, «Por gastos en la
   instalación de infraestructuras de recarga de vehículos eléctricos», dice «El 100 por 100 de la
   base definida en el punto siguiente». Se congela esa lectura en `coefficient`, que deja la
   deducción igual a la base acotada y prorrateada.
5. **El prorrateo entre varios contribuyentes es una fracción acotada en `[0, 1]` y el divisor se
   blinda (Manual 2025 y ADR 003 §3.e.2).** «Si hubiera más de un contribuyente que hubiera
   satisfecho cantidades por la misma infraestructura procederá el prorrateo de la deducción, a
   partes iguales en el caso de gananciales y según los pagos realizados en el resto de supuestos»:
   el llamador entrega el número de contribuyentes que comparten la deducción y el módulo aplica
   `1 / max(n, 1)`, acotado en `[0, 1]` para que una entrada fuera de dominio no amplíe la
   deducción. Con `n = 0` el divisor blindado da la parte entera.
6. **Un importe negativo está fuera de dominio y se acota en `$0` (ADR 003 §4.1).** Las dos salidas
   son deducciones en cuota y nunca pueden ser negativas: una inversión, un coste o una subvención
   negativa se acotan en `$0` —la subvención, dentro de la resta, para que no amplíe la base— y la
   salida del art. 1.Veinte lleva además su propio suelo en `$0.00`.
7. **El reconocimiento previo y la factura son hechos acreditados del llamador (art. 1.Cuatro.5 y
   art. 1.Veinte.2).** El apartado 5 del art. 1.Cuatro exige «el reconocimiento previo de la
   Administración regional sobre su procedencia» y el apartado 2 del art. 1.Veinte que «El
   contribuyente deberá justificar la inversión mediante la aportación de la correspondiente
   factura»: son requisitos de acreditación, no magnitudes del cálculo, y la `catala-metadata`
   congelada no les da entrada. Lo mismo vale para la titularidad y el funcionamiento durante dos
   años (art. 1.Veinte.3) y para la vivienda habitual (art. 1.Cuatro.3).
8. **El remanente por insuficiencia de cuota y el orden de las deducciones no se modelan (art.
   1.Veinte.4 y art. 1.Cinco.6).** El apartado 4 permite aplicar el sobrante «como máximo, en los
   tres periodos impositivos posteriores» y el art. 1.Cinco.6 ordena estas deducciones en penúltimo
   y último lugar cuando concurren con otras: son reglas de aplicación sobre la cuota íntegra
   autonómica, que este módulo no recibe, y viven en el *scope* de la cuota y en el llamador.

## Texto legal fijado

Cada bloque reproduce, sin cambios, las líneas que el Planner fijó en `source_lines` del ticket. El
detalle de la norma (commit y SHA-256) está en `sources/MANIFEST.json`.

### `cuatro_ahorro_agua` — `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:229-240`

Cuatro. Deducción autonómica por inversiones en dispositivos domésticos de ahorro de agua.

1\. De acuerdo con lo previsto en el artículo 46.1.c) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se establece para los contribuyentes del Impuesto sobre la Renta de las Personas Físicas con residencia habitual en la Región de Murcia una deducción en el tramo autonómico del citado Impuesto del 20% de las inversiones realizadas en dispositivos domésticos de ahorro de agua, de acuerdo con lo establecido en el artículo 4 de la Ley 6/2006, de 21 de julio, de ahorro de agua, sobre incremento de las medidas de ahorro y conservación en el consumo de agua en la Comunidad Autónoma de la Región de Murcia.

2\. La base de esta deducción estará constituida por las cantidades satisfechas para la adquisición e instalación de los dispositivos domésticos de ahorro de agua que hayan corrido a cargo del contribuyente.

3\. Para poder aplicar esta deducción, será requisito indispensable que las cantidades satisfechas en el ejercicio lo sean para la adquisición e instalación de los dispositivos domésticos de ahorro de agua en viviendas que constituyan la vivienda habitual del contribuyente, conforme a la definición que de la misma se realiza en el artículo 1, Uno, 5, de este Texto Refundido.

4\. La base máxima anual de esta deducción se establece en la cantidad de 300 euros, sin que, en todo caso, el importe de la citada deducción pueda superar los 60 euros anuales.

5\. La deducción establecida en este apartado Cuatro requerirá el reconocimiento previo de la Administración regional sobre su procedencia en la forma que reglamentariamente se determine, consistiendo en todo caso en un procedimiento de un solo y simple acto que dé la máxima facilidad al contribuyente.

### `veinte_infraestructuras_recarga` — `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:613-626`

Veinte. Deducción por gastos en la instalación de infraestructuras de recarga de vehículos eléctricos.

1\. Los contribuyentes podrán aplicar una deducción por la instalación, en finca de su propiedad o en garaje comunitario, de una infraestructura de recarga de vehículos eléctricos de su titularidad destinados a su uso particular.

2\. La base de la deducción vendrá determinada por las cantidades satisfechas para la instalación de la citada infraestructura, incluidos los gastos y tributos inherentes a la misma, minorada con las subvenciones o ayudas públicas percibidas, con un límite máximo de 4.000 euros.

Se podrán deducir los costes que resulten subvencionables según el “Programa de incentivos 2” del Real Decreto 266/2021, de 13 de abril, por el que se aprueba la concesión directa de ayudas a las comunidades autónomas y a las ciudades de Ceuta y Melilla para la ejecución de programas de incentivos ligados a la movilidad eléctrica (MOVES III) en el marco del Plan de Recuperación, Transformación y Resiliencia Europeo.

El contribuyente deberá justificar la inversión mediante la aportación de la correspondiente factura.

3\. Para la aplicación de la deducción deberá mantenerse la titularidad y el funcionamiento de la instalación durante al menos dos años a partir de su puesta en marcha.

4\. En el caso de que el importe de la deducción no pueda aplicarse en su totalidad en el periodo impositivo de la realización de la inversión, por insuficiencia de la cuota íntegra autonómica, la cantidad restante podrá ser aplicada, como máximo, en los tres periodos impositivos posteriores.

## Implementación

```catala
scope MurciaWaterSavingDeviceDeduction:
  # Contrato de la entrada:
  # -- water_saving_device_investment: money. Art. 1.Cuatro.2: «las cantidades satisfechas para la
  #    adquisición e instalación de los dispositivos domésticos de ahorro de agua que hayan corrido
  #    a cargo del contribuyente». El llamador entrega el importe satisfecho en el ejercicio, con
  #    los requisitos del apartado 3 (vivienda habitual) y del apartado 5 (reconocimiento previo de
  #    la Administración regional) ya acreditados (decisión 7).

  # Art. 1.Cuatro.4: «La base máxima anual de esta deducción se establece en la cantidad de 300
  # euros». Es una cota de la base y no del importe (decisión 1).
  definition maximum_deduction_base equals $300.00

  # Art. 1.Cuatro.4: «sin que, en todo caso, el importe de la citada deducción pueda superar los 60
  # euros anuales». Cota del importe, independiente de la anterior (decisión 1).
  definition maximum_deduction equals $60.00

  # Art. 1.Cuatro.1: «una deducción en el tramo autonómico del citado Impuesto del 20% de las
  # inversiones realizadas en dispositivos domésticos de ahorro de agua». El tipo se queda en
  # `decimal` hasta la única conversión a `money` (decisión 2; ADR 003 §3.d).
  definition coefficient equals 20%

  # Art. 1.Cuatro.1, 2 y 4: el 20 por 100 de las cantidades satisfechas, acotadas primero en `$0`
  # —un importe negativo está fuera de dominio y no puede producir una minoración negativa
  # (decisión 6; ADR 003 §4.1)— y después en la base máxima de 300,00 euros. El producto se compone
  # en `decimal` y se convierte a `money` una sola vez; el tope de 60,00 euros se aplica al final con
  # `Money.min`, que compara importes exactos en céntimos y no vuelve a redondear (ADR 003 §3.d.1).
  definition water_saving_device_deduction equals
    Money.min of
      maximum_deduction,
      ($1.00
        * (coefficient
            * (decimal of
                (Money.min of
                  maximum_deduction_base,
                  (Money.max of $0, water_saving_device_investment)))))
```

```catala
scope MurciaElectricVehicleChargingPointDeduction:
  # Contrato de las entradas:
  # -- charging_point_installation_cost: money. Art. 1.Veinte.2: «las cantidades satisfechas para la
  #    instalación de la citada infraestructura, incluidos los gastos y tributos inherentes a la
  #    misma». El llamador entrega el coste satisfecho en el ejercicio, con los requisitos del
  #    apartado 1 (finca propia o garaje comunitario, titularidad del contribuyente y uso
  #    particular) y del apartado 3 (dos años de titularidad y funcionamiento) ya acreditados, y con
  #    la factura del apartado 2 en su poder (decisión 7).
  # -- public_subsidies_amount: money. Art. 1.Veinte.2: «minorada con las subvenciones o ayudas
  #    públicas percibidas». El llamador entrega las subvenciones percibidas para esa instalación,
  #    que es la magnitud que resta de la base.
  # -- taxpayers_sharing_deduction: integer. Manual 2025, «Por gastos en la instalación de
  #    infraestructuras de recarga de vehículos eléctricos»: el prorrateo de la deducción entre los
  #    contribuyentes que hayan satisfecho cantidades por la misma infraestructura. El llamador
  #    entrega el número de contribuyentes que comparten la deducción (decisión 5).

  # Art. 1.Veinte.2: «con un límite máximo de 4.000 euros». Es una cota de la base y no del importe
  # (decisión 3).
  definition maximum_deduction_base equals $4,000.00

  # Art. 1.Veinte.2 y Manual 2025: el texto fijado no cuantifica el porcentaje y el Manual dice «El
  # 100 por 100 de la base definida en el punto siguiente» (duda D-6, decisión 4). El tipo se queda
  # en `decimal` hasta la única conversión a `money`.
  definition coefficient equals 100%

  # Art. 1.Veinte.2 y Manual 2025: la base es el coste satisfecho menos las subvenciones percibidas,
  # acotada en `$0` —una subvención mayor que el coste no puede producir una base negativa que luego
  # amplíe la deducción (decisión 6; ADR 003 §4.1)— y después en los 4.000,00 euros. El porcentaje y
  # la fracción de prorrateo se componen en `decimal` con la división blindada en
  # `Integer.max of (…, 1)` y la fracción acotada en `[0, 1]` (decisión 5; ADR 003 §3.e.2), y la
  # conversión a `money` es única (ADR 003 §3.d.1). La salida lleva su propio suelo en `$0.00`
  # porque una deducción en cuota nunca es negativa (ADR 003 §4.1).
  definition electric_vehicle_charging_point_deduction equals
    Money.max of $0,
      ($1.00
        * (coefficient
            * ((decimal of
                  (Money.min of
                    maximum_deduction_base,
                    (Money.max of $0,
                      (charging_point_installation_cost - public_subsidies_amount))))
                * (Decimal.min of 1.0,
                    (Decimal.max of 0.0,
                      (1.0
                        / (decimal of
                            (Integer.max of (taxpayers_sharing_deduction, 1)))))))))
```
