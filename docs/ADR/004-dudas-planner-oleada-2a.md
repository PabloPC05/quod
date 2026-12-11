# ADR-004: Dudas de los Planners de la Oleada 2A (Galicia y Madrid)

- **Fecha:** 2026-12-10
- **Estado:** Aceptado
- **Artículos afectados:** Galicia DL 1/2011 art. 5.Tres.2 y 5 (incompatibilidades); Madrid DL 1/2010 arts. 13 bis y 14; LIRPF arts. 56.3 y 61.4.ª (mínimo autonómico).
- **Fuentes:** textos fijados en `sources/ccaa/2026/` y `sources/lirpf_35_2006/2026/`; Manual práctico de Renta 2025, deducciones autonómicas de Galicia, «Familia numerosa» (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-galicia/familia-numerosa.html>) y Manual de ayuda Renta 2025, apartado 10.11.3 (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-ayuda-presentacion/irpf-2025/10-cumplimentacion-irpf-deducciones-autonomicas/10_11-galicia/10_11_3-familia-numerosa.html>).

## Contexto y ambigüedad detectada

Los Planners de la Oleada 2A dejaron cuatro dudas con `needs_adr` o severidad alta que bloquean el arranque de Coders y Oracles (`AGENTS.md` §5.6).

## Decisión adoptada

### 1. Galicia, art. 5.Tres.2.b): «se incrementará en 250 euros adicionales por cada hijo/a»

La letra a) fija la deducción de las familias numerosas «de hasta dos hijos/as» (250 €, o 400 € con categoría especial) y la letra b) dice que «en el resto de los casos, la deducción se incrementará en 250 euros adicionales por cada hijo/a». El Manual de la AEAT lo reformula como «Incremento adicional de 250 euros por cada hijo/a en el resto de los casos (familias numerosas con más de dos hijos/as)».

**Decisión:** el incremento es por cada hijo **que excede de dos**, sobre la cuantía de la letra a) que corresponda a la categoría: `cuantía_a + 250 × (hijos − 2)` cuando hay más de dos hijos (3 hijos → 500 €; 3 hijos con categoría especial → 650 €), y duplicado si se da la discapacidad del párrafo final. «La deducción» que se incrementa es la de la letra a), y «adicionales» se refiere a los hijos que no cubre esa letra. La lectura «250 € + 250 € × todos los hijos» (3 hijos → 1.000 €) duplicaría el importe de los dos primeros, que ya está en la letra a). Se sustituye la lectura que congeló el Planner. **Pendiente de contraste** con un caso de Renta WEB; los manuales de la AEAT no publican ningún ejemplo numérico.

### 2. Galicia, art. 5: incompatibilidades entre deducciones

Cada scope calcula su deducción. La elección entre deducciones incompatibles la hace el contribuyente y entra como dato: el llamador aporta `$0` en las que no aplica. El cierre (`W2-GA-15`) no puede sumar dos incompatibles sin decirlo, así que lo documenta en su comentario. Cuando el art. 5 impone la incompatibilidad sin dejar elección, se modela con `label`/`exception` dentro del scope (`AGENTS.md` §1.2), no con un `not` en el llamador.

### 3. Madrid, arts. 13 bis y 14: orden de las deducciones sobre la cuota

- **Art. 13 bis:** «el 50 por ciento de la cuota íntegra autonómica». Se calcula sobre la **cuota íntegra autonómica**, no sobre el resultado de otras deducciones, y no depende del orden.
- **Art. 14:** el 10 por 100 «del importe resultante de minorar la cuota íntegra autonómica en el resto de deducciones autonómicas aplicables en la Comunidad de Madrid y la parte de deducciones estatales que se apliquen sobre dicha cuota íntegra autonómica». Es **la última deducción**: su base es la cuota íntegra autonómica menos todas las demás deducciones autonómicas (incluida la del art. 13 bis) y menos el 50 % de las deducciones del art. 68.2 a 68.5 que el art. 77.1.a) imputa a la cuota autonómica. Se acota en $0 si esa diferencia es negativa.

No hay circularidad: el art. 14 consume la suma de las demás deducciones y ninguna depende de él.

### 4. Mínimo autonómico y art. 61.4.ª LIRPF (descendiente o ascendiente fallecido)

El art. 56.3 forma el mínimo autonómico sumando los mínimos de «los artículos 57, 58, 59 y 60 de esta Ley», incrementados o disminuidos por los importes que apruebe la comunidad. Las normas para aplicarlos están en el art. 61, que forma parte de la regulación de esos mínimos y no es materia cedida. El art. 61.4.ª no modifica el importe del art. 58 o del 59: lo **sustituye** por una cuantía propia («la cuantía será de 2.400 euros anuales o 1.150 euros anuales»).

**Decisión:** en el mínimo autonómico, un descendiente o ascendiente fallecido computa por la cuantía del art. 61.4.ª (2.400 € o 1.150 €), salvo que la ley autonómica fije una cuantía propia para el fallecimiento. Ni la ley de Galicia ni la de Madrid la fijan. **Alcance:** el art. 61.4.ª solo sustituye la cuantía del mínimo por **descendientes o ascendientes** (arts. 58 y 59: «la cuantía será de 2.400 euros anuales o 1.150 euros anuales por ese descendiente o ascendiente»). **No toca el mínimo por discapacidad del art. 60** de ese familiar, que se computa íntegro con el grado que tuviera a la fecha de su fallecimiento (precisión de 2026-12-10, a raíz del Oracle de W2-M-04). Se sustituye la lectura del Planner de Madrid, que aplicaba el importe autonómico íntegro. **Pendiente de contraste** con un caso de Renta WEB.


### 5. Aumento por menor de tres años en adopción o acogimiento (art. 58.2 LIRPF)

El art. 58.2, párrafo segundo, extiende el aumento del mínimo por descendiente menor de tres años a la adopción o el acogimiento, sea cual sea la edad del menor, en el período de la inscripción y en los dos siguientes. Es una regla estatal de aplicación del mínimo. La comunidad que sustituye el importe del aumento (Galicia, art. 4 bis.Dos.b; Madrid, art. 2 bis) no la deroga.

**Decisión:** el aumento autonómico se aplica también en la ventana de adopción o acogimiento (`Descendant.adoption_or_foster_care_increase_period`), en Galicia (W2-GA-02) y en Madrid (W2-M-03, corregido en la auditoría de la tanda 2). **Pendiente de contraste** con un caso de Renta WEB.


### 6. Galicia, arts. 5.Nueve.2 y 5.Diez.2: el «15 % adicional, con límite de…»

El Coder y el Oracle de W2-GA-07 coincidieron en sumar los dos topes del art. 5.Nueve (6.000 + 9.000 = 15.000), y la spec no modelaba el art. 5.Diez.2. La AEAT lo lee de otra forma:

- **Art. 5.Nueve.2:** «El límite máximo de la deducción en este caso es de 9.000 euros» (Manual de ayuda Renta 2025, Galicia 10.11.9). Con las circunstancias, la deducción es `min(45 % × base, 9.000)`.
- **Art. 5.Diez.2:** «el porcentaje de deducción aplicable para las inversiones en las que se den estas circunstancias será del 45 por 100 (30 por 100 + 15 por 100) y el límite de 35.000 euros aplicable para el cálculo de la deducción, en estos casos, es independiente del límite general de 20.000 euros» (Manual práctico Renta 2025, Galicia, <https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/comunidad-autonoma-galicia/inversion-adquisicion-acciones-participaciones.html>). La inversión en acciones deduce `min(45 % × base, 35.000)` y el préstamo o garantía sigue al 30 % con el límite de 20.000.

**Decisión:** se aplica el criterio de la AEAT. La spec de W2-GA-07 añade la entrada de las circunstancias al scope de financiación. **Lección para las tandas siguientes:** un cruce Coder/Oracle al 100 % no garantiza la lectura correcta si los dos comparten la misma interpretación; los topes «adicionales» se contrastan siempre con el Manual de la AEAT.

### 7. Galicia, art. 5.Once.1: la «deducción total» no se redondea antes de prorratear

El Coder y el Oracle de W2-GA-08 modelaban `total_deduction` en `money`: el 15 % se redondeaba a céntimos y después se dividía por cuatro. Con una base de $0.90 daba 0,14 ÷ 4 = 0,035 → $0.04, frente a 0,135 ÷ 4 = 0,03375 → $0.03. El texto no fija esa «deducción total» en euros —el párrafo segundo la define por remisión («La deducción total calculada conforme al párrafo anterior se prorrateará por partes iguales…»)— y el Manual práctico de Renta 2025 (Galicia, 10.11.11) solo añade el tope de 4.000 euros, sin importe intermedio ni ejemplo con dos decimales.

**Decisión:** toda la cadena —el 15 % y el prorrateo en cuatro— se arrastra en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.c.2, §3.c.3, §3.d.1 y AGENTS.md §5.4). Base de $0.90 → $0.03; $10,000.13 → $375.00 (no $375.01); $10,000.40 → $375.02 (medio céntimo exacto al alza). La `catala-metadata` de W2-GA-08 se recongela con `total_deduction` en `decimal` (huella `dcf22dac…4480ff`) y los casos del Oracle afectados se recalculan con el cálculo a la vista, anotados como recálculo de auditoría.

### 8. Galicia, art. 5.Veinticinco: el tope de 105 euros y la beca son por descendiente

El Oracle de W2-GA-14 escaló dos dudas con `needs_adr` sobre el contrato congelado, que recibía una
sola base agregada y un solo contador:

1. **Tope por descendiente.** El art. 5.Veinticinco.1 dice «La deducción tendrá como límite 105 euros
   **por descendiente matriculado**», y el contrato solo permitía `min(15 % × base, 105 × n)`. Las dos
   lecturas coinciden mientras ningún descendiente agote su tope y divergen cuando uno lo agota y otro
   no: con dos descendientes y gastos de 1.000,00 y 100,00 euros, el agregado da 165,00 y el reparto
   por descendiente `min(150,00; 105,00) + 15,00 = 120,00`.
2. **Beca por descendiente.** El BOE dice «Esta deducción será incompatible con cualquier beca o ayuda
   pública percibida en el periodo impositivo del que se trate que cubra [libros y material] y que se
   refieran al mismo curso escolar», y remata que «las personas beneficiarias […] no podrán aplicar
   esta deducción con respecto a los gastos correspondientes al mismo curso escolar». El Manual
   práctico de Renta 2025 lo particulariza: «para cada descendiente consignará el importe satisfecho
   con derecho a deducción y el número de personas con derecho a aplicarla» e «incompatible, para el
   mismo descendiente». Con un único booleano, una beca de un hijo anulaba la deducción de los dos.

**Decisión:** se modela el precepto por descendiente. La `catala-metadata` de W2-GA-14 se recongela con
una estructura `GaliciaSchoolMaterialsExpense` (`deductible_expense`, `public_scholarship_for_same_school_year`)
y una entrada `descendants content list of GaliciaSchoolMaterialsExpense`; el scope calcula
`Σ desc. sin beca min(15 % × gasto, 105,00)` con suelo en `$0` (ADR 003 §4.1) y un solo redondeo por
cada sumando (`Money.min` y `Money.max` sobre el producto ya compuesto, ADR 003 §3.d.1). Llegan solo los
descendientes del apartado 2 (los que dan derecho al mínimo por descendientes), como ya exigía la spec.

**Alcance del contrato:** los topes de gasto de la Orden de la Consellería de Hacienda de 26 de marzo
de 2026 (300 euros por periodo impositivo y 150 euros en material escolar deportivo) y el prorrateo del
apartado 3 son límites de la base y del llamador: la entrada es el gasto **ya acotado y atribuido**, y
así se documenta en el comentario del campo.

**Precisión de la renta per cápita:** `per_capita_family_income` pasa de `money` a `decimal` (ADR 003
§3.c.2): el cociente se compara exacto con 30.000 euros y sin redondeo intermedio, de modo que
90.000,01 / 3 = 30.000,003… no concede la deducción. Los casos del Oracle afectados por el reparto por
descendiente se recalculan con el cálculo a la vista y se anotan como recálculo de auditoría. La huella
nueva de la spec queda en `docs/wave2_backlog/galicia.json` (ticket `W2-GA-14` y `planner_freeze`).

### 9. La mitad del art. 77.1.a) se redondea en cada capa, y con un agregado impar las dos mitades suman un céntimo de más

El art. 77.1.a) manda restar «El 50 por ciento del importe total de las deducciones previstas en los
apartados 2, 3, 4 y 5 del artículo 68» de la cuota íntegra **autonómica**, y el art. 67.1.b) resta el
mismo 50 % de la **estatal**. Las dos capas reciben el importe total agregado y cada una calcula su
mitad: no hay una mitad única que se reparta. Con un total de un número impar de céntimos la mitad es
medio céntimo y cada capa la redondea como puede.

**Decisión:** cada capa redondea su propia mitad, con el convenio de su spec congelada:

- `State_deductions` (W1-16, art. 67.1.b) y `GaliciaTaxLiability` (W2-GA-15, art. 77.1.a) llevan la
  mitad en `money`: `agregado * 50 %` con un solo redondeo al céntimo y alejándose de cero. Las dos
  capas dan **el mismo céntimo**, porque comparten tipo y fórmula.
- `MadridRegionalSettlement` (W2-M-18) la lleva en `decimal`, como fija su spec congelada: el medio
  céntimo entra en el único redondeo de la cuota líquida autonómica.

**Consecuencia, documentada y no corregida aquí:** con un agregado impar la suma de las dos mitades
practicadas puede separarse un céntimo del importe legal (0,01 € de deducciones: la estatal resta 0,01
y la autonómica gallega otros 0,01, 0,02 en total; Madrid resta 0,005, que su redondeo final absorbe).
Es una limitación del reparto entre capas, no del cálculo de cada una, y la invariante que se exige es
`|mitad estatal + mitad autonómica − mitad legal| <= 0,01`. La arregla un re-congelado que alinee
Madrid con `money`; mientras tanto, la divergencia queda fijada por los casos de medio céntimo de los
dos Oracles y por la invariante del fuzzing.

### 10. Comunitat Valenciana, art. 4.Uno.z): los dos porcentajes topados son sumandos de una sola deducción (recongela W2-CV-20)

Cruce de W2-CV-20. La spec congelada pedía a la vez el redondeo único (sus `rounding_notes`: el 30 % y el 15 % en `decimal`, topados por separado y sumados antes de convertir) y dos internos en `money`, `base_deduction` y `additional_deduction`, que obligan a redondear cada porcentaje. Las dos piezas no se pueden cumplir a la vez: con 21.999,92 euros de inversión y las condiciones del número 2, la cadena exacta da 6.599,976 + 3.299,988 = 9.899,964 → **9.899,96**, y los sumandos redondeados dan 6.599,98 + 3.299,99 = **9.899,97**. Los dos sumandos son productos porcentuales topados, no importes que el precepto nombre por sí mismos (ADR 003 §3.c.2). **Decisión:** el mismo criterio que §7: se recongela `ValenciaBusinessInvestmentDeduction` con `base_deduction` y `additional_deduction` en `decimal` (huella `a7be7415…`). Cada sumando se topa en `decimal` (6.600 y 15.000 euros) y la suma se convierte a `money` una sola vez. Vale para cualquier deducción que sume dos porcentajes topados sobre la misma base.

**Caso de control:** inversión de 21.999,92 euros, sin subvención y con las condiciones del número 2: **9.899,96**.

### 11. Comunitat Valenciana, art. 4.Uno.ac), ad) y ae): se prorratea la base y el límite es por contribuyente (W2-CV-22 y W2-CV-18)

Cruces de W2-CV-22 y W2-CV-18. Las letras ac) y ad) dicen «la base de la deducción se prorrateará entre ellos por partes iguales» y «El límite de deducción se establecerá por contribuyente» (`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`, líneas 694, 720 y 722), y la letra ae).3.º tiene la misma estructura. La segunda `rounding_notes` de W2-CV-22 decía lo contrario: el porcentaje y el tope de 150 euros antes del prorrateo. **Decisión:** se sigue el texto. La deducción de cada declarante es `min(porcentaje × (base ÷ n); límite × coeficiente del art. 4.Cinco)`, con `n` acotado a 1 y toda la cadena en `decimal` con una sola conversión a `money`. No es el caso del ADR 007 §6 (Asturias), donde la ley prorratea «la deducción» ya topada. Se corrige la `rounding_notes` de W2-CV-22; la `catala-metadata` no cambia, y el Coder y el Oracle de los dos tickets ya implementan esta lectura.

**Casos de control** (letra ad), base de 1.000,00, 15 %): un declarante: **150,00**; dos declarantes: **75,00** cada uno (15 % de 500,00, por debajo de su límite de 150,00).

## Consecuencias y pruebas asociadas (`tests/golden_aeat/`)

- Los Coders y los Oracles de `W2-GA-04`, `W2-GA-02`, `W2-M-02`, `W2-M-03`, `W2-M-14`, `W2-GA-14`,
  `W2-GA-15` y `W2-M-18` implementan y prueban estas reglas. Las notas de cada ticket remiten a este ADR.
- Los casos de frontera que piden estas decisiones son: 2 y 3 hijos (y 3 con categoría especial) en Galicia; base del art. 14 de Madrid con deducciones que superan la cuota (debe quedar en $0); y un descendiente fallecido en el mínimo autonómico.
- Si un caso oficial contradice cualquiera de las decisiones 1, 3 o 4, este ADR pasa a «Reemplazado» y se corrige el módulo.
