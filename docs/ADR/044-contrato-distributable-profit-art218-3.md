# ADR-044: el contrato de `distributable_profit` en el art. 218.3 — la reserva legal no se detrae dos veces

- **Fecha:** 2026-12-15
- **Estado:** Aceptado y aplicado en esta misma rama (`review/lsc-remuneration-20261215`). El §3.2 de
  `docs/AUDIT_W4-LSC_2026-12-15.md` dejó `W4-LSC-06` excluido porque la reparación «es decisión de
  ADR, no del Coder»; este ADR toma la decisión, la aplica y actualiza la cobertura.
- **Artículos afectados:** LSC art. 218.3 (`:2309`), con el art. 273.2 (`:3129`) y el art. 274.1
  (`:3149`) como preceptos que fijan el importe que el otro consume.
- **Módulos:** `src/lsc/2026/lsc_profit_sharing_remuneration.catala_en.md`
  (`Lsc_profit_sharing_remuneration`, W4-LSC-06) y, como productor del dato que se cita,
  `src/lsc/2026/lsc_dividend_distribution.catala_en.md` (`Lsc_dividend_distribution`, W4-LSC-03).
  **El segundo no se toca**: la corrección es del consumidor.
- **Recongelación:** `docs/wave4_backlog/lsc.json`, ticket `W4-LSC-06`
  (`catala_metadata_sha256` de `ffaee9e695e02cb017e1030100b61bca7d939251f252bb3a79eab7d42833674f` a
  `492ca102e92e27acc0620b361cc8044a948d9a3e9e06815f4a5b7e9aa761dda4`), un `consumes` menos
  (`legal_reserve_endowment`) y la unión de `planner_freeze`
  (`46615805a2c091e495c550d80fc0f0f375262e706d1021a0c4236b3e1482545e` →
  `1abe22c5ca66b3bf27071fb83038133fbeaef290125ad8177a408cee5737a185`, `frozen_at: 2026-12-15`).
- **Fuentes:**
  - LSC (`legalize-es`) fijada en `sources/MANIFEST.json` como `LSC_1_2010` (`BOE-A-2010-10544`,
    commit `71d07b76177e89a689b272407a8a08ec108cd77c`, SHA-256
    `69aaac37f3610071f461efe320e32fba1531b6ee68a1ec0145dbc00535e8c207`, 734.540 bytes). Todas las
    citas están comprobadas contra `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` y se dan por línea
    (`:NNNN`).
  - `docs/ADR/020-dudas-planner-lsc.md` §8 («beneficios repartibles entre los socios» del art. 218.2 es
    el máximo distribuible del art. 273.2) y §7 (el módulo publica importes y hechos, no la
    calificación fiscal).
  - `docs/ADR/030-arbitraje-lsc.md` §6.2 y §6.3 (el exceso del art. 219 es aritmético; el suelo `$0` de
    la cadena del art. 218.3 recae sobre la detracción y no sobre el remanente) y §8.6 (la
    recongelación anterior del mismo ticket, que solo cambió comentarios).
  - `docs/ADR/003-convenciones-de-modelado.md` §3.c.2 (el importe legal se declara en `money`) y §4.4
    (los datos fuera de dominio se publican tal cual).
  - `docs/AUDIT_W4-LSC_2026-12-15.md` §3.2, con el caso discriminante del informe.
  - `src/lsc/2026/lsc_dividend_distribution.catala_en.md`: `profit_after_legal_reserve` y
    `distributable_profit` (las dos definiciones que fijan qué significa el dato consumido).

## 1. La pregunta

`docs/wave4_backlog/lsc.json` (W4-LSC-06, `consumes`) definía `distributable_profit` como «“Beneficios
repartibles entre los socios” (art. 218.2), que son los que admite el art. 273.2 y publica
`LscDividendDistributionLimit.distributable_profit` (W4-LSC-03)» y, en la misma lista, recibía
`legal_reserve_endowment` como «atención de la reserva legal del art. 218.3, que es la dotación del
art. 274.1 (W4-LSC-02)».

El máximo distribuible que publica W4-LSC-03 **ya viene neto de esa dotación**:

```catala
# src/lsc/2026/lsc_dividend_distribution.catala_en.md
definition profit_after_legal_reserve equals
  profit_of_the_year - legal_reserve_endowment

definition distributable_profit equals
  Money.max of $0,
    (Money.min of (distributable_reserves_and_profit, net_assets_room_for_distribution))
```

y la rama de la sociedad anónima del art. 218.3 restaba la misma cifra otra vez:

```catala
# antes de este ADR, lsc_profit_sharing_remuneration.catala_en.md
definition profit_available_for_sharing equals
  if is_limited_liability_company then distributable_profit
  else distributable_profit - legal_reserve_endowment - statutory_reserve_endowment - priority_dividend_amount
```

Con eso el mismo campo significaba dos cosas según el tipo social: en la limitada era un importe neto
de la reserva legal y en la anónima se trataba como si fuera bruto. La pregunta no es de aritmética
sino de contrato: **¿qué importe entra por `distributable_profit` y qué atenciones quedan por cubrir
en este módulo?**

## 2. El texto

> «3. En la sociedad anónima, la participación solo podrá ser detraída de los beneficios líquidos y
> después de estar cubiertas las atenciones de la reserva legal y de la estatutaria y de haberse
> reconocido a los accionistas un dividendo del cuatro por ciento del valor nominal de las acciones o
> el tipo más alto que los estatutos hayan establecido.» (art. 218.3, `:2309`)

> «2. En la sociedad de responsabilidad limitada, el porcentaje máximo de participación en ningún caso
> podrá ser superior al diez por ciento de los beneficios repartibles entre los socios.» (art. 218.2,
> `:2307`)

> «2. Una vez cubiertas las atenciones previstas por la ley o los estatutos, sólo podrán repartirse
> dividendos con cargo al beneficio del ejercicio, o a reservas de libre disposición, si el valor del
> patrimonio neto no es o, a consecuencia del reparto, no resulta ser inferior al capital social. A
> estos efectos, los beneficios imputados directamente al patrimonio neto no podrán ser objeto de
> distribución, directa ni indirecta.» (art. 273.2, `:3129`)

> «1. En todo caso, una cifra igual al diez por ciento del beneficio del ejercicio se destinará a la
> reserva legal hasta que esta alcance, al menos, el veinte por ciento del capital social.» (art.
> 274.1, `:3149`)

## 3. Decisión

### 3.1. `distributable_profit` es el máximo distribuible del art. 273.2, ya neto de la dotación de la reserva legal

El art. 273.2 condiciona el reparto a que estén «cubiertas las atenciones previstas por la ley o los
estatutos»: la primera de ellas es la dotación de la reserva legal del art. 274.1. El importe que
publica W4-LSC-03 sale de restar esa dotación del resultado del ejercicio, y por eso es el único
candidato a «los beneficios repartibles entre los socios» del art. 218.2 (ADR 020 §8) y a «los
beneficios líquidos» que el art. 218.3 nombra como base de la detracción. Llamar «beneficios líquidos»
al resultado antes de atenciones permitiría repartir por la vía del art. 218 lo que el art. 273
prohíbe.

### 3.2. En la cadena del art. 218.3 solo quedan por cubrir la reserva estatutaria y el dividendo preferente

De las tres atenciones que enumera el art. 218.3 —reserva legal, reserva estatutaria y dividendo
preferente— la primera ya está consumida dentro de `distributable_profit`. Las otras dos no lo están:
W4-LSC-03 no recibe la reserva estatutaria (ADR 020 §8 y el contrato congelado de su ticket) y el
dividendo preferente es un importe que este módulo calcula. Por eso la base queda:

```
profit_available_for_sharing = distributable_profit − statutory_reserve_endowment − priority_dividend_amount
```

en la sociedad anónima, y `distributable_profit` a secas en la limitada (art. 218.2, sin atenciones
previas). La cadena sigue siendo la del art. 218.3, leída en el orden del precepto, y el suelo `$0`
sigue recayendo sobre la detracción y no sobre el remanente (ADR 030 §6.3): este ADR no cambia esa
lectura ni ningún otro valor esperado que no sea la segunda resta.

### 3.3. El caso discriminante

Sociedad anónima sin reserva estatutaria y sin dividendo preferente (valor nominal `$0.00` o tipo
efectivo nulo), participación del `10 %`:

| Magnitud | Valor |
| :--- | ---: |
| `profit_of_the_year` | `$100,000.00` |
| `legal_reserve_endowment` (art. 274.1, W4-LSC-02) | `$10,000.00` |
| `distributable_profit` (art. 273.2, W4-LSC-03) | `$90,000.00` |
| base antes de este ADR (restaba otra vez la reserva) | `$80,000.00` |
| participación del 10 % antes de este ADR | `$8,000.00` |
| base con este ADR | `$90,000.00` |
| participación del 10 % con este ADR | **`$9,000.00`** |

La sociedad anónima quedaba con `$1,000.00` menos de la retribución que el art. 218.3 permite. El caso
está en `src/lsc/tests/test_lsc_profit_sharing_remuneration.catala_en.md`
(`Test_Profit_Sharing_Amount_Legal_Reserve_Already_Deducted`) y el mismo efecto se ve en los casos de
la anónima del Oracle, cuyos esperados se han recalculado a mano (§5).

### 3.4. La entrada `legal_reserve_endowment` se retira de `LscDirectorProfitSharingAmount`

Quitar la segunda resta deja la entrada sin ningún uso. Un `input` que ninguna definición lee es un
campo inerte: el llamador cree que alimenta el cálculo y no lo alimenta, y `clerk typecheck` lo señala
con el aviso «Unused variable» —el mismo síntoma que el §6.1 del informe de auditoría usa como prueba
mecánica del defecto de `W4-LSC-05`—. La alternativa (dejarlo declarado y documentar que no se lee) es
la que el ADR 030 §5.2.3 aceptó para un booleano de otro ticket, pero aquí no hay ningún hecho del
precepto que perder: la atención de la reserva legal no desaparece del modelo, entra por
`distributable_profit`, que es donde el art. 273.2 la coloca. Se retira, por tanto, del `consumes` y de
la `catala-metadata`, y el ticket se recongela.

## 4. Lo que este ADR no decide

1. **No toca W4-LSC-03.** El productor del dato no cambia: `distributable_profit` sigue siendo el
   máximo distribuible del art. 273.2. La corrección es del consumidor.
2. **No decide si «beneficios líquidos» incluye las reservas de libre disposición**, que
   `distributable_profit` suma a la base del reparto. El art. 218.3 no nombra las reservas y el
   fragmento congelado alimenta la entrada con el máximo distribuible del art. 273.2, que sí las
   incluye; queda registrado como límite de lectura, sin caso que dependa de ello.
3. **No reabre W4-LSC-02** ni el techo alcanzable de la reserva legal: el importe de la dotación es el
   que publica W4-LSC-02 y este módulo no lo recalcula ni lo comprueba.
4. **No toca W4-LSC-08** ni la rama `fix/lsc-segunda-pasada-20261215`.
5. **No cambia el suelo `$0`** de la cadena: sigue sobre `profit_sharing_amount` (ADR 030 §6.3).

## 5. Aplicación

1. **Módulo.** `profit_available_for_sharing` pierde `legal_reserve_endowment` en la rama de la
   anónima; el comentario de la definición, el §3, el §5 y el §6 del fichero citan el art. 273.2 y este
   ADR, y el bloque `catala-metadata` pierde la entrada.
2. **Tests del Coder** (`test_lsc_profit_sharing_remuneration.catala_en.md`): desaparece la definición
   de la entrada retirada; se recalcula a mano el esperado de `Test_Profit_Sharing_Amount_Reserves_Covered`
   (`$310.00` → `$410.00`: `$5,000.00 − $500.00 − $400.00 = $4,100.00` y el 10 % de ahí), se resiembra
   la atención estatutaria de `Test_Profit_Sharing_Amount_Reserves_Exhaust_Profit`
   (`$400.00` → `$1,000.00`, para que el remanente siga siendo negativo: `$1,000.00 − $1,000.00 −
   $40.00 = −$40.00`, participación `$0.00`) y se añade el caso del §3.3.
3. **Tests del Oracle** (`test_lsc_profit_sharing_remuneration_oracle.catala_en.md`): solo el cableado
   de la entrada retirada y los esperados que dependían de la segunda resta, recalculados desde el
   texto: los cinco casos del dividendo preferente del §3.2 pasan de `$4,150.00`, `$4,150.00`,
   `$4,125.00`, `$4,150.00` y `$4,100.00` a `$4,650.00`, `$4,650.00`, `$4,625.00`, `$4,650.00` y
   `$4,600.00`; los cuatro casos de la frontera del `$0` del §3.5 se resiembran con el máximo
   distribuible que deja la base en `$0.00`, `$0.50`, `$0.10` y `−$0.01` una vez restada solo la
   atención estatutaria (`$7,000.00`, `$7,000.50`, `$7,000.10` y `$6,999.99` en lugar de `$17,000.00`,
   `$17,000.50`, `$17,000.10` y `$16,999.99`), y la atención estatutaria de
   `…_Sa_Reserves_Exceed_Profit` pasa de `$4,000.00` a `$9,000.00` para que siga superando, con el
   dividendo, los beneficios líquidos. Ningún otro esperado cambia.
4. **Número de casos:** el fichero del Coder pasa de 29 a 30 `#[test]`; el del Oracle sigue con 41.
5. **Verificación independiente.** Los esperados se han recalculado con la cadena del §3 aplicada a
   mano sobre cada caso de los dos ficheros (`max(4 %, tipo estatutario)` sobre el valor nominal, la
   única resta de la atención estatutaria y del dividendo, y el producto final con un solo redondeo),
   sin ejecutar el módulo para obtenerlos.

## 6. Riesgo asumido

1. **La lectura de «beneficios líquidos»** como el máximo distribuible del art. 273.2 viene del ADR 020
   §8 y del fragmento congelado, no de una definición del art. 218.3. Si una consulta vinculante de la
   DGT fijara que la base del art. 218.3 es el resultado del ejercicio antes de atenciones, habría que
   redefinir la entrada y recongelar W4-LSC-03 y W4-LSC-06 a la vez.
2. **La reserva estatutaria sigue entrando como atención** y no está dentro del máximo distribuible: es
   la lectura del ADR 020 §8 y deja el doble cómputo solo en la reserva legal, que es el que el texto
   del art. 274.1 permite localizar sin ambigüedad.
3. **`auditado` no es exactitud fiscal.** Este ADR no acredita nada frente a la AEAT: no hay contraste
   con el Manual Práctico ni con Renta WEB Open, y GitHub Actions sigue bloqueado por facturación.
