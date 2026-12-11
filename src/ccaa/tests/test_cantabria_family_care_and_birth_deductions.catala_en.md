> Using Cantabria_family_care_and_birth_deductions

# Tests de frontera — W2-CB-04. Deducción por cuidado de familiares y deducción por nacimiento o
# adopción de hijos (arts. 2.2 y 2.10)

Los umbrales del art. 2.2 se prueban en los dos lados de su frontera con el valor que el texto
legal les da. La convivencia de más de ciento ochenta y tres días, el límite de rentas brutas
anuales de 6.000 euros, el de 1,5 veces el IPREM en los supuestos de discapacidad, la edad menor de
tres años, la edad mayor de setenta y el grado del 65 % son requisitos que el llamador entrega ya
depurados en los tres contadores (ADR 003 §4.2): este `scope` recibe el número de familiares que
los cumplen y no ve la edad, los días ni las rentas. Cada test deja escrito, en su comentario, qué
valor del umbral representa el contador que entrega, de modo que la frontera queda fijada en el
contrato aunque el cómputo no viva aquí. La cuantía del art. 2.2 es fija de 100 euros por familiar,
así que su granularidad monetaria es de 100 euros y no hay céntimo intermedio que probar: de ahí
que su frontera inferior sea el 0 y el primer familiar.

En el art. 2.10 los umbrales son la cuantía por hijo —1.400 euros y 1.600 euros, esta última con el
grado de discapacidad igual o superior al 33 %— y el prorrateo por mitad. La cuantía se prueba en
su valor exacto y el prorrateo en la mitad, un céntimo por debajo y un céntimo por encima de la
mitad de 1.400 euros, además de la fracción nula, la que excede de la unidad y la negativa, que la
acotación en `[0, 1]` lleva al importe íntegro y a 0,00 respectivamente (ADR 003 §3.e.2 y §4.1).

Los importes esperados están calculados a mano desde el texto de los dos apartados, sin ejecutar el
módulo. El art. 2.2 suma 100 euros por cada familiar computado; el art. 2.10 suma 1.400 o 1.600
euros por hijo, multiplica la suma por la fracción de reparto y convierte a `money` una sola vez
(ADR 003 §3.d.1).

Las dos clases de entrada del ticket se cubren así: `negative_money`, con los contadores negativos
del art. 2.2 —el suelo en `$0` por sumando, ADR 003 §4.1, impide que un contador imposible minore
la cuantía de los otros dos— y con la fracción de reparto negativa del art. 2.10, que deja la
deducción en 0,00; y `empty_and_singleton_list`, con la lista de hijos vacía y con la lista de un
solo hijo en el art. 2.10.

## Artículo 2.2. Deducción por cuidado de familiares

```catala
#[test]
declaration scope Test_W2CB04_1_Sin_Familiares:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Sin_Familiares:
  definition result.descendants_under_three equals 0
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 0
  # Ningún familiar computa: 100 euros por cero familiares son 0,00.
  assertion result.family_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB04_1_Un_Descendiente_Menor_De_Tres:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Un_Descendiente_Menor_De_Tres:
  definition result.descendants_under_three equals 1
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 0
  # Frontera de los tres años, lado que computa: el descendiente tiene dos años y once meses en la
  # fecha de devengo, así que el llamador lo cuenta (ADR 003 §1.1: «menor de tres años» es `< 3`).
  assertion result.family_care_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CB04_1_Descendiente_Que_Cumple_Tres_Anos:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Descendiente_Que_Cumple_Tres_Anos:
  definition result.descendants_under_three equals 0
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 0
  # Frontera de los tres años, lado que no computa: el descendiente cumple tres años el día del
  # devengo y deja de ser «menor de tres años» (ADR 003 §1.3), así que el contador llega a 0.
  assertion result.family_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB04_1_Un_Ascendiente_Mayor_De_Setenta:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Un_Ascendiente_Mayor_De_Setenta:
  definition result.descendants_under_three equals 0
  definition result.ascendants_over_seventy equals 1
  definition result.relatives_with_disability_at_least_65 equals 0
  # Frontera de los setenta años, lado que computa: «mayor de setenta» es `completed_age >= 70`
  # (ADR 003 §1.1 y §1.3), de modo que el ascendiente que cumple setenta años en el ejercicio entra.
  assertion result.family_care_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CB04_1_Ascendiente_De_Sesenta_Y_Nueve:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Ascendiente_De_Sesenta_Y_Nueve:
  definition result.descendants_under_three equals 0
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 0
  # Frontera de los setenta años, lado que no computa: con sesenta y nueve años cumplidos el
  # ascendiente no es «mayor de setenta» y el contador llega a 0.
  assertion result.family_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB04_1_Un_Familiar_Con_Discapacidad:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Un_Familiar_Con_Discapacidad:
  definition result.descendants_under_three equals 0
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 1
  # Frontera del grado del 65 %, lado que computa: un grado de exactamente el 65 % es «igual o
  # superior al 65 por ciento» (ADR 003 §1.1) y suma sus 100 euros.
  assertion result.family_care_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CB04_1_Discapacidad_Sesenta_Y_Cuatro_Por_Ciento:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Discapacidad_Sesenta_Y_Cuatro_Por_Ciento:
  definition result.descendants_under_three equals 0
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 0
  # Frontera del grado del 65 %, lado que no computa: un grado del 64 % no alcanza el umbral y el
  # familiar queda fuera del contador.
  assertion result.family_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB04_1_Menor_De_Tres_Con_Discapacidad:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Menor_De_Tres_Con_Discapacidad:
  definition result.descendants_under_three equals 1
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 1
  # El mismo descendiente menor de tres años con un grado del 65 % computa en los dos contadores
  # (Manual 2025: «100 euros por descendiente y otros 100 euros por discapacidad»): 100 + 100.
  assertion result.family_care_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2CB04_1_Los_Tres_Supuestos:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Los_Tres_Supuestos:
  definition result.descendants_under_three equals 1
  definition result.ascendants_over_seventy equals 1
  definition result.relatives_with_disability_at_least_65 equals 1
  # Un familiar de cada supuesto: tres cuantías de 100 euros que se suman sin acumular supuestos.
  assertion result.family_care_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2CB04_1_Varios_Familiares:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Varios_Familiares:
  definition result.descendants_under_three equals 2
  definition result.ascendants_over_seventy equals 1
  definition result.relatives_with_disability_at_least_65 equals 3
  # Seis familiares computados: 100 euros por cada uno, suma exacta en `money` (ADR 003 §3.b).
  assertion result.family_care_deduction = $600.00
```
```catala
#[test]
declaration scope Test_W2CB04_1_Familiar_Con_Rentas_Por_Encima_Del_Limite:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Familiar_Con_Rentas_Por_Encima_Del_Limite:
  definition result.descendants_under_three equals 0
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 0
  # Frontera de rentas del art. 2.2.b), lado que no computa: el ascendiente tiene rentas brutas
  # anuales de $6,000.01 y supera el límite de $6,000.00 del texto —o el de 1,5 veces el IPREM si
  # tuviera discapacidad—, así que el llamador no lo cuenta (ADR 003 §4.2).
  assertion result.family_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CB04_1_Familiar_Con_Rentas_Un_Centimo_Por_Debajo:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Familiar_Con_Rentas_Un_Centimo_Por_Debajo:
  definition result.descendants_under_three equals 0
  definition result.ascendants_over_seventy equals 1
  definition result.relatives_with_disability_at_least_65 equals 0
  # Frontera de rentas del art. 2.2.b), lado `u-0.01` del límite: el ascendiente tiene $5,999.99 de
  # rentas brutas anuales, por debajo de los $6,000.00 del texto, así que el llamador lo cuenta y la
  # cuantía fija de 100 euros por familiar se aplica.
  assertion result.family_care_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CB04_1_Familiar_Con_Rentas_En_El_Limite:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Familiar_Con_Rentas_En_El_Limite:
  definition result.descendants_under_three equals 0
  definition result.ascendants_over_seventy equals 1
  definition result.relatives_with_disability_at_least_65 equals 0
  # Frontera de rentas del art. 2.2.b), valor exacto del umbral: el texto excluye a quien tenga
  # rentas «superiores a 6.000 euros», así que $6,000.00 exactos no lo excluyen (ADR 003 §1.1) y
  # el ascendiente computa con sus 100 euros.
  assertion result.family_care_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CB04_1_Contador_Negativo:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Contador_Negativo:
  definition result.descendants_under_three equals -1
  definition result.ascendants_over_seventy equals 0
  definition result.relatives_with_disability_at_least_65 equals 0
  # Un contador negativo es un dato fuera de dominio del llamador (ADR 003 §4.4): la aritmética daría
  # -$100.00 y el suelo en `$0` de cada sumando (ADR 003 §4.1) deja la deducción en 0,00.
  assertion result.family_care_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB04_1_Contador_Negativo_No_Minora:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaFamilyCareDeduction
scope Test_W2CB04_1_Contador_Negativo_No_Minora:
  definition result.descendants_under_three equals -5
  definition result.ascendants_over_seventy equals 2
  definition result.relatives_with_disability_at_least_65 equals 0
  # El suelo se aplica sumando a sumando: los cinco descendientes imposibles no restan y los dos
  # ascendientes mayores de setenta conservan sus 200 euros.
  assertion result.family_care_deduction = $200.00
```

## Artículo 2.10. Deducción por nacimiento o adopción de hijos

```catala
#[test]
declaration scope Test_W2CB04_2_Lista_Vacia:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Lista_Vacia:
  definition result.children equals []
  definition result.prorated_share equals 1.0
  # Sin hijos en el período no hay cuantía que prorratear: la suma vacía es cero.
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB04_2_Un_Solo_Hijo:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Un_Solo_Hijo:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 1.0
  # Cuantía del art. 2.10 en su valor exacto, con la fracción íntegra: 1.400 euros por un hijo.
  assertion result.birth_or_adoption_deduction = $1,400.00
```
```catala
#[test]
declaration scope Test_W2CB04_2_Un_Hijo_Con_Discapacidad:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Un_Hijo_Con_Discapacidad:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: true }]
  definition result.prorated_share equals 1.0
  # Frontera del grado del 33 %, lado que incrementa: «igual o superior al 33 %» lleva la cuantía a
  # 1.600 euros.
  assertion result.birth_or_adoption_deduction = $1,600.00
```
```catala
#[test]
declaration scope Test_W2CB04_2_Hijo_Con_Discapacidad_Treinta_Y_Dos_Por_Ciento:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Hijo_Con_Discapacidad_Treinta_Y_Dos_Por_Ciento:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 1.0
  # Frontera del grado del 33 %, lado que no incrementa: con un grado del 32 % el hijo no alcanza el
  # umbral y la cuantía se queda en los 1.400 euros.
  assertion result.birth_or_adoption_deduction = $1,400.00
```
```catala
#[test]
declaration scope Test_W2CB04_2_Dos_Hijos_Uno_Con_Discapacidad:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Dos_Hijos_Uno_Con_Discapacidad:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }; Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: true }]
  definition result.prorated_share equals 1.0
  # Las dos cuantías se suman por hijo: 1.400 + 1.600.
  assertion result.birth_or_adoption_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_W2CB04_2_Prorrateo_Por_Mitad:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Prorrateo_Por_Mitad:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 0.5
  # «prorrateándose por mitad a cada progenitor o adoptante en caso de declaración individual»:
  # 1.400 × 0,5 son 700,00.
  assertion result.birth_or_adoption_deduction = $700.00
```
```catala
#[test]
declaration scope Test_W2CB04_2_Prorrateo_Centimo_Por_Debajo:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Prorrateo_Centimo_Por_Debajo:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 0.499995
  # Un céntimo por debajo de la mitad: 1.400 × 0,499995 son 699,993 euros, que la conversión única
  # a `money` lleva a 699,99 (ADR 003 §3.d.1).
  assertion result.birth_or_adoption_deduction = $699.99
```
```catala
#[test]
declaration scope Test_W2CB04_2_Prorrateo_Centimo_Por_Encima:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Prorrateo_Centimo_Por_Encima:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 0.500005
  # Un céntimo por encima de la mitad: 1.400 × 0,500005 son 700,007 euros, que la conversión única
  # a `money` lleva a 700,01 (ADR 003 §3.d.1).
  assertion result.birth_or_adoption_deduction = $700.01
```
```catala
#[test]
declaration scope Test_W2CB04_2_Prorrateo_Mitad_Con_Discapacidad:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Prorrateo_Mitad_Con_Discapacidad:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: true }]
  definition result.prorated_share equals 0.5
  # La cuantía incrementada también se prorratea: 1.600 × 0,5 son 800,00.
  assertion result.birth_or_adoption_deduction = $800.00
```
```catala
#[test]
declaration scope Test_W2CB04_2_Prorrateo_Dos_Hijos_Mitad:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Prorrateo_Dos_Hijos_Mitad:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }; Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: true }]
  definition result.prorated_share equals 0.5
  # La suma se prorratea una sola vez: (1.400 + 1.600) × 0,5 son 1.500,00.
  assertion result.birth_or_adoption_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_W2CB04_2_Redondeo_Unico_Tres_Hijos:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Redondeo_Unico_Tres_Hijos:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }; Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }; Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 0.3333333
  # Un solo redondeo (ADR 003 §3.d.1): 4.200 × 0,3333333 son 1.399,99986 y la conversión única lleva
  # la deducción a 1.400,00; redondear hijo a hijo daría 466,67 × 3 = 1.400,01.
  assertion result.birth_or_adoption_deduction = $1,400.00
```
```catala
#[test]
declaration scope Test_W2CB04_2_Fraccion_Cero:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Fraccion_Cero:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 0.0
  # Fracción nula, dentro de [0, 1]: no hay cuantía que atribuir al declarante y la deducción es 0,00.
  assertion result.birth_or_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CB04_2_Fraccion_Por_Encima_De_Uno:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Fraccion_Por_Encima_De_Uno:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals 1.5
  # Una fracción de 1,5 es un dato fuera de dominio que se acota en 1 (ADR 003 §3.e.2): la deducción
  # es la cuantía íntegra de 1.400 euros y no 2.100.
  assertion result.birth_or_adoption_deduction = $1,400.00
```
```catala
#[test]
declaration scope Test_W2CB04_2_Fraccion_Negativa:
  output result scope Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoptionDeduction
scope Test_W2CB04_2_Fraccion_Negativa:
  definition result.children equals
      [Cantabria_family_care_and_birth_deductions.CantabriaBirthOrAdoption { -- child_with_disability_at_least_33: false }]
  definition result.prorated_share equals -0.5
  # Una fracción negativa fuera de dominio se acota en 0 y, con el suelo en `$0` del ADR 003 §4.1,
  # la deducción se queda en 0,00 en lugar de devolver un importe negativo.
  assertion result.birth_or_adoption_deduction = $0.00
```
