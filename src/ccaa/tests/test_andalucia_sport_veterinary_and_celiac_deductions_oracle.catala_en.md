> Using Andalucia_sport_veterinary_and_celiac_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AN-11 Deducciones por ejercicio físico (22 bis), gastos veterinarios (22 ter) y enfermedad celíaca (22 quater)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el
módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (BOE-A-2021-17915, commit
`feeb17585f1e3df312b83aae43ad8f81ce6f41f2`), artículos **22 bis** (líneas 449-464), **22 ter**
(líneas 465-504), **22 quater** (líneas 505-522) y **60** (líneas 1231-1236). La interfaz que se
prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/andalucia.json`, con
huella `37e27e37f3745be38f3d0164ed30b7d58e7359ffe11ee0ee3b27ef8ca943e4e5`.

## 0. Texto de los artículos (cita literal)

### Artículo 22 bis

```text
###### Artículo 22 bis. Deducción para fomentar el ejercicio físico y la práctica deportiva.

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas del 15% de las cantidades satisfechas en el periodo impositivo en concepto de cuotas de pertenencia o adhesión a gimnasios, centros deportivos, clubes deportivos, federaciones deportivas y secciones deportivas o de recreación deportiva de otras entidades no deportivas, para el desarrollo de actividades de ejercicio físico o práctica deportiva por el contribuyente o por su cónyuge o pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras Administraciones Públicas, o por aquellas personas que den derecho a la aplicación del mínimo por descendientes y ascendientes regulado en la normativa estatal del impuesto sobre la renta de las personas físicas.

2\. El importe máximo de la deducción aplicable será de 100 euros anuales por contribuyente.

3\. Tendrá derecho a aplicar esta deducción el contribuyente que haya satisfecho de forma efectiva, total o parcialmente, las cantidades que constituyan el gasto objeto de la deducción, siempre que las actividades se realicen por las personas a que se refiere el apartado 1.

Cuando el gasto haya sido satisfecho por varios contribuyentes, la deducción se aplicará en función de las cantidades efectivamente abonadas por cada uno, respetando en todo caso el límite previsto en el apartado 2.

4\. El derecho a la aplicación de esta deducción deberá justificarse conforme a lo establecido en el artículo 60.

> <small>Se añade por la disposición final 9.3 de la Ley 8/2025, de 22 de diciembre. [Ref. BOE-A-2026-945](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-945)</small>

> <small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 18.b) de la citada Ley.</small>
```

### Artículo 22 ter

```text
###### Artículo 22 ter. Deducción por gastos veterinarios derivados de la adquisición de animales de compañía o de la tenencia de perros de asistencia.

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas del 30% de las cantidades satisfechas en el periodo impositivo en concepto de gastos veterinarios derivados de la adquisición de animales de compañía o de la tenencia de perros de asistencia.

2\. El importe máximo de la deducción será de 100 euros anuales por contribuyente y será aplicable en relación con los gastos veterinarios satisfechos por el contribuyente desde el 1 de enero de 2025 y durante los periodos siguientes:

a) Con carácter general, durante el año siguiente a la fecha de adquisición del animal de compañía.

b) En caso de que la adquisición del animal de compañía se realice mediante adopción, durante los tres años siguientes a la fecha de la adopción.

c) En el supuesto de que se trate de un perro de asistencia, durante todo el periodo de tenencia del animal por parte del contribuyente.

3\. A los efectos de este artículo, se entenderá por:

a) Animales de compañía, los definidos en el párrafo a) del artículo 3 de la Ley 7/2023, de 28 de marzo, de protección de los derechos y el bienestar de los animales o norma que la sustituya.

b) Perros de asistencia, los definidos en el párrafo cc) del artículo 3 de la Ley 7/2023, de 28 de marzo, y en el Real Decreto 409/2025, de 27 de mayo, por el que se regula la actividad y bienestar de los perros de asistencia, que lo desarrolla.

A estos efectos, se entenderán comprendidos en esta definición los perros de aviso que, cumpliendo los requisitos establecidos en el Real Decreto 409/2025, de 27 de mayo, estén destinados a la protección y acompañamiento de las víctimas de violencia de género, siempre que estas tengan dicha consideración conforme a lo previsto en la Ley 13/2007, de 26 de noviembre, de medidas de prevención y protección integral contra la violencia de género, o en las normas que las sustituyan.

4\. Tendrán la consideración de gastos veterinarios derivados de la adquisición de animales de compañía o de la tenencia de perros de asistencia los siguientes, siempre que hayan sido efectivamente satisfechos por el contribuyente:

a) Los relativos a vacunaciones, desparasitación y demás tratamientos que resulten obligatorios conforme a lo dispuesto en el artículo 3 de la Orden de la Consejería de Agricultura y Pesca, de 19 de abril de 2010, por la que se establecen los tratamientos obligatorios de los animales de compañía, los datos para su identificación en la venta y los métodos de sacrificio de los mismos en la Comunidad Autónoma de Andalucía, o norma que la sustituya.

b) Los gastos de esterilización del animal, cuando dicha intervención sea preceptiva de conformidad con lo dispuesto en los artículos 23.1.a) y 26.i) de la Ley 7/2023, de 28 de marzo, y en el artículo 29 de la Ley 11/2003, de 24 de noviembre, de protección de los animales, o en las normas que las sustituyan.

5\. La deducción solo será aplicable cuando concurran los siguientes requisitos:

a) En caso de que la adquisición del animal de compañía por el contribuyente se produzca mediante venta, cesión o adopción, esta deberá realizarse conforme a lo previsto en los artículos 55, 56, 57 y 58 de la Ley 7/2023, de 28 de marzo.

b) Que los gastos estén debidamente justificados mediante factura expedida por profesional o centro veterinario legalmente autorizado.

c) Que la suma de la base imponible general y del ahorro del contribuyente no supere los 80.000 euros en tributación individual ni los 100.000 euros en tributación conjunta.

6\. En el caso de adquisición de animales de compañía, la deducción solo será aplicable para aquellas adquisiciones formalizadas a partir del 1 de enero de 2025. Esta limitación no resultará de aplicación a los perros de asistencia, sin perjuicio de lo dispuesto en el apartado 2.c).

> <small>Se añade por la disposición final 9.4 de la Ley 8/2025, de 22 de diciembre. [Ref. BOE-A-2026-945](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-945)</small>

> <small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 18.b) de la citada Ley.</small>
```

### Artículo 22 quater

```text
###### Artículo 22 quater. Deducción para familias con enfermedad celíaca diagnosticada.

1\. Los contribuyentes podrán aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 100 euros por cada persona integrante de su núcleo familiar que tenga enfermedad celíaca diagnosticada.

2\. A los exclusivos efectos de esta deducción, se consideran personas integrantes del núcleo familiar del contribuyente al propio contribuyente, su cónyuge o pareja inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras Administraciones Públicas, y a aquellas personas que le den derecho a la aplicación del mínimo por ascendientes o descendientes regulado en la normativa estatal del impuesto sobre la renta de las personas físicas.

3\. Cuando dos o más contribuyentes tengan derecho a la aplicación de la deducción por razón de una misma persona, su importe se distribuirá por partes iguales.

4\. La condición de enfermedad celíaca deberá acreditarse mediante informe médico oficial que recoja el diagnóstico definitivo conforme a los criterios reconocidos por la comunidad científica. Dicho informe deberá ser emitido:

a) Por profesionales en ejercicio en el Sistema Sanitario Público de Andalucía (SSPA) o en otros servicios de salud públicos integrados en el Sistema Nacional de Salud (SNS), debidamente identificados mediante su código numérico personal (CNP) o el homólogo que corresponda en cada Comunidad Autónoma.

b) En el caso de pacientes con aseguramiento sanitario privado, por profesionales adscritos a la entidad aseguradora correspondiente, debidamente identificados mediante su número de colegiado.

> <small>Se añade por la disposición final 9.5 de la Ley 8/2025, de 22 de diciembre. [Ref. BOE-A-2026-945](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-945)</small>

> <small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 18.b) de la citada Ley.</small>
```

### Artículo 60 (remisión del art. 22 bis.4)

```text
###### Artículo 60. Obligaciones formales.

1\. Los contribuyentes del impuesto sobre la renta de las personas físicas estarán obligados a conservar durante el plazo máximo de prescripción los justificantes y documentos que acrediten el derecho a disfrutar de las deducciones de la cuota íntegra autonómica que se contemplan en la presente Ley y que hayan aplicado en sus declaraciones por dicho impuesto.

2\. Mediante orden del titular de la Consejería competente en materia de Hacienda podrán establecerse obligaciones específicas de justificación, destinadas al control de las deducciones a que se refiere el apartado anterior.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **Un solo redondeo por magnitud legal, y ese redondeo redondea, no trunca** (ADR 003 §3.c.1 y
   §3.e.1). Las tres deducciones se componen en `decimal` y se convierten a `money` una sola vez; la
   conversión a `money` redondea a céntimos **alejándose de cero** (`docs/CATALA_1X_SPEC.md` §2). Por
   eso `15 % × 666,66 = 99,999` da `100,00` y no `99,99`, y `30 % × 333,32 = 99,996` da `100,00`.
   Ningún caso de este fichero cae exactamente en medio céntimo, así que no hay ninguna frontera de
   redondeo ambigua.
2. **El tope de los arts. 22 bis.2 y 22 ter.2 es un importe de deducción, no una base.** «El importe
   máximo **de la deducción** … será de 100 euros anuales por contribuyente»: se aplica **después**
   del porcentaje, `min(15 % × cuotas; 100,00)` y `min(30 % × gastos; 100,00)`. El tipo se aplica a la
   totalidad de lo satisfecho, no a una base recortada a 666,67 ni a 333,33 euros.
3. **Suelo en `$0` de cada deducción** (ADR 003 §4.1). Los tres *scope* devuelven `money` no negativo:
   con importes negativos del llamador (clase `negative_money`) la deducción es `$0.00`, nunca un
   importe negativo. El suelo se aplica a la deducción, no a la entrada: un gasto negativo entra con
   su signo y el `$0` lo corta al final.
4. **«la suma de la base imponible general y del ahorro … no supere los 80.000 euros en tributación
   individual ni los 100.000 euros en tributación conjunta»** (art. 22 ter.5.c) → `<= U` (ADR 003
   §1.1, fila «no supere»): el valor exacto del umbral **cumple** y `u + 0,01` **no cumple**. La
   magnitud limitada es la **suma** de las dos entradas, no cada una: 40.000,00 + 40.000,00 = 80.000,00
   pasa el umbral individual aunque ninguna base llegue sola al umbral. Las bases negativas entran con
   su signo en la suma (art. 48.a LIRPF) y el *scope* no las corrige (ADR 003 §4.4).
5. **«a partir del 1 de enero de 2025»** (art. 22 ter.6) → `>= $2025-01-01` sobre la fecha de
   adquisición o adopción del animal de compañía (ADR 003 §1.1, fila «a partir de U»: el primer día
   entra). Es un requisito **de la fecha de adquisición**, no de la fecha de los gastos: 2024-12-31 no
   cumple y 2025-01-01 sí. El propio art. 22 ter.6 exime de esta limitación a los perros de asistencia.
6. **«durante el año siguiente a la fecha de adquisición»** (art. 22 ter.2.a) y **«durante los tres
   años siguientes a la fecha de la adopción»** (art. 22 ter.2.b) se modelan con la tabla del ADR 003
   §2.1 para «dentro del año siguiente a `F`»: `F < fecha <= Date.add_round_down of F, N year`, es
   decir inicio excluido y aniversario incluido, con la suma de años recortada al último día del mes
   cuando el día no existe (ADR 003 §2.2 y art. 5.1 CC). El aniversario exacto **cumple** y el día
   siguiente **no**.
7. **«durante todo el periodo de tenencia del animal»** (art. 22 ter.2.c) no tiene fecha de cierre en
   el texto: el *scope* no recibe el fin de la tenencia, así que un perro de asistencia cumple el
   requisito de período **cualquiera que sea** la fecha de adquisición y el devengo. Es también la
   letra que el art. 22 ter.6 deja fuera de la limitación temporal de 2025.
8. **Orden de los supuestos del art. 22 ter.2: c) prevalece sobre b) y b) sobre a).** Las tres letras
   son excluyentes en la práctica (un animal es perro de asistencia, o de compañía adoptado, o de
   compañía adquirido de otro modo) y la letra más favorable se aplica cuando concurren dos: el
   apartado 6 confirma que el régimen del perro de asistencia se superpone al general y no al revés.
9. **`negative_money`, `boundary_dates` y `zero_divisor` son las clases declaradas por el ticket**, y
   cada una tiene su evidencia: importes negativos literales (§2.11, §2.12, §3.10, §4.9, §4.10, §4.11,
   §6.15 y §6.16), fechas de fin de mes y 29 de febrero bisiesto (§5.13 a §5.16) y el divisor de
   reparto a cero (§6.13 y §6.14).
   El ticket **no** declara `empty_and_singleton_list` y ninguno de los tres *scope* recibe listas.
10. **No hay escala autonómica en este ticket.** Los tres artículos son deducciones de cuota que se
    restan de la cuota íntegra autonómica; los tramos y la columna «Cuota íntegra» de la escala de
    Andalucía se prueban en `test_andalucia_scale_oracle.catala_en.md`. Tampoco hay prorrateo por
    titularidad: el reparto del art. 22 bis.3 y del art. 22 quater.3 lo resuelve la entrada del
    llamador (§2 y §6), salvo el divisor de partes iguales del art. 22 quater.3, que sí entra en el
    *scope* con `taxpayers_sharing_deduction`.
11. **Art. 22 quater no tiene tope.** «una deducción de 100 euros por cada persona integrante de su
    núcleo familiar» (art. 22 quater.1) es un importe por persona, sin límite anual: con dos personas
    celíacas y un solo contribuyente la deducción es de 200,00 euros (§6.4), y ningún apartado la
    acota.

## 2. Art. 22 bis — 15 % de las cuotas, con el máximo de 100,00 euros por contribuyente

`deducción = max($0, min(15 % × sport_activity_fees; $100.00))`. No hay límite de renta en el
art. 22 bis ni modalidad de tributación en el *scope*: el tope de 100,00 euros es «anuales por
contribuyente» y el art. 22 bis.3 lo reparte «en función de las cantidades efectivamente abonadas por
cada uno», que es lo que entrega el llamador en `sport_activity_fees`.

```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Sport_Fees_Zero:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Andalucia_Sport_Fees_Zero:
  # $0 de la entrada: 15 % × 0,00 = 0,00; el suelo de $0 y el tope no actúan.
  definition result.sport_activity_fees equals $0.00
  assertion result.sport_and_physical_activity_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Sport_Fees_One_Cent:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Andalucia_Sport_Fees_One_Cent:
  # $0,01: 15 % × 0,01 = 0,0015 → 0,00 (el céntimo más próximo es 0,00).
  definition result.sport_activity_fees equals $0.01
  assertion result.sport_and_physical_activity_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Sport_Fees_One_Hundred:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Andalucia_Sport_Fees_One_Hundred:
  # 15 % × 100,00 = 15,00.
  definition result.sport_activity_fees equals $100.00
  assertion result.sport_and_physical_activity_deduction = $15.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Sport_Fees_Six_Hundred:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Andalucia_Sport_Fees_Six_Hundred:
  # 15 % × 600,00 = 90,00, por debajo del tope.
  definition result.sport_activity_fees equals $600.00
  assertion result.sport_and_physical_activity_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Sport_Fees_Six_Sixty:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Andalucia_Sport_Fees_Six_Sixty:
  # 15 % × 660,00 = 99,00, todavía por debajo del tope de 100,00.
  definition result.sport_activity_fees equals $660.00
  assertion result.sport_and_physical_activity_deduction = $99.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Sport_Cap_Below_100:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Andalucia_Sport_Cap_Below_100:
  # Primer caso que queda por debajo de los 100,00: 15 % × 666,63 = 99,9945 → 99,99.
  # El umbral efectivo del tope en cuotas satisfechas está en 666,6333… euros.
  definition result.sport_activity_fees equals $666.63
  assertion result.sport_and_physical_activity_deduction = $99.99
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Sport_Cap_Rounds_To_100:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Andalucia_Sport_Cap_Rounds_To_100:
  # 15 % × 666,66 = 99,999 → 100,00 (redondeo alejándose de cero, ADR 003 §3.e.1).
  # Un módulo que truncara devolvería 99,99 y este caso lo delata.
  definition result.sport_activity_fees equals $666.66
  assertion result.sport_and_physical_activity_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Sport_Cap_Above_100:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Andalucia_Sport_Cap_Above_100:
  # 15 % × 666,67 = 100,0005 → 100,00: el tope muerde en el céntimo exacto
  # (min(100,00; 100,00) = 100,00).
  definition result.sport_activity_fees equals $666.67
  assertion result.sport_and_physical_activity_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Sport_Cap_670:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Andalucia_Sport_Cap_670:
  # 15 % × 670,00 = 100,50 → tope: 100,00.
  definition result.sport_activity_fees equals $670.00
  assertion result.sport_and_physical_activity_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Sport_Cap_Ten_Thousand:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Andalucia_Sport_Cap_Ten_Thousand:
  # 15 % × 10.000,00 = 1.500,00 → tope: 100,00. El tope es del importe de la
  # deducción, no de la base (convención §1.2).
  definition result.sport_activity_fees equals $10,000.00
  assertion result.sport_and_physical_activity_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Sport_Negative_Fees:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Andalucia_Sport_Negative_Fees:
  # negative_money: 15 % × (−500,00) = −75,00 → suelo de $0 (ADR 003 §4.1).
  definition result.sport_activity_fees equals -$500.00
  assertion result.sport_and_physical_activity_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Sport_Negative_Cent:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaSportAndPhysicalActivityDeduction
scope Test_W2AN11_Andalucia_Sport_Negative_Cent:
  # negative_money en el céntimo: 15 % × (−0,01) = −0,0015 → −0,00; el suelo
  # devuelve exactamente $0,00 y no un cero negativo.
  definition result.sport_activity_fees equals -$0.01
  assertion result.sport_and_physical_activity_deduction = $0.00
```

## 3. Art. 22 ter — 30 % de los gastos veterinarios, con el máximo de 100,00 euros

`deducción = max($0, min(30 % × veterinary_expenses; $100.00))` **solo si** se cumplen el requisito
de período (§5) y el límite de renta (§4); en otro caso es `$0.00`. Todos los casos de este apartado
cumplen los dos requisitos: bases 40.000,00 + 20.000,00 = 60.000,00 ≤ 80.000,00 en tributación
individual, perro de compañía adquirido el 2026-06-15 y devengo el 2026-12-31 (dentro del año
siguiente: 2026-06-15 < 2026-12-31 ≤ 2027-06-15).

```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Expenses_Zero:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Expenses_Zero:
  # $0 de gastos con todos los requisitos cumplidos: 30 % × 0,00 = 0,00.
  definition result.veterinary_expenses equals $0.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Expenses_One_Cent:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Expenses_One_Cent:
  # $0,01: 30 % × 0,01 = 0,003 → 0,00.
  definition result.veterinary_expenses equals $0.01
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Expenses_One_Hundred:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Expenses_One_Hundred:
  # 30 % × 100,00 = 30,00.
  definition result.veterinary_expenses equals $100.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Expenses_Three_Hundred:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Expenses_Three_Hundred:
  # 30 % × 300,00 = 90,00, por debajo del tope.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Cap_Below_100:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Cap_Below_100:
  # 30 % × 333,30 = 99,99 exactos: último céntimo de gasto que no alcanza el tope.
  definition result.veterinary_expenses equals $333.30
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $99.99
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Cap_Rounds_To_100:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Cap_Rounds_To_100:
  # 30 % × 333,32 = 99,996 → 100,00 (redondeo, no truncamiento: truncar daría 99,99).
  definition result.veterinary_expenses equals $333.32
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Cap_Exact_Threshold:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Cap_Exact_Threshold:
  # 30 % × 333,33 = 99,999 → 100,00. El umbral exacto del tope en gastos es
  # 333,3333… euros; 333,33 queda por debajo y el redondeo lo lleva justo a 100,00.
  definition result.veterinary_expenses equals $333.33
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Cap_Above_100:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Cap_Above_100:
  # 30 % × 333,34 = 100,002 → 100,00; el tope ya actúa.
  definition result.veterinary_expenses equals $333.34
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Cap_Four_Hundred:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Cap_Four_Hundred:
  # 30 % × 400,00 = 120,00 → tope: 100,00.
  definition result.veterinary_expenses equals $400.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Negative_Expenses:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Negative_Expenses:
  # negative_money con todos los requisitos cumplidos: 30 % × (−300,00) = −90,00
  # → suelo de $0 (ADR 003 §4.1). Si el módulo aplicara el tope de 100,00 sin el
  # suelo devolvería −90,00.
  definition result.veterinary_expenses equals -$300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

## 4. Art. 22 ter.5.c) — límite de renta: 80.000,00 individual y 100.000,00 conjunta

Gastos de 300,00 euros (deducción de 90,00 antes de los requisitos) y perro de compañía adquirido el
2026-06-15 con devengo el 2026-12-31, para que lo único que cambie sea la suma de las dos bases.
`u − 0,01`, `u` y `u + 0,01` en cada modalidad, más los dos casos que cruzan el umbral equivocado.

```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Income_Individual_Under:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Income_Individual_Under:
  # u − 0,01 del umbral individual: 40.000,00 + 39.999,99 = 79.999,99 ≤ 80.000,00 → 90,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $39,999.99
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Income_Individual_Exact:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Income_Individual_Exact:
  # u del umbral individual: 40.000,00 + 40.000,00 = 80.000,00 ≤ 80.000,00 → 90,00.
  # «no supere» incluye el valor exacto (ADR 003 §1.1).
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Income_Individual_Over:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Income_Individual_Over:
  # u + 0,01 del umbral individual: 40.000,00 + 40.000,01 = 80.000,01 > 80.000,00
  # → el art. 22 ter.5.c) no se cumple y la deducción es 0,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.01
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Income_Joint_Under:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Income_Joint_Under:
  # u − 0,01 del umbral conjunto: 60.000,00 + 39.999,99 = 99.999,99 ≤ 100.000,00 → 90,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $39,999.99
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Income_Joint_Exact:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Income_Joint_Exact:
  # u del umbral conjunto: 60.000,00 + 40.000,00 = 100.000,00 ≤ 100.000,00 → 90,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Income_Joint_Over:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Income_Joint_Over:
  # u + 0,01 del umbral conjunto: 60.000,00 + 40.000,01 = 100.000,01 > 100.000,00 → 0,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $40,000.01
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Income_Joint_Over_Individual_Limit:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Income_Joint_Over_Individual_Limit:
  # El umbral equivocado: 80.000,01 en tributación conjunta SÍ deduce (el suyo es
  # 100.000,00) → 30 % × 300,00 = 90,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.01
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Income_Individual_At_Joint_Limit:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Income_Individual_At_Joint_Limit:
  # El umbral equivocado, al revés: 100.000,00 en tributación individual NO deduce
  # (el suyo es 80.000,00) → 0,00, aunque el valor exacto del umbral conjunto cumpla.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Income_Negative_Base_At_Limit:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Income_Negative_Base_At_Limit:
  # negative_money en las bases: −10.000,00 + 90.000,00 = 80.000,00 ≤ 80.000,00 → 90,00.
  # La base negativa entra con su signo y compensa a la del ahorro (art. 48.a LIRPF);
  # lo que se acota en $0 es la deducción, no la base (ADR 003 §4.4 y §4.1).
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $90,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Income_Negative_Base_Over_Limit:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Income_Negative_Base_Over_Limit:
  # negative_money en las bases, un céntimo por encima: −10.000,00 + 90.000,01 =
  # 80.000,01 > 80.000,00 → 0,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $90,000.01
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Income_Both_Negative:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Income_Both_Negative:
  # Las dos bases negativas (−3.000,00) cumplen el límite con holgura y la deducción
  # sigue siendo 30 % × 300,00 = 90,00: el límite es una condición, no una base de cálculo.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```

## 5. Art. 22 ter.2 y 22 ter.6 — período de los gastos y fecha de adquisición

Ventana de la letra a): `adquisición < devengo <= adquisición + 1 año`; de la letra b):
`adopción < devengo <= adopción + 3 años`; letra c): sin cierre. El art. 22 ter.6 exige, además, que la
adquisición del animal de compañía se haya formalizado a partir del 2025-01-01, salvo perro de
asistencia. Bases 40.000,00 + 20.000,00 = 60.000,00 ≤ 80.000,00 (individual) y gastos de 300,00
(deducción de 90,00) en todos los casos: solo cambia la fecha o el tipo de animal.

```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_One_Year_Exact_Anniversary:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_One_Year_Exact_Anniversary:
  # Fin de la ventana de la letra a) incluido: 2025-01-01 < 2026-01-01 ≤ 2026-01-01
  # (ADR 003 §2.1) → 90,00. La adquisición es del 2025-01-01, así que el art. 22 ter.6
  # también se cumple en su valor exacto.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_One_Year_Day_After:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_One_Year_Day_After:
  # Un día después del aniversario: 2026-01-02 > 2026-01-01 → fuera de la ventana
  # de la letra a) → 0,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-01-02|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Acquired_2024_12_31:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Acquired_2024_12_31:
  # u − 0,01 día del umbral del art. 22 ter.6: adquirido el 2024-12-31, que está dentro
  # de la ventana de la letra a) (2024-12-31 < 2025-06-30 ≤ 2025-12-31) pero es anterior
  # al 2025-01-01 → la deducción no es aplicable: 0,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2024-12-31|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2025-06-30|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Assistance_Dog_Exempt_From_2025_Rule:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Assistance_Dog_Exempt_From_2025_Rule:
  # Art. 22 ter.6, segunda frase: la limitación del 2025-01-01 «no resultará de
  # aplicación a los perros de asistencia». Perro adquirido el 2024-12-31 y devengo el
  # 2026-12-31 → la letra c) no cierra la ventana y el apartado 6 no la abre: 90,00.
  # Un módulo que aplicara el umbral de fecha a todos los animales daría 0,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2024-12-31|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Adoption_Three_Years_Exact:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Adoption_Three_Years_Exact:
  # Fin de la ventana de la letra b) incluido: 2025-03-10 < 2028-03-10 ≤ 2028-03-10
  # (tres años, ADR 003 §2.1 y §2.2) → 90,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-03-10|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2028-03-10|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Adoption_Four_Years:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Adoption_Four_Years:
  # Un día después de los tres años: 2028-03-11 > 2028-03-10 → 0,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-03-10|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2028-03-11|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Adoption_Beyond_One_Year:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Adoption_Beyond_One_Year:
  # La adopción tiene tres años y no el año de la letra a): adoptado el 2025-03-10 y
  # devengo el 2026-12-31, que ya pasó el aniversario de un año (2026-03-10) pero está
  # dentro de los tres años → 90,00. Discrimina la letra aplicada.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-03-10|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Adoption_2024_12_31:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Adoption_2024_12_31:
  # La adopción del 2024-12-31 también es una adquisición de animal de compañía a los
  # efectos del art. 22 ter.6, que no distingue: aunque esté dentro de los tres años
  # (hasta 2027-12-31), la limitación temporal la deja fuera → 0,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2024-12-31|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Adoption_2025_01_01_Exact:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Adoption_2025_01_01_Exact:
  # Adopción en el valor exacto del umbral del art. 22 ter.6 (2025-01-01, «a partir de»)
  # y devengo en el aniversario de los tres años: 2025-01-01 < 2028-01-01 ≤ 2028-01-01
  # → 90,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2028-01-01|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Adoption_2025_01_01_Day_After:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Adoption_2025_01_01_Day_After:
  # 2028-01-02 > 2028-01-01: la ventana de los tres años ya se cerró → 0,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-01|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2028-01-02|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Assistance_Dog_Old_Acquisition:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Assistance_Dog_Old_Acquisition:
  # Letra c): «durante todo el periodo de tenencia». Perro de asistencia adquirido el
  # 2018-07-01 y devengo el 2026-12-31: ocho años y medio después, la deducción sigue
  # siendo aplicable → 90,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2018-07-01|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Assistance_Dog_Prevails_Over_Adoption:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Assistance_Dog_Prevails_Over_Adoption:
  # Concurren las letras b) y c): perro de asistencia adoptado el 2019-05-20 y devengo
  # el 2026-12-31. Por la letra b) los tres años vencieron el 2022-05-20 y la deducción
  # sería 0,00; por la letra c) y por el art. 22 ter.6 (que exime a los perros de
  # asistencia) es aplicable todo el período de tenencia → 90,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2019-05-20|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_February_End_Exact:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_February_End_Exact:
  # boundary_dates con fin de mes: adquirido el 2025-02-28, un año después es el
  # 2026-02-28 (el día existe) → 2025-02-28 < 2026-02-28 ≤ 2026-02-28 → 90,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-02-28|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-02-28|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_February_End_Day_After:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_February_End_Day_After:
  # Un día después del 2026-02-28 con adquisición del 2025-02-28 → 0,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-02-28|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-03-01|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Month_End_Three_Years_Exact:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Month_End_Three_Years_Exact:
  # boundary_dates con fin de mes en la adopción: adoptado el 2025-01-31, tres años
  # después es el 2028-01-31 → 2025-01-31 < 2028-01-31 ≤ 2028-01-31 → 90,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-31|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2028-01-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Leap_Day:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Leap_Day:
  # boundary_dates con 29 de febrero bisiesto: adoptado el 2025-01-31 (ventana cerrada
  # el 2028-01-31, que existe) y devengo el 2028-02-29, un mes después → 0,00. La fecha
  # es válida pero queda fuera de la ventana; el 29 de febrero no desplaza el cierre.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2025-01-31|
  definition result.animal_adopted equals true
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2028-02-29|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Acquisition_Day:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Acquisition_Day:
  # Dies a quo de la ventana de la letra a): «durante el año siguiente a la fecha de
  # adquisición» se modela como en el ADR 003 §2.1 para «dentro del año siguiente a F»,
  # con el inicio excluido: devengo el mismo día de la adquisición (2026-06-15) no está
  # en el año siguiente → 0,00. Este es el caso que fija la lectura del ADR.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-06-15|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Day_After_Acquisition:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Day_After_Acquisition:
  # Primer día de la ventana: 2026-06-15 < 2026-06-16 ≤ 2027-06-15 → 90,00.
  definition result.veterinary_expenses equals $300.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-06-16|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Period_Fails_Cap_Does_Not_Save:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Period_Fails_Cap_Does_Not_Save:
  # Con gastos muy por encima del tope (2.000,00 → 600,00 antes de acotar) pero fuera
  # de la ventana (devengo 2030-12-31 con adquisición del 2026-06-15) la deducción es
  # 0,00: el requisito de período no se sustituye por el tope.
  definition result.veterinary_expenses equals $2,000.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2030-12-31|
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Vet_Date_Income_Fails_Cap_Does_Not_Save:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaVeterinaryExpensesDeduction
scope Test_W2AN11_Andalucia_Vet_Date_Income_Fails_Cap_Does_Not_Save:
  # Complemento del anterior por el otro requisito: ventana cumplida (adquisición del
  # 2026-06-15 y devengo del 2026-12-31) y gastos de 2.000,00, pero bases de
  # 200.000,00 > 80.000,00 en individual → 0,00.
  definition result.veterinary_expenses equals $2,000.00
  definition result.animal_acquisition_or_adoption_date equals |2026-06-15|
  definition result.animal_adopted equals false
  definition result.assistance_dog equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $150,000.00
  definition result.savings_tax_base equals $50,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

## 6. Art. 22 quater — 100,00 euros por persona celíaca del núcleo familiar, por partes iguales

`deducción = max($0, (100,00 × celiac_family_members_count) ÷ max(taxpayers_sharing_deduction, 1))`.
El art. 22 quater.1 fija el importe por persona y no lo somete a límite de renta ni a tope anual; el
art. 22 quater.3 reparte «por partes iguales» cuando dos o más contribuyentes tengan derecho por la
misma persona, y el 22 quater.2 deja fuera del núcleo a cualquier persona que no sea el contribuyente,
su cónyuge o pareja, o alguien que le dé derecho al mínimo por ascendientes o descendientes (eso ya
viene contado en `celiac_family_members_count`).

```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_No_Members:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_No_Members:
  # Cero personas celíacas: 100,00 × 0 ÷ 1 = 0,00.
  definition result.celiac_family_members_count equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_disease_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_One_Member_One_Taxpayer:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_One_Member_One_Taxpayer:
  # 100,00 × 1 ÷ 1 = 100,00.
  definition result.celiac_family_members_count equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_disease_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_One_Member_Two_Taxpayers:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_One_Member_Two_Taxpayers:
  # Art. 22 quater.3: 100,00 × 1 ÷ 2 = 50,00 por contribuyente.
  definition result.celiac_family_members_count equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_disease_family_deduction = $50.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Two_Members_No_Cap:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Two_Members_No_Cap:
  # El art. 22 quater no tiene tope análogo a los 100,00 euros de los arts. 22 bis.2 y
  # 22 ter.2: 100,00 × 2 ÷ 1 = 200,00.
  definition result.celiac_family_members_count equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_disease_family_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Three_Members_Two_Taxpayers:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Three_Members_Two_Taxpayers:
  # 100,00 × 3 ÷ 2 = 150,00 exactos.
  definition result.celiac_family_members_count equals 3
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_disease_family_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Share_One_Third:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Share_One_Third:
  # Un tercio: 100,00 × 1 ÷ 3 = 33,3333… → 33,33 (un solo redondeo, ADR 003 §3.c.1).
  definition result.celiac_family_members_count equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_disease_family_deduction = $33.33
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Share_Two_Thirds:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Share_Two_Thirds:
  # Dos tercios: 100,00 × 2 ÷ 3 = 66,6666… → 66,67 (redondeo hacia arriba en la
  # fracción de céntimo, no truncamiento).
  definition result.celiac_family_members_count equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_disease_family_deduction = $66.67
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Share_Eighth:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Share_Eighth:
  # 100,00 × 5 ÷ 8 = 62,50 exactos.
  definition result.celiac_family_members_count equals 5
  definition result.taxpayers_sharing_deduction equals 8
  assertion result.celiac_disease_family_deduction = $62.50
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Share_Seven_Members_Three_Taxpayers:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Share_Seven_Members_Three_Taxpayers:
  # 100,00 × 7 ÷ 3 = 233,3333… → 233,33.
  definition result.celiac_family_members_count equals 7
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.celiac_disease_family_deduction = $233.33
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Share_Seventh:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Share_Seventh:
  # 100,00 × 1 ÷ 7 = 14,2857… → 14,29.
  definition result.celiac_family_members_count equals 1
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.celiac_disease_family_deduction = $14.29
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Share_Quarter:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Share_Quarter:
  # Cuatro contribuyentes por una misma persona: 100,00 × 1 ÷ 4 = 25,00.
  definition result.celiac_family_members_count equals 1
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.celiac_disease_family_deduction = $25.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Share_Four_And_Four:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Share_Four_And_Four:
  # 100,00 × 4 ÷ 4 = 100,00 exactos: con cuatro personas y cuatro contribuyentes cada
  # uno cobra una parte entera y no hay resto.
  definition result.celiac_family_members_count equals 4
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.celiac_disease_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Zero_Divisor:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Zero_Divisor:
  # zero_divisor: el divisor de reparto a 0 no puede lanzar una división por cero
  # (ADR 003 §3.e.2 y la chuleta del ticket, `Integer.max of (n, 1)`). Con 1 ÷ 1 = 1
  # la deducción es 100,00 × 1 × 1 = 100,00.
  definition result.celiac_family_members_count equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.celiac_disease_family_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Zero_Divisor_No_Members:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Zero_Divisor_No_Members:
  # zero_divisor con el otro factor a cero: 100,00 × 0 ÷ max(0, 1) = 0,00. Ni división
  # por cero ni importe inventado.
  definition result.celiac_family_members_count equals 0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.celiac_disease_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Negative_Members:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Negative_Members:
  # negative_money (dato fuera de dominio, ADR 003 §4.4): 100,00 × (−2) ÷ 1 = −200,00
  # → suelo de $0 (ADR 003 §4.1).
  definition result.celiac_family_members_count equals -2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.celiac_disease_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2AN11_Andalucia_Celiac_Negative_Members_Shared:
  output result scope Andalucia_sport_veterinary_and_celiac_deductions.AndaluciaCeliacDiseaseFamilyDeduction
scope Test_W2AN11_Andalucia_Celiac_Negative_Members_Shared:
  # negative_money con reparto: 100,00 × (−2) ÷ 2 = −100,00 → $0,00. El suelo se aplica
  # después del reparto, así que tampoco aquí hay un importe negativo.
  definition result.celiac_family_members_count equals -2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.celiac_disease_family_deduction = $0.00
```

## 7. Resumen de los valores esperados y de su aritmética

| Artículo | Regla | Casos | Valores límite que fija |
| :--- | :--- | :--- | :--- |
| 22 bis | `max($0, min(15 % × cuotas; $100.00))` | §2.1 a §2.12 | 666,63 → 99,99; 666,66 → 100,00; 666,67 → 100,00; 670,00 → 100,00 |
| 22 ter (importe) | `max($0, min(30 % × gastos; $100.00))` | §3.1 a §3.10 | 333,30 → 99,99; 333,32 → 100,00; 333,33 → 100,00; 333,34 → 100,00 |
| 22 ter.5.c) | `general_tax_base + savings_tax_base <= $80,000.00` (individual) / `<= $100,000.00` (conjunta) | §4.1 a §4.11 | 79.999,99 / 80.000,00 / 80.000,01; 99.999,99 / 100.000,00 / 100.000,01 |
| 22 ter.2 y 22 ter.6 | ventana de 1 año, de 3 años o de tenencia, y adquisición `>= 2025-01-01` | §5.1 a §5.20 | 2025-01-01 exacto; 2024-12-31; aniversario y día siguiente; 2026-02-28; 2028-01-31; 2028-02-29 |
| 22 quater | `max($0, 100,00 × personas ÷ max(contribuyentes, 1))` | §6.1 a §6.16 | 0, 1, 2, 3, 4, 7, 8 contribuyentes; divisor 0; personas negativas |

Ninguno de los 69 casos depende de la escala autonómica ni de una columna «cuota íntegra»: las tres
deducciones se restan de la cuota íntegra autonómica que entrega la Oleada 1.
