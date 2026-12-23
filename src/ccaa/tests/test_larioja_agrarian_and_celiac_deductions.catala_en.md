> Using LaRioja_agrarian_and_celiac_deductions

# Tests (Coder) — W2-LR-13 Deducción por cuotas a organizaciones profesionales agrarias y por enfermedad celíaca diagnosticada (art. 32.19 y 32.20)

Las dos magnitudes del ticket son **importes** y no umbrales de comparación de una base, así que no hay
operador de desigualdad que elegir en la tabla §1.1 del ADR 003. Lo que se fija aquí es el importe
exacto de cada supuesto con sus dos céntimos vecinos —`$99.99`, `$100.00` y `$100.01` para el tope del
art. 32.19; `$249.99`, `$250.00` y `$250.01` para la cuantía del art. 32.20—, más el suelo `$0` con su
vecino `$0.01`. El tope del art. 32.19 sí es una frontera en dinero: se prueba en `$99.99`, `$100.00` y
`$100.01` de cuotas satisfechas, y el `$100.01` ya queda recortado a `$100.00`.

Los importes esperados están calculados a mano desde los arts. 32.19 y 32.20 de la Ley 10/2017, sin
ejecutar el módulo.

Cubren también las tres clases de entrada del ticket:

- `zero_divisor`: `contributors (individual fee list)` y `taxpayers_sharing_deduction` son
  precondiciones (entero ≥ 1) fuera de dominio con el valor `0`. El reparto del art. 32.20.c) sí
  divide por `taxpayers_sharing_deduction`, así que el divisor se blinda con `Integer.max of (…, 1)` y
  no hay cociente indefinido; el tope del art. 32.19 solo multiplica por
  `contributors (individual fee list)`, y multiplicar por cero no divide: el `scope` no corrige esa
  precondición y con cero contribuyentes el tope y la deducción son `$0.00` (ADR 003 §4.4).
- `empty_and_singleton_list`: la lista de personas de la unidad familiar se prueba vacía y con un solo
  elemento, que son los dos extremos del recorrido.
- `boundary_dates`: el módulo no recibe ninguna fecha, y la deducción del art. 32.20 no se prorratea
  por días —la letra a) da 250 euros «por cada persona» sin fracción de período—, así que un devengo a
  fin de mes (`|2026-12-31|`) o en el 29 de febrero de un año bisiesto (`|2024-02-29|`) no altera
  ninguno de los dos importes; la frontera de calendario que el ticket declara se fija así por defecto.

## Art. 32.19 — 100 % de las cuotas con el tope de 100 euros por contribuyente

```catala
#[test]
declaration scope Test_W2LR13_Art32_19_Cuotas_Por_Debajo_Del_Tope:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Art32_19_Cuotas_Por_Debajo_Del_Tope:
  # Art. 32.19: el 100 % de las cuotas, sin llegar al tope, con un solo contribuyente con derecho:
  # 50,00 < 100,00, de modo que la deducción es la cuota entera y no el límite.
  definition result.fees_paid_by_contributor equals [$50.00; $0.00]
  assertion result.agrarian_fees_deduction = $50.00
  # Los dos céntimos vecinos de la cuota satisfecha: no se recorta ni se redondea.
  assertion result.agrarian_fees_deduction != $49.99
  assertion result.agrarian_fees_deduction != $50.01
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_19_Frontera_Del_Tope_Inferior:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Art32_19_Frontera_Del_Tope_Inferior:
  # Frontera del tope por debajo: con 99,99 euros de cuotas el importe legal es la cuota, no el tope
  # de 100,00; la deducción no se redondea al alza.
  definition result.fees_paid_by_contributor equals [$99.99]
  assertion result.agrarian_fees_deduction = $99.99
  assertion result.agrarian_fees_deduction != $100.00
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_19_Frontera_Del_Tope_Exacta:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Art32_19_Frontera_Del_Tope_Exacta:
  # Frontera del tope en el límite exacto: «con el límite de 100 euros anuales» incluye los 100,00
  # euros de cuotas, que es el límite del tramo (ADR 003 §1.2).
  definition result.fees_paid_by_contributor equals [$100.00]
  assertion result.agrarian_fees_deduction = $100.00
  assertion result.agrarian_fees_deduction != $99.99
  assertion result.agrarian_fees_deduction != $100.01
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_19_Frontera_Del_Tope_Superior:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Art32_19_Frontera_Del_Tope_Superior:
  # Frontera del tope por encima: un céntimo más de cuotas no aumenta la deducción, que se queda en
  # el límite de 100,00 euros.
  definition result.fees_paid_by_contributor equals [$100.01]
  assertion result.agrarian_fees_deduction = $100.00
  assertion result.agrarian_fees_deduction != $100.01
  assertion result.agrarian_fees_deduction != $99.99
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_19_Tributacion_Conjunta_Dos_Contribuyentes:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Art32_19_Tributacion_Conjunta_Dos_Contribuyentes:
  # Art. 32.19, párrafo segundo: en tributación conjunta «la cuantía de 100 euros de deducción podrá
  # aplicarse por cada uno de los contribuyentes que cumplan los requisitos», de modo que el tope de
  # dos contribuyentes es 200,00 y las cuotas de 250,00 quedan recortadas ahí.
  definition result.fees_paid_by_contributor equals [$100.00; $150.00]
  assertion result.agrarian_fees_deduction = $200.00
  assertion result.agrarian_fees_deduction != $199.99
  assertion result.agrarian_fees_deduction != $200.01
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_19_Tributacion_Conjunta_Tres_Contribuyentes:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Art32_19_Tributacion_Conjunta_Tres_Contribuyentes:
  # El tope es multiplicativo, no un importe único por declaración: tres contribuyentes con derecho
  # dan 300,00 de límite y las cuotas de 350,00 se recortan a esa cifra.
  definition result.fees_paid_by_contributor equals [$150.00; $100.00; $100.00]
  assertion result.agrarian_fees_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_19_Cuotas_Cero:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Art32_19_Cuotas_Cero:
  # Suelo del art. 32.19: sin cuotas satisfechas no hay deducción, y los 100,00 del tope no se
  # convierten en un mínimo.
  definition result.fees_paid_by_contributor equals [$0.00]
  assertion result.agrarian_fees_deduction = $0.00
  assertion result.agrarian_fees_deduction != $0.01
  assertion result.agrarian_fees_deduction != $100.00
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_19_Cuotas_Un_Centimo:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Art32_19_Cuotas_Un_Centimo:
  # El vecino del suelo: un céntimo de cuotas produce un céntimo de deducción, no un cero.
  definition result.fees_paid_by_contributor equals [$0.01]
  assertion result.agrarian_fees_deduction = $0.01
  assertion result.agrarian_fees_deduction != $0.00
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_19_Divisor_Cero:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Art32_19_Divisor_Cero:
  # Clase `zero_divisor`: `contributors (individual fee list)` es una precondición (entero >= 1) y el
  # valor fuera de contrato 0 no se corrige, porque el tope es `100,00 × n` —un producto, no un
  # divisor— y multiplicar por cero no divide (ADR 003 §4.4). Cálculo a mano: tope 100,00 × 0 = 0,00
  # y deducción max(0,00; min(250,00; 0,00)) = 0,00: sin contribuyentes que cumplan los requisitos no
  # hay cuantía que deducir, y el módulo no inventa el tope de 100,00.
  definition result.fees_paid_by_contributor equals []
  assertion result.agrarian_fees_deduction = $0.00
  assertion result.agrarian_fees_deduction != $100.00
```

```catala
#[test]
declaration scope Test_W2LR13_Art3219_Negative_Contributor_Does_Not_Reduce_Other:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Art3219_Negative_Contributor_Does_Not_Reduce_Other:
  # ADR 003 §4.1: el importe negativo se acota a cero antes de agregar; no merma los 80,00 euros
  # satisfechos por el otro contribuyente.
  definition result.fees_paid_by_contributor equals [-$50.00; $80.00]
  assertion result.agrarian_fees_deduction = $80.00
  assertion result.agrarian_fees_deduction != $30.00
```

## Art. 32.20 — 250 euros por persona integrante de la unidad familiar con enfermedad celíaca

```catala
#[test]
declaration scope Test_W2LR13_Art32_20_Una_Persona:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Art32_20_Una_Persona:
  # Art. 32.20.a): una sola persona con el certificado de la letra d) y un solo contribuyente con
  # derecho dan la cuantía completa: 250,00 x 1 / 1 = 250,00. Es también la lista de un solo
  # elemento (clase `empty_and_singleton_list`).
  definition result.family_members equals [
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 }]
  assertion result.celiac_deduction = $250.00
  # Los dos céntimos vecinos de la cuantía de 250 euros: no es 249,99 ni 250,01.
  assertion result.celiac_deduction != $249.99
  assertion result.celiac_deduction != $250.01
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_20_Lista_Vacia:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Art32_20_Lista_Vacia:
  # Clase `empty_and_singleton_list`, extremo inferior: sin ninguna persona integrante de la unidad
  # familiar con enfermedad celíaca no hay deducción. La regla base del `scope` es la suma vacía.
  definition result.family_members equals []
  assertion result.celiac_deduction = $0.00
  assertion result.celiac_deduction != $0.01
  assertion result.celiac_deduction != $250.00
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_20_Sin_Certificado_Medico:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Art32_20_Sin_Certificado_Medico:
  # Art. 32.20.d): «La condición de enfermedad celiaca deberá acreditarse mediante certificado
  # médico». Sin la condición acreditada, la persona no aporta nada a la suma aunque integre la
  # unidad familiar del apartado b).
  definition result.family_members equals [
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.celiac_deduction = $0.00
  assertion result.celiac_deduction != $0.01
  assertion result.celiac_deduction != $250.00
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_20_Una_Sin_Certificado_Entre_Dos:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Art32_20_Una_Sin_Certificado_Entre_Dos:
  # La cuantía es por persona acreditada: de dos integrantes con enfermedad celíaca, solo una tiene
  # el certificado de la letra d), así que la deducción es 250,00 y no 500,00. La persona sin
  # acreditar aporta 0 y no resta del resto de la lista (ADR 003 §4.1).
  definition result.family_members equals [
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 };
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.celiac_deduction = $250.00
  assertion result.celiac_deduction != $500.00
  assertion result.celiac_deduction != $249.99
  assertion result.celiac_deduction != $250.01
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_20_Dos_Personas:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Art32_20_Dos_Personas:
  # Art. 32.20.a): «250 euros por cada persona integrante de su unidad familiar», no un importe único
  # por declaración: dos personas con certificado y un solo contribuyente con derecho dan 500,00
  # (250,00 x 2 / 1).
  definition result.family_members equals [
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 };
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 }]
  assertion result.celiac_deduction = $500.00
  assertion result.celiac_deduction != $249.99
  assertion result.celiac_deduction != $250.01
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_20_Dos_Contribuyentes:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Art32_20_Dos_Contribuyentes:
  # Art. 32.20.c): «su importe se distribuirá por partes iguales». Una persona con certificado y dos
  # contribuyentes con derecho por razón de ella: 250,00 / 2 = 125,00.
  definition result.family_members equals [
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 2 }]
  assertion result.celiac_deduction = $125.00
  assertion result.celiac_deduction != $124.99
  assertion result.celiac_deduction != $125.01
  assertion result.celiac_deduction != $250.00
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_20_Tres_Contribuyentes:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Art32_20_Tres_Contribuyentes:
  # El reparto del art. 32.20.c) no es exacto al céntimo: 250,00 / 3 = 83,333… y la conversión única
  # a `money` redondea al alza el tercer decimal (ADR 003 §3.d.1) → 83,33.
  definition result.family_members equals [
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }]
  assertion result.celiac_deduction = $83.33
  assertion result.celiac_deduction != $83.32
  assertion result.celiac_deduction != $83.34
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_20_Dos_Personas_Tres_Contribuyentes:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Art32_20_Dos_Personas_Tres_Contribuyentes:
  # Redondeo único: la cadena es (250,00 x 2) / 3 = 166,666… → 166,67 y no 166,66, que es lo que
  # saldría si se redondeara 250,00 / 3 antes de multiplicar por dos (ADR 003 §3.c.1 y §3.d.1).
  definition result.family_members equals [
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 };
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }]
  assertion result.celiac_deduction = $166.67
  assertion result.celiac_deduction != $166.66
  assertion result.celiac_deduction != $249.99
  assertion result.celiac_deduction != $250.01
```

```catala
#[test]
declaration scope Test_W2LR13_Art32_20_Divisor_Cero:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Art32_20_Divisor_Cero:
  # Clase `zero_divisor`: `taxpayers_sharing_deduction` es una precondición (entero >= 1) y el valor
  # fuera de contrato 0 se acota a 1 con `Integer.max of (…, 1)`; la persona queda entera (250,00)
  # en lugar de dividir por cero.
  definition result.family_members equals [
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 0 }]
  assertion result.celiac_deduction = $250.00
```

## Fronteras de calendario del devengo (clase `boundary_dates`)

```catala
#[test]
declaration scope Test_W2LR13_Devengo_Fin_De_Mes:
  output agrarian scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
  output celiac scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Devengo_Fin_De_Mes:
  # Clase `boundary_dates`: el módulo no recibe ninguna fecha y ninguna de las dos deducciones se
  # prorratea por días —el art. 32.19 habla de «100 euros anuales» y el art. 32.20.a) de «250 euros
  # por cada persona», sin fracción de período—. Con el devengo a 31 de diciembre (|2026-12-31|,
  # último día de un año de 365 días) los importes son los mismos que en cualquier otra fecha.
  definition agrarian.fees_paid_by_contributor equals [$60.00]
  definition celiac.family_members equals [
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 }]
  assertion agrarian.agrarian_fees_deduction = $60.00
  assertion celiac.celiac_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2LR13_Devengo_29_De_Febrero:
  output agrarian scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
  output celiac scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Devengo_29_De_Febrero:
  # El otro extremo del calendario: un año bisiesto con devengo a |2024-02-29| tampoco altera los
  # dos importes, porque ninguna de las dos deducciones depende de la duración del período.
  definition agrarian.fees_paid_by_contributor equals [$60.00]
  definition celiac.family_members equals [
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 }]
  assertion agrarian.agrarian_fees_deduction = $60.00
  assertion celiac.celiac_deduction = $250.00
```

## Las dos deducciones son independientes

```catala
#[test]
declaration scope Test_W2LR13_Las_Dos_Deducciones_No_Se_Condicionan:
  output agrarian scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
  output celiac scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Las_Dos_Deducciones_No_Se_Condicionan:
  # Los arts. 32.19 y 32.20 son deducciones distintas y ninguna declara incompatibilidad con la
  # otra: quien paga cuotas a una organización profesional agraria y además tiene una persona
  # celíaca en su unidad familiar devenga las dos, 100,00 y 250,00, y el módulo no las suma ni las
  # recorta entre sí.
  definition agrarian.fees_paid_by_contributor equals [$120.00]
  definition celiac.family_members equals [
    LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 }]
  assertion agrarian.agrarian_fees_deduction = $100.00
  assertion celiac.celiac_deduction = $250.00
```
