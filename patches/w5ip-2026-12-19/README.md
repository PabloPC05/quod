# W5-IP-01 / W5-IP-21 — la presunción de continuidad no se suma a la base

Serie de dos parches reproducibles y las pruebas que los respaldan. Verificados en una copia aislada
construida con los módulos reales de `auto/staging` de `dev-machine` (`e537d545`). Ningún módulo de
este repositorio cambia con ellos: los ficheros que tocan viven todavía en ramas de trabajo de
`dev-machine` y no en `main` ni en `auto/staging`.

## 1. Qué se entrega

| Fichero | Contenido |
| :--- | :--- |
| `01-modulos-presuncion-sin-doble-computo.patch` | `src/ip/2026/ip_taxable_event.catala_en.md` y `src/ip/2026/itsgf_taxable_event.catala_en.md`: `taxable_net_wealth` deja de sumar `presumed_assets_value` |
| `02-tests-presuncion-etiquetas.patch` | Los cuatro ficheros de pruebas de `src/ip/tests/`: expectativas, casos nuevos de regresión, nombres y prosa que describían la suma |

Aplícalos en orden sobre un árbol que lleve los módulos de `auto/staging` `e537d545`:

```bash
cd <árbol con los módulos de staging>
patch -p1 --dry-run < 01-modulos-presuncion-sin-doble-computo.patch
patch -p1 < 01-modulos-presuncion-sin-doble-computo.patch
patch -p1 < 02-tests-presuncion-etiquetas.patch
```

SHA-256 de los dos ficheros:

```text
a5dd10e1d9392e99bebba4926e149a12f3d83e3dc5a6d087315b5a36caf0fc1a  01-modulos-presuncion-sin-doble-computo.patch
d785ff8b59cce7313d8868dc09138a19a34eb284a97b7770b99dab499e1e4303  02-tests-presuncion-etiquetas.patch
```

## 2. De dónde salen los ficheros

- Módulos y pruebas: `dev-machine`, rama `auto/staging` = `e537d545` («fix(clerk): registrar
  Ip_assessment_regime y Ip_rights_and_options en ip_2026»), extraídos con `git show` selectivo en un
  temporal de este equipo. La rama no se ha modificado ni su árbol se ha republicado.
- `W5-IP-14` (art. 22): ramas `wave-2c/W5-IP-14/coder` = `caf6a112` y `wave-2c/W5-IP-14/oracle` =
  `111915d0`. Se usaron para la comprobación del §5 y **no** se tocan en esta serie.
- Texto fijado: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (commit
  `979d7f19896992b8cdc3244b906dec39297ad2f0`), art. 3, párr. 1 y 2 en la línea 118; art. 3.Uno y
  3.Tres de la Ley 38/2022 en `sources/ip_19_1991/2026/BOE-A-2022-22684.md`, líneas 288 y 296.

## 3. El defecto

Los dos módulos publicaban:

```catala
definition taxable_net_wealth equals net_wealth + presumed_assets_value
```

El art. 3, párr. 2 (y su gemelo del art. 3.Tres, párr. 2 de la Ley 38/2022) dice que los bienes y
derechos del devengo anterior «forman parte del patrimonio»: afirma su **pertenencia**, no manda
agregar su importe a un patrimonio ya cuantificado. Los bienes que forman parte del patrimonio ya
están dentro del patrimonio neto del párrafo 1 —su valor está en `net_wealth`—, así que sumarles el
histórico computa dos veces el mismo bien. En el ITSGF el defecto además mueve la sujeción: el umbral
del art. 3.Tres se mide sobre la base, de modo que un importe presumido podía convertir en sujeto a
quien no supera los 3.000.000 de euros.

El parche **no resuelve** la duda A-7 del ADR 055 (el uso que el Integrador haga de
`presumed_assets_value` para la base agregada del impuesto): la deja abierta y entrega las dos salidas
por separado, que es lo que el contrato congelado ofrece. Fundamento y alternativas en
`docs/ADR/063-cierre-a7-a9-y-divisor-art-4-8-2-c.md` §2.

## 4. Antes y después, con las pruebas de la serie

```bash
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk test --backend interpret --color=never \
  src/ip/tests/test_ip_taxable_event.catala_en.md \
  src/ip/tests/test_ip_taxable_event_oracle.catala_en.md \
  src/ip/tests/test_itsgf_taxable_event.catala_en.md \
  src/ip/tests/test_itsgf_taxable_event_oracle.catala_en.md
```

| Momento | Interpreted | Ficheros |
| :--- | :--- | :--- |
| Antes (módulos de `e537d545`, pruebas de la serie) | **48 / 68 pasan, 20 fallan** | `ip` 6/9, `ip_oracle` 9/15, `itsgf` 14/18, `itsgf_oracle` 19/26 |
| Después (módulos con el parche 01) | **68 / 68 pasan** | `interpret`, `ocaml`, `python` y `c`, los cuatro al 100 % |

Los cuatro backends se ejecutaron por separado (`--backend interpret`, `ocaml`, `python`, `c`).
`--backend all` no sirve en este entorno: incluye `java` y falla al compilar el runtime de Catala
(`FAILED: _build/libcatala/java/...`), un problema de la máquina y no del parche.

### 4.1 Los 20 escenarios que fallaban antes

«Obtenido» es lo que devolvía el módulo de `e537d545`; «esperado» es lo que fija el texto y lo que
asegura la prueba de la serie.

| Fichero | Escenario | Obtenido | Esperado |
| :--- | :--- | ---: | ---: |
| `test_ip_taxable_event` | `Test_Art3_Presuncion_Sin_Prueba` | $230,000.00 | $150,000.00 |
| `test_ip_taxable_event` | `Test_Art3_Presuncion_Con_Importe_Negativo` | -$234.56 | $1,000.00 |
| `test_ip_taxable_event` | `Test_Art3_Presuncion_Importe_Un_Centimo` | $0.01 | $0.00 |
| `test_ip_taxable_event_oracle` | `Test_W5IP01_Oracle_Prior_Cero_Mas_Un_Centimo` | $0.01 | $0.00 |
| `test_ip_taxable_event_oracle` | `Test_W5IP01_Oracle_Presuncion_Publica_Los_Bienes_Anteriores` | $150,000.00 | $100,000.00 |
| `test_ip_taxable_event_oracle` | `Test_W5IP01_Oracle_Neto_Negativo_Con_Presuncion` | $750,000.00 | -$250,000.00 |
| `test_ip_taxable_event_oracle` | `Test_W5IP01_Regresion_Presuncion_No_Suma` | $140,000.00 | $100,000.00 |
| `test_ip_taxable_event_oracle` | `Test_W5IP01_Regresion_Neto_Negativo_No_Se_Rescata` | $750,000.00 | -$250,000.00 |
| `test_ip_taxable_event_oracle` | `Test_W5IP01_Regresion_Presuncion_Sin_Neto` | $80,000.00 | $0.00 |
| `test_itsgf_taxable_event` | `Test_Art3_Tres_Presuncion_Completa_El_Umbral` | $3,000,000.00 | $2,999,999.99 |
| `test_itsgf_taxable_event` | `Test_Art3_Tres_Presuncion_Supera_El_Umbral` | $3,000,000.03 | $3,000,000.01 |
| `test_itsgf_taxable_event` | `Test_Art3_Tres_Presuncion_Sin_Prueba` | $3,700,000.00 | $3,500,000.00 |
| `test_itsgf_taxable_event` | `Test_Art3_Tres_Presuncion_Con_Importe_Negativo` | $2,998,765.45, umbral `false`, sujeto `false` | $3,000,000.01, umbral `true`, sujeto `true` |
| `test_itsgf_taxable_event_oracle` | `Test_W5IP21_Presuncion_Publica_Los_Bienes_Anteriores` | $1,500,000.00 | $1,000,000.00 |
| `test_itsgf_taxable_event_oracle` | `Test_W5IP21_Presuncion_No_Llega_Al_Umbral` | $3,000,000.00 | $2,600,000.00 |
| `test_itsgf_taxable_event_oracle` | `Test_W5IP21_Presuncion_No_Mueve_El_Umbral` | $3,000,000.01, umbral `true`, sujeto `true` | $2,600,000.00, umbral `false`, sujeto `false` |
| `test_itsgf_taxable_event_oracle` | `Test_W5IP21_Neto_Negativo_Con_Presuncion` | $750,000.00 | -$250,000.00 |
| `test_itsgf_taxable_event_oracle` | `Test_W5IP21_Regresion_Presuncion_No_Alcanza_El_Umbral` | $3,100,000.00, umbral `true`, sujeto `true` | $2,900,000.00, umbral `false`, sujeto `false` |
| `test_itsgf_taxable_event_oracle` | `Test_W5IP21_Regresion_Presuncion_Supera_El_Umbral_Por_Un_Centimo` | $3,500,000.01 | $3,000,000.01 |
| `test_itsgf_taxable_event_oracle` | `Test_W5IP21_Regresion_Umbral_Exacto_Con_Presuncion` | $3,400,000.00, umbral `true`, sujeto `true` | $3,000,000.00, umbral `false`, sujeto `false` |

Los escenarios `Test_W5IP01_Regresion_*` y `Test_W5IP21_Regresion_*` son los ocho casos nuevos que
añade el parche 02 (`## 8` del Oracle del IP y `## 11` del Oracle del ITSGF): no existían en `e537d545`
y fallan contra el módulo sin parche, que es lo que se busca de una regresión.

## 5. W5-IP-14 (art. 22 LIP): no hay parche de código, y por qué

El bloqueo de `W5-IP-14` no es un defecto de cálculo. El Coder (`caf6a112`) implementa
`acquired_intangible_rights_value = if rights_affected_to_business then $0.00 else acquisition_value`,
y su fichero de pruebas ya fija la rama afecta en cinco escenarios —`$50,000.00`, `$0.00`, `$0.01` y
`$1,000,000.00` afectos, más el control de `$50,000.00` no afecto—; el Oracle (`111915d0`) retiró los
suyos y cerró el punto con `needs_adr: true`, argumentando que el importe del derecho afecto no se
deduce del BOE con la interfaz congelada. Las dos posiciones se sostienen y la diferencia es jurídica,
no técnica: por eso esta serie no toca ninguno de los tres ficheros.

Lo que sí se ha comprobado, como control negativo, es que las pruebas existentes no son vacuas:
sustituyendo la rama afecta por `acquisition_value` en una copia desechable, fallan tres de las cinco
del Coder (`Test_W5IP14_Art22_Afecto_Regla_Art11`, `…_Afecto_Adquisicion_Un_Centimo`,
`…_Afecto_Valor_Alto`) y el Oracle sigue pasando entero, porque no afirma nada sobre esa rama. El
$0.00 no es una lectura del art. 11 —ni su párrafo primero ni el tercero contienen un cero—: es la
convención de contrato que declara que rige el art. 11 y que el importe se toma de
`IpBusinessAssetsValue` (`W5-IP-08`). Su ratificación es la enmienda del Planner o del ADR 063 §4; sin
ella, `W5-IP-14` sigue sin poder pasar de `auditado`.

## 6. Número del ADR

El ADR de esta propuesta es el **063**, no el 056 con que se redactó: en las refs publicadas de
`dev-machine`, el 056 es `docs/ADR/056-linea-lg19-grafo-de-citas-y-remisiones.md` (ramas `feat/lg19-*`
y `feat/inv19-*`), y el 057, 058, 059, 060 (dos ficheros distintos), 061 y 062 están tomados por otras
líneas de trabajo. El máximo de todas las refs es 062, así que la propuesta se ha renumerado al
**063** y las pruebas y el módulo citan `docs/ADR/063-cierre-a7-a9-y-divisor-art-4-8-2-c.md`.

## 7. Límites de esta verificación

- **No está validado, ni auditado, ni ratificado.** Lo que hay es una ejecución reproducible en una
  copia aislada y un ADR propuesto. La duda A-7 sigue abierta y `W5-IP-01` y `W5-IP-21` siguen
  bloqueados para `auditado`.
- **La copia de verificación no es el árbol de `dev-machine`.** Se compuso con `git show` de los
  ficheros necesarios, un `clerk.toml` que declara los 19 módulos de `ip_2026` de `e537d545` más
  `Ip_concessions_and_intangible_rights` (que solo existe en las ramas de `W5-IP-14`), y los tests de
  esos módulos. No se ejecutó `check_repo.py` sobre ella, porque no es un checkout: la comprobación de
  rutas y de contratos se hizo sobre este repositorio.
- **`--backend all` no es utilizable aquí** por la compilación `java` del runtime de Catala. Los cuatro
  backends restantes se ejecutaron uno a uno, al 100 %.
- **Los parches se aplican solo a un árbol que lleve los módulos de `e537d545`.** No se han probado
  contra otra versión de esos dos módulos ni contra `main`.
