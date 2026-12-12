> Using Lsc_losses_and_dissolution

# Tests de frontera — `Lsc_losses_and_dissolution` (W4-LSC-08, arts. 327 y 363 LSC)

Cubre la reducción obligatoria del artículo 327 —con el umbral de las dos terceras partes de la
cifra del capital y el ejercicio social transcurrido sin recuperación—, la causa de disolución por
pérdidas de la letra e) del artículo 363.1 con sus dos salvedades, y la de la letra f) del mismo
apartado con la suya.

Umbrales del backlog y cómo se prueban:

| Umbral | Precepto | Puntos probados |
| :--- | :--- | :--- |
| `$0` | art. 327 y art. 363.1.e) con patrimonio neto nulo o negativo | `$0.00`, `$0.01` y un patrimonio neto negativo |
| `1/2 del capital` | art. 363.1.e) | capital de `$100,000.00`: `$49,999.99`, `$50,000.00` y `$50,000.01` |
| `2/3 del capital` | art. 327 | capital de `$90,000.00`: `$59,999.99`, `$60,000.00` y `$60,000.01` |

Las dos fracciones se prueban sobre el importe que las produce: el umbral no es una cifra fija del
BOE sino una fracción de la cifra del capital, así que cada caso fija el capital y mueve el
patrimonio neto por los tres puntos de la frontera. El redondeo del umbral publicado se fija con un
capital cuyas dos terceras partes no son exactas (`$100,000.00` → `$66,666.67`), y la frontera se
comprueba además con ese capital, que es donde el importe redondeado y la comparación exacta podrían
separarse.

## 1. Artículo 327. Reducción obligatoria por pérdidas

```catala
# Art. 327: «por debajo de las dos terceras partes de la cifra del capital». Con un capital de
# `$90,000.00` el umbral es `$60,000.00` exactos, y `$60,000.01` ya no queda por debajo.
#[test]
declaration scope Test_W4LSC08_Dos_Tercios_Justo_Por_Encima:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_W4LSC08_Dos_Tercios_Justo_Por_Encima:
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $90,000.00
  definition result.net_assets equals $60,000.01
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $60,000.00
  assertion result.mandatory_capital_reduction_due = false

# Art. 327: el valor exacto de las dos terceras partes (`$60,000.00`) todavía no está «por debajo»,
# así que la reducción no es obligatoria aunque haya transcurrido el ejercicio social.
#[test]
declaration scope Test_W4LSC08_Dos_Tercios_Exacto:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_W4LSC08_Dos_Tercios_Exacto:
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $90,000.00
  definition result.net_assets equals $60,000.00
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $60,000.00
  assertion result.mandatory_capital_reduction_due = false

# Art. 327: un céntimo por debajo de las dos terceras partes ya deja el patrimonio neto «por debajo»
# y, con el ejercicio social transcurrido sin recuperación, la reducción es obligatoria.
#[test]
declaration scope Test_W4LSC08_Dos_Tercios_Justo_Por_Debajo:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_W4LSC08_Dos_Tercios_Justo_Por_Debajo:
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $90,000.00
  definition result.net_assets equals $59,999.99
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $60,000.00
  assertion result.mandatory_capital_reduction_due = true

# Art. 327: el precepto exige además «hubiere transcurrido un ejercicio social sin haberse
# recuperado el patrimonio neto». Sin ese hecho, el patrimonio neto por debajo de las dos terceras
# partes no obliga a reducir.
#[test]
declaration scope Test_W4LSC08_Dos_Tercios_Sin_Ejercicio_Transcurrido:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_W4LSC08_Dos_Tercios_Sin_Ejercicio_Transcurrido:
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $90,000.00
  definition result.net_assets equals $59,999.99
  definition result.financial_year_elapsed_without_recovery equals false
  assertion result.mandatory_capital_reduction_due = false

# Art. 327: «En la sociedad anónima». La misma pérdida en una sociedad de responsabilidad limitada
# no activa el precepto, aunque el umbral publicado sea el mismo.
#[test]
declaration scope Test_W4LSC08_Dos_Tercios_Sociedad_Limitada:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_W4LSC08_Dos_Tercios_Sociedad_Limitada:
  definition result.is_public_limited_company equals false
  definition result.share_capital equals $90,000.00
  definition result.net_assets equals $59,999.99
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $60,000.00
  assertion result.mandatory_capital_reduction_due = false

# Art. 327 con patrimonio neto nulo: `$0.00` está por debajo de las dos terceras partes del capital.
#[test]
declaration scope Test_W4LSC08_Dos_Tercios_Patrimonio_Neto_Cero:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_W4LSC08_Dos_Tercios_Patrimonio_Neto_Cero:
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $90,000.00
  definition result.net_assets equals $0.00
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_capital_reduction_due = true

# Art. 327 con patrimonio neto de un céntimo: el importe más pequeño que sigue por debajo del umbral.
#[test]
declaration scope Test_W4LSC08_Dos_Tercios_Patrimonio_Neto_Un_Centimo:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_W4LSC08_Dos_Tercios_Patrimonio_Neto_Un_Centimo:
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $90,000.00
  definition result.net_assets equals $0.01
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_capital_reduction_due = true

# Art. 327 con patrimonio neto negativo: las pérdidas pueden dejarlo por debajo de cero y el signo se
# conserva, así que el supuesto se cumple (ADR 023 §2).
#[test]
declaration scope Test_W4LSC08_Dos_Tercios_Patrimonio_Neto_Negativo:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_W4LSC08_Dos_Tercios_Patrimonio_Neto_Negativo:
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $90,000.00
  definition result.net_assets equals -$10,000.00
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_capital_reduction_due = true

# Art. 327 con dos terceras partes inexactas: `$100,000.00` da `$66,666.666…`, que el umbral
# publicado redondea a `$66,666.67`. `$66,666.67` no está por debajo de la fracción exacta.
#[test]
declaration scope Test_W4LSC08_Dos_Tercios_Umbral_Redondeado:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_W4LSC08_Dos_Tercios_Umbral_Redondeado:
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals $66,666.67
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $66,666.67
  assertion result.mandatory_capital_reduction_due = false

# Art. 327 con dos terceras partes inexactas, un céntimo por debajo del umbral publicado: la
# comparación exacta y el importe redondeado coinciden en que el supuesto se cumple.
#[test]
declaration scope Test_W4LSC08_Dos_Tercios_Umbral_Redondeado_Por_Debajo:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_W4LSC08_Dos_Tercios_Umbral_Redondeado_Por_Debajo:
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals $66,666.66
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $66,666.67
  assertion result.mandatory_capital_reduction_due = true
```

## 2. Artículo 363.1.e) — disolución por pérdidas

```catala
# Art. 363.1.e): «una cantidad inferior a la mitad del capital social». Con un capital de
# `$100,000.00` la mitad es `$50,000.00` y `$50,000.01` queda por encima, sin causa de disolución.
#[test]
declaration scope Test_W4LSC08_Mitad_Justo_Por_Encima:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_W4LSC08_Mitad_Justo_Por_Encima:
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals $50,000.01
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_threshold = $50,000.00
  assertion result.dissolution_by_losses_due = false

# Art. 363.1.e): la mitad exacta (`$50,000.00`) no es «inferior a la mitad», así que no hay causa de
# disolución.
#[test]
declaration scope Test_W4LSC08_Mitad_Exacta:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_W4LSC08_Mitad_Exacta:
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals $50,000.00
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_threshold = $50,000.00
  assertion result.dissolution_by_losses_due = false

# Art. 363.1.e): un céntimo por debajo de la mitad del capital ya es causa de disolución cuando
# ninguna de las dos salvedades del precepto concurre.
#[test]
declaration scope Test_W4LSC08_Mitad_Justo_Por_Debajo:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_W4LSC08_Mitad_Justo_Por_Debajo:
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals $49,999.99
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_threshold = $50,000.00
  assertion result.dissolution_by_losses_due = true

# Art. 363.1.e), primera salvedad: «a no ser que éste se aumente o se reduzca en la medida
# suficiente». Con el capital ya ajustado, la pérdida no disuelve la sociedad.
#[test]
declaration scope Test_W4LSC08_Mitad_Capital_Ajustado:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_W4LSC08_Mitad_Capital_Ajustado:
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals $49,999.99
  definition result.capital_modified_to_sufficient_amount equals true
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_by_losses_due = false

# Art. 363.1.e), segunda salvedad: «siempre que no sea procedente solicitar la declaración de
# concurso». Si procede el concurso, no concurre la causa de disolución por pérdidas.
#[test]
declaration scope Test_W4LSC08_Mitad_Concurso_Procedente:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_W4LSC08_Mitad_Concurso_Procedente:
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals $49,999.99
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals true
  assertion result.dissolution_by_losses_due = false

# Art. 363.1.e) con las dos salvedades a la vez: la cadena de excepciones no produce un `Conflict`
# y la causa no concurre (ADR 003 §4.3).
#[test]
declaration scope Test_W4LSC08_Mitad_Ambas_Salvedades:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_W4LSC08_Mitad_Ambas_Salvedades:
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals $49,999.99
  definition result.capital_modified_to_sufficient_amount equals true
  definition result.insolvency_proceedings_applicable equals true
  assertion result.dissolution_by_losses_due = false

# Art. 363.1.e) con patrimonio neto nulo: `$0.00` es inferior a la mitad del capital.
#[test]
declaration scope Test_W4LSC08_Mitad_Patrimonio_Neto_Cero:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_W4LSC08_Mitad_Patrimonio_Neto_Cero:
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals $0.00
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_by_losses_due = true

# Art. 363.1.e) con patrimonio neto de un céntimo: sigue siendo inferior a la mitad del capital.
#[test]
declaration scope Test_W4LSC08_Mitad_Patrimonio_Neto_Un_Centimo:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_W4LSC08_Mitad_Patrimonio_Neto_Un_Centimo:
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals $0.01
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_by_losses_due = true

# Art. 363.1.e) con patrimonio neto negativo: las pérdidas pueden dejarlo por debajo de cero y el
# signo se conserva (ADR 023 §2), así que la causa concurre.
#[test]
declaration scope Test_W4LSC08_Mitad_Patrimonio_Neto_Negativo:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_W4LSC08_Mitad_Patrimonio_Neto_Negativo:
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals -$50,000.00
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_threshold = $50,000.00
  assertion result.dissolution_by_losses_due = true
```

## 3. Artículo 363.1.f) — disolución por capital por debajo del mínimo legal

```catala
# Art. 363.1.f): «por debajo del mínimo legal». El capital igual al mínimo legal no es causa de
# disolución, porque «por debajo» es estricto (ADR 003 §1.1).
#[test]
declaration scope Test_W4LSC08_Capital_Minimo_Exacto:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_W4LSC08_Capital_Minimo_Exacto:
  definition result.share_capital equals $60,000.00
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.dissolution_by_capital_below_minimum_due = false

# Art. 363.1.f): un céntimo por debajo del mínimo legal ya es causa de disolución si la reducción no
# viene impuesta por una ley.
#[test]
declaration scope Test_W4LSC08_Capital_Minimo_Justo_Por_Debajo:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_W4LSC08_Capital_Minimo_Justo_Por_Debajo:
  definition result.share_capital equals $59,999.99
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.dissolution_by_capital_below_minimum_due = true

# Art. 363.1.f): un céntimo por encima del mínimo legal no es causa de disolución.
#[test]
declaration scope Test_W4LSC08_Capital_Minimo_Justo_Por_Encima:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_W4LSC08_Capital_Minimo_Justo_Por_Encima:
  definition result.share_capital equals $60,000.01
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.dissolution_by_capital_below_minimum_due = false

# Art. 363.1.f) con el capital a cero y un mínimo legal de un céntimo: el supuesto se cumple.
#[test]
declaration scope Test_W4LSC08_Capital_Cero_Minimo_Un_Centimo:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_W4LSC08_Capital_Cero_Minimo_Un_Centimo:
  definition result.share_capital equals $0.00
  definition result.minimum_share_capital equals $0.01
  definition result.consequence_of_legal_compliance equals false
  assertion result.dissolution_by_capital_below_minimum_due = true

# Art. 363.1.f) con el capital y el mínimo legal a cero: no hay reducción por debajo del mínimo.
#[test]
declaration scope Test_W4LSC08_Capital_Cero_Minimo_Cero:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_W4LSC08_Capital_Cero_Minimo_Cero:
  definition result.share_capital equals $0.00
  definition result.minimum_share_capital equals $0.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.dissolution_by_capital_below_minimum_due = false

# Art. 363.1.f), salvedad: «que no sea consecuencia del cumplimiento de una ley». La reducción
# impuesta por una ley no disuelve la sociedad aunque deje el capital por debajo del mínimo.
#[test]
declaration scope Test_W4LSC08_Capital_Minimo_Cumplimiento_De_Una_Ley:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_W4LSC08_Capital_Minimo_Cumplimiento_De_Una_Ley:
  definition result.share_capital equals $59,999.99
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals true
  assertion result.dissolution_by_capital_below_minimum_due = false

# Art. 363.1.f) con el capital en el mínimo legal y la salvedad activa: el supuesto no se cumple por
# la comparación, y la salvedad no cambia el resultado.
#[test]
declaration scope Test_W4LSC08_Capital_Minimo_Exacto_Cumplimiento_De_Una_Ley:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_W4LSC08_Capital_Minimo_Exacto_Cumplimiento_De_Una_Ley:
  definition result.share_capital equals $60,000.00
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals true
  assertion result.dissolution_by_capital_below_minimum_due = false
```
