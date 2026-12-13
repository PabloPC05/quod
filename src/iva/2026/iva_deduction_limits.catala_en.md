> Module Iva_deduction_limits
> Using Fiscal_types

# Ley 37/1992 (LIVA) — Artículos 95 y 96. Limitaciones y exclusiones del derecho a deducir

Texto literal copiado sin modificar de `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (norma
`LIVA_37_1992` del `sources/MANIFEST.json`: `BOE-A-1992-28740`, commit
`0867881142a53c353d9a33b19995bfa3eec1d349`, líneas 4109 a 4206). El texto concordante del RIVA
(`sources/liva_37_1992/2026/BOE-A-1992-28925.md`, `BOE-A-1992-28925`, commit
`4e90a689cede4a4fd9acced448678cc731698503`, norma `RIVA_1624_1992`) no añade ninguna magnitud a
los dos artículos: las reglas de regularización a que remiten son las del capítulo I del título
VIII de la Ley, que es el ticket `W4-IVA-11`, y esta tanda no las reproduce.

Los dos artículos son dos bloques de decisiones distintas, y cada `scope` publica el suyo. El art.
95 decide qué bienes y servicios no habilitan la deducción por su afectación
(`IvaAffectationDeduction`) y cómo se presume esa afectación en los bienes de inversión, con la
presunción del 50 por 100 y los supuestos del 100 por 100 de los vehículos
(`IvaInvestmentGoodsAffectationDeduction`). El art. 96 enumera las cuotas que quedan excluidas «en
ninguna proporción» y las vías que las rescatan (`IvaNonDeductibleExpenses`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El art. 95 es una sola regla de afectación.** El apartado uno no prohíbe deducir por clases de
   bien, sino por falta de afectación, y el apartado dos no añade cinco exclusiones autónomas: dice
   cuándo no se entiende que el bien esté afectado. Por eso la consecuencia es una fracción —
   `deductible_share` vale 1 cuando el bien se afecta directa y exclusivamente y 0 cuando no— y no
   una cuota: el importe y la prorrata son de los arts. 96 y 104 a 106.
2. **`non_affectation_class` es opcional** (ADR 022 §2.2). Su ausencia significa que no concurre
   ninguna de las cinco causas enumeradas, y eso cubre dos supuestos legales distintos: el bien
   afecto del apartado uno y la no afectación por una causa que el apartado dos admite con «entre
   otros». Ninguno de los dos obliga al llamador a afirmar una causa falsa.
3. **Las dos excepciones del art. 95.dos.5.º se modelan como dos booleanos** (ADR 022 §2.1). El
   alojamiento gratuito del personal de vigilancia y seguridad y los servicios económicos y
   socio-culturales del personal no son causas de no afectación: son excepciones **a** la causa del
   número 5.º, de modo que el bien vuelve a la regla del apartado uno y se deduce íntegro. Se
   prueban solo contra la clase del número 5.º, y con las otras clases el booleano no altera nada.
4. **Art. 95.tres: la regla 1.ª no presume nada y la regla 2.ª sí.** Los bienes de inversión
   distintos de los vehículos se deducen «en la medida en que dichos bienes vayan a utilizarse
   previsiblemente», y ese grado entra del llamador en `expected_business_use_share`; los vehículos
   automóviles de turismo y sus remolques, ciclomotores y motocicletas se presumen afectados en la
   proporción del 50 por 100, y los vehículos de las letras a) a f) del párrafo segundo, en la del
   100 por 100. `presumed_share` publica la fracción que resulta de esa presunción y, en los demás
   bienes de inversión, el grado previsible, para que `applied_business_use_share` tenga una sola
   fuente.
5. **La fracción aplicada se acota en `[0, 1]`** (ADR 003 §3.e.2): es una fracción que prorratea y
   un grado de utilización superior al total es un dato fuera de dominio del llamador, que no
   desplaza la deducción por encima del 100 por 100.
6. **Art. 95.tres.3.ª: la fracción aplicada es la inicial y el grado efectivo solo se compara**
   (ADR 022 §2.3 y ADR 026 §3.4.2). `applied_business_use_share` no publica nunca el grado
   acreditado, porque la regla 3.ª habla del grado «diferente del que se haya aplicado
   inicialmente»: si lo publicara, la comparación se haría contra sí misma y
   `regularisation_required` no podría valer `true`. El grado efectivo se compara tal como llega,
   sin acotarlo, y la regularización en sí —el procedimiento del capítulo I del título VIII— es del
   ticket `W4-IVA-11`.
7. **Art. 95.cuatro: los accesorios siguen la misma regla de afectación.** Los accesorios y piezas
   de recambio, los combustibles y lubricantes, el aparcamiento y las vías de peaje y la
   rehabilitación y reparación de los bienes del apartado tres se deducen con el grado de
   utilización del bien al que sirven. Entran ya calificados por el llamador (ADR 003 §4.2) y por el
   mismo `scope` del apartado tres: la interfaz no tiene una entrada propia para ellos y la
   alternativa —una quinta entrada que repitiera el grado— dejaría dos fuentes para la misma
   fracción.
8. **Art. 96.uno: cinco clases y una consecuencia única.** Las joyas y objetos de oro o platino, los
   alimentos, bebidas y tabaco, los espectáculos y servicios recreativos, las atenciones a clientes,
   asalariados o terceras personas y los servicios de desplazamiento, hostelería y restauración se
   excluyen «en ninguna proporción», que es la fracción 0 de deducción. El número 2.º está
   **(Suprimido)** por la Ley 55/1999 y no genera constructor de la enumeración: una variante
   suprimida obligaría a todo consumidor del tipo a decidir qué hacer con ella.
9. **Las vías de rescate del art. 96 concurren y no son hermanas** (ADR 026 §3.2). Las letras a) y
   b) del número 5.º, el número 6.º y los tres números del apartado dos son hechos independientes
   que pueden darse a la vez sobre la misma cuota, y el apartado dos empieza «Se exceptúan de lo
   dispuesto en el apartado anterior»: la regla se escribe con una cadena de `exception` de la misma
   consecuencia y sin ninguna condición negativa, de modo que la concurrencia de dos causas da la
   deducción y no un `Conflict` (AGENTS.md §1.2).
10. **`destined_to_be_delivered_for_consideration` cubre tres preceptos con el mismo hecho** (ADR
    026 §3.3): la letra b) del número 5.º y los números 2.º y 3.º del apartado dos describen el
    destino del bien o del servicio a una entrega o cesión de uso a título oneroso, aplicado a los
    bienes en dos de ellos y a los servicios en el tercero. La interfaz tiene un solo booleano
    porque la consecuencia es la misma.
11. **El número 6.º y la letra a) del número 5.º se leen contra su clase.** La excepción de las
    muestras gratuitas y los objetos publicitarios de escaso valor solo exceptúa la clase de
    atenciones, y la del gasto fiscalmente deducible solo exceptúa la de desplazamiento, hostelería
    y restauración: son las dos únicas excepciones que el precepto escribe dentro de un número
    concreto y no en el apartado dos, que alcanza a todas las clases.
12. **La deducción en cuota se acota en `$0.00`** (ADR 003 §4.1 y ADR 026 §3.1). No es una lectura
    del art. 96, que no se ocupa de una cuota soportada negativa: es la regla de las deducciones en
    cuota, que son minoraciones y cuyo importe nunca es negativo, de modo que una rectificación de
    compra con signo negativo no aumenta la cuota a ingresar. La regla no alcanza a las bases ni a
    los sumandos de una base, que conservan su signo (ADR 023 §2).
13. **`prorrata_rule_applies` es la remisión del art. 96.tres** (ADR 022, dudas del mismo lote,
    punto 3): vale `true` siempre que se reconozca una deducción de los arts. 95 y 96, y no solo
    cuando la cuota deducible sea positiva, porque el precepto nombra «las deducciones establecidas
    en el presente artículo y en el anterior» sin graduarlas.
14. **Redondeo: no hay ninguno que hacer** (ADR 003 §3.d). Las tres magnitudes del módulo son
    fracciones `decimal` en `[0, 1]`, que no se convierten a `money`, y el importe deducible es la
    cuota legal que entrega el llamador o `$0.00`: no hay producto ni división que encadenar ni
    cadena que arrastrar en `decimal`.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave4_backlog/iva_nucleo.json`, ticket
`W4-IVA-06`, huella `597a1183476f8bc09e9cc7ce49538318a7c7c5087cfdb22e2439c0641afffa72`). Se pega
completa y sin cambios; no se modifica sin pasar por el Planner.

```catala-metadata
declaration enumeration IvaNonAffectationClass:
  # Art. 95.dos, números 1.º a 5.º
  -- UsedAlternatelyInNonBusinessActivities
  -- UsedSimultaneouslyInBusinessAndPrivateNeeds
  -- NotRecordedInOfficialBooksOrRegisters
  -- NotIntegratedInBusinessAssets
  -- UsedForPersonalNeedsOfTheTaxpayerOrStaff

declaration scope IvaAffectationDeduction:
  # Art. 95.uno y 95.dos: bienes que no se afectan directa y exclusivamente.
  # `non_affectation_class` es opcional: ausente significa que no concurre
  # ninguna de las cinco causas enumeradas del 95.dos, sea porque el bien está
  # afecto directa y exclusivamente (95.uno) o porque la causa de no afectación
  # es una de las que el precepto admite «entre otros» (ADR 022 §2).
  input goods_affected_directly_and_exclusively content boolean
  input non_affectation_class content optional of IvaNonAffectationClass
  # Art. 95.dos.5.º, excepción final: el alojamiento gratuito en los locales o
  # instalaciones de la empresa del personal encargado de la vigilancia y
  # seguridad de los mismos y los servicios económicos y socio-culturales del
  # personal al servicio de la actividad quedan fuera del número 5.º, luego no
  # caen en la no afectación y se deducen (ADR 022 §2).
  input free_lodging_for_surveillance_and_security_staff content boolean
  input economic_and_socio_cultural_services_for_staff content boolean
  output deductible_share content decimal

declaration enumeration IvaVehicleClass:
  # Art. 95.tres, regla 2.ª
  -- PassengerCarTrailerMotorcycleOrMoped
  -- OtherInvestmentGood

declaration scope IvaInvestmentGoodsAffectationDeduction:
  # Art. 95.tres: presunción del 50 por 100 y supuestos del 100 por 100.
  input vehicle_class content IvaVehicleClass
  input vehicle_in_full_attribution_list content boolean
  input expected_business_use_share content decimal
  input proven_effective_business_use_share content optional of decimal
  internal presumed_share content decimal
  # Art. 95.tres.3.ª: `applied_business_use_share` es la fracción aplicada
  # inicialmente —el grado previsible de la regla 1.ª o la presunción del 50 o
  # del 100 por 100 de la regla 2.ª— y nunca el grado efectivo acreditado, que es
  # el que obliga a regularizar por el procedimiento del capítulo I del título
  # VIII (ADR 022 §2).
  output applied_business_use_share content decimal
  output regularisation_required content boolean

declaration enumeration IvaNonDeductibleExpenseClass:
  # Art. 96.uno, números 1.º, 3.º, 4.º, 5.º y 6.º
  -- JewelleryPreciousStonesPearlsOrGoldOrPlatinumObjects
  -- FoodBeveragesAndTobacco
  -- ShowsAndRecreationalServices
  -- AttentionToClientsEmployeesOrThirdParties
  -- TravelAccommodationAndRestorationServices

declaration scope IvaNonDeductibleExpenses:
  # Art. 96.uno, 96.dos y 96.tres: exclusiones y restricciones del derecho a
  # deducir.
  input expense_class content IvaNonDeductibleExpenseClass
  input quota_amount content money
  input free_samples_or_low_value_advertising content boolean
  # Cubre las dos excepciones que el art. 96.dos enuncia por separado —número 2.º, bienes
  # destinados exclusivamente a ser objeto de entrega o cesión de uso a título oneroso, y
  # número 3.º, servicios recibidos para ser prestados como tales a título oneroso—, porque
  # el hecho que las activa es el mismo y la interfaz tiene un solo booleano (ADR 026 §3.2).
  input destined_to_be_delivered_for_consideration content boolean
  input exclusively_industrial_commercial_agrarian_clinical_or_scientific content boolean
  input fiscally_deductible_for_irpf_or_corporate_income_tax content boolean
  internal deduction_allowed content boolean
  # Las excepciones de los números 5.º a) y b) y 6.º del apartado uno y de los números 1.º a
  # 3.º del apartado dos son hechos independientes que pueden concurrir sobre la misma
  # cuota: la regla que las exprese no puede levantar `Conflict` ni usar condiciones
  # negativas, y una cadena de `exception` de la misma consecuencia las resuelve como la
  # disyunción que la Ley enuncia (ADR 003 §4.3 y ADR 026 §3.2).
  # `deductible_amount` es una deducción en cuota y se acota en $0: una cuota soportada
  # negativa no minora la liquidación por debajo de cero (ADR 003 §4.1, ADR 023 §2 y
  # ADR 026 §3.1).
  output deductible_amount content money
  output prorrata_rule_applies content boolean
```

## Artículo 95. Limitaciones del derecho a deducir.

###### Artículo 95. Limitaciones del derecho a deducir.

Uno. Los empresarios o profesionales no podrán deducir las cuotas soportadas o satisfechas por las adquisiciones o importaciones de bienes o servicios que no se afecten, directa y exclusivamente, a su actividad empresarial o profesional.

Dos. No se entenderán afectos directa y exclusivamente a la actividad empresarial o profesional, entre otros:

1.º Los bienes que se destinen habitualmente a dicha actividad y a otras de naturaleza no empresarial ni profesional por períodos de tiempo alternativos.

2.º Los bienes o servicios que se utilicen simultáneamente para actividades empresariales o profesionales y para necesidades privadas.

3.º Los bienes o derechos que no figuren en la contabilidad o registros oficiales de la actividad empresarial o profesional del sujeto pasivo.

4.º Los bienes y derechos adquiridos por el sujeto pasivo que no se integren en su patrimonio empresarial o profesional.

5.º Los bienes destinados a ser utilizados en la satisfacción de necesidades personales o particulares de los empresarios o profesionales, de sus familiares o del personal dependiente de los mismos, con excepción de los destinados al alojamiento gratuito en los locales o instalaciones de la empresa del personal encargado de la vigilancia y seguridad de los mismos, y a los servicios económicos y socio-culturales del personal al servicio de la actividad.

Tres. No obstante lo dispuesto en los apartados anteriores, las cuotas soportadas por la adquisición, importación, arrendamiento o cesión de uso por otro título de los bienes de inversión que se empleen en todo o en parte en el desarrollo de la actividad empresarial o profesional podrán deducirse de acuerdo con las siguientes reglas:

1.ª Cuando se trate de bienes de inversión distintos de los comprendidos en la regla siguiente, en la medida en que dichos bienes vayan a utilizarse previsiblemente, de acuerdo con criterios fundados, en el desarrollo de la actividad empresarial o profesional.

2.ª Cuando se trate de vehículos automóviles de turismo y sus remolques, ciclomotores y motocicletas, se presumirán afectados al desarrollo de la actividad empresarial o profesional en la proporción del 50 por 100.

A estos efectos, se considerarán automóviles de turismo, remolques, ciclomotores y motocicletas los definidos como tales en el anexo del Real Decreto Legislativo 339/1990, de 2 de marzo, por el que se aprueba el texto articulado de la Ley sobre Tráfico, Circulación de Vehículos a Motor y Seguridad Vial, así como los definidos como vehículos mixtos en dicho anexo y, en todo caso, los denominados vehículos todo terreno o tipo "jeep''.

No obstante lo dispuesto en esta regla 2.ª, los vehículos que se relacionan a continuación se presumirán afectados al desarrollo de la actividad empresarial o profesional en la proporción del 100 por 100:

a) Los vehículos mixtos utilizados en el transporte de mercancías.

b) Los utilizados en la prestación de servicios de transporte de viajeros mediante contraprestación.

c) Los utilizados en la prestación de servicios de enseñanza de conductores o pilotos mediante contraprestación.

d) Los utilizados por sus fabricantes en la realización de pruebas, ensayos, demostraciones o en la promoción de ventas.

e) Los utilizados en los desplazamientos profesionales de los representantes o agentes comerciales.

f) Los utilizados en servicios de vigilancia.

3.ª Las deducciones a que se refieren las reglas anteriores deberán regularizarse cuando se acredite que el grado efectivo de utilización de los bienes en el desarrollo de la actividad empresarial o profesional es diferente del que se haya aplicado inicialmente.

La mencionada regularización se ajustará al procedimiento establecido en el capítulo I del título VIII de esta Ley para la deducción y regularización de las cuotas soportadas por la adquisición de los bienes de inversión, sustituyendo el porcentaje de operaciones que originan derecho a la deducción respecto del total por el porcentaje que represente el grado de utilización en el desarrollo de la actividad empresarial o profesional.

4.ª El grado de utilización en el desarrollo de la actividad empresarial o profesional deberá acreditarse por el sujeto pasivo por cualquier medio de prueba admitido en derecho. No será medio de prueba suficiente la declaración-liquidación presentada por el sujeto pasivo ni la contabilización o inclusión de los correspondientes bienes de inversión en los registros oficiales de la actividad empresarial o profesional.

5.ª A efectos de lo dispuesto en este apartado, no se entenderán afectos en ninguna proporción a una actividad empresarial o profesional los bienes que se encuentren en los supuestos previstos en los números 3.º y 4.º del apartado dos de este artículo.

Cuatro. Lo dispuesto en el apartado anterior será también de aplicación a las cuotas soportadas o satisfechas por la adquisición o importación de los siguientes bienes y servicios directamente relacionados con los bienes a que se refiere dicho apartado:

1.º Accesorios y piezas de recambio para los mencionados bienes.

2.º Combustibles, carburantes, lubrificantes y productos energéticos necesarios para su funcionamiento.

3.º Servicios de aparcamiento y utilización de vías de peaje.

4.º Rehabilitación, renovación y reparación de los mismos.

- <small>Se modifican los apartado 3 y 4 por el art. 6.12 de la Ley 66/1997, de 30 de diciembre. [Ref. BOE-A-1997-28053](https://www.boe.es/buscar/doc.php?id=BOE-A-1997-28053)</small>


La afectación del art. 95 y el juego de las cinco causas del apartado dos se publican en un solo
`scope` (notas 1 a 3 y 11).

```catala
scope IvaAffectationDeduction:
  # Contrato del llamador (art. 95.uno): «las cuotas soportadas o satisfechas por las adquisiciones
  # o importaciones de bienes o servicios que no se afecten, directa y exclusivamente, a su
  # actividad empresarial o profesional».
  # -- goods_affected_directly_and_exclusively: el bien o servicio se afecta directa y
  #    exclusivamente a la actividad empresarial o profesional.
  # Contrato del llamador (art. 95.dos): la causa de no afectación que concurre, o `Absent` cuando
  # no concurre ninguna de las cinco, sea porque el bien está afecto (art. 95.uno) o porque la causa
  # es una de las que el precepto admite con «entre otros» (nota 2).
  # -- non_affectation_class: causa de no afectación acreditada, si la hay.
  # Contrato del llamador (art. 95.dos.5.º, excepción final): «los destinados al alojamiento
  # gratuito en los locales o instalaciones de la empresa del personal encargado de la vigilancia y
  # seguridad de los mismos, y a los servicios económicos y socio-culturales del personal al
  # servicio de la actividad».
  # -- free_lodging_for_surveillance_and_security_staff: concurre la primera excepción.
  # -- economic_and_socio_cultural_services_for_staff: concurre la segunda.

  # Art. 95.uno y 95.dos: la falta de afectación directa y exclusiva deja la fracción en 0, que es el
  # «no podrán deducir las cuotas soportadas o satisfechas» del apartado uno y la no afectación de
  # las cinco causas del apartado dos (nota 1). Es la regla general, que las dos siguientes
  # desplazan.
  label art_95_no_direct_and_exclusive_affectation
  definition deductible_share equals 0.0

  # Art. 95.uno, leído al revés: el bien o servicio afecto directa y exclusivamente a la actividad
  # empresarial o profesional se deduce íntegro. La regla escribe el supuesto en positivo y sin
  # condición negativa (AGENTS.md §1.2).
  label art_95_uno_direct_and_exclusive_affectation
  exception art_95_no_direct_and_exclusive_affectation
  definition deductible_share
  under condition goods_affected_directly_and_exclusively
  consequence equals 100%

  # Art. 95.dos.5.º: «con excepción de los destinados al alojamiento gratuito [...] y a los servicios
  # económicos y socio-culturales del personal». Las dos excepciones devuelven el bien a la regla
  # del apartado uno y, con ella, a la deducción íntegra (nota 3 y ADR 022 §2.1); se prueban solo
  # contra la causa del número 5.º, que es la que exceptúan.
  label art_95_dos_5_personal_needs_exceptions
  exception art_95_uno_direct_and_exclusive_affectation
  definition deductible_share
  under condition
    (match non_affectation_class with pattern
     -- Absent: false
     -- Present content cause:
         cause = UsedForPersonalNeedsOfTheTaxpayerOrStaff
           and (free_lodging_for_surveillance_and_security_staff
                  or economic_and_socio_cultural_services_for_staff))
  consequence equals 100%

```

### Tres. Bienes de inversión, vehículos y accesorios

La presunción del 50 por 100, los supuestos del 100 por 100 de la regla 2.ª y la regularización
de la regla 3.ª se publican en un segundo `scope` (notas 4 a 7).

```catala
scope IvaInvestmentGoodsAffectationDeduction:
  # Contrato del llamador (art. 95.tres, regla 2.ª): la clase del bien de inversión a efectos de la
  # presunción.
  # -- vehicle_class: vehículo automóvil de turismo, sus remolques, ciclomotor o motocicleta, o
  #    cualquier otro bien de inversión.
  # Contrato del llamador (art. 95.tres, regla 2.ª, párrafo segundo): «los vehículos que se
  # relacionan a continuación se presumirán afectados [...] en la proporción del 100 por 100», con
  # las seis letras a) a f), entre ellas los mixtos de transporte de mercancías, los de transporte de
  # viajeros o de enseñanza de conductores mediante contraprestación, los de pruebas y promoción de
  # ventas del fabricante, los desplazamientos de representantes y los de vigilancia.
  # -- vehicle_in_full_attribution_list: el vehículo está en uno de los seis supuestos.
  # Contrato del llamador (art. 95.tres, regla 1.ª): «en la medida en que dichos bienes vayan a
  # utilizarse previsiblemente, de acuerdo con criterios fundados, en el desarrollo de la actividad
  # empresarial o profesional».
  # -- expected_business_use_share: grado previsible de utilización empresarial, como fracción.
  # Contrato del llamador (art. 95.tres, regla 3.ª): «el grado efectivo de utilización de los bienes
  # en el desarrollo de la actividad», cuando se acredite; `Absent` si no se acredita.
  # -- proven_effective_business_use_share: grado efectivo acreditado, como fracción.

  # Art. 95.tres, regla 2.ª: «se presumirán afectados [...] en la proporción del 50 por 100» y, para
  # los vehículos de las letras a) a f), «en la proporción del 100 por 100». La regla 1.ª no presume
  # nada: los demás bienes de inversión se deducen en el grado previsible que acredita el llamador
  # (nota 4).
  definition presumed_share equals
    match vehicle_class with pattern
    -- PassengerCarTrailerMotorcycleOrMoped:
        (if vehicle_in_full_attribution_list then 100% else 50%)
    -- OtherInvestmentGood: expected_business_use_share

  # Art. 95.tres, reglas 1.ª y 2.ª: la fracción que se aplica inicialmente, acotada en `[0, 1]`
  # porque prorratea la cuota (nota 5 y ADR 003 §3.e.2).
  definition applied_business_use_share equals
    Decimal.max of (0.0, Decimal.min of (1.0, presumed_share))

  # Art. 95.tres, regla 3.ª: «deberán regularizarse cuando se acredite que el grado efectivo de
  # utilización [...] es diferente del que se haya aplicado inicialmente». El grado efectivo se
  # compara tal como llega, sin acotarlo, y sin él no hay nada que acreditar (nota 6).
  definition regularisation_required equals
    match proven_effective_business_use_share with pattern
    -- Absent: false
    -- Present content effective_share:
        not (effective_share = applied_business_use_share)

```

## Artículo 96. Exclusiones y restricciones del derecho a deducir.

###### Artículo 96. Exclusiones y restricciones del derecho a deducir.

Uno. No podrán ser objeto de deducción, en ninguna proporción, las cuotas soportadas como consecuencia de la adquisición, incluso por autoconsumo, importación, arrendamiento, transformación, reparación, mantenimiento o utilización de los bienes y servicios que se indican a continuación y de los bienes y servicios accesorios o complementarios a los mismos:

1.º Las joyas, alhajas, piedras preciosas, perlas naturales o cultivadas, y objetos elaborados total o parcialmente con oro o platino.

A efectos de este impuesto se considerarán piedras preciosas el diamante, el rubí, el zafiro, la esmeralda, el aguamarina, el ópalo y la turquesa.

2.º **(Suprimido)**

3.º Los alimentos, las bebidas y el tabaco.

4.º Los espectáculos y servicios de carácter recreativo.

5.º Los bienes o servicios destinados a atenciones a clientes, asalariados o a terceras personas.

No tendrán esta consideración:

a) Las muestras gratuitas y los objetos publicitarios de escaso valor definidos en el artículo 7, números 2.o y 4.o de esta Ley.

b) Los bienes destinados exclusivamente a ser objeto de entrega o cesión de uso, directamente o mediante transformación, a título oneroso, que, en un momento posterior a su adquisición, se destinasen a atenciones a clientes, asalariados o terceras personas.

6.º Los servicios de desplazamiento o viajes, hostelería y restauración, salvo que el importe de los mismos tuviera la consideración de gasto fiscalmente deducible a efectos del Impuesto sobre la Renta de las Personas Físicas o del Impuesto sobre Sociedades.

Dos. Se exceptúan de lo dispuesto en el apartado anterior las cuotas soportadas con ocasión de las operaciones mencionadas en ellos y relativas a los siguientes bienes y servicios:

1.º Los bienes que objetivamente considerados sean de exclusiva aplicación industrial, comercial, agraria, clínica o científica.

2.º Los bienes destinados exclusivamente a ser objeto de entrega o cesión de uso a título oneroso, directamente o mediante transformación por empresarios o profesionales dedicados con habitualidad a la realización de tales operaciones.

3.º Los servicios recibidos para ser prestados como tales a título oneroso por empresarios o profesionales dedicados con habitualidad a la realización de dichas operaciones.

Tres. Las deducciones establecidas en el presente artículo y en el anterior se ajustarán también a las condiciones y requisitos previstos en el capítulo I del título VIII de esta Ley y, en particular, los que se refieren a la regla de prorrata.

- <small>Se suprime el número 2º del apartado 1 por el art. 6.8 de la Ley 55/1999, de 29 de diciembre. [Ref. BOE-A-1999-24786](https://www.boe.es/buscar/doc.php?id=BOE-A-1999-24786).</small>

- <small>Se modifica por el art. 6.13 de la Ley 66/1997, de 30 de diciembre. [Ref. BOE-A-1997-28053](https://www.boe.es/buscar/doc.php?id=BOE-A-1997-28053)</small>

- <small>Se modifica el apartado 1.4º por el art. 17.6 de la Ley 42/1994, de 30 de noviembre. [Ref. BOE-A-1994-28968](https://www.boe.es/buscar/doc.php?id=BOE-A-1994-28968)</small>


Las cinco clases del apartado uno, las vías de rescate del apartado dos y la remisión del
apartado tres se publican en un tercer `scope` (notas 8 a 13).

```catala
scope IvaNonDeductibleExpenses:
  # Contrato del llamador (art. 96.uno, números 1.º, 3.º, 4.º, 5.º y 6.º): la clase de bien o
  # servicio a la que corresponde la cuota soportada. El número 2.º está suprimido y no tiene
  # variante (nota 8).
  # -- expense_class: clase del gasto.
  # Contrato del llamador (art. 96.uno): «las cuotas soportadas como consecuencia de la adquisición,
  # incluso por autoconsumo, importación, arrendamiento, transformación, reparación, mantenimiento o
  # utilización».
  # -- quota_amount: cuota soportada por la operación, con su signo.
  # Contrato del llamador (art. 96.uno.5.º, letra a)): «las muestras gratuitas y los objetos
  # publicitarios de escaso valor definidos en el artículo 7, números 2.o y 4.o de esta Ley».
  # -- free_samples_or_low_value_advertising: el bien es una muestra gratuita u objeto publicitario
  #    de escaso valor.
  # Contrato del llamador (art. 96.uno.5.º, letra b) y art. 96.dos, números 2.º y 3.º): el bien o
  # servicio se destina a ser objeto de entrega o cesión de uso a título oneroso (nota 10 y ADR 026
  # §3.3).
  # -- destined_to_be_delivered_for_consideration: destino a entrega o prestación onerosa.
  # Contrato del llamador (art. 96.dos.1.º): «los bienes que objetivamente considerados sean de
  # exclusiva aplicación industrial, comercial, agraria, clínica o científica».
  # -- exclusively_industrial_commercial_agrarian_clinical_or_scientific: concurre el supuesto.
  # Contrato del llamador (art. 96.uno.6.º): «salvo que el importe de los mismos tuviera la
  # consideración de gasto fiscalmente deducible a efectos del Impuesto sobre la Renta de las
  # Personas Físicas o del Impuesto sobre Sociedades».
  # -- fiscally_deductible_for_irpf_or_corporate_income_tax: el gasto es fiscalmente deducible.

  # Art. 96.uno: «No podrán ser objeto de deducción, en ninguna proporción, las cuotas soportadas
  # [...]». Es la regla general de las cinco clases, que las vías de rescate desplazan.
  label art_96_uno_non_deductible_expenses
  definition deduction_allowed equals false

  # Art. 96.uno.5.º, letra a): las muestras gratuitas y los objetos publicitarios de escaso valor «no
  # tendrán esta consideración» de atenciones a clientes, asalariados o terceras personas. El
  # precepto la escribe dentro del número 5.º, así que solo alcanza a esa clase (nota 11).
  label art_96_uno_5_a_free_samples_or_low_value_advertising
  exception art_96_uno_non_deductible_expenses
  definition deduction_allowed
  under condition
    expense_class = AttentionToClientsEmployeesOrThirdParties
      and free_samples_or_low_value_advertising
  consequence equals true

  # Art. 96.uno.5.º, letra b): los bienes destinados exclusivamente a ser objeto de entrega o cesión
  # de uso a título oneroso tampoco son atenciones. Y el art. 96.dos, números 2.º y 3.º, exceptúan
  # del apartado uno los bienes y servicios destinados a una entrega o prestación a título oneroso:
  # el hecho que los activa es el mismo y entra por una sola entrada (nota 10 y ADR 026 §3.3).
  label art_96_uno_5_b_and_96_dos_2_3_delivered_for_consideration
  exception art_96_uno_5_a_free_samples_or_low_value_advertising
  definition deduction_allowed
  under condition destined_to_be_delivered_for_consideration
  consequence equals true

  # Art. 96.uno.6.º: los servicios de desplazamiento, hostelería y restauración se deducen «salvo
  # que el importe de los mismos tuviera la consideración de gasto fiscalmente deducible». La
  # excepción se escribe dentro del número 6.º y solo alcanza a esa clase (nota 11).
  label art_96_uno_6_fiscally_deductible_travel_accommodation_and_restoration
  exception art_96_uno_5_b_and_96_dos_2_3_delivered_for_consideration
  definition deduction_allowed
  under condition
    expense_class = TravelAccommodationAndRestorationServices
      and fiscally_deductible_for_irpf_or_corporate_income_tax
  consequence equals true

  # Art. 96.dos.1.º: «Se exceptúan de lo dispuesto en el apartado anterior las cuotas soportadas con
  # ocasión de las operaciones mencionadas en ellos y relativas a [...] los bienes que objetivamente
  # considerados sean de exclusiva aplicación industrial, comercial, agraria, clínica o científica».
  # El apartado dos alcanza a todas las clases del apartado uno.
  label art_96_dos_1_exclusive_industrial_commercial_agrarian_clinical_or_scientific
  exception art_96_uno_6_fiscally_deductible_travel_accommodation_and_restoration
  definition deduction_allowed
  under condition exclusively_industrial_commercial_agrarian_clinical_or_scientific
  consequence equals true

  # Art. 96.uno con el art. 96.dos: la cuota que entra es la que se deduce y, cuando ninguna vía la
  # rescata, la deducción es nula. El suelo de `$0` del resultado es la regla de las deducciones en
  # cuota —una minoración no puede aumentar la cuota a ingresar— y no una lectura del art. 96
  # (nota 12, ADR 003 §4.1 y ADR 026 §3.1).
  definition deductible_amount equals
    Money.max of $0, (if deduction_allowed then quota_amount else $0.00)

  # Art. 96.tres: «Las deducciones establecidas en el presente artículo y en el anterior se ajustarán
  # también a las condiciones y requisitos previstos en el capítulo I del título VIII de esta Ley y,
  # en particular, los que se refieren a la regla de prorrata». La remisión se publica siempre que
  # se reconozca una deducción de los arts. 95 y 96, y no solo cuando su importe sea positivo
  # (nota 13).
  definition prorrata_rule_applies equals deduction_allowed

```
