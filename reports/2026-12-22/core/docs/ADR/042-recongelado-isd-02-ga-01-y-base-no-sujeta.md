# ADR-042: Recongelado de `W5-ISD-02` y contrato de `W5-ISD-GA-01`; base presumida no consumible y adaptador de liquidación ordinaria

- **Fecha:** 2026-12-15
- **Estado:** Aceptado para entrega en rama; revisado tras la revisión 6356627577 del PR #56 y
  sujeto a revisión personal antes de fusionar.
- **Artículos afectados:** ISD arts. 3.2, 4.1, 4.2, 4.3, 5.b), 9.1.b), 16, 17, 20, 21 y 22 (Ley
  29/1987); Decreto Legislativo 1/2011 de Galicia, arts. 8.Uno, 8.Dos, 9 y 10; Ley 22/2009, art. 48.
- **Fuentes:** `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
  `ecc4d995586c21893790b4a1b83594d88cdb9b58`), `sources/ccaa/2026/galicia/BOE-A-2011-18161.md`
  (BOE-A-2011-18161, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`),
  `sources/aux/2026/BOE-A-2009-20375.md` (BOE-A-2009-20375, commit
  `52f471acaaa29b4edb7a2f2d197186acfdeebf6e`) y, para el plazo al que remite el art. 25,
  `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186). Las cuatro están fijadas en
  `sources/MANIFEST.json` y no se usa ninguna fuente no autorizada ni consulta no documentada.

## 0. Por qué este ADR lleva el número 042 y qué extrae de la revisión #44

El PR #44 (`coverage/next-isd-next-20261215`, commit `65bc1967`) recongeló seis cosas a la vez:
`W5-ISD-02`, `W5-ISD-GA-02`, el umbral de `W5-ISD-GA-03`, las fronteras de `W5-ISD-GA-04`, la
evidencia de la tanda y la cabecera de la capa de Madrid. De toda esa tanda, esta entrega extrae
**solo la parte ordinaria de `W5-ISD-02` y `W5-ISD-GA-01`** y deja el resto donde está: la fracción
de `W5-ISD-GA-02`, el umbral de `GA-03` y los especiales de `GA-04` siguen en el PR preservado, sin
elevarse a `auditado` por defecto.

El PR #44 escribió su decisión en `docs/ADR/038-recongelado-isd-02-ga-02-y-umbral-ga-03.md`. **Ese
número no está libre:** lo ocupa la rama de LIS con `docs/ADR/038` y `039` (commit `f08d243b`, «ADR
038 y 039: techo alcanzable de la reserva legal y contrato de `distributable_profit`»). Se comprobó
sobre todas las referencias del repositorio que los números 040 a 049 no tienen fichero en ninguna
rama, de modo que esta entrega usa **ADR 042** y todas las referencias de los ficheros extraídos
apuntan aquí: las siete que en #44 decían «ADR 038» y la ruta del fichero en el test del Oracle.

## 1. `W5-ISD-02`: la no sujeción del art. 3.2 se declara y no se disfraza

### 1.1. El tercer valor de la enumeración

`IsdDonationTaxpayerKind` gana `LegalEntityNotSubjectArticle3Two`. El texto:

> «2. Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por personas
> jurídicas, no están sujetos a este impuesto y se someterán al Impuesto sobre Sociedades.»
> (`sources/isd_29_1987/2026/BOE-A-1987-28141.md:130`)

> «Estarán obligados al pago del Impuesto a título de contribuyentes, cuando sean personas físicas:
> [...] b) En las donaciones y demás transmisiones lucrativas «inter vivos» equiparables, el donatario
> o el favorecido por ellas.» (`:152`)

Con un adquirente persona jurídica, `obligation_to_pay_tax` ya valía `false` por la condición del
art. 5.b), pero `taxpayer_kind` seguía publicando `DoneeOrFavouredParty`: una categoría falsa, porque
ahí no hay contribuyente. El tercer valor **no es una clase de contribuyente**: es la no sujeción, y
`obligation_to_pay_tax` no cambia de fórmula, de modo que la no sujeción no se confunde con una
obligación incumplida ni con una cuota cero.

### 1.2. Precedencia del art. 3.2 sobre la presunción del art. 4.2

La cadena de `label`/`exception` es `donatario → presunción del 4.2 → no sujeción del 3.2`. Es una
**decisión de modelado, no una lectura literal**: el BOE no ordena los dos preceptos. El
razonamiento es que el art. 3.2 excluye objetivamente el incremento del hecho imponible y el art. 4
presume un título dentro de él, así que la presunción no puede crear sujeción donde la ley dice que
no la hay; y el resultado es preferible a una `ConflictError` que el modelo no podría explicar. Un
llamador que afirme a la vez los hechos del art. 4.2 y una persona jurídica obtiene la no sujeción
con la presunción publicada como hecho.

### 1.3. La base presumida no es consumible: el hallazgo H-14 se resuelve aquí

**La pregunta que #44 dejó abierta.** Con un adquirente persona jurídica, el art. 4.2 cuantifica la
presunción «a favor de éstos» —los descendientes menores, personas físicas—, pero el módulo publicaba
igual `Present content transferred_assets_and_rights_value` en `presumed_taxable_base`. Ningún
consumidor la usaba y la obligación era `false`, así que no movía una cuota, pero el contrato no decía
si esa base se publica o se condiciona al perceptor. #44 dejó la aserción **sin escribir** en los dos
ficheros de tests y el ticket en `pendiente`.

**Decisión.** `presumed_taxable_base` es `optional of money` y **solo se publica sobre un adquirente
sujeto**:

```
definition presumed_taxable_base equals
  if article_4_2_presumption_applies and recipient_is_physical_person then
    Present content transferred_assets_and_rights_value
  else Absent
```

El resultado ya era `optional`; lo que cambia es la condición. No se introduce un tipo nuevo porque
la discriminación del desenlace ya la publica `taxpayer_kind` (`DoneeOrFavouredParty`,
`MinorDescendantUnderArticle4Two`, `LegalEntityNotSubjectArticle3Two`) y un segundo tipo de resultado
duplicaría el mismo hecho con dos representaciones que pueden contradecirse.

**Fundamento.** (i) El art. 4.2 cuantifica una transmisión «a favor de éstos», y un incremento que el
art. 3.2 declara no sujeto no tiene base consumible: publicarla daría al llamador un importe que
liquidar sobre un patrimonio que la ley no grava, es decir, convertiría la no sujeción en una
donación gratuita por defecto. (ii) `Absent` no niega los hechos del llamador: la presunción se sigue
publicando como hecho en `presumption_of_lucrative_transmission` y el sujeto en `taxpayer_kind`; lo
que se niega es que exista un importe que liquidar. (iii) Es coherente con la regla que el proyecto ya
aplica en el art. 4.1 —sin importe legal, `Absent` y no `$0` (ADR 012 §4.2)—: no se inventa una base
donde el texto no la concede.

**Alternativas descartadas.** (i) Dejar `Present` y documentarlo: entrega una base consumible de una
donación no sujeta. (ii) Un tipo de resultado nuevo con constructor de no sujeción: duplica
`taxpayer_kind` y permite estados contradictorios. (iii) Devolver `$0`: afirma una base nula de una
presunción que no existe, que es exactamente lo que ADR 012 §4.2 prohíbe.

**Límite conocido.** El reverso del contrato es más ancho que el art. 3.2: «no persona física»
incluye también entes sin personalidad jurídica (comunidad de bienes, herencia yacente), a los que el
precepto no nombra. El contrato no tiene un tercer hecho que los distinga y no se inventa uno; se
documenta como dato fuera de dominio del llamador (ADR 003 §4.4).

### 1.4. Dos correcciones documentales del mismo módulo

1. **El plazo del art. 25.** El módulo justificaba no computar la prescripción con que «la Ley General
   Tributaria no está fijada en `sources/`». Es falso desde que entró `sources/lgt_58_2003/2026/`
   (BOE-A-2003-23186), como ya advirtió el auditor de la tanda. La frase se corrige: la Ley 58/2003
   está fijada y lo que el módulo no hace es computar el plazo —dies a quo, interrupciones—, que es
   materia de la capa LGT (Oleada 6) y entra ya valorado en
   `related_party_wealth_increase_within_prescription`. No cambia ningún resultado.
2. **Las referencias al ADR 031.** Las cuatro citas de `presumed_taxable_base` y
   `obligation_to_pay_tax` apuntaban a §2.1 y §2.2, que tratan de las cargas y deudas de
   `W5-ISD-03`. Se renumeran a §1.1 y §1.2, que son los apartados que deciden esas dos salidas. Es la
   segunda duda `baja` del auditor de la tanda y no cambia ningún esperado.

### 1.5. Recongelado y pruebas

La `catala-metadata` de `W5-ISD-02` se recongela en `docs/wave5_backlog/isd_donaciones.json` con
huella **`7f7a1bc57866b144bb84da087ed5eb3bf8a196b00c4ef95fd7079a81b8a7f0ed`**. Los dos ficheros de
tests aseveran el vértice nuevo —persona jurídica con los hechos del art. 4.2— y el resultado de la
base:

- test del Coder: `Test_Art3_2_Persona_Juridica_Con_Hechos_Del_Art4_2` asevera
  `presumed_taxable_base = Absent` junto a la no sujeción y la presunción como hecho.
- test del Oracle: `Test_W5ISD02_Oracle_Art5_Legal_Person_Under_Article4Two` asevera las cuatro
  salidas, y el caso 18 mantiene el control de que la tercera clase no es un sinónimo de «hay
  presunción del art. 4.2».

Ninguno de los dos ficheros ajusta un esperado a la implementación: la condición nueva se deduce del
art. 3.2 y del art. 4.2 en la spec congelada, y por eso las dos aserciones coinciden sin que el
Oracle vea el código del Coder.

## 2. Verificación de la cadena calificación → base → cuota y adaptador para el integrador

### 2.1. Por qué un adaptador

Los cinco módulos estatales y los dos gallegos de la donación se probaban por separado, pero nada
impedía que un integrador sumara la cuota estatal y la autonómica o aplicara los dos coeficientes: el
error no estaba en ningún módulo y sí en la composición. El adaptador
`src/ccaa/2026/galicia/galicia_isd_ordinary_liquidation.catala_en.md` (`> Module
Galicia_isd_ordinary_liquidation`) encadena los *scope* ya congelados y publica **un solo** resultado.

Está en la capa autonómica gallega y no en `src/isd/` porque el target `ccaa_2026` ya depende de los
módulos de `isd_2026` (`Galicia_isd_tariff > Using Isd_state_tariff_and_tax`) y el sentido inverso
habría creado una dependencia de target en los dos sentidos. No toca `engine/`, no importa nada de
`engine/` y no depende de los módulos de carga fiscal total del otro agente.

### 2.2. Contrato

- **Entradas**: los ocho hechos de la calificación del art. 3.1 y de los arts. 618, 619 y 623 CC
  (liberalidad, aceptación, méritos o servicios, deuda exigible, gravamen inferior, contraprestación
  onerosa, título sucesorio y bienes del art. 20.6); las dos condiciones del perceptor (persona
  jurídica del art. 3.2 y persona física del art. 5.b); los tres importes de
  `IsdDonationTaxableBase` (valor del art. 9 y las dos minoraciones de los arts. 16 y 17); las dos
  listas de reducciones del art. 20 con sus dos banderas; el grupo del art. 20.2; el patrimonio
  preexistente del art. 22; los seis hechos de tarifa (escala autonómica aprobada, normativa
  autonómica aplicable, coeficientes aprobados, obligación real, inmueble en el extranjero y no
  residencia) y la forma de la donación del art. 9.b) gallego.
- **Salidas**: `transfer_nature` y `liquidation_status` (siempre) y, solo con `Determined`, seis
  magnitudes **opcionales** (`taxable_base`, `taxable_base_after_reductions`, `tariff_origin`,
  `gross_tax`, `multiplier_coefficient`, `tax_liability`). Con `NotSubjectArticle3Two` o
  `Indeterminate` las seis son `Absent`: no hay cuota cero ni base consumible. El adaptador no
  publica el sujeto pasivo del art. 5.b): ese contrato sigue en `Isd_donation_taxpayer` (W5-ISD-02).
- **Una sola tarifa**: la cuota íntegra sale de `IsdStateTariff` cuando rige la escala estatal (art.
  21.2 y 21.3) y de `GaliciaIsdTariff` cuando rige la gallega (art. 21.1 y art. 9 del texto gallego).
  Las dos escalas se calculan, pero solo una entra en la cuota.
- **Un solo coeficiente**: sale de `GaliciaIsdMultiplierCoefficient` cuando la Comunidad aprobó el
  suyo y su normativa rige (art. 10 gallego y art. 22.1 ISD) y de `IsdMultiplierCoefficient` en los
  demás casos (art. 22.2 ISD), aplicado una sola vez sobre la cuota íntegra aplicable.
- **Un solo redondeo**: el adaptador no practica ninguna operación aritmética propia; elige entre
  magnitudes ya calculadas (ADR 003 §3.d y AGENTS.md §5.4).

### 2.3. Casos sintéticos ejecutados

`src/ccaa/tests/test_galicia_isd_ordinary_liquidation.catala_en.md`, todos inventados y sin datos
personales:

| Caso | Hechos | Esperado |
| :--- | :--- | :--- |
| 1 | Donación del art. 618, grupo II, escritura pública, base $100.000,00, escala y coeficiente gallegos | `Determined`; cuota íntegra $5.000,00 (5 %), coeficiente 1, cuota $5.000,00 |
| 2 | Igual con escala y coeficiente estatales | `Determined`; cuota estatal $12.415,36, coeficiente 1, cuota $12.415,36 |
| 3 | Escala gallega y coeficiente estatal, patrimonio preexistente $500.000,00 | `Determined`; coeficiente 1,0500 → $5.250,00 |
| 4 | Escala estatal y coeficiente gallego, patrimonio preexistente $500.000,00 | `Determined`; coeficiente gallego 1,0000 → $12.415,36, no $13.036,13 |
| 5 | Venta onerosa a persona física | `Indeterminate`; seis magnitudes `Absent` |
| 6 | Pago de deuda exigible o retribución | `Indeterminate`; seis magnitudes `Absent` |
| 7 | Donación remuneratoria del art. 619 CC | `Determined`; cuota $5.000,00 |
| 8 | Adquirente persona jurídica | `NotSubjectArticle3Two`; seis magnitudes `Absent` |
| 9 | Ente sin personalidad jurídica (ni persona física ni jurídica) | `Indeterminate`; sin importes |
| 10 | Persona jurídica y persona física a la vez | `Indeterminate`; sin importes |
| 11 | Obligación real, inmueble en el extranjero, no residente y competencia no aplicable (cuatro casos) | `Indeterminate`; sin importes |
| 12 | Negocio gratuito residual del art. 3.1.b) con escritura pública | `Indeterminate`; duda de tarifa declarada |
| 13 | Adquisición `mortis causa` o seguro sobre la vida | `Indeterminate`; sin importes |
| 14 | Base imponible $0, $0,01 y −$1.234,56 | Base con su signo; cuota $0,00; la liquidable aplica el suelo del art. 20 |
| 15 | Donación sin escritura pública | `Determined`; letra a) del art. 9 gallego → $6.000,00 |
| 16 | Persona jurídica con competencia no acreditada | `NotSubjectArticle3Two`; la no sujeción no depende de la tarifa |

### 2.4. Respuesta a la revisión 6356627577 del PR #56

La revisión pidió cuatro cosas; ninguna exigió tocar un módulo de otro impuesto ni `engine/`:

1. **Calificación previa verificable.** El adaptador no recibe una etiqueta: recibe los hechos de
   los arts. 618, 619 y 623 CC y del art. 3.1 ISD y los entrega a `IsdTransferClassification`
   (W5-ISD-01), que calcula `transfer_nature`; después la pasa a `IsdDonationTaxableEvent`, que
   publica la sujeción del art. 3.1 y la exclusión del art. 3.2. Un llamador que afirme liberalidad
   y contraprestación onerosa a la vez no obtiene una donación: la clasificación aplica el orden del
   precepto y devuelve `OnerousTransmission`, y el estado es `Indeterminate` (casos 5 y 6).
2. **No sujeto frente a indeterminado, y entes sin personalidad.** `liquidation_status` tiene tres
   valores. `NotSubjectArticle3Two` exige `recipient_is_legal_person` explícito; un ente sin
   personalidad jurídica no cumple ninguna de las dos condiciones y devuelve `Indeterminate`, no
   una sociedad imaginaria (caso 9). Los hechos contradictorios tampoco se resuelven por
   precedencia (caso 10). Las seis magnitudes son `Absent` en los dos estados que no son
   `Determined`.
3. **Escala y coeficiente independientes (arts. 21 y 22).** `regional_coefficient_applies` ya no
   depende de `regional_tariff_applies`: depende de `regional_coefficients_approved` y del mismo
   dominio. El caso 4 fija la combinación que la revisión exigía —escala estatal con coeficiente
   autonómico— y discrimina porque el coeficiente gallego del grupo II es 1 y el estatal con
   patrimonio de $500.000,00 es 1,0500. El adaptador pasa al *scope* estatal los mismos seis
   hechos que usa para decidir, de modo que su `state_tariff_applies` coincide con la negación de
   `regional_tariff_applies` dentro del dominio admitido.
4. **Dominio gallego residente y competencia acreditada.** Si la normativa gallega no resulta
   aplicable, o concurre obligación real, inmueble en el extranjero o no residencia, el estado es
   `Indeterminate`: el adaptador no aplica la tarifa estatal por defecto ni inventa la residencia
   (caso 11).
5. **Duda declarada, no resuelta por el Coder.** El negocio gratuito residual del art. 3.1.b) ISD
   está sujeto, pero el art. 9.b) gallego exige que «la donación se formalice en escritura
   pública». Leído «la donación» como el hecho imponible del párrafo b), rige la letra b); leído
   como la donación del Código Civil, el párrafo final de la letra b) devuelve la letra a). Con
   base $100.000,00 la diferencia es $5.000,00 frente a $6.000,00. El adaptador devuelve
   `Indeterminate` y la duda queda para el auditor de contrato; no se elige una doctrina para
   completar un caso (caso 12).
6. **Presunciones del art. 4 y sujeto pasivo del art. 5.b).** El adaptador no las modela: la
   adquisición onerosa del art. 4.2 se clasifica como `OnerousTransmission` y devuelve
   `Indeterminate`, y el tipo de contribuyente no se publica. Siguen siendo el contrato de
   `W5-ISD-02`, que permanece `pendiente` a la espera de su auditor de contrato. No convertir esa
   adquisición en donación es una decisión de alcance, no una inferencia (ADR 042 §2.4).
7. **Evidencia independiente.** El Oracle ciego dejó su propio fichero
   `src/ccaa/tests/test_galicia_isd_ordinary_liquidation_oracle.catala_en.md`, con los casos O1 a
   O11 calculados desde el BOE antes de leer el adaptador. El auditor ciego de contrato revisó el
   diff completo y sus hallazgos están incorporados: calificación calculada, artefacto del Oracle,
   contrato del integrador actualizado, orden del art. 3.2 antes del dominio territorial y casos de
   letra a) y de competencia no acreditada.

## 3. Lo que esta entrega **no** toca

1. **`W5-ISD-GA-02` (fracción de la exención del patrimonio).** La fracción
   `wealth_tax_business_exemption_fraction` sigue fuera de dominio declarado (`ADR 003` §4.4): el
   módulo no la acota y no se toca en esta entrega. Tampoco se eleva a `auditado`.
2. **`W5-ISD-GA-03` (umbral sin ancla) y `W5-ISD-GA-04` (H-11, documento público e importe).** Siguen
   en el PR #44 y en `pendiente`; no se traen aquí ni se cierran.
3. **`W5-ISD-GA-05` y `GA-06` (tarifa y coeficiente gallegos).** Ya estaban `auditado`; esta entrega
   los invoca y no los modifica.
4. **Madrid e Illes Balears.** No se toca ningún fichero de esas dos capas ni su tanda.
5. **El PR #44.** No se modifica, no se fusiona y no se cierra; esta rama extrae su parte ordinaria y
   deja el resto preservado.

## 4. `W5-ISD-GA-01`: qué afirma y qué no afirma `regional_reductions_available`

La duda del Oracle era si el booleano debe apagarse cuando `reduction_base` es negativa o cuando el
llamador no pide la reducción. **La fórmula no cambia**; lo que faltaba era la frase del contrato, que
se añade a la nota 9 del módulo:

`regional_reductions_available` es la conjunción de los dos hechos del art. 8: que el contribuyente
solicite la reducción (apartado Dos.1, «no se aplicarán de oficio») y que no concurra la
incompatibilidad con las reducciones estatales «establecidas en consideración a la naturaleza del
bien» (apartado Uno). No afirma que se cumplan los requisitos de ninguna reducción concreta —eso lo
publica el scope de cada una— y **no depende del signo de `reduction_base`**: el apartado Dos.2 define
la magnitud y el apartado Uno dice cuándo puede aplicarse, y son dos salidas distintas con su propio
precepto. Una base negativa es un dato fuera de dominio del llamador (ADR 003 §4.4), no un motivo para
apagar el booleano.

Se corrige además el `threshold_articles["$0"]` del fragmento, que seguía explicando el suelo con la
lectura que ADR 031 §5.1 declaró equivocada («no puede resultar negativa»): el precepto ordena
«deducir» y no declara la no negatividad, y el módulo publica la base con su signo. Era la duda
`media` del auditor de la tanda y no cambia ningún resultado. La `catala-metadata` de `GA-01` no se
recongela: su huella no cambia.

Con el bloqueo documental cerrado y el código sin cambios, la fila `W5-ISD-GA-01` pasa a `auditado`
en `docs/COVERAGE.md`, con la auditoría del 15-12 sobre ese mismo código todavía vigente y sus seis
ficheros de test reejecutados. **`W5-ISD-02` sigue en `pendiente`**: la entrega resuelve H-14 y deja
la base condicionada, pero la firma de `auditado` exige una auditoría independiente del contrato
nuevo, que esta rama no se atribuye.

## 5. Consecuencias y evidencia

1. **Huellas.** `W5-ISD-02` recongela su `catala-metadata` (`7f7a1bc5…`); `W5-ISD-GA-01` no cambia de
   spec.
2. **Módulo nuevo registrado.** `Galicia_isd_ordinary_liquidation` queda en el target `ccaa_2026` de
   `clerk.toml` y en `docs/COVERAGE.md` como adaptador (sin ticket del Planner, `pendiente`, no
   `auditado`).
3. **Puertas ejecutadas en esta rama**, con `scripts/clerk_slot.sh` y el compilador de `nix develop`:
   `clerk typecheck` del proyecto; `clerk test` de los dos ficheros de `W5-ISD-02`, de los dos de
   `W5-ISD-GA-01` y del adaptador, en los tres backends; `check_repo.py`, `check_contracts.py`,
   `check_boundaries.py`, `check_legal_text.py` de los módulos tocados y `collect_reports.py
   --strict`. Los resultados, con sus totales, están en `docs/AUDIT_W5_ISD_PAZOS_2026-12-15.md`.
4. **Ningún módulo se declara `validado_aeat`.** Sigue faltando el contraste con el Manual Práctico o
   Renta WEB Open que exige `AGENTS.md` §3, y no se hace ninguna afirmación ante la AEAT.
5. **Aislamiento de roles.** La spec se escribe aquí (Planner); los módulos y sus tests de Coder se
   tocan en la misma rama con el contrato ya cerrado; los casos del Oracle se completan desde el texto
   y la spec, sin leer el código del Coder. Para esta revisión se lanzó un **Oracle ciego** que
   calculó desde el BOE los importes de los casos 1 a 4 y 14 y declaró la duda del negocio residual;
   el Coder no ajustó ningún esperado a una ejecución. `W5-ISD-02` sigue `pendiente` y el adaptador
   no se eleva a `auditado`: la firma exige un auditor de contrato nuevo, que esta rama no se
   atribuye.
