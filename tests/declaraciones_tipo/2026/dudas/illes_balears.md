# Dudas — Illes Balears (declaraciones tipo 2026, formato v2)

Fuente única: `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (Decreto Legislativo 1/2014, de 6 de junio,
Texto Refundido de las disposiciones legales de las Illes Balears en materia de tributos cedidos; id de fuente
`illes_balears` en `fuentes.json`, SHA-256 `5d83b579…43c1`, fijado con `last_updated` 2026-06-14).

Convención de importes: céntimos (100 céntimos = 1 €). Las lecturas adoptadas («primarias») están marcadas en
el paso correspondiente de cada JSON; las alternativas se cuantifican aquí. Ninguna ambigüedad se ha resuelto
en silencio. Este archivo no edita `DUDAS.md` ni `README.md` (lo hacen otros agentes en paralelo).

## Vigencia de la redacción aplicada en 2026

- El snapshot fijado (`last_updated` 2026-06-14, actualizado en origen el 2026-07-24) incorpora la Ley 4/2026,
  de 11 de junio (que modifica, entre otros, los arts. 3 bis.3, 6 ter.1 y 6 quater.1) y el Decreto-ley 1/2026,
  de 1 de abril (arts. 3 quater y 3 quinquies). No contiene ninguna nota «Téngase en cuenta» con efectos
  1-1-2027 en el capítulo del IRPF (arts. 1 a 7 ter), a diferencia de otras comunidades: la redacción que rige
  en 2026 es la transcrita.
- El art. 3 quater está redactado expresamente «Para el ejercicio fiscal de 2026».
- **Riesgo de cobertura (no es una lectura):** normas autonómicas posteriores al 2026-06-14 con efectos en 2026
  no constan en `sources/`. Efecto en euros: no cuantificable con la información disponible.
- Comprobación del método de escala: en todas las bases de esta comunidad (P1 a P8, mínimas incluidas) el método
  de la cuota publicada y el acumulativo desde los tipos dan el **mismo resultado (0 céntimos de diferencia)**,
  a diferencia de los casos de ±1 céntimo documentados para Madrid en el `README.md`.

## 1. Art. 6 ter.4: prorrateo al 50 % de la deducción por nacimiento en familia monoparental (P4) — 45.000 céntimos

**Texto literal (art. 6 ter.4 DL 1/2014):** «Cuando concurran dos progenitores con derecho ambos o solo uno de
ellos a la deducción, y no opten por la tributación conjunta entre ellos, el importe de la deducción que
corresponda a cada uno de los que tienen derecho a la deducción será del 50% de este importe».

**Lecturas (P4: madre soltera, hijo nacido el 15-03-2026, «el otro progenitor no consta»):**
- **A (primaria): no concurren dos progenitores** en la declaración (familia monoparental; el otro progenitor no
  consta, no convive y no ejercita derecho alguno), por lo que el ap. 4 no se activa y se aplica el importe
  íntegro: **90.000 céntimos** (900 € por el primer hijo, art. 6 ter.1.a)).
- **B: lectura literal extensa del «o solo uno de ellos»**: si dos progenitores existen y solo uno tiene derecho,
  el que lo tiene aplicaría el 50 %: **45.000 céntimos**.

**Efecto en euros:** la lectura B reduciría la deducción en **45.000 céntimos** en P4-IB, pero por la insuficiencia
de cuota documentada en la duda 4 el efecto neto sobre la cuota diferencial es de **30.660 céntimos**: con
45.000 + 72.000 = 117.000 de deducciones frente a una cuota íntegra autonómica de 147.660, la cuota líquida
autonómica pasaría de 0 a 30.660 y la cuota diferencial de −318.396 a **−287.736** (detalle en la duda 4).

**Lectura adoptada:** A, marcada en el paso `ib_6ter_nacimiento` (requisito `nota_prorrateo`).

## 2. Art. 6 bis.5: días de prorrateo del límite por nacimiento durante el año (P4) — 247 céntimos

**Texto literal (art. 6 bis.5 DL 1/2014):** «También se tiene que prorratear de la misma forma el límite máximo
de la deducción si los descendientes han nacido o han sido adoptados a lo largo del año», remitiendo al
prorrateo «por la suma del número de días en qué los descendientes o acogidos hayan sido menores de seis años
durante el año natural».

**Lecturas (hijo nacido el 15-03-2026; límite del ap. 6: 900 €):**
- **A (primaria): 292 días** (del 15-03 al 31-12-2026, ambos inclusive: el menor lo es desde el momento del
  nacimiento): 900 € × 292/365 = **720,00 € exactos → 72.000 céntimos**.
- **B: 291 días** (excluyendo el día del nacimiento): 900 € × 291/365 = 717,53 € → **71.753 céntimos**.

**Efecto en euros:** **247 céntimos** de deducción (con insuficiencia de cuota, véase la duda 4: el exceso se
pierde de todos modos, por lo que el efecto neto sobre la cuota diferencial de 2026 es 0 céntimos; la diferencia
solo sería relevante si la cuota bastara).

**Lectura adoptada:** A (parámetro inline `ib_6bis_dias_menor6` = 292 en P4-IB).

## 3. Art. 6 ter.3.b): límites de BI literales invertidos (52.800 € individual / 84.480 € conjunta) — 0 céntimos en esta tanda

**Texto literal (art. 6 ter.3.b) DL 1/2014):** «Que la base imponible total no supere el importe de 52.800 euros
en el caso de tributación individual y de 84.480 euros en el de tributación conjunta». El patrón habitual de los
demás artículos del DL 1/2014 (arts. 3, 3 bis, 4, 4 bis, 6, 6 bis, 6 quater) es 33.000 € individual / 52.800 €
conjunta: aquí aparece invertido (52.800 individual / 84.480 conjunta), lo que sugiere un error de redacción.

**Lecturas:**
- **A (primaria): literal** (52.800 € individual / 84.480 € conjunta).
- **B: patrón habitual** (33.000 € individual / 52.800 € conjunta), por remisión sistemática.

**Efecto en euros:** **0 céntimos en esta tanda**: la única declaración que ejercita el art. 6 ter es P4-IB, con
BI total de 22.638,47 €, inferior a ambos límites bajo cualquier lectura. Si un perfil con BI entre 33.000 € y
52.800 € ejercitara la deducción, las lecturas diferirían.

**Lectura adoptada:** A (parámetro `ib_6ter_bi_max_ind` = 5.280.000 con la advertencia en su `articulo`).

## 4. Insuficiencia de cuota íntegra autonómica en P4-IB y orden de aplicación (arts. 6 ter.7 y 77.2 LIRPF) — 0 céntimos de efecto neto en la CD; 14.340 céntimos de deducción no aplicada

**Hechos de la declaración P4-IB:** cuota íntegra autonómica total **147.660**; deducciones autonómicas
declaradas: art. 6 ter **90.000** + art. 6 bis **72.000** = **162.000**.

**Texto literal:** art. 6 ter.1 in fine: «La aplicación de estas deducciones no puede dar como resultado una
cuota líquida negativa»; art. 6 ter.7: «En el caso de que esta deducción concurra con otras deducciones
autonómicas, esta se aplicará en primer lugar. Si hay insuficiencia de cuota […] el contribuyente puede
solicitar […] el abono del importe que no se haya podido deducir […]»; art. 77.2 LIRPF: el resultado no puede
ser negativo.

**Lectura adoptada (marcada en las notas de los pasos `ib_6ter_nacimiento` e `ib_6bis_conciliacion`):** el art. 6
ter se aplica primero y queda íntegro (90.000 ≤ 147.660); del art. 6 bis caben 57.660 de 72.000 y el exceso
(**14.340 céntimos**) se pierde, porque el art. 6 bis no prevé mecanismo de abono (a diferencia del art. 6
ter.7). La cuota líquida autonómica queda en 0. El JSON declara cada deducción por su importe legal y deja que
`cuota_liquida_autonomica = max(0, CIA − deducciones)` haga el tope, con la nota explicativa en cada paso.

**Efecto en euros:** sobre la cuota diferencial de 2026, **0 céntimos** bajo cualquier orden (la cuota líquida
autonómica es 0 en todos los órdenes); lo que está en juego es qué deducción queda sin aplicar y si nace un
derecho de abono (renta del ejercicio siguiente, con la consideración del art. 6 ter.9). Si se aplicara el art. 6
bis primero, el exceso no aplicado sería del art. 6 ter (14.340) y sí llevaría aparejado el abono del ap. 7.

**Consecuencia de la duda 1 sobre esta aritmética:** con la lectura B de la duda 1 (45.000 en lugar de 90.000),
las deducciones sumarían 117.000 < 147.660, la cuota líquida autonómica sería 30.660 y la cuota diferencial
pasaría de −318.396 a **−287.736** (efecto neto de la duda 1 sobre la CD: **30.660 céntimos**, no 45.000, por la
insuficiencia de cuota).

## 5. Art. 2.b): el incremento del 10 % no alcanza al 1.er descendiente ni al aumento de 2.800 € del art. 58.2 LIRPF (P4 y P3) — 5.850 céntimos en P4 si se leyera extensivamente

**Texto literal (art. 2 DL 1/2014):** «Se incrementan en un 10 % los importes correspondientes a los mínimos […]
b) El mínimo por el segundo, el mínimo por el tercero y el mínimo por el cuarto y siguientes descendientes».

**Lecturas:**
- **A (primaria): literal** — solo el 2.º, 3.º y 4.º+ descendientes se incrementan; el 1.º (240.000) y el aumento
  de 2.800 € por menor de 3 años (art. 58.2 LIRPF, que aumenta «el mínimo a que se refiere el apartado 1») no.
  P4-IB: 555.000 + 240.000 + 280.000 = **1.075.000** (coincide con el estatal).
- **B: extensiva** — el aumento de 2.800 € forma parte del mínimo del descendiente y se incrementaría cuando el
  descendiente incrementado es el 2.º o posterior; en P4 (1.er hijo) incluso la lectura B dejaría el mínimo igual
  salvo que se entendiera que todo mínimo por descendientes se incrementa: 555.000 + (240.000 + 280.000) × 1,10 =
  **1.127.000**.

**Efecto en euros (solo lectura B extrema en P4):** el mínimo autonómico subiría 52.000, la cuota íntegra
autonómica bajaría de 147.660 a 141.810 (−5.850) y la cuota diferencial pasaría de −318.396 a **−312.546**
(efecto **5.850 céntimos**). En P3 el 1.er descendiente no se incrementaría bajo la lectura A (823.500 en
individual); bajo una lectura que incrementara también el 1.º sería 555.000 + 132.000 + 148.500 = 835.500.

**Lectura adoptada:** A (notas `nota_art2` en los pasos `minimo_personal_y_familiar_autonomico`).

## 6. Revisión completa de las deducciones autonómicas del DL 1/2014 frente a cada perfil

Estado: **A** = aplicada (importe en céntimos); **D** = descartada con motivo (consta en el JSON como paso en 0
con sus requisitos y/o en esta tabla). «Roza» = el perfil toca la categoría (familia, alquiler, vivienda,
discapacidad, guardería, donativos).

| Artículo | Contenido | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Escala autonómica | A | A | A | A | A | A | A | A |
| 2 | Incremento 10 % mínimos | A | A | A | A | A | A | A | A |
| 3 | Sostenibilidad vivienda habitual | – | – | – | – | – | – | D (BI 36.559,44 > 33.000; sin inversión declarada) | – |
| 3 bis | Alquiler vivienda habitual | – | – | – | – | – | **A 65.000** (ap. 3, menor de 30) | – | – |
| 3 ter | Subvenciones emergencia protección civil | – | – | – | – | – | – | – | – |
| 3 quater | Incremento coste hipoteca variable 2026 | – | – | – | – | – | – | D (incompatible con DT 18.ª que ejercita; préstamo a tipo fijo) | – |
| 3 quinquies | Ayudas guerra Oriente Medio 2026 | – | – | – | – | – | – | – | – |
| 3 sexties | Ayudas talidomida | – | – | – | – | – | – | – | – |
| 4 | Libros de texto | – | – | D (sin gasto declarado) | D (hijo en 1.er ciclo infantil, no comprendido; sin gasto) | D (sin gasto declarado; BI con +20 % FN no superada) | – | – | – |
| 4 bis | Idiomas extraescolares | – | – | D (sin gasto declarado) | – | D (BI 33.960,94 > 33.000; sin gasto) | – | – | – |
| 4 ter | Estudios superiores fuera de la isla | – | – | – | – | – | – | – | – |
| 4 quater | Arrendador: seguros y gastos | – | – | – | – | – | – | – | – |
| 4 quinquies | Alquiler por traslado temporal laboral | – | – | – | – | – | D (sin traslado entre islas declarado) | – | – |
| 4 sexties | Vivienda ocupada ilegalmente | – | – | – | – | – | – | – | – |
| 5 | Donativos I+D+i | – | – | – | – | – | – | – | D (entidad no inscrita en registros IB) |
| 5 bis | Mecenazgo cultural | – | – | – | – | – | – | – | D (ídem) |
| 5 ter | Mecenazgo deportivo | – | – | – | – | – | – | – | D (ídem) |
| 5 quater | Fomento lengua catalana | – | – | – | – | – | – | – | D (ídem) |
| 5 quinquies | Tercer sector | – | – | – | – | – | – | – | D (entidad no inscrita en el registro de la Consejería) |
| 5 sexties | Donativos Ucrania (ejercicio 2022) | – | – | – | – | – | – | – | – (derogado por ejercicio) |
| 6 | Discapacidad del declarante o unidad familiar | – | – | – | – | D (BI 33.960,94 > 33.000; efecto si no: 8.800) | – | – | – |
| 6 bis | Conciliación menores de 6 años | – | – | – | **A 72.000** (ap. 6, menor de 36; límite prorrateado 292/365) | – | – | – | – |
| 6 ter | Nacimiento | – | – | D (sin nacimiento en 2026) | **A 90.000** (primer hijo) | D (sin nacimiento en 2026) | – | – | – |
| 6 quater | Adopción | – | – | – | – | – | – | – | – |
| 6 quinquies | Gastos mayores 65 / discapacidad | – | – | – | – | D (sin gasto declarado; incompatibilidad con 6 bis irrelevante) | – | – | – |
| 6 sexties | Gastos ELA | – | – | – | – | – | – | – | – |
| 7 | Inversión en entidades nuevas | – | – | – | – | – | – | – | – |
| 7 bis | Fomento de la autoocupación | – | – | – | – | – | – | – | – |
| 7 ter | Puestos de difícil cobertura | – | – | – | – | – | – | – | – |
| DT 18.ª (estatal, tramo autonómico) | 7,5 % supletorio (art. 78.2.a) LIRPF 2012) | – | – | – | – | – | – | **A 67.800** | – |

Notas a la tabla:
- En P1 y P2 no roza ninguna categoría (sin familia, alquiler, vivienda en propiedad, discapacidad, guardería ni
  donativos declarados), por lo que no se incluye ningún paso en 0; la revisión queda constancia en esta tabla.
- En P3 los pasos en 0 (`ib_art4_libros`, `ib_art4bis_idiomas`, `ib_6ter_nacimiento`) se incluyen en las tres
  declaraciones (individual_a, individual_b y conjunta).
- El art. 3 bis se ejercita en P6 en sus dos declaraciones (criterio A y B del art. 68.6 estatal, pendiente en
  `DUDAS.md` duda 1): la deducción autonómica no depende de ese criterio. Cuotas diferenciales P6-IB: criterio A
  **88.311**, criterio B **4.311**, efecto **84.000** (idéntico al estatal, que es lo que mide el bloque
  `criterio_pendiente`).
- Hechos añadidos a las descripciones por exigirlo las deducciones de la comunidad: P4 (residencia fiscal en las
  Illes Balears en 2025, art. 6 ter.3.a); pago de la guardería por transferencia bancaria, art. 6 bis.2.c)); P6
  (ausencia de otra vivienda a menos de 70 km, art. 3 bis.1.b); duración del contrato superior a un año); P8
  (no inscripción de la entidad donataria en los registros de las Illes Balears).

## 7. Doble camino de cálculo realizado

1. **Cálculo a mano sobre el texto de la ley** (escala art. 1 con cuota publicada, mínimos del art. 2, deducciones
   arts. 3 bis, 6 ter y 6 bis): todos los resultados clave reproducidos en las notas de esta hoja y en los
   `operacion` de los JSON.
2. **Generador con `Decimal`** que reevalúa cada árbol de cálculo desde los hechos y parámetros.
3. **`verificar.py`** (evaluador independiente del repo): TODO CORRECTO con las 8 declaraciones de
   `illes_balears/` (44 declaraciones y 1.382 pasos en total con las tres comunidades anteriores).
4. **Cruce del método de escala** (cuota publicada vs. acumulativa): 0 céntimos de diferencia en todas las bases
   de esta comunidad (véase «Vigencia» arriba).

Todos los caminos coinciden sin diferencias que resolver.
