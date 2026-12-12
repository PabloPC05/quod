> Using Bizkaia_family_unit

# Tests (Oracle) — W2-BI-14 Unidad familiar, tributación conjunta y reducción por tributación conjunta (arts. 73, 98 y 99)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del
módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla,
el hallazgo es que el módulo o la `catala-metadata` congelada no reproducen el BOE, y se escala
con el cierre JSON del ticket (`docs/ticket_reports/W2-BI-14__oracle.json`).

Texto fijado: `sources/ccaa/2026/bizkaia/NF-13-2013.md` (`NF-13-2013`, texto derivado del PDF
oficial `sources/ccaa/2026/bizkaia/NF-13-2013_consolidada_2026-01-01.pdf`, SHA-256
`2b7cc6bf5473…`, consolidado a 2026-01-01; ADR 008), **artículos 73, 98 y 99** (líneas
2153-2156, 2912-2944 y 2946-2986). La interfaz que se prueba es la `catala-metadata` congelada
por el Planner en `docs/wave2_backlog/bizkaia.json`, con huella
`defbbb57de58c0bd7a7ed278aa957f5f3b90e2f4b32b90f863381f5a771f8cc7`.

## 0. Texto de los artículos (cita literal)

### Artículo 73 (líneas 2153-2156)

Artículo 73. Reducción por tributación conjunta.

En los supuestos en que, de conformidad con lo dispuesto en el artículo 98 de esta Norma Foral se opte por la tributación conjunta, la base imponible general se reducirá en el importe de 4.896 euros anuales por declaración.

### Artículo 98 (líneas 2912-2944)

Artículo 98. Modalidades de la unidad familiar.

1\. Constituyen unidad familiar:

A) Aquella formada por los cónyuges no separados legalmente, así como los miembros de la pareja de hecho y, si los hubiere:

a) Los hijos e hijas menores, con excepción de los que, con el consentimiento de las personas progenitoras o adoptantes, vivan independientes de éstas.

b) Los hijos e hijas mayores de edad que, en el marco de lo dispuesto en el Título XI del Código Civil, estén sujetos a curatela con facultades de representación, siempre y cuando esta sea ejercida por las personas progenitoras o adoptantes.

c) Los menores vinculados a la persona contribuyente por razón de acogimiento permanente o guarda con fines de adopción formalizados ante la Entidad Pública con competencia en materia de protección de menores.

B) Aquella en la que solamente exista una persona progenitora, adoptante o acogedora, junto con las personas a que se refieren las letras a), b) y c) de la letra A) anterior.

C) Aquella formada por la persona o personas contribuyentes junto con las personas a que se refieren las letras a), b) y c) de la letra A) anterior cuya custodia le haya sido atribuida por razón de violencia doméstica o de género o cuya patria potestad exclusiva le haya sido atribuida, acreditadas ambas circunstancias en los términos que reglamentariamente se establezcan. A estos efectos, no se tendrá en cuenta la dependencia económica a que se refiere la letra D) siguiente de las personas cuya custodia o patria potestad exclusiva le haya sido atribuida.

D) Asimismo, en los casos de separación legal o cuando no existiera vínculo matrimonial o pareja de hecho, así como en los casos de existencia de resolución judicial al efecto, será unidad familiar la formada por la persona progenitora o la persona adoptante o acogedora y todas las personas que, dependiendo económicamente de forma exclusiva de él o ella, reúnan los requisitos a que se refieren las letras a), b) y c) de la letra A) anterior.

Se presumirá, salvo prueba en contrario, que ambos progenitores o progenitoras o personas adoptantes o acogedoras contribuyen al mantenimiento económico de los hijos e hijas, acogidos o acogidas.

No obstante lo previsto en el párrafo anterior, en los supuestos de custodia exclusiva se entenderá en todo caso que hay mantenimiento económico exclusivo de una sola persona progenitora, adoptante o acogedora cuando el importe de las anualidades por alimentos que perciba a favor de las personas descendientes comunes, adoptadas o acogidas que conformen la unidad familiar sea igual o inferior a 235 euros al mes por cada una de ellas. Esta cantidad podrá ser actualizada reglamentariamente.

Adicionalmente, a los efectos previstos en el párrafo anterior, la realidad y efectividad del mantenimiento económico exclusivo de una sola persona progenitora, adoptante o acogedora podrá ser acreditada, preferentemente, con la demanda judicial por impago de alimentos, la declaración jurada del progenitor o progenitora que no participa en el mantenimiento manifestando tal extremo, o la declaración jurada del progenitor o progenitora que no percibe el mantenimiento económico manifestando tal extremo, siempre que, en este último caso, la otra progenitora o progenitor no acredite en ninguna cuantía la deducción del artículo 79 de esta Norma Foral.

Sin perjuicio de lo dispuesto en el párrafo segundo de esta letra, en los supuestos de custodia compartida, se entenderá que hay mantenimiento económico exclusivo de una sola persona progenitora, adoptante o acogedora cuando se produzca el incumplimiento de la obligación de pago de los gastos ordinarios de convivencia por parte de una de las personas progenitoras, adoptantes o acogedoras que deberá ser acreditado mediante la presentación de la pertinente demanda judicial, en los términos que reglamentariamente se determinen.

Reglamentariamente podrán establecerse medios de prueba adicionales que permitan la acreditación del mantenimiento económico exclusivo, así como los medios de prueba que no se consideran válidos para efectuar dicha acreditación.

2\. Nadie podrá formar parte de dos unidades familiares al mismo tiempo.

3\. La determinación de los miembros de la unidad familiar se realizará atendiendo a la situación existente a 31 de diciembre de cada año.

En el caso de fallecimiento durante el año de algún miembro de la unidad familiar, el restante o restantes miembros de la unidad familiar podrán optar por la tributación conjunta, incluyendo en la declaración las rentas de la persona fallecida y, en su caso, las deducciones previstas en esta Norma Foral, a que dé derecho la persona fallecida que haya formado parte de la unidad familiar, sin que el importe de dichas deducciones se reduzca proporcionalmente hasta dicha fecha. Tampoco será objeto de reducción proporcional el importe de la reducción por tributación conjunta a que se refiere el artículo 73 de esta Norma Foral.

### Artículo 99 (líneas 2946-2986)

Artículo 99. Normas aplicables a la tributación conjunta.

1\. En la tributación conjunta serán aplicables las reglas generales de este Impuesto sobre determinación de la renta de los contribuyentes, determinación de las bases imponible y liquidable y de la deuda tributaria, con las especialidades que se fijan en este artículo.

2\. Los importes y límites cuantitativos establecidos a efectos de la tributación individual, se aplicarán en idéntica cuantía en la tributación conjunta, sin que proceda su elevación o multiplicación en función del número de miembros de la unidad familiar.

No obstante lo establecido en el párrafo anterior:

a) Cuando haya más de un perceptor de rendimientos del trabajo, la bonificación a que se refiere el artículo 23 de esta Norma Foral se aplicará teniendo en cuenta la totalidad de los rendimientos del trabajo, independientemente del número de perceptores.

b) Serán compensables, con arreglo a las reglas generales de este Impuesto, los saldos negativos de rendimientos de actividades económicas, los saldos negativos de la base imponible del ahorro, las pérdidas patrimoniales y las bases liquidables generales negativas, realizadas y no compensadas por los contribuyentes componentes de la unidad familiar en períodos impositivos anteriores en que hayan tributado individualmente.

Los indicados conceptos serán compensables exclusivamente, en caso de tributación individual posterior, por aquellos contribuyentes a quienes correspondan de acuerdo con las reglas sobre individualización de rentas contenidas en esta Norma Foral.

c) Los límites máximos de reducción de la base imponible general previstos en los artículos 71 y 72, así como en la disposición adicional octava de esta Norma Foral, serán aplicados individualmente por cada partícipe, mutualista, asegurado o socio integrado en la unidad familiar. Asimismo, se tendrá en cuenta la proporción de base imponible de cada contribuyente a los efectos de lo dispuesto en el artículo 67 de esta Norma Foral.

d) La deducción prevista en el artículo 83 de esta Norma Foral se aplicará por cada contribuyente que tenga la edad a que se refiere dicho artículo. Para la aplicación de esta deducción, la base imponible en tributación conjunta, calculada conforme al apartado 4 del citado artículo 83, deberá ser igual o inferior a 35.000 euros.

e) La cifra de 36.000 euros a que se refiere el apartado 3 del artículo 87 de esta Norma Foral se aplicará individualmente por cada contribuyente. No obstante, la deducción máxima anual a que se refieren los apartados 2 y 4 del artículo 87 de esta Norma Foral no podrá superar, respectivamente, las cantidades de 1.530 y 1.955 euros, independientemente del número de miembros de la unidad familiar, salvo en el caso de declaración conjunta de las unidades familiares a que se refiere el apartado 1 del artículo 98 de esta Norma Foral en que dichos límites se duplicarán.

f) El límite máximo previsto en el artículo 90 bis de esta Norma Foral, se aplicará por cada uno de los y de las contribuyentes que adquiera las participaciones o deposite cantidades en entidades de crédito de acuerdo con lo dispuesto en dicho artículo.

g) La deducción prevista en el artículo 93 de esta Norma Foral se aplicará por cada contribuyente que satisfaga cuotas a sindicatos de trabajadores.

h) En los supuestos previstos en el artículo 93 bis de esta Norma Foral, en el caso de que en el período impositivo en el que se van a aplicar las deducciones pendientes de aplicación se opte por la tributación conjunta y existan varias personas con derecho a aplicar las citadas deducciones, unas con edad inferior y otras con edad superior a 36 años, se aplicará lo dispuesto en el apartado 1 de dicho artículo 93 bis.

Las deducciones susceptibles de traslado generadas por las y los contribuyentes miembros de la unidad familiar en períodos impositivos anteriores en los que hayan tributado individualmente, podrán ser aplicadas en tributación conjunta, respetando los mismos límites, porcentajes y requisitos del período impositivo de origen.

En caso de tributación individual posterior, las deducciones susceptibles de aplicación en virtud de lo dispuesto en el artículo 93 bis de esta Norma Foral, se podrán aplicar por aquellas o aquellos contribuyentes que hayan generado el derecho a su aplicación siendo, en su caso, aplicable la regla de distribución de las deducciones no aplicadas a que se refiere el párrafo siguiente.

En el caso de que las deducciones se hubieran generado en el período impositivo en que se tributó a través de la modalidad conjunta y no hubieran podido ser deducidas en dicho período impositivo por insuficiencia de cuota íntegra, a efectos de la posterior tributación individual cada contribuyente podrá aplicar la cuantía de deducción pendiente de aplicación que haya generado. Cuando no pueda determinarse la cuantía que corresponde a cada miembro de la unidad familiar, la misma se distribuirá a partes iguales entre los miembros de la unidad familiar mayores de edad.

i) En los casos en que se opte por la tributación conjunta, serán aplicables las deducciones de la cuota íntegra previstas en esta Norma Foral en las que se establezca la facultad de que sean practicadas en los periodos impositivos inmediatos y sucesivos a aquellos en los que se generen, en los términos que se establezcan en cada una de ellas, cuando por insuficiencia de cuota no hubieran sido aplicadas por los contribuyentes componentes de la unidad familiar en períodos impositivos anteriores en que los que estos hayan tributado individualmente, respetando los mismos límites, porcentajes y requisitos del período impositivo de origen.

Las indicadas deducciones serán aplicables exclusivamente, en caso de tributación individual posterior por aquellos contribuyentes que las hubieran generado. Cuando no pueda determinarse la cuantía que corresponde a cada miembro de la unidad familiar, la misma se distribuirá a partes iguales entre los miembros de la unidad familiar mayores de edad.

3\. Las rentas de cualquier tipo obtenidas por personas físicas integradas en una unidad familiar que hayan optado por la tributación conjunta, serán gravadas acumuladamente.

4\. La autoliquidación en tributación conjunta será suscrita y presentada por los miembros de la unidad familiar mayores de edad que actuarán en representación de los menores integrados en ella en los términos del apartado 1 del artículo 44 de la Norma Foral General Tributaria del Territorio Histórico de Bizkaia.

5\. Todos los miembros de la unidad familiar quedarán conjunta y solidariamente sometidos a este Impuesto, sin perjuicio del derecho a prorratear entre sí la deuda tributaria, según la parte de renta sujeta que corresponda a cada uno de ellos.

De las letras del apartado 2 solo d) y e) traen importes que este ticket pruebe; el resto (bonificación del
art. 23, compensación de saldos negativos, límites de los arts. 71, 72, 90 bis y 93, traslado de
deducciones y firma de la autoliquidación) queda fuera de las dos salidas del contrato congelado y se
cita aquí para dejar constancia de que no se confunde con los dos límites que sí se prueban.

## 1. Reglas de traducción aplicadas (ADR 003 y ADR 007 §5)

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «la base imponible general se reducirá en el importe de 4.896 euros anuales **por declaración**» (art. 73) | la reducción es un importe fijo de $4,896.00 por declaración conjunta: no se multiplica por los miembros ni se prorratea por los días del año | literal «por declaración» + art. 99.2, párrafo primero |
| «En los supuestos en que … **se opte** por la tributación conjunta» (art. 73) | la reducción solo existe si el llamador optó por la conjunta; sin opción, $0.00 | lectura literal |
| «Tampoco será objeto de reducción proporcional el importe de la reducción por tributación conjunta» (art. 98.3, párrafo final) | ningún prorrateo temporal: la fecha de la declaración no altera los $4,896.00 | lectura literal |
| «se entenderá **en todo caso** que hay mantenimiento económico exclusivo … cuando el importe de las anualidades por alimentos … sea **igual o inferior** a 235 euros al mes por cada una de ellas» (art. 98.1.D, párrafo tercero) | con custodia exclusiva, `anualidad <= $235.00` acredita por sí sola el mantenimiento exclusivo; el valor exacto de $235.00 pertenece al lado que acredita (ADR 003 §1.1) | lectura literal + ADR 003 §1.1 |
| «Se presumirá, salvo prueba en contrario, que ambos progenitores … contribuyen al mantenimiento económico» (art. 98.1.D, párrafo segundo) | por encima de $235.00 y sin prueba en contrario, la presunción legal es de doble mantenimiento: no hay unidad de la letra D) | lectura literal |
| «la realidad y efectividad del mantenimiento económico exclusivo … podrá ser acreditada» (art. 98.1.D, párrafo cuarto) | la prueba en contrario que rompe la presunción la entrega el llamador en `maintenance_borne_exclusively_by_one_parent` | ADR 003 §4.2 (los hechos que la ley remite a prueba no se modelan) |
| «no se tendrá en cuenta la dependencia económica a que se refiere la letra D) siguiente» (art. 98.1.C) | la letra C) **prevalece** sobre el requisito económico de la letra D): con custodia atribuida por violencia de género hay unidad aunque la anualidad supere $235.00 | lectura literal + `AGENTS.md` §1.2 (`label`, no `not cond_B`) |
| «Nadie podrá formar parte de dos unidades familiares al mismo tiempo» (art. 98.2) | el resultado `member_of_a_single_family_unit` dice si la persona pertenece a **una** unidad; la determinación es única por contribuyente | lectura literal |
| «la base imponible en tributación conjunta … deberá ser **igual o inferior** a 35.000 euros» (art. 99.2.d) | el límite de renta de la deducción por edad en conjunta es $35,000.00 y su valor exacto pertenece al lado que da derecho | lectura literal + ADR 003 §1.1 |
| «se aplicarán en idéntica cuantía … sin que proceda su elevación o multiplicación» (art. 99.2, párrafo primero) | los 36.000 euros del art. 87.3 **no** se duplican en conjunta: el límite vitalicio de la declaración sigue siendo $36,000.00 | lectura literal |
| «se aplicará individualmente por cada contribuyente» (art. 99.2.e, primera frase) | el 36.000 es un límite por contribuyente, no un importe que se sume en la declaración: el contrato no recibe el número de miembros, así que el límite exportado es el individual | literal + contrato congelado (sin entrada de miembros) |
| «salvo en el caso de declaración conjunta de las unidades familiares a que se refiere el apartado 1 del artículo 98 **en que dichos límites se duplicarán**» (art. 99.2.e) | 1.530 y 1.955 se duplican a $3,060.00 y $3,910.00 en conjunta; la excepción alcanza solo a los arts. 87.2 y 87.4, no al 36.000 del art. 87.3 | lectura literal del «salvo» + `AGENTS.md` §1.2 |
| «la deducción máxima anual a que se refieren los apartados 2 y 4 del artículo 87 … 1.530 y 1.955 euros» (art. 99.2.e) | el límite anual es $1,530.00 y, para el contribuyente menor de 36 años del art. 87.4, $1,955.00 | art. 87.2 y 87.4.b), citados por el propio art. 99.2.e |
| toda deducción y todo límite | ningún importe puede salir negativo ni multiplicarse por el número de miembros | ADR 003 §4.1 y art. 99.2, párrafo primero |

### 1.1 Los dos *scopes* del contrato y qué entrega el llamador

`BizkaiaFamilyUnitReduction` recibe la opción de la conjunta, la modalidad de la unidad familiar, la
fecha de la declaración, la anualidad por alimentos y mes y por descendiente, y los dos hechos que la
ley remite a prueba (custodia exclusiva y mantenimiento exclusivo). Devuelve la reducción del art. 73
y el booleano de pertenencia a una sola unidad familiar (art. 98.2).

`BizkaiaJointFilingLimits` no recibe la modalidad: la duplicación del art. 99.2.e alcanza a **todas**
las unidades familiares del apartado 1 del art. 98 (letras A, B, C y D), de modo que la única entrada
que decide es `joint_filing_elected`. `taxpayer_age` decide entre el límite del art. 87.2 y el del
art. 87.4.b) («edad inferior a 36 años»), y `tax_base` es el dato con el que otro módulo compara
(art. 99.2.d fija el 35.000 como **límite**, no como comparación).

### 1.2 La cadena de excepciones que el texto hace prevalecer

El artículo 98 tiene dos reglas que pueden concurrir sobre el mismo hecho y el texto resuelve cuál
manda; por eso se prueban las dos caras, sin `not cond_B` (`AGENTS.md` §1.2):

| Regla que prevalece | Regla desplazada | Caso que lo fija |
| :--- | :--- | :--- |
| art. 98.1.C («no se tendrá en cuenta la dependencia económica a que se refiere la letra D)») | art. 98.1.D (dependencia económica exclusiva) | `Exclusive_Custody_Violence_Prevails_Over_D` frente a `Alimony_235_01` |
| art. 98.1.D, párrafo tercero («en todo caso … cuando … sea igual o inferior a 235 euros») | art. 98.1.D, párrafo segundo (presunción de doble mantenimiento) | `Alimony_234_99` y `Alimony_235_00` frente a `Alimony_235_01` |
| art. 98.1.D, párrafo cuarto (prueba en contrario) | art. 98.1.D, párrafo segundo (presunción) | `Alimony_Above_Threshold_But_Proved_Exclusive` |
| art. 99.2.e («salvo … en que dichos límites se duplicarán») | art. 99.2, párrafo primero («idéntica cuantía») | `Joint_Doubles_Annual_Limit` frente a `Individual_Annual_Limit` |

### 1.3 La escala autonómica y la columna «cuota íntegra»

Los artículos 73, 98 y 99 **no traen escala de gravamen ni cuadro de cuota íntegra**: el art. 99.3
solo dice que las rentas se gravan «acumuladamente» y la escala con su columna de cuota íntegra es del
ticket `W2-BI-16` (`Bizkaia_scale`) y de la cuota del `W2-BI-17`. Aquí no hay ninguna cuota que
contrastar, así que la comprobación de la columna del cuadro del BOE no se replica: los únicos
«tramos» de este ticket son los dos escalones de edad del art. 87.4 (35 y 36 años) y los umbrales en
importe de §2.2.

## 2. Las cuentas a mano

### 2.1 Los dos cálculos del contrato congelado

```
  joint_filing_reduction = $4,896.00   si joint_filing_elected      (art. 73: «por declaración»)
                         = $0.00       en otro caso

  member_of_a_single_family_unit =
      true                              si la modalidad es A), B) o C) del art. 98.1
                                        (en C) no se mira la dependencia económica)
      maintenance_borne_exclusively_by_one_parent
          or ( exclusive_custody and monthly_alimony_per_descendant <= $235.00 )
                                        si la modalidad es D) del art. 98.1
```

La anualidad entra como importe **por descendiente y mes**, tal como la nombra el art. 98.1.D
(«por cada una de ellas»), de modo que no hay prorrateo ni divisor que blindar en este módulo.

```
  age_deduction_income_limit        = $35,000.00            en conjunta (art. 99.2.d)
  housing_acquisition_annual_limit  = $1,530.00             individual, edad >= 36 (art. 87.2)
                                    = $1,955.00             individual, edad <  36 (art. 87.4.b)
                                    = $3,060.00             conjunta y edad >= 36 (1.530 x 2)
                                    = $3,910.00             conjunta y edad <  36 (1.955 x 2)
  housing_acquisition_lifetime_limit = $36,000.00           las dos modalidades (art. 87.3, «se
                                                            aplicará individualmente por cada
                                                            contribuyente»: no se duplica)
```

### 2.2 Fronteras de cada umbral declarado

| Umbral `u` | Precepto | `u − 0,01` | `u` | `u + 0,01` | Casos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $4,896.00 | art. 73 (importe fijo) | la reducción no es $4,895.99 | $4,896.00 | la reducción no es $4,896.01 | §3.1 |
| $235.00 | art. 98.1.D, párrafo tercero | $234.99 → mantenimiento exclusivo | $235.00 → mantenimiento exclusivo | $235.01 → presunción de doble mantenimiento | §3.2 |
| $35,000.00 | art. 99.2.d | base $34,999.99 → límite $35,000.00 | base $35,000.00 → límite $35,000.00 | base $35,000.01 → límite $35,000.00 | §3.3 |
| $1,530.00 | art. 99.2.e y art. 87.2 | el límite no es $1,529.99 | $1,530.00 | el límite no es $1,530.01 | §3.4 |
| $1,955.00 | art. 99.2.e y art. 87.4.b) | el límite no es $1,954.99 | $1,955.00 | el límite no es $1,955.01 | §3.4 |
| $36,000.00 | art. 99.2.e y art. 87.3 | el límite no es $35,999.99 | $36,000.00 | el límite no es $36,000.01 | §3.4 |
| 36 años | art. 87.4 («edad inferior a 36 años») | 35 años → $1,955.00 | 36 años → $1,530.00 | 37 años → $1,530.00 | §3.4 |

Los tres umbrales de importe fijo ($4,896.00, $1,530.00, $1,955.00, $36,000.00) no son puertas de un
tramo: son el importe legal exacto. Su frontera se prueba como «el valor no está un céntimo por debajo
ni por encima», con las tres aserciones del importe, el inferior y el superior en el mismo escenario
(`ADR 003` §1.2 y `AGENTS.md` §3).

### 2.3 Desambiguaciones que fijan los casos

| Caso | Lectura que fija | La lectura descartada daría |
| :--- | :--- | :--- |
| `Modality_A_Ignores_Maintenance` frente a `Joint_Not_Elected_0_00` | la reducción es un importe por declaración: **$4,896.00** | 0,00 euros si no se prueba la composición de la unidad |
| `Boundary_Date_Leap_Day` y `Boundary_Date_Mid_Year` | sin prorrateo por días: **$4,896.00** | 4.896 × días/365 |
| `Alimony_235_00_At_Threshold` | «igual o inferior» incluye el valor exacto: **unidad** | > 235 estricto: la anualidad de 235,00 negaría la unidad |
| `Alimony_235_01_No_Exclusive_Maintenance` | la presunción de doble mantenimiento deja sin unidad la letra D): **false** | «en todo caso» leído como presunción indefinida: true |
| `Exclusive_Custody_Violence_Prevails_Over_D` con anualidad de $800.00 | la letra C) no exige dependencia económica: **true** | false, aplicando el umbral de 235 de la letra D) |
| `Joint_Lifetime_Limit_Not_Doubled` | el 36.000 no se duplica: **$36,000.00** | 72.000,00 si se duplicase con el art. 87.2 y 87.4 |
| `Joint_Young_Doubles_3910` | el 1.955 del art. 87.4 también se duplica: **$3,910.00** | 1.955,00 (solo se duplica el del art. 87.2) |

## 3. Casos

Todos los escenarios del primer *scope* fijan sus seis entradas (`joint_filing_elected`,
`family_unit_modality`, `declaration_date`, `monthly_alimony_per_descendant`, `exclusive_custody` y
`maintenance_borne_exclusively_by_one_parent`) y aseveran la reducción y/o el booleano; los del
segundo fijan sus tres entradas (`joint_filing_elected`, `taxpayer_age` y `tax_base`) y aseveran los
límites. Los `internal` (`monthly_alimony_threshold_met`) **no** se aseveran: `clerk typecheck` los
rechaza porque no son salidas declaradas del *scope*, así que el umbral de 235 se fija por la salida
`member_of_a_single_family_unit`, con la cuenta a la vista en cada comentario.

### 3.1 Art. 73 — importe fijo por declaración, con su frontera exacta

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Joint_Elected_4896_00:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Joint_Elected_4896_00:
  # Art. 73: optando por la conjunta, la base imponible general se reduce en 4.896 euros anuales
  # por declaración, una sola vez y no por miembro. Frontera del importe fijo: 4.896,00 y no
  # 4.895,99 ni 4.896,01. Modalidad A) y a 31 de diciembre (art. 98.3).
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals MarriedOrRegisteredPartner
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals true
  assertion result.joint_filing_reduction = $4,896.00
  assertion result.joint_filing_reduction > $4,895.99
  assertion result.joint_filing_reduction < $4,896.01
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Joint_Not_Elected_0_00:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Joint_Not_Elected_0_00:
  # Art. 73: «En los supuestos en que … se opte por la tributación conjunta». Sin la opción no
  # hay reducción, aunque la unidad familiar del art. 98.1.A) exista y el mantenimiento sea
  # exclusivo: 0,00.
  definition result.joint_filing_elected equals false
  definition result.family_unit_modality equals MarriedOrRegisteredPartner
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals true
  assertion result.joint_filing_reduction = $0.00
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Joint_Elected_Not_Dependent_On_Maintenance:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Joint_Elected_Not_Dependent_On_Maintenance:
  # Art. 73 no condiciona la reducción al mantenimiento ni a la custodia: con la anualidad muy
  # por encima de 235,00 y sin acreditar el mantenimiento exclusivo, la reducción sigue siendo
  # 4.896,00, porque es un importe «por declaración». El booleano del art. 98.1.D sí cambia; ahí
  # no hay aserción (ver §3.2, caso Alimony_235_01).
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $500.00
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $4,896.00
```

### 3.2 Art. 98.1.D — el umbral de 235 euros y la presunción de doble mantenimiento

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Alimony_234_99_Deemed_Exclusive:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Alimony_234_99_Deemed_Exclusive:
  # u - 0,01 del art. 98.1.D, párrafo tercero: con custodia exclusiva, una anualidad de 234,99
  # euros al mes por descendiente acredita «en todo caso» el mantenimiento económico exclusivo,
  # aunque el llamador no lo confirme. Hay unidad de la letra D) y, optando por la conjunta,
  # la reducción del art. 73 es 4.896,00.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $234.99
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
  assertion result.joint_filing_reduction = $4,896.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Alimony_235_00_At_Threshold:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Alimony_235_00_At_Threshold:
  # u del art. 98.1.D: «sea igual o inferior a 235 euros al mes por cada una de ellas». El valor
  # exacto pertenece al lado que acredita (ADR 003 §1.1): 235,00 → hay mantenimiento exclusivo y
  # la unidad de la letra D) existe. La reducción es 4.896,00.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $235.00
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
  assertion result.joint_filing_reduction = $4,896.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Alimony_235_01_No_Exclusive_Maintenance:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Alimony_235_01_No_Exclusive_Maintenance:
  # u + 0,01: 235,01 supera el «en todo caso» del párrafo tercero y vuelve a operar la
  # presunción del párrafo segundo, «salvo prueba en contrario»: sin prueba (el llamador entrega
  # false) se presume que ambos progenitores contribuyen, así que no hay unidad de la letra D).
  # La reducción del art. 73 no se asevera aquí: sin unidad familiar no se puede optar por la
  # conjunta (art. 98.1 y 73) y la spec congelada no dice qué devuelve en ese caso.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $235.01
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = false
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Alimony_Above_Threshold_But_Proved_Exclusive:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Alimony_Above_Threshold_But_Proved_Exclusive:
  # Art. 98.1.D, párrafo cuarto: la realidad del mantenimiento exclusivo se puede acreditar con
  # otros medios (demanda judicial por impago, declaración jurada…), que el llamador resume en
  # maintenance_borne_exclusively_by_one_parent. Con 235,01 y la prueba aportada hay unidad.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $235.01
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals true
  assertion result.member_of_a_single_family_unit = true
  assertion result.joint_filing_reduction = $4,896.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Exclusive_Custody_Violence_Prevails_Over_D:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Exclusive_Custody_Violence_Prevails_Over_D:
  # Art. 98.1.C: «no se tendrá en cuenta la dependencia económica a que se refiere la letra D)
  # siguiente». Es la excepción que el texto hace prevalecer: con la custodia atribuida por
  # violencia de género hay unidad familiar aunque la anualidad sea de 800,00 al mes por
  # descendiente y el mantenimiento exclusivo no esté acreditado. La reducción, optando por la
  # conjunta, es 4.896,00.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals ExclusiveCustodyAttributedByGenderViolence
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $800.00
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
  assertion result.joint_filing_reduction = $4,896.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Single_Parent_Modality_No_Income_Test:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Single_Parent_Modality_No_Income_Test:
  # Art. 98.1.B: la unidad del progenitor solo exige las personas de las letras a), b) y c) de la
  # letra A); no pasa por la dependencia económica de la letra D), de modo que la anualidad de
  # 400,00 no la destruye. Hay unidad y, en conjunta, reducción de 4.896,00.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals SingleParent
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $400.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
  assertion result.joint_filing_reduction = $4,896.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Modality_A_Ignores_Maintenance:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Modality_A_Ignores_Maintenance:
  # Art. 98.1.A: los cónyuges no separados legalmente forman unidad familiar sin ningún requisito
  # económico; los 300,00 de anualidad y el mantenimiento no acreditado no la afectan. Sin optar
  # por la conjunta, la reducción es 0,00.
  definition result.joint_filing_elected equals false
  definition result.family_unit_modality equals MarriedOrRegisteredPartner
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals $300.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
  assertion result.joint_filing_reduction = $0.00
```

### 3.3 Clase `negative_money` y fechas de frontera (arts. 98.1.D y 98.3)

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Negative_Alimony_Threshold_Met:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Negative_Alimony_Threshold_Met:
  # Clase negative_money: una anualidad negativa de -$100.00 es imposible en la realidad, pero es
  # la entrada que el contrato admite y no puede romper la comparación del art. 98.1.D: -100,00
  # es «igual o inferior a 235 euros», así que con custodia exclusiva hay mantenimiento
  # exclusivo. Sin la opción de conjunta, la reducción es 0,00.
  definition result.joint_filing_elected equals false
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-12-31|
  definition result.monthly_alimony_per_descendant equals -$100.00
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.member_of_a_single_family_unit = true
  assertion result.joint_filing_reduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Boundary_Date_Leap_Day:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Boundary_Date_Leap_Day:
  # Clase boundary_dates: 29 de febrero de un año bisiesto. Art. 98.3, párrafo final: la
  # reducción por tributación conjunta «no será objeto de reducción proporcional» por el
  # fallecimiento durante el año, así que la fecha no prorratea los 4.896,00.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals MarriedOrRegisteredPartner
  definition result.declaration_date equals |2024-02-29|
  definition result.monthly_alimony_per_descendant equals $0.00
  definition result.exclusive_custody equals false
  definition result.maintenance_borne_exclusively_by_one_parent equals true
  assertion result.joint_filing_reduction = $4,896.00
  assertion result.member_of_a_single_family_unit = true
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Boundary_Date_Mid_Year:
  output result scope Bizkaia_family_unit.BizkaiaFamilyUnitReduction

scope Test_Oracle_Bizkaia_W2BI14_Boundary_Date_Mid_Year:
  # Clase boundary_dates: fin de mes (30 de junio). La reducción es anual y no se prorratea por
  # los días transcurridos: 4.896,00 enteros.
  definition result.joint_filing_elected equals true
  definition result.family_unit_modality equals EconomicallyDependentChildren
  definition result.declaration_date equals |2026-06-30|
  definition result.monthly_alimony_per_descendant equals $100.00
  definition result.exclusive_custody equals true
  definition result.maintenance_borne_exclusively_by_one_parent equals false
  assertion result.joint_filing_reduction = $4,896.00
  assertion result.member_of_a_single_family_unit = true
```

### 3.4 Art. 99.2.e — los límites que se duplican y el que no

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Individual_Annual_Limit_1530:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_Oracle_Bizkaia_W2BI14_Individual_Annual_Limit_1530:
  # Art. 99.2.e, párrafo primero: en individual, «idéntica cuantía», sin duplicar. La deducción
  # máxima anual del art. 87.2 es 1.530,00 euros, y el límite vitalicio del art. 87.3, 36.000,00.
  # Frontera del importe fijo: 1.530,00 ni 1.529,99 ni 1.530,01.
  definition result.joint_filing_elected equals false
  definition result.taxpayer_age equals 40
  definition result.tax_base equals $30,000.00
  assertion result.housing_acquisition_annual_limit = $1,530.00
  assertion result.housing_acquisition_annual_limit > $1,529.99
  assertion result.housing_acquisition_annual_limit < $1,530.01
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
  assertion result.housing_acquisition_lifetime_limit > $35,999.99
  assertion result.housing_acquisition_lifetime_limit < $36,000.01
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Individual_Young_35_Limit_1955:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_Oracle_Bizkaia_W2BI14_Individual_Young_35_Limit_1955:
  # Art. 87.4.b), al que remite el art. 99.2.e: «En los supuestos en que el contribuyente tenga
  # una edad inferior a 36 años … la deducción máxima anual establecida en el apartado 2 anterior
  # será de 1.955 euros». Con 35 años, 1.955,00 (ni 1.954,99 ni 1.955,01). El vitalicio no cambia.
  definition result.joint_filing_elected equals false
  definition result.taxpayer_age equals 35
  definition result.tax_base equals $30,000.00
  assertion result.housing_acquisition_annual_limit = $1,955.00
  assertion result.housing_acquisition_annual_limit > $1,954.99
  assertion result.housing_acquisition_annual_limit < $1,955.01
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Age_36_Boundary_Is_Not_Under_36:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_Oracle_Bizkaia_W2BI14_Age_36_Boundary_Is_Not_Under_36:
  # Umbral de edad del art. 87.4: «edad inferior a 36 años». El valor exacto 36 no es inferior a
  # 36, así que el límite es el del art. 87.2: 1.530,00, no 1.955,00.
  definition result.joint_filing_elected equals false
  definition result.taxpayer_age equals 36
  definition result.tax_base equals $30,000.00
  assertion result.housing_acquisition_annual_limit = $1,530.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Age_37_Waives_The_Young_Limit:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_Oracle_Bizkaia_W2BI14_Age_37_Waives_The_Young_Limit:
  # Un año por encima del umbral: sigue fuera del art. 87.4 y el límite anual es 1.530,00.
  definition result.joint_filing_elected equals false
  definition result.taxpayer_age equals 37
  definition result.tax_base equals $30,000.00
  assertion result.housing_acquisition_annual_limit = $1,530.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Joint_Doubles_Annual_Limit_3060:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_Oracle_Bizkaia_W2BI14_Joint_Doubles_Annual_Limit_3060:
  # Art. 99.2.e, «salvo en el caso de declaración conjunta de las unidades familiares a que se
  # refiere el apartado 1 del artículo 98 en que dichos límites se duplicarán»: 1.530 x 2 =
  # 3.060,00. La modalidad no entra en el contrato porque el «salvo» alcanza a las cuatro letras
  # del art. 98.1.
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 40
  definition result.tax_base equals $30,000.00
  assertion result.housing_acquisition_annual_limit = $3,060.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Joint_Young_Doubles_3910:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_Oracle_Bizkaia_W2BI14_Joint_Young_Doubles_3910:
  # El «dichos límites se duplicarán» del art. 99.2.e abarca los dos importes que la frase cita,
  # 1.530 y 1.955: con 35 años en conjunta, 1.955 x 2 = 3.910,00.
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 35
  definition result.tax_base equals $30,000.00
  assertion result.housing_acquisition_annual_limit = $3,910.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Joint_Lifetime_Limit_Not_Doubled:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_Oracle_Bizkaia_W2BI14_Joint_Lifetime_Limit_Not_Doubled:
  # Art. 99.2.e, primera frase: «La cifra de 36.000 euros a que se refiere el apartado 3 del
  # artículo 87 se aplicará individualmente por cada contribuyente», y el «se duplicarán» de la
  # segunda frase solo alcanza a los apartados 2 y 4. En conjunta el límite vitalicio sigue en
  # 36.000,00 (no 72.000,00), con su frontera de un céntimo.
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 40
  definition result.tax_base equals $30,000.00
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
  assertion result.housing_acquisition_lifetime_limit > $35,999.99
  assertion result.housing_acquisition_lifetime_limit < $36,000.01
```

### 3.5 Art. 99.2.d — el límite de renta de la deducción por edad en conjunta

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Age_Limit_34999_99:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_Oracle_Bizkaia_W2BI14_Age_Limit_34999_99:
  # u - 0,01 del art. 99.2.d («igual o inferior a 35.000 euros»): un céntimo por debajo del
  # límite. El límite en conjunta es 35.000,00 y no se duplica (art. 99.2, párrafo primero: no
  # procede «elevación o multiplicación»).
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 70
  definition result.tax_base equals $34,999.99
  assertion result.age_deduction_income_limit = $35,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Age_Limit_35000_00:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_Oracle_Bizkaia_W2BI14_Age_Limit_35000_00:
  # u: «igual o inferior a 35.000 euros» incluye el valor exacto (ADR 003 §1.1), así que
  # 35.000,00 está dentro y el límite exportado es 35.000,00.
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 70
  definition result.tax_base equals $35,000.00
  assertion result.age_deduction_income_limit = $35,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Age_Limit_35000_01:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_Oracle_Bizkaia_W2BI14_Age_Limit_35000_01:
  # u + 0,01: un céntimo por encima del límite. Se asevera que el límite exportado sigue siendo
  # 35.000,00: el contrato se llama «Limits» y sus tres salidas son umbrales, no el resultado de
  # la comparación, que corresponde al módulo de la deducción por edad (W2-BI-20). La duda D-2
  # del cierre JSON deja anotada la lectura alternativa (0,00 por encima del límite).
  definition result.joint_filing_elected equals true
  definition result.taxpayer_age equals 70
  definition result.tax_base equals $35,000.01
  assertion result.age_deduction_income_limit = $35,000.00
```

### 3.6 Clase `negative_money` en el segundo *scope*

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI14_Negative_Base_Keeps_Limits:
  output result scope Bizkaia_family_unit.BizkaiaJointFilingLimits

scope Test_Oracle_Bizkaia_W2BI14_Negative_Base_Keeps_Limits:
  # Clase negative_money: el art. 83.4, al que remite el art. 99.2.d, contempla una base
  # imponible general negativa («se computará cero»). Unos límites cuantitativos no dependen del
  # signo de la base: en individual, 1.530,00 y 36.000,00.
  definition result.joint_filing_elected equals false
  definition result.taxpayer_age equals 40
  definition result.tax_base equals -$1,000.00
  assertion result.housing_acquisition_annual_limit = $1,530.00
  assertion result.housing_acquisition_lifetime_limit = $36,000.00
```

## 4. Clases de entrada declaradas por el ticket

| Clase | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | `-$100.00` en `Negative_Alimony_Threshold_Met` (§3.3) y `-$1,000.00` en `Negative_Base_Keeps_Limits` (§3.6) |
| `boundary_dates` | `|2024-02-29|` (29 de febrero bisiesto) en `Boundary_Date_Leap_Day` y `|2026-06-30|` (fin de mes) en `Boundary_Date_Mid_Year` (§3.3), además de `|2026-12-31|` (art. 98.3) en el resto de escenarios del primer *scope* |

El contrato congelado **no tiene listas ni divisores**: ninguna entrada es una colección ni hay
cociente que prorratee (la anualidad llega ya «por cada una de ellas», art. 98.1.D), así que
`empty_and_singleton_list` y `zero_divisor` no aplican a este ticket y no se declaran en el backlog.

## 5. Resumen de fronteras y clases probadas

| Umbral | Escenarios | Aserciones |
| :--- | :--- | :--- |
| $4,896.00 (art. 73) | 13 escenarios del primer *scope* | `= $4,896.00` con `> $4,895.99` y `< $4,896.01` en `Joint_Elected_4896_00` |
| $235.00 (art. 98.1.D) | `Alimony_234_99_Deemed_Exclusive`, `Alimony_235_00_At_Threshold`, `Alimony_235_01_No_Exclusive_Maintenance` | true / true / false en `member_of_a_single_family_unit` |
| $1,530.00 (art. 99.2.e y 87.2) | `Individual_Annual_Limit_1530` | `= $1,530.00` con `> $1,529.99` y `< $1,530.01` |
| $1,955.00 (art. 99.2.e y 87.4.b) | `Individual_Young_35_Limit_1955` | `= $1,955.00` con `> $1,954.99` y `< $1,955.01` |
| $36,000.00 (art. 99.2.e y 87.3) | `Individual_Annual_Limit_1530`, `Joint_Lifetime_Limit_Not_Doubled` | `= $36,000.00` con `> $35,999.99` y `< $36,000.01` |
| $35,000.00 (art. 99.2.d) | `Age_Limit_34999_99`, `Age_Limit_35000_00`, `Age_Limit_35000_01` | `= $35,000.00` en los tres |
| 36 años (art. 87.4) | `Individual_Young_35_Limit_1955`, `Age_36_Boundary_Is_Not_Under_36`, `Age_37_Waives_The_Young_Limit` | $1,955.00 / $1,530.00 / $1,530.00 |

Total: 24 escenarios `#[test]`, todos con el atributo exacto `#[test]` dentro de su bloque
`catala` (ADR 007 §17).
