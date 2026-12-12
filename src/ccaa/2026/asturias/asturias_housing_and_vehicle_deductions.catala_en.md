> Module Asturias_housing_and_vehicle_deductions
> Using Fiscal_types

# W2-AS-14 — Adquisición o rehabilitación de vivienda habitual por determinados colectivos y vehículos eléctricos (arts. 14 decies y 14 undecies)

Las dos deducciones de la cuota íntegra autonómica asturiana que recaen sobre una inversión: la del
art. 14 decies, por las cantidades satisfechas en la adquisición o rehabilitación de la vivienda
habitual en concejos en riesgo de despoblamiento o en crisis demográfica —con un porcentaje reforzado
para los contribuyentes de hasta 35 años y los miembros de familias numerosas o monoparentales— y para
los menores de esa edad fuera de esos concejos, y la del art. 14 undecies, por la adquisición de
vehículos eléctricos nuevos o kilómetro cero.

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma
`CCAA_ASTURIAS` del `sources/MANIFEST.json`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`, líneas
663 a 693 y 695 a 713). Las notas `<small>` de consolidación —seis en el art. 14 decies y cuatro en el
art. 14 undecies— se excluyen como notas conforme a `sources/README.md`: el cuerpo transcrito es el
vigente en 2026, incluida la redacción del art. 39.21 de la Ley 5/2025, de 31 de diciembre, que añade
el ejercicio 2026 a la lista del art. 14 undecies.1.

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **La edad y la familia numerosa o monoparental son dos hechos distintos, y la spec recongelada los
   separa.** El apartado 1 fija un 5 por ciento base y lo eleva al 10 por ciento «cuando la adquisición
   o rehabilitación se lleve a cabo por contribuyentes de hasta 35 años, así como por los miembros de
   familias numerosas o monoparentales»; el apartado 2 concede el 5 por ciento solo a «los contribuyentes
   de hasta 35 años de edad» que adquieran fuera de los concejos, con el límite de valor de 250.000
   euros. La `catala-metadata` recongelada por el Planner (ADR 007 §10) entrega los dos hechos por
   separado, en `taxpayer_up_to_35_years` y `large_or_single_parent_family_member`: fuera de los
   concejos solo la edad da derecho, y dentro de ellos cualquiera de los dos eleva el tipo al 10 por
   ciento. La edad incluye el año en que el contribuyente cumple los 36 (Manual práctico de Renta 2025)
   y la resuelve el llamador (ADR 007 §10).
2. **El tope de 250.000 euros del art. 14 decies.2 solo condiciona el supuesto de fuera de los
   concejos.** El apartado 1 no lo menciona, de modo que la condición del derecho es disyuntiva: o la
   vivienda está en un concejo en riesgo de despoblamiento o en crisis demográfica —y entonces el
   apartado 1 no mira el valor del inmueble—, o se aplica el apartado 2, que exige el colectivo del
   porcentaje reforzado y que «el valor de los mismos no exceda de 250.000 euros». «No exceda» es `<=`
   (ADR 003 §1.1): 250.000,00 euros exactos dan derecho.
3. **«Base máxima» del art. 14 decies.4 es una cota de la base, no de la deducción.** El apartado 4
   dice «La base máxima de esta deducción será de 10.000 euros y vendrá constituida por las cantidades
   invertidas durante el ejercicio … incluyéndose los importes destinados a la amortización de préstamos
   hipotecarios»: acota la base, y la deducción es el porcentaje sobre esa base ya acotada.
4. **El prorrateo del art. 14 decies.5 se aplica a la base máxima, como dice el texto.** «En el
   supuesto de que más de un contribuyente tenga derecho a la aplicación de la deducción por los mismos
   bienes para un mismo período impositivo, la base máxima de la deducción se prorrateará entre ellos
   por partes iguales»: lo que se reparte es la base máxima —10.000 euros—, y la base de cada
   contribuyente es el mínimo entre sus cantidades y su parte de la base máxima. Es la misma regla de
   acotar antes y repartir después que `docs/ADR/007-…-sur-oeste.md` §6 fija para el art. 14 de la
   certificación forestal, y hace que la suma de las bases de todos los cotitulares no supere los
   10.000 euros del apartado 4.
5. **El límite del art. 14 decies.5 es sobre la base imponible, y por declaración.** «la base imponible
   del contribuyente no excederá de 35.000 euros en tributación individual ni de 45.000 euros en
   tributación conjunta» es la fila «no supere U» de la tabla del ADR 003 §1.1, es decir `<=`: las dos
   fronteras exactas dan derecho. La suma es la de las bases imponibles general (art. 48 LIRPF) y del
   ahorro (art. 49 LIRPF), que entran como dos `money` separados; una base general negativa se conserva
   con su signo y el límite se cumple igual (ADR 003 §4.1).
6. **El art. 14 decies.3 y los apartados 6 a 8 son hechos del llamador.** El mantenimiento del
   domicilio fiscal en el concejo durante al menos tres años, la acreditación documental del gasto por
   factura y las condiciones de familia numerosa y monoparental —esta última por remisión al art. 12—
   son circunstancias que el contribuyente acredita y que el llamador aporta ya depuradas (ADR 003
   §4.2 y §4.4); el *scope* recibe únicamente las cantidades que dan derecho y los dos hechos del
   colectivo, `taxpayer_up_to_35_years` y `large_or_single_parent_family_member` (ADR 007 §10).
7. **El art. 14 undecies.3 reduce la base antes de acotarla.** «la base de la deducción se reducirá,
   en su caso, por el importe de las ayudas públicas percibidas por el contribuyente para la
   adquisición del vehículo» y la base máxima es de 50.000 euros: el orden importa y es
   `min(50.000; max(0; cantidades − ayudas))`, no `max(0; min(50.000; cantidades) − ayudas)`. Una ayuda
   igual o superior a las cantidades deja la base en cero y la deducción en `$0`.
8. **El reparto del art. 14 undecies.2 se hace sobre la deducción ya calculada, nunca sobre las
   cantidades, y por eso el *scope* no recibe ni devuelve una cuota por cónyuge.** «En el supuesto de
   compraventa de vehículos en régimen de gananciales, salvo que en el contrato se identifique
   claramente al comprador, la deducción podrá prorratearse a partes iguales por ambos cónyuges aun
   cuando la factura se emita únicamente a nombre de uno de ellos» reparte *la deducción*, y el
   apartado 3 fija el tope de 50.000 euros sobre «la base de la deducción» del vehículo: se acota
   primero y se reparte después, como manda `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §6 para
   los apartados 3 y 4 del art. 14 de la certificación forestal. Por eso `vehicle_purchase_amount` y
   `public_aid_for_vehicle` son las cantidades y las ayudas de la adquisición **del vehículo completo**,
   sin repartir entre cónyuges, y el tope de los 50.000 euros se aplica una sola vez sobre esa base
   entera. Si el matrimonio opta por el prorrateo potestativo del apartado 2, lo que se divide por
   mitades es la deducción que devuelve el *scope* —o, lo que es lo mismo, la base ya acotada, porque
   el porcentaje es lineal—; repartir las cantidades antes de acotar aplicaría el tope a cada mitad y
   duplicaría el beneficio: un vehículo de 60.000,00 euros en gananciales sin comprador identificado da
   15 % × min(50.000,00; 60.000,00) = 7.500,00 euros, **3.750,00 euros por cónyuge**, y no
   15 % × 30.000,00 = 4.500,00 euros a cada uno (9.000,00 euros por pareja). El reparto es además
   potestativo («podrá»), de modo que el *scope* devuelve la deducción de la adquisición; una cuota por
   cónyuge exigiría recongelar la spec con un divisor al estilo de `taxpayers_sharing_deduction` del
   art. 14 decies.5, y el tope se seguiría aplicando antes del reparto (duda D-AS-14 del cierre del
   ticket). El contrato que se sigue es, por tanto, el que exige la auditoría: el llamador ejecuta el
   *scope* **una sola vez sobre la adquisición completa** y, si el matrimonio ejercita el reparto
   potestativo del apartado 2, **divide por mitades la salida** —3.750,00 euros por cónyuge sobre una
   deducción de 7.500,00 euros—, nunca la entrada. Los dos casos
   `Gananciales_Acota_Antes_De_Repartir` (deducción de la adquisición completa: `$7,500.00`) y
   `Gananciales_Cuota_Por_Conyuge` (mitad de esa deducción ya acotada: `$3,750.00` por cónyuge, no
   `$4,500.00`) fijan las dos mitades del reparto.
9. **El art. 14 undecies.5 es un hecho acreditado y el periodo impositivo también.** Que el vehículo
   no esté afecto a actividades económicas, que sea nuevo o kilómetro cero de las categorías del anexo
   I del Real Decreto 266/2021 (apartado 4) y que la adquisición caiga en los ejercicios 2022 a 2026
   (apartado 1) los aporta el llamador en `acquisition_within_deduction_period` (ADR 003 §4.2). El
   Manual práctico de Renta 2025 solo alcanza a los ejercicios 2024 y 2025 porque describe la redacción
   anterior del apartado 1, y manda el texto fijado, que incluye 2026.
10. **Un solo redondeo por deducción (AGENTS.md §5.4 y ADR 003 §3.c.1 y §3.d.1).** En el art. 14
    decies la cadena —base acotada y prorrateada, porcentaje y conversión— se compone en `decimal` y se
    convierte a `money` una sola vez con `$1.00 * (…)`; en el art. 14 undecies la base también se
    compone en `decimal`. Las dos salidas se acotan después en `$0`, porque ninguna deducción en cuota
    puede ser negativa (ADR 003 §4.1), y el divisor del prorrateo se blinda con `Integer.max of (…, 1)`
    (ADR 003 §4.4 y clase `zero_divisor` del ticket).
11. **Ninguna condición negativa (AGENTS.md §1.2).** El derecho de cada *scope* entra como `exception`
    positiva de la regla «sin los requisitos del precepto no hay deducción», y el porcentaje reforzado
    como excepción del porcentaje base; no hay dos supuestos que puedan concurrir sobre la misma salida
    y no hace falta ningún `not` para esquivar un `Conflict`.

## La `catala-metadata` congelada por el Planner

Es la de `docs/wave2_backlog/asturias.json`, ticket `W2-AS-14`, huella
`6e5cbc70d858334dad13afe93ad839651cd7586a3a970857fea3c17aad51d193`, reproducida aquí completa y sin
cambios. No se modifica sin pasar por el Planner (`AGENTS.md` §5.1 y §5.8); la recongelación que separa
la edad de la condición de familia numerosa o monoparental es la del ADR 007 §10.

```catala-metadata
declaration scope AsturiasCollectiveHousingDeduction:
  # Art. 14 decies.1: el 5 por ciento de las cantidades satisfechas en la adquisición o
  # rehabilitación de una vivienda que vaya a constituir la vivienda habitual en concejos en
  # riesgo de despoblamiento o en crisis demográfica, porcentaje que se eleva al 10 por
  # ciento cuando la adquisición o rehabilitación la lleve a cabo un contribuyente de hasta
  # 35 años o un miembro de familia numerosa o monoparental. Art. 14 decies.2: el 5 por
  # ciento para los contribuyentes de hasta 35 años que adquieran o rehabiliten fuera de
  # esos concejos, siempre que el valor de los inmuebles no exceda de 250.000 euros.
  # Art. 14 decies.4: la base máxima es de 10.000 euros. Art. 14 decies.5: base imponible no
  # superior a 35.000 euros en individual ni a 45.000 en conjunta y prorrateo de la base
  # máxima entre los contribuyentes con derecho por los mismos bienes.
  # El Manual práctico de Renta 2025 precisa que la condición de «hasta 35 años» se mantiene
  # durante el año en que el contribuyente cumple los 36: ese hecho entra en
  # `taxpayer_up_to_35_years`, que resuelve el llamador (ADR 007 §10).
  input amounts_paid content money
  input home_value content money
  input residence_in_depopulation_risk_council content boolean
  # Apartados 1 y 2: «contribuyente de hasta 35 años». Fuera de los concejos (apartado 2) es el
  # único que da derecho, al 5 %; dentro (apartado 1) eleva el porcentaje al 10 % (ADR 007 §10).
  input taxpayer_up_to_35_years content boolean
  # Apartados 1, 7 y 8: «miembro de familia numerosa o monoparental». Solo eleva el porcentaje al
  # 10 % dentro de los concejos; fuera de ellos no da derecho (ADR 007 §10).
  input large_or_single_parent_family_member content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal deduction_percentage content decimal
  internal maximum_deduction_base content decimal
  internal deduction_base content decimal
  internal sharing_share content decimal
  output collective_housing_deduction content money

declaration scope AsturiasElectricVehicleDeduction:
  # Art. 14 undecies.1: el 15 por ciento de las cantidades satisfechas en el período por la
  # adquisición de vehículos eléctricos nuevos o kilómetro cero «enchufables» y de pila de
  # combustible, en los ejercicios 2022, 2023, 2024, 2025 y 2026 según la redacción del
  # art. 39.21 de la Ley 5/2025, de 31 de diciembre (efectos 1-1-2026). Art. 14 undecies.2:
  # se prorratea entre los cónyuges en gananciales si el contrato no identifica al comprador.
  # Art. 14 undecies.3: base máxima de 50.000 euros, reducida en el importe de las ayudas
  # públicas percibidas para la adquisición. Art. 14 undecies.5: no se aplica a vehículos
  # afectos a actividades económicas, hecho que acredita el llamador.
  input vehicle_purchase_amount content money
  input public_aid_for_vehicle content money
  input acquisition_within_deduction_period content boolean
  internal maximum_deduction_base content decimal
  internal deduction_base content decimal
  output electric_vehicle_deduction content money
```

###### Artículo 14 decies. Deducción por adquisición o rehabilitación de vivienda habitual para determinados colectivos.

1\. Los contribuyentes que adquieran o rehabiliten una vivienda que vaya a constituir su vivienda habitual y que se ubique en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias, podrán aplicar una deducción del 5 por ciento de las cantidades satisfechas durante el ejercicio en concepto de adquisición o rehabilitación de la citada vivienda. El porcentaje de deducción será del 10 por ciento cuando la adquisición o rehabilitación se lleve a cabo por contribuyentes de hasta 35 años, así como por los miembros de familias numerosas o monoparentales.

2\. Los contribuyentes de hasta 35 años de edad que adquieran o rehabiliten inmuebles que vaya a constituir su vivienda habitual y que no se ubique en un concejo en riesgo de despoblamiento o en crisis demográfica, podrán aplicar una deducción del 5 por ciento de las cantidades satisfechas durante el ejercicio en concepto de adquisición o rehabilitación de la citada vivienda siempre y cuando el valor de los mismos no exceda de 250.000 euros.

3\. En el supuesto previsto en el apartado 1 el domicilio fiscal deberá mantenerse en el concejo en riesgo de despoblamiento o en crisis demográfica durante al menos tres años.

4\. La base máxima de esta deducción será de 10.000 euros y vendrá constituida por las cantidades invertidas durante el ejercicio en la adquisición o rehabilitación de la vivienda, incluyéndose los importes destinados a la amortización de préstamos hipotecarios.

5\. Para la aplicación de la presente deducción la base imponible del contribuyente no excederá de 35.000 euros en tributación individual ni de 45.000 euros en tributación conjunta. En el supuesto de que más de un contribuyente tenga derecho a la aplicación de la deducción por los mismos bienes para un mismo período impositivo, la base máxima de la deducción se prorrateará entre ellos por partes iguales, aplicándose el beneficio fiscal únicamente en la declaración de aquellos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

6\. En su caso, la acreditación documental de los gastos que generen derecho a deducción deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

7\. A los efectos de la presente deducción, se consideran miembros de familias numerosas a los contribuyentes que formen parte de una unidad familiar que, a fecha de devengo del impuesto, ostente el título de familia numerosa expedido por la autoridad competente en materia de servicios sociales.

8\. A los efectos de la presente deducción, se consideran miembros de familias monoparentales a las unidades familiares que cumplan los requisitos previstos en el artículo 12.

9\. **(Suprimido)**

- <small>Se modifican los apartados 1 a 3 y se suprime el 9 por el art. 39.14 y 15 de la Ley 5/2025, de 31 de diciembre. [Ref. BOE-A-2026-2888](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2888)</small>

- <small>Se modifica por el 39.2 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>

- <small>Se modifica por el art. 39.9 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

- <small>Se modifica por el art. 38.16 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

- <small>Se modifica el título y el apartado 1 por el art. 39.3 de la Ley 6/2021, de 30 de diciembre. [Ref. BOE-A-2022-863](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-863)</small>

- <small>Se añade por el art. 39.9 de la Ley 3/2020, de 30 de diciembre. [Ref. BOE-A-2021-905](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-905)</small>

El apartado 1 fija el 5 por ciento en los concejos en riesgo de despoblamiento o en crisis demográfica
y lo eleva al 10 por ciento para el colectivo del porcentaje reforzado; el apartado 2 fija el 5 por
ciento para los contribuyentes de hasta 35 años fuera de esos concejos con el límite de 250.000 euros
de valor del inmueble; el apartado 4, la base máxima de 10.000 euros; y el apartado 5, el límite de base
imponible de 35.000 euros en individual y 45.000 en conjunta y el prorrateo de la base máxima. Los
apartados 3 y 6 a 8 son hechos y acreditaciones del llamador (notas 3 a 6).

```catala
scope AsturiasCollectiveHousingDeduction:
  # Contrato de las entradas: lo que entrega el llamador y con qué cita.
  # -- amounts_paid: cantidades satisfechas durante el ejercicio por la adquisición o rehabilitación
  #    de la vivienda, con la amortización de préstamos hipotecarios incluida (art. 14 decies.1, 2 y 4).
  # -- home_value: valor de la vivienda adquirida o rehabilitada, que solo condiciona el supuesto del
  #    apartado 2 con el umbral de 250.000 euros (art. 14 decies.2).
  # -- residence_in_depopulation_risk_council: la vivienda se ubica en un concejo en riesgo de
  #    despoblamiento o en crisis demográfica del Decreto 83/2025, con el domicilio fiscal mantenido
  #    tres años (art. 14 decies.1 y 3; hecho acreditado, ADR 003 §4.2).
  # -- taxpayer_up_to_35_years: el contribuyente es «de hasta 35 años» en los apartados 1 y 2, con la
  #    precisión del Manual práctico de Renta 2025 de que la condición se mantiene durante el año en
  #    que se cumplen los 36 (art. 14 decies.1 y .2, ADR 007 §10).
  # -- large_or_single_parent_family_member: el contribuyente es miembro de una familia numerosa
  #    (apartado 7) o monoparental (apartado 8, por remisión al art. 12) a la fecha de devengo. Solo
  #    eleva el tipo al 10 por ciento dentro de los concejos; fuera de ellos no da derecho (art. 14
  #    decies.1 y .2, ADR 007 §10).
  # -- general_tax_base y -- savings_tax_base: bases imponibles general (art. 48 LIRPF) y del ahorro
  #    (art. 49 LIRPF), que el llamador entrega sin sumar (art. 14 decies.5).
  # -- filing_mode: modalidad de tributación resuelta por `Joint_filing` (W1-12) (art. 14 decies.5).
  # -- taxpayers_sharing_deduction: contribuyentes con derecho a la deducción por los mismos bienes
  #    para el mismo período impositivo; precondición entero >= 1 (art. 14 decies.5).

  # Art. 14 decies.5: «la base imponible del contribuyente no excederá de 35.000 euros en tributación
  # individual ni de 45.000 euros en tributación conjunta». «No excederá» es `<=` (ADR 003 §1.1): las
  # dos fronteras exactas dan derecho. Una base general negativa se conserva con su signo (arts. 48.a
  # y 50.3 LIRPF, ADR 003 §4.1): el límite se cumple igual y no se recorta.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $35,000.00
    else (general_tax_base + savings_tax_base) <= $45,000.00

  # Art. 14 decies.5: «la base máxima de la deducción se prorrateará entre ellos por partes iguales».
  # La parte se compone en `decimal` para no redondear dos veces. El número de contribuyentes con
  # derecho es una precondición (entero >= 1) y se acota al menos en 1 para que un valor fuera de
  # contrato no divida por cero (ADR 003 §4.4, clase `zero_divisor`); con el divisor ya acotado la
  # parte queda en `[0, 1]` (ADR 003 §3.e.2).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 14 decies.4 y .5: la base máxima de 10.000 euros «se prorrateará entre ellos por partes
  # iguales», de modo que la base máxima de cada contribuyente es su parte de esos 10.000 euros
  # (nota 4). La cadena se arrastra en `decimal` (ADR 003 §3.d.1).
  definition maximum_deduction_base equals 10000.0 * sharing_share

  # Art. 14 decies.1: «una deducción del 5 por ciento de las cantidades satisfechas durante el
  # ejercicio». Es el tipo del supuesto de los concejos con riesgo de despoblamiento sin el colectivo
  # del porcentaje reforzado y el del apartado 2.
  label base_deduction_percentage_art_14_decies_1
  definition deduction_percentage equals 5%

  # Art. 14 decies.1: «El porcentaje de deducción será del 10 por ciento cuando la adquisición o
  # rehabilitación se lleve a cabo por contribuyentes de hasta 35 años, así como por los miembros de
  # familias numerosas o monoparentales». Es una excepción positiva del tipo base, no una condición
  # negativa (AGENTS.md §1.2 y nota 1), y dentro de los concejos basta cualquiera de los dos hechos
  # (ADR 007 §10). Fuera de los concejos el tipo sigue siendo el 5 por ciento y lo que cambia es la
  # condición del derecho, que solo ampara a la edad (art. 14 decies.2).
  label enhanced_deduction_percentage_art_14_decies_1
  exception base_deduction_percentage_art_14_decies_1
  definition deduction_percentage
  under condition
    residence_in_depopulation_risk_council
    and (taxpayer_up_to_35_years or large_or_single_parent_family_member)
  consequence equals 10%

  # Art. 14 decies.4: la base es «las cantidades invertidas durante el ejercicio en la adquisición o
  # rehabilitación de la vivienda», acotadas en la base máxima de cada contribuyente. El suelo en 0,0
  # acota una cantidad satisfecha negativa, que es un dato fuera de dominio del llamador (ADR 003
  # §4.1), y el tope se aplica antes de multiplicar por el porcentaje, con un solo redondeo al final.
  definition deduction_base equals
    Decimal.max of 0.0,
      (Decimal.min of (decimal of amounts_paid), maximum_deduction_base)

  # Art. 14 decies.1, 2 y 5: sin la vivienda en un concejo del apartado 1, sin la edad del apartado 2
  # y el valor de la vivienda dentro de su umbral, o con la base imponible por encima de su límite, no
  # hay deducción.
  label no_right_to_collective_housing_deduction_art_14_decies
  definition collective_housing_deduction equals $0

  # Art. 14 decies.1, 2 y 5: el derecho es disyuntivo —el supuesto de los concejos del apartado 1, que
  # no mira el valor del inmueble, o el de fuera de los concejos del apartado 2, que solo alcanza a los
  # contribuyentes de hasta 35 años y con el valor de la vivienda sin exceder de 250.000 euros (ADR 007
  # §10)— y acumulativo con el límite de base imponible del apartado 5 (notas 2 y 5). La cadena se
  # compone en `decimal` con una sola conversión a `money` y el importe se acota en `$0`, porque
  # ninguna deducción en cuota puede ser negativa (ADR 003 §3.d.1 y §4.1).
  label collective_housing_deduction_art_14_decies
  exception no_right_to_collective_housing_deduction_art_14_decies
  definition collective_housing_deduction
  under condition
    (residence_in_depopulation_risk_council
     or (taxpayer_up_to_35_years and home_value <= $250,000.00))
    and income_limit_met
  consequence equals
    Money.max of $0, ($1.00 * (deduction_percentage * deduction_base))
```

###### Artículo 14 undecies. Deducción por adquisición de vehículos eléctricos.

1\. Los contribuyentes que adquieran vehículos eléctricos nuevos o kilómetro cero “enchufables” y de pila de combustible durante los ejercicios 2022, 2023, 2024, 2025 y 2026 tendrán derecho a aplicar una deducción del 15 por ciento de las cantidades satisfechas en el periodo impositivo por la adquisición de los citados vehículos.

2\. Para la aplicación de la presente deducción el contribuyente deberá disponer del correspondiente contrato de compraventa. En el supuesto de compraventa de vehículos en régimen de gananciales, salvo que en el contrato se identifique claramente al comprador, la deducción podrá prorratearse a partes iguales por ambos cónyuges aun cuando la factura se emita únicamente a nombre de uno de ellos.

3\. La base máxima de la deducción será de 50 000,00 euros; no obstante, a los efectos de la aplicación de la deducción, la base de la deducción se reducirá, en su caso, por el importe de las ayudas públicas percibidas por el contribuyente para la adquisición del vehículo. El beneficio fiscal resultará de aplicación al ejercicio en el que se incurra en el gasto.

4\. Únicamente darán derecho a la aplicación de la presente deducción los vehículos nuevos o kilómetro cero pertenecientes a las categorías descritas en el anexo I, Programa de incentivos 1: Adquisición de vehículos eléctricos "enchufables" y de pila combustible, del Real Decreto 266/2021, de 13 de abril, por el que se aprueba la concesión directa de ayudas a las comunidades autónomas y a las ciudades de Ceuta y Melilla para la ejecución de programas de incentivos ligados a la movilidad eléctrica (MOVES III) en el marco del Plan de Recuperación, Transformación y Resiliencia de la Economía Española.

5\. La presente deducción no resultará aplicable a vehículos afectados al desarrollo de actividades económicas por parte del adquirente.

- <small>Se modifica el apartado 1 por el art. 39.21 de la Ley 5/2025, de 31 de diciembre. [Ref. BOE-A-2026-2888](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2888)</small>

- <small>Se modifica el apartado 1 por el 39.3 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>

- <small>Se modifica por el art. 39.20 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

- <small>Se añade por el art. 39.4 de la Ley 6/2021, de 30 de diciembre. [Ref. BOE-A-2022-863](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-863)</small>

El apartado 1 fija el 15 por ciento y los ejercicios 2022 a 2026; el apartado 2 el contrato de
compraventa y el reparto potestativo entre cónyuges en gananciales; el apartado 3 la base máxima de
50.000 euros y la reducción por las ayudas públicas percibidas; el apartado 4 las categorías del anexo I
del Real Decreto 266/2021; y el apartado 5 la exclusión de los vehículos afectos a actividades
económicas (notas 7 y 9).

```catala
scope AsturiasElectricVehicleDeduction:
  # Contrato de las entradas: lo que entrega el llamador y con qué cita.
  # -- vehicle_purchase_amount: cantidades satisfechas en el período impositivo por la adquisición del
  #    vehículo eléctrico nuevo o kilómetro cero «enchufable» o de pila de combustible (art. 14
  #    undecies.1, con los ejercicios 2022 a 2026 de la redacción del art. 39.21 de la Ley 5/2025).
  #    Son las cantidades del vehículo completo: en el supuesto de gananciales del apartado 2 el
  #    llamador NO las reparte entre cónyuges antes de entregarlas, porque el tope de 50.000 euros del
  #    apartado 3 se aplica una sola vez sobre la base entera (nota 8).
  # -- public_aid_for_vehicle: ayudas públicas percibidas para la adquisición del vehículo, que
  #    reducen la base (art. 14 undecies.3), también sin repartir entre cónyuges (nota 8).
  # -- acquisition_within_deduction_period: el gasto se incurre en un ejercicio de los comprendidos en
  #    el apartado 1 y el vehículo no está afecto a actividades económicas (apartado 5); hechos
  #    acreditados del llamador (ADR 003 §4.2).

  # Art. 14 undecies.3: «La base máxima de la deducción será de 50 000,00 euros». Es una cota de la
  # base, no de la deducción, y se arrastra en `decimal` (ADR 003 §3.d.1).
  definition maximum_deduction_base equals 50000.0

  # Art. 14 undecies.3: «la base de la deducción se reducirá, en su caso, por el importe de las ayudas
  # públicas percibidas por el contribuyente para la adquisición del vehículo». El orden es el del
  # texto —reducir y después acotar la base en los 50.000 euros—, y el suelo en 0,0 recoge una ayuda
  # superior a las cantidades satisfechas y una cantidad negativa fuera de dominio (ADR 003 §4.1).
  definition deduction_base equals
    Decimal.min of
      (Decimal.max of 0.0,
         (decimal of vehicle_purchase_amount - decimal of public_aid_for_vehicle)),
      maximum_deduction_base

  # Art. 14 undecies.1, 3 y 5: sin adquisición en un ejercicio del período del apartado 1 —o con el
  # vehículo afecto a una actividad económica, que el llamador acredita— no hay deducción.
  label no_right_to_electric_vehicle_deduction_art_14_undecies
  definition electric_vehicle_deduction equals $0

  # Art. 14 undecies.1: «una deducción del 15 por ciento de las cantidades satisfechas en el periodo
  # impositivo por la adquisición de los citados vehículos», sobre la base acotada del apartado 3. La
  # conversión a `money` es única y el importe se acota en `$0`, porque ninguna deducción en cuota
  # puede ser negativa (ADR 003 §3.d.1 y §4.1). El prorrateo potestativo del apartado 2 se aplica
  # sobre esta deducción ya acotada y la divide por mitades fuera del *scope* (nota 8): el llamador
  # llama una sola vez, con las cantidades y las ayudas del vehículo completo, y reparte la salida si
  # el matrimonio ejercita el reparto; nunca se reparten las cantidades antes de acotar la base.
  label electric_vehicle_deduction_art_14_undecies
  exception no_right_to_electric_vehicle_deduction_art_14_undecies
  definition electric_vehicle_deduction
  under condition acquisition_within_deduction_period
  consequence equals
    Money.max of $0, ($1.00 * (15% * deduction_base))
```

