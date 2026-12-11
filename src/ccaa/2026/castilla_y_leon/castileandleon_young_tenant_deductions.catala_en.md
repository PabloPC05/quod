> Module CastileAndLeon_young_tenant_deductions
> Using Fiscal_types

# W2-CL-10 — Deducción por el arrendamiento de la vivienda habitual por jóvenes, con el límite conjunto del medio rural

La deducción del arrendatario joven de Castilla y León: el 20 % de las cantidades satisfechas por el
alquiler de la vivienda habitual con un límite de 459 euros del art. 7.4 y el 25 % con un límite de
612 euros cuando la vivienda está en el medio rural del art. 7.5, con el tope del párrafo segundo de
ese mismo apartado —la diferencia entre las rentas satisfechas y las ayudas públicas percibidas por
ese concepto— y el límite de renta del art. 10.1. El `scope` publica el importe que corresponde a la
declaración del contribuyente; la aplicación a la cuota líquida autonómica y la suma con el resto de
deducciones de la comunidad son del ticket de cierre.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(norma `CCAA_CASTILLA_Y_LEON` del `sources/MANIFEST.json`, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), líneas 354 a 356 para el art. 7.4, 358 a 362 para el
art. 7.5 y 474 para el límite de renta del art. 10.1. Ninguno de los tres bloques lleva nota
`<small>` de consolidación dentro de su ámbito, así que no hay nota que excluir (`sources/README.md`),
y el fichero fijado no contiene redacción con efectos 1 de enero de 2027 para estos preceptos.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **La deducción está sujeta al límite de renta del art. 10.1.** «Las deducciones reguladas en este
   capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y
   artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total,
   menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o
   31.500 euros en el caso de tributación conjunta.» El art. 7 exceptúa sus apartados 2 y 3, no los
   apartados 4 y 5, así que el límite se aplica a esta deducción; con la suma de las dos bases
   imponibles menos el mínimo estatal por encima del umbral no hay deducción.
2. **El umbral de población del art. 7.5 tiene dos escalones alternativos.** «… que no exceda de
   10.000 habitantes, con carácter general, o de 3.000 habitantes, si dista menos de 30 kilómetros de
   la capital de la provincia»: la vivienda está en el medio rural si el municipio o entidad local
   menor dista menos de 30 kilómetros de la capital de la provincia y no excede de 3.000 habitantes, o
   si, distando 30 kilómetros o más, no excede de 10.000. La lectura puramente disyuntiva —«no excede
   de 10.000» siempre y la rama de 3.000 como alternativa subsumida— dejaría sin efecto tanto el
   umbral de 3.000 habitantes como el de 30 kilómetros, y su resultado no cambiaría nunca con ellos;
   el Planner declara los tres como fronteras propias del ticket (duda 1 del cierre).
3. **«No exceda» es `<=` y «dista menos de 30 kilómetros» es `< 30` (ADR 003 §1.1).** El valor exacto
   de los umbrales de población y de distancia da derecho a la cuantía del medio rural, y el kilómetro
   o el habitante de más lo retiran; el perímetro del umbral se prueba en sus tres puntos.
4. **«Menores de 36 años» es `completed_age < 36` a la fecha de devengo.** La edad se computa en años
   cumplidos con `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF, ADR 001 y ADR 003 §1.3, que fija la
   fila de los umbrales de edad): el contribuyente que cumple 36 años el día del devengo ya no tiene
   derecho y el que los cumple al día siguiente sí.
5. **Un solo redondeo por contrato (ADR 003 §3.c.1 y §3.d.1).** El porcentaje se aplica sobre las
   cantidades satisfechas y el tope del apartado se pone después, todo en `decimal`, y la conversión a
   `money` es única por contrato: no hay dos productos ni dos divisiones encadenados sobre `money`. El
   suelo en `0.0` cubre una cantidad satisfecha negativa, dato fuera de dominio del llamador que no
   puede producir una deducción negativa (ADR 003 §4.1), y el suelo en `$0` cierra la salida.
6. **El tope conjunto de 612 euros es de la suma de los contratos.** El Manual de Renta 2025 fija el
   límite máximo conjunto de 612 euros cuando el contribuyente tiene derecho a la deducción por más de
   una vivienda (spec congelada). Se aplica siempre a la suma porque con un único contrato es inerte:
   el tope de cada contrato es 459 o 612 euros, de modo que la suma de un solo contrato nunca lo
   supera (duda 2 del cierre).
7. **El párrafo segundo del art. 7.5 acota el resultado, no el porcentaje.** «El importe deducible por
   el contribuyente por aplicación de los apartados 4 y 5 anteriores no podrá superar la diferencia
   entre las cantidades efectivamente satisfechas por el mismo en concepto de renta de alquiler y el
   importe del total de las ayudas que perciba de cualquier administración o ente público por dicho
   concepto»: es un mínimo entre la deducción ya calculada y `rentas − ayudas`, con suelo en `$0`
   para el caso de que las ayudas superen la renta.
8. **La entrada es una lista de contratos porque cada vivienda lleva sus propios datos de municipio.**
   La deducción se practica por el titular o titulares del contrato de arrendamiento (Manual de Renta
   2025) y el art. 7.5 mira el municipio de cada vivienda, así que el porcentaje y el tope se aplican
   contrato a contrato y la suma se acota después con el tope conjunto (nota 6). Las ayudas del
   párrafo segundo se restan por el total percibido por el concepto de alquiler de esas viviendas.
9. **El concepto de vivienda habitual (art. 10.2.e), la titularidad del contrato y la residencia en
   Castilla y León son hechos que acredita el llamador.** La ley remite el concepto a la normativa
   estatal y la spec congelada no recibe ningún dato para él (ADR 003 §4.2).

## `catala-metadata` congelada por el Planner

Spec del ticket `W2-CL-10` de `docs/wave2_backlog/castilla_y_leon.json`, pegada completa y sin
cambios (huella `161ccc8f86d7491c651ae5836099931d276192f3cc836dc46a18747663288c4c`).

```catala-metadata
declaration structure CastileAndLeonRentContract:
  # Arts. 7.4 y 7.5: cantidades satisfechas en el período impositivo en concepto de alquiler
  # de la vivienda habitual. La deducción se practica por el titular o titulares del contrato
  # de arrendamiento (Manual de Renta 2025), así que entra lo que ha satisfecho cada titular.
  data rent_amount_paid content money
  # Art. 7.5: población del municipio o entidad local menor de la vivienda (10.000 habitantes
  # con carácter general, o 3.000 si dista menos de 30 kilómetros de la capital de la
  # provincia).
  data municipality_population content integer
  data distance_to_provincial_capital_km content integer
  # Arts. 7.4 y 7.5, párrafo segundo: ayudas percibidas de cualquier administración o ente
  # público por el concepto de alquiler de esa vivienda.
  data public_housing_aid_received content money

declaration scope CastileAndLeonYoungTenantDeduction:
  # Art. 7.4: 20 % de las cantidades satisfechas con un límite de 459 euros. Art. 7.5: 25 % con
  # un límite de 612 euros cuando la vivienda está en el medio rural. El Manual de Renta 2025
  # fija el límite máximo conjunto de 612 euros cuando el contribuyente tiene derecho a la
  # deducción por más de una vivienda.
  input rent_contracts content list of CastileAndLeonRentContract
  # Arts. 7.4 y 61.3.ª LIRPF: menos de 36 años a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 10.1: límite de renta de la base imponible total menos el mínimo personal y familiar.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal income_limit_met content boolean
  internal contract_amounts content list of money
  internal total_rent_amount_paid content money
  internal total_public_housing_aid content money
  internal joint_maximum_deduction content money
  internal rents_net_of_aids_limit content money
  output young_tenant_deduction content money
```

## `CastileAndLeonYoungTenantDeduction` — artículos 7.4 y 7.5

```catala
scope CastileAndLeonYoungTenantDeduction:
  # Arts. 7.4 y 61.3.ª LIRPF: la edad son los años cumplidos a la fecha de devengo, y «menores de
  # 36 años» es `completed_age < 36` (nota 4): quien los cumple el día del devengo queda fuera.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 10.1: «no serán de aplicación a los contribuyentes cuya base imponible total [la suma de la
  # base imponible general y de la del ahorro], menos el mínimo personal y familiar, supere la cuantía
  # de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta». Los
  # apartados 4 y 5 del art. 7 no figuran entre las excepciones del precepto, así que el límite se
  # aplica (nota 1). «Supere» es la causa de exclusión, de modo que el umbral exacto conserva el
  # derecho (`<=`, ADR 003 §1.1) y una base imponible negativa se conserva con su signo (arts. 48.a y
  # 50.3 LIRPF, ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base - state_personal_and_family_allowance) <= $18,900.00
    else (general_tax_base + savings_tax_base - state_personal_and_family_allowance) <= $31,500.00

  # Arts. 7.4 y 7.5: importe de cada contrato. El porcentaje —el 20 % general del art. 7.4 o el 25 %
  # del medio rural del art. 7.5— y su tope —459 o 612 euros— dependen del municipio de esa vivienda
  # (notas 2, 3 y 8). La cadena se compone en `decimal` y se convierte a `money` una sola vez por
  # contrato (nota 5); el suelo en `0.0` cubre una cantidad satisfecha negativa del llamador.
  definition contract_amounts equals
    map each contract among rent_contracts to
      let rural_contract equals
        if contract.distance_to_provincial_capital_km < 30
        then contract.municipality_population <= 3000
        else contract.municipality_population <= 10000 in
      let applicable_rate equals (if rural_contract then 25% else 20%) in
      let applicable_cap equals (if rural_contract then 612.0 else 459.0) in
      $1.00 * (Decimal.max of (0.0,
        (Decimal.min of ((decimal of contract.rent_amount_paid) * applicable_rate,
                         applicable_cap))))

  # Art. 7.5, párrafo segundo: «las cantidades efectivamente satisfechas por el mismo en concepto de
  # renta de alquiler». La suma de importes ya expresados en céntimos es exacta y no añade redondeo
  # (ADR 003 §3.b).
  definition total_rent_amount_paid equals
    Money.sum of (map each contract among rent_contracts to contract.rent_amount_paid)

  # Art. 7.5, párrafo segundo: «el importe del total de las ayudas que perciba de cualquier
  # administración o ente público por dicho concepto», sumadas las de todas las viviendas.
  definition total_public_housing_aid equals
    Money.sum of (map each contract among rent_contracts to contract.public_housing_aid_received)

  # Arts. 7.4, 7.5 y nota 6: la suma de los importes de todos los contratos, acotada por el límite
  # máximo conjunto de 612 euros que fija el Manual de Renta 2025 cuando el contribuyente tiene
  # derecho a la deducción por más de una vivienda. Con un único contrato el tope es inerte, porque
  # el de cada contrato ya es 459 o 612 euros.
  definition joint_maximum_deduction equals
    Money.min of $612.00, (Money.sum of contract_amounts)

  # Art. 7.5, párrafo segundo, y nota 7: el importe deducible «no podrá superar la diferencia entre
  # las cantidades efectivamente satisfechas … en concepto de renta de alquiler y el importe del total
  # de las ayudas». Con ayudas superiores a la renta la diferencia sería negativa y la deducción no
  # puede serlo, así que se acota en `$0` (ADR 003 §4.1).
  definition rents_net_of_aids_limit equals
    Money.max of $0, (total_rent_amount_paid - total_public_housing_aid)

  # Arts. 7.4 y 7.5: sin menos de 36 años a la fecha de devengo (art. 7.4 y art. 61.3.ª LIRPF) o con
  # la base imponible total menos el mínimo por encima del umbral del art. 10.1 no hay deducción. Los
  # dos requisitos son conjuntos, no alternativos, así que no hay `Conflict` que resolver ni condición
  # negativa que escribir (AGENTS.md §1.2 y ADR 003 §4.3).
  label no_right_to_young_tenant_deduction_art_7_4
  definition young_tenant_deduction equals $0

  # Arts. 7.4 y 7.5 con los requisitos cumplidos: el importe de los contratos acotado por el tope
  # conjunto del Manual (nota 6) y por la diferencia entre rentas y ayudas del párrafo segundo del
  # art. 7.5 (nota 7), con suelo en `$0`. Los dos acotados se aplican con `Money.min` y ninguna
  # operación nueva sobre `money` añade redondeo (nota 5).
  label young_tenant_deduction_art_7_4_and_7_5
  exception no_right_to_young_tenant_deduction_art_7_4
  definition young_tenant_deduction
  under condition (taxpayer_age < 36) and income_limit_met
  consequence equals
    Money.max of $0, (Money.min of joint_maximum_deduction, rents_net_of_aids_limit)
```

### Artículo 7 del Texto Refundido de las disposiciones legales de la Comunidad de Castilla y León en materia de tributos propios y cedidos, aprobado por Decreto Legislativo 1/2013, de 27 de diciembre — apartados 4 y 5

###### Artículo 7. Deducciones en materia de vivienda.

4\. Por el arrendamiento de la vivienda habitual por jóvenes.

Los contribuyentes menores de 36 años que durante el período impositivo satisfagan cantidades en concepto de alquiler de su vivienda habitual situada en Castilla y León podrán deducirse el 20 % de las cantidades satisfechas con un límite de 459 euros, con carácter general.

5\. Por el arrendamiento de la vivienda habitual por jóvenes en el medio rural.

El porcentaje establecido en el apartado anterior será el 25 % con un límite de 612 euros cuando la vivienda habitual se encuentre situada en un municipio o en una entidad local menor de la Comunidad de Castilla y León que no exceda de 10.000 habitantes, con carácter general, o de 3.000 habitantes, si dista menos de 30 kilómetros de la capital de la provincia.

El importe deducible por el contribuyente por aplicación de los apartados 4 y 5 anteriores no podrá superar la diferencia entre las cantidades efectivamente satisfechas por el mismo en concepto de renta de alquiler y el importe del total de las ayudas que perciba de cualquier administración o ente público por dicho concepto.

### Artículo 10 del mismo Texto Refundido — apartado 1

###### Artículo 10. Normas comunes en la aplicación de las deducciones.

1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.
