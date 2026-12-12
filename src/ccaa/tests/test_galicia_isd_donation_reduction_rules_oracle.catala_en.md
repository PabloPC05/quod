> Using Galicia_isd_donation_reduction_rules

# Tests (Oracle) — W5-ISD-GA-01 Naturaleza propia, incompatibilidades y base de la reducción

Oracle ciego del ticket `W5-ISD-GA-01` (art. 8, apartados Uno y Dos, del Decreto Legislativo
1/2011 de Galicia, y art. 23 de la misma ley). Los valores esperados de este fichero están
deducidos **a mano** del texto fijado, con la aritmética escrita junto a cada caso, y no proceden de
ninguna ejecución del módulo (`AGENTS.md` §2, regla 2, y §5.2). Texto fijado:
`sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), artículos 8.Uno, 8.Dos y 23; texto auxiliar de
competencia: `sources/aux/2026/BOE-A-2009-20375.md` art. 48.1.a); texto estatal contrapuesto:
`sources/isd_29_1987/2026/BOE-A-1987-28141.md` art. 20.6. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave5_backlog/isd_donaciones.json`, con huella
`0d7f379bed754d6dc2d04b273b048a877c5acc84dc6d19a7f5a7b68dee14a971`.

## 1. El texto que fija el comportamiento

Artículo 8.Uno y 8.Dos, copiados literalmente del texto fijado:

Uno. Incompatibilidad de reducciones.

Las reducciones contempladas en este artículo son propias de la comunidad autónoma, siendo
incompatibles, para una misma adquisición, entre sí y con la aplicación de las reducciones reguladas
en la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones, o con las
consideradas en leyes especiales en relación con este impuesto siempre que hubiesen sido
establecidas en consideración a la naturaleza del bien objeto de aquellas.

Dos. Normas comunes.

1\. Las reducciones contempladas en este artículo no se aplicarán de oficio, habiendo de solicitarse
por el sujeto pasivo/contribuyente conforme a lo establecido en el artículo 23 de la presente ley.

2\. El porcentaje de reducción se aplicará sobre el resultado de deducir del valor del bien o derecho
el importe de las cargas y gravámenes que contempla el artículo 12 de la Ley 29/1987, de 18 de
diciembre, así como la parte proporcional del importe de las deudas que sean deducibles de acuerdo
con el artículo 17 de la misma ley, siempre que estos últimos se hubieran tenido en cuenta en la
fijación de la base imponible individual del causahabiente.

3\. El causahabiente no podrá hacer actos de disposición u operaciones societarias que, directa o
indirectamente, puedan dar lugar a una aminoración sustancial del valor de adquisición.

Artículo 23.Uno, en lo que alcanza a esta base (la renuncia y la no aplicación de oficio):

La ausencia de solicitud del beneficio fiscal dentro del plazo reglamentario de declaración o su no
aplicación en la autoliquidación se entenderá como una renuncia a la aplicación del mismo.

De ese texto salen las dos únicas magnitudes que el *scope* publica, con esta lectura:

| Salida | Regla deducida del texto | Artículo |
| :--- | :--- | :--- |
| `reduction_base` | `max($0.00, valor − cargas y gravámenes − parte proporcional de deudas deducibles)` | 8.Dos.2 (+ ADR 003 §4.1 para el suelo) |
| `regional_reductions_available` | `no (reducción estatal basada en la naturaleza del bien) y (solicitada por el obligado)` | 8.Uno y 8.Dos.1 (+ art. 23.Uno para la renuncia) |

## 2. Convenciones con las que se calculan los esperados

- **El suelo `$0` es del ADR 003 §4.1, no del BOE.** El art. 8.Dos.2 ordena «deducir» sin decir qué
  pasa si las cargas y las deudas superan el valor; una base liquidable negativa no existe en la
  Ley 29/1987, y el ADR 003 §4.1 manda suelo `$0` en toda deducción. El suelo se aplica **una sola
  vez, al final de la resta**, no a cada sumando: los tres sumandos son importes legales ya
  cuantificados por el llamador (art. 12 y art. 17 de la Ley 29/1987) y el que puede quedar sin
  sentido es el resultado.
- **La base no lleva producto ni división.** Es una resta de tres `money` con un `max`; no hay
  cadena que arrastrar en `decimal` (nota de redondeo de la especificación congelada: ADR 003
  §3.c.2). Cada resultado de este fichero es exacto al céntimo por construcción, así que el redondeo
  único del ADR 003 §3.d no interviene: un caso que difiera en un céntimo solo puede venir de una
  cadena de redondeos indebida.
- **Punto de frontera inferior del umbral `$0`.** El punto `u − 0.01` de un umbral de `$0` sería
  `-$0.01`, que no es una base liquidable; el umbral se prueba en `$0.00` y en `$0.01`, y el lado
  negativo del suelo se prueba con un **resultado** negativo (`$1,000.00` de valor menos
  `$1,000.01` de cargas), que sí es un caso real de la ley. `scripts/check_boundaries.py` documenta
  esa misma convención.
- **La puerta de la incompatibilidad mira la naturaleza del bien, no la existencia de una reducción
  estatal.** El art. 8.Uno condiciona la incompatibilidad con las reducciones de la Ley 29/1987 y
  con las de leyes especiales con la oración «siempre que hubiesen sido establecidas en
  consideración a la naturaleza del bien objeto de aquellas», que alcanza a todas ellas. El hecho
  entra como `state_reduction_based_on_asset_nature` (ADR 012 §9, decisión 3): es el caso del art.
  20.6 del ISD, que reduce por transmitir empresa familiar o participaciones, y **no** el de las
  reducciones estatales por parentesco del art. 20.2.a), que atienden a la relación con el causante
  y no a la naturaleza del bien.
- **La solicitud y la renuncia son la misma puerta.** El art. 8.Dos.1 remite al art. 23, y el art.
  23.Uno cierra el círculo: «la ausencia de solicitud … se entenderá como una renuncia». Un solo
  booleano, `reduction_requested_by_taxpayer`, cubre las dos caras.
- **La base se calcula aunque las reducciones no estén disponibles.** El art. 8.Dos.2 es una «norma
  común» que define la base de las reducciones del artículo; no dice que la base desaparezca cuando
  la reducción no se puede aplicar. Es la base que los *scopes* del 95 % (art. 8.Tres, ticket
  `W5-ISD-GA-02`) y del 99 % (art. 8.Cuatro, mismo ticket) consumen, y allí el porcentaje sigue
  siendo el que el texto fija. Los casos 22 y 23 fijan esa separación, y la contradicción posible
  queda anotada como duda en el cierre.
- **La «parte proporcional» de las deudas no se prorratea aquí.** El texto no da clave de reparto
  (ADR 012 §9, decisión 2 y ADR 003 §4.2); el importe ya prorrateado y ya comprobado contra la base
  imponible individual entra del llamador en `proportional_deductible_debts_amount`. Un valor `$0.00`
  de ese campo significa «no hay deudas deducibles o no se tuvieron en cuenta al fijar la base»,
  que es exactamente lo que dice la oración final del apartado 2.
- **La incompatibilidad «entre sí» no la resuelve el módulo.** El art. 8.Uno la declara, pero el
  texto no fija prelación entre las reducciones gallegas. El *scope* publica una sola
  disponibilidad para todo el artículo y la elección queda en el llamador (ADR 012 §9, decisión 3).
- Ningún caso usa listas ni fechas: las entradas del *scope* son dos booleanos y tres importes. La
  clase de entrada declarada por el ticket es `negative_money`, y sus evidencias son los casos 12 a
  15, con importes negativos literales en el valor del bien, en las cargas y en las deudas.

## 3. Frontera del umbral `$0` de la base (art. 8.Dos.2)

Aritmética: `base = max($0.00, V − C − D)` con `V` = `asset_or_right_value`, `C` =
`charges_and_encumbrances_amount` y `D` = `proportional_deductible_debts_amount`.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Base_Zero:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Base_Zero:
  # u del umbral $0: valor, cargas y deudas todos a cero. 0.00 − 0.00 − 0.00 = 0.00.
  # La base es exactamente $0.00 y el suelo no tiene nada que recortar.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $0.00
  definition result.charges_and_encumbrances_amount equals $0.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.reduction_base = $0.00
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Base_Zero_Plus_One_Cent:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Base_Zero_Plus_One_Cent:
  # u + 0.01 del umbral $0: 0.01 − 0.00 − 0.00 = 0.01. Es el primer céntimo que el suelo deja
  # pasar intacto; separa el suelo del valor nulo.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $0.01
  definition result.charges_and_encumbrances_amount equals $0.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.reduction_base = $0.01
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Base_Minus_One_Cent:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Base_Minus_One_Cent:
  # u − 0.01 del umbral $0, por el lado de la resta: 1,000.00 − 1,000.01 − 0.00 = -0.01.
  # El art. 8.Dos.2 dice «el resultado de deducir» y el ADR 003 §4.1 pone suelo $0.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $1,000.00
  definition result.charges_and_encumbrances_amount equals $1,000.01
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.reduction_base = $0.00
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Charges_Exceed_Value:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Charges_Exceed_Value:
  # Cargas muy por encima del valor: 1,000.00 − 2,500.00 − 0.00 = -1,500.00 → suelo $0.00.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $1,000.00
  definition result.charges_and_encumbrances_amount equals $2,500.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.reduction_base = $0.00
```

## 4. La resta de los dos sumandos del art. 8.Dos.2

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Charges_Only:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Charges_Only:
  # Solo cargas y gravámenes del art. 12 de la Ley 29/1987: 100,000.00 − 30,000.00 − 0.00
  # = 70,000.00.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $100,000.00
  definition result.charges_and_encumbrances_amount equals $30,000.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.reduction_base = $70,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Debts_Only:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Debts_Only:
  # Solo la parte proporcional de las deudas del art. 17: 100,000.00 − 0.00 − 25,500.50
  # = 74,499.50. El céntimo se conserva: no hay redondeo en una resta exacta.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $100,000.00
  definition result.charges_and_encumbrances_amount equals $0.00
  definition result.proportional_deductible_debts_amount equals $25,500.50
  assertion result.reduction_base = $74,499.50
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Charges_And_Debts:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Charges_And_Debts:
  # Los dos sumandos del apartado 2 a la vez: 250,000.00 − 10,000.00 − 40,000.00
  # = 200,000.00. Es la base sobre la que los scopes del 95 % y del 99 % aplican su porcentaje.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $250,000.00
  definition result.charges_and_encumbrances_amount equals $10,000.00
  definition result.proportional_deductible_debts_amount equals $40,000.00
  assertion result.reduction_base = $200,000.00
  assertion result.regional_reductions_available = true
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Deductions_Hit_Value_Exactly:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Deductions_Hit_Value_Exactly:
  # Cargas más deudas igualan el valor sin pasarse: 50,000.00 − 30,000.00 − 20,000.00 = 0.00.
  # La base toca el suelo por aritmética, no por recorte.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $50,000.00
  definition result.charges_and_encumbrances_amount equals $30,000.00
  definition result.proportional_deductible_debts_amount equals $20,000.00
  assertion result.reduction_base = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Deductions_Exceed_By_Cent:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Deductions_Exceed_By_Cent:
  # Cargas más deudas superan el valor en un céntimo: 50,000.00 − 30,000.00 − 20,000.01
  # = -0.01 → suelo $0.00. Es el caso que distingue redondear a cero de dejar pasar el negativo.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $50,000.00
  definition result.charges_and_encumbrances_amount equals $30,000.00
  definition result.proportional_deductible_debts_amount equals $20,000.01
  assertion result.reduction_base = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_No_Charges_No_Debts:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_No_Charges_No_Debts:
  # Sin cargas ni deudas la base es el valor del bien: 75,000.00 − 0.00 − 0.00 = 75,000.00.
  # Se usa 75.000 y no 60.000 para no rozar el límite del art. 8.Tres.b), que es de otro ticket.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $75,000.00
  definition result.charges_and_encumbrances_amount equals $0.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.reduction_base = $75,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Cents_Preserved:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Cents_Preserved:
  # Los céntimos de los tres operandos se conservan: 1,234.56 − 0.56 − 34.00 = 1,200.00.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $1,234.56
  definition result.charges_and_encumbrances_amount equals $0.56
  definition result.proportional_deductible_debts_amount equals $34.00
  assertion result.reduction_base = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Small_Value_Small_Deductions:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Small_Value_Small_Deductions:
  # Importes pequeños con los céntimos en los dos lados: 100.01 − 0.01 − 50.00 = 50.00.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $100.01
  definition result.charges_and_encumbrances_amount equals $0.01
  definition result.proportional_deductible_debts_amount equals $50.00
  assertion result.reduction_base = $50.00
```

## 5. `negative_money` — importes negativos literales

La clase de entrada declarada por el ticket es `negative_money`. Los cuatro casos siguientes usan
importes negativos literales: en el valor del bien (casos 12 y 15), en las cargas y en las deudas
(casos 13 y 14). En los dos últimos el art. 8.Dos.2 dice «deducir el importe», y deducir un importe
negativo es sumarlo; la aritmética se aplica literal, sin recortar el signo.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Negative_Asset_Value:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Negative_Asset_Value:
  # Valor negativo literal: -1,234.56 − 0.00 − 0.00 = -1,234.56 → suelo $0.00. Un valor
  # negativo no puede producir una base liquidable negativa (ADR 003 §4.1).
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals -$1,234.56
  definition result.charges_and_encumbrances_amount equals $0.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.reduction_base = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Negative_Asset_One_Cent:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Negative_Asset_One_Cent:
  # Valor de menos un céntimo: -0.01 − 0.00 − 0.00 = -0.01 → suelo $0.00. Es el simétrico
  # exacto del caso del umbral $0 del otro lado.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals -$0.01
  definition result.charges_and_encumbrances_amount equals $0.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.reduction_base = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Negative_Charges:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Negative_Charges:
  # Cargas negativas literales: deducir un importe negativo suma. 10,000.00 − (-500.00)
  # − 0.00 = 10,500.00.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $10,000.00
  definition result.charges_and_encumbrances_amount equals -$500.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.reduction_base = $10,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Negative_Debts:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Negative_Debts:
  # Deudas negativas literales: 10,000.00 − 0.00 − (-2,000.00) = 12,000.00.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $10,000.00
  definition result.charges_and_encumbrances_amount equals $0.00
  definition result.proportional_deductible_debts_amount equals -$2,000.00
  assertion result.reduction_base = $12,000.00
```

## 6. Disponibilidad de las reducciones — art. 8.Uno y art. 8.Dos.1

El art. 8.Uno declara la incompatibilidad con las reducciones de la Ley 29/1987 y de leyes
especiales «siempre que hubiesen sido establecidas en consideración a la naturaleza del bien objeto
de aquellas»: la puerta se cierra solo con esa clase de reducción estatal, y es un hecho del
llamador. El art. 8.Dos.1 cierra la otra puerta: las reducciones «no se aplicarán de oficio» y el
art. 23.Uno convierte la falta de solicitud en renuncia. Son las cuatro combinaciones de los dos
booleanos, con la misma base en todos los casos para que la diferencia solo pueda venir de las
puertas.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Available_No_State_Nature_Requested:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Available_No_State_Nature_Requested:
  # Sin reducción estatal basada en la naturaleza del bien y con solicitud del obligado: las
  # reducciones gallegas están disponibles. 100,000.00 − 30,000.00 − 0.00 = 70,000.00.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $100,000.00
  definition result.charges_and_encumbrances_amount equals $30,000.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.regional_reductions_available = true
  assertion result.reduction_base = $70,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Unavailable_Not_Requested:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Unavailable_Not_Requested:
  # Art. 8.Dos.1 y art. 23.Uno: no se aplican de oficio y la falta de solicitud es renuncia.
  # Misma base que el caso anterior: 70,000.00.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals false
  definition result.asset_or_right_value equals $100,000.00
  definition result.charges_and_encumbrances_amount equals $30,000.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.regional_reductions_available = false
  assertion result.reduction_base = $70,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Unavailable_State_Nature_Requested:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Unavailable_State_Nature_Requested:
  # Art. 8.Uno: la incompatibilidad es de la reducción, no de la solicitud. Aunque el obligado
  # la pida, no hay reducción gallega disponible. Base igual: 70,000.00.
  definition result.state_reduction_based_on_asset_nature equals true
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $100,000.00
  definition result.charges_and_encumbrances_amount equals $30,000.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.regional_reductions_available = false
  assertion result.reduction_base = $70,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Unavailable_Both_Gates:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Unavailable_Both_Gates:
  # Las dos puertas cerradas a la vez: reducción estatal atendiendo a la naturaleza del bien
  # (art. 20.6 del ISD) y falta de solicitud (art. 8.Dos.1). Base igual: 70,000.00.
  definition result.state_reduction_based_on_asset_nature equals true
  definition result.reduction_requested_by_taxpayer equals false
  definition result.asset_or_right_value equals $100,000.00
  definition result.charges_and_encumbrances_amount equals $30,000.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.regional_reductions_available = false
  assertion result.reduction_base = $70,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Available_With_State_Reduction_Not_On_Nature:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Available_With_State_Reduction_Not_On_Nature:
  # Una reducción estatal que no atiende a la naturaleza del bien —las del art. 20.2.a) del ISD,
  # por parentesco— no activa la incompatibilidad del art. 8.Uno: la puerta de la naturaleza del
  # bien es un hecho negativo y las reducciones gallegas siguen disponibles.
  # 300,000.00 − 50,000.00 − 50,000.00 = 200,000.00.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $300,000.00
  definition result.charges_and_encumbrances_amount equals $50,000.00
  definition result.proportional_deductible_debts_amount equals $50,000.00
  assertion result.regional_reductions_available = true
  assertion result.reduction_base = $200,000.00
```

## 7. Coherencia entre las dos salidas

La base del art. 8.Dos.2 es una definición geométrica (valor menos cargas y deudas) y la
disponibilidad del art. 8.Uno y 8.Dos.1 es una puerta jurídica. Ninguna de las dos deriva de la
otra: el caso 20 lo prueba por el lado de la base nula y el caso 21 por el lado de las dos puertas
cerradas con una base grande.

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Available_With_Zero_Base:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Available_With_Zero_Base:
  # Puertas abiertas con base nula: 0.00 − 0.00 − 0.00 = 0.00. El art. 8.Dos.1 y el art. 8.Uno
  # no condicionan la disponibilidad al importe; el porcentaje del 95 % o del 99 % dará cero al
  # aplicarse sobre esta base, pero eso lo resuelve el scope de cada reducción, no este.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $0.00
  definition result.charges_and_encumbrances_amount equals $0.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.regional_reductions_available = true
  assertion result.reduction_base = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Unavailable_With_Large_Base:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Unavailable_With_Large_Base:
  # Puertas cerradas con una base grande e intacta: 400,000.00 − 100,000.00 − 50,000.00
  # = 250,000.00. La base se calcula igual y la disponibilidad es falsa: son dos salidas
  # independientes y el llamador no debe confundir «no hay reducción» con «la base es cero».
  definition result.state_reduction_based_on_asset_nature equals true
  definition result.reduction_requested_by_taxpayer equals false
  definition result.asset_or_right_value equals $400,000.00
  definition result.charges_and_encumbrances_amount equals $100,000.00
  definition result.proportional_deductible_debts_amount equals $50,000.00
  assertion result.regional_reductions_available = false
  assertion result.reduction_base = $250,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Zero_Debts_Means_Not_Considered:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Zero_Debts_Means_Not_Considered:
  # La oración final del art. 8.Dos.2 («siempre que estos últimos se hubieran tenido en cuenta en
  # la fijación de la base imponible individual») llega ya comprobada por el llamador: deudas a
  # $0.00 significa que no se deducen. 180,000.00 − 20,000.00 − 0.00 = 160,000.00.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $180,000.00
  definition result.charges_and_encumbrances_amount equals $20,000.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.reduction_base = $160,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_Isd_Donation_Rules_Charges_Equal_Value_No_Debts:
  output result scope Galicia_isd_donation_reduction_rules.GaliciaIsdDonationReductionRules
scope Test_Oracle_Galicia_Isd_Donation_Rules_Charges_Equal_Value_No_Debts:
  # Las cargas solas consumen el valor: 60,000.00 − 60,000.00 − 0.00 = 0.00. Base nula por
  # aritmética con una sola de las deducciones del apartado 2.
  definition result.state_reduction_based_on_asset_nature equals false
  definition result.reduction_requested_by_taxpayer equals true
  definition result.asset_or_right_value equals $60,000.00
  definition result.charges_and_encumbrances_amount equals $60,000.00
  definition result.proportional_deductible_debts_amount equals $0.00
  assertion result.reduction_base = $0.00
  assertion result.regional_reductions_available = true
```
