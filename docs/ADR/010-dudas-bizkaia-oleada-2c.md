# ADR-010: Dudas `needs_adr` de Bizkaia en la Oleada 2C

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Opus integrador de la Oleada 2C)
- **Ámbito:** `W2-BI-05`, `W2-BI-11`, `W2-BI-13`, `W2-BI-14`, `W2-BI-20`, `W2-BI-21`, `W2-BI-22`,
  `W2-BI-24`, `W2-BI-25`, `W2-BI-26` y, en recongelado aparte (`R11-bizkaia:planner`),
  `W2-BI-07` y `W2-BI-08`
- **Fuente:** `sources/ccaa/2026/bizkaia/NF-13-2013.md` (Norma Foral 13/2013 de Bizkaia, ADR 008).
- **Origen:** los cierres JSON de los Oracle de `W2-BI-05`, `W2-BI-11`, `W2-BI-21`, `W2-BI-25` y `W2-BI-26`, y de los
  auditores de `W2-BI-13`, `W2-BI-14`, `W2-BI-20`, `W2-BI-22` y `W2-BI-24` (ramas
  `wave-2c/<ticket>/<rol>`).

## Contexto

El fragmento congelado de Bizkaia dejó a nueve tickets sin las entradas que su texto exige: con la
interfaz actual el Coder concede deducciones sin sus requisitos o no puede valorar una rama, y el
Oracle no puede probarla. Este ADR fija la lectura y ordena un recongelado acotado
(`R10-bizkaia:planner`, fase `REFREEZE`) solo de esos tickets. En `W2-BI-22` la interfaz basta y
solo falta confirmar la lectura. Las correcciones de cita literal que no necesitan ADR se señalan
para que el Coder o el Oracle las hagan en su reentrega.

## Decisiones

### 1. `W2-BI-05`, art. 26.5: la desafectación anticipada necesita la enajenación como entrada

Las dos reglas de los tres años del art. 26.5 solo operan si hay enajenación, y la interfaz no la
recibe. **Recongelar** `BizkaiaAffectedAssets` con un booleano de enajenación dentro del plazo, de
modo que, cuando el supuesto se da (enajenación antes de los tres años sin reinversión), el
elemento se incorpore por su valor de adquisición (26.5, párrafo 3.º: «su incorporación se hará por
el valor por el que los mismos fueron adquiridos»). Caso de control: el D8 del Oracle, que da
100.000,00 y no los 70.000,00 del 26.4.

### 2. `W2-BI-11`, arts. 58 y 60: rentas estimadas y en especie

- **58.4, «salvo que»:** cuando el cesionario es el cónyuge, la pareja de hecho o un pariente hasta
  el tercer grado, **no se estima rendimiento** (0,00). El art. 7 presume la retribución «en los
  términos establecidos por esta Norma Foral», y para los inmuebles cuyo uso se cede ese término es
  el 58.4 con su excepción. Devolver la valoración al 58.1 dejaría la excepción sin efecto. Caso de
  control: inmueble de 100.000,00, mercado 3.000,00 y cesión a un pariente → 0,00.
- **58.2 y 60.2.c):** **recongelar** con el capital del préstamo en los dos scopes. La renta
  estimada del 58.2 es capital × interés legal. La renta en especie del 60.2.c) es capital × interés
  legal − interés pagado, con suelo 0,00. `loan_paid_interest` y `legal_interest_rate` pasan al
  scope donde tienen papel legal.
- **60.2.a), párrafos 3.º y 4.º:** **recongelar** con un constructor para la vivienda que no es
  propiedad del pagador y un campo para su coste (más agua, gas, electricidad y otros), con el
  suelo del 8 % del párrafo anterior.
- **60.2, párrafos 8.º y 9.º:** **recongelar** con el precio ofertado al público, para que el 15 % y
  los 1.000 euros anuales de los descuentos ordinarios sean ejecutables.
- **60.1 frente a 60.2:** las reglas especiales del 60.2 desplazan a la general del 60.1, que rige
  solo «con carácter general», es decir, para las rentas en especie sin regla especial. **Se
  confirma** la lectura del Oracle (§5.2.2 y §5.4.1 de su fichero).

### 3. `W2-BI-13`, arts. 71.3 y 72.1

- **71.3:** el exceso de ejercicios anteriores se reduce «respetando los respectivos límites». Hay
  que **recongelar** partiendo `prior_years_excess` por su procedencia: letra a), con tope de
  5.000,00, y letra c). Cada parte se acota con su límite y además con el remanente del límite
  conjunto. Caso de control: un exceso de 10.000,00 de la letra a) con el resto a cero reduce
  5.000,00.
- **72.1 (sin ADR):** las líneas 255 y 317 del módulo ponen entre comillas «en primer lugar», que es
  del 71.4 y no del 72.1. El Coder sustituye la cita por la redacción real del 72.1 o la quita.

### 4. `W2-BI-14`, art. 99.2 y art. 73

- **99.2.d) (sin ADR):** la cita del fichero del Oracle (línea 80) inserta «83» en «del citado
  artículo». El Oracle borra esas dos palabras.
- **99.2.e):** el «salvo» alcanza a todas las unidades familiares del art. 98.1 (letras A, B, C y
  D). Se **corrige la resolución del fragmento** (`docs/wave2_backlog/bizkaia.json`, línea 262) para
  que diga que los límites se duplican en la conjunta de cualquier modalidad del 98.1. El módulo, que
  duplica con `joint_filing_elected`, ya es literal.
- **73 y 98.2:** sin unidad familiar no se puede optar por la conjunta, así que
  `joint_filing_reduction` es 0,00 cuando `member_of_a_single_family_unit` es falso. El recongelado lo
  escribe en la metadata. El Coder corrige el caso de la línea 161 de su test (asevera 4.896,00) y el
  Oracle asevera 0,00 en ese mismo escenario.

### 5. `W2-BI-20`, arts. 83 y 84.1

- **Anclaje de la edad (sin ADR):** la edad se determina a la fecha de devengo por el art. 84.1 de la
  propia norma foral, no por analogía con el art. 61.3.ª LIRPF. El Coder corrige la nota 2 y el
  contrato de `taxpayer_age` y añade `reference_date = TaxPeriod.accrual_date` (ADR 003 §1.3).
- **99.2.d):** en tributación conjunta la base imponible del art. 83.4 debe ser igual o inferior a
  35.000 euros, y ese límite sustituye al de 20.000 del 83.1. Los apartados 2 y 3 (minoración entre
  20.000 y 30.000) son de la declaración individual. En la conjunta la deducción es la íntegra (393 o
  714) hasta 35.000,00 y 0,00 por encima. **Recongelar** con la modalidad de tributación
  (`joint_filing_elected`). Casos de control: conjunta, 70 años y base 25.000,00 → 393,00; conjunta y
  base 35.000,01 → 0,00; individual y base 25.000,00 → 196,50.

### 6. `W2-BI-21`, arts. 83 bis, 83 ter y 83 quater: requisitos sin entrada

**Recongelar** con booleanos para todo lo que hoy no llega al scope:

- las circunstancias de convivencia del 83 bis.2, letras a), b) y c);
- el requisito de rendimientos del 83 bis.3.b);
- la calidad de la persona cuidada para los 500 euros del 83 bis.4, que solo alcanzan a las letras
  b) y c), nunca a un menor de la letra a);
- los 9 meses de alta en los 18 anteriores, los 12 meses sin actividad retribuida y la ventana de
  reincorporación del 83 ter.2;
- la asimilación de tutela, acogimiento y guarda (83 ter.6 y 83 quater.5).

El 83 ter.3 recibe **dos** porcentajes con nombre propio: la jornada reducida durante los 12 meses
(máximo 67 %) y la de la reincorporación (mínimo 85 %), en lugar del único
`worked_jornada_percentage`. Es el mismo precedente que el ADR 009 §2.

### 7. `W2-BI-22`, art. 86.6: primero el reparto, después el límite de cada contribuyente

«La deducción se prorrateará entre ellos y se practicará en la declaración de cada uno en la
proporción que corresponda, con el porcentaje y el límite establecidos en el párrafo primero […]
según corresponda a cada uno de ellos». El límite es de cada declarante, así que se aplica a su
parte, después del prorrateo. La regla 2 de la red de seguridad cede ante un texto que asigna el
límite a cada contribuyente, igual que en el ADR 009 §1. **Se confirma el módulo y el fragmento**:
20.000,00 al 50 % dan 1.600,00 (2.800,00 en el tramo del 35 %). Sin recongelado: solo reauditoría.

### 8. `W2-BI-24`, art. 89.1 y 89.3: dos deducciones acumulables, cada una con su límite

El «Asimismo» del 89.3 añade una segunda deducción sin excluir la del 89.1. **Recongelar** con dos
bases: la cantidad satisfecha con recursos propios (89.1: 10 % o 15 %, límite de 1.200 o 1.800) y la
financiada con préstamos de Fondos de las Administraciones Públicas vascas (89.3: 10 % o 15 %, límite
de 6.000 o 9.000). Cada una se calcula con su propio tope y luego se suman. Caso de control:
20.000,00 propios y 80.000,00 financiados → 1.200,00 + 6.000,00 = 7.200,00.

### 9. `W2-BI-25`, art. 91 bis: la base del apartado 2 es un campo propio

El apartado 1 mide su porcentaje con el «conjunto de las aportaciones y contribuciones
empresariales». La base del apartado 2 son solo «las aportaciones realizadas por la persona
contribuyente que deriven de la negociación colectiva y hayan reducido la base imponible».
**Recongelar** con dos campos: el conjunto del apartado 1, que sigue siendo
`contributions_and_employer_contributions`, y la base de deducción del apartado 2, nueva. La
deducción se calcula sobre la segunda, nunca sobre la primera.

### 10. `W2-BI-26`, art. 91 quinquies.3: subvenciones y «una única compra»

- La base se reduce «en el importe de dichas subvenciones». **Recongelar** con una entrada de
  subvenciones exentas que minora la base, con suelo 0,00.
- «Por una única compra» limita a una el número de adquisiciones que dan derecho a la deducción; no
  anula la deducción cuando hay más de una compra. El recongelado **retira**
  `number_of_purchases_in_the_year`: el scope recibe los datos de la compra por la que se deduce.

### 11. `W2-BI-07`, arts. 30.3 y 32.6: los hechos del 30.3 van en cada inmueble del 32.6

El cruce ciego dio 17 discrepancias de 49 sin error aritmético. La interfaz congelada tiene dos listas
que repiten el mismo rendimiento: `irregular_real_estate_items`, con importe bruto y hechos del 30.3,
y `real_estate_items`, con el íntegro de cada inmueble. El Coder usó la primera como fracción sobre
el íntegro de los inmuebles `OtherRealEstate`; el Oracle sumó su `gross_amount` como renta. El texto
fija el orden: el 30.3 da «el rendimiento íntegro» de los rendimientos del 32.6 con los porcentajes de
integración, y el 32.6 minora después ese íntegro en sus gastos, sin neto negativo por inmueble.
**Recongelar** (`R11-bizkaia:planner`):

- se retira `irregular_real_estate_items`; los hechos del 30.3 (período de generación ya contado,
  notoriedad reglamentaria, periodicidad o recurrencia y si procede de la constitución de derechos
  reales de uso o disfrute) pasan a `BizkaiaRealEstateItem` y solo operan en los inmuebles del 32.6;
- el tope de 300.000 euros se mide sobre la suma de los íntegros del 32.6 con porcentaje inferior al
  100 %, empezando por el porcentaje más reducido (30.3, párrafo cuarto), y el exceso entra al 100 %;
- el 50 % exige también que no sea periódico ni recurrente (es un giro dentro de la hipótesis del 60 %);
- el neto de cada inmueble no puede ser negativo (último párrafo de cada apartado del 32); un íntegro
  negativo queda fuera de dominio y se retira `negative_money` si solo alcanzaba a íntegros.

Casos de control: un inmueble del 32.6 con 100.000,00 de íntegro, 3 años, no periódico y sin gastos →
60.000,00; el mismo con 6 años → 50.000,00; con 2 años → 100.000,00; un íntegro irregular al 60 % de
300.000,01 → 180.000,01.

### 12. `W2-BI-08`, art. 39: `net_movable_capital_income` publica el importe ya integrado

El cruce dio 19 discrepancias de 24 por una lectura del contrato, no de aritmética. El único output
que llega a la base imponible es `net_movable_capital_income`, y ningún otro lleva la integración del
39.3, así que **publica el rendimiento neto ya integrado**: neto de los arts. 39.1 y 39.2, después los
porcentajes del 39.3 con el tope de 300.000 euros, y el exceso al 100 %. Es la misma estructura que el
art. 30.3 para el capital inmobiliario (§11). Además:

- la bonificación del 30 % del subarrendamiento (39.2, párrafo tercero) **minora** el rendimiento neto,
  como la del art. 32.1, y se publica también aparte si el contrato tiene su output;
- el 50 % por período superior a cinco años exige también que no sea periódico ni recurrente, igual
  que en el §11: un rendimiento periódico de 6 años se integra al 100 %.

El recongelado (`R11-bizkaia:planner`) solo reescribe la descripción del output y la nota del contrato
para que digan esto; no cambia campos.

## Consecuencias

- `R10-bizkaia:planner` (fase `REFREEZE`, aprobado y con destino `wave-2c/bizkaia`) enmienda solo
  `W2-BI-05`, `W2-BI-11`, `W2-BI-13`, `W2-BI-14`, `W2-BI-20`, `W2-BI-21`, `W2-BI-24`, `W2-BI-25` y
  `W2-BI-26`. Copia las
  citas byte a byte, recalcula cada `catala_metadata_sha256` y pasa `wire_wave2.py bizkaia
  --typecheck`.
- Tras el recongelado se reentregan el Coder y el Oracle de esos tickets, y después los auditores de
  `W2-BI-13`, `W2-BI-14`, `W2-BI-20` y `W2-BI-24` reauditan contra este ADR.
- `W2-BI-22:auditor` reaudita sin recongelado, con este §7 como resolución de su duda.
- `R11-bizkaia:planner` (fase `REFREEZE`, tras `R10`) recongela `W2-BI-07` (§11) y aclara el contrato de
  `W2-BI-08` (§12). Después se reentregan el Coder y el Oracle de los dos tickets.
