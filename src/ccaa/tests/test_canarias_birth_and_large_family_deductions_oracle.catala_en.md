> Using Canarias_birth_and_large_family_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CA-11 Deducciones por nacimiento o adopción de hijos (art. 10) y por familia numerosa (art. 13)

Casos del **Oracle ciego** del ticket `W2-CA-11` (arts. 10 y 13 del texto refundido de las
disposiciones legales de la Comunidad Autónoma de Canarias en materia de tributos cedidos por el
Estado, Decreto Legislativo 1/2009, de 1 de diciembre). Cada valor esperado está calculado **a mano**
desde el texto fijado, con la aritmética escrita junto a cada caso, y **no** procede de ninguna
ejecución del módulo (`AGENTS.md` §5.2). No se ha leído ni ejecutado la implementación del Coder ni
sus tests: si un caso falla, el hallazgo es que el módulo (o la spec congelada) no reproduce el BOE,
y se escala con el cierre JSON sin tocar el caso.

- **Texto fijado**: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (norma `BOC-j-2009-90008`,
  commit `7951aeec6dd13c96af46133e271ba20e790e01e2`), artículos 10 (líneas 345–379), 13 (líneas
  465–485), 17 (línea 771) y 18 (líneas 777–779).
- **Interfaz probada**: la `catala-metadata` congelada en `docs/wave2_backlog/canarias.json`, con
  huella `086a0ae1a3fa26cd920e29f470fdc5b6d5501c7e095a7bf29e057a63c5f729a3`.
- **Efectos**: redacción vigente a 1 de enero de 2026 (la última modificación del art. 10 y del
  art. 13 es la disposición final 11.5 y 11.9 de la Ley 9/2025, con efectos 1-1-2025).

## 1. El texto que fija las cuantías

### Artículo 10. Deducciones por nacimiento o adopción de hijos.

1\. Los contribuyentes podrán deducirse la cantidad que en cada caso corresponda de las siguientes:

a) Por cada hijo nacido o adoptado en el periodo impositivo que conviva con el contribuyente:

– 265 euros, cuando se trate del primer o segundo hijo.

– 530 euros, cuando se trate del tercero.

– 796 euros, cuando se trate del cuarto.

– 928 euros, cuando se trate del quinto o sucesivos.

b) En caso de que el hijo o hija nacido o adoptado tenga una minusvalía física, psíquica o sensorial igual o superior al 65 %, siempre que dicho hijo o hija haya convivido con el contribuyente ininterrumpidamente desde su nacimiento o adopción hasta el final del periodo impositivo, la cantidad a deducir será la que proceda de entre las siguientes, además de la que proceda por la aplicación del apartado a) anterior:

– 600 euros, cuando se trate del primer o segundo hijo que padezca dicha discapacidad.

– 1.100 euros, cuando se trate del tercer o posterior hijo que padezca dicha discapacidad, siempre que sobrevivan los anteriores discapacitados.

c) Cuando ambos progenitores o adoptantes tengan derecho a la deducción y no opten por la tributación conjunta, su importe se prorrateará entre ellos por partes iguales.

d) Para determinar el número de orden del hijo nacido o adoptado se atenderá a los hijos que convivan con el contribuyente a la fecha de devengo del impuesto, computándose a dichos efectos tanto los hijos naturales como los adoptivos.

e) A los efectos previstos en el presente artículo, se considerará que conviven con el contribuyente, entre otros, los hijos nacidos o adoptados que, dependiendo de este, estén internados en centros especializados.

2\. Solo tendrán derecho a la aplicación de esta deducción los contribuyentes que no hayan obtenido rentas en el periodo impositivo en que se origina el derecho a la deducción por importe superior a 46.455 euros; y, en el supuesto de tributación conjunta, cuando la unidad familiar no haya obtenido rentas por importe superior a 61.770 euros.

### Artículo 13. Deducción por familia numerosa.

1\. El contribuyente que posea, a la fecha de devengo del impuesto, el título de familia numerosa, expedido por el órgano competente en materia de servicios sociales del Gobierno de Canarias o por los órganos correspondientes de otras comunidades autónomas, podrá deducirse las siguientes cantidades según corresponda:

– 597 euros, cuando se trate de familia numerosa de categoría general.

– 796 euros, cuando se trate de familia numerosa de categoría especial.

Cuando alguno de los cónyuges o descendientes a quienes sea de aplicación el mínimo personal y familiar del impuesto tenga un grado de minusvalía física, psíquica o sensorial igual o superior al 65%, la deducción anterior será de 1.326 y 1.459 euros, respectivamente.

2\. Las condiciones necesarias para la consideración de familia numerosa y su clasificación por categorías se determinarán con arreglo a lo establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas. Esta deducción se practicará por el contribuyente con quien conviva el resto de miembros de la familia numerosa. Cuando estos convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno. Esta deducción es compatible con las relativas al nacimiento o adopción de un hijo.

### Artículo 17. Referencia normativa.

A los efectos de la aplicación de las deducciones autonómicas de la Comunidad Autónoma de Canarias en el impuesto sobre la renta de las personas físicas, las referencias contenidas a la expresión “renta” en las normas reguladoras de las mismas deberán entenderse hechas a la base imponible general y del ahorro definida en la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, o en el texto legal que lo sustituya.

## 2. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud | Entrada del `scope` | Operador / importe |
| :--- | :--- | :--- | :--- |
| 10.1.a) | número de orden del hijo | `newborn_children.birth_order` | 1.º y 2.º → 265; 3.º → 530; 4.º → 796; 5.º y siguientes → 928 |
| 10.1.b) | minusvalía ≥ 65 % del hijo | `newborn_children.disability_level` | `AtLeast65` = 65 % o más; `Between33And65` y `None` quedan fuera |
| 10.1.b) | convivencia ininterrumpida desde el nacimiento hasta el fin del período | `newborn_children.continuous_coexistence_since_birth` | condición del complemento, no de la letra a) |
| 10.1.b) | orden entre los hijos **con discapacidad** | recuento de los hijos con `AtLeast65` y convivencia ininterrumpida | 1.º y 2.º → 600; 3.º y posteriores → 1.100 |
| 10.1.c) | número de contribuyentes con derecho que se reparten el importe | `taxpayers_sharing_deduction` | divide por partes iguales: 2 → mitad, 1 → íntegro |
| 10.2 | «rentas» del contribuyente (art. 17: base imponible general y del ahorro) | `general_tax_base` + `savings_tax_base` | individual: `<=` 46.455; conjunta: `<=` 61.770; superado → `$0` |
| 10.2 | modalidad | `filing_mode` | `Individual` / `Joint`, elige el umbral |
| 13.1 | categoría del título | `large_family_category` | `General` → 597; `Special` → 796 |
| 13.1 | minusvalía ≥ 65 % de un cónyuge o descendiente con derecho al mínimo | `member_with_disability_at_least_65_percent` | `true` → 1.326 (general) y 1.459 (especial) |
| 13.2 | contribuyentes con quienes conviven los miembros | `taxpayers_sharing_deduction` | divide por partes iguales |

## 3. Las lecturas que se prueban (y por qué)

1. **El número de orden es el de la letra a); el complemento de la letra b) se ordena entre los
   hijos con discapacidad.** El art. 10.1.b) dice «el primer o segundo hijo **que padezca dicha
   discapacidad**» y «el **tercer o posterior** hijo que padezca dicha discapacidad»: cuenta hijos
   con discapacidad, no todos los hijos. Un hijo discapacitado que ocupa el cuarto lugar de la
   familia y es el tercer discapacitado cobra 1.100 euros, aunque por la letra a) cobre 796. Los
   casos §5.17, §5.18 y §5.19 discriminan esta lectura frente a la que reutilizaría el número de
   orden de la letra a). Y al revés: el hijo con `birth_order` 3 o 4 que es el **primer** hijo con
   discapacidad de la lista cobra 600 euros de complemento (§5.11 y §5.12), de modo que el ordinal
   del apartado b) no se toma nunca del número de orden del apartado a).
2. **Cada hijo discapacitado cobra por las dos letras a la vez.** El apartado b) concede su importe
   «además de la que proceda por la aplicación del apartado a) anterior»: es acumulación expresa, no
   una alternativa. Todos los casos del §5 con `AtLeast65` y convivencia ininterrumpida suman las dos
   cuantías.
3. **La convivencia ininterrumpida es condición del complemento, no de la letra a).** Un hijo con
   `AtLeast65` y `continuous_coexistence_since_birth` falso cobra sólo la letra a) (§5.13): el texto
   subordina a esa convivencia «la cantidad a deducir» del apartado b), y no la del a).
4. **El 65 % es un umbral cerrado y en el dominio lo decide el constructor del enumerado.**
   `AtLeast65` es «igual o superior al 65 %» (el texto usa esa misma expresión) y `Between33And65`
   queda por debajo: no hay cálculo de porcentaje que hacer y el punto `u` del 65 % es el propio
   constructor (§5.14 frente a §5.9 a §5.12).
5. **El límite del art. 10.2 se mide sobre «rentas», que el art. 17 define como la base imponible
   general y del ahorro.** Por eso el *scope* recibe las dos bases y el umbral se compara con su
   suma. En tributación conjunta el umbral es 61.770 y **sustituye** al de 46.455 —la norma dice «y,
   en el supuesto de tributación conjunta, cuando la unidad familiar no haya obtenido rentas por
   importe superior a 61.770»—, no se acumula con él: los casos §7.7 y §7.8 discriminan las dos
   lecturas.
6. **«Por importe superior a» deja el umbral dentro del derecho.** 46.455,00 exactos y 61.770,00
   exactos cumplen el límite; el céntimo de más lo pierde (§7.2, §7.3, §7.5 y §7.6), y ese es el
   operador `<=` de ADR 003 §1.1.
7. **El prorrateo del art. 10.1.c) actúa cuando ambos progenitores tienen derecho y no hay
   tributación conjunta**, es decir con `taxpayers_sharing_deduction` = 2; con 1 el importe es
   íntegro. El *scope* no puede comprobar el derecho de los progenitores ni la modalidad de
   tributación a estos efectos: eso es contrato del llamador (ADR 003 §4.4). El reparto se aplica
   sobre el importe ya sumado de las letras a) y b) (§6.2 y §6.4).
8. **El importe del art. 13.1 depende de dos datos del llamador**: la categoría del título (que se
   clasifica con la Ley 40/2003, art. 13.2, y por tanto entra resuelta, ADR 003 §4.2) y la existencia
   de un cónyuge o descendiente con derecho al mínimo personal y familiar y minusvalía ≥ 65 %.
9. **El art. 13.2 reparte «por partes iguales» con el mismo campo**: `taxpayers_sharing_deduction`
   = 2 → mitad (§9.5 y §9.6).
10. **Suelo `$0` por sumando y en el total (ADR 003 §4.1).** Con esta interfaz el suelo es
    inobservable: los importes legales son positivos y el divisor va blindado con
    `Integer.max of (n, 1)`, de modo que un divisor negativo tampoco produce un importe negativo
    (§8.6). Se documenta como cobertura no observable, no como caso ausente.
11. **Un solo redondeo (ADR 003 §3.d):** la suma y el reparto se arrastran en `decimal` y se
    convierten a `money` al final, con redondeo al céntimo más próximo. Los casos con división no
    exacta (§9.8) lo fijan.

## 4. Las cuentas a mano (resumen)

| Caso | Hijos (orden, grado, convivencia) | a) | b) | Suma | ÷ | Esperado |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| §5.1 | 1 (1, —, —) | 265 | 0 | 265 | 1 | 265,00 |
| §5.3 | 1 (3, —, —) | 530 | 0 | 530 | 1 | 530,00 |
| §5.4 | 1 (4, —, —) | 796 | 0 | 796 | 1 | 796,00 |
| §5.5 | 1 (5, —, —) | 928 | 0 | 928 | 1 | 928,00 |
| §5.7 | 1..5 | 265+265+530+796+928 = 2.784 | 0 | 2.784 | 1 | 2.784,00 |
| §5.9 | 1 (1, ≥65, sí) | 265 | 600 | 865 | 1 | 865,00 |
| §5.11 | 1 (3, ≥65, sí) | 530 | 600 | 1.130 | 1 | 1.130,00 |
| §5.12 | 1 (4, ≥65, sí) | 796 | 600 | 1.396 | 1 | 1.396,00 |
| §5.17 | 3 (1, 3, 4 · ≥65 · sí) | 265+530+796 = 1.591 | 600+600+1.100 = 2.300 | 3.891 | 1 | 3.891,00 |
| §5.18 | 4 (1 ≥65, 2 no, 3 ≥65, 4 ≥65) | 1.856 | 2.300 | 4.156 | 1 | 4.156,00 |
| §5.19 | 5 (1,2,3 ≥65 · 4,5 no) | 2.784 | 2.300 | 5.084 | 1 | 5.084,00 |
| §6.2 | las de §5.11 | 530 | 600 | 1.130 | 2 | 565,00 |
| §6.4 | las de §5.19 | 2.784 | 2.300 | 5.084 | 2 | 2.542,00 |
| §9.8 | familia numerosa especial | 796 | — | 796 | 3 | 265,33 |

## 5. Art. 10.1.a) — tramo por número de orden, y art. 10.1.b) — complemento por discapacidad

Frontera del ordinal: 2.º → 3.º (265 → 530) y 4.º → 5.º (796 → 928). El importe de cada tramo es
fijo, así que su punto de frontera es el número de orden, no un céntimo.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Order_One_Singleton:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Order_One_Singleton:
  # Primer hijo: 265,00; sin discapacidad, sin reparto (1 contribuyente) y con rentas 0,00
  # (0,00 <= 46.455,00). Lista de un solo elemento (clase empty_and_singleton_list).
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Order_Two_Same_As_First:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Order_Two_Same_As_First:
  # Segundo hijo: la letra a) le da lo mismo que al primero, 265,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Order_Three:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Order_Three:
  # Tercer hijo: 530,00. Frontera superior del tramo de 265 (u = 3.º hijo).
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $530.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Order_Four:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Order_Four:
  # Cuarto hijo: 796,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $796.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Order_Five:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Order_Five:
  # Quinto hijo: primer punto del tramo de 928,00 (frontera 4.º → 5.º).
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 5 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $928.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Order_Seven_Successive:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Order_Seven_Successive:
  # «928 euros, cuando se trate del quinto o sucesivos»: el séptimo cobra lo mismo que el quinto.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 7 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $928.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Orders_One_To_Five:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Orders_One_To_Five:
  # La deducción es «por cada hijo»: 265 + 265 + 530 + 796 + 928 = 2.784,00.
  definition result.newborn_children equals [
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: None -- continuous_coexistence_since_birth: false };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: None -- continuous_coexistence_since_birth: false };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: None -- continuous_coexistence_since_birth: false };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 5 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $2,784.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Orders_Six_And_Seven:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Orders_Six_And_Seven:
  # Dos hijos del tramo sucesivo: 928 + 928 = 1.856,00.
  definition result.newborn_children equals [
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 6 -- disability_level: None -- continuous_coexistence_since_birth: false };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 7 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $1,856.00
```

### El complemento del art. 10.1.b)

Punto `u` del 65 %: `AtLeast65` cobra el complemento y `Between33And65` no. Ordinal del complemento:
el 1.º y el 2.º hijo **con discapacidad** cobran 600 y del 3.º en adelante son 1.100. Por eso un hijo
que es el 3.º o el 4.º de la familia pero el primero con discapacidad cobra 600 (§5.11 y §5.12), y el
1.100 sólo aparece cuando la lista trae tres hijos discapacitados (§5.17, §5.18 y §5.19).

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Disabled_First_Child:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Disabled_First_Child:
  # Primer hijo con minusvalía >= 65 % y convivencia ininterrumpida: letra a) 265,00 +
  # letra b) 600,00 (primer hijo con discapacidad) = 865,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $865.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Disabled_Second_Child_Complement_600:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Disabled_Second_Child_Complement_600:
  # Segundo hijo con discapacidad: 265,00 + 600,00 = 865,00. El complemento de 600 llega hasta el
  # segundo hijo con discapacidad, igual que el tramo de la letra a) llega hasta el segundo hijo.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $865.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Disabled_Third_Child_First_Disabled_Complement_600:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Disabled_Third_Child_First_Disabled_Complement_600:
  # Tercer hijo de la familia (art. 10.1.d) y único hijo con discapacidad de la lista. Letra a):
  # 530,00 por el tercero. Letra b): es el «primer hijo que padezca dicha discapacidad» porque no
  # hay ningún otro hijo discapacitado delante, así que el complemento es 600,00 y no 1.100,00 —
  # el ordinal del apartado b) no es el del apartado a). Total 530,00 + 600,00 = 1.130,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $1,130.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Disabled_Fourth_Child_First_Disabled_Complement_600:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Disabled_Fourth_Child_First_Disabled_Complement_600:
  # Cuarto hijo de la familia y único hijo con discapacidad de la lista: 796,00 de la letra a) más
  # 600,00 de la letra b) —es el primer hijo discapacitado— = 1.396,00. La frontera 600 -> 1.100
  # del complemento está en el tercer hijo CON discapacidad, no en el tercer hijo a secas.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $1,396.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Disabled_Without_Continuous_Coexistence:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Disabled_Without_Continuous_Coexistence:
  # Cuarto hijo con minusvalía >= 65 % pero sin convivencia ininterrumpida desde el nacimiento:
  # la letra b) exige ese requisito y la letra a) no, así que sólo se cobra 796,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $796.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Disabled_Threshold_33_To_65_No_Complement:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Disabled_Threshold_33_To_65_No_Complement:
  # Punto u - epsilon del 65 %: un grado del 33 % al 65 % no alcanza el «igual o superior al 65 %»
  # del art. 10.1.b), así que sólo se cobra la letra a): 530,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: Between33And65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $530.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Disabled_None_Level:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Disabled_None_Level:
  # Sin grado reconocido, aunque se declare convivencia ininterrumpida: sólo 265,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Disabled_Ordinal_Among_Disabled_Only:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Disabled_Ordinal_Among_Disabled_Only:
  # Dos hijos, el primero con discapacidad acreditada y el segundo con minusvalía >= 65 % pero sin
  # convivencia ininterrumpida. Letra a): 265 + 265 = 530. Letra b): sólo el primero cumple las dos
  # condiciones del precepto, así que es el «primer hijo que padezca dicha discapacidad» y cobra
  # 600,00. Total 1.130,00. El segundo no arrastra un complemento que el texto no concede.
  definition result.newborn_children equals [
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $1,130.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Disabled_Third_Disabled_Is_Fourth_Child:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Disabled_Third_Disabled_Is_Fourth_Child:
  # Tres hijos discapacitados que son el 1.º, el 3.º y el 4.º de la familia. Letra a):
  # 265 + 530 + 796 = 1.591. Letra b): 600 + 600 + 1.100 = 2.300 (el cuarto hijo es el TERCER
  # discapacitado). Total 3.891,00. Si el complemento se ordenara por el número de orden de la
  # letra a), el tercer hijo ya cobraría 1.100 y el total sería 4.391,00: el caso discrimina.
  definition result.newborn_children equals [
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $3,891.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Disabled_With_Healthy_Child_In_Between:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Disabled_With_Healthy_Child_In_Between:
  # Cuatro hijos: 1.º y 2.º discapacitados, 3.º sin discapacidad, 4.º discapacitado. Letra a):
  # 265 + 265 + 530 + 796 = 1.856. Letra b): 600 + 600 + 1.100 = 2.300 (el cuarto hijo es el
  # tercer discapacitado, y «sobreviven los anteriores discapacitados»). Total 4.156,00.
  definition result.newborn_children equals [
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: None -- continuous_coexistence_since_birth: false };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $4,156.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Five_Children_Three_Disabled:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Five_Children_Three_Disabled:
  # Cinco hijos, los tres primeros con minusvalía >= 65 % y convivencia ininterrumpida. Letra a):
  # 265 + 265 + 530 + 796 + 928 = 2.784. Letra b): 600 + 600 + 1.100 = 2.300. Total 5.084,00.
  definition result.newborn_children equals [
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: None -- continuous_coexistence_since_birth: false };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 5 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $5,084.00
```

## 6. Art. 10.1.c) — prorrateo «por partes iguales»

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Shared_By_Two_Taxpayers:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Shared_By_Two_Taxpayers:
  # Los dos progenitores tienen derecho y no hay tributación conjunta: 265,00 ÷ 2 = 132,50.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $132.50
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Shared_By_Two_With_Disability:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Shared_By_Two_With_Disability:
  # (530,00 + 600,00) ÷ 2 = 1.130,00 ÷ 2 = 565,00. El reparto recae sobre el importe de las dos
  # letras a la vez porque el art. 10.1.c) dice «su importe», sin distinguir apartados; el
  # complemento son 600,00 porque el único hijo discapacitado es el primero de ellos.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $565.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Shared_By_Four_Taxpayers:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Shared_By_Four_Taxpayers:
  # Cuarto hijo repartido entre cuatro contribuyentes: 796,00 ÷ 4 = 199,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 4
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $199.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Shared_By_Two_Five_Children_Three_Disabled:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Shared_By_Two_Five_Children_Three_Disabled:
  # Las mismas circunstancias de §5.19 con dos contribuyentes: 5.084,00 ÷ 2 = 2.542,00. La suma se
  # hace en `decimal` y se redondea una sola vez, al final (ADR 003 §3.d).
  definition result.newborn_children equals [
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: None -- continuous_coexistence_since_birth: false };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 5 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $2,542.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Joint_Filing_Whole_Amount:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Joint_Filing_Whole_Amount:
  # Art. 10.1.c): «y no opten por la tributación conjunta». Tributando conjuntamente no hay
  # reparto: el llamador entrega 1 y la declaración conjunta cobra los 265,00 íntegros. Las rentas
  # (30.000,00) están por debajo de 61.770,00, el umbral de la conjunta.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.birth_or_adoption_deduction = $265.00
```

## 7. Art. 10.2 — «por importe superior a 46.455 euros» (61.770 en conjunta)

La magnitud comparada es la suma de la base imponible general y de la del ahorro (art. 17). Punto `u`
= 46.455,00 y 61.770,00; son los dos únicos umbrales en dinero de este artículo que funcionan como
límite, y por eso son los que llevan `u - 0,01`, `u` y `u + 0,01`.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Income_Individual_Below_By_One_Cent:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Income_Individual_Below_By_One_Cent:
  # 40.000,00 + 6.454,99 = 46.454,99 = u - 0,01 <= 46.455,00: cumple y cobra 265,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,454.99
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Income_Individual_At_Threshold:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Income_Individual_At_Threshold:
  # 40.000,00 + 6.455,00 = 46.455,00 = u. «No hayan obtenido rentas [...] por importe SUPERIOR a
  # 46.455 euros»: el umbral entra en el derecho y la deducción es 265,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Income_Individual_Above_By_One_Cent:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Income_Individual_Above_By_One_Cent:
  # 40.000,00 + 6.455,01 = 46.455,01 = u + 0,01 > 46.455,00: el céntimo de más deja la deducción
  # en 0,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Income_Joint_Below_By_One_Cent:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Income_Joint_Below_By_One_Cent:
  # Unidad familiar en conjunta: 40.000,00 + 21.769,99 = 61.769,99 = u - 0,01 <= 61.770,00: 265,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,769.99
  definition result.filing_mode equals Joint
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Income_Joint_At_Threshold:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Income_Joint_At_Threshold:
  # 40.000,00 + 21.770,00 = 61.770,00 = u: cumple («no [...] por importe superior a 61.770»).
  # Obsérvese que ya está por encima de 46.455,00 y aun así la conjunta tiene derecho: el umbral de
  # la conjunta es el que rige.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,770.00
  definition result.filing_mode equals Joint
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Income_Joint_Above_By_One_Cent:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Income_Joint_Above_By_One_Cent:
  # 40.000,00 + 21.770,01 = 61.770,01 = u + 0,01: sin derecho, 0,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,770.01
  definition result.filing_mode equals Joint
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Income_Joint_Supera_El_Umbral_Individual:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Income_Joint_Supera_El_Umbral_Individual:
  # 50.000,00 en conjunta: por encima de 46.455,00 y por debajo de 61.770,00. El art. 10.2 fija el
  # umbral de la conjunta en la renta de la unidad familiar, así que hay derecho y la deducción es
  # 265,00. Una implementación que exigiera los dos umbrales a la vez daría 0,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Income_Individual_Supera_El_Umbral:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Income_Individual_Supera_El_Umbral:
  # Los mismos 50.000,00 en tributación individual: por encima de 46.455,00, sin derecho. El umbral
  # de 61.770 no juega en la individual. Deducción 0,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Income_Over_Limit_Zeroes_Largest_Amount:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Income_Over_Limit_Zeroes_Largest_Amount:
  # Los cinco hijos de §5.7 (2.784,00) con rentas 46.455,01: «sólo tendrán derecho [...]», así que
  # no hay deducción aunque la suma sea la mayor del artículo. Deducción 0,00.
  definition result.newborn_children equals [
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 2 -- disability_level: None -- continuous_coexistence_since_birth: false };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: None -- continuous_coexistence_since_birth: false };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 4 -- disability_level: None -- continuous_coexistence_since_birth: false };
              Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 5 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $0.00
```

## 8. Clases de entrada del art. 10: lista vacía, importes negativos y divisor cero

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Empty_List:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Empty_List:
  # Ningún hijo nacido o adoptado en el período: no hay hecho imponible y la deducción es 0,00
  # (clase empty_and_singleton_list, extremo vacío; el de un elemento es §5.1).
  definition result.newborn_children equals []
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Negative_Savings_Base:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Negative_Savings_Base:
  # Base del ahorro negativa (pérdida patrimonial): 40.000,00 + (-60.000,00) = -20.000,00, muy por
  # debajo de 46.455,00, así que el límite se cumple y la deducción es 265,00. La base conserva su
  # signo (ADR 003 §4.1: se acota la deducción, nunca la base). Evidencia de negative_money.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals -$60,000.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Both_Bases_Negative:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Both_Bases_Negative:
  # Las dos bases negativas: -1.000,00 + (-1.000,00) = -2.000,00 <= 46.455,00. El límite se cumple
  # y la deducción es la íntegra del quinto hijo: 928,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 5 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $928.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Zero_Sharing_Taxpayers:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Zero_Sharing_Taxpayers:
  # zero_divisor: el número de contribuyentes del reparto no puede ser cero. Blindado con
  # Integer.max of (n, 1) (ADR 003 §3.e.2), el divisor vale 1 y la deducción es 265,00.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Zero_Sharing_Taxpayers_With_Disability:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Zero_Sharing_Taxpayers_With_Disability:
  # El mismo blindaje con un importe compuesto por las dos letras: 530,00 + 600,00 = 1.130,00
  # íntegros.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 3 -- disability_level: AtLeast65 -- continuous_coexistence_since_birth: true }]
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $1,130.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Negative_Sharing_Taxpayers:
  output result scope Canarias_birth_and_large_family_deductions.CanariasBirthOrAdoptionDeduction
scope Test_Oracle_Canarias_W2CA11_Negative_Sharing_Taxpayers:
  # Un número negativo de contribuyentes está fuera de contrato, pero Integer.max of (n, 1) lo
  # lleva a 1 y la deducción sigue siendo 265,00: el mismo blindaje que el cero, sin producir un
  # importe negativo por un divisor negativo.
  definition result.newborn_children equals [Canarias_birth_and_large_family_deductions.CanariasNewbornChild { -- birth_order: 1 -- disability_level: None -- continuous_coexistence_since_birth: false }]
  definition result.taxpayers_sharing_deduction equals -2
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.birth_or_adoption_deduction = $265.00
```

## 9. Art. 13 — deducción por familia numerosa

Cuatro cuantías según la categoría del título y la existencia de un cónyuge o descendiente con
derecho al mínimo personal y familiar y minusvalía ≥ 65 %: 597 y 796 sin discapacidad, 1.326 y 1.459
con ella, «respectivamente».

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Large_Family_General:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction
scope Test_Oracle_Canarias_W2CA11_Large_Family_General:
  # Categoría general sin discapacidad: 597,00. Sin reparto (1 contribuyente).
  definition result.large_family_category equals General
  definition result.member_with_disability_at_least_65_percent equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $597.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Large_Family_Special:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction
scope Test_Oracle_Canarias_W2CA11_Large_Family_Special:
  # Categoría especial sin discapacidad: 796,00 (la misma cifra que el cuarto hijo del art. 10.1.a,
  # pero por otro precepto).
  definition result.large_family_category equals Special
  definition result.member_with_disability_at_least_65_percent equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $796.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Large_Family_General_With_Disability:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction
scope Test_Oracle_Canarias_W2CA11_Large_Family_General_With_Disability:
  # Cónyuge o descendiente con derecho al mínimo y minusvalía >= 65 % en categoría general:
  # 1.326,00. Frontera del booleano en true (el punto false es §9.1).
  definition result.large_family_category equals General
  definition result.member_with_disability_at_least_65_percent equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,326.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Large_Family_Special_With_Disability:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction
scope Test_Oracle_Canarias_W2CA11_Large_Family_Special_With_Disability:
  # «1.326 y 1.459 euros, respectivamente»: en la especial, 1.459,00.
  definition result.large_family_category equals Special
  definition result.member_with_disability_at_least_65_percent equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.large_family_deduction = $1,459.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Large_Family_General_Shared_By_Two:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction
scope Test_Oracle_Canarias_W2CA11_Large_Family_General_Shared_By_Two:
  # Art. 13.2: los miembros conviven con dos contribuyentes, «el importe de la deducción se
  # prorrateará por partes iguales»: 597,00 ÷ 2 = 298,50.
  definition result.large_family_category equals General
  definition result.member_with_disability_at_least_65_percent equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $298.50
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Large_Family_Special_Disability_Shared_By_Two:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction
scope Test_Oracle_Canarias_W2CA11_Large_Family_Special_Disability_Shared_By_Two:
  # La cuantía mayor repartida entre dos: 1.459,00 ÷ 2 = 729,50.
  definition result.large_family_category equals Special
  definition result.member_with_disability_at_least_65_percent equals true
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.large_family_deduction = $729.50
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Large_Family_General_Shared_By_Four:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction
scope Test_Oracle_Canarias_W2CA11_Large_Family_General_Shared_By_Four:
  # 1.326,00 ÷ 4 = 331,50.
  definition result.large_family_category equals General
  definition result.member_with_disability_at_least_65_percent equals true
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.large_family_deduction = $331.50
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Large_Family_Shared_By_Three_Not_Exact:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction
scope Test_Oracle_Canarias_W2CA11_Large_Family_Shared_By_Three_Not_Exact:
  # División no exacta y un solo redondeo final (ADR 003 §3.d): 796,00 ÷ 3 = 265,333… → 265,33.
  definition result.large_family_category equals Special
  definition result.member_with_disability_at_least_65_percent equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.large_family_deduction = $265.33
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Large_Family_Zero_Sharing_Taxpayers:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction
scope Test_Oracle_Canarias_W2CA11_Large_Family_Zero_Sharing_Taxpayers:
  # zero_divisor en el art. 13.2: con el divisor a cero y blindado a 1, la deducción general es
  # 597,00.
  definition result.large_family_category equals General
  definition result.member_with_disability_at_least_65_percent equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_deduction = $597.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Large_Family_Special_Disability_Zero_Sharing:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction
scope Test_Oracle_Canarias_W2CA11_Large_Family_Special_Disability_Zero_Sharing:
  # El mismo blindaje con la cuantía máxima: 1.459,00 íntegros.
  definition result.large_family_category equals Special
  definition result.member_with_disability_at_least_65_percent equals true
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.large_family_deduction = $1,459.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA11_Large_Family_Negative_Sharing_Taxpayers:
  output result scope Canarias_birth_and_large_family_deductions.CanariasLargeFamilyDeduction
scope Test_Oracle_Canarias_W2CA11_Large_Family_Negative_Sharing_Taxpayers:
  # Fuera de contrato con signo negativo: Integer.max of (n, 1) lleva el divisor a 1 y la deducción
  # especial con discapacidad sigue siendo 1.459,00.
  definition result.large_family_category equals Special
  definition result.member_with_disability_at_least_65_percent equals true
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.large_family_deduction = $1,459.00
```

## 10. Compatibilidad del art. 13.2 in fine («es compatible con las relativas al nacimiento o adopción de un hijo»)

La `catala-metadata` congelada no publica un *scope* de compatibilidad, así que se comprueba por
composición, con las mismas circunstancias personales en los dos *scopes*: el caso
`Test_Oracle_Canarias_W2CA11_Order_Three` (§5.3) da 530,00 en
`CanariasBirthOrAdoptionDeduction` y el caso `Test_Oracle_Canarias_W2CA11_Large_Family_General`
(§9.1) da 597,00 en `CanariasLargeFamilyDeduction`; los dos importes se suman (1.127,00) porque el
texto los declara compatibles y ninguno lleva cláusula de minoración del otro. La deducción del
art. 13 **no** tiene límite de renta: el art. 13.1 no lo establece y el art. 10.2 se refiere sólo «a
esta deducción», la del art. 10. Por eso los casos del art. 13 no declaran bases imponibles.

## 11. Cobertura declarada y cobertura no aplicable

- **Umbrales del backlog probados**: `$265.00` (§5.1, §5.2, §6.1, §5.9), `$530.00` (§5.3, §5.11,
  §5.14, §6.2), `$796.00` (§5.4, §5.12, §5.13, §6.3, §9.2, §9.8), `$928.00` (§5.5, §5.6, §5.8,
  §8.3), `$600.00` (§5.9 a §5.12, §5.16 a §5.19, §6.2, §6.4, §8.5), `$1,100.00` (§5.17 a §5.19,
  §6.4), `$597.00` (§9.1, §9.5, §9.9), `$1,326.00` (§9.3, §9.7), `$1,459.00` (§9.4, §9.6, §9.10,
  §9.11), `$46,455.00` (§7.1 a §7.3, §7.9, §8.2), `$61,770.00` (§7.4 a §7.7) y **65 %** (§5.9 a
  §5.19, §9.3, §9.4, §9.6 y §9.10 a §9.11).
- **`u - 0,01`, `u` y `u + 0,01`** se prueban en los dos únicos umbrales en dinero que funcionan como
  límite de derecho: 46.454,99 / 46.455,00 / 46.455,01 (§7.1 a §7.3) y 61.769,99 / 61.770,00 /
  61.770,01 (§7.4 a §7.6). Las cuantías de 265, 530, 796, 928, 600, 1.100, 597, 1.326 y 1.459 euros
  son importes **fijos** que la ley concede, no umbrales que se comparen: no existe un «264,99» legal
  que las module y su frontera es el número de orden del hijo o el booleano de la discapacidad, que
  sí se prueban en sus dos lados.
- **`$0`** aparece en su punto exacto: deducción nula por lista vacía (§8.1), por límite de renta
  superado en un céntimo (§7.3, §7.6, §7.8, §7.9) y por base cero en los dos casos de renta nula
  (§5.1 y §8.1). El extremo `$0,01` no tiene hecho legal propio: el importe más pequeño que el texto
  concede es una cuantía fija; la renta de 0,01 entra en el límite superior y no cambia nada frente
  a 0,00.
- **`empty_and_singleton_list`**: lista vacía en §8.1 y listas de un solo elemento en §5.1 a §5.6,
  §5.9 a §5.19, §6.1 a §6.3 y §8.2 a §8.6.
- **`negative_money`**: importes negativos literales en las dos bases del art. 10.2 (§8.2 con la base
  del ahorro negativa y §8.3 con las dos negativas).
- **`zero_divisor`**: divisor a cero en los dos *scopes* (§8.4, §8.5, §9.9 y §9.10), y además con
  signo negativo fuera de contrato (§8.6 y §9.11), que el mismo blindaje lleva a 1.
- **No aplicable — `boundary_dates`**: ninguno de los dos *scopes* recibe una fecha (sus entradas son
  una lista de tres campos con dos enteros/enumerados y un booleano, tres importes, dos enteros y un
  `FilingMode`), la clase no está en las `edge_classes` del ticket y el art. 10.1.d) sitúa el número
  de orden «a la fecha de devengo» como dato del llamador (ADR 003 §4.4). No hay fecha de fin de mes
  ni 29 de febrero que probar.
- **No aplicable — escala autonómica**: este ticket no tiene tramos; la escala de la base general y
  del ahorro es `W2-CA-01` (`Canarias_scale`) y su frontera «el límite pertenece al tramo inferior»
  (ADR 003 §1.2) no toca a estos dos *scopes*, que no reciben ni cuota íntegra ni base liquidable.
- **No aplicable — cadena de `label`/`exception`**: el art. 10.1.a) y b) no ordena supuestos
  excluyentes, sino sumandos acumulativos («además de la que proceda por la aplicación del apartado
  a) anterior»), y el art. 13.1 tampoco encadena excepciones: sus cuatro cuantías se seleccionan por
  categoría y por el booleano de la discapacidad, con dos valores por cada rama. La única prelación
  del texto —600 euros hasta el segundo hijo con discapacidad, 1.100 del tercero en adelante— queda
  probada en sus dos lados en §5.9 y §5.10 frente a §5.17, §5.18 y §5.19.
- **No observable con esta interfaz**: el suelo `$0` de la deducción por un importe negativo. Las
  cuantías legales son positivas y el divisor va blindado, así que ningún camino produce un resultado
  negativo; el suelo se cumple por construcción y se documenta aquí en lugar de inventar un caso que
  la ley no prevé.
