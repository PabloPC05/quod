> Module Iva_retail_trader

# W4-IVR-05 — Recargo de equivalencia: ámbito y concepto de comerciante minorista

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-05`; artículos: LIVA 148, LIVA 149). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `32ab4dac2eb578fd9f8c0f6f238c03f9e31f26741abf0417587918b51b6b3b0e`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaRetailTraderExclusionCause:
  # Arts. 148 y 149; RIVA 59.1: causas por las que no se es comerciante minorista, en el
  # orden del texto. `GoodsNotDeliveredHabitually` es la primera mitad del art. 149.uno.1.º,
  # párrafo primero, y `ActivityNotListedByTheMinisterialOrder` la tercera condición del
  # art. 148.uno (ADR 027 §2).
  -- MerchantCompany
  -- NotAllMembersAreIndividuals
  -- ProductsTransformedByTheTaxpayer
  -- SalesToFinalConsumersBelowEightyPercent
  -- ActivityNotListedByTheMinisterialOrder
  -- GoodsNotDeliveredHabitually

declaration scope IvaRetailTraderCondition:
  # Arts. 148 y 149; RIVA 54 y 59.1: concepto de comerciante minorista.
  # El scope se invoca por producto o conjunto homogéneo; un comerciante con productos
  # transformados y sin transformar requiere invocaciones separadas (ADR 035).
  input is_individual_or_income_attribution_entity content boolean
  # RIVA 59.1, párrafo segundo (ADR 035): el requisito se predica de entidades en
  # atribución de rentas. Para una persona física este dato debe ser true (sin socios).
  # Si is_individual_or_income_attribution_entity es false, este dato no añade una
  # causa: NotAllMembersAreIndividuals solo se publica con el primer dato true y
  # all_members_are_individuals false. Las dos causas subjetivas no se acumulan.
  input all_members_are_individuals content boolean
  # Art. 149.uno.2.º, párrafo segundo: ambas excepciones al 80 % requieren esta condición IAE.
  input retail_trader_under_iae_rules content boolean
  input activity_is_in_a_sector_determined_by_regulation content boolean
  input habitually_delivers_movable_or_livestock_goods content boolean
  input goods_have_been_manufactured_elaborated_or_transformed content boolean
  input sales_to_public_entities_or_final_consumers content money
  input total_sales_of_those_goods content money
  input no_commercial_activity_in_the_prior_year content boolean
  input applies_objective_estimate_with_signs_indices_and_modules content boolean
  output eighty_percent_requirement_met content boolean
  output retail_trader content boolean
  output exclusion_causes content list of IvaRetailTraderExclusionCause
```

## Texto legal literal de la LIVA

###### Artículo 148. Régimen especial del recargo de equivalencia.

Uno. El régimen especial del recargo de equivalencia se aplicará a los comerciantes minoristas que sean personas físicas o entidades en régimen de atribución de rentas en el Impuesto sobre la Renta de las Personas Físicas, que desarrollen su actividad en los sectores económicos y cumplan los requisitos que se determinen reglamentariamente.

Dos. En el supuesto de que el sujeto pasivo a quien sea de aplicación este régimen especial realizase otras actividades empresariales o profesionales sujetas al Impuesto sobre el Valor Añadido, la de comercio minorista sometida a dicho régimen especial tendrá, en todo caso, la consideración de sector diferenciado de la actividad económica.

Tres. Reglamentariamente podrán determinarse los artículos o productos cuya comercialización quedará excluida de este régimen especial.

<small>Se modifica por el art. 6.15.3º de la Ley 55/1999, de 29 de diciembre. [Ref. BOE-A-1999-24786](https://www.boe.es/buscar/doc.php?id=BOE-A-1999-24786).</small>

###### Artículo 149. Concepto de comerciante minorista.

Uno. A los efectos de esta Ley, se considerarán comerciantes minoristas los sujetos pasivos en quienes concurran los siguientes requisitos:

1.º Realizar con habitualidad entregas de bienes muebles o semovientes sin haberlos sometido a proceso alguno de fabricación, elaboración o manufactura, por sí mismos o por medio de terceros.

No se considerarán comerciantes minoristas, en relación con los productos por ellos transformados, quienes hubiesen sometido los productos objeto de su actividad por sí mismos o por medio de terceros, a algunos de los procesos indicados en el párrafo anterior, sin perjuicio de su consideración como tales respecto de otros productos de análoga o distinta naturaleza que comercialicen en el mismo estado en que los adquirieron.

2.º Que la suma de las contraprestaciones correspondientes a las entregas de dichos bienes a la Seguridad Social, a sus entidades gestoras o colaboradoras o a quienes no tengan la condición de empresarios o profesionales, efectuadas durante el año precedente, hubiese excedido del 80 por 100 del total de las entregas realizadas de los citados bienes.

El requisito establecido en el párrafo anterior no será de aplicación en relación con los sujetos pasivos que tengan la condición de comerciantes minoristas según las normas reguladoras del Impuesto sobre Actividades Económicas, siempre que en ellos concurra alguna de las siguientes circunstancias:

a) Que no puedan calcular el porcentaje que se indica en dicho párrafo por no haber realizado durante el año precedente actividades comerciales.

b) Que les sea de aplicación y no hayan renunciado a la modalidad de signos, índices y módulos del método de estimación objetiva del Impuesto sobre la Renta de las Personas Físicas.

Dos. Reglamentariamente se determinarán las operaciones o procesos que no tienen la consideración de transformación a los efectos de la pérdida de la condición de comerciante minorista.

###### Artículo 150. Régimen especial de determinación proporcional de las bases imponibles.

**(Derogado)**

<small>Se deroga por el art. 6.16 de la Ley 55/1999, de 29 de diciembre. [Ref. BOE-A-1999-24786](https://www.boe.es/buscar/doc.php?id=BOE-A-1999-24786).</small>


## Texto legal literal del RIVA

###### Artículo 54. Operaciones no calificadas como de transformación.

A los efectos de lo dispuesto por el artículo 149 de la Ley del Impuesto, se considerará que no son operaciones de transformación y, consecuentemente, no determinarán la pérdida de la condición de comerciante minorista las siguientes operaciones:

1\. Las de clasificación y envasado de productos, que no impliquen transformación de los mismos.

2\. Las de colocación de marcas o etiquetas, así como las de preparación y corte, previas a la entrega de los bienes transmitidos.

3\. El lavado, desinfectado, molido, troceado, descascarado y limpieza de productos alimenticios y, en general, las manipulaciones descritas en el artículo 45, letra a) de este Reglamento.

4\. Los procesos de refrigeración, congelación, troceamiento o desviscerado para las carnes y pescados frescos.

5\. La confección y colocación de cortinas y visillos.

6\. La simple adaptación de las prendas de vestir confeccionadas por terceros.

###### Artículo 59. Requisitos de aplicación.

1\. El régimen especial del recargo de equivalencia se aplicará a los comerciantes minoristas que sean personas físicas o entidades en régimen de atribución de rentas en el Impuesto sobre la Renta de las Personas Físicas y comercialicen al por menor artículos o productos de cualquier naturaleza no exceptuados en el apartado 2 de este artículo.

Las entidades en régimen de atribución de rentas a que se refiere el párrafo anterior sólo quedarán sometidas a este régimen cuando todos sus socios, herederos, comuneros o partícipes sean personas físicas.

2\. En ningún caso será de aplicación este régimen especial en relación con los siguientes artículos o productos:

1.º Vehículos accionados a motor para circular por carretera y sus remolques.

2.º Embarcaciones y buques.

3.º Aviones, avionetas, veleros y demás aeronaves.

4.º Accesorios y piezas de recambio de los medios de transporte comprendidos en los números anteriores.

5.º Joyas, alhajas, piedras preciosas, perlas naturales o cultivadas, objetos elaborados total o parcialmente con oro o platino, así como la bisutería fina que contenga piedras preciosas, perlas naturales o los referidos metales, aunque sea en forma de bañado o chapado.

A los efectos de este Impuesto se considerarán piedras preciosas, exclusivamente, el diamante, el rubí, el zafiro, la esmeralda, el aguamarina, el ópalo y la turquesa.

Se exceptúan de lo dispuesto en este número:

a) Los objetos que contengan oro o platino en forma de bañado o chapado con un espesor inferior a 35 micras.

b) Los damasquinados.

6.º Prendas de vestir o de adorno personal confeccionadas con pieles de carácter suntuario.

A estos efectos se consideran de carácter suntuario las pieles sin depilar de armiño, astrakanes, breistchwaz, burunduky, castor, cibelina, cibelina china, cibeta, chinchillas, chinchillonas, garduñas, gato lince, ginetas, glotón, guepardo, jaguar, león, leopardo nevado, lince, lobo, martas, martas Canadá, martas Japón, muflón, nutria de mar, nutria kanchaska, ocelote, osos, panda, pantera, pekan, pisshiki, platipus, tigre, turones, vicuña, visones, zorro azul, zorro blanco, zorro cruzado, zorro plateado y zorro shadow.

Se exceptúan de lo dispuesto en este número los bolsos, carteras y objetos similares así como las prendas confeccionadas exclusivamente con retales o desperdicios, cabezas, patas, colas, recortes, etc., o con pieles corrientes o de imitación.

7.º Los objetos de arte originales, antigüedades y objetos de colección definidos en el artículo 136 de la Ley del Impuesto.

8.º Los bienes que hayan sido utilizados por el sujeto pasivo transmitente o por terceros con anterioridad a su transmisión.

9.º Los aparatos para la avicultura y apicultura, así como sus accesorios.

10.º Los productos petrolíferos cuya fabricación, importación o venta esté sujeta a los Impuestos Especiales.

11.º Maquinaria de uso industrial.

12.º Materiales y artículos para la construcción de edificaciones o urbanizaciones.

13.º Minerales, excepto el carbón.

14.º Hierros, aceros y demás metales y sus aleaciones, no manufacturados.

15.º El oro de inversión definido en el artículo 140 de la Ley del Impuesto.

<small>Se modifica el apartado 2 por el art. 1.10.4 del Real Decreto 3422/2000, de 15 de diciembre. [Ref. BOE-A-2000-22718](https://www.boe.es/buscar/doc.php?id=BOE-A-2000-22718)</small>

<small>Se modifica el apartado 2.7 por el art. 1.7 del Real Decreto 267/1995, de 24 de febrero. [Ref. BOE-A-1995-5277](https://www.boe.es/buscar/doc.php?id=BOE-A-1995-5277)</small>

<small>Redactados los apartados 1 y 2 conforme a la corrección de errores publicada en BOE núm. 33, de 8 de febrero de 1993. [Ref. BOE-A-1993-3300](https://www.boe.es/buscar/doc.php?id=BOE-A-1993-3300)</small>

```catala
scope IvaRetailTraderCondition:
  definition eighty_percent_requirement_met equals
    (if retail_trader_under_iae_rules and
        (no_commercial_activity_in_the_prior_year or applies_objective_estimate_with_signs_indices_and_modules)
       then true
     else (decimal of sales_to_public_entities_or_final_consumers) * 100%
       > (decimal of total_sales_of_those_goods) * 80%)
  definition exclusion_causes equals
    (if is_individual_or_income_attribution_entity then [] else [MerchantCompany]) ++
    (if is_individual_or_income_attribution_entity and all_members_are_individuals = false
       then [NotAllMembersAreIndividuals] else []) ++
    (if goods_have_been_manufactured_elaborated_or_transformed then [ProductsTransformedByTheTaxpayer] else []) ++
    (if eighty_percent_requirement_met = false then [SalesToFinalConsumersBelowEightyPercent] else []) ++
    (if activity_is_in_a_sector_determined_by_regulation = false then [ActivityNotListedByTheMinisterialOrder] else []) ++
    (if habitually_delivers_movable_or_livestock_goods = false then [GoodsNotDeliveredHabitually] else [])
  definition retail_trader equals (number of exclusion_causes) = 0
```
