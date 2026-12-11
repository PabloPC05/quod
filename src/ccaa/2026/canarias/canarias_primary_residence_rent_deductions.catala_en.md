> Module Canarias_primary_residence_rent_deductions
> Using Fiscal_types

# Decreto Legislativo 1/2009, de 21 de abril (Canarias) — Artículos 15, 15 bis y 17: deducciones por el alquiler de la vivienda habitual

Las dos deducciones de la cuota íntegra autonómica canaria que recaen sobre las cantidades satisfechas
por el alquiler de la vivienda habitual: la del art. 15, que concede el 24 % con un máximo de 740 euros
anuales —760 euros si el contribuyente tiene una edad inferior a 40 años o igual o superior a 75 años—
bajo los dos requisitos de la letra a) (renta no superior a 46.455 euros, incrementada en 15.315 euros
en tributación conjunta) y de la letra b) (que las cantidades satisfechas excedan del 10 % de la renta
neta de subvenciones), y la del art. 15 bis, que concede el 25 % con un máximo de 1.200 euros anuales y
un único requisito de nivel de renta. El art. 17 fija el concepto de «renta» que usan las dos. Cada
`scope` calcula y publica su propio importe; la compatibilidad entre las deducciones del capítulo, su
suma y el límite de la cuota íntegra autonómica del art. 18.1 son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md`
(`BOC-j-2009-90008`, commit `7951aeec6dd13c96af46133e271ba20e790e01e2`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2009, de 21 de abril, por el que se aprueba el Texto
Refundido de las disposiciones legales vigentes dictadas por la Comunidad Autónoma de Canarias en
materia de tributos cedidos. Se copia la redacción vigente en 2026 y se omiten las notas `<small>` de
consolidación, que no forman parte del texto articulado.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-08`, huella
`a714cac1cd492fa5a025aa92cec07e5f94c7f9d04713e10f15695634d00db627`) y se reproducen aquí completos y
sin cambios:

```catala-metadata
declaration scope CanariasPrimaryResidenceRentDeduction:
  # Art. 15.1: el 24 % de las cantidades satisfechas por el alquiler de la vivienda
  # habitual, con un máximo de 740 euros anuales por contribuyente (760 euros si el
  # contribuyente tiene una edad inferior a 40 años o igual o superior a 75 años).
  input rent_paid content money
  # Art. 15.1.a): renta no superior a 46.455 euros, con 15.315 euros más en tributación
  # conjunta; art. 17 para el concepto de renta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 15.1.b): «las cantidades satisfechas en concepto de alquiler excedan del 10% de las
  # rentas obtenidas en el periodo impositivo, que a estos efectos se descontará, si lo
  # hubiere, en el importe de las subvenciones que por este concepto hubiera percibido el
  # arrendatario».
  input housing_subsidies_received content money
  input taxpayer_completed_age content integer
  internal income_limit_met content boolean
  internal net_income_for_ten_percent_test content decimal
  internal rent_exceeds_ten_percent_of_income content boolean
  internal annual_maximum content money
  internal deduction_before_limit content decimal
  output primary_residence_rent_deduction content money

declaration scope CanariasDeedInLieuRentDeduction:
  # Art. 15 bis: el 25 % de las cantidades satisfechas por el arrendamiento de la vivienda
  # habitual, con un máximo de 1.200 euros anuales por contribuyente; en tributación
  # conjunta cada contribuyente aplica su límite individual y se suman las deducciones.
  input rent_paid content money
  # Art. 15 bis: nivel de renta no superior a 46.455 euros, con 15.315 euros más en
  # tributación conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deduction_before_limit content decimal
  internal annual_maximum content money
  output deed_in_lieu_rent_deduction content money
```

Contrato de las entradas —qué entrega el llamador y con qué cita—:

- `-- rent_paid: cantidad satisfecha en el periodo impositivo por el alquiler de la vivienda habitual`
  (art. 15.1 y art. 15 bis, «las cantidades satisfechas en el periodo impositivo» / «durante el
  ejercicio correspondiente»). El Manual de Renta 2025 precisa que en caso de matrimonio solo son
  deducibles las cantidades que satisfaga el cónyuge firmante del contrato (STS 220/2009), de modo que
  llega el alquiler efectivamente satisfecho por este declarante, ya prorrateado si el contrato es
  compartido.
- `-- general_tax_base: base imponible general del contribuyente` y `-- savings_tax_base: base
  imponible del ahorro` (art. 17 y arts. 48 y 50.3 LIRPF). Llegan con el signo que traigan, sin recortar.
- `-- filing_mode: Individual | Joint` (art. 15.1.a) y art. 15 bis, «en el supuesto de opción por la
  tributación conjunta»).
- `-- housing_subsidies_received: subvenciones percibidas por el arrendatario por este concepto en el
  periodo impositivo` (art. 15.1.b); `$0` si no las hubo.
- `-- taxpayer_completed_age: años cumplidos a la fecha de devengo del Impuesto` (art. 15.1, «una edad
  inferior a 40 años o una edad igual o superior a 75 años»; art. 61.3.ª LIRPF y ADR 002).

Decisiones de modelado que la letra de los tres artículos no cierra y que se aplican aquí:

1. **«No hayan obtenido rentas superiores a 46.455 euros» es `<=` y el umbral se incrementa en
   tributación conjunta.** La tabla del ADR 003 §1.1 lee «no supere» como `<=`, así que 46.455,00 euros
   exactos en individual dan derecho y el céntimo siguiente lo quita. El párrafo segundo de la letra a)
   —«Este importe se incrementará en 15.315 euros en el supuesto de opción por la tributación
   conjunta»— eleva el umbral a 61.770,00 euros en conjunta, que es la suma de los dos importes y no un
   tope de la unidad familiar: el requisito se mide una sola vez sobre las bases que entrega el
   llamador.

2. **«Renta» es la suma de las bases imponibles general y del ahorro.** El art. 17 lo dice con todas
   las letras para las deducciones autonómicas canarias y remite a la Ley 35/2006: las dos bases se
   suman con el signo que traigan (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1) y una base general negativa se
   conserva para comparar, porque el precepto no manda recortarla.

3. **El 10 % del art. 15.1.b) se mide sobre la renta neta de subvenciones y la comparación se hace en
   `decimal`.** El precepto resta del importe de las rentas «las subvenciones que por este concepto
   hubiera percibido el arrendatario», de modo que la magnitud comparada es la renta del art. 17 menos
   las subvenciones. «Excedan del 10%» es `>` estricto (ADR 003 §1.1): con 1.000,00 euros de renta neta,
   un alquiler de 1.000,00 euros no supera el 10 % y no da derecho, y 1.000,01 sí. La comparación se
   hace en `decimal` y no en `money` (ADR 003 §3.a) porque `money * decimal` redondearía a céntimos
   antes de comparar y desplazaría el umbral.

4. **La renta neta de subvenciones no se acota en cero.** Es lectura literal del texto —las
   subvenciones se descuentan de las rentas, sin suelo—, y su efecto es que un alquiler de cualquier
   importe supera el 10 % de una renta neta negativa. Es un supuesto fuera del dominio habitual del
   llamador (las subvenciones no exceden las rentas del periodo), pero no se enmascara con un suelo que
   el precepto no pone: la frontera queda probada en los tests y la duda, anotada en el cierre.

5. **La edad se lee como `< 40` o `>= 75`.** «Una edad inferior a 40 años» es `completed_age < 40` y
   «una edad igual o superior a 75 años» es `completed_age >= 75` (ADR 002 y ADR 003 §1.1): 40 años
   exactos ya no dan el máximo incrementado y 75 sí. La edad llega cumplida por el contrato de la entrada
   porque la spec congelada no publica fecha de nacimiento ni fecha de devengo.

6. **El máximo de 760 euros exige los requisitos del apartado 1.** El último párrafo del art. 15.1
   dice «si el contribuyente tiene una edad inferior a 40 años o una edad igual o superior a 75 años y
   cumple los anteriores requisitos»: la edad no abre por sí sola el derecho, solo incrementa el tope de
   quien ya lo tiene. El módulo calcula `annual_maximum` con la edad y aplica el requisito en la regla
   de concesión, de modo que un contribuyente de 39 años sin renta bastante obtiene `$0` y no 760.

7. **Los topes de 740, 760 y 1.200 euros son anuales y por contribuyente: no se doblan en tributación
   conjunta.** El art. 15.1 habla de un máximo «anuales» y el art. 15 bis de un máximo «de 1.200 euros
   anuales y con un nivel de renta no superior a 46.455 euros»; el Manual de Renta 2025 precisa para el
   art. 15 bis que «en caso de tributación conjunta cada contribuyente aplicará su límite individual y
   se sumarán las deducciones correspondientes a cada uno de ellos». Por eso `filing_mode` no toca el
   tope y cada `scope` recibe las cantidades de un contribuyente: el tope se aplica una vez.

8. **Un solo redondeo por importe legal.** El porcentaje de la ley se compone en `decimal` sobre
   `rent_paid` (`deduction_before_limit`) y la conversión a céntimos es única, con `$1.00 * …`, como
   exigen el ADR 003 §3.c.1 y §3.d.1 y recuerda `AGENTS.md` §5.4: encadenar un producto sobre `money`
   con otro redondearía dos veces.

9. **Toda deducción en cuota es una minoración y nunca es negativa.** Si el llamador entrega un
   alquiler negativo, el importe se acota en `$0` con `Money.max of $0, (…)` (ADR 003 §4.1). La regla
   base de cada `scope` es `$0` y la concesión es una `exception` bajo una condición positiva, sin
   ningún `not` en `under condition` (`AGENTS.md` §1.2 y `docs/CATALA_1X_SPEC.md` §3.3): no hay dos
   supuestos legales que puedan concurrir sobre la misma definición, así que no hay incompatibilidad
   que declarar con `label`/`exception` encadenados más allá de los dos requisitos del art. 15.1.

10. **La dación en pago es una calificación del llamador.** El art. 15 bis concede la deducción «en los
    supuestos de arrendamiento vinculados a determinadas operaciones de dación en pago contempladas en
    el artículo 35 bis de este texto refundido»: si el contrato está vinculado a esa operación es un
    hecho acreditado que el módulo no puede comprobar (ADR 003 §4.2), y el llamador entrega las
    cantidades satisfechas solo cuando lo está. La deducción del art. 15 bis no exige el exceso sobre el
    10 % de la renta del art. 15.1.b): no aparece en su texto.

11. **El apartado 2 del art. 15.1 no se modela.** La deducción «queda condicionada a la declaración por
    parte del contribuyente del número de identificación fiscal del arrendador, de la identificación
    catastral de la vivienda habitual y del canon arrendaticio anual»: son datos de la declaración, no
    importes de la deducción, y la spec congelada no publica ninguna entrada para ellos (ADR 003 §4.2).
    El llamador entrega cantidades de contratos ya identificados en la declaración.

## Artículo 15. Deducción por alquiler de vivienda habitual.

###### Artículo 15. Deducción por alquiler de vivienda habitual.

1\. Los contribuyentes podrán deducirse el 24% de las cantidades satisfechas en el periodo impositivo, con un máximo de 740 euros anuales, por el alquiler de su vivienda habitual, siempre que concurran los siguientes requisitos:

a) Que no hayan obtenido rentas superiores a 46.455 euros en el periodo impositivo.

Este importe se incrementará en 15.315 euros en el supuesto de opción por la tributación conjunta.

b) Que las cantidades satisfechas en concepto de alquiler excedan del 10% de las rentas obtenidas en el periodo impositivo, que a estos efectos se descontará, si lo hubiere, en el importe de las subvenciones que por este concepto hubiera percibido el arrendatario.

El importe de la deducción prevista tendrá un máximo de 760 euros anuales si el contribuyente tiene una edad inferior a 40 años o una edad igual o superior a 75 años y cumple los anteriores requisitos.

A estos efectos, se entiende por vivienda habitual aquella en la que resida el contribuyente por un plazo superior a un año.

2\. La aplicación de la presente deducción queda condicionada a la declaración por parte del contribuyente del número de identificación fiscal del arrendador, de la identificación catastral de la vivienda habitual y del canon arrendaticio anual.

## Artículo 15 bis. Deducción por arrendamiento de vivienda habitual vinculado a determinadas operación de dación en pago.

###### Artículo 15 bis. Deducción por arrendamiento de vivienda habitual vinculado a determinadas operación de dación en pago.

En los supuestos de arrendamiento vinculados a determinadas operaciones de dación en pago contempladas en el artículo 35 bis de este texto refundido, los arrendatarios podrán deducirse el 25% de las cantidades satisfechas durante el ejercicio correspondiente, por el arrendamiento de la vivienda habitual, con un máximo de 1.200 euros anuales y con un nivel de renta no superior a 46.455 euros. Este importe se incrementará en 15.315 euros en el supuesto de opción por la tributación conjunta.

## Artículo 17. Referencia normativa.

###### Artículo 17. Referencia normativa.

A los efectos de la aplicación de las deducciones autonómicas de la Comunidad Autónoma de Canarias en el impuesto sobre la renta de las personas físicas, las referencias contenidas a la expresión “renta” en las normas reguladoras de las mismas deberán entenderse hechas a la base imponible general y del ahorro definida en la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, o en el texto legal que lo sustituya.

## Implementación

```catala
scope CanariasPrimaryResidenceRentDeduction:
  # Art. 17 y arts. 48 y 50.3 LIRPF: «renta» es la base imponible general y la del ahorro; se suman
  # con el signo que traigan (ADR 003 §4.1) y el requisito de la letra a) se mide sobre la suma.
  # «No hayan obtenido rentas superiores a 46.455 euros» es `<=` (ADR 003 §1.1): 46.455,00 euros
  # exactos dan derecho y el céntimo siguiente lo quita. En tributación conjunta el umbral se
  # incrementa en los 15.315 euros del párrafo segundo y queda en 61.770,00 euros.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $46,455.00
    else (general_tax_base + savings_tax_base) <= $61,770.00

  # Art. 15.1.b): las subvenciones percibidas por el arrendatario «por este concepto» se descuentan
  # del importe de las rentas. Se deja en `decimal` porque la comparación con el 10 % se hace en
  # `decimal` (ADR 003 §3.a): `money * decimal` redondearía a céntimos antes de comparar y
  # desplazaría el umbral. No se acota en cero: el texto descuenta la subvención sin suelo (nota 4).
  definition net_income_for_ten_percent_test equals
    decimal of (general_tax_base + savings_tax_base - housing_subsidies_received)

  # Art. 15.1.b): «Que las cantidades satisfechas en concepto de alquiler excedan del 10% de las
  # rentas obtenidas en el periodo impositivo». «Excedan de» es `>` estricto (ADR 003 §1.1).
  definition rent_exceeds_ten_percent_of_income equals
    (decimal of rent_paid) > (net_income_for_ten_percent_test * 10%)

  # Art. 15.1, párrafo cuarto: máximo de 760 euros anuales «si el contribuyente tiene una edad
  # inferior a 40 años o una edad igual o superior a 75 años». `completed_age < 40` y
  # `completed_age >= 75` (ADR 002 y ADR 003 §1.1); el tope general del párrafo primero son 740
  # euros anuales. La edad solo cambia el tope: el requisito se aplica en la concesión (nota 6).
  definition annual_maximum equals
    if taxpayer_completed_age < 40 or taxpayer_completed_age >= 75
    then $760.00
    else $740.00

  # Art. 15.1: «el 24% de las cantidades satisfechas en el periodo impositivo». El porcentaje se
  # compone en `decimal` sobre el único `money` legal de la cadena y la conversión a céntimos es
  # única (ADR 003 §3.c.1 y §3.d.1).
  definition deduction_before_limit equals
    (decimal of rent_paid) * 24%

  # Art. 15.1: sin los requisitos de las letras a) y b) no hay deducción.
  label rent_deduction_art_15_1
  definition primary_residence_rent_deduction equals $0

  # Art. 15.1: con los dos requisitos, el 24 % de las cantidades satisfechas, acotado por el máximo
  # anual. Una deducción en cuota nunca es negativa: `Money.max of $0, (…)` (ADR 003 §4.1).
  label requirements_met_art_15_1
  exception rent_deduction_art_15_1
  definition primary_residence_rent_deduction
  under condition income_limit_met and rent_exceeds_ten_percent_of_income
  consequence equals
    Money.min of (Money.max of $0, ($1.00 * deduction_before_limit)), annual_maximum

scope CanariasDeedInLieuRentDeduction:
  # Art. 15 bis y art. 17: «con un nivel de renta no superior a 46.455 euros» sobre la suma de las
  # bases imponibles general y del ahorro, con `<=` (ADR 003 §1.1) y los 15.315 euros de incremento
  # en tributación conjunta, que dejan el umbral en 61.770,00 euros.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $46,455.00
    else (general_tax_base + savings_tax_base) <= $61,770.00

  # Art. 15 bis: «el 25% de las cantidades satisfechas durante el ejercicio correspondiente». La
  # cadena se compone en `decimal` y la conversión a céntimos es única (ADR 003 §3.c.1 y §3.d.1).
  definition deduction_before_limit equals
    (decimal of rent_paid) * 25%

  # Art. 15 bis: «con un máximo de 1.200 euros anuales» por contribuyente; en tributación conjunta
  # cada contribuyente aplica su límite individual y los importes se suman fuera del módulo (nota 7).
  definition annual_maximum equals $1,200.00

  # Art. 15 bis: sin nivel de renta no hay deducción.
  label rent_deduction_art_15_bis
  definition deed_in_lieu_rent_deduction equals $0

  # Art. 15 bis: con el nivel de renta, el 25 % de las cantidades satisfechas, acotado por el máximo
  # anual y nunca negativo (ADR 003 §4.1).
  label income_limit_met_art_15_bis
  exception rent_deduction_art_15_bis
  definition deed_in_lieu_rent_deduction
  under condition income_limit_met
  consequence equals
    Money.min of (Money.max of $0, ($1.00 * deduction_before_limit)), annual_maximum
```
