> Using Aragon_ecological_and_research_donations_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-AR-05 Deducción por donaciones con finalidad ecológica y en investigación y desarrollo científico y técnico (art. 110-6)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde la spec congelada, con la aritmética escrita al lado de cada caso, y no proceden
de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests:
si un caso falla, el hallazgo es que el módulo o la especificación están mal, y se escala con el
cierre JSON del ticket; **no se ajusta el caso**.

Texto fijado: `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`), artículo 110-6, líneas 258-273; y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764), artículo 73, líneas 2630-2633.
Spec congelada por el Planner en `docs/wave2_backlog/aragon.json`, huella
`41166e2115efb77a4c6b87049580a504e7b0f4cfc164055c44a74021b47fc801`.

## 0. Texto de los dos preceptos (cita literal)

**Artículo 110-6. Deducción por donaciones con finalidad ecológica y en investigación y desarrollo
científico y técnico.**

- Párrafo primero: «Las donaciones dinerarias puras y simples otorgarán el derecho a una deducción de
  la cuota íntegra autonómica del impuesto del 20 por 100 de su importe, hasta el límite del 10 por
  100 de dicha cuota, cuando aquellas sean efectuadas durante el período impositivo a favor de
  cualquiera de las siguientes entidades:».
- Letra a): «La Comunidad Autónoma de Aragón y los organismos y entidades públicas dependientes de la
  misma cuya finalidad sea la defensa y conservación del medio ambiente y la investigación y el
  desarrollo científico y técnico.».
- Letra b): «Las entidades sin fines lucrativos a que se refieren los artículos 2 y 3 de la Ley
  49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los
  incentivos fiscales al mecenazgo, siempre que el fin exclusivo o principal que persigan sea la
  defensa del medio ambiente o la investigación y el desarrollo científico y técnico y se hallen
  inscritas en los correspondientes registros de la Comunidad Autónoma de Aragón.».

**Artículo 73. Cuota íntegra autonómica.**

- «La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los
  tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable
  general y del ahorro, respectivamente.».

## 1. Cómo se deducen los valores esperados

La única superficie que el módulo publica es `ecological_and_research_donations_deduction`; las tres
magnitudes `internal` de la spec congelada (`coefficient`, `maximum_deduction`, `donation_deduction`)
no son accesibles desde un subscope, así que se comprueban **a través de la salida**, que es la única
que el consumidor ve.

De los dos preceptos se deducen tres operaciones y ningún parámetro más:

1. **El 20 por 100 del importe de la donación** («una deducción […] del 20 por 100 de su importe»). La
   donación que llega es un `money` de dos decimales, y el 20 por 100 se compone en `decimal` y se
   convierte a `money` una sola vez (ADR 003 §3.c.1 y §3.d.1). Como `0,2 × D` con `D` de dos
   decimales solo puede tener tres decimales y el tercero es siempre par (`D = 0,03 → 0,006`; `D =
   0,01 → 0,002`), el 20 por 100 **nunca** cae justo en medio céntimo: el redondeo mitad al alza
   (ADR 003 §3.d.1) y el truncamiento coinciden en todos los casos de este fichero, y por eso ninguno
   de ellos discrimina ahí.
2. **El 10 por 100 de la cuota íntegra autonómica** («hasta el límite del 10 por 100 de dicha
   cuota»). La cuota es un importe legal, de modo que el límite también lo es y su redondeo
   intermedio es legítimo (ADR 003 §3.c.2): `10 % × C` en `decimal` y una conversión a `money`. Aquí
   **sí** aparecen medios céntimos (`C = $5,649.95 → 564,995`), y como la flota redondea mitad al alza
   y no trunca (ADR 003 §3.d y §3.e.1), el límite es `$565.00`, no `$564.99`: los casos 11, 12 y 13
   discriminan ese redondeo.
3. **«Hasta el límite»** es `≤`: el límite pertenece al tramo que lo cierra (ADR 003 §1.2), de modo
   que una deducción exactamente igual al límite se aplica íntegra y el exceso se pierde (el art.
   110-6 no prevé arrastre a ejercicios siguientes, a diferencia del art. 5.Veintidós de Galicia).
   El tope se expresa con `Money.min` sobre `money` (ADR 003 §3.b), no con una comparación en
   `decimal`: los dos operandos son importes legales ya redondeados.
4. **Suelo en `$0` de la deducción** (ADR 003 §4.1, regla de las deducciones de la Oleada 2): una
   donación negativa o una cuota negativa —entradas fuera de dominio que el texto no regula— se
   acotan en `$0`, porque una minoración de la cuota íntegra no puede ser negativa y el art. 110-6 no
   regula ninguna devolución. Casos 25 a 28.

Cadena de excepciones: **ninguna**. El art. 110-6 no contiene supuestos de prelación y la spec
congelada no declara ningún `label` ni `exception`; las letras a) y b) no son alternativas
excluyentes sino dos clases de entidad que dan el mismo derecho, ya calificadas por el llamador
(`donations_to_eligible_entities`), de modo que no hay conflicto que encadenar (`AGENTS.md` §1.2).

Escala autonómica: la de Aragón **no es la superficie de este ticket**. El art. 110-6 no transcribe
ningún cuadro de tramos; lo que el art. 73 aporta es que la «cuota íntegra autonómica» que se recibe
en `regional_gross_tax` es **la suma** de las cuantías de la base liquidable general y del ahorro, y
esa suma la publica `Aragon_scale`/`Aragon_tax_liability` (W2-AR-01), donde se prueban sus tramos y la
coherencia de su columna «cuota íntegra». Aquí solo se comprueba que el límite del 10 por 100 se
aplica sobre **el total** recibido y no sobre una de sus partes: el caso 14 usa `$5,377.13`, la cuota
íntegra autonómica de la base liquidable general del caso de control del ADR 006 §2, y el caso 29 compone la cuota como
suma de dos cuantías desiguales.

Clases de entrada del ticket (`negative_money`, `zero_divisor`): la primera se cubre en los casos 25 a
28 con importes negativos literales. La segunda **no tiene estructura en este módulo** —el art. 110-6
no divide por ninguna magnitud y el backlog declara `zero_divisor_fields` vacío—, pero el único
importe del que podría colgar un cociente es la cuota, de modo que el caso 18 lleva la cuota a `$0.00`
con una donación positiva y el caso 19 lleva a cero las dos entradas. Las clases
`empty_and_singleton_list` y `boundary_dates` no pertenecen a este ticket: la interfaz no recibe
listas ni fechas.

## 2. Suelo de la deducción y primer céntimo

### 01. Donación nula

«del 20 por 100 de su importe» con importe `$0.00`: 0,20 × 0,00 = `$0.00`. El límite del 10 por 100
de `$10,000.00` es `$1,000.00`, así que el mínimo es `$0.00`.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Donacion_Cero:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Donacion_Cero:
  definition result.donations_to_eligible_entities equals $0.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $0.00
```

### 02. Un céntimo de donación (0,002 de deducción: redondea a cero)

0,20 × 0,01 = 0,002 → `$0.00` al céntimo más próximo (ADR 003 §3.d.1: se arrastra en `decimal` y se
convierte una sola vez, redondeando mitad al alza). El límite es `$1,000.00`. `0,002` no llega a medio céntimo, así que redondeo y truncamiento
coinciden: la deducción es `$0.00`, sin necesidad de que actúe el suelo.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Un_Centimo_De_Donacion:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Un_Centimo_De_Donacion:
  definition result.donations_to_eligible_entities equals $0.01
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $0.00
```

### 03. Dos céntimos de donación (0,004)

0,20 × 0,02 = 0,004 → `$0.00`. Sigue por debajo del primer céntimo de deducción.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Dos_Centimos_De_Donacion:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Dos_Centimos_De_Donacion:
  definition result.donations_to_eligible_entities equals $0.02
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $0.00
```

### 04. Tres céntimos de donación (el primer céntimo de deducción)

0,20 × 0,03 = 0,006 → `$0.01`. Es el `$0` / `$0.01` de la deducción que exige `AGENTS.md` §3: con
`$0.02` la deducción es `$0.00` (caso 03) y con `$0.03` ya es `$0.01`.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Tres_Centimos_De_Donacion:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Tres_Centimos_De_Donacion:
  definition result.donations_to_eligible_entities equals $0.03
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $0.01
```

### 05. Cinco céntimos de donación (0,010 exacto)

0,20 × 0,05 = 0,01 exacto, sin fracción de céntimo: `$0.01`. Fija que el céntimo del caso 04 no es un
artefacto de redondeo.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Cinco_Centimos_De_Donacion:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Cinco_Centimos_De_Donacion:
  definition result.donations_to_eligible_entities equals $0.05
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $0.01
```

## 3. La frontera del 10 por 100 (cuota `$10,000.00`, límite `$1,000.00`)

Con `regional_gross_tax = $10,000.00` el límite del párrafo primero es 10 % × 10.000,00 = `$1,000.00`,
que es además una cifra redonda. La deducción del 20 por 100 alcanza ese límite cuando la donación
vale 5.000,00 (porque 0,20 × D = 0,10 × C ⇔ D = C ÷ 2), así que la frontera se prueba en los tres
puntos pedidos **sobre la deducción** (`u - 0,01`, `u`, `u + 0,01`) y en los dos lados de la donación
(`$4,999.95` y `$5,000.05`, es decir `C/2 ∓ $0.05`).

### 06. Un céntimo por debajo del límite: donación 4.999,95

0,20 × 4.999,95 = 999,99, exacto. `999,99 < 1.000,00`, así que no hay tope: `$999.99`.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Bajo_El_Limite:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Bajo_El_Limite:
  definition result.donations_to_eligible_entities equals $4,999.95
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $999.99
```

### 07. Límite exacto: donación 5.000,00

0,20 × 5.000,00 = 1.000,00 = 10 % × 10.000,00. «Hasta el límite» incluye el propio límite (ADR 003
§1.2: el límite pertenece al tramo inferior, es decir se aplica íntegro): `$1,000.00`.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Limite_Exacto:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Limite_Exacto:
  definition result.donations_to_eligible_entities equals $5,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $1,000.00
```

### 08. Un céntimo por encima del límite: donación 5.000,05

0,20 × 5.000,05 = 1.000,01 > 1.000,00: el exceso de un céntimo **no** se deduce y la salida se queda
en el límite, `$1,000.00`. Es el caso que distingue un `Money.min` del texto de una igualdad.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Sobre_El_Limite:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Sobre_El_Limite:
  definition result.donations_to_eligible_entities equals $5,000.05
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $1,000.00
```

### 09. Donación muy por encima del límite: 5.500,00

0,20 × 5.500,00 = 1.100,00 y el límite es 1.000,00: `$1,000.00`. El exceso de 100,00 euros de
deducción se pierde: el art. 110-6 no prevé arrastre a ejercicios siguientes.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Exceso_Sin_Arrastre:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Exceso_Sin_Arrastre:
  definition result.donations_to_eligible_entities equals $5,500.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $1,000.00
```

### 10. Donación de 45.000,00: el límite no es un tramo de la deducción

0,20 × 45.000,00 = 9.000,00, tope de 1.000,00: `$1,000.00`. El 10 por 100 no crece con la donación
—es un porcentaje de la **cuota**—, de modo que duplicar la donación no mueve la salida una vez
pasado el límite.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Donacion_Muy_Alta:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Donacion_Muy_Alta:
  definition result.donations_to_eligible_entities equals $45,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $1,000.00
```

## 4. El límite es el 10 por 100 exacto de la cuota (redondeo mitad al alza)

### 11. Cuota 5.649,95: el límite cae en medio céntimo

10 % × 5.649,95 = 564,995 → `$565.00` redondeando mitad al alza (ADR 003 §3.d.1 y §3.e.1: se
redondea, no se trunca). Con donación 10.000,00 la deducción sería 2.000,00, así que manda el límite:
`$565.00`. Si el módulo truncara, daría `$564.99` y este caso falla.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Limite_Medio_Centimo:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Limite_Medio_Centimo:
  definition result.donations_to_eligible_entities equals $10,000.00
  definition result.regional_gross_tax equals $5,649.95
  assertion result.ecological_and_research_donations_deduction = $565.00
```

### 12. Cuota 1.234,55: tercer decimal 5, redondea hacia arriba

10 % × 1.234,55 = 123,455 → `$123.46`. Donación 1.000,00 → deducción 200,00 > límite: `$123.46`. El
truncamiento daría `$123.45`.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Limite_Redondea_Arriba:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Limite_Redondea_Arriba:
  definition result.donations_to_eligible_entities equals $1,000.00
  definition result.regional_gross_tax equals $1,234.55
  assertion result.ecological_and_research_donations_deduction = $123.46
```

### 13. Cuota 1.234,54: tercer decimal 4, redondea hacia abajo

10 % × 1.234,54 = 123,454 → `$123.45`. Donación 1.000,00 → deducción 200,00 > límite: `$123.45`. Es
el par del caso 12: entre 1.234,54 y 1.234,55 el límite sube exactamente un céntimo.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Limite_Redondea_Abajo:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Limite_Redondea_Abajo:
  definition result.donations_to_eligible_entities equals $1,000.00
  definition result.regional_gross_tax equals $1,234.54
  assertion result.ecological_and_research_donations_deduction = $123.45
```

### 14. Cuota de Aragón del caso de control del ADR 006 §2: 5.377,13

10 % × 5.377,13 = 537,713 → `$537.71`. Donación 10.000,00 → deducción 2.000,00, manda el límite:
`$537.71`. Es la cuota íntegra autonómica de la base liquidable general del caso de control del ADR
006 §2, con la base del ahorro a cero; sirve para comprobar que el límite se aplica sobre el total de
la cuota del art. 73 y no sobre una de sus partes.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Limite_Cuota_Real:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Limite_Cuota_Real:
  definition result.donations_to_eligible_entities equals $10,000.00
  definition result.regional_gross_tax equals $5,377.13
  assertion result.ecological_and_research_donations_deduction = $537.71
```

## 5. Escala pequeña y límite nulo

### 15. Cuota 10,00: límite de un euro

10 % × 10,00 = `$1.00`. Donación 1.000,00 → deducción 200,00, manda el límite: `$1.00`. El límite es
proporcional a la cuota y no un importe fijo.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Limite_Un_Euro:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Limite_Un_Euro:
  definition result.donations_to_eligible_entities equals $1,000.00
  definition result.regional_gross_tax equals $10.00
  assertion result.ecological_and_research_donations_deduction = $1.00
```

### 16. Donación por debajo del límite: cuota 20,00 y donación 3,00

Deducción 0,20 × 3,00 = 0,60; límite 10 % × 20,00 = 2,00. Manda la deducción: `$0.60`. Es el caso
contrario a los anteriores: el importe se publica con céntimos no redondos y el tope no actúa.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Deduccion_Por_Debajo_Del_Limite:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Deduccion_Por_Debajo_Del_Limite:
  definition result.donations_to_eligible_entities equals $3.00
  definition result.regional_gross_tax equals $20.00
  assertion result.ecological_and_research_donations_deduction = $0.60
```

### 17. Cuota 0,10: límite de un céntimo

10 % × 0,10 = `$0.01`. Donación 1,00 → deducción 0,20, manda el límite de un céntimo: `$0.01`. Fija el
mínimo representable del límite sin que intervenga el suelo.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Limite_Un_Centimo:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Limite_Un_Centimo:
  definition result.donations_to_eligible_entities equals $1.00
  definition result.regional_gross_tax equals $0.10
  assertion result.ecological_and_research_donations_deduction = $0.01
```

### 18. Cuota cero con donación positiva: límite nulo

10 % × 0,00 = `$0.00` y el tope deja la deducción en `$0.00` aunque la donación sea de 1.000,00. Es la
evidencia de la clase `zero_divisor` que admite este módulo: el art. 110-6 no divide por nada, pero
si algún día el límite se obtuviera con un cociente, el denominador sería esta cuota y aquí vale
cero. Sirve además para comprobar que el suelo en `$0` y el tope nulo no se confunden.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Cuota_Cero:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Cuota_Cero:
  definition result.donations_to_eligible_entities equals $1,000.00
  definition result.regional_gross_tax equals $0.00
  assertion result.ecological_and_research_donations_deduction = $0.00
```

### 19. Cuota cero y donación cero

Las dos entradas a `$0.00`: `$0.00`. Es el caso de la declaración sin cuota íntegra autonómica y sin
donaciones, que no puede producir ni un céntimo de deducción.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Todo_Cero:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Todo_Cero:
  definition result.donations_to_eligible_entities equals $0.00
  definition result.regional_gross_tax equals $0.00
  assertion result.ecological_and_research_donations_deduction = $0.00
```

### 20. La donación justo en la mitad de la cuota

Cuota 5.000,00 → límite 500,00; donación 2.500,00 → deducción 0,20 × 2.500,00 = 500,00. Deducción y
límite coinciden exactamente y la salida es `$500.00`: el punto donde `D = C/2` es el único en que la
deducción iguala el tope sin sobrepasarlo.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Mitad_De_La_Cuota:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Mitad_De_La_Cuota:
  definition result.donations_to_eligible_entities equals $2,500.00
  definition result.regional_gross_tax equals $5,000.00
  assertion result.ecological_and_research_donations_deduction = $500.00
```

## 6. El 20 por 100 con fracción de céntimo

### 21. Donación 123,45: producto exacto

0,20 × 123,45 = 24,69 exacto; límite 1.000,00: `$24.69`.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Veinte_Por_Ciento_Exacto:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Veinte_Por_Ciento_Exacto:
  definition result.donations_to_eligible_entities equals $123.45
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $24.69
```

### 22. Donación 1.234,56: tercera cifra decimal 2

0,20 × 1.234,56 = 246,912 → `$246.91`. Es una sola conversión a `money` de la cadena en `decimal`
(ADR 003 §3.c.1): si el módulo redondeara por operación —por ejemplo convirtiendo primero la
donación a un `decimal` de dos decimales y luego aplicando el 20 por 100 con `money`— seguiría dando
246,91, pero si encadenara un producto sobre `money` podría desplazarse un céntimo.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Fraccion_De_Centimo_Baja:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Fraccion_De_Centimo_Baja:
  definition result.donations_to_eligible_entities equals $1,234.56
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $246.91
```

### 23. Donación 1.234,59: tercera cifra decimal 8

0,20 × 1.234,59 = 246,918 → `$246.92`. El par del caso 22: un céntimo más de deducción con tres
céntimos más de donación.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Fraccion_De_Centimo_Alta:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Fraccion_De_Centimo_Alta:
  definition result.donations_to_eligible_entities equals $1,234.59
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $246.92
```

### 24. Donación 7.777,77 con límite amplio: 1.555,55

0,20 × 7.777,77 = 1.555,554 → `$1,555.55` (la cuarta cifra decimal no llega a medio céntimo). Con
cuota 100.000,00 el límite es 10.000,00 y no actúa.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Fraccion_De_Centimo_Amplia:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Fraccion_De_Centimo_Amplia:
  definition result.donations_to_eligible_entities equals $7,777.77
  definition result.regional_gross_tax equals $100,000.00
  assertion result.ecological_and_research_donations_deduction = $1,555.55
```

## 7. Importes negativos (clase `negative_money`)

El art. 110-6 parte de «donaciones dinerarias puras y simples» y de una «cuota íntegra autonómica»;
ninguna de las dos puede ser negativa en derecho. Son entradas fuera de dominio y el módulo no las
regula, pero una deducción es una minoración y su importe nunca es negativo (ADR 003 §4.1, regla de
las deducciones de la Oleada 2): la salida se acota en `$0`.

### 25. Donación negativa

0,20 × (−1.000,00) = −200,00; límite 1.000,00; el mínimo es −200,00 y se acota en `$0.00`.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Donacion_Negativa:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Donacion_Negativa:
  definition result.donations_to_eligible_entities equals -$1,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $0.00
```

### 26. Cuota negativa

Límite 10 % × (−1.000,00) = −100,00; deducción 200,00; el mínimo de los dos es −100,00 y se acota en
`$0.00`. El suelo tiene que cubrir también el caso en que el que manda es el límite.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Cuota_Negativa:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Cuota_Negativa:
  definition result.donations_to_eligible_entities equals $1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.ecological_and_research_donations_deduction = $0.00
```

### 27. Donación y cuota negativas

Deducción −200,00 y límite −100,00: el mínimo es −200,00 y se acota en `$0.00`. Ningún signo se
propaga a la cuota íntegra autonómica.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Las_Dos_Negativas:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Las_Dos_Negativas:
  definition result.donations_to_eligible_entities equals -$1,000.00
  definition result.regional_gross_tax equals -$1,000.00
  assertion result.ecological_and_research_donations_deduction = $0.00
```

### 28. Donación de menos un céntimo

0,20 × (−0,01) = −0,002, que redondea a −0,00 (mitad al alza, alejándose de cero, pero 0,002 está por
debajo del medio céntimo): `$0.00`. Es el extremo negativo más pequeño representable y comprueba que
el suelo no depende de la magnitud del importe.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Donacion_Negativa_Minima:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Donacion_Negativa_Minima:
  definition result.donations_to_eligible_entities equals -$0.01
  definition result.regional_gross_tax equals $10,000.00
  assertion result.ecological_and_research_donations_deduction = $0.00
```

## 8. Cuota compuesta como suma del art. 73 y límites grandes

El art. 73 define la cuota íntegra autonómica como «la suma de las cuantías resultantes de aplicar
los tipos de gravamen […] a la base liquidable general y del ahorro, respectivamente». La suma entra
como un solo `money` y su composición no cambia el resultado: solo cuenta el total.

### 29. Cuota de 15.000,00 compuesta de 12.000,00 + 3.000,00

Límite 10 % × 15.000,00 = `$1,500.00`; donación 20.000,00 → deducción 4.000,00: `$1,500.00`. Si el
módulo aplicara el 10 por 100 sobre una sola de las dos partes, el límite sería 1.200,00 o 300,00 y el
caso falla.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Cuota_Suma_General_Y_Ahorro:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Cuota_Suma_General_Y_Ahorro:
  definition result.donations_to_eligible_entities equals $20,000.00
  definition result.regional_gross_tax equals $15,000.00
  assertion result.ecological_and_research_donations_deduction = $1,500.00
```

### 30. Cuota de un millón: límite de 100.000,00 sin tope

Cuota 1.000.000,00 → límite 100.000,00; donación 400.000,00 → deducción 80.000,00 < límite:
`$80,000.00`. No hay ningún tope adicional al 10 por 100 de la cuota.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Importes_Grandes_Sin_Tope:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Importes_Grandes_Sin_Tope:
  definition result.donations_to_eligible_entities equals $400,000.00
  definition result.regional_gross_tax equals $1,000,000.00
  assertion result.ecological_and_research_donations_deduction = $80,000.00
```

### 31. Cuota de un millón con la donación en la frontera de la mitad

Donación 500.000,00 → deducción 100.000,00 = límite exacto (10 % × 1.000.000,00): `$100,000.00`. Es
el punto `D = C/2` a gran escala.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Importes_Grandes_En_El_Limite:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Importes_Grandes_En_El_Limite:
  definition result.donations_to_eligible_entities equals $500,000.00
  definition result.regional_gross_tax equals $1,000,000.00
  assertion result.ecological_and_research_donations_deduction = $100,000.00
```

### 32. Cuota de un millón con un céntimo de exceso

Donación 500.000,05 → deducción 100.000,01, un céntimo por encima del límite: `$100,000.00`. La
frontera se comporta igual a gran escala que en el caso 08.

```catala
#[test]
declaration scope Test_Aragon_Donaciones_Ecologicas_Importes_Grandes_Sobre_El_Limite:
  output result scope Aragon_ecological_and_research_donations_deduction.AragonEcologicalAndResearchDonationsDeduction

scope Test_Aragon_Donaciones_Ecologicas_Importes_Grandes_Sobre_El_Limite:
  definition result.donations_to_eligible_entities equals $500,000.05
  definition result.regional_gross_tax equals $1,000,000.00
  assertion result.ecological_and_research_donations_deduction = $100,000.00
```

## 9. Cobertura de la frontera del 10 por 100

| `u - 0,01` | `u` | `u + 0,01` | Umbral | Casos |
| --- | --- | --- | --- | --- |
| `$999.99` | `$1,000.00` | `$1,000.00` | 10 % × cuota de `$10,000.00` | 06 · 07 · 08 |
| — | `$565.00` | — | 10 % × cuota de `$5,649.95` (medio céntimo, caso 11) | 11 |
| — | `$123.46` | — | 10 % × cuota de `$1,234.55` (medio céntimo, caso 12) | 12 |
| — | `$123.45` | — | 10 % × cuota de `$1,234.54` (bajo el medio céntimo, caso 13) | 13 |
| `$0.00` | `$0.01` | — | suelo de la deducción (`$0.00` en 02 y 03, `$0.01` en 04 y 05) | 02 · 03 · 04 · 05 |
| `$999.99` | `$1,000.00` | `$1,000.01` | deducción frente al límite (donación `C/2 ∓ $0,05`) | 06 · 07 · 08 |
| — | `$0.00` | — | límite con la cuota a `$0.00` | 18 · 19 |

El umbral que declara el backlog es el **10 %** del párrafo primero, no un importe: sus tres puntos son
un porcentaje de la cuota y por eso se prueban sobre la deducción resultante, que es la única magnitud
en euros donde el umbral se manifiesta. El 20 % es el tipo de la deducción y no un umbral con tope, de
modo que se fija en los casos 21 a 24, incluidos los que tienen fracción de céntimo.
