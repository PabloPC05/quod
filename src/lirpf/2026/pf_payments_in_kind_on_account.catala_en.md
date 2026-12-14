> Module Pf_payments_in_kind_on_account

# W4-PF-06 — Ingresos a cuenta sobre retribuciones en especie del trabajo y del capital mobiliario

Modela los dos *scopes* congelados por el Planner (`docs/wave4_backlog/pagos_a_cuenta.json`,
ticket `W4-PF-06`; artículos: RIRPF 102 y RIRPF 103). El módulo **no** reconstruye ningún tipo ni
ningún valor: los porcentajes llegan ya calculados de `Withholdings.EmploymentWithholdingRate` y de
`Withholdings.FixedWithholdings` (W1-18) como `decimal`, y el valor de la retribución en especie
entra determinado conforme al art. 43.1 LIRPF (`Employment_gross.InKindValuation`, W1-02). Lo que
aquí se calcula es la cuantía del ingreso a cuenta y si existe obligación de practicarlo.

Vigencia: ejercicio 2026. Los arts. 102 y 103 RIRPF se copian de
`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md`, la norma fijada en `sources/MANIFEST.json`. El
art. 43.1 LIRPF se copia de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` y el art. 101.4 LIRPF
de la instantánea pre2027
`sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md`, que es la redacción
vigente durante el ejercicio (`sources/README.md`, campo `use_for` del `MANIFEST`). No se
reproducen las notas editoriales de consolidación del BOE, que no son Derecho aplicable.

## Fuentes fijadas

- `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md` (BOE-A-2007-6820, commit `d21982c4b567d6ec3694c18ed93c3e5fbf1ad76d`) [RIRPF_439_2007]: artículos 102 y 103.
- `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764, commit `688dc2066620c95c604b1d2673bcc8e1b8c5386b`) [LIRPF_35_2006]: artículo 43.1.
- `sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md` (BOE-A-2006-20764, commit `42269705b9fe77b1a0287b361335ad251c6f0702`) [RIRPF_439_2007_PRE2027_A]: artículo 101.4 en su redacción vigente durante 2026.

## Real Decreto 439/2007 (RIRPF) — Artículo 102

1\. La cuantía del ingreso a cuenta que corresponda realizar por las retribuciones satisfechas en especie se calculará aplicando a su valor, determinado conforme a las reglas del artículo 43.1 de la Ley del Impuesto, y mediante la aplicación, en su caso, del procedimiento previsto en la disposición adicional segunda de este Reglamento, el tipo que corresponda de los previstos en el artículo 80 de este Reglamento.

2\. No existirá obligación de efectuar ingresos a cuenta respecto a las contribuciones satisfechas por los promotores de planes de pensiones, de planes de previsión social empresarial y de mutualidades de previsión social que reduzcan la base imponible.

## Real Decreto 439/2007 (RIRPF) — Artículo 103

1\. La cuantía del ingreso a cuenta que corresponda realizar por las retribuciones satisfechas en especie se calculará aplicando el porcentaje previsto en la sección 2.ª del capítulo II anterior al resultado de incrementar en un 20 por ciento el valor de adquisición o el coste para el pagador.

2\. Cuando la obligación de ingresar a cuenta tenga su origen en el ajuste secundario derivado de lo previsto en el artículo 18.11 de la Ley 27/2014, de 27 de noviembre, del Impuesto sobre Sociedades, constituirá la base del ingreso a cuenta la diferencia entre el valor convenido y el valor de mercado.

## Ley 35/2006 (LIRPF) — Artículo 43.1

1\. Con carácter general, las rentas en especie se valorarán por su valor normal en el mercado, con las siguientes especialidades:

## Ley 35/2006 (LIRPF) — Artículo 101.4

4\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos del capital mobiliario será del 19 por ciento. Dicho porcentaje será el 15 por ciento para los rendimientos del capital mobiliario procedentes de la propiedad intelectual cuando el contribuyente no sea el autor.

## Modelado

El art. 102.1 calcula la cuantía del ingreso a cuenta como el producto de dos datos que el
Reglamento no reconstruye aquí: el valor de la retribución en especie, determinado conforme a las
reglas del artículo 43.1 de la Ley (W1-02), y el tipo que corresponda de los previstos en el
artículo 80, que fija W1-18 y que el llamador elige entre `EmploymentWithholdingRate` y
`FixedWithholdings` según la renta de que se trate. La aplicación, en su caso, del procedimiento
previsto en la disposición adicional segunda es el acuerdo previo de valoración con la
Administración: un acto administrativo que fija el valor y que por tanto no se modela, sino que
entra ya incorporado a `payment_in_kind_value` (ADR 003 §4.2; ADR 028 §6.4).

El art. 102.2 es la **única** exclusión de la obligación de ingresar a cuenta en este capítulo: las
contribuciones satisfechas por los promotores de planes de pensiones, de planes de previsión social
empresarial y de mutualidades de previsión social que reduzcan la base imponible. Las tres figuras
comparten efecto y requisito y la ley las enumera sin graduarlas, así que entran como un solo
booleano y como una excepción etiquetada de la regla del art. 102.1, nunca como negación de la
condición base (`AGENTS.md` §1.2).

`payment_on_account_required` **no depende del importe** (ADR 028 §6.2). Con un valor de `$0.00` o
de `$0.01` la obligación subsiste y lo que vale cero es la cuantía, porque un ingreso a cuenta de
cero euros sigue siendo un ingreso a cuenta que se declara. El contraste lo da el art. 106 RIRPF,
que prevé la declaración negativa cuando, a pesar de haber satisfecho rentas sometidas a retención
o ingreso a cuenta, no hubiera procedido, por razón de su cuantía, la práctica de retención o
ingreso a cuenta alguno: un supuesto con obligación y sin importe.

El art. 103.1 toma como base el resultado de incrementar en un 20 por ciento el valor de adquisición
o el coste para el pagador y le aplica el porcentaje de la sección 2.ª del capítulo II anterior: el
19 por ciento del art. 101.4 LIRPF y su 15 por ciento para los rendimientos del capital mobiliario
procedentes de la propiedad intelectual cuando el contribuyente no sea el autor, que W1-18 fija en
`Withholdings.FixedWithholdings`. La magnitud que el precepto nombra es una sola —la cuantía del
ingreso a cuenta—, así que el incremento se arrastra en `decimal` (valor × 120 %) y la conversión a
`money` es única, en el importe (ADR 028 §6.1; ADR 003 §3.c.1 y §3.d.1; ADR 023 §1.2). El
intermedio no es un importe legal y por eso no puede ser `money`: redondear la base primero daría
`$18.02` donde la cadena completa da `$18.01`.

El art. 103.2 sustituye esa base cuando la obligación de ingresar a cuenta tenga su origen en el
ajuste secundario derivado del art. 18.11 de la Ley 27/2014: la base es entonces la diferencia entre
el valor convenido y el valor de mercado. Es una diferencia entre dos importes legales, el precepto
no la acota y no es una deducción en cuota, así que **conserva el signo** (ADR 028 §6.3 y §0.2;
ADR 003 §4.1; ADR 023 §2.1). El ajuste secundario lo calcula la LIS y su importe no se reconstruye
aquí: los dos valores entran como datos del llamador.

Ninguno de los dos artículos acota a cero el valor de la retribución ni la base: el módulo no
recorta ningún importe con `Money.max`, porque el precepto no contiene cláusula de no negatividad
(ADR 003 §4.1; ADR 023 §2.2; ADR 028 §0.2). Un valor negativo está fuera de dominio del llamador,
pero el módulo se limita a publicarlo con su signo en vez de inventar un suelo que la ley no fija.

Contrato de las entradas del llamador:

- `payment_in_kind_value`: valor de la retribución en especie determinado conforme al art. 43.1
  LIRPF (W1-02), ya con el acuerdo previo de valoración de la disposición adicional segunda si lo
  hay. Un importe negativo está fuera de dominio.
- `employment_withholding_rate`: fracción en `[0, 1]` del tipo del art. 80 RIRPF que corresponde a
  la renta (W1-18).
- `promoter_contribution_to_pension_plan_reducing_tax_base`: hecho del art. 102.2, es decir que la
  contribución del promotor reduzca la base imponible del contribuyente.
- `acquisition_value_or_cost_for_payer`: valor de adquisición o coste para el pagador del art.
  103.1, ya determinado.
- `movable_capital_withholding_rate`: fracción en `[0, 1]` del art. 101.4 LIRPF (19 por ciento, o
  15 por ciento para la propiedad intelectual cuando el contribuyente no es el autor), fijada por
  W1-18.
- `secondary_adjustment_under_article_18_11_lis`: hecho del art. 103.2, es decir que la obligación
  de ingresar a cuenta tenga su origen en el ajuste secundario del art. 18.11 LIS.
- `agreed_value` y `market_value`: valor convenido y valor de mercado del art. 103.2. Solo se
  consumen en la rama del apartado 2, de modo que el llamador puede traerlos a cero cuando la rama
  que aplica es la del apartado 1, y el valor de adquisición a cero cuando aplica la del apartado 2.

```catala-metadata
declaration scope PfEmploymentPaymentInKindOnAccount:
  # Art. 102.1 RIRPF: la cuantía del ingreso a cuenta es el resultado de aplicar al valor de la
  # retribución en especie, determinado conforme al art. 43.1 LIRPF, el tipo que corresponda de los
  # previstos en el art. 80 RIRPF. El tipo llega como entrada de
  # Withholdings.EmploymentWithholdingRate o de Withholdings.FixedWithholdings (W1-18).
  # `payment_on_account_required` no depende del importe: la única exclusión es la del art.
  # 102.2 y una cuantía que redondea a cero no extingue la obligación (ADR 028 §6.2).
  input payment_in_kind_value content money
  input employment_withholding_rate content decimal
  # Art. 102.2: no existe obligación de ingresar a cuenta por las contribuciones satisfechas por
  # los promotores de planes de pensiones, de planes de previsión social empresarial y de
  # mutualidades de previsión social que reduzcan la base imponible.
  input promoter_contribution_to_pension_plan_reducing_tax_base content boolean
  output payment_on_account_required content boolean
  output payment_on_account_amount content money

declaration scope PfMovableCapitalPaymentInKindOnAccount:
  # Art. 103.1 RIRPF: el porcentaje del art. 101.4 LIRPF sobre el resultado de incrementar en un 20
  # por ciento el valor de adquisición o el coste para el pagador. El porcentaje se consume de
  # Withholdings.FixedWithholdings (W1-18).
  input acquisition_value_or_cost_for_payer content money
  input movable_capital_withholding_rate content decimal
  # Art. 103.2: cuando la obligación nace del ajuste secundario del art. 18.11 LIS, la base es la
  # diferencia entre el valor convenido y el valor de mercado.
  input secondary_adjustment_under_article_18_11_lis content boolean
  input agreed_value content money
  input market_value content money
  # La base del art. 103.1 es el resultado de incrementar el valor en un 20 por ciento: un
  # intermedio de una sola cadena, que se arrastra en `decimal` para no redondear dos veces
  # (ADR 003 §3.c.1 y §3.d.1; ADR 023 §1.2; ADR 028 §6.1). La conversión a `money` es única, en
  # el importe.
  internal payment_on_account_base content decimal
  output payment_on_account_amount content money
```

## Implementación

### Retribuciones en especie del trabajo (`PfEmploymentPaymentInKindOnAccount`)

```catala
scope PfEmploymentPaymentInKindOnAccount:
  # Contrato de las entradas (ver «Modelado»): `payment_in_kind_value` es el valor del art. 43.1
  # LIRPF ya determinado (W1-02), `employment_withholding_rate` la fracción del art. 80 RIRPF
  # (W1-18) y el booleano el hecho del art. 102.2 sin transformar.

  # Art. 102.1 RIRPF: «La cuantía del ingreso a cuenta [...] se calculará aplicando a su valor [...]
  # el tipo que corresponda de los previstos en el artículo 80». La obligación nace del hecho de
  # satisfacer la retribución en especie: esta es la regla general del capítulo y no depende del
  # importe (ADR 028 §6.2).
  label payment_on_account_required_rule_art_102_1
  definition payment_on_account_required equals true

  # Art. 102.2 RIRPF: «No existirá obligación de efectuar ingresos a cuenta respecto a las
  # contribuciones satisfechas por los promotores de planes de pensiones, de planes de previsión
  # social empresarial y de mutualidades de previsión social que reduzcan la base imponible». Es la
  # única exclusión del precepto y entra como excepción etiquetada de la regla del art. 102.1, con
  # la condición positiva de la contribución y nunca con una negación de la regla base
  # (AGENTS.md §1.2; ADR 003 §4.3).
  label payment_on_account_exclusion_art_102_2
  exception payment_on_account_required_rule_art_102_1
  definition payment_on_account_required
  under condition promoter_contribution_to_pension_plan_reducing_tax_base
  consequence equals false

  # Art. 102.1 RIRPF: la cuantía es el producto del valor de la retribución por el tipo del art. 80.
  # Un único producto `money * decimal` con un solo redondeo al céntimo (ADR 003 §3.d), sin
  # intermedios que redondeen dos veces.
  label payment_on_account_amount_rule_art_102_1
  definition payment_on_account_amount equals
    payment_in_kind_value * employment_withholding_rate

  # Art. 102.2 RIRPF: sin obligación de ingresar a cuenta no hay cuantía que ingresar. La exclusión
  # se publica como importe cero y no como resta del valor, porque el precepto no configura una
  # retribución negativa sino la ausencia del ingreso a cuenta.
  label no_payment_on_account_amount_art_102_2
  exception payment_on_account_amount_rule_art_102_1
  definition payment_on_account_amount
  under condition promoter_contribution_to_pension_plan_reducing_tax_base
  consequence equals $0
```

### Retribuciones en especie del capital mobiliario (`PfMovableCapitalPaymentInKindOnAccount`)

```catala
scope PfMovableCapitalPaymentInKindOnAccount:
  # Contrato de las entradas (ver «Modelado»): `acquisition_value_or_cost_for_payer` es el valor de
  # adquisición o el coste para el pagador del art. 103.1, `movable_capital_withholding_rate` la
  # fracción del art. 101.4 LIRPF (W1-18), el booleano el hecho del art. 103.2 y `agreed_value` y
  # `market_value` los dos importes que el apartado 2 resta.

  # Art. 103.1 RIRPF: la base es «el resultado de incrementar en un 20 por ciento el valor de
  # adquisición o el coste para el pagador». El incremento se compone en `decimal` (valor × 120 %) y
  # no se convierte a `money` aquí: no es un importe que la ley mande declarar, sino el primer factor
  # de una cadena única (ADR 028 §6.1; ADR 003 §3.c.1 y §3.c.2; ADR 023 §1.2).
  label payment_on_account_base_rule_art_103_1
  definition payment_on_account_base equals
    (decimal of acquisition_value_or_cost_for_payer) * 120%

  # Art. 103.2 RIRPF: «constituirá la base del ingreso a cuenta la diferencia entre el valor
  # convenido y el valor de mercado». Sustituye la base del apartado 1 cuando la obligación nace del
  # ajuste secundario del art. 18.11 LIS, así que es excepción etiquetada de aquella y no una regla
  # hermana (ADR 003 §4.3). La diferencia se compone entre `decimal` para conservar el signo exacto:
  # el precepto no la acota y no es una deducción en cuota (ADR 028 §6.3 y §0.2; ADR 023 §2.1).
  label payment_on_account_base_secondary_adjustment_art_103_2
  exception payment_on_account_base_rule_art_103_1
  definition payment_on_account_base
  under condition secondary_adjustment_under_article_18_11_lis
  consequence equals
    (decimal of agreed_value) - (decimal of market_value)

  # Art. 103.1 RIRPF: la cuantía es el producto del porcentaje del art. 101.4 LIRPF por la base. La
  # cadena entera —incremento del 20 por ciento y tipo— se compone en `decimal` y se convierte a
  # `money` una sola vez (`$1.00 * …`), que es el único redondeo al céntimo (ADR 003 §3.d; ADR 028
  # §6.1). `(valor × 1,2 en money) × tipo` redondearía dos veces.
  definition payment_on_account_amount equals
    $1.00 * (payment_on_account_base * movable_capital_withholding_rate)
```
