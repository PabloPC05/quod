> Module Navarre_taxable_event

# W2-NA-01 — Hecho imponible, clasificación de la renta y rentas no sujetas (arts. 5 y 6)

El art. 5 de la Ley Foral del IRPF fija el hecho imponible —«la obtención de renta por el sujeto
pasivo»— y enumera los cinco componentes de esa renta (trabajo, capital, actividades empresariales
o profesionales, incrementos y disminuciones de patrimonio y atribuciones e imputaciones de renta).
El art. 6 abre la única renta no sujeta del título: la que ya esté sujeta al Impuesto sobre
Sucesiones y Donaciones. El módulo traduce esa pareja: clasifica el importe que entrega el llamador,
decide si es renta imponible y separa el importe sujeto del no sujeto.

Texto literal copiado sin modificar de `sources/ccaa/2026/navarra/BON-n-2008-90013.md` (norma
`CCAA_NAVARRA` del `sources/MANIFEST.json`, `BON-n-2008-90013`, commit
`5e54720246ed751d514d34ea7335c2b88a78725c`), líneas 249 a 265 para el art. 5 y 267 a 269 para el
art. 6. No hay nota de redacción con efectos 1 de enero de 2027 en este bloque (AGENTS.md §5.10).

Decisiones de modelado:

1. **Una regla general y una excepción legal, nunca una condición negativa (AGENTS.md §1.2).** El
   art. 5.1 declara imponible la renta obtenida y el art. 6 aparta de la sujeción la renta sujeta al
   Impuesto sobre Sucesiones y Donaciones. Cada salida tiene su regla general con `label` y el
   supuesto del art. 6 entra como su única `exception`, con condición positiva sobre el hecho
   acreditado: no hay ningún `not (…)` que silencie un `Conflict`, y las tres salidas se resuelven
   con la misma cadena de prelación.
2. **El signo del importe se conserva (ADR 003 §4.1).** El art. 5.2.d) incluye entre los
   componentes de la renta «los incrementos y **disminuciones** de patrimonio», así que una renta
   negativa es una renta legalmente posible y el módulo la devuelve con su signo: ni el art. 5 ni el
   art. 6 mandan acotar nada en `$0`, y recortar el importe ocultaría una pérdida patrimonial que
   los arts. 48 y 49 necesitan ver. El suelo en `$0` del ADR 003 §4.1 se reserva para las
   deducciones en cuota, que no es el caso de un hecho imponible.
3. **Sin aritmética: ni productos ni divisiones (ADR 003 §3.d).** Las tres salidas son el importe de
   entrada o `$0`, sin coeficientes ni prorrateos, de modo que no hay cadena que arrastrar en
   `decimal` ni segunda conversión a `money` que redondee dos veces: el importe viaja tal cual.
4. **Los cinco componentes del art. 5.2 viajan como `input` y no alteran la sujeción.** Todas las
   letras del apartado 2 son renta del sujeto pasivo, de modo que la clase —la enumeración
   `NavarreIncomeClass`, con un constructor por letra— no cambia `income_item_is_taxable` ni los
   importes; entra en el contrato porque el art. 5 clasifica la renta antes de repartirla entre la
   parte general (art. 53) y la especial del ahorro (art. 54), que son tickets posteriores. El
   módulo la recibe y no la reconstruye (ADR 003 §4.4). Por eso `clerk typecheck` avisa de que
   `income_item_class` «does not contribute to computing any of scope NavarreTaxableEvent outputs»:
   es consecuencia del contrato congelado y no un campo olvidado, y el aviso se repite en los
   módulos de la oleada que reciben datos para tickets posteriores.
5. **La sujeción al Impuesto sobre Sucesiones y Donaciones es un hecho acreditado del llamador
   (ADR 003 §4.2 y §4.4).** El módulo no comprueba si la renta está sujeta a ese impuesto ni
   recibe el hecho imponible del tributo sucesorio: el llamador lo trae decidido en el booleano
   `income_item_subject_to_inheritance_tax`, tal como lo congela la spec.
6. **El art. 5.1 no fija ningún umbral.** «La obtención de renta» no es una frontera en euros, así
   que el ticket no declara `boundary_thresholds` y los tests no inventan escalones: prueban la
   renta en `$0`, en `$0.01` y en negativo (la clase `negative_money` del ticket), además de las dos
   ramas del hecho acreditado del art. 6.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/navarra.json`, huella
`dd890db846c610a3a3b30746edad3da0503d9be71a8862eb9c5386cc35de3966`). No se modifica sin pasar por el
Planner.

```catala-metadata
declaration enumeration NavarreIncomeClass:
  # Art. 5.2: los cinco componentes de la renta del sujeto pasivo.
  -- EmploymentIncome
  -- CapitalIncome
  -- BusinessIncome
  -- CapitalVariation
  -- AttributedIncome

declaration scope NavarreTaxableEvent:
  # Art. 5.1: la renta se clasifica por su origen o fuente en los cinco componentes del
  # hecho imponible (trabajo, capital, actividades, variaciones patrimoniales y
  # atribuciones e imputaciones de renta).
  input income_item_amount content money
  input income_item_class content NavarreIncomeClass
  # Art. 6: no está sujeta la renta que lo esté al Impuesto sobre Sucesiones y Donaciones.
  input income_item_subject_to_inheritance_tax content boolean
  output income_item_is_taxable content boolean
  output taxable_income_amount content money
  output non_subject_income_amount content money
```

## Texto literal del BOE

###### Artículo 5. Hecho imponible.

1\. Constituye el hecho imponible la obtención de renta por el sujeto pasivo.

La renta se entenderá obtenida en función del origen o fuente de la misma cualquiera que sea, en su caso, el régimen económico del matrimonio.

2\. Componen la renta del sujeto pasivo:

a) Los rendimientos del trabajo.

b) Los rendimientos del capital.

c) Los rendimientos de las actividades empresariales o profesionales.

d) Los incrementos y disminuciones de patrimonio.

e) Las atribuciones e imputaciones de renta.

###### Artículo 6. Rentas no sujetas.

No estará sujeta a este impuesto la renta que se encuentre sujeta al Impuesto sobre Sucesiones y Donaciones.

## El cálculo

El art. 5.1 y el art. 6 son dos reglas de sujeción, no dos operaciones: el módulo solo decide si el
importe entra en el impuesto y en qué salida se publica. Cada salida lleva su regla general con
`label` y el supuesto del art. 6 como `exception` de condición positiva (nota 1); el importe se
conserva con su signo (nota 2) y no hay ninguna conversión ni producto que redondear (nota 3).

```catala
scope NavarreTaxableEvent:
  # Art. 5.1: «Constituye el hecho imponible la obtención de renta por el sujeto pasivo». La renta
  # del sujeto pasivo es renta imponible y el art. 6 es su única excepción (nota 1).
  label income_obtained_rule_art_5_1
  definition income_item_is_taxable equals true

  # Art. 6: «No estará sujeta a este impuesto la renta que se encuentre sujeta al Impuesto sobre
  # Sucesiones y Donaciones». Excepción de condición positiva sobre el hecho acreditado del
  # llamador (notas 1 y 5), sin condición negativa que silencie el conflicto (AGENTS.md §1.2).
  label income_subject_to_inheritance_tax_rule_art_6
  exception income_obtained_rule_art_5_1
  definition income_item_is_taxable
  under condition income_item_subject_to_inheritance_tax
  consequence equals false

  # Art. 5.1: el importe de la renta obtenida entra en el impuesto íntegro y con su signo (nota 2,
  # ADR 003 §4.1). La clase de renta no lo modifica (nota 4).
  label taxable_income_amount_rule_art_5_1
  definition taxable_income_amount equals income_item_amount

  # Art. 6: la renta sujeta al Impuesto sobre Sucesiones y Donaciones no computa en este impuesto.
  label non_subject_income_excluded_rule_art_6
  exception taxable_income_amount_rule_art_5_1
  definition taxable_income_amount
  under condition income_item_subject_to_inheritance_tax
  consequence equals $0

  # Regla general: sin renta no sujeta —el supuesto del art. 6 no concurre— no hay importe que
  # publicar en la salida de rentas no sujetas.
  label no_non_subject_income_rule_art_5_1
  definition non_subject_income_amount equals $0

  # Art. 6: el importe que no entra en el impuesto se publica entero, con su signo (nota 2).
  label non_subject_income_amount_rule_art_6
  exception no_non_subject_income_rule_art_5_1
  definition non_subject_income_amount
  under condition income_item_subject_to_inheritance_tax
  consequence equals income_item_amount
```
