> Module Bizkaia_age_deduction
> Using Fiscal_types

# W2-BI-20 — Deducción por edad y deducción por viudedad (arts. 83 y 83 quinquies)

Las dos deducciones de la cuota íntegra foral de Bizkaia que dependen de la edad y del estado civil
del contribuyente: la del art. 83 (393 euros con más de 65 años, 714 con más de 75, con la minoración
lineal entre 20.000 y 30.000 euros de base imponible) y la del art. 83 quinquies (200 euros para la
persona viuda, con la misma minoración lineal y un tipo del 0,0200). Las dos se publican por separado
porque el art. 83 quinquies.4 las declara incompatibles y la elección la hace el contribuyente: el
llamador aplica una u otra y no las suma.

Texto literal copiado sin modificar de `sources/ccaa/2026/bizkaia/NF-13-2013.md` (norma
`CCAA_BIZKAIA` del `sources/MANIFEST.json`, texto derivado del PDF oficial
`sources/ccaa/2026/bizkaia/NF-13-2013_consolidada_2026-01-01.pdf`, SHA-256 `2b7cc6bf5473…`,
consolidado a 1 de enero de 2026; ADR 008), líneas 2308 a 2320 (art. 83) y 2396 a 2406 (art. 83
quinquies). La Norma Foral no publica nota de consolidación alguna en estos dos preceptos, así que no
hay que excluir ninguna redacción con efectos 2027 (`AGENTS.md` §5.10).

Decisiones de modelado que la letra no cierra, aplicadas aquí:

1. **La unidad territorial es el Territorio Histórico, no el País Vasco.** El régimen de concierto se
   despliega por territorio histórico (ADR 001, `BasqueHistoricalTerritory`) y estos dos preceptos
   son de la Norma Foral 13/2013 de Bizkaia; no se toman de la LIRPF ni de la norma de otro
   territorio, cuya cuantía y umbrales son distintos.
2. **«Edad superior a 65 años» y «mayores de 65 años» son `taxpayer_age >= 65`, y las dos
   referencias a 75 años son `taxpayer_age >= 75` (ADR 002 y ADR 003 §1.3).** La entrada es la edad
   cumplida a la fecha de devengo, que `Fiscal_types.CompletedAge` calcula (ADR 001); el art. 83 no
   fija la fecha y se aplica la del art. 61.3.ª LIRPF por analogía con los mínimos personales, que es
   el anclaje que fija el ADR 001.
3. **El art. 83.1 se lee como una sola regla con dos cuantías.** El párrafo segundo del apartado 1
   («En el caso de que el contribuyente tenga una edad superior a 75 años… será de 714 euros») cambia
   la cuantía del párrafo primero, y la condición de base imponible que añade («igual o inferior a
   20.000 euros») alcanza a las dos cuantías, porque el párrafo dice «la aplicación de lo dispuesto
   en este apartado». Por eso los 714 euros no se aplican con base imponible por encima de 20.000.
4. **Los apartados 2 y 3 traen los dos extremos del intervalo delimitados por el texto:** «superior a
   20.000 euros» es `> $20,000.00` e «inferior a 30.000 euros» es `< $30,000.00` (ADR 003 §1.1). Los
   20.000,00 euros exactos siguen en el apartado 1 —«igual o inferior»— y los 30.000,00 exactos no
   dan derecho a nada. La minoración es continua en 30.000: 393 − 0,0393 × 10.000 = 0, y lo mismo con
   714 y 0,0714, y con 200 y 0,0200.
5. **Un solo redondeo por deducción (ADR 003 §3.d.1 y §3.c.1).** La minoración lineal es una sola
   magnitud legal: la cuantía del apartado 1, la cuantía que se minora y el porcentaje se arrastran
   en `decimal` y se convierten a `money` una sola vez, en el último paso. No hay ningún `internal` en
   `money` entre dos operaciones, y por eso el suelo del ADR 003 §4.1 también se aplica en `money`
   sobre el resultado ya redondeado.
6. **La base imponible del artículo la entrega el llamador ya resuelta (ADR 003 §4.2).** El art. 83.4
   (y el art. 83 quinquies.3) la define como la suma de las bases imponibles general y del ahorro de
   los arts. 65 y 66, computando cero cuando la general arroja saldo negativo, y su párrafo segundo la
   minora en la reducción del art. 69. Nada de eso se reconstruye aquí: `tax_base` es esa magnitud, y
   el contrato de la entrada lo dice junto a cada `scope`. Una base imponible negativa es un dato
   fuera de dominio del llamador y no cambia el resultado de la deducción (el suelo de las deducciones
   en cuota del ADR 003 §4.1 impide una deducción negativa en la rama lineal).
7. **La incompatibilidad del art. 83 quinquies.4 se resuelve en el llamador.** Los dos `scope` son
   independientes y no se suman; el contribuyente elige la deducción que aplica (ADR 004 §2: las dos
   se publican y la elección no la hace el módulo). El reparto de la elección no se modela aquí.
8. **El art. 99.d) no se aplica en estos `scope`, y queda como duda abierta.** En tributación conjunta
   ese precepto eleva a 35.000 euros la base imponible a la que se compara la deducción del art. 83,
   pero la spec congelada no recibe la modalidad de tributación y este módulo no la puede leer. La
   duda está en el cierre del ticket con su cita literal.

## `catala-metadata` congelada por el Planner

Spec del ticket `W2-BI-20` de `docs/wave2_backlog/bizkaia.json`, pegada completa y sin cambios
(huella `a79788afa419b75dde6c6009b05f110bac7fa74e4b51d967961b247d3e3cc548`).

```catala-metadata
declaration scope BizkaiaAgeDeduction:
  # Art. 83.1 a 83.3: 393 euros desde 65 años y 714 desde 75, con la minoración lineal entre
  # 20.000 y 30.000 euros de base imponible del art. 83.4.
  input taxpayer_age content integer
  input tax_base content money
  output age_deduction content money

declaration scope BizkaiaWidowhoodDeduction:
  # Art. 83 quinquies: 200 euros con la misma minoración lineal, base imponible del apartado 3.
  input widow_or_widower content boolean
  input tax_base content money
  output widowhood_deduction content money
```

## `BizkaiaAgeDeduction` — artículo 83

```catala
scope BizkaiaAgeDeduction:
  # Contrato de las entradas.
  # `taxpayer_age`: edad cumplida a la fecha de devengo, que el llamador obtiene de
  #   `Fiscal_types.CompletedAge` (ADR 001 y ADR 002). Los umbrales del art. 83 son 65 y 75 años.
  # `tax_base`: la base imponible que define el art. 83.4 —suma de las bases imponibles general y del
  #   ahorro de los arts. 65 y 66, con cero cuando la general arroja saldo negativo y minorada en la
  #   reducción del art. 69—, ya calculada por el llamador (nota 6; ADR 003 §4.2).

  # Art. 83: por debajo de 65 años no hay deducción, y por encima de 30.000 euros de base imponible
  # tampoco, porque ni el apartado 1 ni los apartados 2 y 3 alcanzan a esa base (nota 4).
  label no_right_to_age_deduction_art_83
  definition age_deduction equals $0

  # Art. 83.1: «Por cada contribuyente de edad superior a 65 años se aplicará una deducción de 393
  # euros» y, con edad superior a 75 años, «la deducción […] será de 714 euros»; «la aplicación de lo
  # dispuesto en este apartado requerirá que el o la contribuyente tenga una base imponible igual o
  # inferior a 20.000 euros» (nota 3). «Superior a 65 años» y «superior a 75 años» son `>= 65` y
  # `>= 75` (ADR 002; ADR 003 §1.3), e «igual o inferior a 20.000 euros» es `<=` (ADR 003 §1.1).
  label age_deduction_art_83_1
  exception no_right_to_age_deduction_art_83
  definition age_deduction
  under condition taxpayer_age >= 65 and tax_base <= $20,000.00
  consequence equals
    if taxpayer_age >= 75 then $714.00 else $393.00

  # Art. 83.2 y 83.3: entre 20.000 y 30.000 euros de base imponible la deducción es «393 euros menos
  # el resultado de multiplicar por 0,0393 la cuantía resultante de minorar la base imponible en
  # 20.000 euros» (mayores de 65 años) o «714 euros menos el resultado de multiplicar por 0,0714 la
  # cuantía resultante de minorar la base imponible en 20.000 euros» (mayores de 75 años).
  # «Superior a 20.000 euros e inferior a 30.000 euros» son `>` y `<` (ADR 003 §1.1).
  # Un solo redondeo (ADR 003 §3.d.1 y §3.c.1): la cuantía, el exceso y el tipo viven en `decimal` y
  # la conversión a `money` es única; el suelo en `$0` es la regla de las deducciones en cuota del
  # ADR 003 §4.1, que cubre el céntimo final del intervalo y una base imponible fuera de dominio.
  label age_deduction_art_83_2_and_83_3
  exception age_deduction_art_83_1
  definition age_deduction
  under condition
    taxpayer_age >= 65 and tax_base > $20,000.00 and tax_base < $30,000.00
  consequence equals
    Money.max of $0, (
      money of (
        if taxpayer_age >= 75
        then 714.0 - 0.0714 * (decimal of (tax_base - $20,000.00))
        else 393.0 - 0.0393 * (decimal of (tax_base - $20,000.00))))
```

### Artículo 83 de la Norma Foral 13/2013 de Bizkaia

###### Artículo 83. Deducción por edad.

1. Por cada contribuyente de edad superior a 65 años se aplicará una deducción de 393 euros.

En el caso de que el contribuyente tenga una edad superior a 75 años, la deducción a que se refiere el párrafo anterior será de 714 euros. La aplicación de lo dispuesto en este apartado requerirá que el o la contribuyente tenga una base imponible igual o inferior a 20.000 euros.

2. Los y las contribuyentes mayores de 65 años con una base imponible superior a 20.000 euros e inferior a 30.000 euros aplicarán una deducción de 393 euros menos el resultado de multiplicar por 0,0393 la cuantía resultante de minorar la base imponible en 20.000 euros.

3. Los y las contribuyentes mayores de 75 años con una base imponible superior a 20.000 euros e inferior a 30.000 euros aplicarán una deducción de 714 euros menos el resultado de multiplicar por 0,0714 la cuantía resultante de minorar la base imponible en 20.000 euros.

4. A los efectos del presente artículo se considerará base imponible el importe resultante de sumar las bases imponibles general y del ahorro previstas en los artículos 65 y 66 de esta Norma Foral. Cuando la base imponible general arroje saldo negativo, se computará cero a efectos del sumatorio citado anteriormente.

No obstante, en el supuesto en que se practique en la base imponible general y, en su caso, en la base imponible del ahorro, la reducción por pensiones compensatorias y anualidades por alimentos a que se refiere el artículo 69 de esta Norma Foral, ésta minorará la base imponible calculada de acuerdo con lo dispuesto en el párrafo anterior.

## `BizkaiaWidowhoodDeduction` — artículo 83 quinquies

```catala
scope BizkaiaWidowhoodDeduction:
  # Contrato de las entradas.
  # `widow_or_widower`: el llamador acredita la condición de viuda o viudo a la fecha de devengo
  #   (art. 83 quinquies.1); el módulo no reconstruye el estado civil.
  # `tax_base`: la base imponible del art. 83 quinquies.3, con la misma definición que el art. 83.4
  #   (nota 6; ADR 003 §4.2).

  # Art. 83 quinquies: quien no es viuda ni viudo no tiene deducción, y por encima de 30.000 euros de
  # base imponible tampoco, porque ni el apartado 1 ni el apartado 2 alcanzan a esa base (nota 4).
  label no_right_to_widowhood_deduction_art_83_quinquies
  definition widowhood_deduction equals $0

  # Art. 83 quinquies.1: «Por cada contribuyente que sea viuda o viudo se aplicará una deducción de
  # 200 euros» y «la aplicación de esta deducción requerirá que el o la contribuyente tenga una base
  # imponible igual o inferior a 20.000 euros», que es `<=` (ADR 003 §1.1).
  label widowhood_deduction_art_83_quinquies_1
  exception no_right_to_widowhood_deduction_art_83_quinquies
  definition widowhood_deduction
  under condition widow_or_widower and tax_base <= $20,000.00
  consequence equals $200.00

  # Art. 83 quinquies.2: entre 20.000 y 30.000 euros de base imponible, «200 euros menos el resultado
  # de multiplicar por 0,0200 la cuantía resultante de minorar la base imponible en 20.000 euros».
  # Un solo redondeo (ADR 003 §3.d.1 y §3.c.1) y suelo en `$0` por la regla de las deducciones en
  # cuota del ADR 003 §4.1.
  label widowhood_deduction_art_83_quinquies_2
  exception widowhood_deduction_art_83_quinquies_1
  definition widowhood_deduction
  under condition
    widow_or_widower and tax_base > $20,000.00 and tax_base < $30,000.00
  consequence equals
    Money.max of $0, (
      money of (200.0 - 0.02 * (decimal of (tax_base - $20,000.00))))
```

### Artículo 83 quinquies de la Norma Foral 13/2013 de Bizkaia

###### Artículo 83 quinquies. Deducción por viudedad.

1. Por cada contribuyente que sea viuda o viudo se aplicará una deducción de 200 euros.

La aplicación de esta deducción requerirá que el o la contribuyente tenga una base imponible igual o inferior a 20.000 euros.

2. Los y las contribuyentes con una base imponible superior a 20.000 euros e inferior a 30.000 euros aplicarán una deducción de 200 euros menos el resultado de multiplicar por 0,0200 la cuantía resultante de minorar la base imponible en 20.000 euros.

3. A los efectos del presente artículo se considerará base imponible el importe resultante de sumar las bases imponibles general y del ahorro previstas en los artículos 65 y 66 de esta Norma Foral. Cuando la base imponible general arroje saldo negativo, se computará cero a efectos del sumatorio citado anteriormente.

4. Esta deducción es incompatible con la deducción prevista en el artículo 83 de esta Norma Foral.
