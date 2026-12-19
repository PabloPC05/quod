# `lg_auditoria` — segunda ronda: inmutabilidad, evidencia ubicable y falsos respaldos

Segunda revisión de `scripts/lg_auditoria.py` (auditoría de divergencias fuente ↔ Catala, línea
LG19, rol 3 de `AGENTS.md` §2). La primera ronda dejó el contrato, las dos clases de error y los
indicios; esta ronda corrige los tres defectos que sobrevivieron a esa batería y fija con tests lo
que hasta ahora solo estaba prometido en la documentación.

| Dato | Valor |
| :--- | :--- |
| Base verificada | `ef1140a1` = `origin/feat/lg19-integracion` = *merge-base* de la rama |
| Rama | `feat/lg19-r2-auditoria` (worktree propio, sin tocar `sources/`, `src/`, colas reales) |
| Ficheros | `scripts/lg_auditoria.py`, `tests/normative/test_lg_auditoria_r2.py`, `docs/lg_auditoria_r2.md`, `docs/lg_auditoria.md` |
| Tests | 45 de la primera ronda + 19 nuevos = 64, `unittest`, offline, sin Catala |
| Hallazgos de esta ronda | 3 defectos corregidos y 2 señales falsas eliminadas; 12 de los 17 tests que no dependen del determinismo fallaban en la base |

## 1. Defectos corregidos

### 1.1. El evento compartía el `payload` anidado del hallazgo

`_evento()` copiaba el `payload` con `dict(...)`, una copia **superficial**: `payload.valores`,
`payload.apartados` y las listas de `claves_citadas` eran los mismos objetos que el `Hallazgo`
interno. Cualquier consumidor de la línea que normalice o mute un evento (el integrador reordena y
compara eventos) podía corromper otro evento del mismo lote o una estructura interna.

- Arreglo: `copy.deepcopy(hallazgo.payload)` y copia de la lista de `evidence`; el contrato de
  inmutabilidad queda escrito en `docs/lg_auditoria.md` §1.
- Test rojo en la base: `test_el_evento_no_comparte_el_payload_anidado_del_hallazgo` (mutaba
  `payload.valores` del evento y el `payload` del hallazgo cambiaba con él).
- Guardas añadidas: `run()` no toca los eventos que ya había en la lista (ni sus anidados),
  `auditar()` no muta la lista de rutas y dos eventos de una misma auditoría no comparten ningún
  `dict`/`list`.

### 1.2. Evidencia que no se podía comprobar

Tres formas de evidencia no cumplían lo que la tabla del contrato promete
(`ruta:línea: «fragmento»` de un texto que está en el fichero):

| Evidencia | Antes | Ahora |
| :--- | :--- | :--- |
| `cita_sin_fuente` | `src/…/modulo.catala_en.md: citas sin fuente fijada` (sin línea) | una evidencia por cita no resuelta, con su línea y el texto de la cita; `claves_citadas` solo lleva las que fallan (antes listaba también las resueltas) |
| `escala_tramos_distintos` / `escala_divergente` | `…:LÍNEA DEL ENCABEZADO: «Artículo 63…»` y `escala con 5 tramos` (frase inventada) | la línea de la fila de la tabla con el texto de la fila, y la línea del código del tramo |
| `redondeo_encadenado` | `…:LÍNEA: «nombre: definition nombre equals base * coef * 85%»` (frase inventada) | la línea del producto encadenado con el texto tal cual está escrito |

Y el defecto de fondo del **origen `fichero:línea`**: todos los hechos de un apartado se
publicaban con la **primera** línea del párrafo, no con la línea en la que está escrito el importe,
el tipo, la edad, la fecha o el plazo. Un párrafo de cinco líneas mandaba al auditor a mirar la
línea equivocada.

- Arreglo: `Apartado` guarda ahora el mapa `(desplazamiento, línea)` de su texto unido
  (`_unir_lineas`, `_coser_cifras`, `_linea_en`) y las filas de tabla guardan su propia línea; el
  hecho nace con la línea exacta. Las sustituciones de cifras partidas por el salto de línea
  (`8. 000` → `8.000`) arrastran el mapa, así que la línea sigue siendo la del número.
- Medición en la base: de las 860 evidencias de hallazgos, **157 citaban una línea en la que el
  fragmento no está escrito**. Hoy: **0 de 860**. Las 305 restantes son del evento `cobertura`, un
  agregado del módulo que por diseño no tiene línea.
- Tests rojos en la base: `test_la_evidencia_de_la_fuente_apunta_a_la_linea_del_importe`,
  `test_la_evidencia_de_una_fila_de_tabla_apunta_a_su_fila`,
  `test_la_cita_sin_fuente_cita_la_linea_de_la_cita`,
  `test_el_producto_encadenado_cita_la_linea_del_codigo` y
  `test_toda_evidencia_lleva_fichero_linea_y_fragmento_escrito` (invariante sobre un repo de
  mentira completo).

### 1.3. Falsos respaldos

Tres respaldos emparejaban por **número** y no por **hecho**, y silenciaban hallazgos reales:

| Falso respaldo | Antes | Ahora |
| :--- | :--- | :--- |
| Un `5%` del módulo respaldaba el plazo de «cinco períodos impositivos» | `_numero_en_region` comparaba el número contra **cualquier** hecho del código (`hecho.texto` del `5%` contiene un `5`) y además tenía una rama muerta que buscaba la palabra inglesa dentro del número de línea | `_plazo_en_codigo`: solo un importe, un umbral, una edad o un identificador que nombre el número **con su unidad** (`leased_to_non_relatives_for_five_years`, `period_5`). El conjunto se calcula una vez por región (`Region.numeros_con_unidad`) |
| Una fecha sin respaldo quedaba tapada por otra fecha del módulo que sí estaba en el artículo | `fecha_sin_respaldo` se emitía solo si **ninguna** fecha del código estaba en la fuente, y su evidencia citaba la primera fecha (a veces la respaldada) | se compara fecha a fecha: se denuncian solo las que faltan, con su línea, y `valores.catala` lista solo esas |
| La cobertura daba por «conciliado» un importe del BOE que el código solo escribe como porcentaje | `_cobertura_apartados` comparaba valores sin mirar la naturaleza (`hecho.valor in valores_codigo`) | `_hecho_conciliado` empareja importe↔importe/umbral, tasa↔tasa, edad↔edad/umbral, fecha↔fecha y plazo con la regla de arriba |

- Tests rojos en la base: `test_un_porcentaje_no_respalda_un_plazo`,
  `test_una_fecha_sin_respaldo_no_se_tapa_con_otra_que_si_lo_esta`,
  `test_la_cobertura_no_concilia_un_importe_con_un_porcentaje` y
  `test_un_identificador_con_unidad_si_respalda_el_plazo` (la otra cara: un plazo modelado por su
  identificador deja de ser un hallazgo).
- La regla de identificadores exige la unidad a propósito: sin ella, `art_23_2_b_4_young_tenant`
  «respaldaba» un plazo de cuatro años con el número del artículo. Se midió: con la regla laxa
  desaparecían 10 hallazgos de plazo, 7 de ellos por números de artículo.

### 1.4. Excepción declarada antes del primer hecho

`excepcion_no_modelada` solo miraba si la línea `exception` caía **dentro** de la región de código
del artículo, y la región empieza en la primera línea con hechos: un módulo que declara sus
`label`/`exception` al principio del scope (orden legítimo en Catala) aparecía como si no hubiera
modelado la excepción.

- Arreglo: `Modulo.excepciones` guarda también el scope de cada `exception`, y cuenta la que está
  en la región del precepto **o** en el scope en el que empieza su código. El scope de otro bloque
  del mismo módulo no la respalda: era el modo de silenciar el hallazgo.
- Tests: `test_la_excepcion_al_principio_del_scope_cuenta_como_modelada` (rojo en la base) y
  `test_la_excepcion_de_otro_scope_no_cuenta` (guarda del sentido contrario).
- Efecto medido en el corpus: 15 → 13 `excepcion_no_modelada` (dos falsos positivos menos; la
  regla estricta mantiene un caso que la variante laxa tapaba).

## 2. Lo que sigue siendo una duda

Ningún arreglo cambia una severidad: todo lo nuevo sigue siendo `indicio` con
`review_required: true` y `error` se reserva para la contradicción demostrada por valor. La clase
`TestCasosInciertos` lo fija: los tres hallazgos que esta ronda destapa (plazo, fecha y excepción)
salen como revisión, no como acusación, y el recuento global sigue en **cero errores**.

## 3. Medición antes y después

Corpus completo (`src/`, 305 módulos con fuente resuelta), sin red y sin Catala:

| Métrica | Base `ef1140a1` | Esta rama |
| :--- | ---: | ---: |
| Eventos | 885 | 880 |
| Hallazgos | 579 | 574 |
| `indicio` / `info` / `error` | 405 / 174 / 0 | 400 / 174 / 0 |
| Evidencias de hallazgo sin formato `ruta:línea: «fragmento»` | 309 (18 de hallazgos) | 0 (305 son del evento `cobertura`, sin línea por diseño) |
| Evidencias de hallazgo con el fragmento fuera de la línea citada | 157 de 860 | 0 de 860 |
| `plazo_no_modelado` | 56 | 53 |
| `excepcion_no_modelada` | 15 | 13 |
| Apartados `conciliado` / `parcial` / `sin_respaldo` / `sin_hechos` | 205 / 2736 / 1519 / 796 | 199 / 2644 / 1617 / 796 |
| Tiempo de la auditoría completa | ~8 s | ~9 s |
| JSON idéntico con `PYTHONHASHSEED` 0, 7 y 12345 | sí | sí (`sha256` igual en las tres) |

La cobertura baja porque deja de emparejar magnitudes distintas: 93 apartados que figuraban como
«conciliados» por un número coincidente pasan a `parcial` o `sin_respaldo`. Es un recuento más
honesto, no una regresión del código auditado.

## 4. Verificación ejecutada

```bash
python3 -m unittest tests.normative.test_lg_auditoria tests.normative.test_lg_auditoria_r2   # 64 OK
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"                            # suite de la línea
python3 scripts/lg_auditoria.py --json --compact | sha256sum                                 # determinista
```

Los 19 tests nuevos se corrieron también **contra la base** (`git show ef1140a1:scripts/lg_auditoria.py`)
para comprobar que no son decorativos: 12 de los 17 que no dependen del determinismo fallan en la
base y pasan en esta rama. Los 5 restantes son guardas de contrato (inmutabilidad del llamador,
contenedores compartidos, lista de rutas, excepción de otro scope y el propio determinismo), que
deben pasar en las dos versiones.

Comprobación de la evidencia sobre el corpus real (invariante de la clase `TestEvidencia`
repetida a mano con un script temporal, no versionado): 860 evidencias de hallazgo, todas con
`ruta:línea: «fragmento»`, todas con la línea dentro del fichero y el fragmento escrito en ella
(comparación sin espacios ni énfasis Markdown, que es como se lee).

## 5. Límites que quedan

- **El respaldo por identificador es una heurística**: exige el número y una unidad de tiempo en el
  mismo identificador. Un plazo modelado como `definition term equals 5` (sin unidad en el nombre y
  sin comparación) sigue apareciendo como `plazo_no_modelado`: es una duda, no una acusación.
- **La región de código no se parte por scope.** Un módulo que implementa el mismo artículo en dos
  scopes sigue siendo una sola región; la excepción se ata al scope en el que empieza el código del
  artículo, y una `exception` del segundo scope se publica como indicio para que la lea el auditor.
- **La cobertura es un cociente de números repetidos**, no de conceptos: ahora distingue
  naturalezas, pero sigue sin saber si el código calcula el importe en otro módulo.
- **`cobertura` y `resumen` no llevan línea** en su evidencia: son agregados del módulo, no hechos
  de un precepto, y así está declarado en el contrato.
- **Pendiente de la integración:** el paso de alcance de `.github/workflows/legalize.yml` solo
  admite `tests/normative/test_lg_[a-z]+\.py` y `docs/lg_[a-z]+\.md`, sin sufijo `_r2`. Los
  ficheros de esta ronda llevan el nombre que pide el ticket
  (`test_lg_auditoria_r2.py`, `lg_auditoria_r2.md`) y el patrón hay que ampliarlo **una vez** en la
  rama de integración para las seis rondas, en lugar de debilitarlo por rama. Mientras no se
  amplíe, la suite LG19 los ejecuta (`unittest discover` los encuentra), pero el paso de alcance
  los marcaría como ajenos a la línea.
- **No hay puerta de CI nueva**: el auditor no se engancha a `check_repo.py`, como en la primera
  ronda, porque sigue siendo una herramienta de revisión y no un umbral.
