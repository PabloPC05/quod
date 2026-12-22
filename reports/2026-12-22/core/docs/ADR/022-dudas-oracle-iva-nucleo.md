# ADR-022: Dudas del Oracle de la Oleada 4C (IVA, núcleo) — el reparto del art. 79.dos, la afectación del art. 95 y los requisitos y el devengo de los arts. 97 y 98

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 4C, núcleo del Impuesto sobre el Valor Añadido; cierra las siete
  dudas con `needs_adr` —cuatro de ellas de severidad alta— que el Oracle escaló en `W4-IVA-02`, `W4-IVA-06`
  y `W4-IVA-07`)
- **Ámbito:** LIVA 37/1992 art. 79.dos; art. 95.uno, art. 95.dos número 5.º y art. 95.tres regla 3.ª;
  arts. 97.dos, 97.tres, 97.cuatro y 98.uno a 98.cuatro, con las remisiones del art. 97.uno números 2.º y 4.º
  al art. 164.uno.6.º y del art. 97.dos a los arts. 100 y 114.dos
- **Fuentes:**
  - LIVA (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIVA_37_1992`: `BOE-A-1992-28740`, commit
    `0867881142a53c353d9a33b19995bfa3eec1d349`, SHA-256
    `3bdbda4a0303edf10f8a9c4d5d6288fafacbe1deeef64412e1995d7bfc7b3b10`, 985.119 bytes, `last_updated`
    `2027-01-01`. Todas las citas de este ADR están comprobadas contra ese fichero,
    `sources/liva_37_1992/2026/BOE-A-1992-28740.md`, y se citan por línea (`:NNNN`).
  - `docs/ADR/003-convenciones-de-modelado.md`: `money` frente a `decimal` y redondeo único (§3) y
    conservación del signo y precondiciones del llamador (§4).
  - `docs/ADR/014-dudas-planner-iva-nucleo.md`: la congelación de los catorce módulos y las decisiones
    transversales de la oleada (§1 a §11). Este ADR no la reabre: la enmienda donde la spec congelada no fijaba
    un resultado.
  - `docs/wave4_backlog/iva_nucleo.json`: el fragmento congelado, antes y después de este ADR.
  - Informes del Oracle de los tres tickets (`docs/ticket_reports/<ticket>__oracle.json` en las ramas
    `wave-2c/W4-IVA-02/oracle`, `wave-2c/W4-IVA-06/oracle` y `wave-2c/W4-IVA-07/oracle`), leídos sin abrir el
    código del Coder de las ramas `…/coder`, como exige `AGENTS.md` §5.2.

## Contexto y ambigüedad detectada

El Planner congeló los catorce módulos del núcleo del IVA en `docs/wave4_backlog/iva_nucleo.json` con una
`catala-metadata` por ticket que declara la interfaz de cada `scope` y cita el precepto en un comentario, pero
no fija todas las semánticas: el Planner congeló **qué campos** existen, y el Oracle, que calcula sus casos a
mano desde el BOE, ha encontrado siete puntos donde dos lecturas de esa interfaz dan resultados distintos sin
que el texto legal permita descartar una. Cuatro son de severidad alta y bloquean el cierre de la tanda
(`collect_reports.py --strict` rechaza una duda con `needs_adr`):

1. **El reparto del art. 79.dos cuando la suma de valores de mercado es nula** (`W4-IVA-02`). La proporción es
   un cociente con denominador cero y el precepto no dice qué vale entonces `split_applies` ni qué valen las
   dos bases. Es el único caso del fichero del Oracle que su implementación de referencia no satisface.
2. **La excepción del art. 95.dos.5.º no tiene campo** (`W4-IVA-06`). El precepto exceptúa de la no afectación
   dos supuestos que, con la metadata congelada, el módulo no puede distinguir de una no afectación ordinaria.
3. **`non_affectation_class` es obligatorio y todas sus variantes afirman una causa de no afectación**
   (`W4-IVA-06`): el supuesto del art. 95.uno —bien afecto directa y exclusivamente— solo se puede expresar
   afirmando un hecho falso sobre el bien.
4. **`applied_business_use_share` no dice si es la fracción inicial o la resultante** (`W4-IVA-06`), y las dos
   lecturas se distinguen justo en el supuesto de la regla 3.ª.
5. **La porción del art. 97.cuatro no dice sobre qué importe se aplica** (`W4-IVA-07`): sobre la cuota
   repercutida al adquirente o sobre el importe reclamado.
6. **El art. 98.cuatro no tiene fecha propia en el contrato** (`W4-IVA-07`): el devengo que cita es el de las
   entregas posteriores de los bienes, distinto del devengo general del art. 98.uno.
7. **`deduction_period_is_open` no dice a qué supuestos alcanza** (`W4-IVA-07`): el plazo del art. 97.dos se
   predica en su segundo inciso solo de la cuota justificada con documento rectificativo.

Las siete se cierran en §1, §2 y §3. Las dudas del mismo lote marcadas con `needs_adr: false` se atienden
en §1.2, §1.3, §3.4 y §3.5 cuando tocan a la metadata, y en el apartado «Dudas del mismo lote que este ADR no
cambia» cuando son lecturas que no mueven la interfaz congelada.

## Decisiones

### 1. Art. 79.dos: `split_applies` es la aplicabilidad del reparto y un reparto con valor de mercado nulo vale $0.00

El párrafo primero dice: «Cuando en una misma operación y por precio único se entreguen bienes o se presten
servicios de diversa naturaleza, incluso en los supuestos de transmisión de la totalidad o parte de un
patrimonio empresarial, la base imponible correspondiente a cada uno de ellos se determinará en proporción al
valor de mercado de los bienes entregados o de los servicios prestados» (`:3165`). El párrafo segundo añade:
«Lo dispuesto en el párrafo anterior no se aplicará cuando dichos bienes o servicios constituyan el objeto de
prestaciones accesorias de otra principal sujeta al impuesto» (`:3167`).

#### 1.1. Qué significa `split_applies`

**Decisión.** `split_applies` publica si el reparto del párrafo primero **rige para esta operación**, es decir,
si el párrafo segundo no lo excluye por accesoriedad. Es, por tanto, un predicado legal y no un informe sobre
si el cociente es calculable: en el scope, `split_applies` es la negación de
`is_accessory_prestation_of_a_principal_operation`. La operación «de diversa naturaleza con precio único» no
la declara el booleano, la afirma el llamador al invocar el scope.

**Fundamento.** El único límite que el precepto pone al reparto es la accesoriedad del párrafo segundo. La
lectura rival —«se pudo repartir»— haría depender un booleano legal del valor de los datos y dejaría al
llamador sin forma de distinguir «la regla no se aplica» de «los datos son incoherentes», que son dos hechos
distintos y con consecuencias distintas: en el primero el precio se grava con la operación principal, en el
segundo el llamador ha entregado una operación imposible.

#### 1.2. El resultado cuando la suma de valores de mercado es $0.00

**Decisión.** Con `goods_market_value` y `services_market_value` en $0.00, el reparto del párrafo primero sigue
rigiendo y:

- `split_applies` vale `true`;
- `goods_taxable_base` vale $0.00 y `services_taxable_base` vale $0.00.

Las dos bases son $0.00 porque la proporción `0,00 / 0,00` no tiene valor y el módulo no reparte el precio
único por otra vía: no lo asigna por mitades, no lo asigna a la parte con más valor de mercado y no lo deja en
una base residual, porque ninguna de esas tres reglas está en el BOE y elegir una sería inventar una cifra.
Con un precio único positivo y un valor de mercado total nulo la operación es económicamente incoherente
—bienes y servicios sin valor alguno con un precio positivo—, así que ese dato es un **error del llamador**
que el módulo no sanciona ni corrige (ADR 003 §4.4, igual que con un importe negativo). En el supuesto
coherente —precio único también nulo— el reparto de $0.00 da $0.00 en las dos bases y la suma coincide con el
precio.

**Consecuencia para el contrato.** `zero_divisor_fields` sigue declarando `goods_market_value` y
`services_market_value` del ticket `W4-IVA-02`, como ya hacía: la puerta de fronteras prueba el divisor en `0`
y el módulo tiene que devolver un valor definido, no una excepción de ejecución. Lo que este ADR prohíbe es
que ese valor definido sea un reparto inventado del precio.

**Redondeo.** Ninguno: las dos bases del supuesto nulo son el literal $0.00, sin producto ni división, y la
proporción del supuesto ordinario se compone en `decimal` y se aplica una sola vez al precio único (ADR 003
§3.c.1, `rounding_notes` del ticket).

#### 1.3. El resultado cuando la accesoriedad excluye el reparto (duda media del mismo informe)

El párrafo segundo excluye el reparto y no dice qué valen las dos salidas de importe. **Decisión.** Las dos
bases valen $0.00 y `split_applies` vale `false`: los bienes o servicios accesorios se gravan con la
operación principal, cuya base determina el art. 78 y que el llamador calcula sin este scope. El $0.00 de las
dos bases no es un precio perdido sino la constancia de que el reparto no atribuye nada a las partes, y por
eso el llamador solo puede sumar `goods_taxable_base` y `services_taxable_base` al precio único cuando
`split_applies` es `true`.

### 2. Art. 95: la excepción del número 5.º entra como dos booleanos, `non_affectation_class` pasa a opcional y la fracción aplicada es la inicial

El art. 95.uno dice: «Los empresarios o profesionales no podrán deducir las cuotas soportadas o satisfechas por
las adquisiciones o importaciones de bienes o servicios que no se afecten, directa y exclusivamente, a su
actividad empresarial o profesional» (`:4111`). El art. 95.dos abre la enumeración con «No se entenderán
afectos directa y exclusivamente a la actividad empresarial o profesional, **entre otros**» (`:4113`) y su
número 5.º dice: «Los bienes destinados a ser utilizados en la satisfacción de necesidades personales o
particulares de los empresarios o profesionales, de sus familiares o del personal dependiente de los mismos,
con excepción de los destinados al alojamiento gratuito en los locales o instalaciones de la empresa del
personal encargado de la vigilancia y seguridad de los mismos, y a los servicios económicos y socio-culturales
del personal al servicio de la actividad» (`:4123`). La regla 3.ª del art. 95.tres manda regularizar «cuando se
acredite que el grado efectivo de utilización de los bienes en el desarrollo de la actividad empresarial o
profesional es diferente del que se haya aplicado inicialmente» (`:4147`).

#### 2.1. La excepción del art. 95.dos.5.º entra como dos booleanos y devuelve el bien a la regla general

**Decisión.** `IvaAffectationDeduction` recibe dos entradas booleanas nuevas:

| Entrada | Supuesto del precepto |
| :--- | :--- |
| `free_lodging_for_surveillance_and_security_staff` | «los destinados al alojamiento gratuito en los locales o instalaciones de la empresa del personal encargado de la vigilancia y seguridad de los mismos» (`:4123`) |
| `economic_and_socio_cultural_services_for_staff` | «los servicios económicos y socio-culturales del personal al servicio de la actividad» (`:4123`) |

Cuando la clase del número 5.º concurre y una de las dos excepciones se acredita, el bien **no** cae en la no
afectación y `deductible_share` vale 1 (100 %), porque la excepción del número 5.º lo devuelve al art. 95.uno,
que solo exige la afectación directa y exclusiva. No se devuelve un importe: la cuota y la prorrata son de
otros scopes (arts. 96 y 104 a 106).

**Fundamento.** Sin las dos entradas, la única respuesta posible con la metadata anterior era fracción 0, es
decir, negar la deducción de cuotas que el precepto exceptúa expresamente. Se modelan como dos booleanos y no
como dos variantes de la enumeración porque no son causas de no afectación —el precepto las escribe como
excepciones **a** una causa— ni clases excluyentes entre sí.

#### 2.2. `non_affectation_class` pasa a `optional of IvaNonAffectationClass`

**Decisión.** La entrada `non_affectation_class` de `IvaAffectationDeduction` cambia de tipo a
`optional of IvaNonAffectationClass`. Su ausencia significa: **no concurre ninguna de las cinco causas
enumeradas del art. 95.dos**. El reparto de supuestos queda así:

| `goods_affected_directly_and_exclusively` | `non_affectation_class` | Lectura |
| :--- | :--- | :--- |
| `true` | ausente | Art. 95.uno: el bien se afecta directa y exclusivamente; `deductible_share` = 1 |
| `false` | presente | Concurre una de las cinco causas del art. 95.dos; `deductible_share` = 0, salvo las excepciones de §2.1 |
| `false` | ausente | No afectación por una causa que el «entre otros» del art. 95.dos admite y que no es ninguna de las cinco; `deductible_share` = 0 |

Las tres combinaciones son legales y ninguna obliga al llamador a afirmar un hecho falso sobre el bien. Que el
booleano y la clase se contradigan —booleano `true` con una clase de no afectación presente, o `false` con la
causa enumerada que el llamador no quiere afirmar— es error del llamador (ADR 003 §4.4).

**Fundamento y alternativa descartada.** Se prefiere el opcional a añadir a la enumeración un constructor de
«no aplica»: una variante que no es una causa de no afectación dentro de una enumeración de causas obliga a que
todo consumidor del tipo la trate como un caso más y rompe la lectura del nombre `IvaNonAffectationClass`,
mientras que el opcional ausente ya significa «no hay causa» sin tocar el resto de variantes. La lista abierta
del precepto («entre otros», `:4113`) es la segunda razón: con un constructor obligatorio, la no afectación por
una causa no enumerada solo se podría expresar afirmando una de las cinco.

**Nota de glosario.** Las tres entradas nuevas son campos locales de un módulo y nadie más los consume, así que
no necesitan fila en `docs/GLOSSARY.md`, que solo recoge lo que se deduce a mano (`docs/SYMBOLS_INDEX.md` los
indexa en cuanto el Coder los pegue).

#### 2.3. `applied_business_use_share` es la fracción aplicada inicialmente, no la resultante

**Decisión.** En `IvaInvestmentGoodsAffectationDeduction`, `applied_business_use_share` es la fracción que el
sujeto pasivo **aplicó inicialmente**: el grado de utilización previsible de la regla 1.ª
(`expected_business_use_share`) o la presunción del 50 por 100 —o del 100 por 100 en los vehículos de las letras
a) a f) de la regla 2.ª— que publica `presumed_share`. Nunca es el grado efectivo acreditado, que entra por
`proven_effective_business_use_share` y solo se compara con la fracción aplicada para decidir
`regularisation_required`.

**Fundamento.** La regla 3.ª habla del grado «diferente del que se haya aplicado inicialmente» (`:4147`) y la
regularización pertenece al procedimiento del capítulo I del título VIII, que es el scope
`IvaInvestmentGoodsRegularisation` del ticket `W4-IVA-11`; si este scope publicara el grado efectivo, la
comparación de la regla 3.ª se haría contra sí misma y `regularisation_required` nunca podría valer `true`.

### 3. Arts. 97 y 98: la porción del 97.cuatro se aplica sobre la cuota repercutida, el 98.cuatro tiene fecha propia y el plazo del 97.dos solo alcanza al documento rectificativo

El art. 97.tres dice: «En ningún caso será admisible el derecho a deducir en cuantía superior a la cuota
tributaria expresa y separadamente consignada que haya sido repercutida o, en su caso, satisfecha según el
documento justificativo de la deducción» (`:4227`). El art. 97.cuatro: «Tratándose de bienes o servicios
adquiridos en común por varias personas, cada uno de los adquirentes podrá efectuar la deducción, en su caso,
de la parte proporcional correspondiente, siempre que en el original y en cada uno de los ejemplares duplicados
de la factura se consigne, en forma distinta y separada, la porción de base imponible y cuota repercutida a
cada uno de los destinatarios» (`:4229`). El art. 98.uno: «El derecho a la deducción nace en el momento en que
se devengan las cuotas deducibles, salvo en los casos previstos en los apartados siguientes» (`:4243`). El art.
98.cuatro: «El derecho a la deducción de las cuotas soportadas o satisfechas con ocasión de la adquisición o
importación de los objetos de arte, antigüedades y objetos de colección a que se refiere el artículo 135,
apartado dos, de esta Ley, nace en el momento en que se devengue el impuesto correspondiente a las entregas de
dichos bienes» (`:4249`). El art. 97.dos: «Los documentos anteriores que no cumplan todos y cada uno de los
requisitos establecidos legal y reglamentariamente no justificarán el derecho a la deducción, salvo que se
produzca la correspondiente rectificación de los mismos. El derecho a la deducción de las cuotas cuyo ejercicio
se justifique mediante un documento rectificativo sólo podrá efectuarse en el período impositivo en el que el
empresario o profesional reciba dicho documento o en los siguientes, siempre que no haya transcurrido el plazo
al que hace referencia el artículo 100 de esta Ley, sin perjuicio de lo dispuesto en el apartado dos del
artículo 114 de la misma» (`:4225`).

#### 3.1. Art. 97.cuatro: la porción se aplica sobre la cuota repercutida al adquirente, no sobre el importe reclamado

**Decisión.** La fracción `share_of_base_and_quota_stated_in_invoice` se aplica sobre
`quota_expressly_and_separately_stated`, que es la cuota repercutida, y la fórmula del scope es:

```
limit_of_the_deductible_quota =
    goods_acquired_in_common_by_several_persons
        ? quota_expressly_and_separately_stated × share_of_base_and_quota_stated_in_invoice
        : quota_expressly_and_separately_stated

deductible_amount = Money.min (requested_deduction_amount, limit_of_the_deductible_quota)
```

El producto se compone en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.c.1); el techo del art.
97.tres y el importe que el sujeto pasivo pretende deducir son importes legales y se comparan en `money`.

**Fundamento.** Lo que la factura consigna «en forma distinta y separada» es «la porción de base imponible y
cuota **repercutida** a cada uno de los destinatarios» (`:4229`): la porción es de la cuota repercutida, y el
techo del art. 97.tres vuelve a hablar de «la cuota tributaria expresa y separadamente consignada que haya sido
repercutida» (`:4227`). El importe reclamado no es una magnitud del art. 97 —es la que el art. 94.tres limita a
lo legalmente procedente, y ese límite vive en `IvaDeductionCap` del ticket `W4-IVA-05`—, así que aplicarle la
porción sería gravar dos veces la misma limitación: con una cuota de 2.000,00, una reclamación de 1.000,00 y
una porción del 50 por 100, la lectura descartada daría 500,00 y la de este ADR da 1.000,00, que es lo que la
factura atribuye al adquirente y lo que el art. 97.tres permite como máximo.

#### 3.2. Art. 98.cuatro: fecha propia `art_objects_delivery_accrual_date`

**Decisión.** `IvaDeductionAccrual` recibe una entrada nueva, `art_objects_delivery_accrual_date : date`, que es
la fecha en que se devenga el impuesto correspondiente a las entregas de los objetos de arte, antigüedades y
objetos de colección adquiridos, y que se publica como `deduction_right_accrual_date` cuando
`accrual_rule` es `ArtObjectsAntiquesAndCollectibles`. `operation_accrual_date` se queda con el devengo general
del art. 98.uno, `delivery_date` con la entrega del art. 98.tres y
`travel_agency_operation_accrual_date` con el art. 98.cinco.

**Fundamento.** El art. 98.cuatro no remite al devengo de la adquisición —que es el del art. 98.uno— sino al
«momento en que se devengue el impuesto correspondiente a las **entregas** de dichos bienes» (`:4249`), un
devengo posterior y de otra operación. Leerlo sobre el devengo general, que es lo que hacía el Oracle por ser la
única fecha libre del contrato, colapsa dos hechos distintos en un solo campo y el llamador no puede aportar el
que la ley pide; por eso la entrada propia y no una nota de interpretación.

#### 3.3. Art. 97.dos: `deduction_period_is_open` solo se lee con documento rectificativo

**Decisión.** `deduction_period_is_open` condiciona únicamente la cuota cuyo ejercicio se justifica mediante un
documento rectificativo. Para un documento que cumple todos los requisitos, el derecho se ejerce sin leer esa
entrada, y el caso C4 del Oracle —documento conforme con `deduction_period_is_open = false`— deduce.

**Fundamento.** El plazo del art. 97.dos está en su segundo inciso y empieza con «El derecho a la deducción de
las cuotas cuyo ejercicio se justifique mediante un documento rectificativo **sólo** podrá efectuarse en el
período impositivo en el que el empresario o profesional reciba dicho documento o en los siguientes, siempre
que no haya transcurrido el plazo al que hace referencia el artículo 100» (`:4225`). El primer inciso agota su
efecto en exigir la rectificación del documento defectuoso. El plazo de caducidad de cuatro años del art. 100
en los demás supuestos es el objeto del ticket `W4-IVA-08` y aquí solo se cita.

#### 3.4. La constancia en la declaración-liquidación del art. 164.uno.6.º se pliega en el booleano de requisitos (duda media sin `needs_adr`)

El art. 97.uno números 2.º y 4.º exigen, además del documento, que la operación «esté debidamente consignada en
la declaración-liquidación a que se refiere el número 6.º del apartado uno del artículo 164 de esta ley»
(`:4215` y `:4219`). **Decisión.** Esa condición y los requisitos del Reglamento de facturación y del art. 226
de la Directiva 2006/112/CE del número 4.º entran en `document_meets_legal_and_regulatory_requirements`, que el
llamador certifica; el scope no gana una entrada por cada requisito documental, y así queda escrito en el
contrato del scope. La razón es la de ADR 014 §11: ninguna de esas normas está fijada en `sources/`, y una
entrada que el llamador no puede calcular es un booleano con otro nombre.

#### 3.5. La remisión del art. 97.dos al art. 114.dos no se modela (duda baja sin `needs_adr`)

El segundo inciso del art. 97.dos termina «sin perjuicio de lo dispuesto en el apartado dos del artículo 114 de
la misma» (`:4225`). El art. 114 está declarado fuera del alcance de la oleada (ADR 014, `out_of_scope` del
fragmento), así que la rectificación de deducciones no se modela aquí y el llamador llega con la cuota ya
rectificada cuando proceda.

## Dudas del mismo lote que este ADR no cambia, y por qué

Cuatro dudas de los tres informes llegaron sin `needs_adr` y ninguna de ellas exige tocar la interfaz
congelada. Se dejan cerradas por lectura literal para que el Coder y el Auditor no las reabran:

1. **Art. 79.uno, párrafo tercero** (`W4-IVA-02`). El párrafo condiciona la suma al supuesto de que «la
   contraprestación consistiera parcialmente en dinero» (`:3157-3164`), así que la regla exige
   `monetary_part_amount` **positiva**: con parte dineraria nula la contraprestación es enteramente no dineraria
   y manda el párrafo primero o, en su defecto, los apartados tres y cuatro. No hace falta una entrada nueva; el
   módulo compara la parte dineraria con $0 antes de encadenar el párrafo tercero y el Oracle no ha de probar la
   zona ambigua, que la ley no alcanza.
2. **Art. 79.cinco, letra a)** (`W4-IVA-02`). La letra a) compara la contraprestación con «la que correspondería
   en condiciones de libre competencia» y la letra b) con «el valor normal de mercado»: una y otra son la misma
   magnitud —el valor normal de mercado que define el párrafo final del apartado—, y por eso la interfaz tiene
   una sola entrada, `normal_market_value`. El módulo no necesita distinguirlas y el llamador acredita un único
   valor.
3. **Art. 96.tres** (`W4-IVA-06`). `prorrata_rule_applies` se lee como la remisión general del precepto: es
   `true` siempre que se reconozca una deducción de los arts. 95 y 96, y no solo cuando la cuota deducible sea
   positiva, porque el art. 96.tres dice «las deducciones establecidas en el presente artículo y en el anterior»
   sin graduarlas. Lo decide el Auditor si el módulo publicado dice otra cosa.
4. **Cobertura de fronteras del fichero del Oracle** (`W4-IVA-02`). `scripts/check_boundaries.py` lee
   `test_file`/`test_files` del backlog y no `oracle_test_file`, de modo que la cobertura del fichero del Oracle
   no la comprueba ninguna herramienta y el cruce se queda en revisión a mano. Es una limitación de la
   herramienta, no de la spec: queda anotada para la tanda que la generalice.

## Consecuencias

1. **Recongelación de los tres tickets.** `docs/wave4_backlog/iva_nucleo.json` actualiza la `catala_metadata` de
   `W4-IVA-02`, `W4-IVA-06` y `W4-IVA-07` con sus huellas, la unión de los catorce módulos en
   `planner_freeze.catala_metadata` y su SHA-256, que pasa de
   `9e6fe92d0babd8939acd0e6ff4960791f42552710b77779bcfbd7cbc78b72624` a
   `f3bc8e3e52e7b3d71fff654d8838449515034a40544496eeac0ffe7c64e7f931`; `frozen_at` sigue en `2026-12-12`
   porque la recongelación es del mismo día que el ADR 014. Los otros once tickets no cambian: sus módulos están
   en implementación y ni su interfaz ni su huella se tocan.
2. **Qué cambia en la interfaz de cada ticket:**

   | Ticket | Cambio |
   | :--- | :--- |
   | `W4-IVA-02` (`IvaMixedOperationSplit`) | Ninguno de firma: solo comentarios de contrato que fijan la semántica de `split_applies` y el valor $0.00 de las dos bases con suma de valores de mercado nula o con accesoriedad |
   | `W4-IVA-06` (`IvaAffectationDeduction`) | `non_affectation_class` pasa de `IvaNonAffectationClass` a `optional of IvaNonAffectationClass` y se añaden `free_lodging_for_surveillance_and_security_staff` y `economic_and_socio_cultural_services_for_staff` (boolean) |
   | `W4-IVA-06` (`IvaInvestmentGoodsAffectationDeduction`) | Ninguno de firma: comentario que fija `applied_business_use_share` como fracción aplicada inicialmente |
   | `W4-IVA-07` (`IvaDeductionAccrual`) | Se añade `art_objects_delivery_accrual_date` (date) |
   | `W4-IVA-07` (`IvaDeductionFormalRequirements`) | Ninguno de firma: comentarios que fijan la fórmula del art. 97.cuatro, la lectura del 97.dos y el alcance del booleano de requisitos |

3. **La metadata nueva tipa.** Cada bloque y la unión se han pasado por `catala typecheck -I src/core`
   (Catala 1.3.2) como fichero temporal fuera del repo, con `> Module Iva_scratch`, `> Using Fiscal_types` y el
   bloque dentro de una valla ```` ```catala-metadata ````. La valla no es un adorno: fuera de ella el lector
   *literate* trata el texto como prosa y el `typecheck` termina en verde sin haber leído una sola declaración
   —comprobado con un tipo inexistente, que fuera de la valla pasa y dentro falla—. Las únicas advertencias son
   las esperables en un bloque sin cuerpo (`output` declarado y no definido).
4. **El Coder y el Oracle de los tres tickets se relanzan.** Este ADR cierra las siete dudas con `needs_adr`, y
   los tres cierres del Planner (`docs/ticket_reports/W4-IVA-02__planner.json`, `…/W4-IVA-06__planner.json` y
   `…/W4-IVA-07__planner.json`) las listan con su resolución y el apartado que las decide. La implementación de referencia del Oracle de `W4-IVA-02` devuelve
   `split_applies = false` en el supuesto nulo y deberá devolver `true`; el módulo de `W4-IVA-06` gana dos
   entradas y un tipo opcional, y el de `W4-IVA-07` una fecha.
5. **`src/` no se toca desde el Planner.** Los esqueletos de `src/iva/2026/` que generó el cableado conservan la
   metadata anterior en su valla hasta que el Coder pegue la nueva; `scripts/check_repo.py` no compara esos
   ficheros con el fragmento, así que la tanda no se rompe por el desfase, y la huella nueva es la que viaja en
   el prompt del Coder.
6. **`docs/COVERAGE.md`** citaba en su nota del núcleo del IVA la huella anterior del `planner_freeze`; se
   actualiza esa huella. El resto de la nota —«Todavía no hay fichero en `src/` ni entrada en `clerk.toml`»— es
   de la congelación y lo refresca el Integrador al cerrar la tanda.
7. **`sources/` no se toca:** ninguna redacción nueva y ninguna instantánea histórica; `MANIFEST.json` sigue
   igual.
8. **Riesgo asumido.** §1.1, §1.2, §2.2, §3.1 y §3.3 son interpretaciones, no texto literal, y son las que un
   contribuyente discutiría: si el Manual práctico de IVA de la AEAT o una consulta vinculante fija otro
   criterio para el reparto sin valores de mercado, para el reparto de la cuota deducible en la adquisición en
   común o para el alcance del plazo del art. 97.dos, se enmienda este ADR y se recongelan los tres tickets
   afectados. §2.1 y §3.2, en cambio, son lectura directa del precepto.
