> Module CastileLaMancha_family_rent_deductions
> Using Fiscal_types

# W2-CM-07 — Deducciones por arrendamiento de vivienda habitual de familias numerosas, monoparentales y personas con discapacidad (arts. 9 ter, 9 quáter y 9 quinquies)

Las tres deducciones de la cuota íntegra autonómica de Castilla-La Mancha que recaen sobre el
arrendamiento de la vivienda habitual de un colectivo concreto: la del art. 9 ter para quien integra
una familia numerosa, la del art. 9 quáter para el padre o la madre que integra una familia
monoparental y la del art. 9 quinquies para quien acredita un grado de discapacidad igual o superior
al 65 por ciento con derecho al mínimo por discapacidad del contribuyente. Las tres tienen la misma
estructura: el 15 por 100 de las cantidades satisfechas por el arrendamiento, con un máximo de 500
euros, un límite de renta de 12.500 euros en tributación individual y 25.000 en conjunta sobre la
suma de las dos bases imponibles menos el mínimo por descendientes, y el prorrateo del límite por los
días de vigencia del arrendamiento y entre los declarantes con derecho por una misma vivienda.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`
(norma `CCAA_CASTILLA_LA_MANCHA` del `sources/MANIFEST.json`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`): líneas 341 a 360 para el art. 9 ter, 363 a 382 para el
art. 9 quáter y 385 a 402 para el art. 9 quinquies. Se transcriben además dos preceptos de la misma
norma que los tres artículos invocan: el art. 2 bis, apartados 2 y 3 (líneas 153 a 162), al que remite
el art. 9 quáter.5 para el concepto de familia monoparental, y el art. 13.3 con sus letras a), b), c)
y f) (líneas 675 a 687), que declara incompatibles las deducciones de los arts. 9, 9 bis, 9 ter, 9
quáter y 9 quinquies entre sí. Se omiten las notas `<small>` de consolidación del BOE (líneas 357 y
359, 379 y 381, 399 y 401) porque solo reproducen el historial de reformas y el intérprete de Catala
1.3.2 no admite líneas que empiecen por `>` fuera de los bloques de código; la redacción transcrita
—la del apartado 1 de los arts. 9 ter y 9 quáter tras el art. 18.3 y 18.4 de la Ley 1/2026— es la
vigente en 2026.

`docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §9 se refiere a esta comunidad, pero resuelve el
art. 12 bis (residencia habitual en zonas rurales), que no es ninguno de los artículos de este
ticket: aquí mandan el texto de los arts. 9 ter, 9 quáter, 9 quinquies, 2 bis y 13, y las convenciones
generales del ADR 003.

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **Solo se prorratea el límite, no el porcentaje (art. 9 ter.4 y concordantes).** El apartado 4 dice
   que «el límite de esta deducción se prorrateará» por los días de vigencia del arrendamiento y, en
   su caso, entre los declarantes con derecho por una misma vivienda. El 15 por 100 se aplica, por
   tanto, sobre las cantidades satisfechas sin prorratear, y el resultado se topa con el límite ya
   prorrateado: `day_share` y `sharing_share` entran solo en `prorated_limit` y no en
   `deduction_coefficient`. Las dos lecturas solo coinciden cuando el tope muerde; cuando no muerde,
   prorratear también el porcentaje rebajaría la deducción por debajo de lo que el texto concede.
2. **«No supere la cuantía de 12.500 euros [...] y 25.000 euros» es `<=` (ADR 003 §1.1).** El importe
   exacto del umbral da derecho a la deducción y el céntimo siguiente la retira, en las dos
   modalidades de tributación. La magnitud comparada es la suma de la base imponible general y la del
   ahorro menos el mínimo por descendientes, compuesta en `money` sobre céntimos exactos y sin recortar
   una base negativa (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1).
3. **El art. 13.2 no alcanza a estas deducciones.** Los 27.000 y 36.000 euros del art. 13.2 se aplican
   solo a las deducciones de los arts. 1, 2, 2 bis, 3 bis, 4, 5 y 6; el límite de renta de estos tres
   artículos es el de su propio apartado 2.a) y el módulo no lo duplica.
4. **Un solo redondeo (ADR 003 §3.d.1).** El porcentaje se compone en `decimal` sobre la base y la
   comparación con el límite se hace también en `decimal`; la conversión a `money` es única, en el
   último paso. El límite prorrateado se calcula aparte porque la ley lo nombra como importe en euros
   —«con un máximo de 500 euros»— y se redondea una sola vez al obtenerlo.
5. **Suelo en `$0` en la deducción y en el límite (ADR 003 §4.1).** Una deducción en cuota no es una
   minoración negativa: las cantidades satisfechas y el límite se acotan por abajo en cero, de modo que
   un dato fuera de dominio del llamador no produce un importe negativo.
6. **Las fracciones de prorrateo se acotan en `[0, 1]` (ADR 003 §3.e.2) y los divisores se protegen
   con `Integer.max of (n, 1)`.** Un `period_days` o un número de declarantes cero es un dato fuera de
   contrato del llamador y no puede dividir por cero; la fracción resultante se acota arriba en 1 y
   abajo en 0, y un `lease_days_in_period` de cero deja el límite en cero.
7. **El grado del 65 por 100 y el derecho al mínimo por discapacidad del contribuyente son hechos
   acreditados del llamador (ADR 003 §4.2).** El grado lo reconoce otra Administración y su baremo no
   está en `sources/`; entra como `Fiscal_types.DisabilityLevel`, cuyo constructor `AtLeast65` es
   exactamente el umbral «igual o superior al 65 por ciento», junto con el reconocimiento del derecho
   al mínimo por discapacidad del art. 60 LIRPF que la spec congelada no recibe como campo propio.
8. **La condición de familia numerosa y la de familia monoparental también son del llamador.** El
   título del art. 9 ter.2.c) —reconocido conforme a la Ley 40/2003 y en posesión a la fecha de
   devengo— y la definición del art. 2 bis.2 y 3 a la que remite el art. 9 quáter.5 —hijos menores de
   edad o mayores con medidas de apoyo, convivencia, dependencia económica exclusiva con derecho a la
   totalidad del mínimo por descendientes, ausencia de anualidades por alimentos y exclusión de la
   persona viuda condenada por sentencia firme por homicidio doloso— entran como booleanos ya
   resueltos; el módulo no reconstruye la unidad familiar ni juzga sentencias.
9. **El concepto de vivienda habitual no entra como dato (apartado 3 de los tres artículos).** Remite a
   la normativa estatal del IRPF vigente a la fecha de devengo; el llamador decide qué cantidades son
   de vivienda habitual y entrega ya la suma en `rent_deduction_base`.
10. **Las tres deducciones se calculan por separado.** El art. 13.3 declara incompatibles entre sí las de
    los arts. 9, 9 bis, 9 ter, 9 quáter y 9 quinquies —letra f)— y, además, la del art. 2 con la del 9
    ter —letra a)—, la del 2 bis con la del 9 quáter —letra b)— y la del 4 con la del 9 quinquies
    —letra c)—, pero no las de los arts. 9 ter, 9 quáter y 9 quinquies entre sí: cada `scope` publica
    la suya y la incompatibilidad se resuelve en el llamador.
11. **El 15 por 100 y los 500 euros son importes que el texto fija, no umbrales que se crucen.** Se
    prueban por su valor exacto; las fronteras con céntimos son los 12.500,00 y 25.000,00 euros del
    apartado 2.a).

## Texto literal

###### Artículo 9 ter. Deducción por arrendamiento de vivienda habitual por familias numerosas.

1\. Los contribuyentes que integren una familia numerosa, reconocida como tal de conformidad con lo establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas, podrán deducirse de la cuota íntegra autonómica el 15 por ciento de las cantidades satisfechas por el arrendamiento de la vivienda que constituya o vaya a constituir su residencia habitual en Castilla-La Mancha durante el período impositivo, con un máximo de 500 euros.

2\. Para la aplicación de la deducción será necesario que se cumplan los siguientes requisitos:

a) Que la suma de la base imponible general y la del ahorro del contribuyente menos el mínimo por descendientes no supere la cuantía de 12.500 euros en tributación individual y 25.000 euros en tributación conjunta.

b) Que en la autoliquidación del Impuesto sobre la Renta de las Personas Físicas se consigne el número de identificación fiscal del arrendador de la vivienda.

c) Que a la fecha del devengo del impuesto tenga reconocida la condición de familia numerosa y se esté en posesión del título acreditativo de dicha condición.

3\. El concepto de vivienda habitual será el fijado por la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas vigente a la fecha de devengo del impuesto.

4\. El límite de esta deducción se prorrateará por el número de días en los que permanezca vigente el arrendamiento dentro del periodo impositivo y, además, cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos a partes iguales.

###### Artículo 9 quáter. Deducción por arrendamiento de vivienda habitual por familias monoparentales.

1\. El padre o la madre que integre una familia monoparental podrá deducirse de la cuota íntegra autonómica el 15 por ciento de las cantidades satisfechas por el arrendamiento de la vivienda que constituya o vaya a constituir su residencia habitual en Castilla-La Mancha durante el período impositivo, con un máximo de 500 euros.

2\. Para la aplicación de la deducción será necesario que se cumplan los siguientes requisitos:

a) Que la suma de la base imponible general y la del ahorro del contribuyente menos el mínimo por descendientes no supere la cuantía de 12.500 euros en tributación individual y 25.000 euros en tributación conjunta.

b) Que en la autoliquidación del Impuesto sobre la Renta de las Personas Físicas se consigne el número de identificación fiscal del arrendador de la vivienda.

3\. El concepto de vivienda habitual será el fijado por la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas vigente a la fecha de devengo del impuesto.

4\. El límite de esta deducción se prorrateará por el número de días en los que permanezca vigente el arrendamiento dentro del periodo impositivo y, además, cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos a partes iguales.

5\. Se aplicarán a esta deducción lo dispuesto en los apartados 2 y 3 del artículo 2 bis, relativos a lo que ha de considerarse familia monoparental.

###### Artículo 9 quinquies. Deducción por arrendamiento de vivienda habitual por personas con discapacidad.

1\. Los contribuyentes que tengan un grado de discapacidad acreditado igual o superior al 65 por ciento y tengan derecho a la aplicación el mínimo por discapacidad del contribuyente, previsto en la Ley 35/2006, de 28 de noviembre, podrán deducirse de la cuota íntegra autonómica el 15 por ciento de las cantidades satisfechas por el arrendamiento de la vivienda que constituya o vaya a constituir su residencia habitual en Castilla-La Mancha durante el período impositivo, con un máximo de 500 euros.

2\. Para la aplicación de la deducción será necesario que se cumplan los siguientes requisitos:

a) Que la suma de la base imponible general y la del ahorro del contribuyente menos el mínimo por descendientes no supere la cuantía de 12.500 euros en tributación individual y 25.000 euros en tributación conjunta.

b) Que en la autoliquidación del Impuesto sobre la Renta de las Personas Físicas se consigne el número de identificación fiscal del arrendador de la vivienda.

3\. El concepto de vivienda habitual será el fijado por la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas vigente a la fecha de devengo del impuesto.

4\. El límite de esta deducción se prorrateará por el número de días en los que permanezca vigente el arrendamiento dentro del periodo impositivo y, además, cuando dos o más contribuyentes declarantes del impuesto tengan derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre ellos a partes iguales.

###### Artículo 2 bis. Deducción por familia monoparental.

2\. A los efectos de esta deducción, y sin perjuicio del concepto legal que pueda establecer la legislación básica estatal, o en su caso, la normativa regional, tendrá la consideración de familia monoparental la formada por la madre o el padre separados legalmente o sin vínculo matrimonial y las hijas e hijos que convivan y dependan económicamente de forma exclusiva de una u otro y que reúnan alguno de los siguientes requisitos:

a) Ser menores de edad, con excepción de quienes, con el consentimiento de los padres, vivan independientes de estos.

b) Ser mayores de edad que tengan establecidas alguna de las medidas de apoyo para el ejercicio de su capacidad jurídica de acuerdo con la legislación civil.

Se entenderá que hay dependencia económica de forma exclusiva, cuando la madre o el padre tenga derecho a la totalidad del mínimo por descendiente previsto en la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, respecto de las hijas e hijos que integran la familia monoparental y no perciba anualidades por alimentos por las hijas e hijos.

3\. A los efectos de esta deducción, en ningún caso se considerará familia monoparental la persona viuda o en situación equiparada que hubiere sido condenada por sentencia firme por la comisión de un delito doloso de homicidio en cualquiera de sus formas, cuando la víctima fuera su cónyuge o ex-cónyuge o persona que hubiera estado ligada a ella por una análoga relación de afectividad.

###### Artículo 13. Normas comunes para la aplicación de las deducciones establecidas en los artículos anteriores.

3\. Las siguientes deducciones son incompatibles entre sí:

a) Las previstas en los artículos 2 y 9 ter.

b) Las previstas en los artículos 2 bis y 9 quater.

c) Las previstas en los artículos 4 y 9 quinquies.

f) Las previstas en los artículos 9, 9 bis, 9 ter, 9 quáter y 9 quinquies.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_la_mancha.json`, ticket
`W2-CM-07`, huella `aa3c3f50139bfca832279a3aeca8174f9c2d143898f63f77d18b5fa8ec7597f1`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileLaManchaLargeFamilyRentDeduction:
  # Art. 9 ter.1: el 15 por 100 de las cantidades satisfechas por el arrendamiento de la
  # vivienda habitual en Castilla-La Mancha, con un máximo de 500 euros, para los
  # contribuyentes que integren una familia numerosa reconocida conforme a la Ley 40/2003.
  input rent_deduction_base content money
  input large_family_title content boolean
  # Art. 9 ter.2.a): la suma de la base imponible general y la del ahorro menos el mínimo por
  # descendientes no debe superar 12.500 euros en individual o 25.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 9 ter.4: prorrateo del límite por días de vigencia del arrendamiento y entre los
  # declarantes con derecho por una misma vivienda.
  input lease_days_in_period content integer
  input period_days content integer
  input taxpayers_sharing_deduction content integer
  internal income_after_descendants_allowance content money
  internal income_limit_met content boolean
  internal day_share content decimal
  internal sharing_share content decimal
  internal prorated_limit content money
  internal deduction_coefficient content decimal
  output large_family_rent_deduction content money

declaration scope CastileLaManchaSingleParentRentDeduction:
  # Art. 9 quáter.1: el 15 por 100 de las cantidades satisfechas por el arrendamiento de la
  # vivienda habitual en Castilla-La Mancha, con un máximo de 500 euros, para el padre o la
  # madre que integre una familia monoparental (art. 9 quáter.5 remite al art. 2 bis.2 y 3).
  input rent_deduction_base content money
  input single_parent_family content boolean
  # Art. 9 quáter.2.a): la suma de la base imponible general y la del ahorro menos el mínimo por
  # descendientes no debe superar 12.500 euros en individual o 25.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 9 quáter.4: prorrateo del límite por días de vigencia del arrendamiento y entre los
  # declarantes con derecho por una misma vivienda.
  input lease_days_in_period content integer
  input period_days content integer
  input taxpayers_sharing_deduction content integer
  internal income_after_descendants_allowance content money
  internal income_limit_met content boolean
  internal day_share content decimal
  internal sharing_share content decimal
  internal prorated_limit content money
  internal deduction_coefficient content decimal
  output single_parent_rent_deduction content money

declaration scope CastileLaManchaDisabledTenantRentDeduction:
  # Art. 9 quinquies.1: el 15 por 100 de las cantidades satisfechas por el arrendamiento de la
  # vivienda habitual en Castilla-La Mancha, con un máximo de 500 euros, para los contribuyentes
  # con un grado de discapacidad acreditado igual o superior al 65 por ciento y derecho al
  # mínimo por discapacidad del contribuyente.
  input rent_deduction_base content money
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  # Art. 9 quinquies.2.a): la suma de la base imponible general y la del ahorro menos el mínimo
  # por descendientes no debe superar 12.500 euros en individual o 25.000 en conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 9 quinquies.4: prorrateo del límite por días de vigencia del arrendamiento y entre los
  # declarantes con derecho por una misma vivienda.
  input lease_days_in_period content integer
  input period_days content integer
  input taxpayers_sharing_deduction content integer
  internal income_after_descendants_allowance content money
  internal income_limit_met content boolean
  internal taxpayer_requirement_met content boolean
  internal day_share content decimal
  internal sharing_share content decimal
  internal prorated_limit content money
  internal deduction_coefficient content decimal
  output disabled_tenant_rent_deduction content money
```

Cada campo lleva su contrato en el comentario `-- campo: valor` dentro de su `scope`: el llamador
entrega las cantidades satisfechas ya depuradas como vivienda habitual (apartado 3 de los tres
artículos), la suma de las dos bases imponibles con su signo (arts. 48.a y 50.3 LIRPF), el mínimo por
descendientes, la modalidad de tributación y los días de vigencia del arrendamiento y del período
impositivo, y acredita el título de familia numerosa, la condición de familia monoparental o el grado
de discapacidad con su derecho al mínimo por discapacidad.

## Implementación

### Artículo 9 ter. Arrendamiento de la vivienda habitual por familias numerosas

El límite de renta de la letra a) del apartado 2 se modela como la regla base de importe cero y su
excepción positiva, y el límite de 500 euros se prorratea por días y por declarantes antes de topar
con él el 15 por 100 de las cantidades satisfechas.

```catala
scope CastileLaManchaLargeFamilyRentDeduction:
  # Art. 9 ter.2.a): «Que la suma de la base imponible general y la del ahorro del contribuyente menos
  # el mínimo por descendientes». Las tres magnitudes son importes en `money` y la resta se hace en
  # céntimos exactos (ADR 003 §3.b), sin recortar una base negativa (arts. 48.a y 50.3 LIRPF) y sin
  # suelo: un mínimo por descendientes mayor que la suma deja un importe negativo, que sigue estando
  # dentro del límite de la letra a).
  definition income_after_descendants_allowance equals
    general_tax_base + savings_tax_base - descendants_allowance

  # Art. 9 ter.2.a): «no supere la cuantía de 12.500 euros en tributación individual y 25.000 euros en
  # tributación conjunta». «No supere» es `<=` (ADR 003 §1.1): el importe exacto del umbral da derecho
  # a la deducción y el céntimo siguiente la retira.
  definition income_limit_met equals
    if filing_mode = Joint
    then income_after_descendants_allowance <= $25,000.00
    else income_after_descendants_allowance <= $12,500.00

  # Art. 9 ter.4, primera parte: «El límite de esta deducción se prorrateará por el número de días en
  # los que permanezca vigente el arrendamiento dentro del periodo impositivo». El divisor se acota a
  # 1 para que un `period_days` cero —dato fuera de contrato del llamador— no divida por cero, y la
  # fracción se acota en `[0, 1]` (ADR 003 §3.e.2): por arriba con un `if` explícito y por abajo con
  # `Decimal.max`, que es el único mínimo documentado en `docs/CATALA_1X_SPEC.md` §2.
  definition day_share equals
    let raw_share equals
          (decimal of lease_days_in_period) / (decimal of (Integer.max of (period_days, 1)))
    in
    if raw_share > 1.0 then 1.0 else Decimal.max of (0.0, raw_share)

  # Art. 9 ter.4, segunda parte: «cuando dos o más contribuyentes declarantes del impuesto tengan
  # derecho a la aplicación de esta deducción por una misma vivienda, el límite se prorrateará entre
  # ellos a partes iguales». La parte es el inverso del número de declarantes, con el mismo divisor
  # protegido y la misma acotación en `[0, 1]`; un número de declarantes fuera de dominio queda en
  # 1,00 —sin reparto— porque al menos uno existe.
  definition sharing_share equals
    let raw_share equals
          1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))
    in
    if raw_share > 1.0 then 1.0 else Decimal.max of (0.0, raw_share)

  # Art. 9 ter.1 y 9 ter.4: «con un máximo de 500 euros», prorrateado por los días de vigencia y entre
  # los declarantes. Es el importe legal del tope, en `money`, y se redondea al céntimo una sola vez al
  # obtenerlo (ADR 003 §3.d.1); el suelo en `$0` deja escrito que el límite no puede ser negativo.
  definition prorated_limit equals
    Money.max of $0, ($500.00 * (day_share * sharing_share))

  # Art. 9 ter.1: «podrán deducirse de la cuota íntegra autonómica el 15 por ciento de las cantidades
  # satisfechas». El porcentaje se queda en `decimal` hasta la conversión final a `money`.
  definition deduction_coefficient equals 15%

  # Art. 9 ter.1 y 2: sin la condición de familia numerosa del apartado 2.c) —reconocida conforme a la
  # Ley 40/2003 y con el título en posesión a la fecha de devengo— o fuera del límite de renta de la
  # letra a) no hay deducción. La regla base es de importe cero y la concesión es su excepción
  # (AGENTS.md §1.2).
  label no_right_to_large_family_rent_deduction_art_9_ter
  definition large_family_rent_deduction equals $0.00

  # Art. 9 ter.1, 2 y 4: con el título acreditado y el límite de renta cumplido, la deducción es el 15
  # por 100 de las cantidades satisfechas, topado con el límite de 500 euros ya prorrateado. El
  # porcentaje y la comparación se componen en `decimal` y la conversión a `money` es única (ADR 003
  # §3.d.1); la base no se prorratea, porque el apartado 4 prorratea el límite y no el porcentaje
  # (nota 1). El suelo en `0.0` cubre una cantidad satisfecha negativa del llamador (ADR 003 §4.1).
  label large_family_rent_deduction_art_9_ter
  exception no_right_to_large_family_rent_deduction_art_9_ter
  definition large_family_rent_deduction
  under condition large_family_title and income_limit_met
  consequence equals
    let percentage_amount equals
          (decimal of rent_deduction_base) * deduction_coefficient
    in
    let capped_amount equals
          if percentage_amount > (decimal of prorated_limit)
          then (decimal of prorated_limit)
          else percentage_amount
    in
    $1.00 * (Decimal.max of (0.0, capped_amount))
```

### Artículo 9 quáter. Arrendamiento de la vivienda habitual por familias monoparentales

Misma estructura, con el booleano de familia monoparental del art. 2 bis.2 y 3 al que remite el
apartado 5 en lugar del título del art. 9 ter.2.c).

```catala
scope CastileLaManchaSingleParentRentDeduction:
  # Art. 9 quáter.2.a): la suma de la base imponible general y la del ahorro menos el mínimo por
  # descendientes, en `money` y sin recortar una base negativa (nota 2 y ADR 003 §4.1).
  definition income_after_descendants_allowance equals
    general_tax_base + savings_tax_base - descendants_allowance

  # Art. 9 quáter.2.a): «no supere la cuantía de 12.500 euros en tributación individual y 25.000 euros
  # en tributación conjunta», que es `<=` (ADR 003 §1.1).
  definition income_limit_met equals
    if filing_mode = Joint
    then income_after_descendants_allowance <= $25,000.00
    else income_after_descendants_allowance <= $12,500.00

  # Art. 9 quáter.4, primera parte: prorrateo del límite por los días de vigencia del arrendamiento,
  # con el divisor acotado a 1 y la fracción en `[0, 1]` (ADR 003 §3.e.2).
  definition day_share equals
    let raw_share equals
          (decimal of lease_days_in_period) / (decimal of (Integer.max of (period_days, 1)))
    in
    if raw_share > 1.0 then 1.0 else Decimal.max of (0.0, raw_share)

  # Art. 9 quáter.4, segunda parte: prorrateo del límite a partes iguales entre los declarantes con
  # derecho por una misma vivienda.
  definition sharing_share equals
    let raw_share equals
          1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))
    in
    if raw_share > 1.0 then 1.0 else Decimal.max of (0.0, raw_share)

  # Art. 9 quáter.1 y 4: el tope de 500 euros, prorrateado, como importe en `money` con un solo
  # redondeo y suelo en `$0` (ADR 003 §3.d.1 y §4.1).
  definition prorated_limit equals
    Money.max of $0, ($500.00 * (day_share * sharing_share))

  # Art. 9 quáter.1: «el 15 por ciento de las cantidades satisfechas».
  definition deduction_coefficient equals 15%

  # Art. 9 quáter.1, 2 y 5 con arts. 2 bis.2 y 3: sin familia monoparental acreditada —ni hijos en los
  # supuestos de las letras a) y b) del art. 2 bis.2 con dependencia económica exclusiva, ni la
  # exclusión del art. 2 bis.3— o fuera del límite de renta no hay deducción.
  label no_right_to_single_parent_rent_deduction_art_9_quater
  definition single_parent_rent_deduction equals $0.00

  # Art. 9 quáter.1, 2 y 4: el 15 por 100 de las cantidades satisfechas, topado con el límite
  # prorrateado, con la cadena en `decimal` y una sola conversión a `money` (ADR 003 §3.d.1) y suelo
  # en `0.0` (ADR 003 §4.1).
  label single_parent_rent_deduction_art_9_quater
  exception no_right_to_single_parent_rent_deduction_art_9_quater
  definition single_parent_rent_deduction
  under condition single_parent_family and income_limit_met
  consequence equals
    let percentage_amount equals
          (decimal of rent_deduction_base) * deduction_coefficient
    in
    let capped_amount equals
          if percentage_amount > (decimal of prorated_limit)
          then (decimal of prorated_limit)
          else percentage_amount
    in
    $1.00 * (Decimal.max of (0.0, capped_amount))
```

### Artículo 9 quinquies. Arrendamiento de la vivienda habitual por personas con discapacidad

El requisito del grado se resuelve con `Fiscal_types.DisabilityLevel` en su constructor `AtLeast65`,
que es el umbral «igual o superior al 65 por ciento» del apartado 1, y la deducción se topa con el
mismo límite prorrateado de 500 euros.

```catala
scope CastileLaManchaDisabledTenantRentDeduction:
  # Art. 9 quinquies.2.a): la suma de la base imponible general y la del ahorro menos el mínimo por
  # descendientes, en `money` y sin recortar una base negativa (nota 2 y ADR 003 §4.1).
  definition income_after_descendants_allowance equals
    general_tax_base + savings_tax_base - descendants_allowance

  # Art. 9 quinquies.2.a): «no supere la cuantía de 12.500 euros en tributación individual y 25.000
  # euros en tributación conjunta», que es `<=` (ADR 003 §1.1).
  definition income_limit_met equals
    if filing_mode = Joint
    then income_after_descendants_allowance <= $25,000.00
    else income_after_descendants_allowance <= $12,500.00

  # Art. 9 quinquies.1: «un grado de discapacidad acreditado igual o superior al 65 por ciento y
  # tengan derecho a la aplicación el mínimo por discapacidad del contribuyente». El grado del art.
  # 60.3 LIRPF es `Fiscal_types.DisabilityLevel` y `AtLeast65` es exactamente el umbral; el derecho al
  # mínimo por discapacidad del contribuyente es el hecho acreditado que acompaña al grado en la misma
  # entrada (nota 7 y ADR 003 §4.2), de modo que el módulo no reclasifica ningún grado.
  definition taxpayer_requirement_met equals
    taxpayer_disability_level = AtLeast65

  # Art. 9 quinquies.4, primera parte: prorrateo del límite por los días de vigencia del arrendamiento,
  # con el divisor acotado a 1 y la fracción en `[0, 1]` (ADR 003 §3.e.2).
  definition day_share equals
    let raw_share equals
          (decimal of lease_days_in_period) / (decimal of (Integer.max of (period_days, 1)))
    in
    if raw_share > 1.0 then 1.0 else Decimal.max of (0.0, raw_share)

  # Art. 9 quinquies.4, segunda parte: prorrateo del límite a partes iguales entre los declarantes con
  # derecho por una misma vivienda.
  definition sharing_share equals
    let raw_share equals
          1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))
    in
    if raw_share > 1.0 then 1.0 else Decimal.max of (0.0, raw_share)

  # Art. 9 quinquies.1 y 4: el tope de 500 euros, prorrateado, como importe en `money` con un solo
  # redondeo y suelo en `$0` (ADR 003 §3.d.1 y §4.1).
  definition prorated_limit equals
    Money.max of $0, ($500.00 * (day_share * sharing_share))

  # Art. 9 quinquies.1: «el 15 por ciento de las cantidades satisfechas».
  definition deduction_coefficient equals 15%

  # Art. 9 quinquies.1 y 2: sin el grado del 65 por 100 con derecho al mínimo por discapacidad, o
  # fuera del límite de renta de la letra a), no hay deducción.
  label no_right_to_disabled_tenant_rent_deduction_art_9_quinquies
  definition disabled_tenant_rent_deduction equals $0.00

  # Art. 9 quinquies.1, 2 y 4: el 15 por 100 de las cantidades satisfechas, topado con el límite
  # prorrateado, con la cadena en `decimal` y una sola conversión a `money` (ADR 003 §3.d.1) y suelo
  # en `0.0` (ADR 003 §4.1).
  label disabled_tenant_rent_deduction_art_9_quinquies
  exception no_right_to_disabled_tenant_rent_deduction_art_9_quinquies
  definition disabled_tenant_rent_deduction
  under condition taxpayer_requirement_met and income_limit_met
  consequence equals
    let percentage_amount equals
          (decimal of rent_deduction_base) * deduction_coefficient
    in
    let capped_amount equals
          if percentage_amount > (decimal of prorated_limit)
          then (decimal of prorated_limit)
          else percentage_amount
    in
    $1.00 * (Decimal.max of (0.0, capped_amount))
```
