> Using Iva_deduction_limits

# Tests (Oracle) — W4-IVA-06 Limitaciones y exclusiones del derecho a deducir: afectación, vehículos y gastos excluidos

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado y
de la `catala-metadata` congelada por el Planner, con la aritmética y la lectura escritas al lado de
cada caso. No procede de ninguna ejecución y no se ha leído el módulo del Coder ni sus tests
(`AGENTS.md` §2 y §5.2): si un caso falla, el hallazgo es que el módulo o la spec congelada están
mal, y se escala con el cierre JSON del ticket sin ajustar el caso.

Texto fijado (el único admisible): `sources/liva_37_1992/2026/BOE-A-1992-28740.md`
(BOE-A-1992-28740, commit `0867881142a53c353d9a33b19995bfa3eec1d349`) — art. 95 en las líneas
4109–4166 y art. 96 en las líneas 4167–4206, con la remisión del art. 96.uno.5.º a) a los números
2.º y 4.º del art. 7.

Interfaz que se prueba: la `catala-metadata` congelada en `docs/wave4_backlog/iva_nucleo.json` y
recongelada por el ADR 026 §3.5, huella
`597a1183476f8bc09e9cc7ce49538318a7c7c5087cfdb22e2439c0641afffa72`, con los *scopes*
`IvaAffectationDeduction`, `IvaInvestmentGoodsAffectationDeduction` e `IvaNonDeductibleExpenses`.
La recongelación no mueve ningún puerto de este ticket («¿Interfaz? No» en la tabla del ADR 026
§3.5): cambian los comentarios del contrato de `IvaNonDeductibleExpenses` —el suelo `$0` de la
deducción en cuota, la concurrencia de las excepciones del art. 96 y el alcance del booleano de
entrega onerosa—, y este fichero prueba las tres cosas por la salida, que es lo único que un test
puede aseverar.

Los tres puntos que el ADR 026 manda al Oracle (§3.1, §3.2 y §3.3) están en §5.6 (cuota soportada
negativa con la deducción reconocida: `$0.00` por el suelo de ADR 003 §4.1), §5.4 (concurrencia de
dos causas de deducibilidad del art. 96, con los dos booleanos a la vez) y §5.4 y §5.2 (los números
2.º y 3.º del apartado dos, los dos probados con `destined_to_be_delivered_for_consideration`).

## 1. Texto legal de referencia

`sources/liva_37_1992/2026/BOE-A-1992-28740.md`, líneas 4109–4166:

```text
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
```

Nota de consolidación del BOE que cierra el art. 95, citada sin el `>` inicial porque en un
`.catala_en.md` un `>` inicial es directiva de módulo (y este fichero no es un módulo): se modifican
los apartados 3 y 4 por el art. 6.12 de la Ley 66/1997, de 30 de diciembre (BOE-A-1997-28053). La
reforma es anterior al texto fijado y no altera ninguna de las lecturas de §2.

`sources/liva_37_1992/2026/BOE-A-1992-28740.md`, líneas 4167–4206:

```text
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
```

Las tres notas de consolidación que siguen al art. 96 se citan por su referencia y no se copian: la
supresión del número 2.º por el art. 6.8 de la Ley 55/1999 (BOE-A-1999-24786) y las modificaciones
del art. 6.13 de la Ley 66/1997 (BOE-A-1997-28053) y del art. 17.6 de la Ley 42/1994
(BOE-A-1994-28968). El número 2.º está **(Suprimido)** en el texto fijado y por eso su clase no existe
en la enumeración congelada: no hay caso que probar.

## 2. Reglas que se deducen del texto (y de los ADR que las cierran)

1. **Art. 95.uno — la no afectación es total, no un reparto.** «No podrán deducir las cuotas
   soportadas … por las adquisiciones … de bienes o servicios que **no se afecten, directa y
   exclusivamente**, a su actividad». La consecuencia legal es la privación íntegra del derecho, no un
   prorrateo: `deductible_share` vale 0 y no un porcentaje intermedio.
2. **Art. 95.dos — cinco causas cerradas y una lista abierta.** Los números 1.º a 5.º son las cinco
   variantes de la enumeración congelada; el «entre otros» del encabezamiento admite causas no
   enumeradas, y la spec las expresa con `non_affectation_class` **ausente** y
   `goods_affected_directly_and_exclusively` falso (ADR 022 §2.2): 0.
3. **Art. 95.dos.5.º, excepción del alojamiento gratuito y de los servicios socio-culturales.** El
   precepto exceptúa del número 5.º «los destinados al alojamiento gratuito en los locales o
   instalaciones de la empresa del personal encargado de la vigilancia y seguridad de los mismos, y a
   los servicios económicos y socio-culturales del personal al servicio de la actividad». El bien
   vuelve a la regla general del art. 95.uno y `deductible_share` vale 1 (ADR 022 §2.1). Son dos
   hechos independientes, no dos variantes de la enumeración: pueden concurrir los dos y el resultado
   es el mismo 1, sin conflicto.
4. **Art. 95.tres.5.ª — los números 3.º y 4.º no se rescatan «en ninguna proporción».** «No se
   entenderán afectos **en ninguna proporción** … los bienes que se encuentren en los supuestos
   previstos en los números 3.º y 4.º del apartado dos». La excepción del número 5.º está escrita
   dentro del número 5.º y no alcanza a un bien que además no figura en la contabilidad o no se ha
   integrado en el patrimonio empresarial: el resultado es 0 aunque el booleano de la excepción sea
   verdadero. Es la prelación que el texto hace prevalecer y se prueba en §3.6.
5. **Art. 95.tres.1.ª — bienes de inversión que no son vehículos.** Se deducen «en la medida en que
   dichos bienes vayan a utilizarse **previsiblemente**, de acuerdo con criterios fundados». El grado
   previsible se acredita fuera del módulo y entra por `expected_business_use_share` (ADR 003 §4.2: lo
   que no está en `sources/` se recibe como entrada), y la fracción aplicada es ese grado.
6. **Art. 95.tres.2.ª — la presunción del 50 por 100 y los seis supuestos del 100 por 100.** Para
   «vehículos automóviles de turismo y sus remolques, ciclomotores y motocicletas» la ley **presume**
   el 50 por 100; para los vehículos de las letras a) a f) —transporte de mercancías con vehículos
   mixtos, transporte de viajeros mediante contraprestación, enseñanza de conductores, pruebas y
   promoción de ventas del fabricante, desplazamientos profesionales de representantes y agentes
   comerciales, y servicios de vigilancia— presume el 100 por 100. La presunción es una regla legal, no
   un valor por defecto del dato: sustituye al grado previsible del llamador, que en un vehículo no se
   usa. Se prueba en §4.2 con el grado previsible en el 20 %, el 90 % y el propio 100 %, y el
   resultado es el mismo 50 % en los tres casos.
7. **Art. 95.tres.3.ª — regularizar no es recalcular la fracción aplicada.** «Deberán regularizarse
   cuando se acredite que el grado efectivo de utilización … es **diferente del que se haya aplicado
   inicialmente**». La fracción aplicada inicialmente es la de la regla 1.ª o la presunción de la regla
   2.ª, y la regularización se tramita por el capítulo I del título VIII (ADR 022 §2.3): el *scope*
   publica la fracción inicial y un booleano, y solo el grado efectivo acreditado
   (`proven_effective_business_use_share`) mueve el booleano. Si no se acredita grado efectivo alguno
   no hay nada que comparar y el booleano es falso.
8. **Art. 95.cuatro — accesorios y servicios del bien de inversión.** Accesorios y piezas de recambio,
   combustibles, aparcamiento y peajes, y rehabilitación, renovación y reparación se rigen «también»
   por la regla del apartado tres, es decir, se califican con la misma clase de bien y el mismo grado
   de utilización del bien al que sirven: el *scope* no necesita campos nuevos y estos casos no
   introducen una frontera propia. Se documenta como contrato y no se prueba aparte.
9. **Art. 96.uno — la exclusión es «en ninguna proporción».** Las cinco clases del apartado uno no
   admiten deducción parcial: `deductible_amount` es $0.00 y no un porcentaje de la cuota.
10. **Art. 96.uno.5.º, letras a) y b) — dos excepciones locales al número 5.º.** «No tendrán esta
    consideración: a) Las muestras gratuitas y los objetos publicitarios de escaso valor definidos en
    el artículo 7, números 2.º y 4.º … b) Los bienes destinados exclusivamente a ser objeto de entrega
    o cesión de uso … a título oneroso, que, en un momento posterior a su adquisición, se destinasen a
    atenciones a clientes». Las dos rescatan la cuota de la clase de atenciones a clientes. La letra a)
    remite al art. 7, que no está en el texto fijado de este ticket: el dato entra ya calificado por el
    llamador (`free_samples_or_low_value_advertising`), como manda el ADR 003 §4.2, y el fichero no lo
    recalcula.
11. **Art. 96.uno.6.º — el «salvo» de la deducibilidad fiscal.** Los servicios de desplazamiento,
    hostelería y restauración se excluyen «salvo que el importe de los mismos tuviera la consideración
    de gasto fiscalmente deducible» en el IRPF o en el Impuesto sobre Sociedades. El juicio es de otro
    impuesto y entra como hecho del llamador
    (`fiscally_deductible_for_irpf_or_corporate_income_tax`).
12. **Art. 96.dos — tres excepciones que alcanzan a todo el apartado uno; las de las letras a) y b) del
    5.º y el «salvo» del 6.º, no.** El apartado dos dice «Se exceptúan de lo dispuesto **en el apartado
    anterior** las cuotas soportadas con ocasión de las operaciones mencionadas en ellos y relativas a
    los siguientes bienes y servicios», es decir, rescata cuotas de cualquiera de los cinco números:
    joyas de exclusiva aplicación industrial (1.º), alimentos de exclusiva aplicación clínica (3.º),
    servicios de viaje recibidos para prestarse a título oneroso (6.º). En cambio, la excepción de las
    muestras gratuitas está escrita dentro del número 5.º («No tendrán esta consideración») y el
    «salvo» del 6.º dentro del número 6.º: ninguna de las dos rescata una cuota de otra clase. Se
    prueba en §5.5 con joyas y muestras gratuitas y con alimentos y gasto fiscalmente deducible, las
    dos con resultado $0.00.
    **Las vías de rescate concurrentes no son excluyentes** (ADR 026 §3.2): los hechos de las letras
    a) y b) del número 5.º, el del número 6.º y los de los números 1.º a 3.º del apartado dos son
    independientes y pueden recaer sobre la misma cuota. La Ley enuncia una disyunción —y el apartado
    dos empieza «Se exceptúan de lo dispuesto en el apartado anterior», que acumula causas y no las
    ordena—, de modo que el resultado es la cuota deducida, nunca un conflicto: §5.4 prueba el caso
    con **los dos booleanos a la vez** (una letra del número 5.º con el número 6.º, y una letra del
    número 5.º con el apartado dos) y el que ya había con el 96.dos.3.º y el «salvo» del 6.º.
13. **Art. 96.tres — la prorrata se remite, no se calcula aquí.** «Las deducciones establecidas en el
    presente artículo y en el anterior se ajustarán también a las condiciones y requisitos previstos en
    el capítulo I del título VIII … y, en particular, los que se refieren a la regla de prorrata». El
    *scope* publica el booleano de la remisión y el cálculo es del ticket `W4-IVA-09`. La lectura de
    ADR 022 (dudas del mismo lote, punto 3) lo fija: es verdadero siempre que se reconozca una
    deducción de los arts. 95 y 96, y no solo cuando la cuota deducible sea positiva; por eso una cuota
    de $0.00 con la deducción reconocida lo deja en verdadero (§5.3) y una cuota excluida lo deja en
    falso.
14. **Suelo $0 en toda deducción en cuota (ADR 003 §4.1, ratificado para este *scope* por el ADR 026
    §3.1).** La deducción es una minoración y su importe nunca es negativo: una cuota de entrada
    negativa —dato fuera de dominio del llamador— devuelve $0.00, no un importe negativo que
    descuadraría la liquidación. El ADR 026 §3.1 lo fija expresamente para `deductible_amount`: la
    regla que lo manda es la de las deducciones en cuota y no una cita del art. 96, porque ninguna
    letra de ese artículo se ocupa de una cuota soportada negativa (una rectificación de compra). Se
    prueba en §5.6 con la deducción reconocida y con la cuota excluida, las dos en $0.00, y no se
    extiende a las otras salidas del módulo (ADR 023 §2 y ADR 026, Parte 7).
15. **Un solo redondeo, y aquí ninguno.** La cuota deducible del art. 96 es el importe que entra o
    $0.00, sin producto ni división (`rounding_notes` del ticket): no hay cadena que convertir a
    `money`. Las tres magnitudes fraccionarias del módulo son `decimal` en `[0, 1]` y no se convierten
    a `money` (ADR 003 §3.e.2); una fracción que prorratea se acota en ese intervalo.

### 2.1 Los `internal` no son aseverables

La spec congelada declara dos `internal` (`presumed_share` en
`IvaInvestmentGoodsAffectationDeduction` y `deduction_allowed` en `IvaNonDeductibleExpenses`). Un test
de Catala no puede definir ni aseverar un `internal` de un subscope, así que la presunción y la
decisión de excluir se prueban **por la salida**: cada escenario elige entradas cuyo resultado
distingue la lectura correcta de las vecinas.

### 2.2 Cómo se leen las fronteras en un porcentaje

Los umbrales del backlog (`0 %`, `50 %`, `100 %`) no son importes: son fracciones. `u-0.01` y `u+0.01`
se leen en la unidad en que la ley escribe el umbral —el punto porcentual, porque el art. 95.tres.2.ª
dice «la proporción del 50 por 100» y no un 50,00 por 100—, de modo que las fronteras son 49 % y 51 %,
y 99 % y 101 %, sobre la única salida continua del módulo (`applied_business_use_share`, §4.1 y §4.2).
En `IvaAffectationDeduction` la salida es binaria y sus dos extremos, 0 y 1, se prueban en §3.1 y §3.2.
Los dos umbrales en dinero del art. 96 —$0.00 y $0.01— se prueban en §5.3.

## 3. `IvaAffectationDeduction` — art. 95.uno y 95.dos

Entradas: `goods_affected_directly_and_exclusively`, `non_affectation_class` (opcional),
`free_lodging_for_surveillance_and_security_staff` y
`economic_and_socio_cultural_services_for_staff`. Salida: `deductible_share`, fracción en `[0, 1]`.

### 3.1 El bien afecto directa y exclusivamente: fracción 1 (frontera del 100 por 100)

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Uno_Affected_Good_Is_Fully_Deductible:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Uno_Affected_Good_Is_Fully_Deductible:
  # Art. 95.uno: el bien se afecta directa y exclusivamente, así que la prohibición no le alcanza.
  definition result.goods_affected_directly_and_exclusively equals true
  definition result.non_affectation_class equals Absent
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 100%
```

### 3.2 Las cinco causas del art. 95.dos: fracción 0 (frontera del 0 por 100)

Cada número del apartado dos priva de la afectación y el art. 95.uno priva del derecho: la fracción
es 0 en las cinco, sin excepción en ninguna.

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Dos_Uno_Alternating_Use_Is_Not_Deductible:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Dos_Uno_Alternating_Use_Is_Not_Deductible:
  # Art. 95.dos.1.º: «destinen habitualmente a dicha actividad y a otras ... por períodos de tiempo alternativos».
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedAlternatelyInNonBusinessActivities
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0%
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Dos_Dos_Simultaneous_Private_Use_Is_Not_Deductible:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Dos_Dos_Simultaneous_Private_Use_Is_Not_Deductible:
  # Art. 95.dos.2.º: «se utilicen simultáneamente para actividades empresariales ... y para necesidades privadas».
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedSimultaneouslyInBusinessAndPrivateNeeds
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0%
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Dos_Tres_Not_In_Books_Is_Not_Deductible:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Dos_Tres_Not_In_Books_Is_Not_Deductible:
  # Art. 95.dos.3.º: «no figuren en la contabilidad o registros oficiales».
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content NotRecordedInOfficialBooksOrRegisters
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0%
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Dos_Cuatro_Not_In_Business_Assets_Is_Not_Deductible:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Dos_Cuatro_Not_In_Business_Assets_Is_Not_Deductible:
  # Art. 95.dos.4.º: «no se integren en su patrimonio empresarial o profesional».
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content NotIntegratedInBusinessAssets
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0%
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Dos_Cinco_Personal_Needs_Is_Not_Deductible:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Dos_Cinco_Personal_Needs_Is_Not_Deductible:
  # Art. 95.dos.5.º sin sus excepciones: necesidades personales del empresario o de su personal.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedForPersonalNeedsOfTheTaxpayerOrStaff
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0%
```

### 3.3 El «entre otros» del art. 95.dos: causa no enumerada

El encabezamiento del apartado dos abre la lista («entre otros») y la spec expresa la causa no
enumerada con la clase ausente y el booleano falso (ADR 022 §2.2, tercera fila de la tabla).

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Dos_Unenumerated_Cause_Is_Not_Deductible:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Dos_Unenumerated_Cause_Is_Not_Deductible:
  # Art. 95.dos, «entre otros»: no afectación por una causa que el precepto admite y no enumera.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Absent
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0%
```

### 3.4 Las dos excepciones del art. 95.dos.5.º

La excepción devuelve el bien al art. 95.uno: fracción 1, no un importe (ADR 022 §2.1).

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Dos_Cinco_Free_Lodging_Of_Surveillance_Staff:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Dos_Cinco_Free_Lodging_Of_Surveillance_Staff:
  # Art. 95.dos.5.º, primera excepción: «el alojamiento gratuito ... del personal encargado de la
  # vigilancia y seguridad». El bien queda fuera del número 5.º y se deduce por el art. 95.uno.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedForPersonalNeedsOfTheTaxpayerOrStaff
  definition result.free_lodging_for_surveillance_and_security_staff equals true
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 100%
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Dos_Cinco_Socio_Cultural_Services_Of_Staff:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Dos_Cinco_Socio_Cultural_Services_Of_Staff:
  # Art. 95.dos.5.º, segunda excepción: «los servicios económicos y socio-culturales del personal al
  # servicio de la actividad».
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedForPersonalNeedsOfTheTaxpayerOrStaff
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals true
  assertion result.deductible_share = 100%
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Dos_Cinco_Both_Exceptions_Concur_Without_Conflict:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Dos_Cinco_Both_Exceptions_Concur_Without_Conflict:
  # Art. 95.dos.5.º: las dos excepciones son hechos independientes del mismo número y concurren sin
  # contradicción —el texto no las hace excluyentes y la consecuencia es la misma fracción 1—. El
  # modelo conforme a ADR 003 §4.3 es una sola etiqueta cuya condición es la disyunción de las dos: dos
  # `exception` del mismo `label` que se cumplen a la vez levantan `Conflict`, y ninguna regla del texto
  # autoriza a inventar esa exclusión.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedForPersonalNeedsOfTheTaxpayerOrStaff
  definition result.free_lodging_for_surveillance_and_security_staff equals true
  definition result.economic_and_socio_cultural_services_for_staff equals true
  assertion result.deductible_share = 100%
```

### 3.5 La clase 5.º sin excepción y con la afectación negada

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Dos_Cinco_Without_Exception_Is_Zero:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Dos_Cinco_Without_Exception_Is_Zero:
  # Art. 95.dos.5.º con las dos excepciones inaplicables: el bien cae en la no afectación.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedForPersonalNeedsOfTheTaxpayerOrStaff
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0%
```

### 3.6 Art. 95.tres.5.ª: los números 3.º y 4.º no se rescatan en ninguna proporción

Un bien no contabilizado —o no integrado en el patrimonio empresarial— no está afecto «en ninguna
proporción», y la excepción del número 5.º no lo alcanza porque está escrita dentro del número 5.º.
Estos dos casos discriminan la prelación que el texto hace prevalecer.

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Tres_Cinco_Not_In_Books_Is_Not_Rescued:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Tres_Cinco_Not_In_Books_Is_Not_Rescued:
  # Art. 95.tres.5.ª: el bien del número 3.º «no se entenderá afecto en ninguna proporción», así que
  # el alojamiento gratuito del personal de vigilancia (excepción del número 5.º) no lo rescata.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content NotRecordedInOfficialBooksOrRegisters
  definition result.free_lodging_for_surveillance_and_security_staff equals true
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0%
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_95Tres_Cinco_Not_In_Assets_Is_Not_Rescued:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_95Tres_Cinco_Not_In_Assets_Is_Not_Rescued:
  # Art. 95.tres.5.ª: el bien del número 4.º tampoco se afecta en ninguna proporción; los servicios
  # socio-culturales del personal (excepción del número 5.º) no le devuelven el derecho.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content NotIntegratedInBusinessAssets
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals true
  assertion result.deductible_share = 0%
```

## 4. `IvaInvestmentGoodsAffectationDeduction` — art. 95.tres

Entradas: `vehicle_class`, `vehicle_in_full_attribution_list`, `expected_business_use_share` y
`proven_effective_business_use_share` (opcional). Salidas: `applied_business_use_share` (fracción
aplicada inicialmente, ADR 022 §2.3) y `regularisation_required`.

### 4.1 Regla 1.ª: el grado previsible del bien de inversión que no es vehículo

La fracción aplicada es el grado previsible que acredita el llamador (art. 95.tres.1.ª). Se prueban la
frontera del 0 por 100 (0 % y 1 %), la del 50 por 100 (49 %, 50 % y 51 %), la del 100 por 100 (99 %,
100 % y 101 %) y la acotación en `[0, 1]` de ADR 003 §3.e.2.

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Rule_One_Expected_Use_Is_Applied:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Rule_One_Expected_Use_Is_Applied:
  # Art. 95.tres.1.ª: la fracción aplicada es el grado previsible del criterio fundado, 75 %.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 75%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 75%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Zero_Expected_Use_Applies_Zero:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Zero_Expected_Use_Applies_Zero:
  # Frontera del 0 por 100 en u: sin utilización previsible no hay fracción que aplicar. 0 % = 0.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 0%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 0%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_One_Percent_Expected_Use_Applies_One:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_One_Percent_Expected_Use_Applies_One:
  # Frontera del 0 por 100 en u + 0,01: un punto porcentual por encima del 0 % → 1 % = 0,01.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 1%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 1%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Forty_Nine_Percent_Expected_Use_Applies:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Forty_Nine_Percent_Expected_Use_Applies:
  # Frontera del 50 por 100 en u − 0,01: 49 %. Un bien de inversión distinto de un vehículo no lleva
  # presunción —la regla 2.ª solo alcanza a los vehículos—, así que rige el grado previsible.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 49%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 49%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Fifty_Percent_Expected_Use_Applies:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Fifty_Percent_Expected_Use_Applies:
  # Frontera del 50 por 100 en u: el grado previsible coincide con la presunción de los vehículos y el
  # resultado es el mismo 50 %, sin que la regla 2.ª intervenga.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 50%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Fifty_One_Percent_Expected_Use_Applies:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Fifty_One_Percent_Expected_Use_Applies:
  # Frontera del 50 por 100 en u + 0,01: 51 % aplicado tal cual, sin recorte a la presunción.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 51%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 51%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Ninety_Nine_Percent_Expected_Use_Applies:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Ninety_Nine_Percent_Expected_Use_Applies:
  # Frontera del 100 por 100 en u − 0,01: 99 % aplicado tal cual.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 99%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 99%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_One_Hundred_Percent_Expected_Use_Applies:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_One_Hundred_Percent_Expected_Use_Applies:
  # Frontera del 100 por 100 en u: 100 % = 1, el máximo del intervalo.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 100%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 100%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_One_Hundred_One_Percent_Is_Clamped:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_One_Hundred_One_Percent_Is_Clamped:
  # Frontera del 100 por 100 en u + 0,01 (101 %): una fracción que prorratea se acota en [0, 1]
  # (ADR 003 §3.e.2), así que 1,01 queda en 1 = 100 %.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 101%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 100%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Negative_Expected_Use_Is_Clamped_To_Zero:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Negative_Expected_Use_Is_Clamped_To_Zero:
  # Dato fuera de dominio: un grado de utilización negativo no existe. La acotación de ADR 003 §3.e.2
  # lo lleva al extremo inferior del intervalo, 0: la fracción que prorratea no puede ser negativa,
  # aunque el signo de un importe se conserve (ADR 003 §4.1).
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals -0.25
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 0%
  assertion result.regularisation_required = false
```

### 4.2 Regla 2.ª: la presunción del 50 por 100 no la mueve el grado previsible

El vehículo de turismo se presume afectado al 50 por 100 y el grado previsible del llamador no
sustituye a la presunción: la regla 1.ª rige «cuando se trate de bienes de inversión **distintos de los
comprendidos en la regla siguiente**». Se prueba con 20 %, con 90 % y con el propio 100 %.

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Passenger_Car_Is_Presumed_Fifty:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Passenger_Car_Is_Presumed_Fifty:
  # Art. 95.tres.2.ª: «se presumirán afectados ... en la proporción del 50 por 100», con independencia
  # del 20 % que el llamador declare como grado previsible.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 20%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Passenger_Car_Above_Presumption_Still_Fifty:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Passenger_Car_Above_Presumption_Still_Fifty:
  # Art. 95.tres.2.ª con un grado previsible del 90 %: la presunción no cede ante el dato, porque el
  # grado efectivo distinto solo abre la regularización de la regla 3.ª (ADR 022 §2.3).
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 90%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Passenger_Car_At_Full_Expected_Use_Still_Fifty:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Passenger_Car_At_Full_Expected_Use_Still_Fifty:
  # Frontera del 100 por 100 en u: un turismo con grado previsible del 100 % que no está en la lista de
  # las letras a) a f) sigue presumido al 50 por 100; el 100 por 100 de la regla 2.ª, párrafo segundo,
  # es una lista cerrada de vehículos y este no está en ella.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 100%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = false
```

### 4.3 Las letras a) a f): la presunción del 100 por 100

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Vehicle_In_Full_Attribution_List_Is_Full:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Vehicle_In_Full_Attribution_List_Is_Full:
  # Art. 95.tres.2.ª, párrafo segundo: «se presumirán afectados ... en la proporción del 100 por 100»
  # para el vehículo de las letras a) a f); aquí, un vehículo mixto de transporte de mercancías.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals true
  definition result.expected_business_use_share equals 20%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 100%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Vehicle_In_List_Ignores_Expected_Use:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Vehicle_In_List_Ignores_Expected_Use:
  # La presunción del 100 por 100 es legal, no un máximo del dato: un grado previsible del 60 % no la
  # rebaja, igual que el 20 % del caso anterior no la rebajaba.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals true
  definition result.expected_business_use_share equals 60%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 100%
  assertion result.regularisation_required = false
```

### 4.4 Regla 3.ª: la regularización compara el grado efectivo con la fracción aplicada

`regularisation_required` es verdadero si y solo si se acredita un grado efectivo distinto del aplicado
(art. 95.tres.3.ª). La fracción aplicada no cambia al regularizar (ADR 022 §2.3).

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Regularisation_When_Effective_Differs_Below:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Regularisation_When_Effective_Differs_Below:
  # Frontera del 50 por 100 en u − 0,01 sobre el grado efectivo: 49 % acreditado frente al 50 %
  # aplicado → discrepancia de un punto → hay que regularizar; la fracción aplicada sigue en 50 %.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 20%
  definition result.proven_effective_business_use_share equals Present content 49%
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_No_Regularisation_When_Effective_Matches_Fifty:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_No_Regularisation_When_Effective_Matches_Fifty:
  # Frontera del 50 por 100 en u sobre el grado efectivo: 50 % acreditado = 50 % aplicado → no hay
  # diferencia y el art. 95.tres.3.ª no manda regularizar.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 20%
  definition result.proven_effective_business_use_share equals Present content 50%
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Regularisation_When_Effective_Differs_Above:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Regularisation_When_Effective_Differs_Above:
  # Frontera del 50 por 100 en u + 0,01 sobre el grado efectivo: 51 % acreditado frente al 50 %
  # aplicado → regularización, y la fracción aplicada sigue publicándose como 50 %.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 20%
  definition result.proven_effective_business_use_share equals Present content 51%
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Regularisation_At_Full_Presumption_Below:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Regularisation_At_Full_Presumption_Below:
  # Frontera del 100 por 100 en u − 0,01 sobre el grado efectivo: 99 % frente al 100 % aplicado por
  # estar el vehículo en la lista → regularización.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals true
  definition result.expected_business_use_share equals 20%
  definition result.proven_effective_business_use_share equals Present content 99%
  assertion result.applied_business_use_share = 100%
  assertion result.regularisation_required = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_No_Regularisation_At_Full_Presumption:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_No_Regularisation_At_Full_Presumption:
  # Frontera del 100 por 100 en u sobre el grado efectivo: 100 % acreditado = 100 % aplicado → sin
  # regularización.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals true
  definition result.expected_business_use_share equals 20%
  definition result.proven_effective_business_use_share equals Present content 100%
  assertion result.applied_business_use_share = 100%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_No_Regularisation_For_Rule_One_When_Matching:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_No_Regularisation_For_Rule_One_When_Matching:
  # Art. 95.tres.1.ª y 3.ª: grado efectivo del 60 % acreditado frente al 60 % previsible aplicado.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 60%
  definition result.proven_effective_business_use_share equals Present content 60%
  assertion result.applied_business_use_share = 60%
  assertion result.regularisation_required = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Regularisation_For_Rule_One_When_Differing:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_Oracle_IVA_W4IVA06_Regularisation_For_Rule_One_When_Differing:
  # Art. 95.tres.3.ª sobre la regla 1.ª: 59 % acreditado frente al 60 % previsible → regularización,
  # con la fracción aplicada intacta en el 60 %.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 60%
  definition result.proven_effective_business_use_share equals Present content 59%
  assertion result.applied_business_use_share = 60%
  assertion result.regularisation_required = true
```

## 5. `IvaNonDeductibleExpenses` — art. 96.uno, 96.dos y 96.tres

Entradas: `expense_class`, `quota_amount`, `free_samples_or_low_value_advertising`,
`destined_to_be_delivered_for_consideration`,
`exclusively_industrial_commercial_agrarian_clinical_or_scientific` y
`fiscally_deductible_for_irpf_or_corporate_income_tax`. Salidas: `deductible_amount` (`money`) y
`prorrata_rule_applies` (booleano).

La cuota deducible es el importe que entra o $0.00, sin producto ni división: no hay redondeo que
aplicar (`rounding_notes` del ticket).

### 5.1 Las cinco clases del art. 96.uno: cuota $0.00

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Uno_Uno_Jewellery_Is_Not_Deductible:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Uno_Uno_Jewellery_Is_Not_Deductible:
  # Art. 96.uno.1.º: joyas, alhajas, piedras preciosas y objetos de oro o platino, «en ninguna
  # proporción». La cuota de 1.000,00 se pierde entera: $0.00.
  definition result.expense_class equals JewelleryPreciousStonesPearlsOrGoldOrPlatinumObjects
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Uno_Tres_Food_Beverages_And_Tobacco:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Uno_Tres_Food_Beverages_And_Tobacco:
  # Art. 96.uno.3.º: alimentos, bebidas y tabaco → cuota de 1.000,00 perdida: $0.00.
  definition result.expense_class equals FoodBeveragesAndTobacco
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Uno_Cuatro_Shows_And_Recreation:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Uno_Cuatro_Shows_And_Recreation:
  # Art. 96.uno.4.º: espectáculos y servicios de carácter recreativo → $0.00 de 500,00.
  definition result.expense_class equals ShowsAndRecreationalServices
  definition result.quota_amount equals $500.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Uno_Cinco_Attention_To_Third_Parties:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Uno_Cinco_Attention_To_Third_Parties:
  # Art. 96.uno.5.º sin las letras a) ni b): atenciones a clientes, asalariados o terceros → $0.00.
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Uno_Seis_Travel_Hotel_And_Restoration:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Uno_Seis_Travel_Hotel_And_Restoration:
  # Art. 96.uno.6.º sin el «salvo»: servicios de desplazamiento, hostelería y restauración → $0.00.
  definition result.expense_class equals TravelAccommodationAndRestorationServices
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false
```

### 5.2 Las letras a) y b) del número 5.º y el «salvo» del 6.º

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Uno_Cinco_A_Free_Samples_Are_Deductible:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Uno_Cinco_A_Free_Samples_Are_Deductible:
  # Art. 96.uno.5.º, letra a): las muestras gratuitas y los objetos publicitarios de escaso valor del
  # art. 7, números 2.º y 4.º, «no tendrán esta consideración». Cuota de 1.000,00 íntegra.
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $1,000.00
  assertion result.prorrata_rule_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Uno_Cinco_B_Delivered_For_Consideration:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Uno_Cinco_B_Delivered_For_Consideration:
  # Art. 96.uno.5.º, letra b): bienes adquiridos para entregarse a título oneroso que después se
  # destinasen a atenciones a clientes → siguen deduciéndose.
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals true
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $1,000.00
  assertion result.prorrata_rule_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Uno_Seis_Fiscally_Deductible_Expense:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Uno_Seis_Fiscally_Deductible_Expense:
  # Art. 96.uno.6.º, «salvo que el importe de los mismos tuviera la consideración de gasto fiscalmente
  # deducible» en el IRPF o en el Impuesto sobre Sociedades → cuota íntegra.
  definition result.expense_class equals TravelAccommodationAndRestorationServices
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals true
  assertion result.deductible_amount = $1,000.00
  assertion result.prorrata_rule_applies = true
```

### 5.3 Fronteras en dinero: $0.00 y $0.01

`$0` se prueba en `$0.00` y en `$0.01`, y la deducción reconocida con cuota nula mantiene la remisión
del art. 96.tres en verdadero (ADR 022, dudas del mismo lote, punto 3).

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Zero_Quota_With_Recognised_Deduction:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_Zero_Quota_With_Recognised_Deduction:
  # Frontera en $0.00: no hay cuota que deducir, pero la deducción de la letra a) del 5.º está
  # reconocida y el art. 96.tres la somete a prorrata igualmente (ADR 022).
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $0.00
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_One_Cent_Quota_With_Recognised_Deduction:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_One_Cent_Quota_With_Recognised_Deduction:
  # Frontera en $0.01: el céntimo siguiente al $0.00 se deduce íntegro, sin producto ni redondeo.
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $0.01
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.01
  assertion result.prorrata_rule_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Zero_Quota_With_Excluded_Expense:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_Zero_Quota_With_Excluded_Expense:
  # Frontera en $0.00 sobre una cuota excluida: la salida es $0.00 por exclusión, no por cuantía, y no
  # hay deducción reconocida a la que anudar la prorrata → falso.
  definition result.expense_class equals FoodBeveragesAndTobacco
  definition result.quota_amount equals $0.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_One_Cent_Quota_With_Excluded_Expense:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_One_Cent_Quota_With_Excluded_Expense:
  # Frontera en $0.01 sobre una cuota excluida: el céntimo tampoco se deduce → $0.00.
  definition result.expense_class equals FoodBeveragesAndTobacco
  definition result.quota_amount equals $0.01
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false
```

### 5.4 Art. 96.dos: las excepciones del apartado dos alcanzan a todo el apartado uno

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Dos_Uno_Industrial_Jewellery_Is_Deductible:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Dos_Uno_Industrial_Jewellery_Is_Deductible:
  # Art. 96.dos.1.º frente al 96.uno.1.º: «se exceptúan de lo dispuesto en el apartado anterior» los
  # bienes «de exclusiva aplicación industrial, comercial, agraria, clínica o científica». El diamante
  # de un útil de corte industrial se deduce: $1,000.00.
  definition result.expense_class equals JewelleryPreciousStonesPearlsOrGoldOrPlatinumObjects
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals true
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $1,000.00
  assertion result.prorrata_rule_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Dos_Uno_Clinical_Food_Is_Deductible:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Dos_Uno_Clinical_Food_Is_Deductible:
  # Art. 96.dos.1.º frente al 96.uno.3.º: los alimentos de exclusiva aplicación clínica (dieta enteral
  # de un centro sanitario) se exceptúan → $500.00 íntegros.
  definition result.expense_class equals FoodBeveragesAndTobacco
  definition result.quota_amount equals $500.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals true
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $500.00
  assertion result.prorrata_rule_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Dos_Tres_Services_Rendered_For_Consideration:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Dos_Tres_Services_Rendered_For_Consideration:
  # Art. 96.dos.3.º frente al 96.uno.6.º: «los servicios recibidos para ser prestados como tales a
  # título oneroso» por una agencia de viajes se exceptúan aunque no sean gasto fiscalmente deducible
  # en el IRPF → $1,000.00.
  definition result.expense_class equals TravelAccommodationAndRestorationServices
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals true
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $1,000.00
  assertion result.prorrata_rule_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Dos_Tres_And_Six_Salvo_Concur:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Dos_Tres_And_Six_Salvo_Concur:
  # Las dos vías de rescate del servicio de viaje concurren —96.dos.3.º (recibido para prestarse a
  # título oneroso) y el «salvo» del 96.uno.6.º (gasto fiscalmente deducible)— y el resultado es el
  # mismo: $1,000.00. Son preceptos distintos y no se anulan: el apartado dos exceptúa del apartado uno
  # y el «salvo» está dentro del número 6.º, así que el modelo ha de resolver la concurrencia sin
  # `Conflict` (ADR 003 §4.3) y publicar la cuota íntegra.
  definition result.expense_class equals TravelAccommodationAndRestorationServices
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals true
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals true
  assertion result.deductible_amount = $1,000.00
  assertion result.prorrata_rule_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Dos_Uno_Commercial_Shows_Are_Deductible:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Dos_Uno_Commercial_Shows_Are_Deductible:
  # Art. 96.dos.1.º frente al 96.uno.4.º: un espectáculo de exclusiva aplicación comercial —el
  # alquiler de un recinto ferial para la propia actividad— se exceptúa → $750.00.
  definition result.expense_class equals ShowsAndRecreationalServices
  definition result.quota_amount equals $750.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals true
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $750.00
  assertion result.prorrata_rule_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Uno_Cinco_A_And_Dos_Uno_Concur:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Uno_Cinco_A_And_Dos_Uno_Concur:
  # ADR 026 §3.2: una letra del número 5.º —la a), muestras gratuitas y objetos publicitarios de
  # escaso valor— y el número 1.º del apartado dos —bienes de exclusiva aplicación industrial— recaen a
  # la vez sobre la misma cuota, y los dos booleanos están en verdadero. No es un error: los dos hechos
  # son independientes y la Ley enuncia una disyunción («No tendrán esta consideración» y «Se exceptúan
  # de lo dispuesto en el apartado anterior»), así que el modelo no puede levantar `Conflict` ni
  # silenciar la concurrencia con una condición negativa (AGENTS.md §1.2). Cálculo a mano: la cuota
  # soportada de 2.000,00 se deduce íntegra, sin producto ni porcentaje → $2,000.00, y el art. 96.tres
  # la somete a prorrata → verdadero.
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $2,000.00
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals true
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $2,000.00
  assertion result.prorrata_rule_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_96Uno_Cinco_A_And_Seis_Salvo_Concur:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_96Uno_Cinco_A_And_Seis_Salvo_Concur:
  # ADR 026 §3.2: una letra del número 5.º —la a)— con el «salvo» del número 6.º, los dos booleanos en
  # verdadero sobre una cuota de la clase del 5.º. El «salvo» está escrito dentro del número 6.º y no
  # rescata por sí solo una cuota de otra clase (§5.5), pero la letra a) del 5.º sí la rescata: la
  # concurrencia no cambia el resultado ni puede convertirse en un conflicto. Cálculo a mano: la cuota
  # de 1.000,00 se deduce entera → $1,000.00, con la remisión del art. 96.tres en verdadero.
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals true
  assertion result.deductible_amount = $1,000.00
  assertion result.prorrata_rule_applies = true
```

### 5.5 Las excepciones locales no alcanzan a otras clases

La letra a) del número 5.º está escrita dentro del número 5.º («No tendrán esta consideración») y el
«salvo» del 6.º dentro del número 6.º: ninguno de los dos rescata una cuota de otro número.

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Free_Samples_Do_Not_Rescue_Jewellery:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_Free_Samples_Do_Not_Rescue_Jewellery:
  # Art. 96.uno.1.º con la letra a) del número 5.º: la excepción de las muestras gratuitas pertenece
  # al número 5.º y no al 1.º, que no tiene excepción propia → $0.00.
  definition result.expense_class equals JewelleryPreciousStonesPearlsOrGoldOrPlatinumObjects
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Fiscal_Deductibility_Does_Not_Rescue_Food:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_Fiscal_Deductibility_Does_Not_Rescue_Food:
  # Art. 96.uno.3.º con el «salvo» del número 6.º: la deducibilidad fiscal es una excepción de los
  # servicios de desplazamiento, hostelería y restauración, no de los alimentos → $0.00.
  definition result.expense_class equals FoodBeveragesAndTobacco
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals true
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false
```

### 5.6 Suelo `$0` de la deducción en cuota: clase `negative_money`

Clase de entrada declarada por el ticket: un importe negativo literal en `quota_amount`. La deducción
en cuota es una minoración y su importe nunca es negativo (ADR 003 §4.1), así que una cuota negativa
—dato fuera de dominio del llamador— devuelve $0.00 y no un importe que descuadraría la liquidación.
El ADR 026 §3.1 lo fija para este *scope* como decisión del árbitro y no como lectura nueva: el art. 96
no se ocupa en ninguna de sus letras de una cuota soportada negativa, de modo que la regla que manda
acotar `deductible_amount` en `$0` es la de las deducciones en cuota de ADR 003 §4.1, y no una cita del
artículo. Los tres casos siguientes prueban la frontera `$0` con la deducción reconocida por el
apartado dos, por la letra a) del número 5.º y por el «salvo» del número 6.º, y con la cuota excluida.
El criterio no es de este ticket: es el mismo que ya aplica la línea de IVA al `deductible_amount` de la
prorrata, donde una cuota soportada de `-$1,000.00` da `$0.00` porque «un resultado negativo afirmaría
una cuota a ingresar» (`src/iva/tests/test_iva_prorrata_general_oracle.catala_en.md`, caso
`Test_Oracle_IVA_W4IVA09_104_Negative_Supported_Quotas`), y el módulo de ese ticket acota con
`Money.max of $0, …` (`src/iva/2026/iva_prorrata_general.catala_en.md:376`).

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Negative_Quota_With_Recognised_Deduction:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_Negative_Quota_With_Recognised_Deduction:
  # negative_money: cuota de −1.000,00 con la deducción reconocida por la letra a) del 5.º. El suelo
  # de la deducción en cuota (ADR 003 §4.1) la deja en $0.00, y la prorrata se remite igualmente.
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals -$1,000.00
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = true
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Negative_Quota_With_Excluded_Expense:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_Negative_Quota_With_Excluded_Expense:
  # negative_money sobre una clase excluida: la salida es $0.00 por la exclusión del art. 96.uno.3.º,
  # que no deja nada que deducir antes de mirar el signo del dato.
  definition result.expense_class equals FoodBeveragesAndTobacco
  definition result.quota_amount equals -$1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false
```

```catala
#[test]
declaration scope Test_Oracle_IVA_W4IVA06_Negative_Quota_Rescued_By_Salvo:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_Oracle_IVA_W4IVA06_Negative_Quota_Rescued_By_Salvo:
  # negative_money con la deducción reconocida por el «salvo» del número 6.º: la cuota de −1.000,00 se
  # deduciría entera por el art. 96.uno.6.º, y el suelo de la deducción en cuota (ADR 003 §4.1 y ADR 026
  # §3.1) la publica en $0.00, no en −1.000,00. El art. 96.tres somete la deducción reconocida a la
  # prorrata → verdadero.
  definition result.expense_class equals TravelAccommodationAndRestorationServices
  definition result.quota_amount equals -$1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals true
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = true
```

## 6. Cobertura de umbrales y clases de entrada

| Umbral del backlog | Artículo | Casos que lo prueban |
| :--- | :--- | :--- |
| `0 %` | art. 95.uno y 96.uno («en ninguna proporción») | §3.2 (las cinco causas, fracción 0), §3.3 (causa no enumerada, 0), §3.6 (sin rescate, 0), §4.1 (0 % y 1 % de grado previsible: 0 y 0,01), §4.4 (49 % frente al 50 % aplicado) |
| `50 %` | art. 95.tres.2.ª, párrafo primero | §4.1 (49 %, 50 % y 51 % aplicados tal cual), §4.2 (turismo: 20 %, 90 % y 100 % previsibles → 50 %), §4.4 (49 %, 50 % y 51 % efectivos frente al 50 % aplicado) |
| `100 %` | art. 95.tres.2.ª, párrafo segundo | §3.1 (fracción 1 del 95.uno), §3.4 (fracción 1 de las dos excepciones del 5.º), §4.1 (99 %, 100 % y 101 %), §4.3 (letras a a f: 100 %), §4.4 (99 % y 100 % efectivos) |
| `$0` y `$0.01` | art. 96.uno y suelo de ADR 003 §4.1 | §5.3 ($0.00 y $0.01 con deducción reconocida y con cuota excluida) y §5.6 (suelo `$0` con cuota negativa) |

| Clase de entrada | Evidencia |
| :--- | :--- |
| `negative_money` | `quota_amount` de `-$1,000.00` en §5.6, con la deducción reconocida por la letra a) del número 5.º, con la reconocida por el «salvo» del número 6.º y con la cuota excluida: las tres en `$0.00` |
| (no declarada) fracción negativa | `expected_business_use_share` de `-0.25` acotada a 0 en §4.1 |

La puerta `scripts/check_boundaries.py` lee `test_file` del backlog y no `oracle_test_file` (ADR 022,
dudas del mismo lote, punto 4): la cobertura de este fichero no la comprueba ninguna herramienta y
queda para la revisión a mano del cruce *streaming*.

## 7. Notas de cierre

1. **Lo que este fichero no asevera, y por qué.** No se asevera ninguna combinación en la que el
   booleano y la clase se contradigan —`goods_affected_directly_and_exclusively` verdadero con una
   clase de no afectación presente—: es error del llamador y el *scope* no lo sanciona (ADR 022 §2.2,
   último párrafo, y ADR 003 §4.4). Tampoco se asevera el valor de `applied_business_use_share` con un
   grado efectivo acreditado superior a 1 (101 %): el ADR 026 §3.4.2 lo cierra como dato fuera de
   dominio y manda compararlo tal como llega, sin acotarlo, porque el llamador no puede acreditar más
   uso que el total —la fracción aplicada sí se acota en `[0, 1]`, y eso se prueba en §4.1 con el
   grado previsible del 101 % y el de `-0.25`—. El caso del grado efectivo del 101 % no se asevera
   porque el ADR confirma que el Oracle hace bien en no aseverarlo, no porque falte un valor.
2. **La regularización no recalcula nada aquí.** El art. 95.tres.3.ª manda regularizar por el
   procedimiento del capítulo I del título VIII, que es el *scope* `IvaInvestmentGoodsRegularisation`
   del ticket `W4-IVA-11`; este *scope* solo publica la fracción aplicada y el booleano (ADR 022
   §2.3).
3. **Art. 95.cuatro.** Los accesorios, combustibles, aparcamiento y peajes y la rehabilitación de los
   bienes de inversión siguen la regla del apartado tres con la clase y el grado del bien al que
   sirven; la metadata no tiene campos propios para ellos y por eso no hay frontera nueva que probar.
4. **Art. 96.uno.2.º** está **(Suprimido)** y no tiene clase en la enumeración: no se prueba.
5. **Art. 96.uno.5.º, letra a).** Remite a los números 2.º y 4.º del art. 7, que no están en el texto
   fijado de este ticket: el dato entra ya calificado por el llamador (ADR 003 §4.2) y este fichero no
   lo recalcula.
6. **Sin redondeo.** Las tres magnitudes fraccionarias no se convierten a `money` (ADR 003 §3.e.2) y
   la cuota deducible es el importe que entra o $0.00, sin producto ni división: no hay cadena en
   `decimal` que convertir una sola vez porque no hay operación aritmética en el módulo.
7. **Lo que el ADR 026 cierra de este ticket, y lo que este fichero añade por él.** El cruce ciego
   anterior devolvía «2 fallidos de 56» y el árbitro recalculó el recuento con el intérprete: **una**
   divergencia real de 94 aserciones, en `test_iva_deduction_limits_oracle.catala_en.md:1222` de la
   versión anterior de este fichero, la línea que hoy ocupa la misma aserción en §5.6 —la
   aserción de `deductible_amount` de §5.6 con `quota_amount` de `-$1,000.00` y la deducción
   reconocida—, atribuida al Coder; las otras 54 no se ejecutaron porque el backend aborta en la
   primera aserción fallida (ADR 026 §8.1 y §8.4). El valor de este fichero era el correcto y no se
   toca: $0.00 por el suelo de la deducción en cuota (ADR 003 §4.1), que el ADR 026 §3.1 ratifica
   para este *scope*. Añadidos por el ADR 026 §3.2, que manda aseverar la concurrencia de causas con
   los dos booleanos a la vez: §5.4 `96Uno_Cinco_A_And_Dos_Uno_Concur` (letra a) del número 5.º con
   el número 1.º del apartado dos, cuota de 2.000,00 → `$2,000.00`) y §5.4
   `96Uno_Cinco_A_And_Seis_Salvo_Concur` (letra a) del número 5.º con el «salvo» del número 6.º,
   cuota de 1.000,00 → `$1,000.00`), los dos con `prorrata_rule_applies` en verdadero y sin
   `Conflict`. Añadido por el §3.1: §5.6 `Negative_Quota_Rescued_By_Salvo`, la tercera evidencia de
   `negative_money`, que comprueba que el suelo alcanza también a la cuota negativa reconocida por el
   «salvo» del número 6.º. Los 56 casos anteriores se han releído otra vez contra `sources/` y
   ninguno cambia de valor: no había tramo mal leído, redondeo doble ni frontera `u±0.01` mal puesta.
8. **La otra duda del cierre anterior, cerrada por el §3.3.** El booleano
   `destined_to_be_delivered_for_consideration` cubre los números 2.º y 3.º del apartado dos: el texto
   describe en los dos el mismo hecho —destinar el bien o el servicio a una entrega o prestación a
   título oneroso— y la interfaz tiene un solo campo. Los dos se prueban en §5.2 (letra b) del número
   5.º) y §5.4 (96.dos.3.º sobre los servicios de viaje).
