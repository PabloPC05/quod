> Using Iva_cash_basis_scope

# Tests (Oracle) — W4-IVR-08 Régimen especial del criterio de caja: requisitos subjetivos, opción, exclusión y ámbito objetivo
(arts. 163 decies, 163 undecies y 163 duodecies LIVA; arts. 61 septies, 61 octies y 61 nonies RIVA)

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §5.2). Fuentes:

1. LIVA: `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (BOE-A-1992-28740, commit
   `0867881142a53c353d9a33b19995bfa3eec1d349`), art. 163 decies (líneas 5813-5827), art. 163 undecies
   (5829-5833) y art. 163 duodecies (5835-5855).
2. RIVA: `sources/liva_37_1992/2026/BOE-A-1992-28925.md` (BOE-A-1992-28925, commit
   `4e90a689cede4a4fd9acced448678cc731698503`), art. 61 septies (2542-2548), art. 61 octies
   (2550-2556) y art. 61 nonies (2558-2568).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`b3c44739d9c0eec872d0538ab96733e06c57ddce0411ade88561c9056ed6be70`. El ticket tiene dos *scopes*:

- `IvaCashBasisApplicability` — seis entradas, tres internas y dos salidas (`exclusion_causes` y
  `applicable`); probado en §1 a §6.
- `IvaCashBasisObjectiveScope` — dos entradas y una salida (`operation_covered_by_the_regime`);
  probado en §7.

Todos los escenarios se declaran con el prefijo `Test_Oracle_Iva_Cash_Basis_Scope_`, que es el
prefijo de este ticket y de ningún otro.

## 0. Contrato de lectura de los arts. 163 decies a 163 duodecies y reglas de contraste

### 0.1 La situación base

Los escenarios que no dicen otra cosa parten siempre de la misma situación: un sujeto pasivo que
reúne los requisitos subjetivos del art. 163 decies, ha optado por el régimen y no ha renunciado.

| Entrada | Valor base | Precepto |
| :--- | :--- | :--- |
| `prior_year_operations_volume` | `$0.00` | art. 163 decies.uno y RIVA 61 nonies, párrafo primero |
| `activity_started_in_the_prior_year` | `false` | art. 163 decies.dos; RIVA 61 nonies, párrafo segundo |
| `activity_not_started_before_the_current_year` | `false` | art. 163 decies.tres |
| `cash_collections_from_the_same_recipient` | `$0.00` | art. 163 decies.cinco; RIVA 61 nonies, párrafo tercero |
| `opted_for_the_regime` | `true` | art. 163 undecies; RIVA 61 septies.1 |
| `renounced_the_regime` | `false` | art. 163 undecies; RIVA 61 octies |

La situación base espera `exclusion_causes = []` y `applicable = true`, y así se fija en §1.1
(`$0.00`) y §1.2 (`$0.01`): el importe `$0.00` es el mínimo legal del volumen de operaciones y
`$0.01` el primer importe positivo, que es la única frontera inferior que el texto permite —no hay
volumen de operaciones negativo que el BOE contemple como base de comparación, y por eso `$0` se
prueba en `$0` y en `$0.01` y no en `-$0.01` (AGENTS.md §3; `scripts/check_boundaries.py`).

### 0.2 Los dos umbrales en dinero y la clase «supere»

| Magnitud | Precepto | Umbral | Condición literal del BOE |
| :--- | :--- | ---: | :--- |
| Volumen de operaciones del año natural anterior | art. 163 decies.uno; RIVA 61 nonies, párrafo primero | $2,000,000.00 | «cuyo volumen de operaciones durante el año natural anterior **no haya superado** los 2.000.000 de euros» y «quedarán excluidos … cuando su volumen de operaciones durante el año natural **haya superado** los 2.000.000 euros» |
| Cobros en efectivo de un mismo destinatario durante el año natural | art. 163 decies.cinco; RIVA 61 nonies, párrafo tercero | $100,000.00 | «cuyos cobros en efectivo respecto de un mismo destinatario durante el año natural **superen** la cuantía que se determine reglamentariamente», concretada por el Reglamento en «**supere** la cuantía de 100.000 euros» |

Los dos verbos son de superación estricta, no de alcance: el art. 163 decies.uno concede el régimen
a quien «no haya superado» el umbral y los dos preceptos que excluyen lo hacen «cuando … haya
superado» / «supere». Es la misma lectura que el ADR 003 §1.1 hace de la pareja «no supere U» /
«supere U»: en el importe exacto del umbral no hay causa de exclusión. Por eso cada umbral se prueba
en `u - $0.01` (no supera), en `u` (no supera) y en `u + $0.01` (supera), y la diferencia entre `u`
y `u + $0.01` es todo el contraste de la frontera.

Los dos importes son legales y se comparan en `money`, sin porcentaje (ADR 003 §3.b). El
`scope` no calcula ningún importe compuesto —solo compara y clasifica—, de modo que la regla de
redondeo único del ADR 003 §3.d no se activa y **ningún valor esperado de este fichero depende de un
redondeo**: las fronteras se fijan con literales de céntimo, no con un cálculo.

### 0.3 El único umbral en años: el período mínimo de la renuncia

`renunciation_minimum_years` es una constante interna del precepto —art. 163 undecies: «Esta renuncia
tendrá una validez mínima de 3 años»; el RIVA 61 octies, párrafo segundo: «La renuncia tendrá efectos
para un periodo mínimo de tres años»— y su valor esperado es exactamente `3`. Al ser interna no se
puede fijar ni leer desde un escenario de test: se contrasta aquí y en la auditoría, y su efecto
observable lo recoge §4. Este ticket no tiene escala de impuesto ni tipos, así que no hay columna
«cuota íntegra» de cuadro del BOE que cerrar.

### 0.4 Convenciones de modelado que valen para todos los escenarios

- **La renuncia se publica como `NoOptionForTheRegime`.** Los tres constructores de
  `IvaCashBasisExclusionCause` son `PriorYearOperationsVolumeExceeded`,
  `CashCollectionsFromTheSameRecipientExceeded` y `NoOptionForTheRegime`. El texto legal separa dos
  planos: el art. 163 decies regula los **requisitos subjetivos** y el art. 163 undecies la **opción**
  («podrá aplicarse por los sujetos pasivos que cumplan los requisitos … **y opten** por su aplicación.
  La opción se entenderá prorrogada salvo renuncia»). Los dos primeros constructores son las dos
  circunstancias del art. 163 decies; el tercero es la falta de opción del art. 163 undecies, y **la
  renuncia cae dentro de él**: la opción es requisito del precepto y la renuncia es el acto que impide
  que se entienda prorrogada, de modo que quien renuncia no tiene opción vigente (ADR 027 §3.2). Un
  `applicable = false` con la lista vacía afirmaría a la vez que nada impide aplicar el régimen y que
  no se aplica, y esa contradicción es la que la tercera variante existe para evitar. Por eso §4.3 y
  §4.4 fijan la lista completa y no solo el efecto en `applicable`.
- **Los dos hechos temporales del art. 163 decies son dato del llamador.** La elevación al año del
  apartado dos y el inicio de actividad en el año en curso del apartado tres no son cálculos del
  `scope`: el llamador entrega el volumen ya elevado al año y los dos booleanos como hechos. Por eso
  §5.1 y §5.2 fijan que la elevación al año **no mueve el umbral** —el techo sigue siendo
  `$2,000,000.00`— y §5.4 fija el efecto del apartado tres, que no es un techo sino una habilitación:
  sin actividad en el año natural anterior no hay volumen que superar.
- **La exclusión del RIVA 61 nonies mira el año natural y produce efecto en el siguiente.** El
  llamador entrega el volumen del año que se juzga (§10.2).
- **`exclusion_causes` no se ordena por el BOE sino por la enumeración.** El texto legal numera las
  circunstancias (art. 163 decies.uno y .cinco) sin fijar orden de lista; §3 fija el orden de la
  enumeración congelada, que coincide con el del precepto.
- **La lista es la única forma de observar las internas.** `operations_volume_limit` y
  `cash_collections_limit` valen `$2,000,000.00` y `$100,000.00` (ADR 015 §8: la RIVA sí está en
  `sources/`, así que la remisión del art. 163 decies.cinco se resuelve dentro del modelo y la cifra
  es constante interna, no entrada) y se contrastan con el céntimo anterior y posterior (§1 y §2).

## 1. Requisito subjetivo: el volumen de operaciones — umbral $2,000,000.00

Art. 163 decies.uno: «Podrán aplicar el régimen especial del criterio de caja los sujetos pasivos del
Impuesto cuyo volumen de operaciones durante el año natural anterior no haya superado los 2.000.000 de
euros»; el RIVA 61 nonies, párrafo primero, lo lee desde la exclusión: «quedarán excluidos del mismo
cuando su volumen de operaciones durante el año natural haya superado los 2.000.000 euros».

| `prior_year_operations_volume` | `exclusion_causes` | `applicable` |
| ---: | :--- | :--- |
| `$0.00` | `[]` | `true` |
| `$0.01` | `[]` | `true` |
| `$1,999,999.99` | `[]` | `true` |
| `$2,000,000.00` | `[]` | `true` |
| `$2,000,000.01` | `[PriorYearOperationsVolumeExceeded]` | `false` |

### 1.1 Volumen de operaciones `$0.00`

Ningún volumen de operaciones: cumple el «no haya superado» del art. 163 decies.uno sin más
comentario. `exclusion_causes = []` y `applicable = true`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_volume_zero:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_volume_zero:
  definition result.prior_year_operations_volume equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

### 1.2 Volumen de operaciones `$0.01`

El primer importe positivo de la escala de la frontera inferior: sigue sin superar el techo.
`exclusion_causes = []` y `applicable = true`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_volume_001:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_volume_001:
  definition result.prior_year_operations_volume equals $0.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

### 1.3 Volumen de operaciones `$1,999,999.99` (`u - $0.01`)

Un céntimo por debajo del techo: 2.000.000,00 − 0,01 = 1.999.999,99 euros, que «no ha superado» los
2.000.000 del art. 163 decies.uno. Ninguna causa, `applicable = true`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_volume_1999999_99:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_volume_1999999_99:
  definition result.prior_year_operations_volume equals $1,999,999.99
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

### 1.4 Volumen de operaciones `$2,000,000.00` (el umbral exacto)

El importe exacto del umbral **no** es causa de exclusión: el art. 163 decies.uno pide que el volumen
«no haya superado» los 2.000.000 y aquí no los supera, los iguala; el RIVA 61 nonies excluye solo
«cuando … haya superado». `exclusion_causes = []` y `applicable = true`. Este es el caso que fija la
lectura estricta de la frontera y el que un módulo que use `>=` rompe.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_volume_2000000_00:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_volume_2000000_00:
  definition result.prior_year_operations_volume equals $2,000,000.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

### 1.5 Volumen de operaciones `$2,000,000.01` (`u + $0.01`)

Un céntimo por encima (2.000.000,01): el volumen «ha superado» los 2.000.000 euros del RIVA 61
nonies, párrafo primero, y del art. 163 decies.uno leído a contrario. Causa
`PriorYearOperationsVolumeExceeded`, lista de un solo elemento y `applicable = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_volume_2000000_01:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_volume_2000000_01:
  definition result.prior_year_operations_volume equals $2,000,000.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = [PriorYearOperationsVolumeExceeded]
  assertion result.applicable = false
```

## 2. Requisito subjetivo: los cobros en efectivo — umbral $100,000.00

Art. 163 decies.cinco: «Quedarán excluidos del régimen de caja los sujetos pasivos cuyos cobros en
efectivo respecto de un mismo destinatario durante el año natural superen la cuantía que se determine
reglamentariamente»; el RIVA 61 nonies, párrafo tercero, concreta la cifra: «cuyos cobros en efectivo
respecto de un mismo destinatario durante el año natural supere la cuantía de 100.000 euros». La
entrada es un importe de efectivo y no el volumen de operaciones, así que se prueba por separado para
que el modelo no confunda los dos techos.

| `cash_collections_from_the_same_recipient` | `exclusion_causes` | `applicable` |
| ---: | :--- | :--- |
| `$0.00` | `[]` | `true` |
| `$0.01` | `[]` | `true` |
| `$99,999.99` | `[]` | `true` |
| `$100,000.00` | `[]` | `true` |
| `$100,000.01` | `[CashCollectionsFromTheSameRecipientExceeded]` | `false` |

### 2.1 Cobros `$0.00` y `$0.01`, sin volumen de operaciones

Dos escenarios del extremo inferior del umbral: ningún cobro en efectivo y un céntimo de cobro. En
los dos, el volumen se deja en `$0.00` y solo se mueve el efectivo, para que la causa observada no
pueda venir del otro techo.

Ningún cobro en efectivo: `exclusion_causes = []` y `applicable = true`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_cash_zero:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_cash_zero:
  definition result.prior_year_operations_volume equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

Un céntimo de cobro en efectivo de un mismo destinatario: sigue muy por debajo de los 100.000 euros
del RIVA 61 nonies, párrafo tercero. `exclusion_causes = []` y `applicable = true`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_cash_001:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_cash_001:
  definition result.prior_year_operations_volume equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.01
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

### 2.2 Cobros `$99,999.99` (`u - $0.01`)

100.000,00 − 0,01 = 99.999,99 euros de efectivo de un mismo destinatario: no «supere la cuantía de
100.000 euros». Ninguna causa, `applicable = true`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_cash_99999_99:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_cash_99999_99:
  definition result.prior_year_operations_volume equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $99,999.99
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

### 2.3 Cobros `$100,000.00` (el umbral exacto)

El importe exacto de la cifra reglamentaria no excluye: el RIVA 61 nonies, párrafo tercero, excluye a
quien sus cobros «supere la cuantía de 100.000 euros», y quien cobra exactamente 100.000 euros no la
supera. `exclusion_causes = []` y `applicable = true`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_cash_100000_00:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_cash_100000_00:
  definition result.prior_year_operations_volume equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $100,000.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

### 2.4 Cobros `$100,000.01` (`u + $0.01`)

100.000,01 euros de efectivo del mismo destinatario: la cifra del RIVA 61 nonies queda superada.
Causa `CashCollectionsFromTheSameRecipientExceeded` —una sola, porque el volumen de operaciones sigue
en `$0.00`— y `applicable = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_cash_100000_01:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_cash_100000_01:
  definition result.prior_year_operations_volume equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $100,000.01
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = [CashCollectionsFromTheSameRecipientExceeded]
  assertion result.applicable = false
```

## 3. Contenido y orden de la lista cuando concurren varias causas

El art. 163 decies no ordena sus circunstancias porque no las enumera: las separa en apartados (uno,
el volumen; cinco, el efectivo) y el art. 163 undecies añade la falta de opción. El orden natural de
la lista de salida es el de la enumeración congelada
—`PriorYearOperationsVolumeExceeded`, `CashCollectionsFromTheSameRecipientExceeded`,
`NoOptionForTheRegime`—, que es además el del texto: el techo del apartado uno, la exclusión del
apartado cinco y la condición de la opción del art. 163 undecies. Los dos escenarios de esta sección
lo fijan, uno con dos causas y otro con las tres.

Volumen en `$2,000,000.01` y efectivo en `$100,000.01`, con opción vigente: las dos causas de los
apartados uno y cinco, en ese orden, y `applicable = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_both_limits_exceeded:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_both_limits_exceeded:
  definition result.prior_year_operations_volume equals $2,000,000.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $100,000.01
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = [PriorYearOperationsVolumeExceeded; CashCollectionsFromTheSameRecipientExceeded]
  assertion result.applicable = false
```

Supuesto de estrés con las tres causas a la vez: los dos umbrales un céntimo por encima y el sujeto
sin haber optado por el régimen. La lista esperada es la enumeración completa en su orden declarado y
`applicable = false`. Es el escenario que fija el orden y el contenido de la salida cuando no hay una
sola causa.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_all_causes_concurrently:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_all_causes_concurrently:
  definition result.prior_year_operations_volume equals $2,000,000.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $100,000.01
  definition result.opted_for_the_regime equals false
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = [PriorYearOperationsVolumeExceeded; CashCollectionsFromTheSameRecipientExceeded; NoOptionForTheRegime]
  assertion result.applicable = false
```

## 4. La opción y la renuncia: art. 163 undecies y arts. 61 septies y 61 octies RIVA

El art. 163 undecies exige dos cosas: cumplir los requisitos del artículo anterior y «opt[ar] por su
aplicación en los términos que se establezcan reglamentariamente», añadiendo que «La opción se
entenderá prorrogada salvo renuncia, que se efectuará en las condiciones que reglamentariamente se
establezcan. Esta renuncia tendrá una validez mínima de 3 años». El RIVA 61 septies.1 fija la forma y
el momento de la opción —declaración de comienzo de la actividad o mes de diciembre anterior— y su
prórroga automática; el RIVA 61 octies fija la forma de la renuncia —declaración censal en diciembre—
y su efecto mínimo de tres años.

### 4.1 Opción vigente: el régimen se aplica

Opta por el régimen, no renuncia y no concurre ninguna circunstancia de exclusión: `exclusion_causes =
[]` y `applicable = true`. Es la situación base de §1.1, aquí con los dos importes al mínimo legal.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_option_in_force:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_option_in_force:
  definition result.prior_year_operations_volume equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

### 4.2 Sin opción: causa `NoOptionForTheRegime`

No ha optado por el régimen (`opted_for_the_regime` a `false`) y no renunció —porque para renunciar
hay que haber optado y estar en el régimen—: el art. 163 undecies no permite aplicar el régimen a
quien no opta. La lista lleva exactamente `NoOptionForTheRegime`, que es el tercer constructor de la
enumeración, y `applicable = false`. Los dos importes se dejan en `$0.00` para que la causa observada
no pueda venir de un umbral.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_not_opted:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_not_opted:
  definition result.prior_year_operations_volume equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals false
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = [NoOptionForTheRegime]
  assertion result.applicable = false
```

### 4.3 Renuncia: `[NoOptionForTheRegime]` y `applicable = false`

Renuncia al régimen con la opción ejercitada con anterioridad y sin que concurra ninguna circunstancia
del art. 163 decies. El art. 163 undecies dice que «La opción se entenderá prorrogada salvo renuncia»:
con la renuncia la prórroga no opera y el régimen no se aplica. El RIVA 61 octies confirma el efecto
(«La renuncia tendrá efectos para un periodo mínimo de tres años»).

La lista esperada es exactamente `[NoOptionForTheRegime]`. El art. 163 undecies hace de la opción un
**requisito** del régimen («que cumplan los requisitos establecidos en el artículo anterior **y opten**
por su aplicación») y de la prórroga una presunción que la renuncia destruye: sin opción vigente no
hay régimen, y el constructor nombra justamente ese estado (ADR 027 §3.2). Los dos importes se dejan en
`$0.00` para que las causas de los apartados uno y cinco no puedan nacer, de modo que el único elemento
posible de la lista es el tercero.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_renunciation_alone:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_renunciation_alone:
  definition result.prior_year_operations_volume equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals true
  assertion result.exclusion_causes = [NoOptionForTheRegime]
  assertion result.applicable = false
```

### 4.4 Renuncia con el techo de operaciones superado

Renuncia y volumen del año anterior en `$2,000,000.01`, un céntimo por encima del techo del art. 163
decies.uno; el efectivo se queda en `$0.00`. Concurren las dos causas, y su orden es el de la
enumeración congelada —`PriorYearOperationsVolumeExceeded`, `CashCollectionsFromTheSameRecipientExceeded`
y `NoOptionForTheRegime`, que es además el del texto: primero el requisito subjetivo del art. 163
decies, después la condición de la opción del art. 163 undecies—, de modo que la lista esperada es
`[PriorYearOperationsVolumeExceeded; NoOptionForTheRegime]` (ADR 027 §3.4.3) y `applicable = false`.

Es el escenario que distingue las dos causas independientes entre sí: el techo del apartado uno mira el
volumen entregado y la renuncia mira la opción, así que una lista con una sola de las dos está a la
mitad del texto.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_renunciation_with_volume_exceeded:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_renunciation_with_volume_exceeded:
  definition result.prior_year_operations_volume equals $2,000,000.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals true
  assertion result.exclusion_causes = [PriorYearOperationsVolumeExceeded; NoOptionForTheRegime]
  assertion result.applicable = false
```

### 4.5 Renuncia con el techo de efectivo superado

Renuncia y cobros en efectivo de un mismo destinatario en `$100,000.01`, un céntimo por encima de la
cifra del RIVA 61 nonies, párrafo tercero; el volumen se queda en `$0.00`. Es el simétrico de §4.4 para
la segunda causa del art. 163 decies: la lista esperada es
`[CashCollectionsFromTheSameRecipientExceeded; NoOptionForTheRegime]`, con el tercer constructor
**detrás** del segundo porque la enumeración congelada lo declara en tercer lugar, y `applicable =
false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_renunciation_with_cash_exceeded:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_renunciation_with_cash_exceeded:
  definition result.prior_year_operations_volume equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $100,000.01
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals true
  assertion result.exclusion_causes = [CashCollectionsFromTheSameRecipientExceeded; NoOptionForTheRegime]
  assertion result.applicable = false
```

### 4.6 Renuncia con el volumen en el umbral exacto

Renuncia y volumen de `$2,000,000.00` exactos. El importe no supera el techo —el art. 163 decies.uno
solo concede el régimen a quien «no haya superado» los 2.000.000 y el RIVA 61 nonies excluye «cuando …
haya superado»—, así que la única causa es la falta de opción que la renuncia produce: lista
`[NoOptionForTheRegime]` y `applicable = false`. El escenario cruza las dos reglas de §1.4 y §4.3 en un
mismo caso: el umbral exacto no excluye (§1.4) y la renuncia sí (§4.3), y el resultado es una lista de
un solo elemento, no de dos.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_renunciation_with_volume_at_limit:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_renunciation_with_volume_at_limit:
  definition result.prior_year_operations_volume equals $2,000,000.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals true
  assertion result.exclusion_causes = [NoOptionForTheRegime]
  assertion result.applicable = false
```

## 5. Los dos hechos temporales del art. 163 decies: elevación al año y habilitación del año en curso

El apartado dos manda que, cuando el sujeto pasivo «hubiera iniciado la realización de actividades
empresariales o profesionales en el año natural anterior, el importe del volumen de operaciones deberá
elevarse al año», y el RIVA 61 nonies, párrafo segundo, lo repite. La elevación al año es una operación
sobre el importe que **el llamador** entrega ya elevado, así que no mueve la cifra: el techo sigue
siendo `$2,000,000.00` y §5.1 y §5.2 lo fijan con el booleano activo, en el importe exacto y un céntimo
por encima.

El apartado tres es otra cosa: «Cuando el sujeto pasivo no hubiera iniciado la realización de
actividades empresariales o profesionales en el año natural anterior, podrá aplicar este régimen
especial en el año natural en curso». El requisito del apartado uno se mide sobre el volumen del **año
natural anterior**, y quien no tenía actividad ese año no tiene volumen que superar: la habilitación
del apartado tres no convive con una causa de exclusión por volumen, y §5.4 lo fija con un importe por
encima del techo.

### 5.1 Actividad iniciada el año anterior, volumen en el umbral exacto

`activity_started_in_the_prior_year` a `true` con el volumen exactamente en `$2,000,000.00`: el techo
no baja ni sube por la elevación al año, que ya viaja dentro del importe. `exclusion_causes = []` y
`applicable = true`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_started_in_prior_year_at_limit:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_started_in_prior_year_at_limit:
  definition result.prior_year_operations_volume equals $2,000,000.00
  definition result.activity_started_in_the_prior_year equals true
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

### 5.2 Actividad iniciada el año anterior, volumen superado

El mismo hecho con el volumen en `$2,000,000.01`: la elevación al año no deja de ser un importe y
supera el techo. `exclusion_causes = [PriorYearOperationsVolumeExceeded]` y `applicable = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_started_in_prior_year_over_limit:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_started_in_prior_year_over_limit:
  definition result.prior_year_operations_volume equals $2,000,000.01
  definition result.activity_started_in_the_prior_year equals true
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = [PriorYearOperationsVolumeExceeded]
  assertion result.applicable = false
```

### 5.3 Actividad no iniciada antes del año en curso

`activity_not_started_before_the_current_year` a `true` con el volumen a `$0.00`: el apartado tres
permite aplicar el régimen en el año natural en curso, y con la opción ejercitada no hay nada que
excluir. `exclusion_causes = []` y `applicable = true`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_not_started_before_current_year:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_not_started_before_current_year:
  definition result.prior_year_operations_volume equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals true
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

### 5.4 Actividad no iniciada antes del año en curso, con un importe por encima del techo

Art. 163 decies.tres: quien «no hubiera iniciado la realización de actividades empresariales o
profesionales en el año natural anterior, podrá aplicar este régimen especial en el año natural en
curso». El requisito del apartado uno se mide sobre el volumen del año natural anterior y este sujeto
no tenía actividad en él, de modo que la cifra que el llamador entregue no puede generar la causa del
apartado uno: `exclusion_causes = []` y `applicable = true`. El importe se pone en `$2,000,000.01`
—un céntimo por encima del techo— precisamente para que un modelo que compare el importe sin mirar el
hecho del apartado tres quede en rojo.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_not_started_before_current_year_over_limit:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_not_started_before_current_year_over_limit:
  definition result.prior_year_operations_volume equals $2,000,000.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals true
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

## 6. Importes negativos: `negative_money`

Ninguno de los dos preceptos contempla importes negativos, y el `scope` los recibe como `money` sin
precondición. La lectura literal es la única posible: un importe negativo **no supera** un techo
positivo —la comparación «ha superado los 2.000.000 euros» y «supere la cuantía de 100.000 euros» es
falsa para cualquier importe negativo—, así que no nace ninguna causa, el signo del importe se
conserva sin tocarlo (ADR 023 §2: un importe negativo conserva su signo, no se le pone suelo `$0`) y
`applicable = true`. Los tres escenarios usan literales negativos, que es la evidencia que exige la
clase de borde `negative_money`.

Volumen de operaciones negativo de `-$1,234.56`: no supera el techo de 2.000.000 euros.
`exclusion_causes = []` y `applicable = true`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_negative_volume:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_negative_volume:
  definition result.prior_year_operations_volume equals -$1,234.56
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

Cobros en efectivo negativos de `-$0.01`: tampoco superan los 100.000 euros del RIVA 61 nonies,
párrafo tercero. `exclusion_causes = []` y `applicable = true`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_negative_cash:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_negative_cash:
  definition result.prior_year_operations_volume equals $0.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals -$0.01
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

Volumen de `-$2,000,000.01`: el importe negativo es, en magnitud, un céntimo mayor que el techo, pero
la comparación del texto legal es sobre el importe con su signo —«haya superado los 2.000.000 euros»—,
que sigue siendo falsa. Es el caso que distingue una comparación de una comparación sobre el valor
absoluto: la lista queda vacía y `applicable = true`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_negative_volume_beyond_limit_in_magnitude:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_Oracle_Iva_Cash_Basis_Scope_negative_volume_beyond_limit_in_magnitude:
  definition result.prior_year_operations_volume equals -$2,000,000.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

## 7. Ámbito objetivo: `IvaCashBasisObjectiveScope` (art. 163 duodecies)

Art. 163 duodecies.uno: «El régimen especial del criterio de caja podrá aplicarse por los sujetos
pasivos a que se refiere el artículo 163 decies a las operaciones que se entiendan realizadas en el
territorio de aplicación del Impuesto. El régimen especial del criterio de caja se referirá a todas
las operaciones realizadas por el sujeto pasivo sin perjuicio de lo establecido en el apartado
siguiente de este artículo». El apartado dos enumera las seis operaciones excluidas, y el RIVA 61
septies.2 precisa que la opción «deberá referirse a todas las operaciones realizadas por el sujeto
pasivo que no se encuentren excluidas del régimen especial conforme a lo establecido en el apartado
dos del artículo 163 duodecies».

De ahí la regla que este fichero fija: una operación está cubierta por el régimen si se entiende
realizada en el territorio de aplicación del Impuesto **y** no cae en ninguna de las seis letras del
apartado dos. Las dos condiciones son necesarias: la operación fuera del territorio no la alcanza el
apartado uno, y la operación del apartado dos queda excluida aunque sea territorial. `Absent` en
`operation_exclusion` significa que la operación no cae en ninguna letra.

| `operation_performed_in_the_application_territory` | `operation_exclusion` | `operation_covered_by_the_regime` |
| :--- | :--- | :--- |
| `true` | `Absent` | `true` |
| `false` | `Absent` | `false` |
| `false` | `Present content IntraCommunityAcquisition` | `false` |
| `true` | `Present content` cada una de las seis letras | `false` |

Operación realizada en el territorio de aplicación del Impuesto y sin exclusión objetiva: es el
supuesto del apartado uno, «todas las operaciones realizadas por el sujeto pasivo» salvo las del
apartado dos. `operation_covered_by_the_regime = true`. Es el caso que fija la regla general.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_objective_territorial_no_exclusion:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_Oracle_Iva_Cash_Basis_Scope_objective_territorial_no_exclusion:
  definition result.operation_performed_in_the_application_territory equals true
  definition result.operation_exclusion equals Absent
  assertion result.operation_covered_by_the_regime = true
```

Operación no realizada en el territorio de aplicación del Impuesto y sin exclusión objetiva: el
apartado uno la deja fuera del régimen porque el régimen solo alcanza «las operaciones que se
entiendan realizadas en el territorio de aplicación del Impuesto». `operation_covered_by_the_regime =
false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_objective_outside_territory:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_Oracle_Iva_Cash_Basis_Scope_objective_outside_territory:
  definition result.operation_performed_in_the_application_territory equals false
  definition result.operation_exclusion equals Absent
  assertion result.operation_covered_by_the_regime = false
```

### 7.1 Las seis exclusiones del apartado dos, una por una

Cada letra del art. 163 duodecies.dos se prueba con su constructor, en una operación territorial (para
que la única razón posible de la no cobertura sea la letra aplicada):

- a) «Las acogidas a los regímenes especiales simplificado, de la agricultura, ganadería y pesca, del
  recargo de equivalencia, del oro de inversión, aplicable a los servicios prestados por vía
  electrónica y del grupo de entidades» → `OperationUnderAnotherSpecialRegime`.
- b) «Las entregas de bienes exentas a las que se refieren los artículos 21, 22, 23, 24 y 25 de esta
  Ley» → `ExemptDeliveryOfGoodsUnderArticles21To25`.
- c) «Las adquisiciones intracomunitarias de bienes» → `IntraCommunityAcquisition`.
- d) «Aquellas en las que el sujeto pasivo del Impuesto sea el empresario o profesional para quien se
  realiza la operación de conformidad con los números 2.º, 3.º y 4.º del apartado uno del artículo 84
  de esta Ley» → `OperationWhereTheRecipientIsTheTaxablePerson`.
- e) «Las importaciones y las operaciones asimiladas a las importaciones» →
  `ImportationOrOperationAssimilatedToAnImportation`.
- f) «Aquellas a las que se refieren los artículos 9.1.º y 12 de esta Ley» →
  `OperationUnderArticle9OneOrArticle12`.

Letra a), otro régimen especial: `operation_covered_by_the_regime = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_objective_letter_a_other_special_regime:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_Oracle_Iva_Cash_Basis_Scope_objective_letter_a_other_special_regime:
  definition result.operation_performed_in_the_application_territory equals true
  definition result.operation_exclusion equals Present content OperationUnderAnotherSpecialRegime
  assertion result.operation_covered_by_the_regime = false
```

Letra b), entrega de bienes exenta de los arts. 21 a 25: `operation_covered_by_the_regime = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_objective_letter_b_exempt_delivery:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_Oracle_Iva_Cash_Basis_Scope_objective_letter_b_exempt_delivery:
  definition result.operation_performed_in_the_application_territory equals true
  definition result.operation_exclusion equals Present content ExemptDeliveryOfGoodsUnderArticles21To25
  assertion result.operation_covered_by_the_regime = false
```

Letra c), adquisición intracomunitaria: `operation_covered_by_the_regime = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_objective_letter_c_intra_community:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_Oracle_Iva_Cash_Basis_Scope_objective_letter_c_intra_community:
  definition result.operation_performed_in_the_application_territory equals true
  definition result.operation_exclusion equals Present content IntraCommunityAcquisition
  assertion result.operation_covered_by_the_regime = false
```

Letra d), inversión del sujeto pasivo de los números 2.º, 3.º y 4.º del art. 84.uno:
`operation_covered_by_the_regime = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_objective_letter_d_recipient_is_taxable_person:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_Oracle_Iva_Cash_Basis_Scope_objective_letter_d_recipient_is_taxable_person:
  definition result.operation_performed_in_the_application_territory equals true
  definition result.operation_exclusion equals Present content OperationWhereTheRecipientIsTheTaxablePerson
  assertion result.operation_covered_by_the_regime = false
```

Letra e), importaciones y asimiladas: `operation_covered_by_the_regime = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_objective_letter_e_importation:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_Oracle_Iva_Cash_Basis_Scope_objective_letter_e_importation:
  definition result.operation_performed_in_the_application_territory equals true
  definition result.operation_exclusion equals Present content ImportationOrOperationAssimilatedToAnImportation
  assertion result.operation_covered_by_the_regime = false
```

Letra f), operaciones de los arts. 9.1.º y 12: `operation_covered_by_the_regime = false`.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_objective_letter_f_article_9_and_12:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_Oracle_Iva_Cash_Basis_Scope_objective_letter_f_article_9_and_12:
  definition result.operation_performed_in_the_application_territory equals true
  definition result.operation_exclusion equals Present content OperationUnderArticle9OneOrArticle12
  assertion result.operation_covered_by_the_regime = false
```

### 7.2 Operación fuera del territorio y además excluida

Operación no territorial y excluida por la letra c): las dos condiciones fallan a la vez y el
resultado sigue siendo `false`. Sirve para fijar que la salida es una conjunción y no una elección
entre las dos causas.

```catala
#[test]
declaration scope Test_Oracle_Iva_Cash_Basis_Scope_objective_outside_territory_and_excluded:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_Oracle_Iva_Cash_Basis_Scope_objective_outside_territory_and_excluded:
  definition result.operation_performed_in_the_application_territory equals false
  definition result.operation_exclusion equals Present content IntraCommunityAcquisition
  assertion result.operation_covered_by_the_regime = false
```

## 8. Clases de borde declaradas y clases que este ticket no puede tener

Las clases que declara `edge_classes` son `negative_money` y `empty_and_singleton_list`, y las dos
tienen evidencia literal en los bloques Catala de arriba:

- `negative_money`: `-$1,234.56` en §6 (`negative_volume`), `-$0.01` en §6 (`negative_cash`) y
  `-$2,000,000.01` en §6 (`negative_volume_beyond_limit_in_magnitude`), los tres con
  `applicable = true` y `exclusion_causes = []`.
- `empty_and_singleton_list`: la lista vacía `[]` en todos los escenarios sin causa —§1.1 a §1.4,
  §2.1 a §2.3, §4.1, §5.1, §5.3, §5.4 y §6— y la lista de un solo elemento en §1.5, §2.4, §4.2, §4.3,
  §4.6 y §5.2, además de las listas de dos elementos de §3, §4.4 y §4.5 y la de tres de §3
  (`all_causes_concurrently`).

Las otras dos clases de la lista cerrada no se declaran y no se pueden declarar aquí:

- `zero_divisor` no tiene sentido en unos *scopes* que no dividen. `IvaCashBasisApplicability`
  compara dos importes con dos techos y `IvaCashBasisObjectiveScope` combina un booleano con la
  ausencia de una exclusión: no hay base, divisor, denominador, meses, días, período, miembros ni
  cuota que prorratear, y el ticket declara `zero_divisor_fields` vacío.
- `boundary_dates` tampoco, porque la interfaz congelada no tiene ninguna entrada `date`. Los efectos
  temporales del texto —«durante el año natural anterior», «en el año natural», «el mes de diciembre
  anterior al inicio del año natural», «un periodo mínimo de tres años»— se resuelven fuera de los
  *scopes*, en el llamador, que entrega los importes del ejercicio que se juzga y los dos hechos
  temporales ya depurados.

## 9. Lo que este fichero no puede fijar y por qué

- **`operations_volume_limit`, `cash_collections_limit` y `renunciation_minimum_years` son internas.**
  Sus valores esperados son `$2,000,000.00`, `$100,000.00` y `3` (art. 163 decies.uno y .cinco, RIVA 61
  nonies párrafos primero y tercero, y art. 163 undecies con el RIVA 61 octies, párrafo segundo). Los
  dos importes se contrastan indirectamente en §1 y §2 con el céntimo anterior y el céntimo posterior
  a cada uno, que es la única vía de observarlos desde un escenario de test; el plazo de tres años no
  es observable desde la interfaz congelada porque no hay ninguna salida temporal.
- **La forma y el momento de la opción y de la renuncia no son cálculos.** El RIVA 61 septies.1
  («al tiempo de presentar la declaración de comienzo de la actividad, o bien, durante el mes de
  diciembre anterior al inicio del año natural en el que deba surtir efecto») y el RIVA 61 octies
  («mediante comunicación al órgano competente … mediante presentación de la correspondiente
  declaración censal … en el mes de diciembre anterior») son requisitos formales que el llamador
  resume en los dos booleanos.
- **La elevación al año del volumen de operaciones no es un cálculo del `scope`.** El art. 163
  decies.dos la pone a cargo del llamador, que entrega el importe ya elevado (y por eso §5.1 y §5.2
  fijan que el techo no se mueve).
- **Los efectos temporales de la exclusión quedan fuera.** El RIVA 61 nonies, párrafo último, dice que
  «La exclusión producirá efecto en el año inmediato posterior a aquel en que se produzcan las
  circunstancias que determinen la misma» y que quien deja de superar los límites «podrá optar
  nuevamente a la aplicación del régimen especial en los términos señalados en el artículo 61 septies».
  No hay entrada ni salida temporal en la interfaz: el llamador entrega el volumen del ejercicio que
  se juzga y el año del efecto lo pone el calendario, no el `scope`.
- **Los cobros en efectivo no se computan aquí.** El art. 163 decies.cinco y el RIVA 61 nonies,
  párrafo tercero, hablan de cobros «respecto de un mismo destinatario durante el año natural»: la
  agregación por destinatario y por año es dato del llamador, que entrega el importe ya sumado.

## 10. Dudas abiertas que este fichero no resuelve

### 10.1 La renuncia y el constructor `NoOptionForTheRegime` — cerrada por el ADR 027 §3.2

La enumeración congelada tiene tres constructores y ninguno se llama «renuncia», así que la primera
lectura de este fichero dejó la lista de toda renuncia indeterminada entre `[]` —la renuncia no es una
circunstancia del art. 163 decies y no tiene constructor— y `[NoOptionForTheRegime]` —quien renuncia no
tiene opción en vigor—. El ADR 027 §3.2 la cierra en favor de la segunda: la opción es requisito del
art. 163 undecies y la renuncia destruye la prórroga, de modo que la falta de opción vigente es la
causa; además, `applicable = false` con la lista vacía dejaría las dos salidas del `scope` en
contradicción. §4.3 a §4.6 aseveran ya la lista exacta, y el cierre JSON ya no escala esta duda.

### 10.2 El apartado tres y el importe del año natural anterior

Art. 163 decies.tres habilita a aplicar el régimen en el año en curso a quien no había iniciado
actividad en el año natural anterior. Como la interfaz congelada tiene una sola entrada de volumen y
el llamador puede entregar cualquier importe, §5.4 fija la lectura que el texto sostiene —no hay
volumen del año anterior que superar, luego no nace la causa del apartado uno— y deja escrito que un
modelo que compare el importe sin mirar ese hecho se separa del BOE. El ADR 027 §3.2 respalda esa
lectura (el apartado tres suspende la comparación del apartado uno), así que tampoco queda como duda
abierta: es una regla más del texto, y §5.4 la prueba con un importe un céntimo por encima del techo
para que un modelo que ignore el apartado tres quede en rojo.

### 10.3 El año natural del volumen de operaciones

El art. 163 decies.uno mira el volumen del «año natural anterior» y el RIVA 61 nonies, párrafo
primero, mira el «año natural» del ejercicio en curso. La interfaz congelada tiene una sola entrada
(`prior_year_operations_volume`), que el llamador rellena con el ejercicio que se juzga; el modelo no
puede distinguir las dos magnitudes, y una misma cifra sirve a la vez de requisito de entrada y de
causa de exclusión del año siguiente. No es un error del texto legal, pero sí una decisión de
modelado que conviene dejar escrita en el cierre.
