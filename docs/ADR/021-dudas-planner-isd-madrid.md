# ADR-021: Decisiones del Planner de la Oleada 5B en la Comunidad de Madrid (ISD, solo donaciones)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 5B, capa autonómica de Madrid)
- **Ámbito:** `W5-ISD-MD-01` a `W5-ISD-MD-05`, congelados en
  `docs/wave5_backlog/isd_donaciones_madrid.json` (huella de la `catala-metadata` unida
  `0751b3fdd1d6c9f6ca477403e15c2350700c6d4cee55325a4cc5d04b41ec562f`)
- **Fuentes** (fijadas en `sources/MANIFEST.json`):
  - Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por el que se aprueba el
    Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en materia de tributos
    cedidos por el Estado (`CCAA_MADRID`): `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, commit
    `3541f55f01fc55603cde3709eb2757139a51af09`, SHA-256
    `09fffd0baaa3ae8fa29f72ba6ec58c4896f585f77e952731e8bd0f1dfbf250d5`, `source_effective_date`
    2026-07-11.
  - Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones (`ISD_29_1987`):
    `sources/isd_29_1987/2026/BOE-A-1987-28141.md`.
  - Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las
    Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía
    (`LEY_22_2009_FINANCIACION_CCAA`): `sources/aux/2026/BOE-A-2009-20375.md`.
  - `docs/ADR/003-convenciones-de-modelado.md` (redondeo único, `money` frente a `decimal`, datos del
    llamador) y `docs/ADR/002-umbrales-de-edad.md` (edad cumplida).
  - `docs/ADR/012-dudas-planner-isd-donaciones.md`: spec estatal y capa de Galicia con las que esta
    capa se encadena.
- **Origen:** dudas del Planner al leer el capítulo III del texto madrileño. Se resuelven antes de
  congelar la `catala-metadata`. Los cierres `docs/ticket_reports/W5-ISD-MD-*__planner.json` citan
  estos apartados en `decisions` y no dejan ninguna duda con `needs_adr: true` ni de severidad
  `alta`.

## Contexto

El proyecto solo cubre el ISD de donaciones en dos comunidades: Galicia (ADR 012) y Madrid. La capa
madrileña hereda de la gallega la forma —calificación estatal antes del cálculo, hechos no
calculables como datos del llamador, una sola enumeración de grupos de parentesco, redondeo único—
y añade tres problemas que Galicia no tenía:

1. **Madrid ejerce las cuatro competencias del art. 48 de la Ley 22/2009.** El art. 23 publica una
   escala propia (dieciséis tramos, del 7,65 % al 34 %), el art. 24 publica su propia tabla de
   coeficientes con tramos de patrimonio preexistente en euros redondos, el art. 22 regula
   reducciones propias y el art. 25.2, bonificaciones de la cuota. No es el caso de Galicia, donde la
   escala de los grupos III y IV es la estatal transcrita.
2. **El capítulo III madrileño mezcla donaciones y mortis causa en el mismo artículo.** El art. 22
   dedica los apartados Uno y Dos a las adquisiciones «mortis causa» y los Tres y Cuatro a las
   gratuitas «inter vivos»; el art. 25.1 bonifica las mortis causa y el 25.2 las inter vivos. Separar
   los apartados sin romper el artículo es la primera tarea del Planner.
3. **Madrid regula la donación en metálico con destino tasado** (art. 22 bis), figura que no existe
   en el texto gallego, con un límite acumulado de 250.000 euros y unas condiciones formales
   (documento público por encima de 10.000 euros) que se cruzan con las de la bonificación del
   art. 25.2.b).

El Planner trabaja solo con donaciones: no modela `mortis causa`, ni el Impuesto sobre Transmisiones
Patrimoniales y Actos Jurídicos Documentados, ni los seguros sobre la vida.

## Decisiones

### 1. Qué es de donaciones en el capítulo III y qué queda fuera

**Texto fijado, byte a byte.**

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:885` — «En las adquisiciones mortis causa, incluidas
> las de los beneficiarios de pólizas de seguros sobre la vida, la base liquidable se obtendrá
> aplicando a la base imponible las reducciones siguientes, que sustituyen a las análogas del Estado
> reguladas en el artículo 20.2 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y
> Donaciones:»

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:987` — «Tres. Reducción por la adquisición gratuita
> “inter vivos” de empresa individual o negocio profesional.»

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1043` — «Artículo 22 bis. Reducción propia por
> determinadas donaciones en metálico.»

**Decisión.** El fragmento congela cinco módulos y deja fuera el resto del capítulo:

| Artículo | Qué regula | ¿Se modela? |
| :--- | :--- | :--- |
| 21 | Reducciones «mortis causa» (mejora de las del art. 20.2 ISD, discapacidad, seguros, vivienda habitual) | No |
| 22.Uno y 22.Dos | Reducción del 99 % «mortis causa» de empresa y participaciones | No |
| 22.Tres y 22.Cuatro | Reducción del 99 % *inter vivos* de empresa, negocio y participaciones | Sí (`W5-ISD-MD-03`) |
| 22.Cinco | Deber de declarar el incumplimiento de la permanencia e intereses de demora | No |
| 22 bis | Reducción propia del 100 % en donaciones en metálico | Sí (`W5-ISD-MD-02`) |
| 23 y 24 | Tarifa y coeficiente multiplicador | Sí (`W5-ISD-MD-04`) |
| 25.1 | Bonificación del 99 % y del 50 % «mortis causa» | No |
| 25.2 | Bonificaciones en adquisiciones *inter vivos* | Sí (`W5-ISD-MD-05`) |
| 26 | Asimilación de uniones de hecho y de menores en tutela o acogimiento | Sí (`W5-ISD-MD-01`) |

**Por qué el art. 26 entra y el 21 no.** El art. 26 no es una reducción ni una bonificación: es la
norma que dice qué grupo de parentesco se aplica «a efectos de la aplicación de lo dispuesto en este
capítulo», y los arts. 22, 22 bis, 24 y 25.2 se apoyan en esos grupos. Sin él, la capa madrileña
aplicaría el 99 % a quien el texto asimila a cónyuge con el grupo que le diera el parentesco bruto.
El art. 21, en cambio, solo alcanza a las adquisiciones «mortis causa» y queda fuera de la oleada.

**Redacción aplicable a 2026.** El texto fijado no tiene ninguna nota «Téngase en cuenta» con efectos
2027 en el capítulo III. Las modificaciones del ISD son anteriores al ejercicio: los arts. 21, 22 y
22 bis por el art. único de la Ley 3/2026, de 30 de junio, y los arts. 22 bis y 25 por el art. único
de la Ley 2/2025, de 25 de junio con efectos desde el 1 de julio de 2025, con la corrección de errores
publicada en el BOCM número 161, de 8 de julio de 2025, para el apartado 2.b) del art. 25. La
instantánea del `MANIFEST` tiene `source_effective_date` 2026-07-11, así que la redacción transcrita
es la vigente en 2026 y no hay redacción posterior que excluir.

### 2. Art. 26: la asimilación de grupos precede al cálculo

**Texto fijado, byte a byte.**

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1166` — «A efectos de la aplicación de lo dispuesto en
> este capítulo, se asimilarán a cónyuges los miembros de uniones de hecho que cumplan los requisitos
> establecidos en la Ley 11/2001, de 19 de diciembre, de Uniones de Hecho de la Comunidad de Madrid y
> se encuentren inscritas en el Registro de Uniones de Hecho de la Comunidad de Madrid o en registros
> análogos existentes en otras Administraciones públicas, dentro o fuera del ámbito español.»

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1168` — «Asimismo, se asimilan a descendientes y
> adoptados a los menores vinculados al transmitente por razón de tutela o acogimiento familiar en los
> términos previstos en la legislación civil aplicable.»

**Decisión.** El *scope* `IsdMadridRelationshipAssimilation` (`W5-ISD-MD-01`) recibe el encuadramiento
acreditado y publica el grupo efectivo:

| Entrada | Precepto |
| :--- | :--- |
| `registered_de_fact_union_with_donor` | art. 26.1: requisitos de la Ley 11/2001 e inscripción registral |
| `minor_under_guardianship_or_foster_care` | art. 26.2: tutela o acogimiento familiar |
| `donee_completed_age` | art. 20.2.a) ISD: grupo I por debajo de 21 años, grupo II desde 21 |
| `relationship_group` | art. 20.2.a) ISD: el encuadramiento previo, hecho del llamador |

Tres precisiones:

1. **La asimilación es al colectivo, no a un grupo concreto.** El art. 26.1 asimila a «cónyuges»,
   que el art. 20.2.a) sitúa sin discusión en el grupo II. El art. 26.2 asimila a «descendientes y
   adoptados», colectivo que el art. 20.2.a) parte en dos por la edad: grupo I si son menores de
   veintiún años y grupo II desde ahí. Por eso el *scope* necesita `donee_completed_age` y no puede
   devolver un grupo fijo (D-4).
2. **No se declara ninguna enumeración nueva.** `IsdRelationshipGroup` se importa de
   `Isd_state_tariff_and_tax` (W5-ISD-05) con `> Using`: los cuatro grupos son los del art. 20.2.a)
   del ISD, a los que remiten literalmente los arts. 22, 22 bis, 24 y 25 del texto madrileño
   (ADR 012 §8 y `AGENTS.md` §1.3).
3. **El art. 26.1 aparece con la numeración duplicada** en el texto consolidado (el encabezado «1.
   Uniones de hecho y menores acogidos y tutelados» precede a un nuevo «1.»). Se transcribe tal cual:
   el Planner no enmienda el BOE (`AGENTS.md` §1.1).

**Efecto sobre el resto de la capa.** Los módulos de reducciones, tarifa y bonificaciones consumen
`IsdMadridRelationshipAssimilation.effective_relationship_group`, no el grupo en bruto, porque el
art. 26 se aplica «a efectos de la aplicación de lo dispuesto en este capítulo». Es una dependencia
de contrato (`consumes` con `from`), no un `> Using`, para respetar la prohibición de importar módulos
de la misma tanda.

### 3. Arts. 22.Tres y 22.Cuatro: el 99 % *inter vivos* y la incompatibilidad con el 20.6 estatal

**Texto fijado, byte a byte.**

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:989` — «En el supuesto de adquisición inter vivos de
> una empresa individual o negocio profesional se aplicará en la base imponible una reducción del 99 %
> del valor neto de los citados bienes y derechos, siempre que se cumplan los siguientes requisitos:»

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1007` — «Esta reducción es incompatible con la
> contemplada en el artículo 20.6 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones
> y Donaciones. La opción por la reducción propia prevista en este apartado deberá efectuarse dentro
> del plazo de presentación de la autoliquidación correspondiente a la donación.»

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1033` — «El importe de la reducción solo alcanzará al
> valor de las participaciones, en la parte que corresponda a la proporción existente entre los
> activos necesarios para el ejercicio de la actividad empresarial o profesional, minorados en el
> importe de las deudas derivadas de la misma, y el valor del patrimonio neto de la entidad,
> aplicándose estas mismas reglas en la valoración de las participaciones de entidades participadas
> para determinar el valor de las de su entidad tenedora.»

**Decisiones.**

1. **Son reducciones propias, no mejoras.** El texto las titula «reducción propia» y el art. 48.1.a)
   de la Ley 22/2009 obliga a la Comunidad a especificar si la reducción «es propia o consiste en una
   mejora de la del Estado». Se modelan como `RegionalOwn`: se aplican después de las estatales y no
   sustituyen a ninguna.
2. **La incompatibilidad se resuelve por opción, no por suma.** El art. 20.6 del ISD (95 %) y el
   99 % madrileño recaen sobre la misma naturaleza de bien y son incompatibles. El llamador entrega
   `taxpayer_opted_for_regional_reduction`; si es `false`, la reducción madrileña es `$0` y la estatal
   se aplica por su cuenta en `IsdFamilyBusinessDonationReduction` (W5-ISD-04). Es la misma lectura
   que el ADR 012 §6 fijó para las reducciones incompatibles de Galicia: los *scope* no eligen.
3. **El valor neto es un dato del llamador.** El art. 22.Tres.3 remite al art. 11 de la Ley 19/1991,
   que no está fijada en `sources/`; y el art. 22.Cuatro.3 exige la proporción entre activos afectos
   —minorados en deudas— y patrimonio neto de la entidad, más la extensión del párrafo segundo a la
   tesorería y a los activos representativos de fondos propios. Ambas magnitudes llegan ya calculadas
   (`business_net_value`, `shares_value_affected_to_business_activity`), y el módulo aplica el 99 %
   sobre un único importe (D-5).
4. **Los umbrales cuantitativos son hechos.** El «más del 50 por 100» de las letras b) y c), el 5 % y
   el 20 % de participación y las antigüedades de diez y cuatro años se acreditan con el IRPF, el
   contrato y la escritura; el *scope* los recibe como booleanos y no los recalcula (D-7). El texto
   admite expresamente el período del año en curso o el año natural anterior, y la elección es del
   llamador.
5. **El 22.Cinco no se modela.** Fija el deber de declarar el incumplimiento de la permanencia y de
   pagar intereses de demora: no es un importe del tributo.

### 4. Art. 22 bis: la reducción del 100 % en metálico

**Texto fijado, byte a byte.**

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1045` — «En las donaciones en metálico que cumplan
> los requisitos establecidos en el presente apartado y en los dos siguientes, en las que el donatario
> esté incluido en los grupos I o II de parentesco de los previstos en el artículo 20.2.a) de la Ley
> 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, o sea un colateral de
> segundo grado por consanguinidad del donante, se podrá aplicar una reducción del 100 por cien de la
> donación recibida, con el límite máximo de 250.000 euros.»

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1047` — «A efectos de la aplicación del límite
> indicado en el párrafo anterior, se computarán todas las donaciones efectuadas por el mismo donante
> al mismo donatario en los tres años anteriores al momento del devengo, siempre que se destinen a los
> fines indicados en el apartado 2, de forma que no podrá superarse el límite de reducción establecido
> por el conjunto de todas las donaciones computables.»

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1061` — «Será requisito necesario para la aplicación
> de esta reducción que la donación se formalice en documento público cuando su base imponible sea
> superior a 10.000 euros o su contravalor en moneda extranjera. A estos efectos, se computarán todas
> las donaciones efectuadas por el mismo donante al mismo donatario en los tres años anteriores al
> momento del devengo.»

**Decisiones.**

1. **La reducción es el mínimo entre la donación y el hueco del límite.** El texto dice «el 100 por
   cien de la donación recibida, con el límite máximo de 250.000 euros» y hace el límite acumulado
   sobre las donaciones de los tres años anteriores: `min(donation_amount, max($0, $250.000 −
   previous_reductions_to_same_donee_amount))`. No hay producto sobre `money`: el 100 % no se aplica
   como multiplicación, porque la magnitud reducible es la propia donación.
2. **El grupo no basta: hay un grado que no está en el grupo.** El donatario «colateral de segundo
   grado por consanguinidad» es un hermano, que el art. 20.2.a) encuadra en el grupo III. El precepto
   lo admite por el grado y no por el grupo, de modo que entra como hecho aparte
   (`donee_is_second_degree_collateral_by_consanguinity`) y el *scope* no deduce una equivalencia que
   el texto no hace (D-3).
3. **El destino y la formalización son hechos.** Los tres fines del apartado 2 —vivienda habitual del
   art. 22 bis.Dos.a), con la definición de la disposición adicional vigésima tercera de la Ley
   35/2006; acciones y participaciones del art. 15 del propio texto refundido; bienes, servicios y
   derechos afectos a la actividad— se acreditan, y el plazo de un año también. El umbral de 10.000
   euros del apartado 3 se computa «todas las donaciones» de los tres años anteriores, y esa lectura
   literal la aplica el llamador (D-6).
4. **El apartado 4 no se modela.** La autoliquidación complementaria sin la reducción y los intereses
   de demora son deberes y recargos, no importes del tributo.

### 5. Art. 23: la tarifa madrileña no es la estatal

**Texto fijado, byte a byte.**

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1081` — «La tarifa prevista en el artículo 21.1 de la
> Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, será la siguiente:»

| Base liquidable (hasta euros) | Cuota íntegra (euros) | Resto base liquidable (hasta euros) | Tipo aplicable (porcentaje) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 8.313,20 | 7,65 |
| 8.313,20 | 635,96 | 7.688,15 | 8,50 |
| 16.001,35 | 1.289,45 | 8.000,66 | 9,35 |
| 24.002,01 | 2.037,51 | 8.000,69 | 10,20 |
| 32.002,70 | 2.853,58 | 8.000,66 | 11,05 |
| 40.003,36 | 3.737,66 | 8.000,68 | 11,90 |
| 48.004,04 | 4.689,74 | 8.000,67 | 12,75 |
| 56.004,71 | 5.709,82 | 8.000,68 | 13,60 |
| 64.005,39 | 6.797,92 | 8.000,66 | 14,45 |
| 72.006,05 | 7.954,01 | 8.000,68 | 15,30 |
| 80.006,73 | 9.178,12 | 39.940,85 | 16,15 |
| 119.947,58 | 15.628,56 | 39.940,87 | 18,70 |
| 159.888,45 | 23.097,51 | 79.881,71 | 21,25 |
| 239.770,16 | 40.072,37 | 159.638,43 | 25,50 |
| 399.408,59 | 80.780,17 | 399.408,61 | 29,75 |
| 798.817,20 | 199.604,23 | En adelante | 34,00 |

**Decisiones.**

1. **Se transcribe en el módulo madrileño y no se importa de ninguna otra capa.** La escala del
   art. 21.2 de la Ley 29/1987 arranca en 7.993,46 euros y la de la letra c) del art. 9 gallego la
   reproduce; la madrileña arranca en 8.313,20 y acaba en 798.817,20 con un último tramo del 34 %.
   Son tres tablas distintas y el valor de las fronteras cambia el resultado.
2. **La escala se declara como `list of Fiscal_math.ScaleBracket`** y se aplica con
   `Fiscal_math.ProgressiveScale`; no se declara ningún tipo de escala propio y el límite de cada
   tramo pertenece al tramo inferior (ADR 003 §1.2).
3. **La columna «Cuota íntegra» no se guarda y no se corrige.** Es redundante, y además no cierra al
   céntimo en siete de las dieciséis filas: aplicando el tipo al tramo anterior, las cuotas de
   40.003,36, 56.004,71, 64.005,39, 72.006,05, 80.006,73, 119.947,58 y 159.888,45 euros difieren en
   ±0,01 de la publicada (positivo en el tramo 5, negativo en el 7, positivo en el 8, negativo en el
   9, positivo en el 10, negativo en el 11 y positivo en el 12). No es un error de transcripción del
   Planner: es la tabla publicada. Se transcribe bases, amplitudes y tipos; el Oracle debe probar las
   fronteras con las cifras publicadas, y el Auditor no debe «arreglar» la tabla (`AGENTS.md` §1.1,
   D-1). Es el mismo fenómeno que el céntimo del art. 9.c) gallego (ADR 012 §9).
4. **La tarifa se aplica a la base liquidable**, que es la salida de `IsdDonationTaxableBaseReductions`
   (W5-ISD-04): las reducciones estatales y las madrileñas ya están descontadas.

### 6. Art. 24: coeficientes con tramos propios

**Texto fijado, byte a byte.**

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1105` — «La cuota tributaria prevista en el artículo
> 22.1 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se obtendrá
> aplicando a la cuota íntegra el coeficiente multiplicador en función de la cuantía del patrimonio
> preexistente y de los grupos de parentesco siguientes:»

| Patrimonio preexistente en euros | Grupos I y II | Grupo III | Grupo IV |
| --- | --- | --- | --- |
| De 0 a 403.000 | 1,00 | 1,5882 | 2,00 |
| De más de 403.000 a 2.008.000 | 1,05 | 1,6676 | 2,1 |
| De más de 2.008.000 a 4.021.000 | 1,10 | 1,7471 | 2,2 |
| De más de 4.021.000 | 1,20 | 1,9059 | 2,4 |

**Decisiones.**

1. **La tabla se modela en Madrid y no se importa del módulo estatal.** Los doce coeficientes son los
   mismos que los del art. 22.2 de la Ley 29/1987, pero los tres tramos de patrimonio preexistente no:
   la tabla madrileña publica 403.000, 2.008.000 y 4.021.000 euros redondos frente a 402.678,11,
   2.007.380,43 y 4.020.770,98. Un patrimonio de 402.800 euros paga 1,05 en Madrid y 1,0000 con la
   tabla estatal: la frontera cambia el resultado y por eso la tabla es dato del módulo madrileño.
2. **La regla del exceso del art. 24.2 se modela entera**, porque es aritmética pura:

   ```
   excess_reduction = max($0;
       (cuota × coeficiente − cuota × coeficiente inferior)
       − (patrimonio preexistente − máximo del tramo del coeficiente inferior))
   ```

   En el primer tramo no hay coeficiente inferior: `lower_band_maximum` es `optional of money` y la
   reducción es `$0`. El Coder no debe inventar una rama para ese caso.
3. **Los dos productos son independientes.** `tax_with_multiplier` y `tax_with_lower_coefficient` son
   dos productos de la misma cuota íntegra por coeficientes distintos; la reducción compara su
   diferencia y no se encadena ningún producto sobre `money` (ADR 003 §3.d).
4. **El patrimonio preexistente es un dato del llamador**: el art. 22.3 del ISD remite a las reglas del
   Impuesto sobre el Patrimonio y el módulo no lo reconstruye.
5. **Los apartados 3 y 4 no se modelan**: el coeficiente de los seguros sobre la vida y el de las
   sucesiones sin causahabientes conocidos no son de donaciones.

### 7. Art. 25.2: bonificaciones de la cuota *inter vivos* y el cierre de la donación

**Texto fijado, byte a byte.**

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1136` — «a) Los sujetos pasivos que realicen
> adquisiciones lucrativas inter vivos procedentes de personas físicas cuya base imponible no supere
> los 1.000 euros aplicarán una bonificación del 100 por cien de la cuota tributaria derivada de las
> mismas.»

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1142` — «b) En las adquisiciones inter vivos, los
> sujetos pasivos incluidos en los grupos I y II de parentesco de los previstos en el artículo 20.2.a)
> de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, aplicarán una
> bonificación del 99 por ciento en la cuota tributaria derivada de las mismas.»

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1144` — «Los sujetos pasivos incluidos en el grupo
> III de los previstos en el artículo 20.2.a) indicado en el párrafo anterior aplicarán una
> bonificación del 50 por ciento en la cuota tributaria derivada de las mismas adquisiciones a que se
> refiere el párrafo anterior.»

> `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1146` — «Las bonificaciones a que se refiere este
> apartado 2.b) del presente artículo serán aplicables, exclusivamente, sobre la parte de la cuota que
> proporcionalmente corresponda a los bienes y derechos declarados por el sujeto pasivo,
> considerándose como tales a los que se encuentren incluidos de forma completa en una autoliquidación
> o declaración presentada dentro del plazo voluntario o fuera de este sin que se haya efectuado un
> requerimiento previo de la Administración tributaria. Cuando el negocio jurídico gratuito e inter
> vivos sea en metálico o en cualquiera de los bienes o derechos contemplados en el artículo 12 de la
> Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, la bonificación solo resultará
> aplicable cuando el origen de los fondos donados esté debidamente justificado, siempre que, además,
> se haya manifestado en el propio documento en que se formalice la transmisión el origen de dichos
> fondos.»

**Decisiones.**

1. **La bonificación va después de la cuota estatal.** El art. 48 de la Ley 22/2009 ordena que «Estas
   deducciones y bonificaciones autonómicas se aplicarán con posterioridad a las reguladas por la
   normativa del Estado» y que sean «en todo caso, compatibles» con las estatales. Madrid no regula
   deducciones de la cuota del art. 23 del ISD: su ventaja es la bonificación del art. 25.2, que se
   aplica sobre la cuota tributaria del art. 24 (y no sobre la cuota íntegra).
2. **El tipo depende del grupo: 99 % para los grupos I y II, 50 % para el III y nada para el IV.** El
   art. 25.2.b) no menciona al grupo IV: no hay bonificación *inter vivos* para los extraños y los
   colaterales de cuarto grado.
3. **Cuando la base imponible no supera 1.000 euros prevalece el 100 % de la letra a).** Las dos
   letras pueden concurrir y el texto no dice cuál se aplica (D-2). El Planner congela la lectura que
   no excede la cuota y no encadena productos: la letra a) bonifica el 100 % de la cuota de cualquier
   contribuyente con base imponible menor o igual a 1.000 euros; la letra b) entra por encima de ese
   umbral, con un único porcentaje. Alternativas descartadas: aplicar 2.b) y luego 2.a) sobre el resto
   (dos productos encadenados sobre `money`, ADR 003 §3.d) y aplicar la mayor de las dos (una regla de
   máximo que el texto no contiene).
4. **«cuya base imponible» es la de la adquisición, no la del donante.** La letra a) dice
   «adquisiciones lucrativas inter vivos procedentes de personas físicas cuya base imponible no supere
   los 1.000 euros»: el único sujeto del precepto con base imponible es la adquisición (el donante es
   «persona física», que excluye a las jurídicas), y el mismo criterio de base imponible gobierna el
   umbral de 10.000 euros del documento público en la letra b). Alternativa descartada: leerlo como la
   base del IRPF del donante, que el precepto no nombra y que exigiría un período de cómputo que no
   fija.
5. **La proporción declarada se arrastra en `decimal`.** El párrafo segundo limita la bonificación a
   «la parte de la cuota que proporcionalmente corresponda a los bienes y derechos declarados»: el
   factor `tipo × proporción` se multiplica en `decimal` y se aplica una sola vez sobre la cuota,
   redondeando al céntimo una única vez.
6. **Las condiciones formales son hechos del llamador**: el negocio en metálico o en bienes del
   art. 12 de la Ley 19/1991, la justificación y manifestación del origen de los fondos, el umbral de
   10.000 euros para el documento público y la elevación a público posterior al período voluntario,
   que excluye la bonificación.
7. **El art. 25.2.a), párrafo tercero, se publica como salida y no condiciona la cuota**: quien aplica
   esa bonificación no está obligado a presentar autoliquidación, salvo que los bienes deban
   inscribirse en un registro público. Es un trámite, no un supuesto del tributo.
8. **`IsdMadridDonationTaxLiability` es el punto único de salida** de la capa de Madrid, como
   `GaliciaIsdDonationTaxLiability` en la gallega: recibe la cuota tributaria del art. 24 y publica la
   cuota después de la bonificación, sin recalcular base ni tarifa.

### 8. Encadenamiento con la capa estatal y con Galicia

La capa madrileña consume los mismos *scope* estatales que la gallega y en el mismo orden:

| Necesidad de Madrid | Scope estatal | Ticket |
| :--- | :--- | :--- |
| Importe de la donación en metálico (base imponible) | `IsdDonationTaxableBase.taxable_base` | W5-ISD-03 |
| Base liquidable para la tarifa del art. 23 | `IsdDonationTaxableBaseReductions.taxable_base` | W5-ISD-04 |
| Grupos de parentesco del art. 20.2.a) | `IsdMultiplierCoefficient.relationship_group` y `IsdRelationshipGroup` | W5-ISD-05 |
| Reducción estatal del 20.6 con la que el 99 % es incompatible | `IsdFamilyBusinessDonationReduction.family_business_reduction` | W5-ISD-04 |

Las reducciones madrileñas se publican como importe (`money`) y booleano de aplicabilidad, igual que
las gallegas, y el integrador las convierte en `IsdDonationReduction` con `reduction_origin:
RegionalOwn`. La composición de la lista es del llamador y no de un *scope* (ADR 012 §6).

**Donde Madrid y Galicia divergen**, y no se debe unificar:

| Concepto | Galicia | Madrid |
| :--- | :--- | :--- |
| Escala aplicable | art. 9.b) (5 %, 7 % y 9 % con escritura pública) y art. 9.c) (la estatal transcrita) | art. 23: escala propia de dieciséis tramos |
| Tramos de patrimonio preexistente | los estatales | 403.000 / 2.008.000 / 4.021.000 euros |
| Bonificación de la cuota | ninguna en la donación | 99 % (grupos I y II), 50 % (grupo III), 100 % si la base no supera 1.000 euros |
| Reducción en metálico con destino tasado | no existe | art. 22 bis, 100 % con límite de 250.000 euros |

### 9. Ubicación de los módulos

Los cinco módulos van a `src/ccaa/2026/madrid/<snake>.catala_en.md` y sus tests a
`src/ccaa/tests/`, en paralelo a la capa de Galicia del fragmento estatal
(`src/ccaa/2026/galicia/galicia_isd_*.catala_en.md`), que es la misma solución que `AGENTS.md` §5.1
fija para los fragmentos del Planner y la que corresponde al target `ccaa_2026` de `clerk.toml`. Los
ámbitos `Isd_*` de `src/isd/` quedan reservados a la capa estatal (`W5-ISD-01` a `W5-ISD-05`): poner
un módulo autonómico allí rompería el paralelismo con Galicia y el cableado de la tanda.

### 10. Fuentes que faltan: qué entra como hecho del llamador

Ni la Ley 19/1991 (arts. 4.Ocho, 11 y 12: exención de la empresa familiar, valor neto de los bienes
afectos y bienes cuya donación exige justificar el origen de los fondos), ni la Ley 11/2001 de uniones
de hecho de la Comunidad de Madrid, ni la Ley 35/2006 en su disposición adicional vigésima tercera
(definición de vivienda habitual) están fijadas en `sources/`. Ninguna se reproduce ni se parafrasea:
cada una entra como hecho acreditado o importe del llamador con su cita en el `note` del `consumes`
correspondiente (ADR 003 §4.2).

**Deuda de fuentes de la oleada**, para el Integrador: la Ley 19/1991 es la única que puede cambiar un
importe, porque el valor neto del art. 11 y la proporción del art. 4.Ocho condicionan el 99 % de las
reducciones del art. 22.Tres y 22.Cuatro.

### 11. Redondeo y aritmética

Se aplica el ADR 003 sin excepciones nuevas:

1. **Un solo redondeo por magnitud legal.** El 99 % de los arts. 22.Tres y 22.Cuatro y el 100 % del
   art. 22 bis se aplican con un único producto o con un mínimo de importes; la bonificación del
   art. 25.2 multiplica en `decimal` el tipo por la proporción y aplica el resultado una sola vez
   sobre la cuota. Ninguna magnitud del fragmento encadena dos productos o divisiones sobre `money`.
2. **Comparaciones en `money`.** Los umbrales en euros (250.000 y 10.000 del art. 22 bis, 1.000 y
   10.000 del art. 25.2, 8.313,20 a 798.817,20 del art. 23 y 403.000 / 2.008.000 / 4.021.000 del
   art. 24) son importes y se comparan sin conversión.
3. **Suelo en `$0` solo donde el texto lo sostiene.** La reducción en metálico tiene un suelo en el
   hueco del límite acumulado y la reducción del exceso del art. 24.2 en `$0`; la base imponible y el
   valor neto de los bienes donados no se acotan, porque el texto no prohíbe que resulten negativos
   (ADR 003 §4.1 y ADR 012 §5).
4. **Sin regla AEAT inventada.** El ISD madrileño fijado no contiene ninguna regla de redondeo de
   cuotas: no se modela ninguna.
5. **Céntimos del art. 23.** Las diferencias de ±0,01 de la columna «Cuota íntegra» no se propagan:
   la cuota la produce `Fiscal_math.ProgressiveScale` a partir de bases, amplitudes y tipos (§5.3).

### 12. Autoliquidación, gestión y comprobación

Fuera del alcance mínimo: el art. 25.2.a), párrafo tercero, sobre la dispensa de autoliquidación se
publica como salida informativa; el art. 48 del texto madrileño (obligaciones formales de los
Notarios) y el art. 30 del ISD (acumulación de donaciones) no se modelan, y el histórico de donaciones
entra como importe del llamador.

### 13. Cómo se comprobó que la `catala-metadata` tipa

Los cinco bloques se pegaron en ficheros temporales **fuera del repo**, con el `> Module` y el
`> Using` de su ticket, y se tiparon con Catala 1.3.2
(`LD_LIBRARY_PATH= nix develop --command catala typecheck -I src/core -I <directorio de apoyo>`). El
directorio de apoyo declara el único tipo que la capa de Madrid toma de un módulo estatal que aún no
existe en `src/`: `Isd_state_tariff_and_tax.IsdRelationshipGroup`, con sus cuatro constructores. La
enumeración no se duplica en la capa de Madrid (§2 y §8); el módulo de apoyo existe solo para la
prueba.

- `W5-ISD-MD-01`, `W5-ISD-MD-02` y `W5-ISD-MD-03` tipan **tal cual**, con código de salida 0.
- `W5-ISD-MD-04` y `W5-ISD-MD-05` se tiparon con las dos líneas de sub-scope
  (`scale_scope scope Fiscal_math.ProgressiveScale` y
  `bonification_scope scope IsdMadridInterVivosBonification`) comentadas, como hacen los esqueletos
  de la Oleada 2. El motivo es de Catala y no de la spec: las entradas obligatorias de un sub-scope se
  definen en el código del Coder (`definition scale_scope.scale_brackets equals …`), de modo que sin
  comentarlas el typecheck de un esqueleto falla con «This subscope variable is a mandatory input but
  no definition was provided». El Coder debe restaurar las dos líneas al pegar la metadata.
- Los cinco devuelven además los avisos de «variable declarada y no definida» propios de un
  esqueleto, que desaparecen cuando el Coder escribe las definiciones.

## Consecuencias

- **Tickets y tandas.** Cinco tickets de la capa de Madrid: `W5-ISD-MD-01` (art. 26),
  `W5-ISD-MD-02` (art. 22 bis), `W5-ISD-MD-03` (art. 22.Tres y Cuatro), `W5-ISD-MD-04` (arts. 23 y 24)
  y `W5-ISD-MD-05` (art. 25.2 y cierre). La tanda `W5-C` es paralela y de archivos disjuntos (los
  cuatro primeros) y va después del merge de `W5-A`; la tanda `W5-D` (el cierre) va después de `W5-C`.
- **Lo que el Coder no puede hacer.** No puede declarar tipos de escala propios, ni duplicar
  `IsdRelationshipGroup`, ni sumar el 99 % madrileño al 95 % estatal, ni encadenar dos productos sobre
  `money` en la bonificación, ni corregir las cuotas del art. 23, ni acotar a `$0` el valor neto de los
  bienes donados.
- **Lo que el Oracle debe probar como mínimo.** Las quince fronteras internas de la escala del art. 23
  y las tres de la tabla de coeficientes en `u−0,01`, `u` y `u+0,01`; los tres tramos de patrimonio
  preexistente frente a los estatales (402.800 euros es 1,05 en Madrid y 1,0000 en el Estado); el
  límite de 250.000 euros del art. 22 bis con y sin donaciones previas; el umbral de 10.000 euros del
  documento público; el de 1.000 euros de la bonificación del art. 25.2.a); la reducción del exceso del
  art. 24.2 con y sin coeficiente inferior; el grupo IV sin bonificación; y las cuatro combinaciones
  de asimilación del art. 26 (unión de hecho, menor en acogimiento menor de 21 años, menor de 21 o más
  y parentesco sin asimilación).
- **Dudas abiertas.** Ninguna que impida implementar: las siete registradas en
  `docs/wave5_backlog/isd_donaciones_madrid.json` (`D-1` a `D-7`) están resueltas en este ADR y citadas
  en los cierres `planner` de cada ticket, sin `needs_adr: true` ni severidad `alta`. Las que un
  auditor debe volver a mirar son el céntimo del art. 23 (`D-1`), la precedencia de las dos
  bonificaciones (`D-2`) y la deuda de fuentes del §10.
