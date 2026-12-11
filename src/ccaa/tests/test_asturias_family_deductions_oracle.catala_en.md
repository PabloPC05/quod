> Using Asturias_family_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AS-09 Familias numerosas y familias monoparentales (arts. 11 y 12)

Casos del **Oracle ciego**: cada valor esperado está deducido a mano del texto legal fijado del
Principado de Asturias (`sources/ccaa/2026/asturias/BOE-A-2015-945.md`, norma `BOE-A-2015-945`,
commit `f5bc52e42410dd553485148208fe2b952c8d15cc`), artículos 11 y 12, con la lectura que fija
`docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §8 y las precisiones del Manual práctico de
Renta 2025 de la AEAT recogidas en la `catala-metadata` congelada (huella
`1e26924c987da5d1eff9b69af10592fdbbfde99aad607c5f3691119547977bac`). No se ha leído ni ejecutado
el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es que la implementación (o la
spec congelada) no reproduce el BOE, y se escala con el cierre JSON.

## Texto de partida (cita literal)

`sources/ccaa/2026/asturias/BOE-A-2015-945.md:375-391` (art. 11) y `:393-415` (art. 12):

```text
###### Artículo 11. Deducción para familias numerosas.

1\. Los contribuyentes que formen parte de una unidad familiar que, a fecha de devengo del impuesto, ostente el título de familia numerosa expedido por la autoridad competente en materia de servicios sociales, tendrán derecho a una deducción de:

a) 1000 euros para familias numerosas de categoría general.

b) 2000 euros para familias numerosas de categoría especial.

Se equiparan a familia numerosa de categoría general, a los efectos de la presente deducción, las familias que a fecha de devengo del impuesto estén constituidas por uno o dos ascendientes con dos hijos, sean o no comunes. En este supuesto solo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35 000 euros en tributación individual ni a 45 000 euros en tributación conjunta.

2\. Las condiciones necesarias para la consideración de familia numerosa y su clasificación por categorías se determinarán con arreglo a lo establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

3\. La deducción únicamente resultará aplicable en los supuestos de convivencia del contribuyente con el resto de la unidad familiar. Cuando exista más de un contribuyente con derecho a la aplicación de la deducción y éstos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales, aplicándose el beneficio fiscal únicamente en la declaración de aquéllos que cumplan las condiciones establecidas para ser beneficiarios de la misma. Las anteriores circunstancias se entenderán referidas a la fecha de devengo del impuesto.

> <small>Se modifica por el art. 39.6 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

> <small>Se modifica por el art. 38.6 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

###### Artículo 12. Deducción para familias monoparentales.

1\. Podrá aplicar una deducción de 500 euros todo contribuyente que tenga a su cargo descendientes, siempre que no conviva con cualquier otra persona ajena a los citados descendientes, salvo que se trate de ascendientes que generen el derecho a la aplicación del mínimo por ascendientes establecido en el artículo 59 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

2\. Se considerarán descendientes a los efectos de la presente deducción:

a) Los hijos menores de edad, tanto por relación de paternidad como de adopción, siempre que convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

b) Los hijos mayores de edad con discapacidad, tanto por relación de paternidad como de adopción, siempre que convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

c) Los descendientes a que se refieren las letras a) y b) anteriores que, sin convivir con el contribuyente, dependan económicamente de él y estén internados en centros especializados.

3\. Se asimilarán a descendientes aquellas personas vinculadas al contribuyente por razón de tutela y acogimiento, en los términos previstos en la legislación civil aplicable.

4\. En caso de convivencia con descendientes que no generen derecho a deducción, no se perderá el derecho a la misma siempre y cuando las rentas anuales de aquél, excluidas las exentas, no sean superiores a 8.000 euros.

5\. Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 45.000 euros. No tendrán derecho a deducir cantidad alguna por esta vía los contribuyentes cuya suma de renta del período y anualidades por alimentos exentas excedan de 45.000 euros.

6\. La presente deducción no resultará aplicable a los supuestos de custodia compartida.

7\. Cuando a lo largo del ejercicio se lleve a cabo una alteración de la situación familiar por cualquier causa, a efectos de aplicación de la deducción, se entenderá que ha existido convivencia cuando tal situación se haya producido durante al menos 183 días al año.

> <small>Se modifica por el art. 38.7 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>
```

## Lectura fijada por el ADR 007 §8 (la que se prueba aquí)

El límite de base imponible del art. 11, párrafo segundo, alcanza **solo** a la unidad que accede a
la deducción **por la equiparación** («en este supuesto»), es decir, la que no ostenta el título y
está constituida por uno o dos ascendientes con dos hijos. La unidad que ostenta el título entra por
el párrafo primero y **no tiene límite de base imponible**, tenga los hijos que tenga. En el modelo,
`two_children_household_without_title` es el hecho positivo «esta unidad accede por la equiparación
del párrafo segundo».

## Cuentas a mano (regla única de cálculo)

- **Base imponible** = `general_tax_base` + `savings_tax_base` (art. 11, párrafo segundo: «base
  imponible»; art. 12.5: «base imponible», que la LIRPF define como suma de la general y del ahorro).
- **Cuantía fija**: $1,000.00 (art. 11.1.a), $2,000.00 (art. 11.1.b), $500.00 (art. 12.1). No hay
  porcentaje, tope ni escala en este ticket: la única operación es la división del prorrateo.
- **Prorrateo (art. 11.3)**: solo cuando hay más de un contribuyente con derecho **y** declaran
  individualmente. División por partes iguales: `cuantía ÷ taxpayers_sharing_deduction`, arrastrada
  en `decimal` exacto y convertida a `money` una sola vez, con el céntimo más próximo y la mitad al
  alza (ADR 003 §3.d). En tributación conjunta hay una sola declaración: no hay prorrateo.
- **Divisor cero**: `Integer.max of (n, 1)` (ADR 003 §3.e) → se comporta como un solo contribuyente.
  Es convención de modelado, no texto del BOE; queda anotado en el cierre.
- **Suelo** `$0.00` en la deducción y en cada sumando (ADR 003 §4.1).
- **Umbrales**: «no resulte superior a» 35 000 / 45 000 → se admite la **igualdad** (`<=`). «no sean
  superiores a 8.000» no aparece en este ticket. «al menos 183 días» → se admite **183** (`>= 183`).

| Concepto | Operación | `decimal` exacto | `money` |
| :--- | :--- | ---: | ---: |
| Art. 11.1.a, general | cuantía fija | 1.000,00 | $1,000.00 |
| Art. 11.1.b, especial | cuantía fija | 2.000,00 | $2,000.00 |
| Art. 12.1 | cuantía fija | 500,00 | $500.00 |
| Prorrateo 2 | 1.000 ÷ 2 | 500 | $500.00 |
| Prorrateo 3 (general) | 1.000 ÷ 3 | 333,3333… | $333.33 |
| Prorrateo 3 (especial) | 2.000 ÷ 3 | 666,6666… | $666.67 |
| Prorrateo 6 | 1.000 ÷ 6 | 166,6666… | $166.67 |
| Prorrateo 7 | 1.000 ÷ 7 | 142,8571… | $142.86 |
| Prorrateo 64 (general) | 1.000 ÷ 64 | 15,625 (mitad exacta) | $15.63 |
| Prorrateo 64 (especial) | 2.000 ÷ 64 | 31,25 (exacto) | $31.25 |
| Umbral individual art. 11 | base imponible | 35.000,00 | $35,000.00 |
| Umbral conjunta art. 11 | base imponible | 45.000,00 | $45,000.00 |
| Umbral art. 12.5 | base imponible y renta + anualidades | 45.000,00 | $45,000.00 |
| Umbral art. 12.7 | convivencia | 183 días | — |

**Los dos discriminantes del prorrateo.** (1) El redondeo frente al truncamiento: 1.000 ÷ 64 =
15,625 euros, con el tercer decimal exactamente en medio céntimo, que al alza da $15.63 (truncar
daría $15.62); 1.000 ÷ 3 =
333,3333 → $333.33 y 2.000 ÷ 3 = 666,6666 → $666.67. (2) Que el divisor es el número de
contribuyentes **con derecho** y no el de los que pueden aplicarla: por eso el caso 33 prorratea con
base 35.000,00 (el límite se cumple y el divisor se mantiene en 3), y el caso 32 con el límite
incumplido da $0.00 sin que el divisor rescate nada.

## Umbrales y puntos de frontera

| Umbral | `u−0,01` | `u` | `u+0,01` | Casos |
| :--- | :--- | :--- | :--- | :--- |
| $35,000.00 (art. 11, individual, equiparación) | 34.999,99 | 35.000,00 | 35.000,01 | §2 (1, 2, 3) |
| $45,000.00 (art. 11, conjunta, equiparación) | 44.999,99 | 45.000,00 | 45.000,01 | §3 (1, 2, 3) |
| $45,000.00 (art. 12.5, base imponible) | 44.999,99 | 45.000,00 | 45.000,01 | §6 (1, 2, 3) |
| $45,000.00 (art. 12.5, renta + anualidades) | 44.999,99 | 45.000,00 | 45.000,01 | §6 (4, 5, 6) |
| 183 días (art. 12.7) | 182 | 183 | 184 | §5 (1, 2, 3) |

Y en cada importe fijo se prueban `$0.00` y `$0.01` de la magnitud que lo determina: base imponible
cero y de un céntimo (§1.1, §1.2, §5.4) y deducción sin base negativa (§7).

## 1. Art. 11 — unidad **con título**: la cuantía no depende de la base imponible

`two_children_household_without_title = false` (ostenta el título; art. 11.1, párrafo primero). El
párrafo segundo no le aplica: no hay límite de base imponible (ADR 007 §8).

### 1.1 General, individual, base imponible cero

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Title_General_Individual_Zero_Base:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Title_General_Individual_Zero_Base:
  # Punto $0.00 de la magnitud de entrada: el párrafo primero concede 1.000 euros sin mirar la base,
  # y el suelo en $0 no cambia nada (1000,00 > 0). Con título no hay límite (ADR 007 §8).
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 1.2 General, individual, base imponible de un céntimo

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Title_General_Individual_One_Cent:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Title_General_Individual_One_Cent:
  # Punto $0.01: sigue siendo 1.000 euros; un céntimo de base no altera la cuantía fija.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 1.3 General, individual, 40.000,00 de base (caso de control del ADR 007 §8)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Title_General_Individual_40000:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Title_General_Individual_40000:
  # Caso de control del ADR 007 §8: con título general y 40.000,00 de base imponible la deducción
  # es $1,000.00 (la lectura contraria, que extiende el límite del párrafo segundo al título, daba
  # $0.00). Base = 38.000,00 general + 2.000,00 ahorro = 40.000,00 > 35.000,00, y aun así cobra.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $38,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 1.4 General, individual, base imponible muy alta

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Title_General_Individual_Very_High_Base:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Title_General_Individual_Very_High_Base:
  # Sin límite no hay umbral que cruzar: 1.000.000,00 de base sigue dando $1,000.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $1,000,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 1.5 Especial, individual, 40.000,00 de base (caso de control del ADR 007 §8)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Title_Special_Individual_40000:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Title_Special_Individual_40000:
  # Art. 11.1.b: 2.000 euros para categoría especial, sin límite de base imponible (ADR 007 §8).
  definition result.large_family_category equals Special
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $38,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $2,000.00
```

### 1.6 Especial, conjunta, base imponible muy alta

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Title_Special_Joint_Very_High_Base:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Title_Special_Joint_Very_High_Base:
  # Con título especial y declaración conjunta la base imponible es irrelevante: $2,000.00.
  definition result.large_family_category equals Special
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $2,000,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $2,000.00
```

## 2. Art. 11 — equiparación del párrafo segundo, tributación **individual**: límite $35,000.00

`two_children_household_without_title = true`: uno o dos ascendientes con dos hijos, sin título. «solo
tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35 000
euros en tributación individual».

### 2.1 `u − 0,01` = 34.999,99 (individual)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_34999_99:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_34999_99:
  # Frontera inferior: 34.999,99 <= 35.000,00 → cumple el límite y la cuantía íntegra es $1,000.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 2.2 `u` = 35.000,00 (igualdad admitida)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_35000:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_35000:
  # «no resulte superior a 35 000 euros»: 35.000,00 exactos NO son superiores → cumple → $1,000.00.
  # El límite suma base general y del ahorro: 30.000,00 + 5.000,00 = 35.000,00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 2.3 `u + 0,01` = 35.000,01 (individual)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_35000_01:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_35000_01:
  # Un céntimo por encima del umbral individual: 35.000,01 > 35.000,00 → se pierde la deducción → $0.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

### 2.4 Individual con 40.000,00 de base (caso de control del ADR 007 §8)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_40000:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_40000:
  # Caso de control del ADR 007 §8: la equiparación del párrafo segundo sí tiene límite, y 40.000,00
  # superan los 35.000,00 individuales → $0.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $38,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

### 2.5 Individual con 30.000,00 de base (caso de control del ADR 007 §8)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_30000:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_30000:
  # Misma unidad con 30.000,00: por debajo de 35.000,00 → $1,000.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 2.6 El umbral de 45.000,00 no opera en tributación individual

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_45000:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_45000:
  # En declaración individual el límite del párrafo segundo es 35.000,00, no 45.000,00: con
  # 45.000,00 exactos de base se supera el individual → $0.00 (si se aplicara el de conjunta daría
  # $1,000.00).
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

### 2.7 Equiparación con base imponible 0,00

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_Zero_Base:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_Zero_Base:
  # Punto $0.00: una base imponible nula no supera ningún umbral → $1,000.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 2.8 Equiparación con base imponible de un céntimo

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_One_Cent_Base:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Individual_One_Cent_Base:
  # Punto $0.01 de la base: cumple el límite → $1,000.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

## 3. Art. 11 — equiparación del párrafo segundo, tributación **conjunta**: límite $45,000.00

### 3.1 `u − 0,01` = 44.999,99 (conjunta)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Joint_44999_99:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Joint_44999_99:
  # Frontera inferior del límite de conjunta: 44.999,99 <= 45.000,00 → $1,000.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 3.2 `u` = 45.000,00 (conjunta, igualdad admitida)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Joint_45000:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Joint_45000:
  # «no resulte superior a 45 000 euros en tributación conjunta»: 45.000,00 exactos cumplen → $1,000.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 3.3 `u + 0,01` = 45.000,01 (conjunta)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Joint_45000_01:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Joint_45000_01:
  # 45.000,01 > 45.000,00 → supera el límite de conjunta → $0.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $0.00
```

### 3.4 Conjunta con 40.000,00 de base

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Joint_40000:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Joint_40000:
  # 40.000,00 <= 45.000,00 en conjunta → $1.000,00 (la misma unidad en individual daba $0.00: §2.4).
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $38,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 3.5 Conjunta entre 35.000,00 y 45.000,00 (solo el umbral de conjunta cuenta)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Joint_35000_01:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Joint_35000_01:
  # 35.000,01 supera el umbral individual pero no el de conjunta (45.000,00) → $1,000.00. Discrimina
  # que el límite se elige por `filing_mode` y no se aplica siempre el de 35.000,00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

## 4. Art. 11.3 — prorrateo por partes iguales

Solo en declaración **individual** y con más de un contribuyente con derecho. En conjunta hay una
sola declaración: no se prorratea (§4.10 y §4.11).

### 4.1 General, dos contribuyentes con derecho (divisor 2)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Share_Two:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Share_Two:
  # 1.000,00 ÷ 2 = 500,00 exactos → $500.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $500.00
```

### 4.2 General, tres contribuyentes con derecho (divisor 3)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Share_Three_General:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Share_Three_General:
  # 1.000,00 ÷ 3 = 333,3333… → céntimo más próximo $333.33 (truncar también daría 333,33).
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $333.33
```

### 4.3 Especial, tres contribuyentes con derecho (divisor 3)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Share_Three_Special:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Share_Three_Special:
  # 2.000,00 ÷ 3 = 666,6666… → $666.67 (truncar daría $666.66): discrimina redondeo.
  definition result.large_family_category equals Special
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $666.67
```

### 4.4 General, seis contribuyentes con derecho (divisor 6)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Share_Six:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Share_Six:
  # 1.000,00 ÷ 6 = 166,6666… → $166.67 (truncar daría $166.66).
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 6
  assertion result.large_family_deduction = $166.67
```

### 4.5 General, siete contribuyentes con derecho (divisor 7)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Share_Seven:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Share_Seven:
  # 1.000,00 ÷ 7 = 142,8571… → $142.86.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.large_family_deduction = $142.86
```

### 4.6 General, divisor 64: mitad de céntimo exacta

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Share_Sixty_Four_Half_Cent:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Share_Sixty_Four_Half_Cent:
  # 1.000,00 ÷ 64 = 15,625 euros: el tercer decimal es exactamente medio céntimo y sube al alza
  # → $15.63 (truncar daría $15.62).
  # Es el caso que aísla la regla de la mitad del ADR 003 §3.d sin ningún otro decimal.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 64
  assertion result.large_family_deduction = $15.63
```

### 4.7 Especial, divisor 64: céntimo exacto

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Share_Sixty_Four_Exact:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Share_Sixty_Four_Exact:
  # 2.000,00 ÷ 64 = 31,25 exactos → $31.25 (no hay redondeo que aplicar).
  definition result.large_family_category equals Special
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 64
  assertion result.large_family_deduction = $31.25
```

### 4.8 Un solo contribuyente (divisor 1): la cuantía íntegra

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Share_Singleton:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Share_Singleton:
  # Caso de un solo elemento: 1.000,00 ÷ 1 = $1,000.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 4.9 Divisor cero (convención `Integer.max of (n, 1)`, ADR 003 §3.e)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Share_Zero_Divisor:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Share_Zero_Divisor:
  # Un divisor 0 no puede dividir: `Integer.max of (0, 1)` lo lleva a 1 y la cuantía íntegra se
  # mantiene → $1,000.00. Ni trampa de división ni deducción anulada.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_deduction = $1,000.00
```

### 4.10 Conjunta con tres contribuyentes: no se prorratea

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Joint_No_Sharing:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Joint_No_Sharing:
  # Art. 11.3 prorratea solo cuando «realicen declaración individual del impuesto»: en conjunta la
  # declaración es una y la deducción no se divide → $1,000.00 aunque el divisor sea 3.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $1,000.00
```

### 4.11 Conjunta especial con tres contribuyentes: no se prorratea

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Joint_Special_No_Sharing:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Joint_Special_No_Sharing:
  # Misma regla en categoría especial: 2.000,00 sin dividir → $2,000.00.
  definition result.large_family_category equals Special
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $2,000.00
```

### 4.12 Prorrateo con el límite incumplido: el divisor no rescata nada

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Share_With_Limit_Failed:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Share_With_Limit_Failed:
  # Equiparación, individual, 40.000,00 > 35.000,00: no hay derecho y el reparto entre 3 no cambia
  # nada → $0.00 (no es 1.000 ÷ 3 = 333,33 porque el límite es previo).
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $38,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $0.00
```

### 4.13 Prorrateo con el límite cumplido justo en el umbral

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Share_At_Limit:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Share_At_Limit:
  # Equiparación, individual, 35.000,00 exactos: cumple el límite y se reparte entre 3 →
  # 1.000,00 ÷ 3 = 333,3333… → $333.33.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $333.33
```

## 5. Art. 12.7 — el umbral de los 183 días

«se entenderá que ha existido convivencia cuando tal situación se haya producido durante al menos
183 días al año» → `>= 183`. Sin custodia compartida y con base imponible por debajo del límite,
para aislar la frontera del día.

### 5.1 `u − 1` = 182 días

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Days_182:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Days_182:
  # 182 días no llegan a «al menos 183» → no hay convivencia computable → $0.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 182
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

### 5.2 `u` = 183 días

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Days_183:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Days_183:
  # «durante al menos 183 días»: 183 exactos cumplen → $500.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 183
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

### 5.3 `u + 1` = 184 días

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Days_184:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Days_184:
  # 184 días pasan el umbral → $500.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 184
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

### 5.4 Año completo (365 días)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Days_365:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Days_365:
  # Convicencia durante todo el ejercicio → $500.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

### 5.5 Año bisiesto (366 días)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Days_366_Leap:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Days_366_Leap:
  # El artículo habla de días, no de fechas: en un ejercicio bisiesto el máximo computable es 366 y
  # el umbral sigue siendo 183 → $500.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 366
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

### 5.6 Cero días de convivencia

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Days_Zero:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Days_Zero:
  # Punto 0 del contador: sin días de convivencia no se cumple el mínimo legal → $0.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 0
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

### 5.7 Días negativos (entero sin sentido físico)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Days_Negative:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Days_Negative:
  # Un contador negativo no puede generar deducción: -1 < 183 → $0.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals -1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

### 5.8 Custodia compartida con año completo

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Shared_Custody_Excluded:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Shared_Custody_Excluded:
  # Art. 12.6: «no resultará aplicable a los supuestos de custodia compartida». 365 días no salvan
  # la exclusión → $0.00.
  definition result.shared_custody equals true
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

### 5.9 Custodia compartida justo en el umbral de días y de base

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Shared_Custody_All_Thresholds_Met:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Shared_Custody_All_Thresholds_Met:
  # 183 días y 45.000,00 exactos cumplen todo menos la exclusión del art. 12.6, que prevalece →
  # $0.00. Es la excepción del art. 12.6 ganando a los umbrales del art. 12.5 y 12.7.
  definition result.shared_custody equals true
  definition result.cohabitation_days_with_descendants equals 183
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

## 6. Art. 12.5 — límite de la base imponible y de la renta con anualidades

«Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a
45.000 euros. No tendrán derecho a deducir cantidad alguna por esta vía los contribuyentes cuya suma
de renta del período y anualidades por alimentos exentas excedan de 45.000 euros.» Los dos umbrales
se prueban por separado; el primero sobre la base imponible (general + ahorro), el segundo sobre esa
misma suma más las anualidades por alimentos exentas.

### 6.1 `u − 0,01` = 44.999,99 en la base imponible

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Base_44999_99:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Base_44999_99:
  # 44.999,99 <= 45.000,00 → $500.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

### 6.2 `u` = 45.000,00 en la base imponible (igualdad admitida)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Base_45000:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Base_45000:
  # «no resulte superior a 45.000 euros»: 45.000,00 exactos cumplen → $500.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

### 6.3 `u + 0,01` = 45.000,01 en la base imponible

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Base_45000_01:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Base_45000_01:
  # 45.000,01 > 45.000,00 → pierde el derecho → $0.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

### 6.4 `u − 0,01` = 44.999,99 en renta + anualidades (base muy por debajo)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Annuities_44999_99:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Annuities_44999_99:
  # Base imponible 20.000,00 + anualidades 24.999,99 = 44.999,99 <= 45.000,00 → $500.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $24,999.99
  assertion result.single_parent_family_deduction = $500.00
```

### 6.5 `u` = 45.000,00 en renta + anualidades

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Annuities_45000:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Annuities_45000:
  # 20.000,00 + 25.000,00 = 45.000,00 exactos: «excedan de 45.000» no se cumple → $500.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $25,000.00
  assertion result.single_parent_family_deduction = $500.00
```

### 6.6 `u + 0,01` = 45.000,01 en renta + anualidades

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Annuities_45000_01:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Annuities_45000_01:
  # La base imponible (20.000,00) está muy por debajo del primer umbral, pero la suma con las
  # anualidades exentas (25.000,01) da 45.000,01 > 45.000,00 → «no tendrán derecho a deducir
  # cantidad alguna por esta vía» → $0.00. Discrimina el segundo umbral del art. 12.5.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $25,000.01
  assertion result.single_parent_family_deduction = $0.00
```

### 6.7 La base imponible del art. 12.5 suma general y ahorro (u exacto)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Base_Sums_Savings_45000:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Base_Sums_Savings_45000:
  # 30.000,00 general + 15.000,00 ahorro = 45.000,00 → cumple → $500.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

### 6.8 La base imponible del art. 12.5 suma general y ahorro (u + 0,01)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Base_Sums_Savings_45000_01:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Base_Sums_Savings_45000_01:
  # La general sola (30.000,00) no supera el umbral; con el ahorro (15.000,01) la base es 45.000,01
  # → $0.00. Discrimina que el límite se mide sobre base general + ahorro.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

### 6.9 Base imponible alta con anualidades que la compensan

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Base_Over_Limit_Compensated:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Base_Over_Limit_Compensated:
  # La base imponible es 50.000,00, superior al umbral del primer inciso del art. 12.5, y eso basta
  # para perder el derecho aunque la suma con anualidades negativas baje de 45.000,00 → $0.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals -$10,000.00
  assertion result.single_parent_family_deduction = $0.00
```

### 6.10 Base imponible 0,00

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Base_Zero:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Base_Zero:
  # Punto $0.00 de la base: cumple todos los límites → $500.00 (la cuantía es fija, no proporcional).
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

### 6.11 Base imponible de un céntimo

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Base_One_Cent:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Base_One_Cent:
  # Punto $0.01 de la base: sigue dando la cuantía íntegra → $500.00.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

## 7. Importes negativos (`negative_money`)

ADR 003 §4.1: suelo `$0` en la deducción y en cada sumando; un importe negativo de entrada no puede
producir una deducción negativa ni invertir el sentido de los umbrales («no resulte superior a» se
cumple trivialmente con una base negativa).

### 7.1 Art. 11 con título y bases negativas

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Title_Negative_Bases:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Title_Negative_Bases:
  # Base imponible -6.000,00: no hay límite con título y la deducción no puede ser negativa →
  # $1,000.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 7.2 Art. 11 con equiparación y base negativa

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Negative_Base:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Two_Children_Negative_Base:
  # Base imponible -1.000,00: cumple el límite del párrafo segundo sin discusión → $1,000.00.
  definition result.large_family_category equals General
  definition result.two_children_household_without_title equals true
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,000.00
```

### 7.3 Art. 11 especial con prorrateo y base negativa

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art11_Special_Negative_Base_Share_Two:
  output result scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art11_Special_Negative_Base_Share_Two:
  # 2.000,00 ÷ 2 = 1.000,00 exactos; la base negativa no altera nada → $1,000.00.
  definition result.large_family_category equals Special
  definition result.two_children_household_without_title equals false
  definition result.general_tax_base equals -$40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $1,000.00
```

### 7.4 Art. 12 con base negativa

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Negative_Base:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Negative_Base:
  # Base imponible -1.500,00: cumple el límite y la deducción se mantiene en $500.00, nunca negativa.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $500.00
```

### 7.5 Art. 12 con anualidades negativas

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Art12_Negative_Annuities:
  output result scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Art12_Negative_Annuities:
  # Base 40.000,00 y anualidades -1.000,00: la suma (39.000,00) queda por debajo de 45.000,00 →
  # $500.00. Un importe negativo no puede convertir la suma en un incumplimiento.
  definition result.shared_custody equals false
  definition result.cohabitation_days_with_descendants equals 365
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals -$1,000.00
  assertion result.single_parent_family_deduction = $500.00
```

## 8. Acumulación de las dos deducciones (no hay incompatibilidad en el texto)

El BOE no declara incompatibles los arts. 11 y 12 ni publica un tope conjunto: cada scope se
satisface por separado, y el mismo contribuyente puede cobrar las dos si cumple los dos supuestos.

### 8.1 Mismo contribuyente con las dos deducciones (especial, conjunta)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS09_Both_Deductions_Special_Joint:
  output large_family scope Asturias_family_deductions.AsturiasLargeFamilyDeduction
  output single_parent scope Asturias_family_deductions.AsturiasSingleParentFamilyDeduction
scope Test_Oracle_Asturias_W2AS09_Both_Deductions_Special_Joint:
  # Familia numerosa especial (2.000,00) que además es monoparental sin custodia compartida, con
  # 184 días de convivencia y 45.000,00 de base: 2.000,00 + 500,00 = 2.500,00 acumulados.
  definition large_family.large_family_category equals Special
  definition large_family.two_children_household_without_title equals false
  definition large_family.general_tax_base equals $40,000.00
  definition large_family.savings_tax_base equals $5,000.00
  definition large_family.filing_mode equals Joint
  definition large_family.taxpayers_sharing_deduction equals 1
  assertion large_family.large_family_deduction = $2,000.00
  definition single_parent.shared_custody equals false
  definition single_parent.cohabitation_days_with_descendants equals 184
  definition single_parent.general_tax_base equals $40,000.00
  definition single_parent.savings_tax_base equals $5,000.00
  definition single_parent.exempt_food_annuities equals $0.00
  assertion single_parent.single_parent_family_deduction = $500.00
```
