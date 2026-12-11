> Using Canarias_birth_and_large_family_deductions
> Using Fiscal_types

# Tests de frontera — W2-CA-11. Deducciones por nacimiento o adopción de hijos (art. 10) y por familia numerosa (art. 13)

Los importes esperados están calculados a mano desde el texto de los dos artículos, sin ejecutar el
módulo.

**Tramos del art. 10.1.a) y del art. 10.1.b).** Las cuantías de 265, 530, 796, 928, 600 y 1.100 euros
no son umbrales sobre una magnitud continua sino cuantías fijas por tramo, así que su frontera se
prueba en los ordinales que la disparan: el segundo y el tercer hijo (`265`/`530`), el cuarto
(`796`), el quinto y el sexto (`y sucesivos`, `928`), el primero y el segundo hijo con discapacidad
(`600`) y el tercero y el cuarto hijo con discapacidad (`1.100`). El ordinal del complemento del
art. 10.1.b) se cuenta **entre los hijos con discapacidad** y no entre todos los hijos, y el caso
`Ordinal_Entre_Los_Hijos_Con_Discapacidad` lo fija: los hijos primero y tercero tienen la minusvalía,
de modo que el tercero es el *segundo* hijo con discapacidad y su complemento es de 600 euros.

**Frontera del céntimo de las cuantías fijas.** Cada cuantía se acota por sus dos lados en el caso que la
devenga (`> $u - 0,01` y `< $u + 0,01`): 265,00 en `Un_Hijo_Primero`, 530,00 en
`Dos_Hijos_Primero_Y_Segundo`, 796,00 en `Cuarto_Hijo_Cuantia` —un solo hijo de orden 4, que es el
caso en que la letra a) paga 796 euros sin sumar los tramos anteriores— y 928,00 en
`Quinto_Hijo_Cuantia`. Los complementos de la letra b) no se devengan solos, porque la letra a) suma
siempre su cuantía al mismo hijo: lo que se acota al céntimo son los totales que los contienen
—265,00 + 600,00 = 865,00 en `Primer_Hijo_Con_Discapacidad` y 530,00 + 1.100,00 = 1.630,00 dentro de
`Tercer_Hijo_Con_Discapacidad_Tercero_Con_Ella`—, y la frontera del complemento queda fijada, aunque
no se pague sola, en:

| Complemento del art. 10.1.b) | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| Primer o segundo hijo con minusvalía ≥ 65 % | $599.99 | $600.00 | $600.01 |
| Tercer o posterior hijo con minusvalía ≥ 65 % | $1,099.99 | $1,100.00 | $1,100.01 |

**Umbrales de renta del art. 10.2.** Se prueban en `u - 0,01`, `u` y `u + 0,01` sobre la suma de las
dos bases imponibles, que es lo que el art. 17 del texto refundido entiende por «rentas» (ADR 006 §5):

| Umbral del art. 10.2 | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| Individual (46.455,00 €) | $46,454.99 | $46,455.00 | $46,455.01 |
| Conjunta (61.770,00 €) | $61,769.99 | $61,770.00 | $61,770.01 |

«No hayan obtenido rentas […] por importe superior a» es `<=` (ADR 003 §1.1), así que el importe
exacto del umbral da derecho a la deducción y el céntimo siguiente no. El caso
`Conjunta_Por_Encima_Del_Umbral_Individual` separa los dos umbrales: 46.455,01 euros no dan derecho
en individual y sí en conjunta. La frontera del `$0` se prueba con la base general en `$0.00` y en
`$0.01`.

**Frontera del 65 %.** Es una frontera de enumeración (`Fiscal_types.DisabilityLevel`: `None`,
`Between33And65` y `AtLeast65`) y se prueba con los tres constructores: por debajo del 65 %
(`Between33And65`) no hay complemento ni cuantía reforzada, y `AtLeast65` es «igual o superior».

**Cuantías fijas del art. 13.1.** 597 euros en la categoría general, 796 en la especial, 1.326 y 1.459
cuando un cónyuge o descendiente con derecho al mínimo personal y familiar tiene un grado de
minusvalía igual o superior al 65 %; el art. 13.2 prorratea «por partes iguales».

**Prorrateo y redondeo único.** El reparto del art. 10.1.c) y del art. 13.2 se compone en `decimal` y
se convierte a `money` una sola vez (ADR 003 §3.d): dos hijos de 265 euros compartidos por tres
progenitores dan 176,67 euros —la suma de los dos redondeos por separado daría 176,66— y 265 ÷ 3 da
88,33 euros.

**Clases de entrada del ticket.** `empty_and_singleton_list` con la lista vacía y con listas de un
solo hijo en los dos *scope*; `zero_divisor` con `taxpayers_sharing_deduction = 0` —precondición
«>= 1» del llamador, acotada con `Integer.max`— en los dos *scope*; y `negative_money` con las dos
bases imponibles negativas.

## 1. Art. 10.1.a). Cuantía por tramo del número de orden

```catala
#[test]
declaration scope Test_W2CA11_Coder_Lista_Vacia:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Lista_Vacia:
  # Sin hijos nacidos o adoptados en el período no hay sumandos: `Decimal.sum` de la lista vacía es
  # cero y la deducción es $0.00 (clase `empty_and_singleton_list`).
  definition result.newborn_children equals []
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Un_Hijo_Primero:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Un_Hijo_Primero:
  # Lista de un solo hijo (clase `empty_and_singleton_list`) y primer hijo: 265,00 euros, ni el céntimo
  # de menos ni el de más. La base general en $0.00 es la frontera inferior del umbral del art. 10.2.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
  assertion result.birth_or_adoption_deduction > $264.99
  assertion result.birth_or_adoption_deduction < $265.01
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Dos_Hijos_Primero_Y_Segundo:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Dos_Hijos_Primero_Y_Segundo:
  # Art. 10.1.a): el segundo hijo también vale 265 euros; 265,00 + 265,00 = 530,00, con su frontera de
  # céntimo por los dos lados.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $530.00
  assertion result.birth_or_adoption_deduction > $529.99
  assertion result.birth_or_adoption_deduction < $530.01
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Tres_Hijos:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Tres_Hijos:
  # Frontera del tramo: el tercer hijo se va a 530 euros y no a 265; 265,00 + 265,00 + 530,00 =
  # 1.060,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $1,060.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Cuatro_Hijos:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Cuatro_Hijos:
  # Frontera del tramo: el cuarto hijo vale 796 euros; 265,00 + 265,00 + 530,00 + 796,00 = 1.856,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $1,856.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Cinco_Hijos:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Cinco_Hijos:
  # Frontera del tramo: el quinto hijo vale 928 euros; 1.856,00 + 928,00 = 2.784,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 5 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $2,784.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Seis_Hijos_Quinto_Y_Sucesivos:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Seis_Hijos_Quinto_Y_Sucesivos:
  # «928 euros, cuando se trate del quinto o sucesivos»: el sexto hijo repite los 928 euros;
  # 2.784,00 + 928,00 = 3.712,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 5 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 6 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $3,712.00
```

```catala
#[test]
declaration scope Test_W2CA11_Art10_Cuarto_Hijo_Cuantia:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Art10_Cuarto_Hijo_Cuantia:
  # Art. 10.1.a): un solo hijo nacido en el periodo con número de orden 4 devenga la cuantía de su
  # tramo, 796,00 euros, sin las de sus hermanos mayores, que no nacieron en el periodo.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $796.00
  assertion result.birth_or_adoption_deduction > $795.99
  assertion result.birth_or_adoption_deduction < $796.01
```

```catala
#[test]
declaration scope Test_W2CA11_Art10_Quinto_Hijo_Cuantia:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Art10_Quinto_Hijo_Cuantia:
  # Art. 10.1.a): «928 euros, cuando se trate del quinto o sucesivos»; un solo hijo de orden 5 devenga
  # los 928,00 euros íntegros, con el céntimo de menos y el de más acotados.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 5 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $928.00
  assertion result.birth_or_adoption_deduction > $927.99
  assertion result.birth_or_adoption_deduction < $928.01
```

## 2. Art. 10.1.b). Complemento por minusvalía igual o superior al 65 %

```catala
#[test]
declaration scope Test_W2CA11_Coder_Primer_Hijo_Con_Discapacidad:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Primer_Hijo_Con_Discapacidad:
  # Art. 10.1.b): «600 euros, cuando se trate del primer o segundo hijo que padezca dicha
  # discapacidad», además de la letra a): 265,00 + 600,00 = 865,00. El complemento no se paga solo, así
  # que su frontera se acota sobre el total.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $865.00
  assertion result.birth_or_adoption_deduction > $864.99
  assertion result.birth_or_adoption_deduction < $865.01
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Segundo_Hijo_Con_Discapacidad:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Segundo_Hijo_Con_Discapacidad:
  # El segundo hijo con discapacidad todavía cobra los 600 euros: 265,00 + (265,00 + 600,00) =
  # 1.130,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $1,130.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Tercer_Hijo_Con_Discapacidad_Primero_Con_Ella:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Tercer_Hijo_Con_Discapacidad_Primero_Con_Ella:
  # El hijo tercero es el primero que padece la discapacidad, así que su complemento es de 600 euros y
  # no de 1.100: 265,00 + 265,00 + (530,00 + 600,00) = 1.660,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $1,660.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Tercer_Hijo_Con_Discapacidad_Tercero_Con_Ella:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Tercer_Hijo_Con_Discapacidad_Tercero_Con_Ella:
  # Con los tres hijos con minusvalía, el tercero es el tercero que la padece y su complemento se va a
  # los 1.100 euros: (265,00 + 600,00) + (265,00 + 600,00) + (530,00 + 1.100,00) = 3.360,00, con el
  # total acotado al céntimo porque el complemento de 1.100 nunca se paga solo.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $3,360.00
  assertion result.birth_or_adoption_deduction > $3,359.99
  assertion result.birth_or_adoption_deduction < $3,360.01
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Cuarto_Hijo_Con_Discapacidad:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Cuarto_Hijo_Con_Discapacidad:
  # «1.100 euros, cuando se trate del tercer o posterior hijo que padezca dicha discapacidad»: el
  # cuarto hijo con minusvalía repite los 1.100 euros; (265,00 + 600,00) + (265,00 + 600,00) +
  # (530,00 + 1.100,00) + (796,00 + 1.100,00) = 5.256,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $5,256.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Ordinal_Entre_Los_Hijos_Con_Discapacidad:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Ordinal_Entre_Los_Hijos_Con_Discapacidad:
  # El hijo tercero es el segundo que padece la discapacidad (el segundo hijo no la padece), así que su
  # complemento es de 600 euros y no de 1.100: (265,00 + 600,00) + 265,00 + (530,00 + 600,00) =
  # 2.260,00. Reutilizar el número de orden de la letra d) daría 2.760,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $2,260.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Discapacidad_Sin_Convivencia_Ininterrumpida:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Discapacidad_Sin_Convivencia_Ininterrumpida:
  # Art. 10.1.b): el complemento exige que el hijo «haya convivido con el contribuyente
  # ininterrumpidamente desde su nacimiento o adopción»; sin esa convivencia solo queda la letra a).
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Discapacidad_Por_Debajo_Del_65:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Discapacidad_Por_Debajo_Del_65:
  # Frontera del 65 %: `Between33And65` no alcanza el grado que el art. 10.1.b) exige, así que no hay
  # complemento y el hijo vale los 265 euros de la letra a).
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: Between33And65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

## 3. Art. 10.2. Límite de rentas en declaración individual: 46.455,00 euros

```catala
#[test]
declaration scope Test_W2CA11_Coder_Individual_Umbral_Menos_Un_Centimo:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Individual_Umbral_Menos_Un_Centimo:
  # 46.454,99 euros no superan el límite individual: 265,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Individual_En_El_Umbral:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Individual_En_El_Umbral:
  # 46.455,00 euros exactos: «no […] por importe superior a 46.455 euros» deja dentro el importe exacto
  # (ADR 003 §1.1), así que la deducción es de 265,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Individual_Umbral_Mas_Un_Centimo:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Individual_Umbral_Mas_Un_Centimo:
  # 46.455,01 euros superan el límite individual: no hay derecho a la deducción.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Individual_Limite_Entre_Las_Dos_Bases:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Individual_Limite_Entre_Las_Dos_Bases:
  # El límite se mide sobre la suma de la base general y la del ahorro: 40.000,00 + 6.455,01 =
  # 46.455,01 euros y no hay derecho, aunque ninguna base llegue sola al umbral.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $0.00
```

## 4. Art. 10.2. Límite de rentas en declaración conjunta: 61.770,00 euros

```catala
#[test]
declaration scope Test_W2CA11_Coder_Conjunta_Umbral_Menos_Un_Centimo:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Conjunta_Umbral_Menos_Un_Centimo:
  # 61.769,99 euros no superan el límite de la unidad familiar: 265,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $61,769.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Conjunta_En_El_Umbral:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Conjunta_En_El_Umbral:
  # 61.770,00 euros exactos: el límite de la conjunta deja dentro el importe exacto; 265,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $31,770.00
  definition result.savings_tax_base equals $30,000.00
  definition result.filing_mode equals Joint
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Conjunta_Umbral_Mas_Un_Centimo:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Conjunta_Umbral_Mas_Un_Centimo:
  # 61.770,01 euros superan el límite de la conjunta: no hay derecho a la deducción.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $61,770.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Conjunta_Por_Encima_Del_Umbral_Individual:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Conjunta_Por_Encima_Del_Umbral_Individual:
  # 46.455,01 euros quedan fuera del límite individual y dentro del de la conjunta: es el caso que
  # distingue los dos umbrales del art. 10.2 y da 265,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.birth_or_adoption_deduction = $265.00
```

## 5. Art. 10.1.c). Prorrateo entre progenitores, redondeo único y cero

```catala
#[test]
declaration scope Test_W2CA11_Coder_Individual_Dos_Progenitores:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Individual_Dos_Progenitores:
  # Art. 10.1.c): 265,00 ÷ 2 = 132,50 euros por progenitor.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $132.50
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Individual_Tres_Progenitores:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Individual_Tres_Progenitores:
  # 265,00 ÷ 3 = 88,333… → 88,33 euros: el redondeo se hace una sola vez, al convertir la suma a
  # `money` (ADR 003 §3.d).
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $88.33
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Individual_Dos_Hijos_Entre_Tres:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Individual_Dos_Hijos_Entre_Tres:
  # El redondeo único se ve aquí: 530,00 ÷ 3 = 176,666… → 176,67 euros, y no los 176,66 que darían los
  # dos sumandos redondeados por separado (88,33 + 88,33).
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $176.67
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Individual_Tres_Hijos_Entre_Tres:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Individual_Tres_Hijos_Entre_Tres:
  # 1.060,00 ÷ 3 = 353,333… → 353,33 euros.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: None -- continuous_coexistence_since_birth: false };
     Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $353.33
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Conjunta_No_Prorratea:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Conjunta_No_Prorratea:
  # Art. 10.1.c): el reparto solo procede cuando los progenitores «no opten por la tributación
  # conjunta», así que con dos contribuyentes y declaración conjunta la deducción es entera: 265,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Divisor_Cero:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Divisor_Cero:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` es 0, fuera de la precondición «>= 1» del
  # llamador; el divisor se acota a 1 y la deducción es la entera, 265,00, sin dividir por cero.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

## 6. Clases de entrada: bases negativas y ordinal fuera de contrato

```catala
#[test]
declaration scope Test_W2CA11_Coder_Bases_Negativas:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Bases_Negativas:
  # Clase `negative_money`: con las dos bases imponibles negativas el límite de renta del art. 10.2 se
  # cumple y no se recorta nada; la deducción es de 265,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Ordinal_Cero:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction

scope Test_W2CA11_Coder_Ordinal_Cero:
  # `birth_order` es 0, fuera de la precondición «>= 1» del art. 10.1.d); se trata como primer hijo y
  # la deducción es de 265,00.
  definition result.newborn_children equals
    [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 0 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

## 7. Art. 13.1. Cuantías por categoría y minusvalía igual o superior al 65 %

```catala
#[test]
declaration scope Test_W2CA11_Coder_Familia_Numerosa_General:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction

scope Test_W2CA11_Coder_Familia_Numerosa_General:
  # Art. 13.1: 597 euros en la categoría general sin minusvalía; un solo contribuyente, importe entero.
  definition result.large_family_category equals General
  definition result.member_with_disability_at_least_65_percent equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $597.00
  assertion result.large_family_deduction > $596.99
  assertion result.large_family_deduction < $597.01
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Familia_Numerosa_Especial:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction

scope Test_W2CA11_Coder_Familia_Numerosa_Especial:
  # Art. 13.1: 796 euros en la categoría especial sin minusvalía.
  definition result.large_family_category equals Special
  definition result.member_with_disability_at_least_65_percent equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $796.00
  assertion result.large_family_deduction > $795.99
  assertion result.large_family_deduction < $796.01
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Familia_Numerosa_General_Con_Discapacidad:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction

scope Test_W2CA11_Coder_Familia_Numerosa_General_Con_Discapacidad:
  # Art. 13.1, párrafo segundo: en la categoría general la deducción «será de 1.326» euros cuando un
  # cónyuge o descendiente con derecho al mínimo personal y familiar tiene minusvalía ≥ 65 %.
  definition result.large_family_category equals General
  definition result.member_with_disability_at_least_65_percent equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,326.00
  assertion result.large_family_deduction > $1,325.99
  assertion result.large_family_deduction < $1,326.01
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Familia_Numerosa_Especial_Con_Discapacidad:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction

scope Test_W2CA11_Coder_Familia_Numerosa_Especial_Con_Discapacidad:
  # Art. 13.1, párrafo segundo: 1.459 euros en la categoría especial con minusvalía ≥ 65 %.
  definition result.large_family_category equals Special
  definition result.member_with_disability_at_least_65_percent equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,459.00
  assertion result.large_family_deduction > $1,458.99
  assertion result.large_family_deduction < $1,459.01
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Familia_Numerosa_Prorrateo_Dos:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction

scope Test_W2CA11_Coder_Familia_Numerosa_Prorrateo_Dos:
  # Art. 13.2: 1.326,00 ÷ 2 = 663,00 euros en la declaración de cada contribuyente.
  definition result.large_family_category equals General
  definition result.member_with_disability_at_least_65_percent equals true
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $663.00
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Familia_Numerosa_Prorrateo_Tres:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction

scope Test_W2CA11_Coder_Familia_Numerosa_Prorrateo_Tres:
  # Art. 13.2: 796,00 ÷ 3 = 265,333… → 265,33 euros, con el redondeo único al final (ADR 003 §3.d).
  definition result.large_family_category equals Special
  definition result.member_with_disability_at_least_65_percent equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $265.33
```

```catala
#[test]
declaration scope Test_W2CA11_Coder_Familia_Numerosa_Divisor_Cero:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction

scope Test_W2CA11_Coder_Familia_Numerosa_Divisor_Cero:
  # Clase `zero_divisor` en el art. 13.2: el divisor se acota a 1 y la deducción es la entera, 597,00.
  definition result.large_family_category equals General
  definition result.member_with_disability_at_least_65_percent equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_deduction = $597.00
```
