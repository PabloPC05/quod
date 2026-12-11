> Using Cantabria_donations_deduction

# Tests (Oracle) — W2-CB-11 Deducción por donativos a fundaciones, al Fondo Cantabria Coopera y a asociaciones de apoyo a personas con discapacidad (art. 2.4)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde la spec congelada, con la aritmética escrita al lado de cada caso, y no proceden
de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests:
si un caso falla, el hallazgo es que el módulo o la especificación están mal, y se escala con el
cierre JSON del ticket; **no se ajusta el caso**.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), artículo 2.4, líneas 166-173. Spec congelada por el
Planner en `docs/wave2_backlog/cantabria.json`, huella
`7b3d7b4a02a3ffb1cc38c0fd2a3962bccdcd379f4a96b8c898fb9a54723c419e`.

## 0. Texto del precepto (cita literal)

```text
4\. Por donativos a fundaciones o al Fondo Cantabria Coopera o a asociaciones que persigan entre sus fines el apoyo a personas con discapacidad.

Los contribuyentes podrán deducir el 15 por 100 de las cantidades donadas a fundaciones domiciliadas en la Comunidad Autónoma de Cantabria que cumplan con los requisitos de la Ley 50/2002, de 26 de diciembre, de Fundaciones que persigan fines culturales, asistenciales, deportivos o sanitarios o cualesquiera otros de naturaleza análoga a estos. En todo caso, será preciso que estas fundaciones se encuentren inscritas en el Registro de Fundaciones, que rindan cuentas al órgano de protectorado correspondiente y que este haya ordenado su depósito en el Registro de Fundaciones. De igual manera, los contribuyentes podrán deducir el 12 por cien de las cantidades que donen al Fondo Cantabria Coopera.

Igualmente podrán deducir el 15 por 100 de las cantidades donadas a asociaciones domiciliadas en la Comunidad Autónoma de Cantabria que cumplan los requisitos de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, y cuyo objeto sea el apoyo a personas con discapacidad.

La suma de la base de esta deducción y la base de las deducciones a las que se refieren los apartados 3 y 5 del artículo 68 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de los no Residentes y sobre el Patrimonio, no podrá exceder del 10 por 100 de la base liquidable del contribuyente.
```

## 1. Cómo se deducen los valores esperados

La única superficie que el módulo publica es `donations_deduction`; las cuatro magnitudes `internal`
de la spec congelada (`total_donation_base`, `eligible_donation_base`, `allocation_factor`,
`deduction_amount`) no son accesibles desde un subscope, así que se comprueban **a través de la
salida**, que es la única que el consumidor ve.

Del texto se deducen tres operaciones y ningún parámetro más:

1. **El 15 por 100 de la base de fundaciones y asociaciones** y **el 12 por cien de la base del Fondo
   Cantabria Coopera**. El precepto da el mismo tipo, el 15 por 100, a las fundaciones y a las
   asociaciones de apoyo a personas con discapacidad («Igualmente podrán deducir el 15 por 100»), y
   por eso la spec congelada las recibe en **una sola** entrada,
   `foundation_and_association_donation_base`. Los dos tipos son fracciones exactas: 15 % = `0.15` en
   `decimal` y 12 % = `0.12`.
2. **La suma de bases no puede exceder del 10 por 100 de la base liquidable** (párrafo cuarto). El
   módulo no recibe la base liquidable —la recibe ya convertida en el margen disponible— sino
   `donations_base_limit`: el contrato de la spec dice que el llamador entrega «el margen que deja el
   10 % después de las deducciones estatales», de modo que en este scope el tope se aplica sobre la
   suma de las dos bases. Escrito con las entradas:

   - `total_donation_base` (interna) = `foundation_and_association_donation_base` +
     `fondo_cantabria_coopera_donation_base`;
   - `eligible_donation_base` (interna) = la parte de esa suma que cabe en el tope,
     `Money.min of total_donation_base, donations_base_limit`;
   - `allocation_factor` (interna) = `eligible_donation_base ÷ total_donation_base`, acotado en `[0, 1]`
     (ADR 003 §3.e.2), que reparte el tope **proporcionalmente** entre las dos bases sin alterar su
     peso relativo: no es una lectura del BOE —el precepto no regula el reparto— sino la decisión
     D-CB-05 del Planner, y el caso 21 la fija;
   - `deduction_amount` (interna) = `(0.15 × base de fundaciones y asociaciones + 0.12 × base del
     Fondo) × allocation_factor`, en `decimal`, y una **sola** conversión a `money`.

   Por eso, cuando el tope no muerde (el factor vale 1), la deducción es exactamente
   `0,15 × FA + 0,12 × FC`; y cuando el tope muerde y **una** de las dos bases es cero, la deducción es
   exactamente `tipo × donations_base_limit` (el cociente y el producto se cancelan).
3. **Redondeo único, al céntimo más próximo y mitad al alza, sin truncar** (ADR 003 §3.d.1: la AEAT
   arrastra la cadena exacta y redondea una sola vez). Los casos 14 a 18 discriminan las tres
   alternativas prohibidas: truncar, redondear cada sumando por separado y redondear un `money`
   intermedio.
4. **Suelo en `$0` de la deducción** (ADR 003 §4.1, regla de las deducciones de la Oleada 2): una base
   negativa o un margen negativo —entradas fuera de dominio que el texto no regula— no pueden producir
   una minoración negativa de la cuota. Casos 33 a 36.

Cadena de excepciones: **ninguna**. El art. 2.4 no contiene supuestos de prelación y la spec congelada
no declara ningún `label` ni `exception`: las fundaciones, las asociaciones de apoyo a personas con
discapacidad y el Fondo Cantabria Coopera no son alternativas excluyentes, sino tres clases de entidad
con su tipo propio que el llamador ya califica al entregar las dos bases, de modo que no hay conflicto
que encadenar (`AGENTS.md` §1.2).

Escala autonómica: la de Cantabria **no es la superficie de este ticket**. El art. 2.4 no transcribe
ningún cuadro de tramos ni una columna «cuota íntegra»; los tramos y la coherencia de esa columna se
prueban en `Cantabria_scale` (W2-CB-01). Aquí el único porcentaje acotado es el 10 por 100 del párrafo
cuarto, que llega ya resuelto como un importe en `donations_base_limit`.

Las clases `empty_and_singleton_list` y `boundary_dates` no pertenecen a este ticket: la interfaz no
recibe listas ni fechas.

## 2. Suelo de la deducción y primer céntimo

### 01. Ninguna donación con derecho y margen cero

Suma de bases `$0.00`, factor de reparto sin cociente: la deducción es `$0.00` y el divisor
`total_donation_base` queda a `$0.00` sin romper la división.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Sin_Donacion_Y_Sin_Margen:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Sin_Donacion_Y_Sin_Margen:
  definition result.foundation_and_association_donation_base equals $0.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $0.00
  assertion result.donations_deduction = $0.00
```

### 02. Ninguna donación con derecho y margen positivo (divisor cero)

Mismo caso con `donations_base_limit = $1,000.00`: no hay base que deducir, así que el tope no puede
inventar una deducción. `$0.00`.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Base_Cero_Con_Margen:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Base_Cero_Con_Margen:
  definition result.foundation_and_association_donation_base equals $0.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $0.00
```

### 03. Un céntimo de donación (0,0015 de deducción)

0,15 × 0,01 = 0,0015 → `$0.00` al céntimo más próximo. Margen `$100.00`, que no muerde.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Un_Centimo:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Un_Centimo:
  definition result.foundation_and_association_donation_base equals $0.01
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $100.00
  assertion result.donations_deduction = $0.00
```

### 04. Tres céntimos de donación (0,0045: sigue en cero)

0,15 × 0,03 = 0,0045, por debajo del medio céntimo: `$0.00`. Junto con el caso 05 fija el par
`$0` / `$0.01` que exige `AGENTS.md` §3.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Tres_Centimos:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Tres_Centimos:
  definition result.foundation_and_association_donation_base equals $0.03
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $100.00
  assertion result.donations_deduction = $0.00
```

### 05. Cuatro céntimos de donación (el primer céntimo del 15 por 100)

0,15 × 0,04 = 0,006 → `$0.01`. Es el primer céntimo de deducción posible con el tipo del 15 por 100.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Cuatro_Centimos:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Cuatro_Centimos:
  definition result.foundation_and_association_donation_base equals $0.04
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $100.00
  assertion result.donations_deduction = $0.01
```

### 06. Cuatro céntimos al Fondo (0,0048: cero)

0,12 × 0,04 = 0,0048 → `$0.00`. El tipo del 12 por 100 necesita más base para llegar al céntimo.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Fondo_Cuatro_Centimos:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Fondo_Cuatro_Centimos:
  definition result.foundation_and_association_donation_base equals $0.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.04
  definition result.donations_base_limit equals $100.00
  assertion result.donations_deduction = $0.00
```

### 07. Cinco céntimos al Fondo (0,006: el primer céntimo del 12 por 100)

0,12 × 0,05 = 0,006 → `$0.01`.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Fondo_Cinco_Centimos:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Fondo_Cinco_Centimos:
  definition result.foundation_and_association_donation_base equals $0.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.05
  definition result.donations_base_limit equals $100.00
  assertion result.donations_deduction = $0.01
```

## 3. Los tres porcentajes del precepto (15 %, 12 % y el tope del 10 %)

El 10 por 100 del párrafo cuarto no es un tipo que se aplique a una base, sino un techo sobre la suma
de bases que el llamador entrega ya convertido en importe (`donations_base_limit`). Se prueba como
umbral en la sección 5, en los tres puntos de su frontera.

### 08. Un euro de donación a fundaciones: 15 % exacto

0,15 × 1,00 = `$0.15`. Si el tipo se leyera como 1,5 o como 0,015 el caso cambia de magnitud.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Un_Euro_Fundaciones:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Un_Euro_Fundaciones:
  definition result.foundation_and_association_donation_base equals $1.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $0.15
```

### 09. Un euro de donación al Fondo: 12 % exacto

0,12 × 1,00 = `$0.12`.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Un_Euro_Fondo:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Un_Euro_Fondo:
  definition result.foundation_and_association_donation_base equals $0.00
  definition result.fondo_cantabria_coopera_donation_base equals $1.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $0.12
```

### 10. Cien euros a fundaciones: 15,00 (y no el 12 por 100)

0,15 × 100,00 = `$15.00`; con el tipo del Fondo serían 12,00. Fija que el 15 por 100 es el de la base
de fundaciones y asociaciones.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Cien_Euros_Fundaciones:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Cien_Euros_Fundaciones:
  definition result.foundation_and_association_donation_base equals $100.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $15.00
```

### 11. Cien euros al Fondo: 12,00 (y no el 15 por 100)

0,12 × 100,00 = `$12.00`; con el 15 por 100 serían 15,00.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Cien_Euros_Fondo:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Cien_Euros_Fondo:
  definition result.foundation_and_association_donation_base equals $0.00
  definition result.fondo_cantabria_coopera_donation_base equals $100.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $12.00
```

### 12. Cien euros a cada una de las dos clases: 27,00

15,00 + 12,00 = `$27.00` sobre una base de 200,00, es decir un tipo medio del 13,5 por 100: el
precepto suma dos deducciones de tipo distinto, no aplica un tipo único a la base total.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Dos_Clases:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Dos_Clases:
  definition result.foundation_and_association_donation_base equals $100.00
  definition result.fondo_cantabria_coopera_donation_base equals $100.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $27.00
```

### 13. Mil euros a cada clase con margen holgado: 270,00

150,00 + 120,00 = `$270.00`; el tope de `$5,000.00` deja pasar íntegra la suma de bases (2.000,00), de
modo que el factor de reparto vale 1.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Mil_Euros_Cada_Clase:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Mil_Euros_Cada_Clase:
  definition result.foundation_and_association_donation_base equals $1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $1,000.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $270.00
```

## 4. Un solo redondeo, mitad al alza y sin truncar (ADR 003 §3.d.1)

### 14. Diez céntimos a fundaciones: medio céntimo exacto que sube

0,15 × 0,10 = 0,015, exactamente medio céntimo → `$0.02`. Es el caso que separa el redondeo al alza del
truncamiento, que daría 0,01. Un `money` intermedio que redondeara el producto no cambiaría nada aquí.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Medio_Centimo_Al_Alza:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Medio_Centimo_Al_Alza:
  definition result.foundation_and_association_donation_base equals $0.10
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $100.00
  assertion result.donations_deduction = $0.02
```

### 15. Mil veinticinco euros y cinco céntimos: 150,0075 sube a 150,01

0,15 × 1.000,05 = 150,0075 → `$150.01`. El truncamiento daría 150,00.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Fraccion_De_Centimo_Al_Alza:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Fraccion_De_Centimo_Al_Alza:
  definition result.foundation_and_association_donation_base equals $1,000.05
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $150.01
```

### 16. Ochenta y tres euros y treinta y tres céntimos al Fondo: 9,9996 sube a 10,00

0,12 × 83,33 = 9,9996 → `$10.00`. El truncamiento daría 9,99.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Fondo_Casi_Diez:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Fondo_Casi_Diez:
  definition result.foundation_and_association_donation_base equals $0.00
  definition result.fondo_cantabria_coopera_donation_base equals $83.33
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $10.00
```

### 17. Mil doscientos treinta y cuatro euros y diez céntimos al Fondo: 148,092 baja a 148,09

0,12 × 1.234,10 = 148,092 → `$148.09`. El redondeo es al céntimo más próximo también cuando baja.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Fondo_Tres_Decimales:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Fondo_Tres_Decimales:
  definition result.foundation_and_association_donation_base equals $0.00
  definition result.fondo_cantabria_coopera_donation_base equals $1,234.10
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $148.09
```

### 18. Dos bases diminutas: 0,021 se redondea una sola vez y da 0,02

0,15 × 0,10 = 0,015 y 0,12 × 0,05 = 0,006; la suma exacta es 0,021 → `$0.02`. Redondear cada sumando
por separado (`money` intermedio) daría 0,02 + 0,01 = 0,03, y el test lo distingue: es la comprobación
de ADR 003 §3.c.3.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Redondeo_Unico_De_La_Suma:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Redondeo_Unico_De_La_Suma:
  definition result.foundation_and_association_donation_base equals $0.10
  definition result.fondo_cantabria_coopera_donation_base equals $0.05
  definition result.donations_base_limit equals $100.00
  assertion result.donations_deduction = $0.02
```

## 5. La frontera del 10 por 100 (párrafo cuarto)

El párrafo cuarto acota la **suma de bases**, no la deducción: «La suma de la base de esta deducción
[…] no podrá exceder del 10 por 100». Por eso el tope se aplica a `total_donation_base` antes de
multiplicar por el tipo, y el caso 19 distingue las dos lecturas posibles: acotar la base da 15,00 y
acotar la deducción ya calculada daría 100,00.

### 19. Diez mil euros a fundaciones con margen de 100,00: muerde el tope de la base

Base elegible 100,00 (tope), factor 100 ÷ 10.000 = 0,01; deducción 0,15 × 10.000,00 × 0,01 = 0,15 ×
100,00 = `$15.00`. Sin tope serían 1.500,00, y con el tope aplicado a la deducción serían 100,00.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Tope_Muerde_La_Base:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Tope_Muerde_La_Base:
  definition result.foundation_and_association_donation_base equals $10,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $100.00
  assertion result.donations_deduction = $15.00
```

### 20. Mil euros al Fondo con margen de 100,00: el tope se aplica al 12 por cien

Factor 100 ÷ 1.000 = 0,1; 0,12 × 1.000,00 × 0,1 = 0,12 × 100,00 = `$12.00`. Con el tipo del 15 por 100
serían 15,00.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Fondo_Con_Tope:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Fondo_Con_Tope:
  definition result.foundation_and_association_donation_base equals $0.00
  definition result.fondo_cantabria_coopera_donation_base equals $1,000.00
  definition result.donations_base_limit equals $100.00
  assertion result.donations_deduction = $12.00
```

### 21. Las dos bases con tope de 500,00: reparto proporcional (67,50)

Base total 2.000,00, base elegible 500,00, factor 0,25; deducción (0,15 × 1.000,00 + 0,12 × 1.000,00)
× 0,25 = 270,00 × 0,25 = `$67.50`. Las alternativas quedan descartadas por tres céntimos o más: acotar
cada base por separado daría 0,15 × 500,00 + 0,12 × 500,00 = 75,00 + 60,00 = 135,00, y consumir el
tope primero con la base del 15 por 100 daría 0,15 × 500,00 = 75,00. El reparto no lo regula el BOE: es
la decisión D-CB-05 del Planner, que el factor proporcional de la spec congelada fija.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Reparto_Proporcional_Del_Tope:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Reparto_Proporcional_Del_Tope:
  definition result.foundation_and_association_donation_base equals $1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $1,000.00
  definition result.donations_base_limit equals $500.00
  assertion result.donations_deduction = $67.50
```

### 22. Base y margen iguales: el tope no muerde («no podrá exceder» es `<=`)

Base total 1.000,00 = margen 1.000,00 → factor 1; 0,15 × 1.000,00 = `$150.00`. El importe exactamente
igual al límite se admite entero (ADR 003 §1.2: el límite pertenece al tramo que cierra).

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Base_Igual_Al_Margen:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Base_Igual_Al_Margen:
  definition result.foundation_and_association_donation_base equals $1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $150.00
```

### 23. Un céntimo por encima del margen: la deducción no cambia

Base total 1.000,01 con margen 1.000,00: factor 1.000,00 ÷ 1.000,01 y deducción exacta
0,15 × 1.000,01 × (1.000,00 ÷ 1.000,01) = 0,15 × 1.000,00 = `$150.00`. El tope del 10 por 100 es
continuo en la frontera: no hay salto de un céntimo al pasar de «no muerde» a «muerde», y ese es el
motivo por el que la frontera visible del umbral se prueba también en el caso 28.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Un_Centimo_Sobre_El_Margen:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Un_Centimo_Sobre_El_Margen:
  definition result.foundation_and_association_donation_base equals $1,000.01
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $150.00
```

### 24. Un céntimo por debajo del margen: 149,9985 sube a 150,00

Base total 999,99 con margen 1.000,00 → factor 1; 0,15 × 999,99 = 149,9985 → `$150.00`. El truncamiento
daría 149,99.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Un_Centimo_Bajo_El_Margen:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Un_Centimo_Bajo_El_Margen:
  definition result.foundation_and_association_donation_base equals $999.99
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $150.00
```

### 25. Dos bases de 500,00 con margen de 1.000,00: 135,00

Base total 1.000,00 = margen → factor 1; 0,15 × 500,00 + 0,12 × 500,00 = 75,00 + 60,00 = `$135.00`.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Dos_Bases_En_La_Frontera:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Dos_Bases_En_La_Frontera:
  definition result.foundation_and_association_donation_base equals $500.00
  definition result.fondo_cantabria_coopera_donation_base equals $500.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $135.00
```

### 26. Dos bases de 500,00 con margen de 999,99: 134,99865 sube a 135,00

Factor 999,99 ÷ 1.000,00 = 0,99999; 135,00 × 0,99999 = 134,99865 → `$135.00`. El truncamiento daría
134,99.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Dos_Bases_Un_Centimo_Bajo:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Dos_Bases_Un_Centimo_Bajo:
  definition result.foundation_and_association_donation_base equals $500.00
  definition result.fondo_cantabria_coopera_donation_base equals $500.00
  definition result.donations_base_limit equals $999.99
  assertion result.donations_deduction = $135.00
```

### 27. Cien euros con margen de 6,69: 1,0035 → 1,00

Factor 6,69 ÷ 100 = 0,0669; 0,15 × 100,00 × 0,0669 = 0,15 × 6,69 = 1,0035 → `$1.00`. Es el punto
inferior de la frontera del céntimo de la deducción acotada.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Tope_Tres_Decimas_Bajo:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Tope_Tres_Decimas_Bajo:
  definition result.foundation_and_association_donation_base equals $100.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $6.69
  assertion result.donations_deduction = $1.00
```

### 28. Cien euros con margen de 6,70: medio céntimo exacto (1,005) que sube a 1,01

0,15 × 6,70 = 1,005, exactamente medio céntimo → `$1.01`. El truncamiento daría 1,00, de modo que este
caso fija el redondeo mitad al alza **también** cuando la base está acotada por el tope.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Tope_Medio_Centimo_Al_Alza:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Tope_Medio_Centimo_Al_Alza:
  definition result.foundation_and_association_donation_base equals $100.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $6.70
  assertion result.donations_deduction = $1.01
```

### 29. Cien euros con margen de 6,71: 1,0065 → 1,01

0,15 × 6,71 = 1,0065 → `$1.01`. Cierra la frontera del céntimo: 1,00 en 6,69, 1,01 en 6,70 y 1,01 en
6,71.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Tope_Un_Centimo_Sobre_El_Medio:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Tope_Un_Centimo_Sobre_El_Medio:
  definition result.foundation_and_association_donation_base equals $100.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $6.71
  assertion result.donations_deduction = $1.01
```

### 30. Mil euros con margen de un céntimo: 0,0015 → 0,00

Base elegible 0,01; 0,15 × 0,01 = 0,0015 → `$0.00`. El `$0.01` del margen es el menor tope con
contenido y no llega a producir un céntimo de deducción.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Tope_De_Un_Centimo:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Tope_De_Un_Centimo:
  definition result.foundation_and_association_donation_base equals $1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $0.01
  assertion result.donations_deduction = $0.00
```

### 31. Mil euros con margen cero: 0,00

El tope deja la base elegible en `$0.00`: `$0.00`, sin que un cociente con numerador cero invente una
deducción.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Tope_Cero:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Tope_Cero:
  definition result.foundation_and_association_donation_base equals $1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $0.00
  assertion result.donations_deduction = $0.00
```

### 32. Margen desproporcionado: el tope no infla la deducción

Margen de un millón de euros sobre una base de 1.000,00: el factor de reparto se acota en 1 (ADR 003
§3.e.2) y la deducción es 0,15 × 1.000,00 = `$150.00`, no 1.500.000,00 ni nada proporcional al margen.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Margen_Desproporcionado:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Margen_Desproporcionado:
  definition result.foundation_and_association_donation_base equals $1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.donations_deduction = $150.00
```

## 6. Clases de entrada del ticket (`negative_money`, `zero_divisor`)

### 33. Base de fundaciones negativa: suelo en cero

0,15 × (−1.000,00) = −150,00 → `$0.00` (ADR 003 §4.1: la deducción es una minoración y no puede ser
negativa). El tope de 5.000,00 no muerde, de modo que la única regla en juego es el suelo.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Base_Fundaciones_Negativa:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Base_Fundaciones_Negativa:
  definition result.foundation_and_association_donation_base equals -$1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $0.00
```

### 34. Base del Fondo negativa: suelo en cero

0,12 × (−1.000,00) = −120,00 → `$0.00`.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Base_Fondo_Negativa:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Base_Fondo_Negativa:
  definition result.foundation_and_association_donation_base equals $0.00
  definition result.fondo_cantabria_coopera_donation_base equals -$1,000.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $0.00
```

### 35. Las dos bases negativas: suelo en cero y divisor de signo negativo

Base total −2.000,00: la suma es negativa, el cociente del factor no puede dar un reparto con signo
(aunque se cancele, −2.000,00 ÷ −2.000,00 = 1) y la deducción resultante, 0,15 × (−1.000,00) + 0,12 ×
(−1.000,00) = −270,00, se acota en `$0.00`.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Las_Dos_Bases_Negativas:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Las_Dos_Bases_Negativas:
  definition result.foundation_and_association_donation_base equals -$1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals -$1,000.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $0.00
```

### 36. Margen negativo: suelo en cero

Base de 1.000,00 con `donations_base_limit = -$100.00`: la base elegible no puede ser negativa y la
deducción no puede restar cuota → `$0.00`. El texto no regula un margen negativo (el contrato del
llamador lo excluye); el caso fija que el suelo absorbe la entrada fuera de dominio.

```catala
#[test]
declaration scope Test_Cantabria_Donativos_Margen_Negativo:
  output result scope Cantabria_donations_deduction.CantabriaDonationsDeduction

scope Test_Cantabria_Donativos_Margen_Negativo:
  definition result.foundation_and_association_donation_base equals $1,000.00
  definition result.fondo_cantabria_coopera_donation_base equals $0.00
  definition result.donations_base_limit equals -$100.00
  assertion result.donations_deduction = $0.00
```

## 7. Resumen para el cruce con la implementación

| # | Base fundaciones y asociaciones | Base Fondo | Margen (tope) | Cálculo a mano | Esperado |
| ---: | ---: | ---: | ---: | :--- | ---: |
| 01 | $0.00 | $0.00 | $0.00 | sin base, divisor cero | $0.00 |
| 02 | $0.00 | $0.00 | $1,000.00 | sin base, divisor cero | $0.00 |
| 03 | $0.01 | $0.00 | $100.00 | 0,15 × 0,01 = 0,0015 | $0.00 |
| 04 | $0.03 | $0.00 | $100.00 | 0,15 × 0,03 = 0,0045 | $0.00 |
| 05 | $0.04 | $0.00 | $100.00 | 0,15 × 0,04 = 0,006 | $0.01 |
| 06 | $0.00 | $0.04 | $100.00 | 0,12 × 0,04 = 0,0048 | $0.00 |
| 07 | $0.00 | $0.05 | $100.00 | 0,12 × 0,05 = 0,006 | $0.01 |
| 08 | $1.00 | $0.00 | $1,000.00 | 0,15 × 1,00 | $0.15 |
| 09 | $0.00 | $1.00 | $1,000.00 | 0,12 × 1,00 | $0.12 |
| 10 | $100.00 | $0.00 | $1,000.00 | 0,15 × 100,00 | $15.00 |
| 11 | $0.00 | $100.00 | $1,000.00 | 0,12 × 100,00 | $12.00 |
| 12 | $100.00 | $100.00 | $1,000.00 | 15,00 + 12,00 | $27.00 |
| 13 | $1,000.00 | $1,000.00 | $5,000.00 | 150,00 + 120,00 | $270.00 |
| 14 | $0.10 | $0.00 | $100.00 | 0,015 → mitad al alza | $0.02 |
| 15 | $1,000.05 | $0.00 | $5,000.00 | 150,0075 | $150.01 |
| 16 | $0.00 | $83.33 | $1,000.00 | 9,9996 | $10.00 |
| 17 | $0.00 | $1,234.10 | $5,000.00 | 148,092 | $148.09 |
| 18 | $0.10 | $0.05 | $100.00 | 0,015 + 0,006 = 0,021 | $0.02 |
| 19 | $10,000.00 | $0.00 | $100.00 | 0,15 × 100,00 | $15.00 |
| 20 | $0.00 | $1,000.00 | $100.00 | 0,12 × 100,00 | $12.00 |
| 21 | $1,000.00 | $1,000.00 | $500.00 | 270,00 × 0,25 | $67.50 |
| 22 | $1,000.00 | $0.00 | $1,000.00 | factor 1: 0,15 × 1.000,00 | $150.00 |
| 23 | $1,000.01 | $0.00 | $1,000.00 | 0,15 × 1.000,01 × 1.000,00 ÷ 1.000,01 | $150.00 |
| 24 | $999.99 | $0.00 | $1,000.00 | 149,9985 | $150.00 |
| 25 | $500.00 | $500.00 | $1,000.00 | 75,00 + 60,00 | $135.00 |
| 26 | $500.00 | $500.00 | $999.99 | 135,00 × 0,99999 = 134,99865 | $135.00 |
| 27 | $100.00 | $0.00 | $6.69 | 0,15 × 6,69 = 1,0035 | $1.00 |
| 28 | $100.00 | $0.00 | $6.70 | 0,15 × 6,70 = 1,005 | $1.01 |
| 29 | $100.00 | $0.00 | $6.71 | 0,15 × 6,71 = 1,0065 | $1.01 |
| 30 | $1,000.00 | $0.00 | $0.01 | 0,15 × 0,01 = 0,0015 | $0.00 |
| 31 | $1,000.00 | $0.00 | $0.00 | base elegible 0,00 | $0.00 |
| 32 | $1,000.00 | $0.00 | $1,000,000.00 | factor acotado a 1 | $150.00 |
| 33 | -$1,000.00 | $0.00 | $5,000.00 | −150,00 → suelo | $0.00 |
| 34 | $0.00 | -$1,000.00 | $5,000.00 | −120,00 → suelo | $0.00 |
| 35 | -$1,000.00 | -$1,000.00 | $5,000.00 | −270,00 → suelo | $0.00 |
| 36 | $1,000.00 | $0.00 | -$100.00 | base elegible negativa → suelo | $0.00 |
