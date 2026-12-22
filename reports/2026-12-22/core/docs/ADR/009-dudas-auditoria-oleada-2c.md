# ADR-009: Dudas `needs_adr` de la auditoría a posteriori de la Oleada 2C

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Opus integrador de la Oleada 2C)
- **Ámbito:** `W2-IB-07`, `W2-IB-11`, `W2-IB-13`, `W2-LR-08`, `W2-LR-11`, `W2-LR-13`, `W2-LR-14`,
  `W2-AS-12` y `W2-CV-10`
- **Fuentes:** `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md`,
  `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md`, la ley asturiana y la valenciana fijadas en
  `sources/MANIFEST.json`; `docs/ADR/005-…` §19, `docs/ADR/006-…` §15 y §18, `docs/ADR/007-…` §6.
- **Origen:** los cierres JSON de los auditores (`docs/ticket_reports/<ticket>__auditor.json` de las
  ramas `wave-2c/<ticket>/auditor*`), del Oracle de `W2-CV-10` y del Coder de `W2-AS-12:fix1`.

## Contexto

La auditoría a posteriori de la Oleada 2C (auditor ciego por ticket, HANDOFF §4) dejó nueve dudas
con `needs_adr`. En siete el defecto no se puede corregir sin cambiar la `catala-metadata` congelada:
el Coder no puede expresar con esos campos lo que dice el texto, y el Oracle tampoco puede probarlo.
En dos (§1 y §5) la interfaz basta y lo que falta es una decisión de lectura.

## Decisiones

### 1. `W2-IB-07`, art. 4 ter: el límite del 50 % de la cuota se aplica **después** del prorrateo

«1.800 euros por cada descendente […] con el límite del 50 % de la cuota íntegra autonómica» y «la
deducción se prorrateará por partes iguales en la declaración de cada uno». El límite es una
magnitud **de cada declaración** (su propia cuota íntegra autonómica), no un importe que se
comparte: acotarlo antes de repartir obligaría a escoger la cuota de uno de los ascendientes. La
regla 2 de la red de seguridad (acotar antes de prorratear, ADR 007 §6) es para topes que son un
**importe** de la deducción compartida (por vehículo, por vivienda, por descendiente), no para un
porcentaje de la cuota del propio declarante. **Se confirma el módulo** (`min(1.800 × n ÷ k; 50 % ×
cuota propia)`) y el caso `Test_Oracle_W2IB07_Higher_Education_Prorate_Then_Cap` ($500.00). Sin
recongelado; el auditor cierra citando este apartado.

### 2. `W2-IB-11`, art. 6 quinquies.1 y .4: `care_expenses` necesita sus requisitos en la interfaz

El texto solo alcanza a los servicios prestados «al contribuyente o a cada uno de los ascendientes
del contribuyente mayores en ambos casos de 65 años», y el apartado 4 añade el grado de discapacidad
del 33 % y el derecho al mínimo por discapacidad. **Recongelado:** el Planner da a `care_expenses`
el significado de gasto de los servicios prestados al propio contribuyente y añade las entradas
booleanas de sus requisitos (mayor de 65 años y los del apartado 4, en los términos literales de la
ley), o lo retira si el texto no lo sostiene. El Coder condiciona el sumando a esas entradas.

### 3. `W2-IB-13`, art. 7.1: la cita congelada se sustituye por el texto real

La metadata cita entre comillas «La deducción total aplicada no puede exceder de 6.000 euros por
contribuyente», frase que no existe en `sources/`. **Recongelado:** el Planner copia la cita literal
(«El importe máximo de esta deducción es de 6.000 euros por ejercicio» y, para la conjunta, «6.000
euros por cada contribuyente de la unidad familiar que haya efectuado la inversión») y corrige la
referencia a los párrafos. Si la cita corregida cambia el modelo (tope por ejercicio frente a tope por
contribuyente en conjunta), el recongelado lo refleja.

### 4. `W2-LR-11`, art. 32.14.g) y 32.16: el tope del 30 % solo alcanza al apartado 14

«La suma de las deducciones de este apartado 14 no podrá exceder […] el límite del 30 % de la cuota
íntegra autonómica.» La deducción del apartado 15 no está enumerada: solo la limita el art. 32.16
(la cuota líquida no puede quedar negativa), que aplica el cierre. **Recongelado** con dos agregados
(apartado 14 acotado al 30 %, apartado 15 sin ese tope) y casos que separen los dos.

### 5. `W2-LR-08`, art. 32.13: un único reparto entre los cónyuges

«En el caso de matrimonios en régimen de gananciales que presenten declaraciones individuales, se
prorrateará el importe de las deducciones por partes iguales.» `invoice_holders` y
`taxpayers_sharing_deduction` describen **el mismo** reparto entre las mismas personas: no se
multiplican. **Sin recongelado:** la fracción es `1 ÷ max(invoice_holders; taxpayers_sharing_deduction;
1)`. Caso de control: bicicleta de 400,00 €, límite de 50,00, dos cónyuges en gananciales titulares
de la factura → **25,00** por cónyuge (no 12,50). Coder y Oracle corrigen sus casos.

### 6. `W2-LR-13`, art. 32.19: el límite de 100 euros es por contribuyente

«La cuantía de 100 euros de deducción podrá aplicarse por cada uno de los contribuyentes que cumplan
los requisitos.» Un `fees_paid` agregado no lo expresa. **Recongelado** con los importes por
contribuyente (`list of money`, uno por contribuyente que cumple los requisitos) y la suma de
`min(importe; 100)`. Caso de control: 150,00 y 40,00 → **140,00**.

### 7. `W2-LR-14`, DT 2.ª: la letra a) usa la base conjunta de la DT 2.ª 3, sin la minoración de la 2.ª 2

La DT 2.ª 2 minora los 9.040 euros en la base estatal de la DT 18.ª LIRPF solo para «las letras b) y
c)». La rehabilitación es la letra a) y su tope es el de la DT 2.ª 3 («base máxima anual conjunta de
las deducciones por rehabilitación […] y por obras de adecuación […], reguladas en las letras a) y
d) […], se establece en 9.040 euros»), sin minoración; la base consumida la descuenta ya `W2-LR-15`.
**Recongelado** del scope de rehabilitación. Caso de control: 20.000,00 satisfechos y base estatal
de 193,00 → **452,00** al 5 % (sobre 9.040,00).

### 8. `W2-AS-12`, art. 14 sexies.2: el tope de 300 euros es por descendiente y se reparte después

Mismo criterio que `W2-AS-10` (art. 14 bis.6) y `W2-AS-17` (ADR 007 §6): un tope en importe por
descendiente se aplica antes del reparto entre los contribuyentes que lo comparten. **Recongelado**
con el número de contribuyentes que comparten cada descendiente (una `list of integer` paralela a la
de gastos, o una estructura por descendiente). Caso de control: dos contribuyentes del mismo grado y
4.000,00 € de gasto → `min(300,00; 400,00) = 300,00` → **150,00** cada uno.

### 9. `W2-CV-10`, art. 4.Uno.l) y 4.Dos: dos entradas que faltan

- **Letra l), grado del 33 %:** la ley exige grado ≥ 33 %, naturaleza «intelectual o mental» y
  reconocimiento «de manera permanente». Se aplica el criterio del ADR 005 §19 (letra h): booleano
  propio `permanent_intellectual_or_mental_disability`, que el tramo del 33 % exige.
- **Apartado Dos, letra m):** el requisito de incremento del patrimonio comprobado alcanza a «las
  letras j, k, l, m y o». `ValenciaPublicAidHomeDeduction` recibe también
  `wealth_increase_covers_investment` y niega la deducción cuando no se cumple.

**Recongelado** de las dos entradas; el resto de la spec de `W2-CV-10` no cambia.

## Consecuencias

- Los recongelados (§2, §3, §4, §6, §7, §8 y §9) los hace un Planner por comunidad, **solo** en los
  tickets citados y con nueva huella; el resto del fragmento no se toca. Pasan `wire_wave2.py
  <ccaa> --typecheck` antes de entregar.
- Después, el Coder pega la metadata nueva y ajusta el módulo y su test, y el Oracle rehace a mano
  los casos afectados desde el BOE y este ADR (sin ver el código). Los casos de control de cada
  apartado son obligatorios para los dos.
- El auditor de cada ticket vuelve a auditar tras la fusión. En §1 lo hace ya, sin más cambios.
