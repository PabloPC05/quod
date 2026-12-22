Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Test & Oracle**.
Ticket `W2-AS-14` — comunidad `asturias` — artículos: Asturias 14 decies, Asturias 14 undecies — módulo `Asturias_housing_and_vehicle_deductions`.

Eres el Oracle ciego de este ticket. **No leas ni abras el módulo del Coder ni sus tests**: no
forman parte de tu material y no se te dan sus rutas a propósito. Tu valor es que tus casos se
deduzcan del texto legal y de la spec, no de la implementación: si un caso falla, el hallazgo es
que el módulo o la spec están mal, y se escala con el cierre JSON.

## Chuleta de reglas duras (Catala 1.3.2) — incumplirlas deja el repo en rojo
- Dinero con `$`, **nunca** `€` (no parsea en `catala_en`), y dos decimales como mucho.
- Booleanos `and` / `or`; la negación `not (…)`, **con paréntesis**.
- Contrato de cada entrada en un comentario: `-- campo: valor` (qué entrega el llamador y con qué cita).
- `Money.min` / `Money.max` con paréntesis en el segundo argumento: `Money.max of $0, (a - b)`.
- `Decimal.truncate` / `integer of` truncan hacia cero en **unidades**, no en céntimos: para dos
  decimales, multiplica por 100, trunca a `integer` y divide por 10.000 (ADR 003 §3.e).
- `label` / `exception` para las excepciones legales: prohibido `not cond_B` para silenciar un
  `Conflict` (`AGENTS.md` §1.2); encadena excepciones, nunca hermanas.
- Redondeo único (ADR 003 §3.d): la cadena en `decimal` y una sola conversión a `money`, nunca dos
  productos o divisiones encadenados sobre `money`.
- Suelo `$0` en toda deducción y en **cada sumando** por separado (ADR 003 §4.1).
- Cuotas de titularidad, porcentajes y fracciones que prorratean se acotan en `[0, 1]` (ADR 003 §3.e.2).
- Divisores a salvo de cero con `Integer.max of (n, 1)`.
- En una escala el límite es del tramo inferior y la «cuota íntegra» del BOE cierra la comprobación
  (ADR 003 §1.2).
- Un test por frontera: cada umbral `u` en `u-0.01`, `u` y `u+0.01`; `$0` en `$0` y `$0.01`.
- Nunca una línea que empiece por `>` fuera de una directiva Catala (`> Module`, `> Using`,
  `> Include`): Catala lee cualquier `>` inicial como directiva de módulo. Las notas del BOE
  tipo `> <small>…</small>` se copian **sin el `>` inicial** (o sangradas), o el `typecheck`
  global rompe y el ticket entero se para.
- Prohibido un `/tmp` fijo: `mktemp -d` o un directorio del worktree sin commitear.
- Los ADR mandan: el de abajo resuelve tus artículos y tu módulo lo cumple; si la spec congelada
  contradice el BOE, ábrelo como duda, no lo cambies.

## Texto literal fijado del BOE (listo para copiar byte a byte)

Norma fijada de la comunidad (el único texto admisible): `sources/ccaa/2026/asturias/BOE-A-2015-945.md (BOE-A-2015-945, commit f5bc52e42410dd553485148208fe2b952c8d15cc)`.
Son 50 líneas exactas de `sources/`, sacadas de los `source_lines`
del ticket (techo 450). Pégalo **intacto**: `scripts/check_legal_text.py`
compara párrafo a párrafo contra `sources/`; prohibido resumir o parafrasear. Si te hace
falta un párrafo que no está aquí, ábrelo en `sources/` con la ruta y las líneas de su bloque.

Ninguna de las 10 línea(s) de este extracto que empiezan
por `>` es una directiva de módulo: son notas del BOE (`> <small>…</small>`). Al
copiarlas a un `.catala_en.md`, **quita el `>` inicial** o sangra la línea: Catala
trata cualquier `>` inicial como directiva (`> Module`, `> Using`, `> Include`) y rompe
el `typecheck` global.

### vivienda_determinados_colectivos_art_14_decies — `sources/ccaa/2026/asturias/BOE-A-2015-945.md` líneas 663–693

```text
###### Artículo 14 decies. Deducción por adquisición o rehabilitación de vivienda habitual para determinados colectivos.

1\. Los contribuyentes que adquieran o rehabiliten una vivienda que vaya a constituir su vivienda habitual y que se ubique en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias, podrán aplicar una deducción del 5 por ciento de las cantidades satisfechas durante el ejercicio en concepto de adquisición o rehabilitación de la citada vivienda. El porcentaje de deducción será del 10 por ciento cuando la adquisición o rehabilitación se lleve a cabo por contribuyentes de hasta 35 años, así como por los miembros de familias numerosas o monoparentales.

2\. Los contribuyentes de hasta 35 años de edad que adquieran o rehabiliten inmuebles que vaya a constituir su vivienda habitual y que no se ubique en un concejo en riesgo de despoblamiento o en crisis demográfica, podrán aplicar una deducción del 5 por ciento de las cantidades satisfechas durante el ejercicio en concepto de adquisición o rehabilitación de la citada vivienda siempre y cuando el valor de los mismos no exceda de 250.000 euros.

3\. En el supuesto previsto en el apartado 1 el domicilio fiscal deberá mantenerse en el concejo en riesgo de despoblamiento o en crisis demográfica durante al menos tres años.

4\. La base máxima de esta deducción será de 10.000 euros y vendrá constituida por las cantidades invertidas durante el ejercicio en la adquisición o rehabilitación de la vivienda, incluyéndose los importes destinados a la amortización de préstamos hipotecarios.

5\. Para la aplicación de la presente deducción la base imponible del contribuyente no excederá de 35.000 euros en tributación individual ni de 45.000 euros en tributación conjunta. En el supuesto de que más de un contribuyente tenga derecho a la aplicación de la deducción por los mismos bienes para un mismo período impositivo, la base máxima de la deducción se prorrateará entre ellos por partes iguales, aplicándose el beneficio fiscal únicamente en la declaración de aquellos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

6\. En su caso, la acreditación documental de los gastos que generen derecho a deducción deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

7\. A los efectos de la presente deducción, se consideran miembros de familias numerosas a los contribuyentes que formen parte de una unidad familiar que, a fecha de devengo del impuesto, ostente el título de familia numerosa expedido por la autoridad competente en materia de servicios sociales.

8\. A los efectos de la presente deducción, se consideran miembros de familias monoparentales a las unidades familiares que cumplan los requisitos previstos en el artículo 12.

9\. **(Suprimido)**

> <small>Se modifican los apartados 1 a 3 y se suprime el 9 por el art. 39.14 y 15 de la Ley 5/2025, de 31 de diciembre. [Ref. BOE-A-2026-2888](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2888)</small>

> <small>Se modifica por el 39.2 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>

> <small>Se modifica por el art. 39.9 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

> <small>Se modifica por el art. 38.16 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

> <small>Se modifica el título y el apartado 1 por el art. 39.3 de la Ley 6/2021, de 30 de diciembre. [Ref. BOE-A-2022-863](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-863)</small>

> <small>Se añade por el art. 39.9 de la Ley 3/2020, de 30 de diciembre. [Ref. BOE-A-2021-905](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-905)</small>
```

### vehiculos_electricos_art_14_undecies — `sources/ccaa/2026/asturias/BOE-A-2015-945.md` líneas 695–713

```text
###### Artículo 14 undecies. Deducción por adquisición de vehículos eléctricos.

1\. Los contribuyentes que adquieran vehículos eléctricos nuevos o kilómetro cero “enchufables” y de pila de combustible durante los ejercicios 2022, 2023, 2024, 2025 y 2026 tendrán derecho a aplicar una deducción del 15 por ciento de las cantidades satisfechas en el periodo impositivo por la adquisición de los citados vehículos.

2\. Para la aplicación de la presente deducción el contribuyente deberá disponer del correspondiente contrato de compraventa. En el supuesto de compraventa de vehículos en régimen de gananciales, salvo que en el contrato se identifique claramente al comprador, la deducción podrá prorratearse a partes iguales por ambos cónyuges aun cuando la factura se emita únicamente a nombre de uno de ellos.

3\. La base máxima de la deducción será de 50 000,00 euros; no obstante, a los efectos de la aplicación de la deducción, la base de la deducción se reducirá, en su caso, por el importe de las ayudas públicas percibidas por el contribuyente para la adquisición del vehículo. El beneficio fiscal resultará de aplicación al ejercicio en el que se incurra en el gasto.

4\. Únicamente darán derecho a la aplicación de la presente deducción los vehículos nuevos o kilómetro cero pertenecientes a las categorías descritas en el anexo I, Programa de incentivos 1: Adquisición de vehículos eléctricos "enchufables" y de pila combustible, del Real Decreto 266/2021, de 13 de abril, por el que se aprueba la concesión directa de ayudas a las comunidades autónomas y a las ciudades de Ceuta y Melilla para la ejecución de programas de incentivos ligados a la movilidad eléctrica (MOVES III) en el marco del Plan de Recuperación, Transformación y Resiliencia de la Economía Española.

5\. La presente deducción no resultará aplicable a vehículos afectados al desarrollo de actividades económicas por parte del adquirente.

> <small>Se modifica el apartado 1 por el art. 39.21 de la Ley 5/2025, de 31 de diciembre. [Ref. BOE-A-2026-2888](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2888)</small>

> <small>Se modifica el apartado 1 por el 39.3 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>

> <small>Se modifica por el art. 39.20 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

> <small>Se añade por el art. 39.4 de la Ley 6/2021, de 30 de diciembre. [Ref. BOE-A-2022-863](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-863)</small>
```

## Spec congelada por el Planner (material de trabajo, no la edites)

Huella `6e5cbc70d858334dad13afe93ad839651cd7586a3a970857fea3c17aad51d193`.
Si contradice el BOE, no la cambies: ábrelo como duda.

```catala-metadata
declaration scope AsturiasCollectiveHousingDeduction:
  # Art. 14 decies.1: el 5 por ciento de las cantidades satisfechas en la adquisición o
  # rehabilitación de una vivienda que vaya a constituir la vivienda habitual en concejos en
  # riesgo de despoblamiento o en crisis demográfica, porcentaje que se eleva al 10 por
  # ciento cuando la adquisición o rehabilitación la lleve a cabo un contribuyente de hasta
  # 35 años o un miembro de familia numerosa o monoparental. Art. 14 decies.2: el 5 por
  # ciento para los contribuyentes de hasta 35 años que adquieran o rehabiliten fuera de
  # esos concejos, siempre que el valor de los inmuebles no exceda de 250.000 euros.
  # Art. 14 decies.4: la base máxima es de 10.000 euros. Art. 14 decies.5: base imponible no
  # superior a 35.000 euros en individual ni a 45.000 en conjunta y prorrateo de la base
  # máxima entre los contribuyentes con derecho por los mismos bienes.
  # El Manual práctico de Renta 2025 precisa que la condición de «hasta 35 años» se mantiene
  # durante el año en que el contribuyente cumple los 36: ese hecho entra en
  # `taxpayer_up_to_35_years`, que resuelve el llamador (ADR 007 §10).
  input amounts_paid content money
  input home_value content money
  input residence_in_depopulation_risk_council content boolean
  # Apartados 1 y 2: «contribuyente de hasta 35 años». Fuera de los concejos (apartado 2) es el
  # único que da derecho, al 5 %; dentro (apartado 1) eleva el porcentaje al 10 % (ADR 007 §10).
  input taxpayer_up_to_35_years content boolean
  # Apartados 1, 7 y 8: «miembro de familia numerosa o monoparental». Solo eleva el porcentaje al
  # 10 % dentro de los concejos; fuera de ellos no da derecho (ADR 007 §10).
  input large_or_single_parent_family_member content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal deduction_percentage content decimal
  internal maximum_deduction_base content decimal
  internal deduction_base content decimal
  internal sharing_share content decimal
  output collective_housing_deduction content money

declaration scope AsturiasElectricVehicleDeduction:
  # Art. 14 undecies.1: el 15 por ciento de las cantidades satisfechas en el período por la
  # adquisición de vehículos eléctricos nuevos o kilómetro cero «enchufables» y de pila de
  # combustible, en los ejercicios 2022, 2023, 2024, 2025 y 2026 según la redacción del
  # art. 39.21 de la Ley 5/2025, de 31 de diciembre (efectos 1-1-2026). Art. 14 undecies.2:
  # se prorratea entre los cónyuges en gananciales si el contrato no identifica al comprador.
  # Art. 14 undecies.3: base máxima de 50.000 euros, reducida en el importe de las ayudas
  # públicas percibidas para la adquisición. Art. 14 undecies.5: no se aplica a vehículos
  # afectos a actividades económicas, hecho que acredita el llamador.
  input vehicle_purchase_amount content money
  input public_aid_for_vehicle content money
  input acquisition_within_deduction_period content boolean
  internal maximum_deduction_base content decimal
  internal deduction_base content decimal
  output electric_vehicle_deduction content money
```

## ADR que aplican a este ticket (solo los apartados que lo mencionan)

No los leas enteros: aquí está lo que un ADR dice de tus artículos, y manda sobre tu lectura.

Son 1 apartados elegidos porque nombran el ticket o sus artículos. Lista completa de ADR, solo
para consulta si ninguno resuelve tu duda: `docs/ADR/001-territorio-fiscal.md`, `docs/ADR/002-umbrales-de-edad.md`, `docs/ADR/003-convenciones-de-modelado.md`, `docs/ADR/004-dudas-planner-oleada-2a.md`, `docs/ADR/005-dudas-planner-oleada-2b-canario.md`, `docs/ADR/006-dudas-planner-oleada-2b-norte-islas.md`, `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md`.

### `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §10 (Castilla-La Mancha)

Cruce de W2-AS-14. La spec congelada reunía en un único booleano, `enhanced_percentage_condition_met`, dos hechos que el precepto separa: ser «contribuyente de hasta 35 años» y ser «miembro de familia numerosa o monoparental». Dentro de los concejos en riesgo de despoblamiento o en crisis demográfica (apartado 1) cualquiera de los dos eleva el porcentaje del 5 al 10 %; fuera de ellos (apartado 2) **solo** la edad da derecho, al 5 % y con el límite de 250.000 euros de valor. Con un único booleano, un contribuyente de 40 años de familia numerosa que compra fuera de un concejo obtendría el 5 % que el apartado 2 no le concede. **Decisión:** se recongela `AsturiasCollectiveHousingDeduction` con `taxpayer_up_to_35_years` y `large_or_single_parent_family_member` en lugar de `enhanced_percentage_condition_met`. La edad incluye el año en que se cumplen 36 (Manual práctico de Renta 2025) y la resuelve el llamador. **Casos de control** (base de 10.000,00, sin reparto, renta dentro del límite): 40 años, familia numerosa, fuera de concejo: **0,00**; el mismo dentro de concejo: **1.000,00**; 30 años, fuera de concejo, valor 250.000,00: **500,00**.

## Qué escribes

Un fichero `.catala_en.md` de tests con escenarios `#[test]` independientes y valores esperados
**deducidos del texto legal a mano** (no de una ejecución). Tu fichero: `src/ccaa/tests/test_asturias_housing_and_vehicle_deductions_oracle.catala_en.md`.
Cubre, como mínimo:

- Las fronteras de cada umbral declarado: `u-0.01`, `u` y `u+0.01` de cada importe y el valor
  exacto de los umbrales en años o porcentajes. Umbrales del backlog: $250,000.00, $10,000.00, $50,000.00, $35,000.00, $45,000.00, 5 %, 10 %, 15 %.
- Las clases de entrada declaradas: negative_money, zero_divisor. Cada clase necesita su evidencia: un importe
  negativo literal, un divisor a `$0`/`0`, una lista vacía y otra de un solo elemento, y una fecha
  de fin de mes o un 29 de febrero bisiesto.
- Los tramos de la escala autonómica en sus límites (el límite pertenece al tramo inferior,
  ADR 003 §1.2) y la coherencia de la columna «cuota íntegra» del cuadro del BOE.
- La cadena de excepciones: cada `label` que el texto haga prevalecer sobre otro.

## Comprobaciones y cierre

**Toda** llamada a `clerk` va dentro de `scripts/clerk_slot.sh`: la máquina admite como mucho dos
compilaciones a la vez (`flock`) y el script espera su plaza; no lo saltes ni lances `clerk` suelto.

1. `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk typecheck'` (una sola
   sesión de `nix develop`; el `typecheck` es del proyecto entero).
2. **Tu puerta es `clerk typecheck` en verde**, que prueba que tus tests encajan con la
   `catala-metadata` congelada. NO ejecutes `clerk test` como criterio de entrega: trabajas en
   paralelo al Coder sobre un esqueleto sin lógica y tus aserciones fallarían por construcción.
   El cruce de tus tests contra la implementación lo hace la auditoría *streaming* al juntar las
   dos ramas.
3. `python3 scripts/orchestrate_wave2.py verify-scope W2-AS-14 --role oracle`: solo puedes
   haber tocado `src/ccaa/tests/test_asturias_housing_and_vehicle_deductions_oracle.catala_en.md` y `docs/ticket_reports/W2-AS-14__oracle.json`.
4. `python3 scripts/check_boundaries.py`: es la puerta de las fronteras de tu fichero. Cada umbral
   `u` del ticket necesita `u-0.01`, `u` y `u+0.01`, y cada clase de borde declarada su evidencia
   (importe negativo literal, divisor a `$0`/`0`, lista vacía y lista de un solo elemento, y fecha de
   fin de mes o 29 de febrero bisiesto). Si falta alguna, el cruce automático no puede dar verde.
5. Escribe `docs/ticket_reports/W2-AS-14__oracle.json` con `docs/ticket_reports/schema.json`, con
   `open_doubts` para cada discrepancia entre la spec congelada y el texto legal (severidad
   `alta` y `needs_adr: true` si la spec contradice el BOE).

**No uses ficheros compartidos en `/tmp`** (copias de seguridad, sondas, borradores): otros agentes trabajan en paralelo y se pisan. Usa un directorio propio creado con `mktemp -d` o uno dentro de tu worktree que no commitees. Antes de commitear, comprueba que tu fichero empieza por `> Using` de TU módulo y que sus scopes llevan TU prefijo.

**Ninguna otra línea de tu fichero puede empezar por `>`**: fuera de las directivas Catala (`> Module`, `> Using`, `> Include`), Catala lee cualquier `>` inicial como directiva de módulo y el `typecheck` global rompe. Las notas del BOE tipo `> <small>…</small>` que copies del extracto van **sin el `>` inicial** o sangradas.
Commits en español en la rama del worktree; sin push ni PR. En el informe, di qué casos escribiste,
con el cálculo a mano de cada valor esperado desde el BOE, para que la auditoría *streaming* los
cruce con la implementación.
