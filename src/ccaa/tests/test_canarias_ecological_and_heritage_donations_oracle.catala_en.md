> Using Canarias_ecological_and_heritage_donations

# Tests (Oracle) — W2-CA-04 Donaciones con finalidad ecológica y para el patrimonio histórico de Canarias, con sus requisitos

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde la spec congelada, con la aritmética escrita al lado de cada caso, y no proceden
de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests:
si un caso falla, el hallazgo es que el módulo o la especificación están mal, y se escala con el
cierre JSON del ticket; **no se ajusta el caso**.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`), artículos 3 (líneas 128-140), 4 (líneas 142-156) y 5
(líneas 207-217). Spec congelada por el Planner en `docs/wave2_backlog/canarias.json`, huella
`4e190c676f25c8ce103ff9f508a4069f918c6d5719b8e8b9b456a4b8d44eff40`.

## 0. Los dos preceptos y el bloque de requisitos (cita literal por cláusulas)

**Artículo 3. Deducción por donaciones con finalidad ecológica.**

- Apartado 1: «Los contribuyentes podrán deducirse el 10 por 100, y con el límite del 10 por 100 de
  la cuota íntegra autonómica, del importe de las donaciones dinerarias puras y simples efectuadas
  durante el período impositivo a cualquiera de las siguientes instituciones:» seguido de las letras
  a) (entidades públicas dependientes de la Comunidad Autónoma de Canarias, cabildos insulares o
  corporaciones municipales canarias, «cuya finalidad sea la defensa y conservación del medio
  ambiente») y b) (entidades sin fines lucrativos y beneficiarias del mecenazgo de los arts. 2 y 16
  de la Ley 49/2002, «siempre que su fin exclusivo sea la defensa del medio ambiente y se hallen
  inscritas en los correspondientes registros de la Comunidad Autónoma de Canarias»).
- Apartado 2: «El importe de la deducción no podrá exceder de 150 euros.»

**Artículo 4. Deducción por donaciones para la rehabilitación o conservación del patrimonio
histórico de Canarias.**

- Apartado 1: «Los contribuyentes podrán deducirse el 20 por 100, y con el límite del 10 por 100 de
  la cuota íntegra autonómica, de las cantidades donadas para la rehabilitación o conservación de
  bienes que se encuentren en el territorio de la Comunidad Autónoma de Canarias que formen parte del
  patrimonio histórico de Canarias y estén inscritos en el Registro Canario de Bienes de Interés
  Cultural o incluidos en el Inventario de Bienes Muebles a que se refiere la Ley 4/1999, de 15 de
  marzo, de Patrimonio Histórico de Canarias», más la exigencia de que, «cuando se trate de edificios
  catalogados formando parte de un conjunto histórico de Canarias», las donaciones se hagan a las
  entidades de las letras a), b) y c).
- Apartado 2: «El importe de la deducción no podrá exceder de 150 euros.»

**Artículo 5. Requisitos.** «exigirá el cumplimiento de los requisitos siguientes:» a) certificación
de la entidad donataria con el NIF, los datos del donante y de la entidad, «fecha y destino del
donativo, y su importe, cuando este sea dinerario»; b) certificación del proyecto de interés en la
deducción del art. 4-bis; c) «mención expresa de que la donación se haya efectuado de manera
irrevocable y de que la misma se ha aceptado».

## 1. Cómo se deducen los valores esperados

La superficie publicada del ticket son las dos salidas: `ecological_donations_deduction` (art. 3) y
`heritage_donations_deduction` (art. 4). Las cuatro magnitudes `internal` que la spec congelada
declara en cada *scope* (`quota_limit`, `annual_limit`, `donation_deduction_before_limits`) no son
accesibles desde un subscope, así que se comprueban **a través de la salida**, que es lo único que el
consumidor ve.

De los dos preceptos se deducen tres operaciones por *scope* y ninguna más:

1. **El porcentaje del importe de la donación.** Art. 3.1 «el 10 por 100 […] del importe de las
   donaciones dinerarias puras y simples»; art. 4.1 «el 20 por 100 […] de las cantidades donadas». La
   donación llega como `money` de dos decimales y el porcentaje se compone en `decimal`, convirtiendo
   a `money` una sola vez (ADR 003 §3.c.1 y §3.d.1). Esa conversión **redondea mitad al alza**, no
   trunca (ADR 003 §3.d.1, con las seis cifras oficiales del Manual de Renta 2025): por eso
   `0,10 × $0,05 = 0,005` da `$0.01` y no `$0.00`, y `0,10 × $1.234,55 = 123,455` da `$123.46` y no
   `$123.45`. Los dos casos que discriminan redondeo de truncamiento en cada *scope* están marcados
   como tales; el resto de importes se han elegido con dos decimales exactos para que ningún otro
   caso dependa de esa decisión.
2. **El límite del 10 por 100 de la cuota íntegra autonómica.** Art. 3.1 y art. 4.1: «con el límite
   del 10 por 100 de la cuota íntegra autonómica». El límite es él mismo un importe legal, de modo
   que su redondeo intermedio es legítimo y no es un artefacto (ADR 003 §3.c.2): `10 % × C` en
   `decimal` y una conversión a `money`. Con `C = $1.000,05` el límite exacto es `100,005` y el
   importe legal es `$100.01`; con `C = $999,90` es `99,99` → `$99.99`; con `C = $1.000,10` es
   `100,01` → `$100.01`.
3. **El tope de 150 euros y el suelo en `$0`.** Art. 3.2 y art. 4.2: «El importe de la deducción no
   podrá exceder de 150 euros». «No podrá exceder» es `≤` (ADR 003 §1.1): una deducción de exactamente
   `$150.00` se aplica íntegra y solo se pierde el exceso, porque ninguno de los dos apartados prevé
   arrastre a ejercicios siguientes. Los tres topes son **acumulativos** —la deducción es el menor de
   los tres importes— y el de 150 euros no se prorratea. La salida es una minoración de la cuota y se
   acota en `$0` (ADR 003 §4.1, regla de las deducciones de la Oleada 2): donación negativa, cuota
   negativa o las dos negativas dan `$0.00`.

**Invariante que fija los tres topes.** Como los tres importes que compiten —porcentaje de la
donación, 10 % de la cuota y 150 euros— se comparan entre sí y los dos últimos son importes legales de
dos decimales, el resultado de aplicar los mínimos antes o después de convertir el porcentaje a
`money` coincide siempre: si `x ≤ L` con `L` de dos decimales, también `redondeo(x) ≤ L`, y si
`x > L` las dos vías devuelven `L`. Por eso ninguno de los casos de este fichero depende del orden
interno del `Money.min`, y las únicas decisiones que sí discriminan son las de redondeo del punto 1 y
del punto 2.

**Artículo 5: los requisitos son del llamador, no del módulo.** El art. 5 no añade ningún importe ni
ningún porcentaje: impone la certificación de la entidad donataria, el destino y el importe del
donativo, la certificación del proyecto en la deducción del art. 4-bis y la irrevocabilidad con
aceptación. Nada de eso es un dato que el *scope* reciba —la spec congelada no declara ni una entrada
booleana de elegibilidad—, de modo que se modela como precondición documentada del llamador (ADR 003
§4.4): quien invoca los dos *scopes* ya ha calificado la donación como dineraria, pura y simple,
irrevocable, aceptada, certificada y hecha a una entidad de las letras a) o b) del art. 3 o de las
letras a), b) y c) del art. 4. Por eso **no hay cadena de excepciones**: ver §5.

**Escala autonómica.** La escala de Canarias (art. 18 bis y arts. 74 y 76 LIRPF) **no es la superficie
de este ticket**: es el ticket W2-CA-01 (`Canarias_scale`, `src/ccaa/2026/canarias/canarias_scale.catala_en.md`),
donde se prueban sus tramos en sus límites y la coherencia de su columna «cuota íntegra» conforme al
ADR 003 §1.2. Aquí solo se comprueba que el 10 % se aplica sobre **la cuota íntegra autonómica
recibida como un todo**, y para eso dos casos de cada *scope* componen esa cuota como suma de una
parte general y una parte del ahorro (arts. 74 y 76 LIRPF: la cuota íntegra autonómica es la suma de
las cuantías de las dos bases liquidables).

## 2. Art. 3 — Deducción por donaciones con finalidad ecológica (10 %, límite 10 % de la cuota, tope `$150.00`)

### 2.01. Donación nula

«el 10 por 100 […] del importe de las donaciones» con importe `$0.00`: 0,10 × 0,00 = `$0.00`. El
límite del 10 % de `$10,000.00` es `$1,000.00` y el tope `$150.00`; manda el suelo: `$0.00`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Donacion_Cero:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Donacion_Cero:
  definition result.donation_amount equals $0.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_donations_deduction = $0.00
```

### 2.02. Un céntimo de donación (0,001 de deducción: redondea a cero)

0,10 × 0,01 = 0,001 → `$0.00` al céntimo más próximo. Está por debajo de medio céntimo, así que el
redondeo y el truncamiento coinciden y quien deja la deducción en cero es el redondeo, no el suelo.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Un_Centimo_De_Donacion:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Un_Centimo_De_Donacion:
  definition result.donation_amount equals $0.01
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_donations_deduction = $0.00
```

### 2.03. Medio céntimo exacto: `$0.05` de donación (discrimina redondeo de truncamiento)

0,10 × 0,05 = 0,005, exactamente medio céntimo. El ADR 003 §3.d.1 manda redondear mitad al alza en la
conversión única a `money`: la deducción es `$0.01`. **Caso discriminante:** si el módulo truncara en
lugar de redondear, devolvería `$0.00` y esta aserción fallaría.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Medio_Centimo_Exacto:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Medio_Centimo_Exacto:
  definition result.donation_amount equals $0.05
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_donations_deduction = $0.01
```

### 2.04. Nueve céntimos de donación (0,009)

0,10 × 0,09 = 0,009 → `$0.01`: por encima de medio céntimo. Fija el primer céntimo de deducción desde
el lado de la donación, sin que actúe ninguno de los dos topes.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Nueve_Centimos_De_Donacion:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Nueve_Centimos_De_Donacion:
  definition result.donation_amount equals $0.09
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_donations_deduction = $0.01
```

### 2.05. El 10 por 100 es exactamente el 10 por 100

0,10 × 1.000,00 = `$100.00`. Un tipo del 9 % daría `$90.00` y uno del 11 % daría `$110.00`, así que el
caso fija el tipo del art. 3.1 sin depender de ningún umbral.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Tipo_Del_Diez_Por_Ciento:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Tipo_Del_Diez_Por_Ciento:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_donations_deduction = $100.00
```

### 2.06. Donación corriente: `$250.00`

0,10 × 250,00 = `$25.00`. Ni el límite del 10 % (`$1,000.00`) ni el tope de 150 euros actúan.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Donacion_Corriente:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Donacion_Corriente:
  definition result.donation_amount equals $250.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_donations_deduction = $25.00
```

### 2.07. Tope de 150 euros: frontera inferior `$149.99`

0,10 × 1.499,90 = `149,99` → `$149.99`. Un céntimo por debajo del tope del art. 3.2, que no actúa.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Tope_Por_Debajo:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Tope_Por_Debajo:
  definition result.donation_amount equals $1,499.90
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_donations_deduction = $149.99
```

### 2.08. Tope de 150 euros: el tope exacto `$150.00`

0,10 × 1.500,00 = `150,00`, exactamente el tope. «No podrá exceder de 150 euros» es `≤` (ADR 003
§1.1), así que la deducción se aplica íntegra: `$150.00`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Tope_Exacto:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Tope_Exacto:
  definition result.donation_amount equals $1,500.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_donations_deduction = $150.00
```

### 2.09. Tope de 150 euros: frontera superior `$150.01` de deducción

0,10 × 1.500,10 = `150,01`, un céntimo por encima del tope. La deducción previa a los límites es
`$150.01` y el art. 3.2 la recorta a `$150.00`; el céntimo de exceso se pierde, porque el art. 3 no
prevé arrastre.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Tope_Por_Encima:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Tope_Por_Encima:
  definition result.donation_amount equals $1,500.10
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_donations_deduction = $150.00
```

### 2.10. El porcentaje se redondea mitad al alza: `$1,234.55` de donación

0,10 × 1.234,55 = `123,455`, exactamente medio céntimo → `$123.46` (ADR 003 §3.d.1). El límite del
10 % de `$10,000.00` es `$1,000.00` y el tope `$150.00`, así que ninguno de los dos actúa y el valor
esperado es el del porcentaje puro. **Caso discriminante:** truncando saldría `$123.45`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Porcentaje_Medio_Centimo:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Porcentaje_Medio_Centimo:
  definition result.donation_amount equals $1,234.55
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_donations_deduction = $123.46
```

### 2.11. Límite del 10 % de la cuota: frontera inferior `C = $999.90`

10 % × 999,90 = `99,99` → `$99.99`. La deducción del 10 % de la donación es 0,10 × 2.000,00 =
`$200.00`, y el tope de 150 euros también quedaría por encima, así que manda el límite de la cuota:
`$99.99`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Limite_Cuota_Por_Debajo:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Limite_Cuota_Por_Debajo:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $999.90
  assertion result.ecological_donations_deduction = $99.99
```

### 2.12. Límite del 10 % de la cuota: el límite exacto `C = $1,000.00`

10 % × 1.000,00 = `$100.00`. La deducción previa es `$200.00` y el tope de 150 euros no llega a
actuar, de modo que el límite del art. 3.1 recorta a `$100.00` y se aplica íntegro (ADR 003 §1.2: el
límite pertenece al tramo que cierra).

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Limite_Cuota_Exacto:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Limite_Cuota_Exacto:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $1,000.00
  assertion result.ecological_donations_deduction = $100.00
```

### 2.13. Límite del 10 % de la cuota: frontera superior `C = $1,000.10`

10 % × 1.000,10 = `100,01` → `$100.01`, un céntimo por encima del límite anterior. La deducción del
porcentaje (`$200.00`) sigue siendo mayor, así que el resultado es el límite: `$100.01`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Limite_Cuota_Por_Encima:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Limite_Cuota_Por_Encima:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $1,000.10
  assertion result.ecological_donations_deduction = $100.01
```

### 2.14. El límite de la cuota también redondea mitad al alza: `C = $1,000.05`

10 % × 1.000,05 = `100,005`, medio céntimo exacto. El límite es un importe legal y su redondeo
intermedio es legítimo (ADR 003 §3.c.2), redondeando mitad al alza (§3.d.1): `$100.01`. La deducción
del 10 % de la donación es 0,10 × 5.000,00 = `$500.00` y el tope `$150.00`; manda el límite.
**Caso discriminante:** truncando el límite saldría `$100.00`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Limite_Cuota_Medio_Centimo:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Limite_Cuota_Medio_Centimo:
  definition result.donation_amount equals $5,000.00
  definition result.regional_gross_tax equals $1,000.05
  assertion result.ecological_donations_deduction = $100.01
```

### 2.15. Los dos topes se acumulan; el de 150 euros no se prorratea

10 % × 2.000,00 = `$200.00` de límite de cuota y 0,10 × 2.000,00 = `$200.00` de deducción. Los dos
topes valen exactamente lo mismo y el mínimo es el de 150 euros del art. 3.2: `$150.00`. Es la
evidencia de que el tope en euros es independiente del límite proporcional y no se reparte.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Dos_Topes_Acumulados:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Dos_Topes_Acumulados:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $2,000.00
  assertion result.ecological_donations_deduction = $150.00
```

### 2.16. Cuota íntegra autonómica compuesta: general 800,00 + ahorro 400,00

El art. 74.2 y el art. 76 LIRPF componen la cuota íntegra autonómica como la suma de las cuantías de
la base liquidable general y de la del ahorro, de modo que `regional_gross_tax` es el total
`$1,200.00`. 10 % × 1.200,00 = `$120.00`; la deducción del porcentaje es 0,10 × 2.000,00 = `$200.00` y
el tope `$150.00`, así que manda el límite: `$120.00`. Si el 10 % se aplicara solo a la parte general
(800,00) el límite sería `$80.00` y el caso fallaría: por eso discrimina.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Cuota_Compuesta:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Cuota_Compuesta:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $1,200.00
  assertion result.ecological_donations_deduction = $120.00
```

### 2.17. Donación negativa: suelo en `$0` (`negative_money`)

Una donación de `-$1,000.00` es una entrada fuera de dominio que el texto no regula. 0,10 × (−1.000,00)
= −100,00, y una minoración de la cuota no puede ser negativa: ADR 003 §4.1 la acota en `$0.00`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Donacion_Negativa:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Donacion_Negativa:
  definition result.donation_amount equals -$1,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_donations_deduction = $0.00
```

### 2.18. Cuota íntegra negativa: suelo en `$0` (`negative_money`)

Una cuota de `-$1,000.00` da un límite de −100,00, también fuera de dominio. El suelo de la deducción
deja la salida en `$0.00` aunque la donación sea positiva.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Cuota_Negativa:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Cuota_Negativa:
  definition result.donation_amount equals $500.00
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.ecological_donations_deduction = $0.00
```

### 2.19. Las dos entradas negativas

`-$1,000.00` de donación y `-$1,000.00` de cuota: el porcentaje da −100,00 y el límite −100,00. La
salida sigue siendo `$0.00`; el suelo no se dobla ni produce un importe positivo.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Dos_Entradas_Negativas:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Dos_Entradas_Negativas:
  definition result.donation_amount equals -$1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.ecological_donations_deduction = $0.00
```

### 2.20. Cuota cero con donación positiva: límite nulo

10 % × 0,00 = `$0.00`. La declaración existe pero no tiene cuota íntegra autonómica; el límite del
art. 3.1 deja la deducción en `$0.00` aunque la donación sea de `$1,000.00`. Es la evidencia de
`zero_divisor` que admite este módulo: el art. 3 no divide por ninguna magnitud —el backlog declara
`zero_divisor_fields` vacío—, pero si algún día el límite se obtuviera con un cociente, el
denominador sería esta cuota y aquí vale cero.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Cuota_Cero:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Cuota_Cero:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $0.00
  assertion result.ecological_donations_deduction = $0.00
```

### 2.21. Las dos entradas a cero

`$0.00` y `$0.00`: `$0.00`. No puede producirse ni un céntimo de deducción, y tampoco un `Conflict`
por comparar dos importes nulos.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Todo_Cero:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Todo_Cero:
  definition result.donation_amount equals $0.00
  definition result.regional_gross_tax equals $0.00
  assertion result.ecological_donations_deduction = $0.00
```

### 2.22. Tributación conjunta: el tope de 150 euros es por contribuyente, no por declaración

El art. 3.2 limita el importe «de la deducción», y el Manual de Renta 2025 —que la spec congelada
cita en su comentario— concreta que en tributación conjunta cada contribuyente aplica su límite
individual de 150 euros mientras el 10 % se calcula sobre la cuota conjunta. El *scope* se invoca una
vez por contribuyente con la donación de cada uno y la cuota conjunta: con la donación de
`$2,000.00` de uno de ellos y una cuota de `$10,000.00`, el resultado es `$150.00` y no `$75.00` (que
sería el reparto a medias que el texto no manda).

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Ecologicas_Tope_Por_Contribuyente:
  output result scope Canarias_ecological_and_heritage_donations.CanariasEcologicalDonationsDeduction

scope Test_Canarias_Donaciones_Ecologicas_Tope_Por_Contribuyente:
  definition result.donation_amount equals $2,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_donations_deduction = $150.00
```

## 3. Art. 4 — Deducción por donaciones para el patrimonio histórico (20 %, límite 10 % de la cuota, tope `$150.00`)

### 3.01. Donación nula

«el 20 por 100 […] de las cantidades donadas» con importe `$0.00`: 0,20 × 0,00 = `$0.00`. Límite del
10 % de `$10,000.00` = `$1,000.00`; tope `$150.00`; manda el suelo: `$0.00`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Donacion_Cero:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Donacion_Cero:
  definition result.donation_amount equals $0.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 3.02. Un céntimo de donación (0,002 de deducción)

0,20 × 0,01 = 0,002 → `$0.00`. Por debajo de medio céntimo: redondeo y truncamiento coinciden.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Un_Centimo_De_Donacion:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Un_Centimo_De_Donacion:
  definition result.donation_amount equals $0.01
  definition result.regional_gross_tax equals $10,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 3.03. Dos céntimos de donación (0,004)

0,20 × 0,02 = 0,004 → `$0.00`. Sigue por debajo del primer céntimo de deducción.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Dos_Centimos_De_Donacion:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Dos_Centimos_De_Donacion:
  definition result.donation_amount equals $0.02
  definition result.regional_gross_tax equals $10,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 3.04. Primer céntimo de deducción: `$0.03` de donación (discrimina redondeo de truncamiento)

0,20 × 0,03 = 0,006 → `$0.01` por el redondeo mitad al alza del ADR 003 §3.d.1. **Caso
discriminante:** truncando saldría `$0.00`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Primer_Centimo:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Primer_Centimo:
  definition result.donation_amount equals $0.03
  definition result.regional_gross_tax equals $10,000.00
  assertion result.heritage_donations_deduction = $0.01
```

### 3.05. El 20 por 100 es exactamente el 20 por 100

0,20 × 500,00 = `$100.00`. Un tipo del 19 % daría `$95.00` y uno del 21 % daría `$105.00`, así que el
caso fija el tipo del art. 4.1.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Tipo_Del_Veinte_Por_Ciento:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Tipo_Del_Veinte_Por_Ciento:
  definition result.donation_amount equals $500.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.heritage_donations_deduction = $100.00
```

### 3.06. Donación corriente: `$600.00`

0,20 × 600,00 = `$120.00`. Ni el límite del 10 % (`$1,000.00`) ni el tope de 150 euros actúan: es el
porcentaje puro del art. 4.1.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Donacion_Corriente:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Donacion_Corriente:
  definition result.donation_amount equals $600.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.heritage_donations_deduction = $120.00
```

### 3.07. El porcentaje se redondea mitad al alza: `$617.28` de donación

0,20 × 617,28 = `123,456`, medio céntimo exacto → `$123.46` (ADR 003 §3.d.1). Límite del 10 % de
`$10,000.00` = `$1,000.00` y tope `$150.00`: ninguno actúa. **Caso discriminante:** truncando saldría
`$123.45`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Porcentaje_Medio_Centimo:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Porcentaje_Medio_Centimo:
  definition result.donation_amount equals $617.28
  definition result.regional_gross_tax equals $10,000.00
  assertion result.heritage_donations_deduction = $123.46
```

### 3.08. Tope de 150 euros: frontera inferior `$149.99`

0,20 × 749,95 = `149,99` → `$149.99`. Un céntimo por debajo del tope del art. 4.2, que no actúa.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Tope_Por_Debajo:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Tope_Por_Debajo:
  definition result.donation_amount equals $749.95
  definition result.regional_gross_tax equals $10,000.00
  assertion result.heritage_donations_deduction = $149.99
```

### 3.09. Tope de 150 euros: el tope exacto `$150.00`

0,20 × 750,00 = `150,00`, exactamente el tope. «No podrá exceder de 150 euros» es `≤` (ADR 003 §1.1):
la deducción se aplica íntegra, `$150.00`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Tope_Exacto:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Tope_Exacto:
  definition result.donation_amount equals $750.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.heritage_donations_deduction = $150.00
```

### 3.10. Tope de 150 euros: frontera superior `$150.01` de deducción

0,20 × 750,05 = `150,01`, un céntimo por encima del tope. La deducción previa a los límites es
`$150.01` y el art. 4.2 la recorta a `$150.00`; el exceso se pierde, porque el art. 4 no prevé
arrastre.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Tope_Por_Encima:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Tope_Por_Encima:
  definition result.donation_amount equals $750.05
  definition result.regional_gross_tax equals $10,000.00
  assertion result.heritage_donations_deduction = $150.00
```

### 3.11. Límite del 10 % de la cuota: frontera inferior `C = $999.90`

10 % × 999,90 = `99,99` → `$99.99`. La deducción del porcentaje es 0,20 × 1.000,00 = `$200.00` y el
tope de 150 euros queda por encima: manda el límite de la cuota.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Limite_Cuota_Por_Debajo:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Limite_Cuota_Por_Debajo:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $999.90
  assertion result.heritage_donations_deduction = $99.99
```

### 3.12. Límite del 10 % de la cuota: el límite exacto `C = $1,000.00`

10 % × 1.000,00 = `$100.00`. La deducción previa es `$200.00`; el límite recorta a `$100.00` y se
aplica íntegro (ADR 003 §1.2).

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Limite_Cuota_Exacto:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Limite_Cuota_Exacto:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $1,000.00
  assertion result.heritage_donations_deduction = $100.00
```

### 3.13. Límite del 10 % de la cuota: frontera superior `C = $1,000.10`

10 % × 1.000,10 = `100,01` → `$100.01`. La deducción del porcentaje (`$200.00`) sigue siendo mayor.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Limite_Cuota_Por_Encima:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Limite_Cuota_Por_Encima:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $1,000.10
  assertion result.heritage_donations_deduction = $100.01
```

### 3.14. El límite de la cuota redondea mitad al alza: `C = $1,000.05`

10 % × 1.000,05 = `100,005` → límite legal `$100.01` (ADR 003 §3.c.2 y §3.d.1). La deducción del
porcentaje es 0,20 × 5.000,00 = `$1,000.00` y el tope `$150.00`, así que manda el límite.
**Caso discriminante:** truncando el límite saldría `$100.00`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Limite_Cuota_Medio_Centimo:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Limite_Cuota_Medio_Centimo:
  definition result.donation_amount equals $5,000.00
  definition result.regional_gross_tax equals $1,000.05
  assertion result.heritage_donations_deduction = $100.01
```

### 3.15. Límite de la cuota por debajo del tope: `C = $800.00` con donación `$1,000.00`

10 % × 800,00 = `$80.00`; 0,20 × 1.000,00 = `$200.00`. El mínimo es el límite de la cuota y no el tope
de 150 euros: `$80.00`. Fija que el tope en euros no se aplica antes que el proporcional.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Limite_Menor_Que_El_Tope:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Limite_Menor_Que_El_Tope:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $800.00
  assertion result.heritage_donations_deduction = $80.00
```

### 3.16. Los dos topes empatan y manda el de 150 euros

10 % × 2.000,00 = `$200.00` de límite de cuota y 0,20 × 1.000,00 = `$200.00` de deducción. El mínimo
de los tres importes es el tope del art. 4.2: `$150.00`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Dos_Topes_Acumulados:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Dos_Topes_Acumulados:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $2,000.00
  assertion result.heritage_donations_deduction = $150.00
```

### 3.17. Cuota íntegra autonómica compuesta: general 800,00 + ahorro 400,00

`regional_gross_tax` es la suma de las cuantías de las dos bases liquidables (arts. 74.2 y 76 LIRPF):
`$1,200.00`. 10 % × 1.200,00 = `$120.00`; la deducción del porcentaje es 0,20 × 1.000,00 = `$200.00` y
el tope `$150.00`, así que manda el límite: `$120.00`. Si el 10 % se aplicara solo a la parte general
(800,00) el resultado sería `$80.00`: el caso discrimina.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Cuota_Compuesta:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Cuota_Compuesta:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $1,200.00
  assertion result.heritage_donations_deduction = $120.00
```

### 3.18. Donación negativa: suelo en `$0` (`negative_money`)

`-$750.00` de donación: 0,20 × (−750,00) = −150,00. Una minoración de la cuota no puede ser negativa
(ADR 003 §4.1): `$0.00`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Donacion_Negativa:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Donacion_Negativa:
  definition result.donation_amount equals -$750.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 3.19. Cuota íntegra negativa: suelo en `$0` (`negative_money`)

`-$1,000.00` de cuota da un límite de −100,00. El suelo deja la salida en `$0.00` aunque la donación
sea positiva.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Cuota_Negativa:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Cuota_Negativa:
  definition result.donation_amount equals $500.00
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 3.20. Las dos entradas negativas

`-$750.00` de donación y `-$1,000.00` de cuota: −150,00 y −100,00. La salida es `$0.00`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Dos_Entradas_Negativas:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Dos_Entradas_Negativas:
  definition result.donation_amount equals -$750.00
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 3.21. Cuota cero con donación positiva: límite nulo

10 % × 0,00 = `$0.00`, y el límite del art. 4.1 deja la deducción en `$0.00` aunque la donación sea de
`$1,000.00`. Segunda evidencia de `zero_divisor` de un módulo que no divide por nada.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Cuota_Cero:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Cuota_Cero:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $0.00
  assertion result.heritage_donations_deduction = $0.00
```

### 3.22. Las dos entradas a cero

`$0.00` y `$0.00`: `$0.00`.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Todo_Cero:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Todo_Cero:
  definition result.donation_amount equals $0.00
  definition result.regional_gross_tax equals $0.00
  assertion result.heritage_donations_deduction = $0.00
```

### 3.23. Tributación conjunta: el tope de 150 euros es por contribuyente

Igual que en el art. 3.2, el tope del art. 4.2 se aplica «por contribuyente» y el 10 % sobre la cuota
conjunta. Con donación de `$1,000.00` y cuota de `$10,000.00`, el resultado es `$150.00` y no el
reparto a medias `$75.00` que el texto no manda.

```catala
#[test]
declaration scope Test_Canarias_Donaciones_Patrimonio_Tope_Por_Contribuyente:
  output result scope Canarias_ecological_and_heritage_donations.CanariasHeritageDonationsDeduction

scope Test_Canarias_Donaciones_Patrimonio_Tope_Por_Contribuyente:
  definition result.donation_amount equals $1,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.heritage_donations_deduction = $150.00
```

## 4. Clases de entrada del ticket

El backlog de Canarias declara `edge_classes: ["negative_money"]` con `edge_classes_strict: true` y
`zero_divisor_fields` vacío.

| Clase | ¿Aplica? | Evidencia en este fichero |
| :--- | :--- | :--- |
| `negative_money` | Sí, declarada | Casos 2.17, 2.18, 2.19, 3.18, 3.19 y 3.20: importes negativos literales (`-$1,000.00`, `-$750.00`, `-$500.00`), solos y combinados, en las dos entradas de los dos *scopes*. Los seis dan `$0.00`. |
| `zero_divisor` | No hay divisor | El art. 3 y el art. 4 solo tienen un producto por un tipo; `zero_divisor_fields` está vacío. Aun así, casos 2.20 y 3.21 llevan la cuota a `$0.00` con donación positiva, que es el único importe del que podría colgar un cociente. |
| `empty_and_singleton_list` | No hay listas | La interfaz de los dos *scopes* recibe dos `money` y no recibe ninguna colección: no existe una lista vacía ni de un solo elemento que probar. |
| `boundary_dates` | No hay fechas | Los dos *scopes* no reciben fechas; el período impositivo y el devengo son del art. 12 LIRPF y viven en `TaxPeriod` (`Fiscal_types`), no en este módulo. |

## 5. Cadena de excepciones: no hay ninguna

El art. 3 y el art. 4 **no contienen supuestos de prelación** y la spec congelada no declara ningún
`label` ni ningún `exception`: los dos *scopes* de la `catala-metadata` tienen dos entradas `money`,
tres `internal` y una salida `money`, sin ramas. No hay, por tanto, cadena de excepciones que probar, y
eso es una lectura del texto, no un hueco del fichero:

- Las letras a) y b) del art. 3.1 y las a), b) y c) del art. 4.1 **no son alternativas excluyentes**:
  son clases de entidad donataria que dan el mismo derecho y que el llamador ya ha calificado. El
  único requisito adicional del art. 4.1 —que, «cuando se trate de edificios catalogados formando
  parte de un conjunto histórico de Canarias», la donación se haga a las entidades de las letras a),
  b) y c)— es una condición sobre la entidad, no un supuesto de prelación entre dos importes.
- El art. 5 no introduce ningún supuesto que compita con otro: añade requisitos de prueba
  (certificación, irrevocabilidad y aceptación) sobre la donación que el llamador ya ha calificado.
- Por eso aquí **no hay ningún `label` que haga prevalecer nada** y ningún `Conflict` que silenciar:
  un `not condición` para esquivar un conflicto sería una invención (`AGENTS.md` §1.2), porque no hay
  conflicto.

La incompatibilidad entre deducciones del capítulo es del art. 18.2 y su límite conjunto del art.
18.1: son del ticket W2-CA-03 (`Canarias_deduction_limits`), no de este.

## 6. Resumen de umbrales y de sus puntos de frontera

`u - 0,01`, `u` y `u + 0,01` de cada umbral del backlog, con el caso que lo prueba:

| Umbral | `u - 0,01` | `u` | `u + 0,01` | Casos |
| :--- | :--- | :--- | :--- | :--- |
| `$150.00` (art. 3.2 y 4.2), medido sobre la deducción | `$149.99` (2.07, 3.08) | `$150.00` (2.08, 3.09) | deducción previa `$150.01` → `$150.00` (2.09, 3.10) | 2.07-2.09 y 3.08-3.10 |
| `10 %` de la cuota íntegra (art. 3.1 y 4.1), medido sobre la cuota | `C = $999.90` → `$99.99` (2.11, 3.11) | `C = $1,000.00` → `$100.00` (2.12, 3.12) | `C = $1,000.10` → `$100.01` (2.13, 3.13) | 2.11-2.13 y 3.11-3.13 |
| `10 %` de la donación (art. 3.1) | — | `$1,000.00` → `$100.00` (2.05) | — | 2.05, 2.06, 2.10 |
| `20 %` de la donación (art. 4.1) | — | `$500.00` → `$100.00` (3.05) | — | 3.05, 3.06, 3.07 |

Los umbrales porcentuales no tienen `u ± 0,01` porque son el tipo, no una magnitud con la que se
compare: se prueban fijando el valor exacto (un 9 % daría `$90.00` y un 11 % `$110.00` en el caso
2.05; un 19 % daría `$95.00` y un 21 % `$105.00` en el 3.05) y con los casos de redondeo del producto.

## 7. Cómo se lee un fallo de este fichero

Cada aserción está atada a una cláusula y a una operación:

- **Casos 2.07-2.09 y 3.08-3.10** fallan si el tope de 150 euros se prorratea, se aplica como `<`
  estricto o se confunde con el límite del 10 %.
- **Casos 2.11-2.13 y 3.11-3.13** fallan si el límite del 10 % se calcula sobre una parte de la cuota
  en vez de sobre la cuota íntegra autonómica recibida.
- **Casos 2.03, 2.10, 2.14, 3.04, 3.07 y 3.14** discriminan redondeo mitad al alza frente a
  truncamiento: si fallan los seis a la vez y hacia abajo, el hallazgo es de convención de redondeo
  (ADR 003 §3.d.1) y afecta a todos los porcentajes de la Oleada 2, no solo a este módulo.
- **Casos 2.17-2.21 y 3.18-3.22** fallan si falta el suelo en `$0` (ADR 003 §4.1) o si el suelo se
  aplica sobre la entrada en lugar de sobre la salida.
- **Casos 2.16 y 3.17** fallan si el 10 % se aplica a la base liquidable general en lugar de a la
  cuota íntegra autonómica completa.
