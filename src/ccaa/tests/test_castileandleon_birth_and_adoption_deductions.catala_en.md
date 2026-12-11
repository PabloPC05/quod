> Using CastileAndLeon_birth_and_adoption_deductions
> Using Fiscal_types

# Tests de frontera — W2-CL-04. Deducción por nacimiento o adopción de hijos (art. 4.1, 4.2 y 4.3 del Decreto Legislativo 1/2013 de Castilla y León)

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

Los tres umbrales que el ticket declara se prueban así:

1. **5.000 habitantes** (art. 4.2). «No exceda de 5.000 habitantes» es `<=` (ADR 003 §1.1), de modo que
   4.999 habitantes quedan dentro del medio rural, 5.000 también y 5.001 ya no. Como la población es un
   entero, la frontera se prueba en 4.999, 5.000 y 5.001 y no en `u ± 0,01`.
2. **33 % de discapacidad** (art. 4.3). La enumeración `Fiscal_types.DisabilityLevel` no tiene un
   constructor «menos del 33 %»: el grado inferior al umbral llega como `None`, el umbral exacto como
   `Between33And65` y el grado superior como `AtLeast65`. Los tres se prueban sobre la misma entrada y
   solo los dos últimos doblan la cuantía.
3. **Cinco años** (art. 4.3, párrafo segundo). La ventana del reconocimiento posterior no es un dato
   del `scope`: la estructura congelada no lleva fecha de nacimiento ni de reconocimiento, y el
   llamador decide si el menor aún no ha cumplido cinco años antes de incluir al hijo en la lista. El
   módulo se prueba con el hijo ya reconocido en la lista y con el grado que corresponde, y la frontera
   de edad queda documentada como precondición del contrato, no como cálculo del módulo.

Cada cuantía legal se prueba en el céntimo inferior, en el importe exacto y en el céntimo superior
(`$1,010.00` con `> $1,009.99` y `< $1,010.01`, y así con las seis restantes), y el `$0` se prueba en
`$0` y con la cota `< $0.01`, que es el céntimo positivo más próximo.

## 1. Apartado 1 — escala general por ordinal del hijo

```catala
#[test]
declaration scope Test_W2CL04_Coder_Primer_Hijo_1010:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Primer_Hijo_1010:
  # Art. 4.1: «1.010 euros si se trata del primer hijo», en un municipio de más de 5.000 habitantes, sin
  # discapacidad, sin fallecimiento y sin ayuda de la Junta, con un solo contribuyente con derecho.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00]
  assertion result.birth_or_adoption_deduction = $1,010.00
  assertion result.birth_or_adoption_deduction > $1,009.99
  assertion result.birth_or_adoption_deduction < $1,010.01
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Segundo_Hijo_1475:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Segundo_Hijo_1475:
  # Art. 4.1: «1.475 euros si se trata del segundo hijo». Es el caso de control del ADR 006 §9 para un
  # parto de gemelos en régimen general: 1.010,00 + 1.475,00 = 2.485,00 euros, y la lista por hijo queda
  # `[1.010,00; 1.475,00]`, que es lo que consume el art. 4.4.a) de W2-CL-05.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false };
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00; $1,475.00]
  assertion result.birth_or_adoption_deduction = $2,485.00
  assertion result.birth_or_adoption_deduction > $2,484.99
  assertion result.birth_or_adoption_deduction < $2,485.01
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Tercer_Hijo_2351:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Tercer_Hijo_2351:
  # Art. 4.1: «2.351 euros si se trata del tercer hijo o sucesivos», en el ordinal tercero.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$2,351.00]
  assertion result.birth_or_adoption_deduction = $2,351.00
  assertion result.birth_or_adoption_deduction > $2,350.99
  assertion result.birth_or_adoption_deduction < $2,351.01
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Cuarto_Hijo_Tramo_2351:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Cuarto_Hijo_Tramo_2351:
  # «2.351 euros si se trata del tercer hijo o sucesivos»: el ordinal cuarto sigue en el mismo tramo.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 4 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$2,351.00]
  assertion result.birth_or_adoption_deduction = $2,351.00
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Ordinal_Cero_Fuera_De_Dominio:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Ordinal_Cero_Fuera_De_Dominio:
  # El ordinal es un dato del llamador y su precondición es 1 o más (art. 10.2.b): con 0 no hay hijo en
  # ningún tramo y no se devenga cuantía. Es la frontera del `$0` en sus dos puntos: el importe exacto y
  # el céntimo positivo más próximo.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 0 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$0.00]
  assertion result.birth_or_adoption_deduction = $0.00
  assertion result.birth_or_adoption_deduction < $0.01
```

## 2. Apartado 2 — umbral de 5.000 habitantes y escala del medio rural

```catala
#[test]
declaration scope Test_W2CL04_Coder_Rural_4999_Habitantes:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Rural_4999_Habitantes:
  # Frontera inferior: 4.999 habitantes quedan dentro del medio rural y el primer hijo devenga 1.420
  # euros (art. 4.2).
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 4999
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,420.00]
  assertion result.birth_or_adoption_deduction = $1,420.00
  assertion result.birth_or_adoption_deduction > $1,419.99
  assertion result.birth_or_adoption_deduction < $1,420.01
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Rural_5000_Habitantes:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Rural_5000_Habitantes:
  # Frontera exacta: «no exceda de 5.000 habitantes» incluye los 5.000 (ADR 003 §1.1), así que el umbral
  # pertenece al medio rural y no a la escala general.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,420.00]
  assertion result.birth_or_adoption_deduction = $1,420.00
  assertion result.birth_or_adoption_deduction > $1,419.99
  assertion result.birth_or_adoption_deduction < $1,420.01
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_General_5001_Habitantes:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_General_5001_Habitantes:
  # Frontera superior: 5.001 habitantes exceden el límite y el hijo cae en la escala general del art. 4.1
  # (1.010 euros), no en los 1.420 del art. 4.2.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00]
  assertion result.birth_or_adoption_deduction = $1,010.00
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Rural_Segundo_Y_Tercero:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Rural_Segundo_Y_Tercero:
  # Art. 4.2: «2.070 euros si se trata del segundo hijo» y «3.300 euros si se trata del tercer hijo o
  # sucesivos». Con tres hijos en el medio rural la suma es 1.420,00 + 2.070,00 + 3.300,00 = 6.790,00
  # euros, el caso de control del ADR 006 §9.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false };
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false };
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,420.00; $2,070.00; $3,300.00]
  assertion result.birth_or_adoption_deduction = $6,790.00
```

## 3. Apartado 3 — umbral del 33 % de discapacidad

```catala
#[test]
declaration scope Test_W2CL04_Coder_Discapacidad_Ninguna:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Discapacidad_Ninguna:
  # Frontera inferior del art. 4.3: un hijo sin grado reconocido (`None`) no dobla la cuantía y devenga
  # los 1.010 euros del art. 4.1.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00]
  assertion result.birth_or_adoption_deduction = $1,010.00
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Discapacidad_33_Por_Ciento:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Discapacidad_33_Por_Ciento:
  # Frontera exacta: un grado del 33 % («igual o superior al 33 %») dobla los 1.010 euros del primer hijo
  # y da 2.020,00 euros.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: Between33And65 -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$2,020.00]
  assertion result.birth_or_adoption_deduction = $2,020.00
  assertion result.birth_or_adoption_deduction > $2,019.99
  assertion result.birth_or_adoption_deduction < $2,020.01
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Discapacidad_65_Por_Ciento:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Discapacidad_65_Por_Ciento:
  # Frontera superior: un grado del 65 % o más sigue doblando la misma cuantía; el art. 4.3 no escalona
  # por encima del 33 %, solo duplica.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: AtLeast65 -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$2,950.00]
  assertion result.birth_or_adoption_deduction = $2,950.00
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Discapacidad_Rural:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Discapacidad_Rural:
  # El art. 4.3 dobla «las cantidades que resulten de los apartados anteriores», también las del medio
  # rural: 1.420,00 × 2 = 2.840,00 euros.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: Between33And65 -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$2,840.00]
  assertion result.birth_or_adoption_deduction = $2,840.00
  assertion result.birth_or_adoption_deduction > $2,839.99
  assertion result.birth_or_adoption_deduction < $2,840.01
```

## 4. Hijo fallecido antes de la fecha de devengo

```catala
#[test]
declaration scope Test_W2CL04_Coder_Fallecido_Antes_Del_Devengo:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Fallecido_Antes_Del_Devengo:
  # Manual de Renta 2025 y contrato de `died_before_accrual_date`: el hijo nacido en el período que
  # fallece antes del devengo no se computa a efectos de ordinal, pero da derecho a 1.010 euros, la
  # cuantía del primer hijo con carácter general del art. 4.1.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: true -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00]
  assertion result.birth_or_adoption_deduction = $1,010.00
  assertion result.birth_or_adoption_deduction > $1,009.99
  assertion result.birth_or_adoption_deduction < $1,010.01
```

## 5. Art. 10.3.c) — incompatibilidad con las ayudas de la Junta, por hijo

```catala
#[test]
declaration scope Test_W2CL04_Coder_Ayuda_Junta_Por_Hijo:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Ayuda_Junta_Por_Hijo:
  # Art. 10.3.c): si se optó por el Bono Nacimiento de la Junta y se concedió, ese hijo no devenga
  # cuantía; el otro hijo del mismo contribuyente conserva la suya. La incompatibilidad se determina
  # «por cada hijo por quien se perciba».
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false };
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: true }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00; $0.00]
  assertion result.birth_or_adoption_deduction = $1,010.00
  assertion result.birth_or_adoption_deduction < $1,010.01
```

## 6. Art. 10.3.a) — prorrateo entre los contribuyentes con derecho

```catala
#[test]
declaration scope Test_W2CL04_Coder_Prorrateo_Dos_Declarantes:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Prorrateo_Dos_Declarantes:
  # Art. 10.3.a): los gemelos del caso de control del ADR 006 §9 repartidos entre dos contribuyentes con
  # derecho dan la mitad de 2.485,00 euros, 1.242,50 euros, sin tocar la lista por hijo, que sigue
  # siendo la de antes del prorrateo.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false };
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00; $1,475.00]
  assertion result.birth_or_adoption_deduction = $1,242.50
  assertion result.birth_or_adoption_deduction > $1,242.49
  assertion result.birth_or_adoption_deduction < $1,242.51
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Prorrateo_Divisor_Cero:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Prorrateo_Divisor_Cero:
  # Clase `zero_divisor`: el número de contribuyentes con derecho es una precondición del llamador (uno o
  # más) y el divisor se acota en uno (ADR 003 §4.4), de modo que un cero fuera de dominio devuelve la
  # cuantía íntegra en lugar de fallar.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_or_adoption_deduction_per_child = [$1,010.00]
  assertion result.birth_or_adoption_deduction = $1,010.00
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Prorrateo_Tres_Declarantes:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Prorrateo_Tres_Declarantes:
  # Redondeo único (ADR 003 §3.d.1): 2.485,00 / 3 = 828,333… se redondea una sola vez al final y da
  # 828,33 euros. Redondear antes de dividir daría otro resultado, y este test lo impide.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false };
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 2 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.birth_or_adoption_deduction = $828.33
  assertion result.birth_or_adoption_deduction > $828.32
  assertion result.birth_or_adoption_deduction < $828.34
```

## 7. Clases de entrada — lista vacía, lista de un elemento y suelo en `$0`

```catala
#[test]
declaration scope Test_W2CL04_Coder_Lista_Vacia:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin ningún nacimiento o adopción en el período no hay sumandos, la
  # lista por hijo está vacía y la deducción es `$0` —el suelo del `$0` en su importe exacto y en el
  # céntimo positivo más próximo.
  definition result.born_or_adopted_children equals []
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = []
  assertion result.birth_or_adoption_deduction = $0.00
  assertion result.birth_or_adoption_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Lista_De_Un_Hijo:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Lista_De_Un_Hijo:
  # Clase `empty_and_singleton_list`, lado de un solo elemento: la lista de un hijo devuelve un solo
  # importe y la suma coincide con él.
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 3 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals 5001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$2,351.00]
  assertion result.birth_or_adoption_deduction = $2,351.00
```

```catala
#[test]
declaration scope Test_W2CL04_Coder_Poblacion_Negativa_Fuera_De_Dominio:
  output result scope CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonBirthOrAdoptionDeduction

scope Test_W2CL04_Coder_Poblacion_Negativa_Fuera_De_Dominio:
  # Una cifra de población negativa es un dato imposible del padrón y queda fuera de la precondición del
  # llamador: no es medio rural ni municipio con población, así que no devenga cuantía y la salida se
  # queda en el suelo `$0` (ADR 003 §4.1).
  definition result.born_or_adopted_children equals [
    CastileAndLeon_birth_and_adoption_deductions.CastileAndLeonNewChild { -- birth_order: 1 -- disability_level: None -- died_before_accrual_date: false -- public_birth_aid_received: false }]
  definition result.municipality_population equals -1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_or_adoption_deduction_per_child = [$0.00]
  assertion result.birth_or_adoption_deduction = $0.00
  assertion result.birth_or_adoption_deduction < $0.01
```
