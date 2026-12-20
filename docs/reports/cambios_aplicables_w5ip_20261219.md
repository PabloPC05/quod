# Cambios aplicables de la Oleada 5A (W5-IP) preparados sin ejecutar — 2026-12-19

Nota técnica, **no un ADR**. Recoge los cambios que un Planner o un Coder pueden aplicar tal cual sobre
`docs/wave5_backlog/ip_itsgf.json` y sobre los módulos del fragmento, con su cita comprobada en las
fuentes fijadas. **Ninguno se ha aplicado en esta rama**: los módulos de `W5-IP-01`, `W5-IP-02`,
`W5-IP-03`, `W5-IP-06`, `W5-IP-08`, `W5-IP-14` y `W5-IP-21` **no existen en `main`** (son esqueletos de
`scripts/wire_wave2.py` o no existen), solo en `auto/staging` de `dev-machine` (`e537d545`) y en ramas
de función. Lo que sí se ha hecho es **ejecutarlos en una copia aislada** construida con `git show`
selectivo de ese `staging`: el doble cómputo de la presunción (§2) queda medido —20 escenarios fallaban
y los 68 pasan en cuatro backends— y los dos parches reproducibles están en
`patches/w5ip-2026-12-19/`. Lo demás sigue en propuesta: las tres `catala-metadata` de §3 compilan con
`catala typecheck --language en` (Catala 1.3.2 del `flake.nix`) y la enmienda de `W5-IP-14` (§4) no se
ha escrito.

Fuente de todas las citas: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (LIP, `IP_19_1991` del
`sources/MANIFEST.json`) y `sources/ip_19_1991/2026/BOE-A-2022-22684.md` (Ley 38/2022). Revisión que
las motiva: `docs/reports/revision_bloqueos_pr117_20261219.md`.

## 0. Lo que ya está corregido en esta rama

| Cambio | Estado |
| :--- | :--- |
| `source_lines` de `docs/wave5_backlog/ip_itsgf.json` (18 citas) | **Aplicado**; ver §1 |
| `notes` de `W5-IP-01` y `W5-IP-21` y `rounding_notes` de `W5-IP-01` sobre la presunción | **Aplicado**; ver §2 |
| `W2-LR-14`: módulo y sus dos ficheros de tests alineados con la `catala-metadata` congelada (ADR 009 §7) | **Aplicado y ejecutado**; `clerk test --backend ocaml|python|c` = 107/107 en los tres |
| `scripts/wire_wave2.py --register-existing --check` deja de escribir `clerk.toml` | **Aplicado y ejecutado**; `python3 -m unittest scripts.tests.test_wire_wave2` = 71/71 |
| Doble cómputo de la presunción en `W5-IP-01` y `W5-IP-21` sobre los módulos de `auto/staging` `e537d545` | **Ejecutado en copia aislada**, no aplicado aquí; parches y medidas en `patches/w5ip-2026-12-19/` |

## 1. `source_lines` corregidas (aplicado)

Las citas del fragmento estaban desplazadas: `W5-IP-03` apuntaba a los apartados 4.2 a 4.7 de la LIP
cuando su texto es 4.1 a 4.7, y `W5-IP-02`, `W5-IP-04` y `W5-IP-05` citaban líneas de notas de
consolidación `<small>` en lugar del precepto. Verificado línea a línea contra la copia fijada:

| Ticket | Clave | Antes | Ahora | Qué hay en la línea citada |
| :--- | :--- | :--- | :--- | :--- |
| W5-IP-02 | `sujeto_pasivo_art_5_1` | 246-262 | 246-256 | art. 5.Uno completo; la 258 es el apartado Dos |
| W5-IP-02 | `residencia_art_5_2` | 264 | 258 | art. 5.Dos; la 264 es una nota `<small>` |
| W5-IP-02 | `representantes_art_5_3` | 266 | 260 | art. 5.Tres; la 266 es una nota `<small>` |
| W5-IP-03 | `patrimonio_historico_espanol_art_4_1` | 122-132 | 122-130 | 132 es ya el apartado 4.Dos |
| W5-IP-03 | `patrimonio_historico_ccaa_art_4_2` | 134 | 132 | la 134 es el apartado 4.Tres |
| W5-IP-03 | `objetos_de_arte_art_4_3` | 136-148 | 134-140 | la 148 es ya el 4.5.b) |
| W5-IP-03 | `ajuar_domestico_art_4_4` | 150 | 142 | la 150 es el 4.5.c) |
| W5-IP-03 | `prevision_social_art_4_5` | 152-168 | 144-156 | la 168 es ya el 4.8.Dos |
| W5-IP-03 | `propiedad_intelectual_e_industrial_art_4_6` | 170 | 158 | la 170 es el 4.8.Dos.a) |
| W5-IP-03 | `valores_no_residentes_art_4_7` | 172 | 160 | la 172 es el 4.8.Dos.a) |
| W5-IP-04 | `bienes_afectos_art_4_8_1` | 174-180 | 162-166 | la 174 es el 4.8.Dos.a) |
| W5-IP-04 | `participaciones_art_4_8_2` | 182-216 | 168-204 | la 182 es el 4.8.Dos.a) 2.º |
| W5-IP-04 | `desarrollo_reglamentario_art_4_8_3` | 218-222 | 206-210 | las notas `<small>` de consolidación |
| W5-IP-05 | `vivienda_habitual_art_4_9` | 224-226 | 212 | art. 4.Nueve; la 224 es una nota `<small>` |
| W5-IP-06 | `precio_aplazado_art_8_1` | 330-336 | 330-334 | la 336 es el art. 8.Dos |
| W5-IP-06 | `reserva_de_dominio_art_8_2` | 338 | 336 | la 338 es el encabezado del capítulo IV |
| W5-IP-22 | `base_imponible_3_8` | 312-316 | 312-318 | la 318 (remisión al capítulo IV) es el 3.Ocho.3 |
| W5-IP-24 | `limite_3_12` | 335-340 | 335-341 | la 341 es el 3.Doce.2 (unidad familiar) |

No se han tocado las citas que ya eran correctas (`W5-IP-01`, `W5-IP-07`, `W5-IP-08`, `W5-IP-14`,
`W5-IP-21`, `W5-IP-23`, `W5-IP-25`).

## 2. La presunción de continuidad no se suma (notas aplicadas; módulo ejecutado en copia aislada)

Las `notes` de `W5-IP-01` decían que «la lectura literal suma los bienes no probados al patrimonio» y
las `rounding_notes` describían `taxable_net_wealth` como «la suma de dos `money`»; ese texto es la
licencia con la que el Coder sumó. Se sustituyen por la lectura que el art. 3, párr. 2 (línea 118)
sostiene —la presunción no crea importe— y se añade la misma advertencia a `W5-IP-21` para el
art. 3.Tres, párr. 2 de la Ley 38/2022 (línea 296), que es la misma frase. La decisión sigue en
`docs/ADR/063` §2 (A-7, **propuesto**).

**Cambio ejecutado en copia aislada** (los módulos no existen en `main`; el parche va en
`patches/w5ip-2026-12-19/01-modulos-presuncion-sin-doble-computo.patch`):

```catala
# ip_taxable_event.catala_en.md — IpTaxableEvent
# Art. 3, párr. 2 LIP: «Se presumirá que forman parte del patrimonio los bienes y derechos que
# hubieran pertenecido al sujeto pasivo en el momento del anterior devengo, salvo prueba de
# transmisión o pérdida patrimonial». La presunción es probatoria: el bien que sigue siendo del
# sujeto pasivo ya está en `net_wealth`, así que no se suma (ADR 063 §2).
definition taxable_net_wealth equals net_wealth
definition presumption_of_continuity equals continuity_presumed
definition presumed_assets_value equals assets_to_presume
definition subject_to_ip equals subject_is_natural_person

# itsgf_taxable_event.catala_en.md — ItsgfTaxableEvent
# Art. 3.Tres, párr. 2 de la Ley 38/2022: la misma presunción, con el mismo efecto.
definition taxable_net_wealth equals net_wealth
# Art. 3.Uno L38/2022: «superior a 3.000.000 de euros» es comparación estricta.
definition meets_wealth_threshold equals taxable_net_wealth > $3,000,000.00
definition subject_to_itsgf equals (subject_is_natural_person and meets_wealth_threshold)
```

**Regresión añadida y ejecutada en los dos dominios** (cuatro casos por módulo, en
`patches/w5ip-2026-12-19/02-tests-presuncion-etiquetas.patch`):

| Caso | Entradas | Esperado |
| :--- | :--- | :--- |
| Sin presunción | `prior_accrual_assets_value = $0.00`, `transmission_or_loss_proven = false` | `taxable_net_wealth = net_wealth`, `presumption_of_continuity = false`/`presumed_assets_value = $0.00` |
| Presunción con bienes no probados | `net_wealth = $100,000.00`, `prior_accrual_assets_value = $40,000.00`, `transmission_or_loss_proven = false` | `presumed_assets_value = $40,000.00` y `taxable_net_wealth = $100,000.00` (**no** 140.000,00) |
| Transmisión probada | mismo importe, `transmission_or_loss_proven = true` | `presumed_assets_value = $0.00` y `taxable_net_wealth = $100,000.00` |
| Frontera del ITSGF | `net_wealth = $3,000,000.00` y `$3,000,000.01` | `meets_wealth_threshold = false` y `true` |

El caso segundo es el que discrimina: con la suma, devuelve 140.000,00 y falla. Resultado medido sobre
la copia aislada con los módulos de `e537d545`: **antes 48/68, después 68/68** en `interpret`, `ocaml`,
`python` y `c`; el detalle de los veinte escenarios que fallaban está en
`patches/w5ip-2026-12-19/README.md` §4. Ejecutado no es ratificado: A-7 sigue abierta y la base
agregada la decide el Integrador mientras el ADR 063 §2 no se ratifique.

## 3. Recongelados propuestos (no aplicados)

Los tres textos de abajo **sustituyen** el `catala_metadata` del ticket y obligan a actualizar su
`catala_metadata_sha256` (`AGENTS.md` §5.1; lo verifica `scripts/check_repo.py`). Los tres pasan
`catala typecheck --language en` con Catala 1.3.2. Ninguno se ha escrito en el fragmento: recongelar es
del Planner, y el fragmento congelado es lo que leen `check_repo.py`, `check_boundaries.py` y la cola.

### 3.1 `W5-IP-03` — separar Zona Arqueológica de Sitio o Conjunto Histórico

**Texto (art. 4.Uno, líneas 126 a 130).** «No obstante, en el supuesto de Zonas Arqueológicas y Sitios o
Conjuntos Históricos, la exención no alcanzará a cualesquiera clase de bienes inmuebles ubicados dentro
del perímetro de delimitación, sino, exclusivamente, a los que reúnan las siguientes condiciones: En
Zonas Arqueológicas, los incluidos como objeto de especial protección en el instrumento de planeamiento
urbanístico a que se refiere el artículo 20 de la Ley 16/1985 […] En Sitios o Conjuntos Históricos los
que cuenten con una antigüedad igual o superior a cincuenta años y estén incluidos en el Catálogo
previsto en el artículo 86 del Reglamento de Planeamiento Urbanístico como objeto de protección
integral».

**Defecto.** La `catala-metadata` congelada funde los dos supuestos en
`within_archaeological_zone_or_historic_site` y comparte `protected_by_urban_planning_or_catalogue` y
`site_asset_age_years` entre los dos, de modo que el módulo no puede exigir la antigüedad **solo** en
Sitios o Conjuntos Históricos: o la exige en los dos, o no la exige en ninguno. El texto es
inequívoco, así que la corrección es de contrato, no de interpretación (no hace falta ADR; es el
«recongelado del Planner» del triaje).

```catala-metadata
# Art. 4, apartados Uno a Siete, de la Ley 19/1991: exenciones objetivas del Impuesto sobre el
# Patrimonio. Cada exención se declara con los hechos que el texto exige y con el valor del bien.
# Los apartados Ocho (bienes afectos y participaciones) y Nueve (vivienda habitual) tienen su
# propio scope en W5-IP-04 y W5-IP-05.
declaration scope IpExemptAssets:
  # Art. 4.1 LIP: bienes del Patrimonio Histórico Español «inscritos en el Registro General de
  # Bienes de Interés Cultural o en el Inventario General de Bienes Muebles».
  input historical_heritage_asset_value content money
  input historical_heritage_registered content boolean
  # Art. 4.1, párr. 2 LIP: en Zonas Arqueológicas y Sitios o Conjuntos Históricos la exención no
  # alcanza a cualquier inmueble del perímetro. Los dos supuestos son distintos y no se funden:
  # la Zona Arqueológica es un hecho propio y el Sitio o Conjunto Histórico, otro.
  input within_archaeological_zone content boolean
  input within_historic_site content boolean
  # Art. 4.1, párr. 3 LIP: en Zonas Arqueológicas, los «incluidos como objeto de especial
  # protección en el instrumento de planeamiento urbanístico a que se refiere el artículo 20 de la
  # Ley 16/1985». La antigüedad no se exige en este supuesto.
  input protected_as_special_object_in_urban_planning content boolean
  # Art. 4.1, párr. 4 LIP: en Sitios o Conjuntos Históricos, «una antigüedad igual o superior a
  # cincuenta años» y estar «incluidos en el Catálogo previsto en el artículo 86 del Reglamento de
  # Planeamiento Urbanístico como objeto de protección integral».
  input protected_integral_in_historic_site_catalogue content boolean
  input site_asset_age_years content integer
  # Art. 4.2 LIP: bienes del Patrimonio Histórico de las Comunidades Autónomas, «calificados e
  # inscritos de acuerdo con lo establecido en sus normas reguladoras».
  input regional_historical_heritage_asset_value content money
  input regional_historical_heritage_registered content boolean
  # Art. 4.3 LIP: objetos de arte y antigüedades «cuyo valor sea inferior a las cantidades que se
  # establezcan a efectos de lo previsto en el artículo 26.4 de la Ley 16/1985». La cuantía no
  # está en la LIP: entra el hecho ya calificado por el llamador (duda A-3).
  input art_objects_value content money
  input art_objects_below_ley_16_1985_26_4_threshold content boolean
  # Art. 4.3.a) LIP: «cedidos por sus propietarios en depósito permanente por un período no
  # inferior a tres años a Museos o Instituciones Culturales sin fin de lucro».
  input art_objects_deposited_in_museum content boolean
  input deposit_years content integer
  # Art. 4.3.b) LIP: «La obra propia de los artistas mientras permanezca en el patrimonio del
  # autor».
  input artwork_owned_by_author content boolean
  # Art. 4.4 LIP: ajuar doméstico, «excepto los bienes a los que se refieren los artículos 18 y 19
  # de esta Ley».
  input household_goods_value content money
  # Art. 4.5 LIP: derechos de contenido económico de planes de pensiones, planes de previsión
  # asegurados, planes de previsión social empresarial, seguros colectivos de compromisos por
  # pensiones, seguros de dependencia y productos paneuropeos de pensiones individuales.
  input pension_plan_rights_value content money
  input insured_prevision_plan_rights_value content money
  input company_prevision_plan_rights_value content money
  input collective_insurance_pension_commitments_value content money
  input dependency_insurance_rights_value content money
  input pan_european_pension_rights_value content money
  # Art. 4.6 LIP: derechos de propiedad intelectual e industrial «mientras permanezcan en el
  # patrimonio del autor» y, en la industrial, «no estén afectos a actividades empresariales».
  input intellectual_property_rights_value content money
  input industrial_property_rights_value content money
  input industrial_property_affected_to_business content boolean
  # Art. 4.7 LIP: «Los valores cuyos rendimientos estén exentos en virtud de lo dispuesto en el
  # artículo 13 de la Ley de Impuesto sobre la Renta de no Residentes».
  input non_resident_exempt_securities_value content money
  internal historical_heritage_exempt_value content money
  internal art_objects_exempt_value content money
  internal social_security_instruments_exempt_value content money
  output exempt_assets_value content money
```

- **Campos que entran:** `within_archaeological_zone`, `within_historic_site`,
  `protected_as_special_object_in_urban_planning`, `protected_integral_in_historic_site_catalogue`.
- **Campos que salen:** `within_archaeological_zone_or_historic_site`,
  `protected_by_urban_planning_or_catalogue`.
- **`consumes` que hay que ajustar en el ticket:** las tres entradas viejas se sustituyen por las cinco
  nuevas (`site_asset_age_years` se queda; las otras dos, no).
- **`edge_classes`/`boundary_thresholds`:** los 50 años ya declarados siguen siendo el umbral, ahora
  condicionado por `within_historic_site`.
- **SHA-256 del texto propuesto:** `61c4de3a549601fcffdbf12a33433ef69c77e5e8286e4aaaacdb22cef6a83bb8`
- **Regresión que hay que escribir con el recongelado:** (i) zona arqueológica con protección
  urbanística y 10 años de antigüedad → **exento** (la antigüedad no se exige); (ii) sitio histórico
  con protección integral y 49 años → **no exento**; (iii) sitio histórico con protección integral y 50
  años → **exento**; (iv) 50 años sin protección integral → **no exento**.

### 3.2 `W5-IP-06` — la deuda del vendedor del art. 8.Dos y el hecho de la titularidad acreditada

**Texto (art. 8.Dos, línea 336).** «En caso de venta de bienes con reserva de dominio, mientras la
propiedad no se transmita al adquirente, el derecho de éste se computará por la totalidad de las
cantidades que hubiera entregado hasta la fecha del devengo del Impuesto, constituyendo dichas
cantidades deudas del vendedor, que será a quien se impute el valor del elemento patrimonial que resulte
de las normas del Impuesto.»

**Texto (art. 7, párr. 4, línea 326).** «Cuando no resulte debidamente acreditada la titularidad de los
bienes o derechos, la Administración Tributaria tendrá derecho a considerar como titular a quien figure
como tal en un registro fiscal u otros de carácter público.»

**Defecto.** El contrato ya publica el valor imputado al vendedor (`seller_asset_value`) y el derecho del
adquirente, pero **no tiene salida para la deuda del vendedor** que el texto le impone, de modo que el
vendedor computa el bien sin la deuda correspondiente; y el hecho del art. 7, párr. 4 llega mutilado:
el contrato declara `registral_title_holder_is_taxpayer` (la consecuencia) sin el hecho que la activa
(`title_duly_proven`). El cambio es aditivo y no altera ninguna declaración existente.

```catala-metadata
# Arts. 7 y 8 de la Ley 19/1991: atribución de la titularidad de los elementos patrimoniales,
# reparto por mitad de los bienes gananciales y cómputo de las adquisiciones con precio aplazado
# o con reserva de dominio. Son reglas de atribución: el valor llega calculado del capítulo IV.
declaration scope IpAssetAttribution:
  # Art. 7, párr. 1 LIP: «Los bienes y derechos se atribuirán a los sujetos pasivos según la normas
  # sobre titularidad jurídica aplicables en cada caso y en función de las pruebas».
  input asset_value content money
  # Art. 7, párr. 3 LIP: bienes y derechos comunes a ambos cónyuges según el régimen económico
  # matrimonial.
  input asset_is_common_to_spouses content boolean
  # Art. 7, párr. 3 LIP: «salvo que se justifique otra cuota de participación». Hecho del llamador;
  # el módulo protege el divisor.
  input proven_marriage_share content decimal
  # Art. 7, párr. 4 LIP: «Cuando no resulte debidamente acreditada la titularidad de los bienes o
  # derechos, la Administración Tributaria tendrá derecho a considerar como titular a quien figure
  # como tal en un registro fiscal u otros de carácter público». Son dos hechos: si la titularidad
  # está debidamente acreditada y, cuando no lo está, si quien figura en el registro es el sujeto
  # pasivo.
  input title_duly_proven content boolean
  input registral_title_holder_is_taxpayer content boolean
  output attributed_share content decimal
  output attributed_value content money

declaration scope IpDeferredPriceAllocation:
  # Art. 8.1 LIP: «el valor del elemento patrimonial que resulte de las normas del Impuesto, se
  # imputará íntegramente al adquirente del mismo».
  input asset_value content money
  # Art. 8.1 LIP: el adquirente «incluirá entre sus deudas la parte de la contraprestación
  # aplazada» y el vendedor «incluirá entre los derechos de su patrimonio el crédito
  # correspondiente».
  input deferred_consideration_value content money
  # Art. 8.2 LIP: venta con reserva de dominio; mientras la propiedad no se transmite, el valor se
  # imputa al vendedor.
  input sale_with_reserved_domain content boolean
  # Art. 8.2 LIP: «el derecho de éste se computará por la totalidad de las cantidades que hubiera
  # entregado hasta la fecha del devengo», que son deudas del vendedor.
  input amounts_paid_by_buyer_before_accrual content money
  output buyer_asset_value content money
  output buyer_debt_value content money
  output seller_right_value content money
  output seller_asset_value content money
  # Art. 8.2 LIP: en la venta con reserva de dominio, las cantidades entregadas por el adquirente
  # «constituyendo dichas cantidades deudas del vendedor, que será a quien se impute el valor del
  # elemento patrimonial». Sin esta salida el vendedor no puede declarar una deuda que el texto le
  # impone y el valor del bien le queda computado sin la deuda correspondiente.
  output seller_debt_value content money
```

- **Campos que entran:** `input title_duly_proven content boolean` y
  `output seller_debt_value content money`. Nada sale.
- **`consumes`/`produces` que hay que añadir al ticket:** `title_duly_proven` (entrada, `pending`) y
  `seller_debt_value` (salida).
- **SHA-256 del texto propuesto:** `29623a0718b6c8924942e5effd97c8b1ff64eac0ed1772176bb290c33d5ad887`
- **Regresión:** (i) reserva de dominio con 30.000,00 entregados y valor del bien 100.000,00 →
  `buyer_asset_value = $30,000.00`, `seller_asset_value = $100,000.00`, `seller_debt_value =
  $30,000.00`; (ii) el mismo caso con `property_transferred_to_buyer = true` → la reserva no aplica y
  no hay deuda del vendedor; (iii) art. 7, párr. 4: `title_duly_proven = false` y
  `registral_title_holder_is_taxpayer = true` → se atribuye al titular registral; (iv) con
  `title_duly_proven = true` el registro no decide.

### 3.3 `W5-IP-08` — el valor contable del inmueble afecto (art. 11, párr. 2)

**Texto (art. 11, párrs. 1 y 2, líneas 372 y 374).** «[…] se computarán por el valor que resulte de su
contabilidad, por diferencia entre el activo real y el pasivo exigible […]. No obstante lo dispuesto en
el párrafo anterior, los bienes inmuebles afectos a actividades empresariales o profesionales, se
valorarán en todo caso conforme a lo previsto en el artículo anterior, salvo que formen parte del activo
circulante y el objeto de aquéllas consista exclusivamente en el desarrollo de actividades empresariales
de construcción o promoción inmobiliaria.»

**Defecto.** La sustitución del valor contable por el del art. 10 exige conocer **el valor con el que el
inmueble figura en la contabilidad**, que es lo que hay que restar del patrimonio neto contable antes de
sumar el valor del art. 10. El contrato recibe el patrimonio neto contable y el valor del art. 10, pero
no el valor contable del inmueble afecto, así que el módulo no puede sustituir nada sin inventar la
magnitud que resta.

```catala-metadata
# Arts. 10 y 11 de la Ley 19/1991: valoración de los bienes inmuebles (mayor de catastral,
# comprobado y precio de adquisición; construcción en curso; multipropiedad) y de los bienes y
# derechos afectos a actividades empresariales o profesionales (valor contable con las excepciones
# del art. 11).
declaration scope IpRealEstateValue:
  # Art. 10.1 LIP: «Por el mayor valor de los tres siguientes: El valor catastral, el determinado o
  # comprobado por la Administración a efectos de otros tributos o el precio, contraprestación o
  # valor de la adquisición».
  input cadastral_value content money
  input administrative_checked_value content money
  input acquisition_price_value content money
  # Art. 10.2 LIP: «Cuando los bienes inmuebles estén en fase de construcción, se estimará como
  # valor patrimonial las cantidades que efectivamente se hubieran invertido [...] además del
  # correspondiente valor patrimonial del solar».
  input under_construction content boolean
  input construction_investment_value content money
  input land_value content money
  # Art. 10.3 LIP: multipropiedad, propiedad a tiempo parcial o fórmulas similares.
  input timeshare_gives_partial_ownership content boolean
  input timeshare_acquisition_price content money
  output real_estate_value content money

declaration scope IpBusinessAssetsValue:
  # Art. 11, párr. 1 LIP: «el valor que resulte de su contabilidad, por diferencia entre el activo
  # real y el pasivo exigible, siempre que aquélla se ajuste a lo dispuesto en el Código de
  # Comercio».
  input accounting_net_equity_value content money
  input has_accounting_records content boolean
  # Art. 11, párr. 2 LIP: «los bienes inmuebles afectos [...] se valorarán en todo caso conforme a
  # lo previsto en el artículo anterior». La sustitución exige conocer el valor con el que el
  # inmueble figura en la contabilidad, que es el que hay que restar del valor del párrafo 1 antes
  # de sumar el del art. 10.
  input business_real_estate_accounting_value content money
  # Art. 11, párr. 2 LIP: los inmuebles afectos se valoran conforme al art. 10, salvo que sean
  # activo circulante de una actividad que consista exclusivamente en construcción o promoción
  # inmobiliaria.
  input business_real_estate_value content money
  input real_estate_is_current_assets_of_developer content boolean
  # Art. 11, párr. 3 LIP: «En defecto de contabilidad la valoración será la que resulte de la
  # aplicación de las demás normas de este Impuesto».
  input other_rules_value content money
  output business_assets_value content money
```

- **Campos que entran:** `input business_real_estate_accounting_value content money`. Nada sale.
- **SHA-256 del texto propuesto:** `02f9dda6d99bd9d2b9d08ae229a07a2d711d0d1a70d8534b2d4dc7a4f6496626`
- **Sobre el indicador de multipropiedad.** El triaje lo echa en falta en el contrato y **no es
  cierto**: la `catala-metadata` congelada ya declara `timeshare_gives_partial_ownership` y
  `timeshare_acquisition_price`, que son las dos ramas del art. 10.Tres (líneas 362 a 366: «a) Si
  suponen la titularidad parcial del inmueble, según las reglas del apartado uno anterior. b) Si no
  comportan la titularidad parcial del inmueble, por el precio de adquisición de los certificados»).
  No hay recongelado que hacer por ese lado; si el módulo de `staging` no las usa, es un defecto del
  Coder.
- **Regresión:** (i) inmueble afecto con contable 40.000,00 y art. 10 = 60.000,00, dentro de un
  patrimonio neto contable de 200.000,00 → `business_assets_value = $220,000.00`; (ii) inmueble afecto
  que es activo circulante de una promotora → no se sustituye; (iii) sin contabilidad →
  `other_rules_value`.

## 4. `W5-IP-14` — la enmienda del Planner y los casos que el Oracle quitó

**Texto (art. 22, línea 466).** «Los derechos derivados de la Propiedad Intelectual e Industrial,
adquiridos de terceros, deberán incluirse en el patrimonio del adquirente por su valor de adquisición,
sin perjuicio de lo previsto en el artículo 11 de esta Ley.»

**Lo que el texto resuelve sin ADR.** «Sin perjuicio de lo previsto en el artículo 11» significa que, si
el derecho está afecto a una actividad empresarial o profesional, su valor es el del art. 11 y ya se
computa en `IpBusinessAssetsValue` (`W5-IP-08`). En `IpAcquiredIntangibleRightsValue` el importe tiene que
ser `$0.00` para no computarlo dos veces. El contrato ya tiene las dos entradas
(`acquisition_value` y `rights_affected_to_business`), así que **no hace falta recongelar**: falta que el
Planner lo escriba como regla del fragmento (el «afecto ⇒ `$0.00` en este scope» del triaje) y que el
Oracle vuelva a poner los casos.

**Regresión — los cuatro casos 4.1 a 4.4 que se quitaron.** No hace falta escribirlos en el Coder: su
fichero ya fija la rama afecta con cinco escenarios (`caf6a112`), y una mutación sobre copia desechable
—devolver `acquisition_value` también cuando el derecho está afecto— hace fallar tres de ellos
(`Test_W5IP14_Art22_Afecto_Regla_Art11`, `…_Afecto_Adquisicion_Un_Centimo`, `…_Afecto_Valor_Alto`) y
deja intacto el Oracle, que no afirma nada sobre esa rama por decisión propia (§4 de su fichero). Los
cuatro casos se reponen en el `oracle_test_file` **cuando el Planner escriba la regla**; su forma, con
la `catala-metadata` congelada tal cual, es la del borrador que sigue:

> Using Ip_concessions_and_intangible_rights
> Using Fiscal_types

# §4. Los cuatro casos de la rama en disputa del art. 22 («sin perjuicio de lo previsto en el
# artículo 11»). La letra del art. 22 y el art. 11, párr. 2, línea 374, sostienen la lectura: si el
# derecho está afecto, su valor vive en `IpBusinessAssetsValue` (W5-IP-08) y aquí vale $0.00.

```catala
#[test]
declaration scope Test_Oracle_W5IP14_Art22_No_Afecto_Valor_De_Adquisicion:
  output result scope Ip_concessions_and_intangible_rights.IpAcquiredIntangibleRightsValue
scope Test_Oracle_W5IP14_Art22_No_Afecto_Valor_De_Adquisicion:
  # 4.1 — Derecho adquirido de terceros no afecto: art. 22, «por su valor de adquisición».
  definition result.acquisition_value equals $1,000.00
  definition result.rights_affected_to_business equals false
  assertion result.acquired_intangible_rights_value = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W5IP14_Art22_Afecto_Cero_Por_Articulo_11:
  output result scope Ip_concessions_and_intangible_rights.IpAcquiredIntangibleRightsValue
scope Test_Oracle_W5IP14_Art22_Afecto_Cero_Por_Articulo_11:
  # 4.2 — Derecho afecto a actividad empresarial o profesional: «sin perjuicio de lo previsto en el
  # artículo 11», su valor se computa en `IpBusinessAssetsValue` (W5-IP-08) y aquí es $0.00 para no
  # computarlo dos veces.
  definition result.acquisition_value equals $1,000.00
  definition result.rights_affected_to_business equals true
  assertion result.acquired_intangible_rights_value = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W5IP14_Art22_Frontera_Cero:
  output result scope Ip_concessions_and_intangible_rights.IpAcquiredIntangibleRightsValue
scope Test_Oracle_W5IP14_Art22_Frontera_Cero:
  # 4.3 — Frontera $0.00 del valor de adquisición: ni la rama afecta ni la no afecta inventan base.
  definition result.acquisition_value equals $0.00
  definition result.rights_affected_to_business equals false
  assertion result.acquired_intangible_rights_value = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W5IP14_Art22_Afecto_Importe_Alto:
  output result scope Ip_concessions_and_intangible_rights.IpAcquiredIntangibleRightsValue
scope Test_Oracle_W5IP14_Art22_Afecto_Importe_Alto:
  # 4.4 — La rama afecta no depende del importe: 20.000,00 de valor de adquisición siguen dando
  # $0.00 en este scope.
  definition result.acquisition_value equals $20,000.00
  definition result.rights_affected_to_business equals true
  assertion result.acquired_intangible_rights_value = $0.00
```

Los cuatro casos fijan las dos ramas del booleano y la frontera del importe. El de 4.2 es el que
discrimina: un módulo que devuelva el valor de adquisición sin mirar `rights_affected_to_business` da
1.000,00 y falla. **No sustituyen a ningún caso existente**: se añaden.

## 5. `W2-LR-14` — lo que sí se ha ejecutado

Fuera de la Oleada 5A, y por ser uno de los ocho bloqueos del triaje, el módulo de La Rioja se ha
corregido en esta rama contra su `catala-metadata` congelada:

- El módulo `src/ccaa/2026/la_rioja/larioja_transitional_home_deductions.catala_en.md` recibía
  `state_home_investment_deduction_base` en el *scope* de rehabilitación y minoraba en él los 9.040
  euros, contra la `catala-metadata` congelada (que no declara esa entrada para la letra a)) y contra
  `docs/ADR/009` §7 (la DT 2.ª 2 alcanza solo a «las letras b) y c)»). La huella que el módulo decía
  reproducir (`1fca360c…`) no era la congelada (`0b3a744f…`).
- Corregido: metadata congelada pegada tal cual, `maximum_base = $9,040.00` en la letra a), prosa y
  decisiones 4 y 5 separadas por letras, y los dos ficheros de tests puestos al día (la frontera de la
  letra a) se mide sobre la cantidad satisfecha; la de la letra b) sigue sobre la base estatal).
- Verificación: `clerk test --backend ocaml|python|c` de los dos ficheros = **107/107 en los tres**
  backends; `docs/SYMBOLS_INDEX.md` regenerado; `python3 scripts/check_repo.py` en verde.
- El caso de control del ADR 009 §7 (20.000,00 satisfechos y base estatal de 193,00 → base 9.040,00 y
  452,00 al 5 %) es ahora
  `Test_W2LR14_Coder_Resta_Base_Estatal_Parcial`, y pasa.
