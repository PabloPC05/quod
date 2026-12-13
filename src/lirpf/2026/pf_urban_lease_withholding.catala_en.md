> Module Pf_urban_lease_withholding

# W4-PF-02 — Retención sobre arrendamientos y subarrendamientos de inmuebles urbanos (Modelos 115 y 180)

Módulo creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/pagos_a_cuenta.json`, ticket `W4-PF-02`; artículos: RIRPF 75.2.a), RIRPF 75.3.g), RIRPF 100). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `8b8093d0f1b3daaba81847eec5e0edeb55f20c4f7bb71b5c5fcde919599cfbb2`, recongelada
por `docs/ADR/028-arbitraje-ss-pf-is.md` §4.1) al implementar el bloque `catala`.

## Fuentes fijadas

- `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md` (BOE-A-2007-6820, commit `d21982c4b567d6ec3694c18ed93c3e5fbf1ad76d`) [RIRPF_439_2007]: artículos 75.2.a), 75.3.g) y 100.
- `sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md` (entrada `LIRPF_35_2006_PRE2027_A` del `sources/MANIFEST.json`, `boe_id` BOE-A-2006-20764, commit `dd330ae0614f9cf0baed9f67923437b00efbd706`, SHA-256 `f6d1505b2ae6a5e41e192c1824e4ac5860247191a06f9beb6032662c1d2daee2`): artículo 101.8 en su redacción vigente durante 2026. Su texto es idéntico al del fichero principal de 2026, pero la instantánea tiene su propio id, su propio commit y su propio `boe_id` (ADR 028 §4.2).

## Real Decreto 439/2007 (RIRPF) — Artículo 75.2.a)

2\. También estarán sujetas a retención o ingreso a cuenta las siguientes rentas, independientemente de su calificación:

a) Los rendimientos procedentes del arrendamiento o subarrendamiento de inmuebles urbanos.

A estos efectos, las referencias al arrendamiento se entenderán realizadas también al subarrendamiento.

## Real Decreto 439/2007 (RIRPF) — Artículo 75.3.g)

g) Los rendimientos procedentes del arrendamiento o subarrendamiento de inmuebles urbanos en los siguientes supuestos:

1.º Cuando se trate de arrendamiento de vivienda por empresas para sus empleados.

2.º Cuando las rentas satisfechas por el arrendatario a un mismo arrendador no superen los 900 euros anuales.

3.º Cuando la actividad del arrendador esté clasificada en alguno de los epígrafes del grupo 861 de la Sección Primera de las Tarifas del Impuesto sobre Actividades Económicas, aprobadas por el Real Decreto Legisla­tivo 1175/1990, de 28 de septiembre, o en algún otro epígrafe que faculte para la actividad de arrendamiento o subarrendamiento de bienes inmuebles urbanos, y aplicando al valor catastral de los inmuebles destinados al arrendamiento o subarrendamiento las reglas para determinar la cuota establecida en los epígrafes del citado grupo 861, no hubiese resultado cuota cero.

A estos efectos, el arrendador deberá acreditar frente al arrendatario el cumplimiento del citado requisito, en los términos que establezca el Ministro de Economía y Hacienda.

## Real Decreto 439/2007 (RIRPF) — Artículo 100

###### Artículo 100. Importe de las retenciones sobre arrendamientos y subarrendamientos de inmuebles.

La retención a practicar sobre los rendimientos procedentes del arrendamiento o subarrendamiento de inmuebles urbanos, cualquiera que sea su calificación, será el resultado de aplicar el porcentaje del 19 por ciento sobre todos los conceptos que se satisfagan al arrendador, excluido el Impuesto sobre el Valor Añadido.

Este porcentaje se reducirá en el 60 por ciento cuando el inmueble urbano esté situado en Ceuta o Melilla, en los términos previstos en el artículo 68.4 de la Ley del Impuesto.

## Ley 35/2006 (LIRPF) — Artículo 101.8

8\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes del arrendamiento o subarrendamiento de bienes inmuebles urbanos, cualquiera que sea su calificación, será del 19 por ciento.

Este porcentaje se reducirá en un 60 por ciento cuando el inmueble esté situado en Ceuta o Melilla en los términos previstos en el artículo 68.4 de esta Ley.

## Modelado

El art. 75.2.a) sujeta a retención los rendimientos del arrendamiento o subarrendamiento de
inmuebles urbanos «independientemente de su calificación», y su párrafo segundo extiende las
referencias al arrendamiento al subarrendamiento: por eso el *scope* no recibe ninguna clase de
renta y vale igual para vivienda, local o plaza de garaje. El art. 75.3.g) enumera tres supuestos
en los que no nace la obligación de retener, y el art. 100 fija el importe de la retención. El tipo
del 19 por ciento y su reducción del 60 por ciento en Ceuta y Melilla no se reconstruyen aquí: se
consumen de `Withholdings.FixedWithholdings` (W1-18), que los fija con la clase
`UrbanPropertyLease` de `Withholdings.WithholdingIncomeClass`, para que el porcentaje no pueda
divergir entre los dos módulos.

Contrato de las entradas del llamador:

- `lease_consideration_excluding_vat`: base del art. 100, es decir la suma de **todos** los
  conceptos que se satisfagan al arrendador, excluido el Impuesto sobre el Valor Añadido. La
  depuración del IVA y la composición de la suma son del llamador; el módulo recibe la base ya
  calculada y no reconstruye qué conceptos entran. Un importe negativo **conserva su signo**: el
  art. 100 no contiene cláusula de no negatividad y el suelo `$0` de ADR 003 §4.1 solo alcanza a
  las deducciones en cuota (ADR 028 §0.2 y §4.1). Un arrendador puede devolver conceptos
  satisfechos de más, y la base negativa es la forma de declararlo.
- `withholding_rate`: fracción en `[0, 1]` del art. 100 (19 por ciento = `0.19`), ya con la
  reducción del 60 por ciento de Ceuta y Melilla aplicada por W1-18 (7,6 por ciento = `0.076`).
- `dwelling_leased_by_company_for_its_employees`: hecho del art. 75.3.g).1.º.
- `annual_rent_paid_by_tenant_to_same_landlord`: rentas satisfechas por el arrendatario a un mismo
  arrendador en el año, para el umbral de 900 euros del art. 75.3.g).2.º.
- `landlord_activity_under_group_861_with_non_zero_quota`: hecho del art. 75.3.g).3.º, es decir
  que la cuota del grupo 861 de las Tarifas del IAE, aplicada al valor catastral del inmueble, no
  haya resultado cero. Las Tarifas del IAE no están en `sources/`: el cálculo de la cuota es del
  obligado a retener y entra como hecho del pagador.

```catala-metadata
declaration scope PfUrbanLeaseWithholding:
  # Art. 100 RIRPF: la retención es el resultado de aplicar el porcentaje del 19 por ciento sobre
  # todos los conceptos que se satisfagan al arrendador, excluido el Impuesto sobre el Valor
  # Añadido. El porcentaje y su reducción del 60 por ciento en Ceuta y Melilla se consumen de
  # Withholdings.FixedWithholdings (W1-18) y no se reconstruyen aquí. El art. 100 no contiene
  # cláusula de no negatividad: `withholding_base` es la suma de los conceptos satisfechos con
  # su signo y no se acota en `$0` (ADR 003 §4.1 y ADR 023 §2; ADR 028 §0).
  input lease_consideration_excluding_vat content money
  input withholding_rate content decimal
  # Art. 75.3.g): supuestos en los que no existe obligación de practicar retención.
  input dwelling_leased_by_company_for_its_employees content boolean
  input annual_rent_paid_by_tenant_to_same_landlord content money
  input landlord_activity_under_group_861_with_non_zero_quota content boolean
  internal annual_amount_exclusion_applies content boolean
  internal retention_excluded content boolean
  output withholding_base content money
  output retention_required content boolean
  output withholding_amount content money
```

```catala
scope PfUrbanLeaseWithholding:
  # Contrato de las entradas (ver «Modelado»): `lease_consideration_excluding_vat` es la suma de
  # todos los conceptos satisfechos al arrendador excluido el IVA (art. 100), `withholding_rate`
  # la fracción del art. 100 ya reducida en Ceuta y Melilla por W1-18, y los tres booleanos y el
  # importe anual son los hechos del art. 75.3.g) sin transformar.

  # Art. 75.3.g).2.º: «Cuando las rentas satisfechas por el arrendatario a un mismo arrendador no
  # superen los 900 euros anuales». «No superen» se traduce como `<=` (ADR 003 §1.1) y la
  # comparación es `money` con `money`, que es exacta y no desplaza el umbral (ADR 003 §3.b).
  definition annual_amount_exclusion_applies equals
    annual_rent_paid_by_tenant_to_same_landlord <= $900.00

  # Art. 75.3.g): los tres supuestos pueden concurrir a la vez y la ley no los jerarquiza, así que
  # se declara una sola exclusión que los une; dos excepciones hermanas sobre la misma definición
  # harían saltar `Conflict` (ADR 003 §4.3). El hecho del art. 75.3.g).3.º entra como «hay cuota no
  # cero», de modo que su condición positiva es la que excluye y no hace falta negarla.
  definition retention_excluded equals
    dwelling_leased_by_company_for_its_employees
    or annual_amount_exclusion_applies
    or landlord_activity_under_group_861_with_non_zero_quota

  # Art. 100: la base es la suma de todos los conceptos que se satisfagan al arrendador, excluido
  # el Impuesto sobre el Valor Añadido. El precepto es una sola frase y no acota nada, así que la
  # base conserva su signo: una base negativa es un arrendador que ha devuelto conceptos
  # satisfechos de más y el suelo `$0` de ADR 003 §4.1 no se extiende a las bases (ADR 028 §0.2 y
  # §4.1). No es una tercera excepción interpretativa: el resultado negativo tiene encaje legal.
  label withholding_base_rule_art_100
  definition withholding_base equals
    lease_consideration_excluding_vat

  # Art. 75.3.g): en los tres supuestos no existe obligación de practicar retención, luego tampoco
  # hay base de retención y el importe es cero. Se encadena como excepción única de la regla del
  # art. 100, nunca como condición negativa de la regla general (AGENTS.md §1.2).
  label retention_exclusion_rule_art_75_3_g
  exception withholding_base_rule_art_100
  definition withholding_base
  under condition retention_excluded
  consequence equals $0

  # Art. 75.2.a): la renta está sujeta a retención «independientemente de su calificación»; la
  # obligación solo decae en los supuestos del art. 75.3.g).
  definition retention_required equals not (retention_excluded)

  # Art. 100: un solo producto `money * decimal` con un único redondeo al céntimo (ADR 003 §3.d).
  # La reducción de Ceuta y Melilla no se aplica aquí: llega ya incorporada en `withholding_rate`.
  label withholding_amount_rule_art_100
  definition withholding_amount equals
    withholding_base * withholding_rate
```
