# ADR-draft W5-IP: dudas abiertas del Planner de la Oleada 5A (IP + ITSGF)

- **Fecha:** 2026-12-18
- **Estado:** Borrador (para discusión; no asignado a número)
- **Artículos afectados:** LIP arts. 3, 4, 12, 16, 20 a 23, 25.3, 28, 30, 31 y 32.3; Ley 38/2022 art. 3, apartados 1 a 28.
- **Fuentes:** `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (Ley 19/1991, SHA-256 `b5eace46e20d6727…`),
  `sources/ip_19_1991/2026/BOE-A-2022-22684.md` (Ley 38/2022, SHA-256 `c490cf145452d0d7…`), ambos fijados
  en `sources/MANIFEST.json`; LIRPF (Oleada 1) para las magnitudes del escudo.

> **Por qué el prefijo `draft-`.** La numeración de `docs/ADR/` la asigna el Integrador al fusionar y
> varias ramas escriben ADR a la vez sobre el mismo rango (los huecos 040, 041, 045, 047 y 051 ya han
> colisionado). Este documento reserva **un** número cuando el Integrador lo acepte y, mientras tanto,
> vive como `draft-W5-IP-dudas-planner.md` para que ninguna rama lo pise. No sustituye al ADR: lo pide.

## 0. Contexto

La Oleada 5A formaliza por primera vez el Impuesto sobre el Patrimonio (Ley 19/1991) y el Impuesto
Temporal de Solidaridad de las Grandes Fortunas (art. 3 de la Ley 38/2022) en un mismo fragmento,
`docs/wave5_backlog/ip_itsgf.json`, con 25 tickets `W5-IP-01` a `W5-IP-25`. El objetivo declarado en
`docs/PLAN.md` incluye el **escudo fiscal**: el límite conjunto IRPF + IP del 60 por 100 del art. 31
LIP, que la Oleada 7 necesita para no recomendar una bajada de IRPF que infle el patrimonio.

Al leer las dos normas contra la Oleada 1 aparecen doce dudas. Tres de ellas cambian una cifra y por
eso el Planner las marca `needs_adr: true` (A-1, A-2 y A-3); el resto son decisiones de modelado que
conviene ratificar antes de que el Coder las congele en código.

## 1. Errata de identificación de la norma (corregida al fijar `sources/`)

El encargo de la oleada citaba el art. 3 de la Ley 38/2022 con el identificador BOE **BOE-A-2022-22685**.
Ese identificador corresponde al **Real Decreto-ley 20/2022, de 27 de diciembre**, publicado el mismo
día en el BOE núm. 311; la Ley 38/2022 es **BOE-A-2022-22684** (`es/08/BOE-A-2022-22684.md` en
`legalize-es`), como confirma la nota de modificación del art. 5.1 LIP («disposición final 3 de la Ley
38/2022 [Ref. BOE-A-2022-22684#df-3]») y el propio frontmatter del fichero.

Consecuencias:

- Se descargó primero `BOE-A-2022-22685.md`, se comprobó que su frontmatter dice «Real Decreto-ley
  20/2022», y se **retiró** del árbol y del `MANIFEST` antes de fijar el texto correcto.
- La entrada `ITSGF_38_2022` apunta hoy a
  `sources/ip_19_1991/2026/BOE-A-2022-22684.md`, con `commit 61d019bd36f13bd4faaa04d0d2123205dc874ff1`
  y SHA-256 `c490cf145452d0d7a5d4bbf28ef23c36bdb586633f74ce8439863bb100fd8cb8`.
- Ninguna nota del fragmento cita el identificador equivocado; la razón queda escrita en
  `source.companion_sources` para que no vuelva a propagarse.

No requiere ADR (es una corrección documental), pero se deja constancia aquí y en el cierre de rol.

## 2. A-1 · Base de comparación del límite del 60 por 100 (`needs_adr: true`, severidad alta)

**Texto (art. 31.1 LIP):** «La cuota íntegra de este Impuesto conjuntamente con las cuotas del Impuesto
sobre la Renta de las Personas Físicas, no podrá exceder […] del 60 por 100 de la suma de las bases
imponibles de este último».

**Ambigüedad.** En la Ley 35/2006 la «base imponible general» (art. 50.2) y la «base imponible del
ahorro» (art. 50.3) son magnitudes **anteriores** a las reducciones de los arts. 51 a 55; las
magnitudes posteriores se llaman «base liquidable general» y «base liquidable del ahorro» (art. 50.1 y
50.4). El art. 31 LIP se redactó sobre el IRPF de 1991, donde «base imponible» era ya la magnitud
después de reducciones. La práctica administrativa (modelo 714) compara con las magnitudes posteriores.
Las dos lecturas dan límites distintos: con bases anteriores el 60 por 100 es mayor y el escudo casi
nunca muerde; con bases posteriores muerde antes.

**Opciones.**

1. Leer «bases imponibles» como las bases **liquidables** por sucesión histórica del término, que es lo
   que hace la AEAT. Requiere citar el modelo 714 o una consulta de la DGT.
2. Leer el texto al pie de la letra y consumir `TaxableBases.general_taxable_base` y
   `TaxableBases.savings_taxable_base` de la Oleada 1 tal cual.
3. Congelar las dos y publicar el límite como un *scope* con una entrada `comparison_base` que el
   llamador declare.

**Recomendación del Planner:** opción 1 con la cita oficial, y mientras no exista, el contrato ya
publica el límite con las bases que recibe: el cambio solo afecta al enlace de `consumes`, no a los
nombres.

**Efecto si no se cierra:** `IpIrpfJointLimit` (W5-IP-19) e `ItsgfJointLimit` (W5-IP-24) pueden declarar
un límite distinto del de la AEAT; ningún ticket del fragmento puede pasar a `validado_aeat`.

## 3. A-2 · Orden de los dos límites y cuota del IP que resta el ITSGF (`needs_adr: true`, severidad alta)

**Texto.** Art. 31.1.c) LIP: la cuota del IP «se reducirá […] hasta alcanzar el límite indicado, sin que
la reducción pueda exceder del 80 por 100». Art. 3.Doce.1 L38/2022: la cuota del ITSGF, junto con las
del IRPF y del IP, no puede exceder el 60 por 100 de las bases del IRPF, y «en el supuesto de que la
suma de las cuotas de los tres impuestos supere el límite anterior, se reducirá la cuota de este
impuesto hasta alcanzar el límite indicado, sin que la reducción pueda exceder del 80 por 100». Art.
3.Quince: «De la cuota resultante de la aplicación de los apartados anteriores el sujeto pasivo podrá
deducir la cuota del Impuesto sobre el Patrimonio del ejercicio efectivamente satisfecha».

**Ambigüedad.** Concurren tres magnitudes y dos topes:

- la cuota del IP que entra en la suma del ITSGF, ¿es la de antes o la de después de la reducción del
  art. 31?
- la «cuota del Impuesto sobre el Patrimonio […] efectivamente satisfecha» del art. 3.Quince, ¿es la
  satisfecha después de la reducción del art. 31 y después de la bonificación autonómica?
- si el límite del ITSGF se recalcula con la cuota del IP ya reducida, el 80 por 100 del art. 3.Doce
  deja de ser un tope independiente y pasa a depender del orden.

**Opciones.**

1. **IP primero, ITSGF después:** el art. 31 reduce la cuota del IP; el ITSGF compara con la cuota del
   IP ya reducida y el art. 3.Quince resta esa misma cuota. Es la lectura que respeta el carácter
   «complementario» del art. 3.Uno y la que reproduce el modelo 718.
2. **ITSGF primero:** se aplica el art. 3.Doce sobre cuotas íntegras y la reducción del IP se recalcula
   después; deja al IP sin reducción cuando el ITSGF ya ha consumido el margen.
3. Publicar los dos límites por separado y no componer (lo que hace hoy el fragmento).

**Recomendación del Planner:** opción 1, con una entrada explícita `ip_gross_tax` ya reducida en
`ItsgfJointLimit` y `ip_tax_actually_paid` en `ItsgfTaxDue`, que es como está declarado el contrato.
La composición numérica de las tres cuotas es del Integrador y no se publica mientras la duda siga
abierta.

**Efecto si no se cierra:** el término «IP/ITSGF» del motor de carga total de la Oleada 7 no es
determinista; W5-IP-24 y W5-IP-25 no pueden declararse `validado_aeat`/`auditado`.

## 4. A-3 · La cuantía del art. 4.3 LIP está en una ley que no está fijada (`needs_adr: true`, severidad media)

**Texto (art. 4.3 LIP):** «Los objetos de arte y antigüedades cuyo valor sea inferior a las cantidades
que se establezcan a efectos de lo previsto en el artículo 26.4 de la Ley 16/1985, de 25 de junio, del
Patrimonio Histórico Español».

**Ambigüedad.** La LIP no fija la cuantía: remite a la Ley 16/1985, que no está en
`sources/MANIFEST.json`. Además, el art. 26.4 de esa ley regula la **dación en pago** de bienes
culturales, de modo que la remisión puede haberse quedado sin contenido tras las reformas. No se puede
inventar un umbral ni dejarlo implícito.

**Opciones.**

1. Fijar la Ley 16/1985 en `sources/` con su SHA-256 y cerrar el umbral con la cuantía del art. 26.4.
2. Declarar la exención como hecho del llamador (lo que hace hoy el fragmento con
   `art_objects_below_ley_16_1985_26_4_threshold`) y documentar el hueco.

**Recomendación del Planner:** opción 1 si el Integrador acepta una norma más en `sources/`; si no, la
opción 2 queda declarada en la duda y el Oracle prueba solo las ramas con el hecho ya resuelto.

## 5. A-4 · Cómputo del activo en la exención de participaciones (severidad media)

El art. 4.8.Dos.a) define la gestión patrimonial con dos condiciones alternativas («más de la mitad de
su activo esté constituido por valores» o «no esté afecto a actividades económicas») apreciadas durante
más de 90 días del ejercicio, con cuatro valores que no se computan, un límite de beneficios no
distribuidos de diez años y la exigencia de que el valor del activo salga de la contabilidad. Reproducir
ese cómputo exige entradas contables que la ley no acota (valor de mercado de cada elemento a la fecha
de devengo).

**Decisión propuesta:** el hecho llega calificado (`entity_is_asset_management_company`) y el módulo
solo comprueba los umbrales de participación (5 % / 20 %), dirección y remuneración (> 50 %), más la
proporción exenta. Se pide ADR de modelado para ratificarlo.

## 6. A-5 · Promedio de beneficios del art. 16.1 LIP (severidad media)

El texto manda capitalizar «el promedio de los beneficios de los tres ejercicios sociales cerrados» y
computar «los dividendos distribuidos y las asignaciones a reservas, excluidas las de regularización o
de actualización de balances». No dice cómo promediar ejercicios con pérdidas ni si la exclusión se
aplica antes del promedio. El fragmento recibe `three_year_average_profit` ya promediado y publica
`capitalized_value`, de modo que el desacuerdo se ve en el importe y no se esconde.

## 7. A-6 · Valoración por remisión al ITP y AJD (severidad media)

Los arts. 20 (derechos reales de disfrute y nuda propiedad), 21 (concesiones administrativas) y 23
(opciones de contrato) remiten a los criterios del Impuesto sobre Transmisiones Patrimoniales y Actos
Jurídicos Documentados, que la Oleada 5B no formaliza (solo donaciones). Sin ese texto, el valor entra
del llamador y los tres `consumes` quedan `status: pending`. Es un hueco declarado, no una omisión.

## 8. A-7 · La presunción de continuidad como regla de cómputo (severidad media)

El art. 3, párr. 2 LIP «presume» que forman parte del patrimonio los bienes del devengo anterior «salvo
prueba de transmisión o pérdida patrimonial». Es una regla probatoria de la Administración: si el
fragmento la suma a la base del autoliquidado, está aplicando una presunción *iuris tantum* en contra
del contribuyente sin que el texto lo mande. El contrato publica `presumption_of_continuity` y
`presumed_assets_value` por separado para que el Integrador elija; el ADR debe decir cuál de los dos
usos es el canónico.

## 9. A-8 · Fórmula del saldo medio del art. 12 (severidad media)

El art. 12 compara el saldo al devengo con «el saldo medio correspondiente al último trimestre del año»
y excluye del medio los fondos retirados para adquirir bienes o cancelar deudas y el importe del
préstamo ingresado en el trimestre. No fija si el medio es de saldos diarios, por días o por número de
apuntes. El fragmento recibe el medio ya calculado y publica `average_balance_applied`.

## 10. A-9 · Proporción de las deudas de bienes parcialmente exentos (severidad media)

Art. 25.3 LIP: «Cuando la exención sea parcial, será deducible, en su caso, la parte proporcional de
las deudas». No dice si la proporción se mide sobre el valor del bien, sobre el importe exento ni si se
aplica por bien o sobre el total del patrimonio. El contrato calcula la proporción sobre el total
computado y la publica (`exempt_asset_debt_proportion`) para que el criterio sea auditable.

## 11. A-10 · El mínimo y la escala autonómicos del IP (severidad media)

Los arts. 28.1 y 30.1 remiten al importe y a la escala «aprobados por la Comunidad Autónoma», y los
arts. 32.3 y 33.2 la habilitan para deducciones propias. **La capa territorial del IP no existe**: la
Oleada 2 formalizó el IRPF autonómico, no el Patrimonio. El fragmento los declara como entradas y usa
el 700.000 del art. 28.2 y la escala del art. 30.2 como regla de cierre.

Consecuencia que conviene subrayar: mientras no exista esa capa, **ningún módulo del IP puede pasar a
`validado_aeat`**, porque la cuota depende de una escala que el fragmento no congela. La Oleada 5A
necesita un fragmento territorial propio (una comunidad por worktree, como la 2) o una decisión
explícita de que solo se modela la escala estatal.

## 12. A-11 · Vigencia del ITSGF (severidad baja)

El art. 3.Veintiocho limita el impuesto a «los dos primeros ejercicios en los que se devengue» y la
disposición adicional 5.2 del Real Decreto-ley 8/2023 prorroga su aplicación «en tanto no se produzca la
revisión de la tributación patrimonial». El fragmento modela 2026 con el impuesto vigente y deja la
revisión anual como condición de cierre de la duda, sin juicio sobre ejercicios futuros.

## 13. A-12 · Remisiones de concepto a normas externas (severidad baja)

El art. 4.1 (Ley 16/1985) y el art. 4.9 (art. 68.1.3.º LIRPF para «vivienda habitual») remiten el
concepto a otra norma. En el segundo caso la remisión es estable —la definición sigue vigente aunque la
deducción por vivienda habitual esté suprimida—, pero conviene dejarlo escrito en `sources/README.md`
para que un lector futuro no la dé por derogada.

## 14. Consecuencias comunes

- **Lo que ya está cerrado.** El fragmento pasa `python3 scripts/check_repo.py` con los avisos propios
  de un backlog que va por delante del código, y las 25 `catala-metadata` congeladas pasan
  `catala typecheck` (Catala 1.3.2).
- **Lo que bloquea.** A-1, A-2 y A-3 son `needs_adr: true`: mientras sigan abiertas, W5-IP-19, W5-IP-24
  y W5-IP-25 no pueden declararse `auditado` ni `validado_aeat`, y el término «IP/ITSGF» del motor de
  carga total de la Oleada 7 no se puede calcular.
- **Lo que se pide.** Un ADR (uno o varios) que cierre al menos A-1 y A-2 antes del primer Coder de
  `W5-B` y `W5-C`; A-3 antes de implementar la exención de objetos de arte.
