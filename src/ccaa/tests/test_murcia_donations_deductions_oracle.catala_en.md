> Using Murcia_donations_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-MU-05 Deducciones por donaciones de la Región de Murcia (art. 1.Dos)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde la spec congelada, con la aritmética escrita al lado de cada caso, y no proceden
de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests:
si un caso falla, el hallazgo es que el módulo o la especificación están mal, y se escala con el
cierre JSON del ticket; **no se ajusta el caso**.

Texto fijado: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (BOE-A-2011-10542, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), artículo 1.Dos, líneas 159-212.
Spec congelada por el Planner en `docs/wave2_backlog/murcia.json`, huella
`e57f4d99ab2ae407549294d58f8d4eb17129d1f8406ead8ce4bc073b3fad267a`.

## 0. Texto de los preceptos que se prueban (cita literal)

**Artículo 1.Dos.1.** «se establece una deducción en la cuota íntegra autonómica por las donaciones
dinerarias puras y simples efectuadas durante el período impositivo», con:

- letra a): «El importe a deducir será el 50 % de las cantidades donadas.».
- letra c): «En todo caso, las cantidades donadas deberán tener como destino la protección del
  patrimonio cultural de la Región de Murcia o la promoción de actividades culturales, artísticas,
  sociales, científico-tecnológicas y medioambientales.».
- letra d): «En el caso de que por las cantidades donadas el contribuyente aplique las deducciones
  estatales por donativos previstas en la normativa reguladora del Impuesto sobre la Renta de las
  Personas Físicas, la base de deducción autonómica se minorará en las cantidades que constituyan la
  base de deducción en aquellas.».

**Artículo 1.Dos.2.** El mismo esquema para la investigación biosanitaria de la Ley 4/1994: letra a)
«El importe a deducir será el 50 % de las cantidades donadas» y letra d) la misma minoración por la
base de la deducción estatal.

**Artículo 1.Dos.3.** «Los contribuyentes podrán deducirse de la cuota íntegra autonómica del impuesto
el 15 % de las donaciones puras y simples efectuadas durante el período impositivo de bienes que,
formando parte del patrimonio cultural de la Comunidad Autónoma de la Región de Murcia, se encuentren
inscritos en el Inventario del Patrimonio Cultural de la Comunidad Autónoma de la Región de Murcia»;
y, en sus dos párrafos finales: «La base de la deducción será el valor contable que tuviesen los
bienes donados en el momento de la transmisión y, en su defecto, el valor determinado conforme a las
normas del impuesto sobre el patrimonio.» y «El valor determinado de acuerdo con lo dispuesto en el
apartado anterior tendrá como límite máximo el valor normal en el mercado del bien o derecho
transmitido en el momento de su transmisión.».

**Artículo 1.Dos.4.** «Las deducciones establecidas en este artículo resultarán incompatibles con el
crédito fiscal a que se refiere el artículo 12 de la Ley de Mecenazgo de la Comunidad Autónoma de la
Región de Murcia, en tanto el referido crédito fiscal permanezca vigente.».

## 1. Cómo se deducen los valores esperados

Las tres superficies publicadas son `cultural_patronage_donation_deduction`,
`biosanitary_research_donation_deduction` y `cultural_heritage_asset_donation_deduction`. Las
magnitudes `internal` de la spec (`deductible_base`, `coefficient`, `book_or_patrimonial_value`) no
son accesibles desde un subscope, así que se comprueban **a través de la salida**, que es la única que
el consumidor ve.

1. **La base de las deducciones dinerarias es la donación minorada en la base estatal** (art.
   1.Dos.1.d y 1.Dos.2.d): «la base de deducción autonómica se minorará en las cantidades que
   constituyan la base de deducción en aquellas». Con `state_donation_deduction_base = $0.00` la base
   es la donación íntegra; los casos 10 a 14 fijan `donación − base estatal` al céntimo.
2. **El coeficiente es el 50 % exacto de esa base** (letra a) de los apartados 1 y 2) y el 15 %
   exacto en la donación de bienes (apartado 3). El porcentaje se compone en `decimal` y se convierte
   a `money` una sola vez (ADR 003 §3.c.1 y §3.d.1), redondeando **mitad al alza** y sin truncar
   (ADR 003 §3.d y §3.e.1). Con un coeficiente de 0,50 la mitad de los céntimos impares cae justo en
   medio céntimo, de modo que este fichero discrimina el criterio en bastantes casos: 0,50 × 0,01 =
   0,005 → `$0.01` (caso 02; truncar daría `$0.00`), 0,50 × 1.234,55 = 617,275 → `$617.28` (caso 23;
   truncar daría `$617.27`) y 0,50 × 999,99 = 499,995 → `$500.00` (caso 13; truncar daría `$499.99`).
3. **Suelo en `$0` de toda deducción en cuota** (ADR 003 §4.1, regla de las deducciones de la Oleada
   2): una donación negativa, o una base estatal mayor que la donación, deja la base en negativo y la
   minoración de la cuota no puede ser negativa; la salida se acota en `$0.00` (casos 12, 15, 16, 33, 50 y 51). No se acota nada más: el art. 1.Dos no fija ningún tope a estas tres deducciones, así que
   no hay `Money.min` que probar y el 50 % y el 15 % se aplican a la base completa (casos 21 y 53).
4. **La base de la donación de bienes es el valor contable y, en su defecto, el del Impuesto sobre el
   Patrimonio, con el límite del valor normal en el mercado** (art. 1.Dos.3, párrafos segundo y
   tercero): `base = Money.min of (valor contable o, en su defecto, patrimonial), (valor de mercado)`.
   El límite es `≤` inclusivo —el límite pertenece al tramo inferior, ADR 003 §1.2—, así que una base
   igual al valor de mercado se deduce íntegra (caso 37).
5. **La incompatibilidad del apartado 4 es la única cadena de excepciones del artículo**, y la
   consecuencia es `$0.00` de deducción: la regla general (50 % o 15 % de la base) queda excepcionada
   por el `label` del crédito fiscal y **no** se modela con una condición negativa que lo silencie
   (`AGENTS.md` §1.2 y ADR 003 §4.3). Los casos 17 a 19, 34 y 52 prueban las dos ramas: con el crédito
   aplicado la salida es `$0.00` aunque la donación sea positiva, y el crédito prevalece sobre la
   minoración estatal (caso 18: donación 1.000,00 y base estatal 200,00, ambas irrelevantes).

Escala autonómica y tramos: **este ticket no tiene escala**. El art. 1.Dos no transcribe ningún cuadro
de tramos ni ninguna «cuota íntegra» que cuadrar; los tramos de Murcia y la coherencia de su columna
«cuota íntegra» pertenecen a `Murcia_scale` (W2-MU-01), y las tres deducciones de este fichero son
porcentajes sobre una base, sin umbral en importe. Por eso las fronteras que se prueban son las de los
dos coeficientes (50 % y 15 %) sobre la base, en `u − 0,01`, `u` y `u + 0,01` de la **deducción**
(casos 06/07/08 con base 0,97 / 1,00 / 1,01 y casos 47/48/49 con base 9,90 / 10,00 / 10,07) y en el
céntimo de la base que hace cambiar el resultado (casos 13/14).

Clases de entrada del ticket (`negative_money`, `edge_classes_strict: true`): se cubre con importes
negativos literales en las tres superficies —donación `-$1,000.00` (caso 16) y `-$0.01` (caso 15),
donación biosanitaria `-$0.01` (caso 33), valor contable `-$1,000.00` (caso 50) y valor de mercado
`-$1.00` (caso 51)—. La spec no declara `zero_divisor` (el backlog deja `zero_divisor_fields` vacío y
el art. 1.Dos no divide por ninguna magnitud), ni listas, ni fechas: la interfaz congelada recibe tres
`money` y un `boolean`, de modo que `empty_and_singleton_list` y `boundary_dates` no tienen estructura
en este módulo. Aun así, los casos 01, 25 y 41 llevan la base estatal, la donación y los tres valores
del bien a `$0.00`, que es la evidencia que pediría un divisor si alguna vez se modelara un cociente.

## 2. Deducción por donaciones al mecenazgo cultural (apartado 1): suelo y primer céntimo

### 01. Donación nula

0,50 × 0,00 = `$0.00`. Es el `$0` de la frontera del suelo de la deducción.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Donacion_Cero:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Donacion_Cero:
  definition result.donations_to_cultural_patronage equals $0.00
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.00
```

### 02. Un céntimo donado (medio céntimo de deducción: redondea hacia arriba)

0,50 × 0,01 = 0,005 → `$0.01`, mitad al alza (ADR 003 §3.d.1). Es el `$0.01` de la frontera del suelo:
con `$0.00` la deducción es `$0.00` (caso 01) y con `$0.01` ya es `$0.01`. Si el módulo truncara, daría
`$0.00` y el caso falla.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Un_Centimo:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Un_Centimo:
  definition result.donations_to_cultural_patronage equals $0.01
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.01
```

### 03. Dos céntimos donados (un céntimo exacto de deducción)

0,50 × 0,02 = 0,01 exacto, sin fracción de céntimo: `$0.01`. Fija que el céntimo del caso 02 no es un
artefacto de redondeo.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Dos_Centimos:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Dos_Centimos:
  definition result.donations_to_cultural_patronage equals $0.02
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.01
```

### 04. Tres céntimos donados (céntimo y medio: redondea hacia arriba)

0,50 × 0,03 = 0,015 → `$0.02`. Con dos céntimos donados la deducción era `$0.01` (caso 03); el tercer
céntimo donado sube la deducción un céntimo, no medio.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Tres_Centimos:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Tres_Centimos:
  definition result.donations_to_cultural_patronage equals $0.03
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.02
```

### 05. Cinco céntimos donados (dos céntimos y medio: redondea hacia arriba)

0,50 × 0,05 = 0,025 → `$0.03`. Segundo medio céntimo del fichero en la superficie del 50 %, con una
base mayor: el criterio mitad al alza se aplica igual.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Cinco_Centimos:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Cinco_Centimos:
  definition result.donations_to_cultural_patronage equals $0.05
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.03
```

## 3. La frontera del 50 % sobre la base (deducción 0,49 / 0,50 / 0,51)

El coeficiente de la letra a) es exactamente 0,50. La frontera se prueba sobre la **deducción** en los
tres puntos de `AGENTS.md` §3: `u − 0,01 = $0.49`, `u = $0.50` y `u + 0,01 = $0.51`, que corresponden a
bases 0,97, 1,00 y 1,01.

### 06. Deducción un céntimo por debajo de medio euro (base 0,97)

0,50 × 0,97 = 0,485 → `$0.49` (mitad al alza). Un 49 % daría 0,4753 → `$0.48` y un 51 % 0,4947 →
`$0.49`, así que el caso fija además el coeficiente por abajo en este punto.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Frontera_Cincuenta_Bajo:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Frontera_Cincuenta_Bajo:
  definition result.donations_to_cultural_patronage equals $0.97
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.49
```

### 07. Deducción de medio euro exacto (base 1,00)

0,50 × 1,00 = 0,50 exacto: `$0.50`. Es el punto `u` de la frontera y el discriminador del coeficiente:
con 0,49 daría `$0.49` y con 0,51 `$0.51`.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Frontera_Cincuenta_Exacta:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Frontera_Cincuenta_Exacta:
  definition result.donations_to_cultural_patronage equals $1.00
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.50
```

### 08. Deducción un céntimo por encima de medio euro (base 1,01)

0,50 × 1,01 = 0,505 → `$0.51` (mitad al alza; truncar daría `$0.50`). Con 0,49 el resultado sería 0,4949
→ `$0.49`, así que el caso también fija el coeficiente por arriba.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Frontera_Cincuenta_Alto:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Frontera_Cincuenta_Alto:
  definition result.donations_to_cultural_patronage equals $1.01
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.51
```

### 09. Base de cien euros: cincuenta justos

0,50 × 100,00 = `$50.00`. Con una base redonda la deducción no arrastra céntimos y el coeficiente se
lee sin ambigüedad.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Base_Cien:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Base_Cien:
  definition result.donations_to_cultural_patronage equals $100.00
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $50.00
```

## 4. La minoración por la base de la deducción estatal (letra d)

### 10. Minoración de 200,00 sobre una donación de 1.000,00

Base = 1.000,00 − 200,00 = 800,00; 0,50 × 800,00 = `$400.00`. Sin la minoración serían `$500.00`, que
es el caso 20: el par fija que la letra d) resta **antes** de aplicar el porcentaje.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Minoracion_Estatal:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Minoracion_Estatal:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $200.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $400.00
```

### 11. Minoración igual a la donación: base cero

Base = 1.000,00 − 1.000,00 = 0,00; 0,50 × 0,00 = `$0.00`. La letra d) no deja margen: si toda la
donación es base de la deducción estatal, no queda base autonómica.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Minoracion_Igual_Donacion:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Minoracion_Igual_Donacion:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $1,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.00
```

### 12. Minoración mayor que la donación: base negativa, suelo en cero

Base = 1.000,00 − 1.200,00 = −200,00; 0,50 × (−200,00) = −100,00 y la deducción en cuota nunca es
negativa: `$0.00` (ADR 003 §4.1). Un dato así es imputación del llamador, pero el suelo es la regla de
las deducciones de la Oleada 2 y aquí se prueba.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Minoracion_Superior_Donacion:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Minoracion_Superior_Donacion:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $1,200.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.00
```

### 13. Minoración de un céntimo: base 999,99 (medio céntimo de deducción)

Base = 1.000,00 − 0,01 = 999,99; 0,50 × 999,99 = 499,995 → `$500.00` (mitad al alza). Truncar daría
`$499.99`, que es exactamente el caso siguiente: los dos casos juntos prueban que la minoración se
aplica al céntimo y que el redondeo es hacia arriba.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Minoracion_Un_Centimo:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Minoracion_Un_Centimo:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $0.01
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $500.00
```

### 14. Minoración de dos céntimos: base 999,98 (céntimo exacto)

Base = 1.000,00 − 0,02 = 999,98; 0,50 × 999,98 = 499,99 exacto → `$499.99`. Entre el caso 13 y este,
un céntimo más de base estatal baja la deducción un céntimo exacto.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Minoracion_Dos_Centimos:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Minoracion_Dos_Centimos:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $0.02
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $499.99
```

## 5. Donaciones negativas y el suelo de la deducción

### 15. Donación de menos un céntimo

0,50 × (−0,01) = −0,005: la deducción se acota en `$0.00` (ADR 003 §4.1). Evidencia `negative_money` en
el importe más pequeño representable.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Donacion_Negativa_Centimo:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Donacion_Negativa_Centimo:
  definition result.donations_to_cultural_patronage equals -$0.01
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.00
```

### 16. Donación de menos mil euros

0,50 × (−1.000,00) = −500,00 → `$0.00`. La salida conserva el suelo aunque la magnitud negativa sea
grande, y con base estatal cero no hay ninguna otra entrada que pueda salvarla.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Donacion_Negativa:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Donacion_Negativa:
  definition result.donations_to_cultural_patronage equals -$1,000.00
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.00
```

## 6. La incompatibilidad con el crédito fiscal (apartado 4)

### 17. Crédito fiscal aplicado con donación positiva

Donación 1.000,00 y base estatal 0,00: sin el crédito serían `$500.00` (caso 20). Con el crédito
aplicado, el apartado 4 declara la deducción incompatible y la salida es `$0.00`.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Credito_Fiscal_Aplicado:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Credito_Fiscal_Aplicado:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals true
  assertion result.cultural_patronage_donation_deduction = $0.00
```

### 18. Crédito fiscal aplicado con minoración estatal: prevalece sobre la letra d)

Donación 1.000,00 y base estatal 200,00 —el caso 10 daría `$400.00`—: con el crédito aplicado manda el
apartado 4 y la salida es `$0.00`. Es la prueba de que la excepción del crédito es un `label` que
envuelve a la regla general y no una condición que se sume a la minoración.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Credito_Fiscal_Prevalece:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Credito_Fiscal_Prevalece:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $200.00
  definition result.regional_patronage_tax_credit_applied equals true
  assertion result.cultural_patronage_donation_deduction = $0.00
```

### 19. Crédito fiscal aplicado sin donación

Donación 0,00, base estatal 0,00 y crédito aplicado: `$0.00`. Fija que las dos ramas de la excepción y
el suelo coinciden sin conflicto (`AGENTS.md` §1.2: la consecuencia es la misma y el caso no debe
levantar un `Conflict`).

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Credito_Fiscal_Donacion_Cero:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Credito_Fiscal_Donacion_Cero:
  definition result.donations_to_cultural_patronage equals $0.00
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals true
  assertion result.cultural_patronage_donation_deduction = $0.00
```

### 20. Contraste sin crédito: la misma donación del caso 17

Donación 1.000,00, base estatal 0,00 y crédito **no** aplicado: 0,50 × 1.000,00 = `$500.00`. Es el
contraste exacto del caso 17 y separa el efecto del `boolean` del de la base.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Sin_Credito_Contraste:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Sin_Credito_Contraste:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $500.00
```

## 7. El artículo no fija tope y no hay arrastre

### 21. Donación de un millón: el 50 % íntegro

0,50 × 1.000.000,00 = `$500,000.00`. El art. 1.Dos.1 no fija límite a la deducción —a diferencia del
art. 110-6 de Aragón—, así que la salida no se acota a ninguna cuota: el módulo no recibe la cuota
íntegra autonómica como entrada precisamente porque no hay tope que comparar.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Sin_Tope:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Sin_Tope:
  definition result.donations_to_cultural_patronage equals $1,000,000.00
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $500,000.00
```

### 22. Base 1.234,57: tercer decimal 5, redondea hacia arriba

0,50 × 1.234,57 = 617,285 → `$617.29`. Truncar daría `$617.28`.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Redondeo_Alto:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Redondeo_Alto:
  definition result.donations_to_cultural_patronage equals $1,234.57
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $617.29
```

### 23. Base 1.234,55: medio céntimo exacto, redondea hacia arriba

0,50 × 1.234,55 = 617,275 → `$617.28`. Es el medio céntimo puro de la superficie del 50 %: truncar
daría `$617.27` y el caso discrimina el criterio de ADR 003 §3.d.1 sin otra entrada que lo estorbe.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Redondeo_Medio_Centimo:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Redondeo_Medio_Centimo:
  definition result.donations_to_cultural_patronage equals $1,234.55
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $617.28
```

### 24. Base 1.234,56: céntimo exacto de deducción

0,50 × 1.234,56 = 617,28 exacto → `$617.28`. Es el par del caso 23: entre 1.234,55 y 1.234,56 la
deducción no se mueve porque el céntimo donado es justamente el medio que ya se había redondeado.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Mecenazgo_Redondeo_Centimo_Exacto:
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction

scope Test_Murcia_Donaciones_Mecenazgo_Redondeo_Centimo_Exacto:
  definition result.donations_to_cultural_patronage equals $1,234.56
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $617.28
```

## 8. Deducción por donaciones a la investigación biosanitaria (apartado 2)

El apartado 2 repite el esquema del apartado 1 —50 % de las cantidades donadas, con la misma minoración
por la base estatal y la misma incompatibilidad del apartado 4— para el destino de investigación
biosanitaria. Su `scope` es independiente, de modo que estos casos comprueban que el 50 % y la
minoración se aplican igual sobre la otra superficie.

### 25. Donación biosanitaria nula

0,50 × 0,00 = `$0.00`.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Biosanitarias_Donacion_Cero:
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction

scope Test_Murcia_Donaciones_Biosanitarias_Donacion_Cero:
  definition result.donations_to_biosanitary_research equals $0.00
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $0.00
```

### 26. Un céntimo biosanitario: medio céntimo, redondea hacia arriba

0,50 × 0,01 = 0,005 → `$0.01`. Mismo criterio que el caso 02 en la otra superficie.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Biosanitarias_Un_Centimo:
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction

scope Test_Murcia_Donaciones_Biosanitarias_Un_Centimo:
  definition result.donations_to_biosanitary_research equals $0.01
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $0.01
```

### 27. Donación biosanitaria de mil euros sin minoración

0,50 × 1.000,00 = `$500.00`. Fija la base completa de la letra a) del apartado 2 con base estatal cero.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Biosanitarias_Base_Mil:
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction

scope Test_Murcia_Donaciones_Biosanitarias_Base_Mil:
  definition result.donations_to_biosanitary_research equals $1,000.00
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $500.00
```

### 28. Dos euros y medio exactos

0,50 × 5,00 = 2,50 → `$2.50`. Importe pequeño con céntimo exacto.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Biosanitarias_Dos_Cincuenta:
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction

scope Test_Murcia_Donaciones_Biosanitarias_Dos_Cincuenta:
  definition result.donations_to_biosanitary_research equals $5.00
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $2.50
```

### 29. Base 5,01: medio céntimo, redondea hacia arriba

0,50 × 5,01 = 2,505 → `$2.51`. Truncar daría `$2.50`, que es el caso anterior: el par aisla el criterio
de redondeo en un importe de cinco euros.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Biosanitarias_Redondeo_Medio_Centimo:
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction

scope Test_Murcia_Donaciones_Biosanitarias_Redondeo_Medio_Centimo:
  definition result.donations_to_biosanitary_research equals $5.01
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $2.51
```

### 30. Minoración de un céntimo: base 999,99

0,50 × 999,99 = 499,995 → `$500.00`. Misma frontera que el caso 13 en la superficie biosanitaria.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Biosanitarias_Minoracion_Un_Centimo:
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction

scope Test_Murcia_Donaciones_Biosanitarias_Minoracion_Un_Centimo:
  definition result.donations_to_biosanitary_research equals $1,000.00
  definition result.state_donation_deduction_base equals $0.01
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $500.00
```

### 31. Minoración de dos céntimos: base 999,98

0,50 × 999,98 = 499,99 exacto → `$499.99`. El céntimo de diferencia con el caso 30 baja la deducción
un céntimo exacto.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Biosanitarias_Minoracion_Dos_Centimos:
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction

scope Test_Murcia_Donaciones_Biosanitarias_Minoracion_Dos_Centimos:
  definition result.donations_to_biosanitary_research equals $1,000.00
  definition result.state_donation_deduction_base equals $0.02
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $499.99
```

### 32. Donación biosanitaria de 2.500,00 con base estatal de 500,00

Base = 2.500,00 − 500,00 = 2.000,00; 0,50 × 2.000,00 = `$1,000.00`. Minoración no trivial sobre una
donación grande.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Biosanitarias_Minoracion_Estatal:
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction

scope Test_Murcia_Donaciones_Biosanitarias_Minoracion_Estatal:
  definition result.donations_to_biosanitary_research equals $2,500.00
  definition result.state_donation_deduction_base equals $500.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $1,000.00
```

### 33. Donación biosanitaria negativa

0,50 × (−0,01) = −0,005: suelo en `$0.00` (ADR 003 §4.1) y evidencia `negative_money`.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Biosanitarias_Donacion_Negativa:
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction

scope Test_Murcia_Donaciones_Biosanitarias_Donacion_Negativa:
  definition result.donations_to_biosanitary_research equals -$0.01
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $0.00
```

### 34. Crédito fiscal aplicado a la deducción biosanitaria

Donación 1.000,00 —el caso 27 daría `$500.00`— con el crédito de la Ley de Mecenazgo aplicado: el
apartado 4 alcanza a «las deducciones establecidas en este artículo» y la salida es `$0.00`.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Biosanitarias_Credito_Fiscal_Aplicado:
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction

scope Test_Murcia_Donaciones_Biosanitarias_Credito_Fiscal_Aplicado:
  definition result.donations_to_biosanitary_research equals $1,000.00
  definition result.state_donation_deduction_base equals $0.00
  definition result.regional_patronage_tax_credit_applied equals true
  assertion result.biosanitary_research_donation_deduction = $0.00
```

## 9. Donación de bienes del patrimonio cultural (apartado 3): base y límite de mercado

### 35. Valor contable por debajo del mercado

Base = menor de (contable 1.000,00, mercado 5.000,00) = 1.000,00; 0,15 × 1.000,00 = `$150.00`. El
límite del tercer párrafo no actúa.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Valor_Contable:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Valor_Contable:
  definition result.donated_asset_book_value equals $1,000.00
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $5,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $150.00
```

### 36. El mercado acota por debajo del valor contable

Base = menor de (1.000,00, 900,00) = 900,00; 0,15 × 900,00 = `$135.00`. Sin el límite del tercer
párrafo serían `$150.00`, así que el caso prueba que el tope se aplica **antes** del porcentaje.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Limite_Mercado:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Limite_Mercado:
  definition result.donated_asset_book_value equals $1,000.00
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $900.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $135.00
```

### 37. El mercado es exactamente el valor contable: el límite es inclusivo

Base = menor de (1.000,00, 1.000,00) = 1.000,00; 0,15 × 1.000,00 = `$150.00`. «Tendrá como límite
máximo» es `≤`: el valor igual al límite se deduce íntegro (el límite pertenece al tramo inferior,
ADR 003 §1.2).

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Limite_Mercado_Exacto:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Limite_Mercado_Exacto:
  definition result.donated_asset_book_value equals $1,000.00
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $1,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $150.00
```

### 38. Un céntimo por debajo del valor contable: base 999,99

Base = 999,99; 0,15 × 999,99 = 149,9985 → `$150.00` (mitad al alza sobre el cuarto decimal). Truncar
daría `$149.99`; el par con los casos 36 y 37 fija el límite al céntimo.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Limite_Mercado_Un_Centimo_Antes:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Limite_Mercado_Un_Centimo_Antes:
  definition result.donated_asset_book_value equals $1,000.00
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $999.99
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $150.00
```

### 39. Sin valor contable: entra el valor del Impuesto sobre el Patrimonio

«La base de la deducción será el valor contable que tuviesen los bienes donados en el momento de la
transmisión y, en su defecto, el valor determinado conforme a las normas del impuesto sobre el
patrimonio»: con valor contable `$0.00` (el único modo de expresar «no hay valor contable» con un
`money` no opcional) la base es el patrimonial, 2.000,00. Base = menor de (2.000,00, 5.000,00) =
2.000,00; 0,15 × 2.000,00 = `$300.00`. Esta lectura de «en su defecto» está registrada como duda en el
cierre JSON: si el módulo tratase `$0.00` como valor contable real, daría `$0.00`.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Valor_Patrimonial_Por_Defecto:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Valor_Patrimonial_Por_Defecto:
  definition result.donated_asset_book_value equals $0.00
  definition result.donated_asset_patrimonial_value equals $2,000.00
  definition result.donated_asset_market_value equals $5,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $300.00
```

### 40. Valor patrimonial acotado por el mercado

Base = menor de (contable 0,00 → patrimonial 2.000,00, mercado 500,00) = 500,00; 0,15 × 500,00 =
`$75.00`. El límite del mercado muerde también cuando la base viene del Impuesto sobre el Patrimonio:
el tercer párrafo dice «el valor determinado de acuerdo con lo dispuesto en el apartado anterior».

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Valor_Patrimonial_Con_Limite:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Valor_Patrimonial_Con_Limite:
  definition result.donated_asset_book_value equals $0.00
  definition result.donated_asset_patrimonial_value equals $2,000.00
  definition result.donated_asset_market_value equals $500.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $75.00
```

### 41. Los tres valores a cero: base cero

Base = menor de (0,00 o su defecto 0,00, 0,00) = 0,00; 0,15 × 0,00 = `$0.00`. Es la evidencia de que
el `$0` de la base no rompe nada: no hay cociente en el módulo.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Sin_Valor:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Sin_Valor:
  definition result.donated_asset_book_value equals $0.00
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $0.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $0.00
```

### 42. Valor contable de un céntimo

0,15 × 0,01 = 0,0015 → `$0.00` al céntimo más próximo. Es el `$0.01` de la frontera del suelo en la
superficie del 15 %: por debajo del primer céntimo de deducción pero con una base positiva, de modo que
el suelo no actúa y el caso aísla el redondeo.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Un_Centimo:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Un_Centimo:
  definition result.donated_asset_book_value equals $0.01
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $1,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $0.00
```

### 43. Valor contable de diez céntimos (un céntimo y medio de deducción)

0,15 × 0,10 = 0,015 → `$0.02`. Con `$0.01` la deducción era `$0.00` (caso 42); aquí ya pasa del medio
céntimo y el redondeo la sube a un céntimo.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Diez_Centimos:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Diez_Centimos:
  definition result.donated_asset_book_value equals $0.10
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $1,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $0.02
```

## 10. El coeficiente del 15 %: redondeo y frontera

### 44. Base 123,43: tercer decimal 4, redondea hacia abajo

0,15 × 123,43 = 18,5145 → `$18.51`.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Redondeo_Abajo:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Redondeo_Abajo:
  definition result.donated_asset_book_value equals $123.43
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $1,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $18.51
```

### 45. Base 123,45: medio céntimo exacto, redondea hacia arriba

0,15 × 123,45 = 18,5175 → `$18.52`. Truncar daría `$18.51` (caso 44).

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Redondeo_Medio_Centimo:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Redondeo_Medio_Centimo:
  definition result.donated_asset_book_value equals $123.45
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $1,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $18.52
```

### 46. Base 123,46: tercer decimal 9, redondea hacia arriba

0,15 × 123,46 = 18,519 → `$18.52`. Es el par del caso 44: un céntimo más de base, un céntimo más de
deducción.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Redondeo_Arriba:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Redondeo_Arriba:
  definition result.donated_asset_book_value equals $123.46
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $1,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $18.52
```

### 47. Frontera del 15 % por debajo: base 9,90, deducción 1,49

0,15 × 9,90 = 1,485 → `$1.49` (mitad al alza). Es el `u − 0,01` de la frontera del 15 %, con
`u = $1.50`.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Frontera_Quince_Bajo:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Frontera_Quince_Bajo:
  definition result.donated_asset_book_value equals $9.90
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $1,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $1.49
```

### 48. Frontera del 15 % exacta: base 10,00, deducción 1,50

0,15 × 10,00 = 1,50 exacto → `$1.50`. El coeficiente es 0,15 exacto: con 0,14 daría `$1.40` y con 0,16
`$1.60`.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Frontera_Quince_Exacta:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Frontera_Quince_Exacta:
  definition result.donated_asset_book_value equals $10.00
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $1,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $1.50
```

### 49. Frontera del 15 % por encima: base 10,07, deducción 1,51

0,15 × 10,07 = 1,5105 → `$1.51`. Es el `u + 0,01` de la frontera del 15 %: completos los tres puntos
1,49 / 1,50 / 1,51.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Frontera_Quince_Alto:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Frontera_Quince_Alto:
  definition result.donated_asset_book_value equals $10.07
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $1,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $1.51
```

## 11. Bienes: valores negativos, crédito fiscal y valores altos

### 50. Valor contable negativo

Base = menor de (−1.000,00, 5.000,00) = −1.000,00; 0,15 × (−1.000,00) = −150,00 → `$0.00` (suelo de
ADR 003 §4.1). Evidencia `negative_money` en la superficie de bienes.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Valor_Contable_Negativo:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Valor_Contable_Negativo:
  definition result.donated_asset_book_value equals -$1,000.00
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $5,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $0.00
```

### 51. Valor de mercado negativo: el límite arrastra la base a negativo

Base = menor de (1.000,00, −1,00) = −1,00; 0,15 × (−1,00) = −0,15 → `$0.00`. Un valor de mercado
negativo es un dato fuera de dominio del llamador, y el suelo de la deducción lo absorbe.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Valor_Mercado_Negativo:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Valor_Mercado_Negativo:
  definition result.donated_asset_book_value equals $1,000.00
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals -$1.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $0.00
```

### 52. Crédito fiscal aplicado a la donación de bienes

Base 1.000,00 con mercado 5.000,00 daría `$150.00` (caso 35); con el crédito fiscal de la Ley de
Mecenazgo aplicado la deducción es `$0.00`, porque el apartado 4 alcanza a «las deducciones
establecidas en este artículo», incluida la del apartado 3.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Credito_Fiscal_Aplicado:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Credito_Fiscal_Aplicado:
  definition result.donated_asset_book_value equals $1,000.00
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $5,000.00
  definition result.regional_patronage_tax_credit_applied equals true
  assertion result.cultural_heritage_asset_donation_deduction = $0.00
```

### 53. Bien de cien mil euros

Base = menor de (100.000,00, 200.000,00) = 100.000,00; 0,15 × 100.000,00 = `$15,000.00`. El 15 % se
aplica sobre la base completa: el art. 1.Dos.3 no fija tope a esta deducción.

```catala
#[test]
declaration scope Test_Murcia_Donaciones_Bienes_Valor_Alto:
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction

scope Test_Murcia_Donaciones_Bienes_Valor_Alto:
  definition result.donated_asset_book_value equals $100,000.00
  definition result.donated_asset_patrimonial_value equals $0.00
  definition result.donated_asset_market_value equals $200,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $15,000.00
```
