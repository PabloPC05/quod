> Module CastileLaMancha_rent_deductions
> Using Fiscal_types

# W2-CM-06 — Deducciones por arrendamiento de vivienda habitual de menores de 36 años y vinculado a dación en pago (arts. 9 y 9 bis)

Las dos deducciones de la cuota íntegra autonómica manchega que recaen sobre el arrendamiento de la
vivienda habitual: la del art. 9, para el arrendatario que aún no ha cumplido los 36 años el día del
devengo, con un porcentaje reforzado cuando el domicilio está en un municipio pequeño o mal
comunicado; y la del art. 9 bis, para el arrendatario de la vivienda que se adjudicó al acreedor en
pago de la deuda hipotecaria y que después ha vuelto a arrendarla. Las dos comparten la misma base
—las cantidades satisfechas por el arrendamiento—, el mismo límite de renta de la letra b) de sus
apartados 1 y 3, y el mismo tope de 500 euros, pero solo la del art. 9 bis lleva la cláusula de
prorrateo por días y entre declarantes de su apartado 3.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`
(norma `CCAA_CASTILLA_LA_MANCHA` del `sources/MANIFEST.json`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`, SHA-256
`25674bfac9773300a367513a35a981806e18c6706d79a177c96c65aa501d0568`), líneas 291 a 318 y 321 a 338.
Las notas `<small>` de consolidación se transcriben literalmente como notas y no como prosa del
módulo (`sources/README.md`): la de la Ley 1/2026, de 26 de marzo, describe una reforma cuyo ámbito temporal
arranca en el período impositivo iniciado el 1 de enero de 2025, de modo que la redacción transcrita
es la vigente en 2026 y no hay ninguna redacción con efectos 1 de enero de 2027 que excluir
(`AGENTS.md` §5.10).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **El art. 9.2 no es una deducción distinta de la del art. 9.1: es el mismo beneficio con un tramo
   reforzado.** El apartado 2 empieza con «La anterior deducción podrá llegar hasta el 20 por ciento
   … con un máximo de 612 euros», así que los dos porcentajes y los dos topes se eligen con la misma
   condición y el módulo los publica como `deduction_coefficient` y `maximum_deduction` en vez de
   duplicar la salida. Un contribuyente que no está en ninguno de los dos supuestos del apartado 2
   cobra el 15 por 100 con tope de 500 euros, no cero.
2. **Los dos supuestos del art. 9.2 se leen con las desigualdades del texto (ADR 003 §1.1).** «Hasta
   2.500 habitantes» es `<=`; «población superior a 2.500 habitantes y hasta 10.000» es `> 2500` y
   `<= 10000`; «a una distancia mayor de 30 kilómetros» es `> 30`; y «un municipio con población
   superior a 50.000 habitantes» es `> 50000`. El límite de cada tramo pertenece al tramo inferior,
   esto es, 2.500 y 10.000 habitantes sí dan derecho al porcentaje reforzado y 50.000 habitantes no
   identifican por sí solos al municipio de referencia.
3. **La población y la distancia son hechos del llamador.** El párrafo final del art. 9.2 manda tomar
   el padrón municipal en vigor a 1 de enero del año de devengo, y la distancia al municipio grande y
   la población de ese municipio no se derivan de ningún dato fijado en `sources/`: entran ya
   resueltas como `municipality_population`, `distance_to_large_municipality_km` y
   `nearest_large_municipality_population` (ADR 003 §4.2). La población del municipio de referencia
   se comprueba igualmente contra los 50.000 habitantes porque la letra b) define ese municipio por
   su población, no solo por estar cerca.
4. **El art. 9 no se prorratea.** Ni el apartado 1 ni el 2 traen la cláusula de días ni la de
   declarantes que sí tiene el art. 9 bis.3, y por eso el primer `scope` no recibe ni
   `lease_days_in_period` ni `taxpayers_sharing_deduction`: se modela lo que el texto escribe, no lo
   que parecería simétrico.
5. **«Menor de treinta y seis años a la fecha del devengo» es `taxpayer_age < 36`.** La edad la
   calcula el llamador con `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF, ADR 002 y ADR 003 §1.3):
   35 años cumplidos dan derecho y 36 lo retiran.
6. **El NIF del arrendador de la letra c) de los dos preceptos no entra como dato.** Es un requisito
   de consignación en la autoliquidación que el llamador acredita antes de invocar el `scope`; la
   `catala-metadata` congelada no le da entrada y el módulo no lo enmascara con un booleano inventado
   (ADR 003 §4.2).
7. **La vinculación a la dación en pago del art. 9 bis.1.a) entra como hecho acreditado**
   (`debt_relief_adjudication`): la operación de adjudicación en pago de la totalidad de la deuda
   hipotecaria y el arrendamiento posterior son actos que el llamador conoce y el precepto no
   cuantifica.
8. **Un solo redondeo por deducción (ADR 003 §3.d.1).** El porcentaje se aplica una vez sobre la base
   y el tope se pone con `Money.min` sobre el producto ya expresado en euros; el prorrateo del art.
   9 bis.3 se compone en `decimal` (días ÷ días del período × 1 ÷ declarantes) y se aplica al tope en
   un único producto sobre `money`, de modo que nunca hay dos productos encadenados sobre `money`. La
   fracción de cada prorrateo se acota en `[0, 1]` (ADR 003 §3.e.2) y los divisores se protegen con
   `Integer.max of (…, 1)`.
9. **Toda deducción se acota en `$0`** (ADR 003 §4.1, regla de las deducciones en cuota): una
   cantidad satisfecha negativa es un dato fuera de dominio del llamador y no puede producir una
   deducción negativa. Una base imponible general negativa, en cambio, es el supuesto legal de los
   arts. 48.a y 50.3 LIRPF y se conserva con su signo en la suma que compara el límite de renta.

## `catala-metadata` congelada por el Planner

```catala-metadata
declaration scope CastileLaManchaYoungTenantRentDeduction:
  # Art. 9.1: el 15 por 100 de las cantidades satisfechas por el arrendamiento de la vivienda
  # habitual en Castilla-La Mancha, con un máximo de 500 euros.
  input rent_deduction_base content money
  # Art. 9.3.a) y ADR 002: «menor de treinta y seis años a la fecha del devengo del impuesto»;
  # el llamador calcula la edad con `Fiscal_types.CompletedAge` (art. 61.3.ª LIRPF).
  input taxpayer_age content integer
  # Art. 9.2: el porcentaje sube al 20 por 100 con un máximo de 612 euros cuando el domicilio
  # habitual está en un municipio de hasta 2.500 habitantes, o en uno de más de 2.500 y hasta
  # 10.000 habitantes que esté a más de 30 kilómetros de un municipio de más de 50.000.
  input municipality_population content integer
  input distance_to_large_municipality_km content integer
  input nearest_large_municipality_population content integer
  # Art. 9.3.b): la suma de la base imponible general y la del ahorro menos el mínimo por
  # descendientes no debe superar 12.500 euros en individual o 25.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_after_descendants_allowance content money
  internal income_limit_met content boolean
  internal age_requirement_met content boolean
  internal rural_municipality_requirement_met content boolean
  internal maximum_deduction content money
  internal deduction_coefficient content decimal
  output young_tenant_rent_deduction content money

declaration scope CastileLaManchaDebtReliefTenantRentDeduction:
  # Art. 9 bis.1: el 15 por 100 de las cantidades satisfechas por el arrendamiento de la
  # vivienda habitual situada en Castilla-La Mancha, con un máximo de 500 euros, cuando el
  # contrato está vinculado a la adjudicación de la vivienda en pago de la deuda hipotecaria.
  input rent_deduction_base content money
  input debt_relief_adjudication content boolean
  # Art. 9 bis.3: el límite se prorratea por el número de días en los que permanezca vigente el
  # arrendamiento dentro del período impositivo.
  input lease_days_in_period content integer
  input period_days content integer
  # Art. 9 bis.3: y, cuando dos o más contribuyentes declarantes tengan derecho por una misma
  # vivienda, el límite se prorratea entre ellos a partes iguales.
  input taxpayers_sharing_deduction content integer
  # Art. 9 bis.1.b): la suma de la base imponible general y la del ahorro menos el mínimo por
  # descendientes no debe superar 12.500 euros en individual o 25.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_after_descendants_allowance content money
  internal income_limit_met content boolean
  internal day_share content decimal
  internal sharing_share content decimal
  internal prorated_limit content money
  internal deduction_coefficient content decimal
  output debt_relief_rent_deduction content money
```

## `CastileLaManchaYoungTenantRentDeduction` — artículo 9

```catala
scope CastileLaManchaYoungTenantRentDeduction:
  # Art. 9.3.b): «la suma de la base imponible general y la del ahorro del contribuyente menos el
  # mínimo por descendientes». Las tres magnitudes llegan del llamador (bases de los arts. 48 y 49
  # LIRPF y mínimo del art. 58) y la resta no se acota: una base general negativa se conserva con su
  # signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1) y baja la suma en lugar de recortarse en cero.
  definition income_after_descendants_allowance equals
    general_tax_base + savings_tax_base - descendants_allowance

  # Art. 9.3.b): «no supere la cuantía de 12.500 euros en tributación individual y 25.000 euros en
  # tributación conjunta». «No supere» es `<=` (ADR 003 §1.1): 12.500,00 y 25.000,00 euros exactos
  # dan derecho a la deducción y el céntimo de más lo retira.
  definition income_limit_met equals
    if filing_mode = Individual
    then income_after_descendants_allowance <= $12,500.00
    else income_after_descendants_allowance <= $25,000.00

  # Art. 9.3.a): «Que el contribuyente sea menor de treinta y seis años a la fecha del devengo del
  # impuesto». Sobre la edad cumplida que entrega el llamador (ADR 002), 35 años dan derecho y 36 lo
  # retiran.
  definition age_requirement_met equals taxpayer_age < 36

  # Art. 9.2.a) y b): municipio «de hasta 2.500 habitantes», o «con población superior a 2.500
  # habitantes y hasta 10.000 habitantes, que se encuentre a una distancia mayor de 30 kilómetros de
  # un municipio con población superior a 50.000 habitantes». Las cuatro desigualdades son las del
  # texto (ADR 003 §1.1) y la población es la del padrón a 1 de enero del año de devengo que entrega
  # el llamador (art. 9.2, párrafo final).
  definition rural_municipality_requirement_met equals
    municipality_population <= 2500
    or (municipality_population > 2500
        and municipality_population <= 10000
        and distance_to_large_municipality_km > 30
        and nearest_large_municipality_population > 50000)

  # Art. 9.1 y 9.2: el 15 por 100 del apartado 1 se eleva «hasta el 20 por ciento» en los dos
  # supuestos del apartado 2; fuera de ellos la deducción del apartado 1 sigue siendo aplicable.
  definition deduction_coefficient equals
    if rural_municipality_requirement_met then 20% else 15%

  # Art. 9.1 y 9.2: «con un máximo de 500 euros» y «con un máximo de 612 euros» en el tramo
  # reforzado. Es una cota del importe deducible, no de la base.
  definition maximum_deduction equals
    if rural_municipality_requirement_met then $612.00 else $500.00

  # Art. 9.3: con la edad o el límite de renta incumplidos no hay deducción. La letra c) —consignar
  # el NIF del arrendador— es un requisito de la autoliquidación que el llamador acredita antes de
  # invocar el scope (nota 6).
  label no_right_to_young_tenant_rent_deduction_art_9
  definition young_tenant_rent_deduction equals $0

  # Art. 9.1 y 9.2 con los requisitos del apartado 3 cumplidos: un solo producto sobre la base y el
  # tope puesto con `Money.min` sobre el importe ya en euros, de modo que hay un único redondeo
  # (ADR 003 §3.d.1). El suelo en `$0` cubre una cantidad satisfecha negativa, dato fuera de dominio
  # del llamador que no puede producir una deducción negativa (ADR 003 §4.1).
  label young_tenant_rent_deduction_art_9
  exception no_right_to_young_tenant_rent_deduction_art_9
  definition young_tenant_rent_deduction
  under condition age_requirement_met and income_limit_met
  consequence equals
    Money.max of $0,
      (Money.min of (rent_deduction_base * deduction_coefficient), maximum_deduction)
```

### Artículo 9 de la Ley 8/2013, de 21 de noviembre

###### Artículo 9. Deducción por arrendamiento de vivienda habitual por menores de 36 años.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica el 15 por ciento de las cantidades satisfechas por el arrendamiento de la vivienda que constituya o vaya a constituir su residencia habitual en Castilla-La Mancha durante el período impositivo, con un máximo de 500 euros.

2\. La anterior deducción podrá llegar hasta el 20 por ciento de las cantidades satisfechas por el arrendamiento de la vivienda que constituya o vaya a constituir su residencia habitual durante el período impositivo, con un máximo de 612 euros, en los siguientes supuestos:

a) Cuando el contribuyente tenga su domicilio habitual en un municipio de Castilla-La Mancha de hasta 2.500 habitantes.

b) Cuando el contribuyente tenga su domicilio habitual en un municipio de Castilla-La Mancha con población superior a 2.500 habitantes y hasta 10.000 habitantes, que se encuentre a una distancia mayor de 30 kilómetros de un municipio con población superior a 50.000 habitantes.

A estos efectos, para determinar el número de habitantes de cada municipio se tomará el establecido en el padrón municipal de habitantes en vigor a 1 de enero del año de devengo del impuesto.

3\. Para la aplicación de la deducción será necesario que se cumplan los siguientes requisitos:

a) Que el contribuyente sea menor de treinta y seis años a la fecha del devengo del impuesto.

b) Que la suma de la base imponible general y la del ahorro del contribuyente menos el mínimo por descendientes no supere la cuantía de 12.500 euros en tributación individual y 25.000 euros en tributación conjunta.

c) Que en la autoliquidación del Impuesto sobre la Renta de las Personas Físicas se consigne el número de identificación fiscal del arrendador de la vivienda.

4\. El concepto de vivienda habitual será el fijado por la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas vigente a la fecha de devengo del impuesto.

Notas del texto consolidado sobre este artículo (se reproducen literalmente; el ámbito temporal de la reforma del apartado 1 arranca en el período impositivo iniciado el 1 de enero de 2025, de modo que la redacción transcrita es la vigente en 2026):

- <small>Se modifica el apartado 1 por el art. 18.1 de la Ley 1/2026, de 26 de marzo. [Ref. BOE-A-2026-23387](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-23387)</small>
- <small>Téngase en cuenta que las deducciones fiscales sobre el Impuesto sobre la Renta de las Personas Físicas se aplicarán a hechos imponibles producidos a partir del periodo impositivo iniciado el 1 de enero de 2025, según establece la disposición final 6 de la citada Ley.</small>
- <small>Se modifica el apartado 3 por el art. 2.3 de la Ley 1/2022, de 14 de enero. [Ref. BOE-A-2022-4919#a2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-4919)</small>

## `CastileLaManchaDebtReliefTenantRentDeduction` — artículo 9 bis

```catala
scope CastileLaManchaDebtReliefTenantRentDeduction:
  # Art. 9 bis.1.b): «la suma de la base imponible general y de la base imponible del ahorro del
  # contribuyente menos el mínimo por descendientes». La resta no se acota: una base general negativa
  # se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1).
  definition income_after_descendants_allowance equals
    general_tax_base + savings_tax_base - descendants_allowance

  # Art. 9 bis.1.b): «no supere la cuantía de 12.500 euros en tributación individual o de 25.000
  # euros en tributación conjunta». «No supere» es `<=` (ADR 003 §1.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then income_after_descendants_allowance <= $12,500.00
    else income_after_descendants_allowance <= $25,000.00

  # Art. 9 bis.1: el 15 por 100 de las cantidades satisfechas.
  definition deduction_coefficient equals 15%

  # Art. 9 bis.3: «se prorrateará por el número de días en los que permanezca vigente el
  # arrendamiento dentro del periodo impositivo». La fracción se acota en `[0, 1]` (ADR 003 §3.e.2)
  # y el divisor se protege con `Integer.max of (…, 1)`: un período de cero días no divide.
  definition day_share equals
    Decimal.min of 1.0,
      (Decimal.max of 0.0,
        ((decimal of lease_days_in_period)
         / (decimal of (Integer.max of (period_days, 1)))))

  # Art. 9 bis.3: «cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la
  # aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos a
  # partes iguales». El llamador cuenta solo a quien puede aplicar la deducción; cero declarantes se
  # trata como uno para no dividir por cero (ADR 003 §3.e.4).
  definition sharing_share equals
    Decimal.min of 1.0,
      (Decimal.max of 0.0,
        (1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))

  # Art. 9 bis.1 y 9 bis.3: el tope de 500 euros minorado por el prorrateo de días y por el reparto
  # entre declarantes. Los dos cocientes se componen en `decimal` y el producto sobre `money` es
  # único (ADR 003 §3.d.1), de modo que el límite se redondea una sola vez.
  definition prorated_limit equals
    $500.00 * (day_share * sharing_share)

  # Art. 9 bis.1: sin la vinculación a la operación de dación en pago de la letra a) o con el límite
  # de renta superado no hay deducción. La letra c) —consignar el NIF del arrendador— es un requisito
  # de la autoliquidación que el llamador acredita antes de invocar el scope (nota 6).
  label no_right_to_debt_relief_rent_deduction_art_9_bis
  definition debt_relief_rent_deduction equals $0

  # Art. 9 bis.1 con los tres requisitos de su apartado 1 cumplidos: el 15 por 100 sobre la base se
  # acota con el límite prorrateado del apartado 3, un solo producto sobre `money` por cada lado
  # (ADR 003 §3.d.1), y el suelo en `$0` cubre una cantidad satisfecha negativa (ADR 003 §4.1).
  label debt_relief_rent_deduction_art_9_bis
  exception no_right_to_debt_relief_rent_deduction_art_9_bis
  definition debt_relief_rent_deduction
  under condition debt_relief_adjudication and income_limit_met
  consequence equals
    Money.max of $0,
      (Money.min of (rent_deduction_base * deduction_coefficient), prorated_limit)
```

### Artículo 9 bis de la Ley 8/2013, de 21 de noviembre

###### Artículo 9 bis. Deducción por arrendamiento de vivienda habitual vinculado a determinadas operaciones de dación en pago.

1\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica el 15 por 100 de las cantidades satisfechas durante el ejercicio correspondiente por el arrendamiento de la vivienda habitual situada en Castilla-La Mancha y que constituya su residencia habitual, con un máximo de 500 euros, siempre que se cumplan los siguientes requisitos:

a) Que el contrato de arrendamiento esté vinculado a una operación de adjudicación de la vivienda habitual en pago de la totalidad de la deuda pendiente del préstamo o crédito garantizados mediante hipoteca de la citada vivienda.

b) Que la suma de la base imponible general y de la base imponible del ahorro del contribuyente menos el mínimo por descendientes, no supere la cuantía de 12.500 euros en tributación individual o de 25.000 euros en tributación conjunta.

c) Que en la autoliquidación del Impuesto sobre la Renta de las Personas Físicas se consigne el número de identificación fiscal del arrendador de la vivienda.

2\. El concepto de vivienda habitual será el fijado por la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas vigente a la fecha del devengo del impuesto.

3\. El límite de esta deducción se prorrateará por el número de días en los que permanezca vigente el arrendamiento dentro del periodo impositivo y, además, cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos a partes iguales.

Notas del texto consolidado sobre este artículo (se reproducen literalmente; la reforma del apartado 1 comparte el ámbito temporal de la del art. 9, de modo que la redacción transcrita es la vigente en 2026):

- <small>Se modifica el apartado 1 por el art. 18.2 de la Ley 1/2026, de 26 de marzo. [Ref. BOE-A-2026-23387](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-23387)</small>
- <small>Téngase en cuenta que las deducciones fiscales sobre el Impuesto sobre la Renta de las Personas Físicas se aplicarán a hechos imponibles producidos a partir del periodo impositivo iniciado el 1 de enero de 2025, según establece la disposición final 6 de la citada Ley.</small>
