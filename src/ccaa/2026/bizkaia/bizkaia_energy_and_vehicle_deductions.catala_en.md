> Module Bizkaia_energy_and_vehicle_deductions
> Using Fiscal_types

# Norma Foral 13/2013 de Bizkaia — deducciones de los artículos 91 quater, 91 quinquies y 91 sexies

Texto legal literal copiado sin modificar de `sources/ccaa/2026/bizkaia/NF-13-2013.md`, norma fijada en `sources/MANIFEST.json`.

## `catala-metadata` congelada por el Planner

```catala-metadata
declaration scope BizkaiaEnergyEfficiencyDeduction:
  # Art. 91 quater: 15 % de las cantidades satisfechas, base máxima anual de 20.000 euros,
  # coeficiente de participación en la comunidad y resta de subvenciones exentas.
  input amounts_paid_for_works content money
  input exempt_subsidies content money
  input community_participation_coefficient content decimal
  input energy_project_eligible content boolean
  output energy_efficiency_deduction content money

declaration scope BizkaiaElectricVehicleDeduction:
  # Art. 91 quinquies: 5 % del valor de adquisición, 10 % con achatarramiento, con base máxima
  # de 10.000 euros en las motocicletas L3e, L4e y L5e y de 40.000 en el resto. La deducción se
  # aplica «por una única compra de alguno de los vehículos referidos en el apartado 1 anterior»:
  # el scope recibe los datos de la compra por la que se deduce.
  input acquisition_value content money
  input vehicle_scrapped content boolean
  input motorcycle_category content boolean
  # Art. 91 quinquies.3, párrafo 3.º: «la base que resulte de lo previsto en el párrafo anterior se
  # reducirá en el importe de dichas subvenciones», con suelo 0,00.
  input exempt_subsidies content money
  internal vehicle_deduction_base content money
  output electric_vehicle_deduction content money

declaration scope BizkaiaChargingPointDeduction:
  # Art. 91 sexies: 15 por ciento de las cantidades satisfechas, con el límite de 5.000 euros por
  # cada instalación y la resta de subvenciones exentas.
  input amounts_paid_per_installation content list of money
  input exempt_subsidies content money
  output charging_point_deduction content money
```

## Texto literal

Artículo 91 quater. Deducción por obras de mejora de la eficiencia energética e integración de energías renovables en las viviendas.

1. Los y las contribuyentes podrán aplicar una deducción del 15 por 100 de las cantidades satisfechas por las siguientes obras y/o instalaciones:

a) Obras realizadas para la reducción de la demanda de calefacción y refrigeración en su vivienda habitual o en cualquier otra vivienda de su titularidad que tuviera arrendada en ese momento, según lo establecido en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos.

b) Obras realizadas para la mejora en el consumo de energía primaria no renovable de su vivienda habitual o de cualquier otra vivienda de su titularidad que tuviera arrendada en ese momento, según lo establecido en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos.

c) Obras de rehabilitación energética llevadas a cabo con el objetivo de obtener mejora de la eficiencia energética de edificios de uso predominante residencial, en los cuales la o el contribuyente sea propietario de una vivienda, que constituya su vivienda habitual o que tuviera arrendada en ese momento, según lo establecido en el artículo 2 de la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos.

2. A efectos de esta deducción, se consideran únicamente las siguientes obras e instalaciones:

a) La instalación de los siguientes equipos de generación que permitan la utilización de energías renovables:

a') Calderas de biomasa para cubrir demanda térmica (calefacción y agua caliente sanitaria) del edificio o vivienda.

b') Sistemas de aerotermia, hidrotermia y geotermia para cubrir demanda térmica (calefacción y agua caliente sanitaria del edificio o vivienda).

c') Instalaciones solares fotovoltaicas para autoconsumo, ya sea individual o compartido, del edificio o vivienda.

d') Instalaciones solares térmicas para cubrir la demanda de agua caliente sanitaria del edificio o vivienda.

Se asimilará a la instalación de los equipos a que se refieren las letras anteriores, la adquisición de acciones, participaciones o cualesquiera otros instrumentos que supongan la participación en fondos propios de entidades en su condición de persona socia, accionista, asociada, partícipe o similar, de entidades cuyo objeto social consista, principalmente, en la ejecución de proyectos que procuren la generación de energía térmica y/o eléctrica a partir de recursos renovables mediante la realización de inversiones en los mencionados equipos. Los citados instrumentos deberán suscribirse, bien en el momento de la constitución de aquélla, bien en una ampliación de capital efectuada en los cinco años siguientes a dicha constitución.

La participación directa o indirecta de la o del contribuyente no podrá ser superior al 10 por 100 del capital social de la entidad o de sus derechos de voto. Cuando la o el contribuyente esté integrado en una unidad familiar, a los efectos de la aplicación de este límite, se considerarán las participaciones de todos los miembros de la misma.

b) Proyectos cuyo objetivo sea la mejora de la eficiencia energética de la vivienda a través de actuaciones individuales o colectivas en edificio completo, que supongan una reducción, como mínimo, de un 30 por 100 del consumo de energía primaria no renovable, o bien, la mejora de la calificación energética de la vivienda o del edificio para obtener una clase energética «A» o «B».

3. La base de la deducción comprenderá las cantidades satisfechas por las obras e instalaciones a las que se refiere el apartado 2 de este artículo.

A estos efectos, se considerarán como cantidades satisfechas por las obras e instalaciones aquellas necesarias para su ejecución, incluyendo los honorarios profesionales, costes de redacción de proyectos técnicos, dirección de obras, coste de ejecución de obras o instalaciones, inversión en equipos y materiales y otros gastos necesarios para su desarrollo, así como la emisión de los correspondientes certificados de eficiencia energética. Así mismo, se incluirán en la base de deducción las cantidades desembolsadas para la adquisición de acciones, participaciones o cualesquiera otros instrumentos que supongan la participación en fondos propios de entidades a la que se refieren los dos últimos párrafos de la letra a) del apartado 2 anterior. En todo caso, no se considerarán en dichas cantidades los costes relativos a la instalación o sustitución de equipos en instalaciones que utilicen combustibles de origen fósil.

Tratándose de obras llevadas a cabo por una comunidad de propietarios y propietarias la cuantía susceptible de formar la base de la deducción de cada contribuyente vendrá determinada por el resultado de aplicar a las cantidades satisfechas por la comunidad de propietarios y propietarias, a las que se refiere el párrafo anterior, el coeficiente de participación que el o la contribuyente tuviese en la misma.

La base máxima anual deducible será de 20.000 euros.

Cuando se hubieran recibido o se fueran a recibir subvenciones a través de un programa de ayudas públicas que resulten exentas en aplicación de la normativa reguladora de este impuesto, la base deducible que resulte de lo previsto en los párrafos anteriores se reducirá en el importe de dichas subvenciones.

4. Las deducciones no aplicadas por insuficiencia de cuota íntegra podrán aplicarse en las declaraciones de los períodos impositivos que concluyan en los cinco años inmediatos y sucesivos.

5. Esta deducción es incompatible sobre las mismas cantidades invertidas con las deducciones previstas en los artículos 87 y 87 bis de esta Norma Foral.

6. Para la práctica de las deducciones previstas en este artículo se deberá aportar la siguiente documentación:

a) En el caso de instalación de equipos de generación previstos en la letra a) del apartado 2 de este artículo, una declaración responsable del o de la contribuyente en la que conste de forma detallada la descripción del equipo instalado, junto con el certificado del instalador correspondiente y, en su caso, del registro de la instalación ante el órgano competente.

Cuando se trate de instalaciones solares fotovoltaicas para autoconsumo, ya sea individual o compartido, del edificio o vivienda, se deberá incluir además, Certificado de Instalación Eléctrica (CIE), de acuerdo con el Reglamento electrotécnico de baja tensión (en instalaciones eléctricas de cualquier tipología), emitido por la empresa instaladora y diligenciado por el órgano competente, así como la Declaración responsable de puesta en servicio de elementos de generación con sello del órgano competente.

En el caso de adquisición de acciones, participaciones o cualesquiera otros instrumentos que supongan la participación en fondos propios de entidades que tengan por objeto fundamental la generación de energía térmica y/o eléctrica a partir de recursos renovables mediante la instalaciones previstas en el apartado 2.a), la deducción se acreditará mediante certificación emitida por la propia entidad del cumplimiento tanto por parte de la propia entidad como por parte de la persona adquiriente de las acciones o participaciones, de las condiciones exigidas, adjuntando además la identificación de la inscripción en el registro administrativo de autoconsumo de energía eléctrica de las instalaciones solares fotovoltaicas de la propia entidad, o en su caso, la declaración responsable mencionada.

b) En el caso de los proyectos previstos en la letra b) del apartado 2 de este artículo, certificados de eficiencia energética de la vivienda o del edificio, expedidos por personal técnico competente antes y después de la realización de aquéllos, que acrediten los requisitos previstos en la citada letra.

Los certificados de eficiencia energética deberán haber sido expedidos y registrados con arreglo a lo dispuesto en el Real Decreto 390/2021, de 1 de junio, por el que se aprueba el procedimiento básico para la certificación de la eficiencia energética de los edificios.

A los efectos de acreditar el cumplimiento de los requisitos exigidos para la práctica de esta deducción serán válidos los certificados expedidos antes del inicio de las obras siempre que no hubiera transcurrido un plazo de dos años entre la fecha de su expedición y la del inicio de estas.

c) Las facturas correspondientes a las cantidades invertidas en las obras previstas en este artículo.

En el caso de adquisición de acciones, participaciones o cualesquiera otros instrumentos que supongan la participación en fondos propios de entidades que tengan por objeto fundamental la generación de energía térmica y/o eléctrica a partir de recursos renovables mediante las instalaciones previstas en el apartado 2.a), justificación documental de las cantidades satisfechas para la suscripción de las mismas.

7. No dará derecho a practicar esta deducción las cantidades invertidas en equipos y entidades previstas en el apartado 2 de este artículo, utilizadas para el desarrollo de actividades económicas, ni las obras realizadas en la parte de la vivienda afecta a actividades económicas.

8. Sin perjuicio de lo establecido en el apartado 4 de este artículo, la deducción se practicará cuando se acredite que se cumplen todos los requisitos establecidos para su aplicación en el período impositivo:

- En el que, habiéndose adquirido los equipos de generación o utilización de energías renovables, se disponga de los certificados correspondientes o en el que se adquieran las acciones o participaciones en fondos propios de entidades, en los supuestos previstos en la letra a) del apartado 2.

- En el que se expida el certificado de eficiencia energética, en los supuestos previstos en la letra b) del apartado 2.

Artículo 91 quinquies. Deducción por la adquisición de determinados vehículos respetuosos con el medio ambiente.

1. Las y los contribuyentes podrán deducir el 5 por 100 del valor de adquisición de un vehículo nuevo que reúna los siguientes requisitos:

1.º Los vehículos deberán pertenecer a alguna de las categorías siguientes:

a) Turismos M1: Vehículos de motor con al menos cuatro ruedas diseñados y fabricados para el transporte de pasajeros y pasajeras, que tengan, además del asiento de la persona conductora, ocho plazas como máximo.

b) Cuadriciclos ligeros L6e: Cuadriciclos ligeros cuya masa en vacío sea inferior o igual a 425 kg, no incluida la masa de las baterías, cuya velocidad máxima por construcción sea inferior o igual a 45 km/h, y potencia máxima inferior o igual a 6 kW.

c) Cuadriciclos pesados L7e: Vehículos de cuatro ruedas, con una masa en orden de marcha (no incluido el peso de las baterías) inferior o igual a 450 kg en el caso de transporte de pasajeras y pasajeros y a 600 kg en el caso de transporte de mercancías, y que no puedan clasificarse como cuadriciclos ligeros.

d) Motocicletas L3e, L4e, L5e: Vehículos con dos ruedas, o con tres ruedas simétricas o asimétricas con respecto al eje medio longitudinal del vehículo, de más de 50 cm3 o velocidad mayor a 50 km/h y cuyo peso bruto vehicular no exceda de una tonelada.

2.º Los modelos de los vehículos deberán figurar en la Base de Vehículos del Instituto para la Diversificación y Ahorro de la Energía IDAE, y cumplir los siguientes requisitos:

a) Para los vehículos pertenecientes a la categoría M1 se exige la pertenencia a alguno de los siguientes tipos:

i) Vehículos eléctricos de batería (BEV), propulsados total y exclusivamente mediante motores eléctricos cuya energía procede, parcial o totalmente, de la electricidad de sus baterías, utilizando para su recarga la energía de una fuente exterior al vehículo, por ejemplo, la red eléctrica.

ii) Vehículos eléctricos de autonomía extendida (REEV), propulsados total y exclusivamente mediante motores eléctricos cuya energía procede, parcial o totalmente, de la electricidad de sus baterías, utilizando para su recarga la energía de una fuente exterior al vehículo y que incorporan motor de combustión interna de gasolina o gasóleo para la recarga de las mismas.

iii) Vehículo eléctrico de células de combustible (FCV): Vehículo eléctrico que utiliza exclusivamente energía eléctrica procedente de una pila de combustible de hidrógeno embarcado.

iv) Vehículo eléctrico híbrido de células de combustible (FCHV): Vehículo eléctrico de células de combustible que equipa, además, baterías eléctricas recargables.

b) Para los vehículos pertenecientes a la categoría L se exige:

i) Estar propulsados exclusivamente por motores eléctricos y estar homologados como vehículos eléctricos.

ii) Las motocicletas eléctricas nuevas (categorías L3e, L4e y L5e) han de tener baterías de litio, motor eléctrico con una potencia del motor igual o superior a 3 kW, y una autonomía mínima de 70 km.

3.º Los vehículos no podrán estar afectos a una actividad económica.

4.º Deberán estar matriculados por primera vez en España a nombre de la o del contribuyente.

2. La deducción prevista en el apartado anterior será del 10 por 100 del valor de adquisición cuando el o la contribuyente haya procedido al achatarramiento de un vehículo de su titularidad en las condiciones previstas reglamentariamente.

3. La base de esta deducción estará constituida por el valor de adquisición del vehículo, incluidos los gastos y tributos inherentes a la adquisición.

La base máxima de esta deducción será de 10.000 euros en el caso de las motocicletas L3e, L4e, L5e y de 40.000 euros en el resto de los casos.

Cuando se hubieran recibido o se fueran a recibir subvenciones a través de un programa de ayudas públicas que resulten exentas en aplicación de la normativa reguladora de este impuesto, la base que resulte de lo previsto en el párrafo anterior se reducirá en el importe de dichas subvenciones.

La persona contribuyente podrá aplicar la deducción prevista en este apartado por una única compra de alguno de los vehículos referidos en el apartado 1 anterior.

4. A los efectos de esta deducción, se asimilará a la adquisición el arrendamiento por el que el arrendador pone a disposición de la persona contribuyente un vehículo de los mencionados en el apartado 1 anterior a cambio de la satisfacción de las cuotas acordadas durante un periodo de tiempo determinado.

En el supuesto previsto en el párrafo anterior, la base de deducción estará constituida por el conjunto de las cuotas satisfechas en el periodo impositivo, teniendo en cuenta, en todo caso, la base máxima prevista en el apartado 3 anterior.

5. En caso de que con posterioridad a su adquisición los vehículos a que se refieren los apartados anteriores se afectaran a una actividad económica, se perderá el derecho a la deducción practicada, debiendo proceder a regularizar su situación tributaria en la declaración correspondiente al ejercicio en que tal afectación se produzca. La regularización deberá incluir, asimismo, los intereses de demora correspondientes.

Artículo 91 sexies. Deducción por instalaciones de puntos de recarga de vehículos eléctricos.

1. Las y los contribuyentes podrán aplicar una deducción del 15 ciento de las cantidades satisfechas para la instalación, en finca de su propiedad o en garaje comunitario, en el que ostente una cuota de participación en cuanto propietaria o propietario del mismo, de puntos de recarga de vehículos eléctricos de su propiedad y uso para fines particulares.

2. La base de la deducción a que se refiere el apartado 1 anterior tendrá un límite máximo por contribuyente de 5.000 euros por cada instalación y se practicará en el período impositivo en el que se finalice y se ponga en funcionamiento la instalación del punto de recarga de vehículos eléctricos en la finca o en el garaje comunitario.

3. De las cantidades que forman parte de la base de la deducción se restará el importe de las subvenciones exentas de este Impuesto que la o el contribuyente reciba, en su caso, por el referido concepto deducible.

CAPÍTULO VII OTRAS DEDUCCIONES

## Formalización

```catala
scope BizkaiaEnergyEfficiencyDeduction:
  # ADR 076: la elegibilidad del proyecto (reducción >=30 % o clase A/B) la acredita el llamador.
  # Aplicamos el tope anual a la base atribuible y después reducimos esa base por la subvención.
  definition energy_efficiency_deduction equals
    if energy_project_eligible then $1.00 * (15% * (Decimal.max of (0.0,
      ((Decimal.min of (20000.0,
        Decimal.max of 0.0, ((decimal of amounts_paid_for_works) * community_participation_coefficient)))
        - (decimal of exempt_subsidies))))) else $0.00

scope BizkaiaElectricVehicleDeduction:
  # Art. 91 quinquies.2 y 3: base topada por categoría, minorada por ayudas exentas.
  definition vehicle_deduction_base equals
    Money.max of ($0, (Money.min of ((if motorcycle_category then $10,000.00 else $40,000.00), acquisition_value) - exempt_subsidies))
  definition electric_vehicle_deduction equals
    $1.00 * ((decimal of vehicle_deduction_base) * (if vehicle_scrapped then 10% else 5%))

scope BizkaiaChargingPointDeduction:
  # Art. 91 sexies: límite de base por instalación, subvención minorada y 15 %.
  definition charging_point_deduction equals
    $1.00 * (15% * (decimal of (Money.max of ($0,
      ((Money.sum of (map each amount among amounts_paid_per_installation to (Money.min of ($5,000.00, (Money.max of ($0, amount)))))) - exempt_subsidies)))))
```
