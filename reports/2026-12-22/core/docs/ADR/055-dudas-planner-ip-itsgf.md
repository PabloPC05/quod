# ADR-055: dudas del Planner de la Oleada 5A — base del límite del 60 %, orden IP/ITSGF y umbral de los objetos de arte

- **Fecha:** 2026-12-18
- **Estado:** Aceptado (Pablo ratifica las tres recomendaciones del Planner recogidas en
  `docs/ADR/draft-W5-IP-dudas-planner.md`; este ADR las cierra y **no** toca el resto de dudas del
  fragmento, A-4 a A-12, que siguen abiertas con el mismo texto en §5)
- **Ámbito:** LIP 19/1991, arts. 4.3 y 31.1; Ley 38/2022, art. 3, apartados Doce y Quince; Ley 16/1985,
  art. 26.4; LIRPF 35/2006, arts. 50.1 a 50.4. Tickets afectados: `W5-IP-03`, `W5-IP-19`, `W5-IP-24` y
  `W5-IP-25`. No cambia ningún contrato congelado: fija la **lectura** de los que ya están declarados.
- **Fuentes:** `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (LIP, commit `979d7f1989…`, SHA-256
  `b5eace46e20d6727…`), `sources/ip_19_1991/2026/BOE-A-2022-22684.md` (Ley 38/2022, commit
  `61d019bd36…`, SHA-256 `c490cf145452d0d7…`), `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`
  (LIRPF, commit `688dc20666…`, SHA-256 `37c43499c50d45cb…`) y, **fijada en este ADR**,
  `sources/ip_19_1991/2026/BOE-A-1985-12534.md` (Ley 16/1985, commit `7edb24699e599860979ffcf80ee55cc45c8553c6`,
  SHA-256 `8776b47a50b22bfe9c3d8aecea9138bcd0084a13050a5821ef1acabe4fa0b082`, 302 112 bytes; entrada
  `LEY_16_1985_PATRIMONIO_HISTORICO` de `sources/MANIFEST.json`). ADR 003 §3 y §4, ADR 001 §2.
- **Número:** el 055 está libre en `main` (último ADR, 037) y en `auto/staging` (último, 054); los
  huecos 040, 041, 045, 047 y 051 ya habían colisionado entre ramas, así que se reserva el siguiente
  correlativo por encima del máximo de las dos.

## 1. Contexto

La Oleada 5A formaliza por primera vez el Impuesto sobre el Patrimonio (Ley 19/1991) y el Impuesto
Temporal de Solidaridad de las Grandes Fortunas (art. 3 de la Ley 38/2022) en un mismo fragmento,
`docs/wave5_backlog/ip_itsgf.json`, con 25 tickets `W5-IP-01` a `W5-IP-25`. El objetivo declarado en
`docs/PLAN.md` incluye el **escudo fiscal**: el límite conjunto IRPF + IP del 60 por 100 del art. 31
LIP, que la Oleada 7 necesita para no recomendar una bajada de IRPF que infle el patrimonio.

El Planner levantó doce dudas. Tres cambiaban una cifra y por eso quedaron marcadas `needs_adr: true`:
A-1 (base de comparación del 60 por 100), A-2 (orden de los dos límites y cuota del IP que resta el
ITSGF) y A-3 (cuantía del art. 4.3 LIP para los objetos de arte). Este ADR las cierra.

La errata de identificación de la norma que el Planner documentó al fijar `sources/` —el art. 3 de la
Ley 38/2022 es `BOE-A-2022-22684` y no `BOE-A-2022-22685`, que es el Real Decreto-ley 20/2022— queda
ratificada aquí: no requiere decisión, pero se deja constancia para que no se propague.

## 2. Decisión A-1 — el 60 por 100 compara con las bases **liquidables**

**Texto (art. 31.1 LIP):** «La cuota íntegra de este Impuesto conjuntamente con las cuotas del Impuesto
sobre la Renta de las Personas Físicas, no podrá exceder […] del 60 por 100 de la suma de las bases
imponibles de este último».

**Decisión.** La base de comparación son las **bases liquidables** general y del ahorro del IRPF
(arts. 50.1 y 50.4 LIRPF), que es el criterio de la AEAT en la liquidación del Impuesto sobre el
Patrimonio (modelo 714), y no las bases imponibles de los arts. 50.2 y 50.3.

**Razonamiento.**

1. El art. 31 LIP se redactó sobre el IRPF de 1991, donde «base imponible» era ya la magnitud posterior
   a las reducciones; la Ley 35/2006 renombró esa magnitud como «base liquidable» y reservó «base
   imponible» para la anterior a los arts. 51 a 55. La remisión del art. 31 es a la magnitud, no al
   rótulo.
2. Leerla al pie de la letra con la nomenclatura de 2006 compararía con una base **mayor** que la real,
   el 60 por 100 saldría más alto y el escudo casi nunca mordería: el límite dejaría de proteger la
   progresividad, que es su única función.
3. El modelo 714 hace la comparación con las magnitudes posteriores a las reducciones.

**Lo que no cambia.** Los contratos ya estaban declarados con esta lectura y no se recongelan:

| Consumo | Productor | Magnitud |
| :--- | :--- | :--- |
| `IpIrpfJointLimit.irpf_general_taxable_base` (`W5-IP-19`) | `W1-14 TaxableBases.general_taxable_base` | base liquidable general (art. 50.1 LIRPF) |
| `IpIrpfJointLimit.irpf_savings_taxable_base` (`W5-IP-19`) | `W1-14 TaxableBases.savings_taxable_base` | base liquidable del ahorro (art. 50.4 LIRPF) |
| `ItsgfJointLimit.irpf_general_taxable_base` / `irpf_savings_taxable_base` (`W5-IP-24`) | `W1-14 TaxableBases` | las mismas dos magnitudes |

En este árbol `TaxableBases.*_taxable_base` nombra la base **liquidable** y `*_tax_base` la imponible;
es la misma convención con la que la cola de la Oleada 2 corrigió los `consumes` de Illes Balears
(`696aedd5`). El nombre del `input` se queda como está y este ADR fija su semántica.

**Cautela declarada.** La cita administrativa (modelo 714) **no está fijada en `sources/`**: el modelo
no es una norma consolidada del BOE. Si más adelante se fija una consulta de la DGT o el propio modelo,
se anota en este ADR y el criterio pasa a ser verificable en el árbol; mientras tanto, la decisión es la
práctica administrativa y así se dice en el módulo.

## 3. Decisión A-2 — primero el IP (art. 31 LIP), después el ITSGF (art. 3.Doce y 3.Quince)

**Textos.** Art. 31.1.c) LIP: la cuota del IP «se reducirá […] hasta alcanzar el límite indicado, sin
que la reducción pueda exceder del 80 por 100». Art. 3.Doce.1 L38/2022: la cuota del ITSGF junto con
las del IRPF y del IP no puede exceder el 60 por 100 de las bases del IRPF y, si los tres impuestos
superan el límite, «se reducirá la cuota de este impuesto hasta alcanzar el límite indicado, sin que la
reducción pueda exceder del 80 por 100». Art. 3.Quince: «De la cuota resultante de la aplicación de los
apartados anteriores el sujeto pasivo podrá deducir la cuota del Impuesto sobre el Patrimonio del
ejercicio efectivamente satisfecha».

**Decisión.** El orden es **IP primero, ITSGF después**:

1. El art. 31 LIP reduce la cuota del IP, con su propio tope del 80 por 100.
2. El límite del ITSGF se calcula sumando la cuota del IP **ya reducida** por el art. 31, y su reducción
   tiene a su vez el tope del 80 por 100 sobre su propia cuota.
3. El art. 3.Quince resta la misma cuota del IP efectivamente satisfecha, es decir, la posterior a la
   reducción del art. 31 y a las deducciones o bonificaciones autonómicas que el llamador declare.

Se rechaza el orden inverso (ITSGF primero) porque dejaría al IP sin reducción cuando el ITSGF ya
hubiera consumido el margen y porque vacía de contenido el carácter «complementario» del art. 3.Uno.
También se rechaza publicar los dos límites sin componerlos, que es lo que hacía el fragmento antes de
este ADR y lo que impedía que el término «IP/ITSGF» del motor de carga total de la Oleada 7 fuese
determinista.

**Lo que no cambia.** El encadenado ya está en los `consumes` y no se recongela:

- `W5-IP-24 ItsgfJointLimit.ip_gross_tax ← W5-IP-19 IpIrpfJointLimit.net_gross_tax`: entra la cuota del
  IP **ya reducida** por el art. 31, no la íntegra.
- `W5-IP-25 ItsgfTaxDue.ip_tax_actually_paid` es la cuota «efectivamente satisfecha» del art. 3.Quince,
  con la misma reducción aplicada y con las deducciones y bonificaciones autonómicas ya declaradas por
  el llamador. Hoy esa capa autonómica no existe (duda A-10) y el importe llega como hecho.

**Efecto.** `W5-IP-19`, `W5-IP-24` y `W5-IP-25` quedan desbloqueados para `coder`, `oracle` y `auditor`;
el límite conjunto ya tiene una única composición posible y el escudo de la Oleada 7 se puede calcular.

## 4. Decisión A-3 — la Ley 16/1985 se fija, pero **no contiene la cuantía**: el umbral es una entrada explícita

**Texto (art. 4.3 LIP):** «Los objetos de arte y antigüedades cuyo valor sea inferior a las cantidades
que se establezcan a efectos de lo previsto en el artículo 26.4 de la Ley 16/1985, de 25 de junio, del
Patrimonio Histórico Español».

**Lo comprobado.** La norma está disponible en `legalize-es` y queda fijada en este ADR como
`sources/ip_19_1991/2026/BOE-A-1985-12534.md` (commit `7edb2469…`, SHA-256 `8776b47a…`). Su art. 26.4
dice, literalmente:

> «Los propietarios o poseedores de los bienes muebles que reúnan el valor y características que se
> señalen **reglamentariamente** quedan obligados a comunicar a la Administración competente la
> existencia de estos objetos, antes de proceder a su venta o transmisión a terceros.»

Es decir: **el art. 26.4 no fija ninguna cantidad**. Remite el valor a la vía reglamentaria, y ese
desarrollo reglamentario no está en `sources/`. Fijar la ley era necesario para poder afirmarlo con el
texto delante, pero no produce la cifra: inventarla sería el peor resultado posible, porque una cuantía
equivocada se propaga a la exención del art. 4.3 y de ahí a toda la base del IP.

**Decisión.** El umbral **no** se congela como constante. El fragmento conserva el hecho ya calificado
como entrada explícita y documentada de `W5-IP-03 Ip_exempt_assets`:

- `art_objects_value` (`money`) — valor de mercado de los objetos de arte y antigüedades del art. 19.
- `art_objects_below_ley_16_1985_26_4_threshold` (`boolean`) — el llamador declara si ese valor queda
  por debajo de la cantidad del art. 26.4 LPE.

El nombre del `input` cita el precepto a propósito: deja escrito de dónde sale la remisión y que la
cuantía **no la pone la LIP**. La nota del contrato y la duda A-3 de `docs/wave5_backlog/ip_itsgf.json`
lo dicen igual.

**Cierre del hueco.** Cuando se localice y fije en `sources/` el reglamento que desarrolla el art. 26.4,
un ticket posterior sustituye el booleano por la comparación con la cifra y recongela la `catala-metadata`
de `W5-IP-03`. Mientras tanto, el Oracle prueba las dos ramas del booleano (por debajo y por encima) y
no necesita la cifra; el Auditor no puede declarar `validado_aeat` la exención con el umbral sin fijar,
y así queda registrado.

## 5. Dudas que siguen abiertas (A-4 a A-12)

Se conservan aquí, con el texto del Planner, porque el borrador se retira al promover este ADR. Ninguna
bloquea la codificación de la oleada; A-10 impide el `validado_aeat` de todo el fragmento.

- **A-4 · Cómputo del activo en la exención de participaciones (media).** El art. 4.8.Dos.a) define la
  gestión patrimonial con dos condiciones alternativas apreciadas durante más de 90 días del ejercicio,
  cuatro valores que no se computan, un límite de beneficios no distribuidos de diez años y la exigencia
  de que el valor del activo salga de la contabilidad. El hecho llega calificado
  (`entity_is_asset_management_company`) y el módulo solo comprueba los umbrales de participación
  (5 % / 20 %), dirección y remuneración (> 50 %) y la proporción exenta.
- **A-5 · Promedio de beneficios del art. 16.1 LIP (media).** El texto manda capitalizar «el promedio de
  los beneficios de los tres ejercicios sociales cerrados» y computar dividendo y reservas, excluidas las
  de regularización. No dice cómo promediar ejercicios con pérdidas ni si la exclusión va antes del
  promedio. El fragmento recibe `three_year_average_profit` ya promediado y publica `capitalized_value`.
- **A-6 · Valoración por remisión al ITP y AJD (media).** Arts. 20, 21 y 23 LIP: la 5B no formaliza el
  ITP y AJD (solo donaciones), así que el valor entra del llamador y los tres `consumes` quedan
  `pending`. Es un hueco declarado.
- **A-7 · Presunción de continuidad del art. 3, párr. 2 (media).** Es una regla probatoria de la
  Administración. El contrato publica `presumption_of_continuity` y `presumed_assets_value` por separado
  para que el Integrador elija; el uso canónico sigue sin ADR.
- **A-8 · Fórmula del saldo medio del art. 12 (media).** No fija si el medio es de saldos diarios, por
  días o por número de apuntes; el fragmento recibe `last_quarter_average_balance` ya calculado y publica
  `average_balance_applied`.
- **A-9 · Proporción de las deudas de bienes parcialmente exentos (media).** Art. 25.3 LIP: no dice si la
  proporción se mide sobre el valor del bien, sobre el importe exento o si se aplica por bien o sobre el
  total; el contrato calcula la proporción sobre el total computado y la publica.
- **A-10 · Mínimo y escala autonómicos del IP (media).** Arts. 28.1, 30.1, 32.3 y 33.2 LIP remiten a la
  Comunidad Autónoma, y **la capa territorial del IP no existe**: la Oleada 2 formalizó el IRPF
  autonómico, no el Patrimonio. El fragmento declara esas magnitudes como entradas y usa el 700.000 del
  art. 28.2 y la escala del art. 30.2 como cierre. Consecuencia: mientras no exista esa capa o se decida
  modelar solo la escala estatal, **ningún módulo del IP pasa a `validado_aeat`**.
- **A-11 · Vigencia del ITSGF (baja).** El art. 3.Veintiocho lo limita a los dos primeros ejercicios y la
  disposición adicional 5.2 del RDL 8/2023 lo prorroga «en tanto no se produzca la revisión de la
  tributación patrimonial»; el fragmento modela 2026 con el impuesto vigente.
- **A-12 · Remisiones de concepto a normas externas (baja).** Arts. 4.1 (Ley 16/1985, ya fijada) y 4.9
  (art. 68.1.3.º LIRPF para «vivienda habitual»): la remisión es estable aunque la deducción esté
  suprimida, y conviene dejarlo escrito en `sources/README.md`.

## 6. Consecuencias

- **Desbloqueado.** `W5-IP-19`, `W5-IP-24` y `W5-IP-25` pueden recorrer `coder`, `oracle` y `auditor`
  sin `needs_adr`; `W5-IP-03` puede codificar la exención con el umbral como hecho del llamador.
- **Sigue bloqueado.** El `validado_aeat` del fragmento depende de A-10 (capa territorial) y el de
  `W5-IP-03`, de fijar el reglamento que cuantifica el art. 26.4. Ni este ADR ni el cierre de las tres
  dudas cambian eso, y no debe leerse como una promesa de validación.
- **Sin recongelado.** Ninguna `catala-metadata` cambia y ningún `catala_metadata_sha256` de
  `docs/wave5_backlog/ip_itsgf.json` se toca: las tres decisiones se apoyan en contratos que ya estaban
  declarados así. La puerta que se abre es de criterio, no de contrato.
- **Pruebas.** Las fronteras que la oleada ya declara (`$0` en `W5-IP-19` y `W5-IP-24`, y las dos ramas
  del booleano en `W5-IP-03`) siguen siendo las que exige `check_repo.py`; este ADR no añade umbrales
  nuevos, precisamente porque el umbral de A-3 no se puede conocer.
- **Trazabilidad.** `docs/ADR/draft-W5-IP-dudas-planner.md` se retira: su contenido vive aquí, con las
  tres dudas cerradas y el resto intacto. En `docs/wave5_backlog/ip_itsgf.json`, A-1, A-2 y A-3 pasan a
  `status: "cerrada"`, `needs_adr: false` y `resolution` con la decisión y la cita de este ADR.
